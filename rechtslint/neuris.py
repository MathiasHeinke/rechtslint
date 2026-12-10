"""Zweitquelle: gelesene echte Befunde gegen NeuRIS prüfen.

NeuRIS (testphase.rechtsinformationen.bund.de) liefert konsolidierte Fassungen als LegalDocML. Die Testphase
enthält nur einen Teil des Bundesrechts (rund 5.500 Regelungen; ZPO, BGB, KWG fehlen). Geprüft wird je Befund:
- quelle: Steht der zitierte Satz in NeuRIS genauso in der Quellnorm?
- ziel:   Fehlt die Zielvorschrift (oder der Zielabsatz) auch in NeuRIS, oder ist sie dort weggefallen?
Ergebnis: befunde/stichproben/<code>-neuris.tsv. Nur Abgleich, keine Änderung der Befunde.
"""
import csv
import json
import os
import re
import xml.etree.ElementTree as ET

from .befunde import lies_urteile
from .stichprobe import hole, norm

BASIS = 'https://testphase.rechtsinformationen.bund.de'
HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VERZ = os.path.join(HIER, 'daten', 'neuris-verzeichnis.json')
STICH = os.path.join(HIER, 'befunde', 'stichproben')
WEG = re.compile(r'^\W*(?:weggefallen|aufgehoben)\W*$', re.I)


def verzeichnis():
    """Abkürzung -> [(Name, XML-Pfad, Rechtskraft, Datum)], einmal geholt und gespeichert."""
    if os.path.exists(VERZ):
        with open(VERZ, encoding='utf-8') as f:
            return json.load(f)
    out, seite = {}, 0
    while True:
        d = json.loads(hole(f'{BASIS}/v1/legislation?size=300&pageIndex={seite}'))
        for m in d['member']:
            i = m['item']
            xml = next((e['contentUrl'] for e in i.get('encoding', []) if e['encodingFormat'] == 'application/xml'), None)
            for abk in {i.get('abbreviation'), i.get('risAbbreviation')} - {None, ''}:
                out.setdefault(abk, []).append((i['name'], xml, i.get('legislationLegalForce'),
                                                i.get('exampleOfWork', {}).get('legislationDate')))
        seite += 1
        if seite * 300 >= d['totalItems'] or not d['member']:
            break
    with open(VERZ, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False)
    return out


def schluessel(num):
    """„§ 73“ -> „73“, „Artikel 5“ -> „art-5“, wie die Kennungen in daten/bund/."""
    m = re.match(r'\s*(§+|Art(?:ikel)?\.?)\s*(\d+)\s*([a-z]?)\b', num or '')
    if not m:
        return None
    return ('art-' if m.group(1).startswith('A') else '') + m.group(2) + m.group(3)


def lade(gesetz, V):
    """NeuRIS-Fassung zu einem Gesetz aus daten/bund/: {norm: [(absätze, text, weggefallen)]} oder None."""
    for abk in (gesetz.get('abk'), gesetz.get('amtabk')):
        treffer = [t for t in V.get(abk or '', []) if t[1]]
        if treffer:
            break
    else:
        return None
    treffer.sort(key=lambda t: (t[2] == 'InForce', t[3] or ''), reverse=True)
    roh = hole(BASIS + treffer[0][1])
    try:
        wurzel = ET.fromstring(roh.encode('utf-8'))
    except ET.ParseError:
        return None
    ns = {'akn': wurzel.tag.split('}')[0][1:]}

    def text(e):
        return ' '.join(''.join(e.itertext()).split())
    normen = {}
    for a in wurzel.iter('{%s}article' % ns['akn']):
        n = a.find('akn:num', ns)
        k = schluessel(text(n)) if n is not None else None
        if not k:
            continue
        absaetze = []   # (Absatznummer, weggefallen); '' = ohne Nummer; Doppelungen bleiben erhalten
        for p in a.findall('akn:paragraph', ns):
            pn = p.find('akn:num', ns)
            nr = text(pn).strip('()') if pn is not None else ''
            absaetze.append((nr, bool(WEG.match(text(p)[len(text(pn)) if pn is not None else 0:]))))
        rumpf = text(a)[len(text(n)):]
        kopf = a.find('akn:heading', ns)
        weg = bool(WEG.match(rumpf)) or (kopf is not None and bool(WEG.match(text(kopf))))
        normen.setdefault(k, []).append((absaetze, rumpf, weg))
    return normen


