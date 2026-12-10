"""V04: Verweise auf aufgehobenes EU-Recht.

1. EU-Zitate im geltenden Normtext erkennen und in CELEX umsetzen.
2. Geltungsstand jedes CELEX über CELLAR-SPARQL abfragen (Cache in cache/cellar.json).
3. Ausgaben: eu-akte.tsv (je Akt), ../../befunde/V04.jsonl (je Zitatstelle), zaehlung/V04.tsv.

Aufruf: python3 pruefungen/altlasten/eu.py
"""
import collections
import json
import os
import re
import time
import urllib.parse
import urllib.request

from quelle import CACHE, BEFUNDE, HIER, gesetze, normtext, beleg, ausschnitt, schreibe_jsonl

SPARQL = 'https://publications.europa.eu/webapi/rdf/sparql'
UA = 'rechtslint-forschung/0.1 (offene Pruefung des Bundesrechts)'

ART = r'(?P<art>Rahmenbeschluss(?:es)?|Richtlinie|Durchführungsrichtlinie|Delegierte[nr]?\s+Richtlinie|Verordnung|Durchführungsverordnung|Delegierte[nr]?\s+Verordnung|Entscheidung|Beschluss(?:es)?|Durchführungsbeschluss(?:es)?|Delegierte[nr]?\s+Beschluss(?:es)?)'
ORG = r'(?:EWG|EG|EU|EGKS|Euratom|EURATOM|GASP|JI)'
# Stil A: 95/46/EG, 2004/39/EG, (EU) 2016/680
A = r'(?:\((?P<orga>' + ORG + r')\)\s*)?(?:Nr\.\s*)?(?P<a1>\d{2,4})/(?P<a2>\d{1,4})(?:/(?P<orgb>' + ORG + r'))?'
# Stil B: (EG) Nr. 1/2003, (EWG) Nr. 1408/71
B = r'\((?P<orgc>' + ORG + r')(?:,\s*' + ORG + r')?\)\s*Nr\.\s*(?P<b1>\d{1,4})/(?P<b2>\d{2,4})'
ZITAT = re.compile(ART + r'(?:n|s|en)?\s+(?:' + B + '|' + A + ')')
# Folgezitate in Aufzählungen: "... und (EG) Nr. 853/2004", "..., 2004/18/EG"
FOLGE = re.compile(r'\s*(?:,|und|oder|sowie|bzw\.)\s*(?:der\s+)?(?:' + B.replace('?P<', '?P<f') + '|' + A.replace('?P<', '?P<f') + ')')
TYP = {'richtlinie': 'L', 'verordnung': 'R', 'entscheidung': 'D', 'beschluss': 'D', 'rahmenbeschluss': 'F'}
HIST = re.compile(r'in der (?:bis|vor|am)\b|in der Fassung vom|aufgehoben|außer Kraft|zuletzt (?:gültigen|geltenden)|bis zum \d|vor dem \d|vom \d+\. \w+ \d{4} bis|weggefallen|a\. ?F\.|früher', re.I)
AENDER = re.compile(r'(?:zuletzt|geändert)\s+(?:\w+\s+){0,6}durch\s+(?:die|den|das|der)?\s*$|geändert durch\s*(?:die|den|der)?\s*$', re.I)
UMSETZ = re.compile(r'dien(?:t|en) der Umsetzung|zur Umsetzung|in Umsetzung', re.I)


def jahr(s):
    j = int(s)
    return j + 1900 if j < 100 else j


def celex(art, typbasis, s1, s2, stil, org):
    t = TYP[typbasis]
    if stil == 'B':          # Nummer/Jahr; EU ab 2015 auch mit „Nr.“ als Jahr/Nummer
        if org == 'EU' and len(s1) == 4 and 2015 <= int(s1) <= 2026 and len(s2) <= 4 and not (len(s2) == 4 and 2013 <= int(s2) <= 2014):
            j, nr = int(s1), int(s2)
        else:
            nr, j = int(s1), jahr(s2)
    else:                    # Jahr/Nummer (Richtlinien immer; Verordnungen der EU ab 2015)
        j, nr = jahr(s1), int(s2)
        if t == 'R' and j < 2015 and not org:
            return None
    if not (1952 <= j <= 2026) or nr == 0:
        return None
    return f'3{j}{t}{nr:04d}'