def gesetz_json(gid):
    with open(os.path.join(HIER, 'daten', 'bund', gid.split('/')[1] + '.json'), encoding='utf-8') as f:
        return json.load(f)


def pruefe_quelle(r, Q):
    if Q is None:
        return 'nicht in NeuRIS'
    slug = r['ort'].rsplit('/', 1)[1].split('~')[0]
    if slug not in Q:
        return 'Norm nicht in NeuRIS'
    probe = norm(r['zitat'])[:60]
    return 'gleich' if any(probe and probe in norm(t) for _, t, _ in Q[slug]) else 'abweichend'


def pruefe_ziel(r, Z):
    if Z is None:
        return 'nicht in NeuRIS'
    slug = r['ziel'].rsplit('/', 1)[1]
    if slug not in Z:
        return 'fehlt auch dort'
    absaetze, _, weg = Z[slug][0]
    if weg:
        return 'auch dort weggefallen'
    za = r.get('ziel_absatz')
    if za and za != 'None':
        weg_abs = [w for nr, w in absaetze if nr == za]
        if not weg_abs:
            return f'Absatz {za} fehlt auch dort'
        return f'Absatz {za} auch dort weggefallen' if all(weg_abs) else f'Absatz {za} dort vorhanden'
    return 'dort vorhanden'


def pruefe_t03(r, Q):
    if Q is None:
        return 'nicht in NeuRIS', ''
    slug = r['ort'].rsplit('/', 1)[1].split('~')[0]
    z = r['zitat']
    if 'mal vor' in z:
        n = len(Q.get(slug, []))
        return ('Doppelung auch dort' if n > 1 else f'dort {n}-mal'), ''
    if z.startswith('nach '):
        return ('Lücke auch dort' if slug not in Q else 'dort vorhanden'), ''
    if slug not in Q:
        return 'Norm nicht in NeuRIS', ''
    dort = ' '.join(f'({x})' if x else '(ohne Nummer)' for x, _ in Q[slug][0][0])
    nummern = ' '.join(f'({x})' for x, _ in Q[slug][0][0] if x)
    return ('Zählung gleich' if nummern == z else 'Zählung abweichend'), dort


def abgleich(codes=('V01', 'V02', 'V05', 'T03')):
    V = verzeichnis()
    cache = {}

    def fassung(gid):
        if gid not in cache:
            try:
                cache[gid] = lade(gesetz_json(gid), V)
            except FileNotFoundError:
                cache[gid] = None
        return cache[gid]
    for code in codes:
        urteile = lies_urteile(code)
        zeilen, gesehen = [], set()
        for datei in sorted(os.listdir(STICH)):
            if not re.fullmatch(rf'{code}(?:-runde\d+)?\.tsv', datei):
                continue
            with open(os.path.join(STICH, datei), encoding='utf-8') as f:
                for r in csv.DictReader(f, delimiter='\t'):
                    if r['schluessel'] in gesehen or urteile.get(r['schluessel'], {}).get('urteil') != 'echt':
                        continue
                    gesehen.add(r['schluessel'])
                    gid = '/'.join(r['ort'].split('/')[:2])
                    if code == 'T03':
                        ergebnis, dort = pruefe_t03(r, fassung(gid))
                        zeilen.append({'schluessel': r['schluessel'], 'ort': r['ort'], 'zitat': r['zitat'],
                                       'quelle': '', 'ziel': ergebnis, 'neuris': dort})
                    else:
                        zgid = '/'.join(r['ziel'].split('/')[:2])
                        zeilen.append({'schluessel': r['schluessel'], 'ort': r['ort'], 'zitat': r['zitat'][:160],
                                       'quelle': pruefe_quelle(r, fassung(gid)),
                                       'ziel': pruefe_ziel(r, fassung(zgid)), 'neuris': r['ziel'] + (f" Abs. {r['ziel_absatz']}" if r.get('ziel_absatz') not in (None, '', 'None') else '')})
        p = os.path.join(STICH, f'{code}-neuris.tsv')
        with open(p, 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=['schluessel', 'ort', 'zitat', 'quelle', 'ziel', 'neuris'], delimiter='\t')
            w.writeheader()
            w.writerows(zeilen)
        import collections
        print(code, len(zeilen), 'gelesene echte Fälle | Quelle', dict(collections.Counter(z['quelle'] for z in zeilen)),
              '| Ziel', dict(collections.Counter(z['ziel'] for z in zeilen)))