def typbasis(art):
    a = art.lower()
    for k in ('rahmenbeschluss', 'richtlinie', 'verordnung', 'entscheidung', 'beschluss'):
        if k in a:
            return k
    return None


def finde(text):
    """Liste (start, ende, zitat, celex, art)."""
    out = []
    for m in ZITAT.finditer(text):
        tb = typbasis(m.group('art'))
        g = m.groupdict()
        if g.get('b1'):
            c = celex(m.group('art'), tb, g['b1'], g['b2'], 'B', g['orgc'])
        else:
            if not (g.get('orga') or g.get('orgb')):
                continue
            c = celex(m.group('art'), tb, g['a1'], g['a2'], 'A', g.get('orga') or g.get('orgb'))
        if c:
            out.append((m.start(), m.end(), m.group(0), c, tb))
        pos = m.end()
        while True:
            f = FOLGE.match(text, pos)
            if not f:
                break
            fg = f.groupdict()
            if fg.get('fb1'):
                c = celex(None, tb, fg['fb1'], fg['fb2'], 'B', fg['forgc'])
            elif fg.get('forga') or fg.get('forgb'):
                c = celex(None, tb, fg['fa1'], fg['fa2'], 'A', fg.get('forga') or fg.get('forgb'))
            else:
                break
            if c:
                out.append((f.start(), f.end(), re.sub(r'^\W*(?:und|oder|sowie|bzw\.)?\s*(?:der\s+)?', '', f.group(0)), c, tb))
            pos = f.end()
    return out


def cellar(celexe):
    pfad = os.path.join(CACHE, 'cellar.json')
    cache = json.load(open(pfad)) if os.path.exists(pfad) else {}
    offen = sorted(c for c in celexe if c not in cache)
    for i in range(0, len(offen), 150):
        teil = offen[i:i + 150]
        werte = ' '.join(f'"{c}"^^xsd:string' for c in teil)
        q = f'''PREFIX cdm: <http://publications.europa.eu/ontology/cdm#>
PREFIX xsd: <http://www.w3.org/2001/XMLSchema#>
SELECT ?celex ?inforce ?end ?rep ?titel WHERE {{
  VALUES ?celex {{ {werte} }}
  ?w cdm:resource_legal_id_celex ?celex .
  OPTIONAL {{ ?w cdm:resource_legal_in-force ?inforce }}
  OPTIONAL {{ ?w cdm:resource_legal_date_end-of-validity ?end }}
  OPTIONAL {{ ?n cdm:resource_legal_repeals_resource_legal ?w . ?n cdm:resource_legal_id_celex ?rep }}
}}'''
        url = SPARQL + '?' + urllib.parse.urlencode({'query': q})
        req = urllib.request.Request(url, headers={'Accept': 'application/sparql-results+json', 'User-Agent': UA})
        for versuch in range(3):
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    d = json.load(r)
                break
            except Exception as e:  # höflich: warten und erneut
                print('cellar', e)
                time.sleep(10 * (versuch + 1))
        else:
            raise SystemExit('CELLAR nicht erreichbar')
        for c in teil:
            cache[c] = {'gefunden': False, 'inforce': [], 'ende': [], 'aufgehoben_durch': []}
        for b in d['results']['bindings']:
            e = cache[b['celex']['value']]
            e['gefunden'] = True
            for k, f in (('inforce', 'inforce'), ('ende', 'end'), ('aufgehoben_durch', 'rep')):
                v = b.get(f, {}).get('value')
                if v and v not in e[k]:
                    e[k].append(v)
        json.dump(cache, open(pfad, 'w'), indent=0)
        print('cellar', i + len(teil), '/', len(offen))
        time.sleep(1)
    return cache


def nachfolger(c, cache, tiefe=0):
    """Letzter geltender Nachfolger über Aufhebungsketten."""
    e = cache.get(c) or {}
    reps = sorted(r for r in e.get('aufgehoben_durch', []) if r[5] in 'LRDF')
    if not reps or tiefe > 5:
        return c
    return nachfolger(reps[-1], cache, tiefe + 1)


def status(e):
    if not e or not e['gefunden']:
        return 'unbekannt'
    if '1' in e['inforce'] or 'true' in e['inforce']:
        return 'ja'
    if e['inforce']:
        return 'nein'
    return 'unbekannt'


TITELLISTE = re.compile(r'zur (?:Änderung|Aufhebung)|(?:anschließenden|und) Aufhebung|zur Ersetzung|zur (?:Durchführung|Ergänzung|Anpassung)|für die Durchführung', re.I)


def im_titel(t, s):
    """Steht das Zitat in der Überschrift eines anderen Akts („… zur Aufhebung der Richtlinie 95/46/EG (ABl. …)“)?
    Dann nennt es den alten Akt nur als Gegenstand der Aufhebung oder Änderung, verweist aber nicht auf ihn."""
    k = max(t.rfind('ABl', 0, s), t.rfind('BGBl', 0, s),
            max((m.end() for m in re.finditer(r'(?<!Nr)(?<!Abs)(?<!Art)(?<!S)\. (?=[A-ZÄÖÜ(])', t[:s])), default=-1))
    seg = t[max(k, s - 700, 0):s]
    return bool(TITELLISTE.search(seg))


def eurlex(c):
    return f'https://eur-lex.europa.eu/legal-content/DE/ALL/?uri=CELEX:{c}'


def main():
    stellen = []
    for g in gesetze():
        for n in g['normen']:
            if n['status'] != 'geltend':
                continue
            for a in n['absaetze']:
                if a.get('weggefallen'):
                    continue
                t = a['text']
                for s, e, z, c, tb in finde(t):
                    umg = t[max(0, s - 200):e + 200]
                    stellen.append({'g': g, 'n': n, 'absatz': a.get('nr'), 'zitat': z, 'celex': c,
                                    'ctx': ausschnitt(t, s, e),
                                    'hist': bool(HIST.search(t[e:e + 160])) or bool(HIST.search(t[max(0, s - 60):s])),
                                    'umsetzung': bool(UMSETZ.search(t[max(0, s - 160):s])),
                                    'aender': bool(AENDER.search(t[max(0, s - 90):s])),
                                    'titel': im_titel(t, s),
                                    'vorspann': n['id'].rsplit('/', 1)[-1] in ('vorspann', 'eingangsformel')})
    alle = sorted({s['celex'] for s in stellen})
    print('Zitatstellen', len(stellen), 'Akte', len(alle))
    cache = cellar(alle)
    # zweite Runde: Nachfolger nachladen
    nach = {r for c in alle for r in cache[c]['aufgehoben_durch']}
    cache = cellar(nach | set(alle))
    nach2 = {r for c in nach for r in cache[c]['aufgehoben_durch']}
    cache = cellar(nach2 | nach | set(alle))

    # je Akt
    proakt = collections.defaultdict(list)
    for s in stellen:
        proakt[s['celex']].append(s)
    with open(os.path.join(HIER, 'eu-akte.tsv'), 'w') as f:
        f.write('zitat\tcelex\tin_kraft\tende_gueltigkeit\taufgehoben_durch\tletzter_nachfolger\tstellen\tgesetze\tquelle\n')
        for c in sorted(proakt, key=lambda c: -len(proakt[c])):
            e = cache.get(c)
            st = status(e)
            rep = ','.join(sorted(e['aufgehoben_durch'])) if e else ''
            ende = ','.join(sorted(x for x in (e or {}).get('ende', []) if x != '9999-12-31'))
            nf = nachfolger(c, cache) if rep else ''
            f.write('\t'.join([proakt[c][0]['zitat'], c, st, ende, rep, nf if nf != c else '',
                               str(len(proakt[c])), str(len({s['g']['id'] for s in proakt[c]})),
                               eurlex(c)]) + '\n')

    # Befunde: Zitate auf nicht mehr geltende Akte
    zeilen = []
    zaehl = collections.Counter()
    for s in stellen:
        e = cache.get(s['celex'])
        if status(e) != 'nein':
            continue
        rep = sorted(e['aufgehoben_durch'])
        nf = nachfolger(s['celex'], cache) if rep else None
        art = ('titel' if s['titel'] else 'aenderungsangabe' if s['aender'] else 'umsetzungshinweis' if s['vorspann'] else 'historisch' if s['hist'] else 'umsetzungshinweis' if s['umsetzung'] else 'regel')
        zaehl[(s['g']['id'], art)] += 1
        notiz = (f"EU-Akt {s['celex']} gilt laut CELLAR nicht mehr"
                 + (f"; aufgehoben durch {', '.join(rep)}" if rep else '; ohne Aufhebungsakt in CELLAR (Ablauf oder Befristung)')
                 + (f"; letzter Nachfolger {nf}" if nf and nf != s['celex'] else '')
                 + f"; Zitatart: {art}. Aufhebende EU-Akte erklären Verweise auf den alten Akt meist ausdrücklich als Verweise auf den neuen "
                   "(Entsprechungstabelle im Anhang): dann ist der Verweis überholt, nicht ins Leere gehend.")
        zeilen.append({'id': '', 'code': 'V04', 'ort': s['n']['id'], 'absatz': s['absatz'], 'zitat': s['ctx'],
                       'ziel': f"eu/{s['celex']}", 'stufe': 'kandidat', 'beleg': beleg(s['g'], s['n']),
                       'notiz': notiz, 'vorschlag': (f"Verweis auf {nf} umstellen" if nf and nf != s['celex'] and art == 'regel' else ''),
                       'art': art, 'celex': s['celex'], 'aufgehoben_durch': rep, 'nachfolger': nf})
    zeilen.sort(key=lambda z: (z['ort'], z['celex']))
    for i, z in enumerate(zeilen, 1):
        z['id'] = f'V04-{i:06d}'
    schreibe_jsonl(os.path.join(BEFUNDE, 'V04.jsonl'), zeilen)
    os.makedirs(os.path.join(HIER, 'zaehlung'), exist_ok=True)
    proges = collections.defaultdict(collections.Counter)
    for (g, art), v in zaehl.items():
        proges[g][art] += v
    with open(os.path.join(HIER, 'zaehlung', 'V04.tsv'), 'w') as f:
        f.write('gesetz\tregel\taenderungsangabe\tumsetzungshinweis\thistorisch\ttitel\tsumme\n')
        for g in sorted(proges, key=lambda g: -sum(proges[g].values())):
            c = proges[g]
            f.write(f"{g}\t{c['regel']}\t{c['aenderungsangabe']}\t{c['umsetzungshinweis']}\t{c['historisch']}\t{c['titel']}\t{sum(c.values())}\n")
    tv = os.path.join(CACHE, 'eu_typvarianten.json')
    if os.path.exists(tv):
        tv = json.load(open(tv))
        with open(os.path.join(HIER, 'eu-zitatfehler.tsv'), 'w') as f:
            f.write('zitat\tcelex_gelesen\tin_cellar_vorhanden\tort\tausschnitt\n')
            for c in sorted(proakt):
                if status(cache.get(c)) == 'unbekannt':
                    for s in proakt[c]:
                        f.write('\t'.join([s['zitat'], c, ','.join(tv.get(c, [])) or 'keine Variante', s['n']['id'], s['ctx']]) + '\n')
    st = collections.Counter(status(cache.get(c)) for c in proakt)
    print('Akte nach Status', dict(st))
    print('V04 Kandidaten', len(zeilen), collections.Counter(z['art'] for z in zeilen), 'Gesetze', len(proges))


if __name__ == '__main__':
    main()
