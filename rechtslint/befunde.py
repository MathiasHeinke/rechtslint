"""Befunde der Klassen V01, V02, V05, V06, T01 bis T05 aus den gebauten Daten (V06, T04, T05 in struktur.py).

Je Klasse:
  befunde/<code>.jsonl            Kandidaten (Maschine) und gelesene Fälle
  befunde/<code>-gefiltert.jsonl  vom Filter markierte Fälle mit Grund (nicht gelöscht)
  befunde/<code>-zahlen.json      Zahlen vor und nach Filter, Stichprobenstand
Urteile aus befunde/stichproben/<code>.tsv werden über den Schlüssel übernommen:
echt -> stufe gelesen, historisch/lesefehler -> stufe verworfen.
"""
import collections
import csv
import glob
import json
import os
import re

from . import struktur
from .korpus import absatz_nummern

# Prüfstufe je Code (PLAN.md, Fehlercodes): Verweise L1, Daten L2, Zählung und Grammatik L1
PRUEFSTUFE = {'V01': 'L1', 'V02': 'L1', 'V05': 'L1', 'V06': 'L1', 'T01': 'L2', 'T02': 'L1', 'T03': 'L1', 'T04': 'L1', 'T05': 'L0'}
WEG_TITEL = re.compile(r'weggefallen|aufgehoben')

from .namen import MONATE

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BEFUNDE = os.path.join(WURZEL, 'befunde')
GII = 'https://www.gesetze-im-internet.de/'

UEBERGANG = re.compile(r'Übergang|Überleitung|Anwendungs(?:vorschrift|regel|bestimmung)|Fortgeltung|Bestandsschutz|'
                       r'Inkrafttreten|Außerkrafttreten|Schlussvorschrift|Schlußvorschrift|Weitergeltung|Altf[äa]ll', re.I)
BERLIN = re.compile(r'Berlin')
TARIF = re.compile(r'Tarifvertrag')
UEBERLEITUNG = re.compile(r'Überleitungsgesetz')
# Ein Gesetz, dessen prüfbare Verweise zu einem Viertel oder mehr ins Leere gehen, ist erledigt
# (Rentenanpassungs-, Änderungs- und Überleitungsgesetze): Einzelfunde dort sind Geschichte, kein Fehler.
ERLEDIGT_ANTEIL = 0.25
ERLEDIGT_MIN = 3
EINFUEHRUNG = re.compile(r'Einführung(?:sgesetz)?\b|Einführung (?:de[rs]|zum)', re.I)
JAHRESGLIED = re.compile(r'(.+)_(\d{4})')
SONDERTEIL = re.compile(r'^(?:anlage|anhang|muster|tabelle|verzeichnis|inhaltsuebersicht|inhaltsverzeichnis|formblatt|anhang-ev)')


def beleg(G, N):
    slug = N['id'].rsplit('/', 1)[1].split('~')[0]
    base = GII + G['gii'] + '/'
    m = re.fullmatch(r'(\d+[a-z]*)', slug)
    if m:
        return f'{base}__{m.group(1)}.html'
    m = re.fullmatch(r'art-(\d+[a-z]*)-(\d+[a-z]*)', slug)
    if m:
        return f'{base}art_{m.group(1)}__{m.group(2)}.html'
    m = re.fullmatch(r'art-(\d+[a-z]*)', slug)
    if m:
        return f'{base}art_{m.group(1)}.html'
    m = re.fullmatch(r'(anlage|anhang)-(.+)', slug)
    if m:
        return f'{base}{m.group(1)}_{m.group(2).replace("-", "_")}.html'
    return base + 'index.html'


def zitat(text, von, bis, vor=70, nach=70):
    a = max(0, von - vor)
    b = min(len(text), bis + nach)
    s = text[a:b]
    if a > 0:
        s = s.split(' ', 1)[-1]
    if b < len(text):
        s = s.rsplit(' ', 1)[0]
    return ' '.join(s.replace('\n', ' / ').split())


def tage(m, j):
    if m == 2:
        return 29 if (j % 4 == 0 and j % 100 != 0) or j % 400 == 0 else 28
    return 30 if m in (4, 6, 9, 11) else 31


DATUM_WORT = re.compile(r'\b(\d{1,2})\.\s*(' + '|'.join(MONATE) + r')\s+(\d{4})\b', re.I)
DATUM_ZAHL = re.compile(r'(?<![\d.])(\d{1,2})\.(\d{1,2})\.(\d{4})(?![\d])')
DOPPELT = re.compile(r'(?<![\wäöüßÄÖÜ-])([A-Za-zÄÖÜäöüß]{2,}) \1(?![\wäöüßÄÖÜ-])')
DOPPELT_OK = {'der', 'die', 'das', 'den', 'dem', 'des', 'deren', 'dessen', 'denen', 'sie', 'Sie', 'es', 'er', 'wir',
              'ihr', 'ihm', 'ihn', 'ihnen', 'was', 'wer', 'zu', 'ein', 'eine', 'einer', 'einem', 'einen', 'eines'}
# Großgeschriebene Doppelungen sind im Deutschen fast immer gewollt („in dem Gesamtbetrag der Einkünfte
# Einkünfte aus …“, „die Bezeichnungen Bezeichnungen der Lebensmittel sind“). Ausnahme: Einheiten.
DOPPELT_GROSS_FEHLER = {'Euro', 'Prozent', 'Deutsche'}
# Doppelter Absatzbezug „§ 1516 Abs. 2 Absatz 2 Satz 2“ (BGB § 1517) oder fehlender Satzpunkt
# „nach § 5 Abs. 2 Absatz 1 Nr. 6 bis 29 und Absatz 2 gelten“ (JArbSchG § 58): zwei Absatzangaben hintereinander
ABS_DOPPELT = re.compile(r'\b(?:Abs\.|Absatz)\s*\d+[a-z]?\s+(?:Abs\.|Absatz)\s*\d+[a-z]?\b')
# Wer einen Fund zuerst gemeldet hat, wenn nicht wir (Ort -> Hinweis)
FINDER = {'bund/bgb/1517': 'zuerst gefunden von Lukas Kawerau (lean4germanlaw)'}
# Zweite Lesungen der Hauptsitzung: pruefungen/gegenlesen/<datum>/urteile.jsonl
GEGENLESEN = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'pruefungen', 'gegenlesen')


PARTIZIP = re.compile(r'\b[a-zäöüß]{2,}(?:t|en|end)(?:e|en|er|es|em)\b')
KEIN_PARTIZIP = {'unter', 'hinter', 'weiter', 'später', 'mittlere', 'untere', 'obere', 'letzte', 'erste', 'ersten', 'letzten'}


def attribut_folgt(rest):
    """„auf auf Ebene der Gruppe aggregierter Basis“, „für für Honigpflanzen genutztes Land“: die zweite
    Präposition gehört zu einem vorangestellten Partizipialattribut, die Doppelung ist gewollt."""
    seg = re.split(r'[,;.:/]', rest, 1)[0]
    return any(w not in KEIN_PARTIZIP for w in PARTIZIP.findall(seg))


def abgeloest(G, alle_gii):
    """Glied einer Jahresreihe (rwbestv_2019 neben rwbestv_2026): die ältere Fassung ist abgelöst."""
    m = JAHRESGLIED.fullmatch(G['gii'])
    return bool(m) and any(f'{m.group(1)}_{j}' in alle_gii for j in range(int(m.group(2)) + 1, 2100))


def _gesetz_befunde(G, alle_gii=frozenset()):
    """-> dict code -> Liste (befund, gefiltert_grund|None)"""
    out = collections.defaultdict(list)
    jahresglied_alt = abgeloest(G, alle_gii)
    einfuehrung = bool(EINFUEHRUNG.match(G['titel'] or '')) or (G['titel'] or '').startswith('Gesetz, betreffend die Einführung')
    gl_titel = {x['id']: x['titel'] or '' for x in G['gliederung']}
    gii_ok = True
    pruefbar = tot = 0
    for N in G['normen']:
        for v in N['verweise']:
            if v['art'] in ('intern', 'extern') and v['ergebnis'] in ('ok', 'weggefallen', 'fehlt') and not v['historisch']:
                pruefbar += 1
                tot += v['ergebnis'] != 'ok'
    erledigt = tot >= ERLEDIGT_MIN and tot >= ERLEDIGT_ANTEIL * pruefbar
    for N in G['normen']:
        if N['status'] != 'geltend':
            continue
        slug = N['id'].rsplit('/', 1)[1]
        ueb = einfuehrung or any(UEBERGANG.search(t or '') for t in (N['titel'], N['bez'], gl_titel.get(N.get('gliederung'))))
        texte = {a['nr']: a for a in N['absaetze']}
        tarif = bool(TARIF.search(N['titel'] or ''))   # Anlage „Auszug aus dem Tarifvertrag …“: Zählung des Tarifvertrags
        bel = beleg(G, N)
        gesehen = {}
        out['V06'].extend(struktur.v06(G, N, bel))
        # ---- Verweise
        for v in N['verweise']:
            code = None
            if v.get('v05') and v['art'] in ('intern', 'extern'):
                code = 'V05'
            elif v['ergebnis'] == 'weggefallen' and v['art'] in ('intern', 'extern'):
                code = 'V01'
            elif v['ergebnis'] == 'fehlt' and v['art'] in ('intern', 'extern'):
                code = 'V02'
            if not code:
                continue
            A = texte[v['absatz']]
            key = (code, N['id'], v['absatz'], v['ziel'], v['ziel_absatz'])
            if key in gesehen:
                gesehen[key]['anzahl'] += 1
                continue
            b = {'code': code, 'ort': N['id'], 'absatz': v['absatz'],
                 'zitat': zitat(A['text'], v['von'], v['bis']), 'ziel': v['ziel'], 'ziel_absatz': v['ziel_absatz'],
                 'stufe': 'kandidat', 'beleg': bel, 'notiz': '', 'vorschlag': '',
                 'roh': v['roh'], 'art': v['art'], 'anzahl': 1}
            if v.get('fehlende_absaetze'):
                b['fehlende_absaetze'] = v['fehlende_absaetze']   # „§ 57 Absatz 2, 3 oder 5“: alle, nicht nur der erste
            if v.get('nur_absatz'):
                b['ebene'] = 'absatz-intern'
            elif v['ziel_absatz'] and v.get('fehlt_ebene', 'absatz') == 'absatz':
                b['ebene'] = 'absatz'
            else:
                b['ebene'] = 'norm'
            if code == 'V05':
                b['notiz'] = ('Vollzitat vom ' + v['v05'] + ', das Ziel ist jünger') if v['v05'] != 'aelter' else \
                    'zitierendes Gesetz ist älter als die Neufassung gleichen Namens; Ziel dort ' + (
                        'ohne Absatzzählung, der zitierte Absatz 1 stammt aus der alten Fassung' if v.get('absatz1_ohne_zaehlung')
                        else 'vorhanden, gemeint ist aber das alte Gesetz' if v.get('v05_ziel_vorhanden')
                        else v['ergebnis'])
            if ueb:
                b['uebergang'] = True
            if v.get('bereichsgrenze'):
                b['bereichsgrenze'] = True
            if v['historisch']:
                grund = v.get('grund')
            elif tarif or (v.get('ohne_name') and TARIF.search(A['text'])):
                grund = 'tarifvertrag'
            elif BERLIN.search(A['text']) and UEBERLEITUNG.search(A['text']):
                grund = 'berlin-klausel'
            elif jahresglied_alt:
                grund = 'abgeloeste-jahresfassung'
            elif erledigt:
                grund = 'erledigtes-gesetz'
            elif ueb:
                grund = 'uebergangsvorschrift'
            else:
                grund = None
            gesehen[key] = b
            out[code].append((b, grund))
        # ---- T01 unmögliche Daten
        for A in N['absaetze']:
            t = A['text']
            for rx, wort in ((DATUM_WORT, True), (DATUM_ZAHL, False)):
                for m in rx.finditer(t):
                    d, mo, j = int(m.group(1)), (MONATE[m.group(2).lower()] if wort else int(m.group(2))), int(m.group(3))
                    if not 1 <= mo <= 12 or j < 1800 or j > 2200:
                        continue
                    if 1 <= d <= tage(mo, j):
                        continue
                    b = {'code': 'T01', 'ort': N['id'], 'absatz': A['nr'], 'zitat': zitat(t, m.start(), m.end()),
                         'ziel': None, 'stufe': 'kandidat', 'beleg': bel, 'notiz': f'Datum „{m.group(0)}“ gibt es nicht',
                         'vorschlag': '', 'treffer': m.group(0)}
                    out['T01'].append((b, None))
        # ---- T02 doppelte Wörter, ohne Tabellen und Anlagen
        if not SONDERTEIL.match(slug):
            for A in N['absaetze']:
                if A.get('tabelle'):
                    continue
                for zeile in A['text'].split('\n'):
                    if ' | ' in zeile:
                        continue
                    for m in DOPPELT.finditer(zeile):
                        if m.group(1) in DOPPELT_OK or m.group(1).lower() in DOPPELT_OK:
                            continue
                        if m.group(1)[0].isupper() and m.group(1) not in DOPPELT_GROSS_FEHLER:
                            continue
                        grund = 'partizipialattribut' if m.group(1).islower() and attribut_folgt(zeile[m.end():]) else None
                        pos = A['text'].find(zeile) + m.start()
                        b = {'code': 'T02', 'ort': N['id'], 'absatz': A['nr'], 'zitat': zitat(A['text'], pos, pos + len(m.group(0)), 50, 50),
                             'ziel': None, 'stufe': 'kandidat', 'beleg': bel, 'notiz': f'„{m.group(0)}“',
                             'vorschlag': f'„{m.group(1)}“', 'treffer': m.group(0)}
                        out['T02'].append((b, grund))
                for m in ABS_DOPPELT.finditer(A['text']):
                    b = {'code': 'T02', 'ort': N['id'], 'absatz': A['nr'], 'zitat': zitat(A['text'], m.start(), m.end(), 50, 50),
                         'ziel': None, 'stufe': 'kandidat', 'beleg': bel,
                         'notiz': f'zwei Absatzangaben hintereinander: „{m.group(0)}“', 'vorschlag': '', 'treffer': m.group(0)}
                    out['T02'].append((b, None))
        # ---- T03 Absatzzählung innerhalb der Norm
        nrs = [x for a in N['absaetze'] for x in absatz_nummern(a)]
        if len(nrs) >= 2 and not SONDERTEIL.match(slug) and not slug.startswith(('formblatt', 'eingangsformel')):
            zahlen = [int(re.match(r'\d+', x).group()) for x in nrs]
            dopp = sorted({x for x in nrs if nrs.count(x) > 1})
            haupt = sorted({z for z, x in zip(zahlen, nrs) if x.isdigit()})
            fehlend = [k for k in range(1, max(zahlen) + 1) if k not in set(zahlen)] if haupt else []
            rueck = any(b < a for a, b in zip(zahlen, zahlen[1:]))
            probleme = []
            if dopp:
                probleme.append('Absatz doppelt: ' + ', '.join(f'({x})' for x in dopp))
            if fehlend:
                probleme.append('Absatz fehlt: ' + ', '.join(f'({k})' for k in fehlend))
            if rueck and not dopp:
                probleme.append('Absätze nicht aufsteigend: ' + ' '.join(f'({x})' for x in nrs))
            if probleme:
                b = {'code': 'T03', 'ort': N['id'], 'absatz': None, 'zitat': ' '.join(f'({x})' for x in nrs),
                     'ziel': None, 'stufe': 'kandidat', 'beleg': bel, 'notiz': '; '.join(probleme), 'vorschlag': '',
                     'ebene': 'absatz', 'treffer': '; '.join(probleme)}
                out['T03'].append((b, None))
    # ---- T03 Normzählung im Gesetz: doppelte Bezeichnungen und Lücken
    basis = collections.Counter()
    status = collections.defaultdict(list)
    anhang = 0   # Anlagen zählen unter jedem „Anhang“ neu (LwAltschV)
    for N in G['normen']:
        s = N['id'].rsplit('/', 1)[1].split('~')[0]
        if N['bez'].startswith('Anhang'):
            anhang += 1
        if s.startswith('anlage-') and N['bez'].startswith('Anlage'):
            s = f'{s}#{anhang}'
        if re.fullmatch(r'\d+[a-z]*|art-\d+[a-z]*(?:-\d+[a-z]*)?|anlage-[a-z0-9-]+#\d+', s) and re.match(r'(?:§|Art|Anlage)', N['bez']):
            basis[s] += 1
            status[s].append(N['status'])
    # Mantelgesetze zählen je Abschnitt neu (VerkFinG: Abschnitt II bis VI je mit Art 1 ff.).
    # Eine Doppelung zählt nicht, wenn jede Fundstelle in einem eigenen Abschnitt liegt, der mit § 1 oder Art 1 beginnt.
    erste = {N.get('gliederung') for N in G['normen']
             if N['id'].rsplit('/', 1)[1].split('~')[0] in ('1', 'art-1') or (N.get('bereich') or {}).get('von') in ('1', 'art-1')}
    for k, n in basis.items():
        s = k.split('#')[0]
        orte = [N.get('gliederung') for N in G['normen'] if N['id'].rsplit('/', 1)[1].split('~')[0] == s]
        if len(set(orte)) == len(orte) and all(o and o in erste for o in orte):
            continue
        if n > 1 and status[k].count('geltend') > 1:
            N = next(N for N in G['normen'] if N['id'].rsplit('/', 1)[1].split('~')[0] == s)
            b = {'code': 'T03', 'ort': N['id'], 'absatz': None, 'zitat': f'{N["bez"]} kommt {n}-mal vor',
                 'ziel': None, 'stufe': 'kandidat', 'beleg': beleg(G, N), 'notiz': f'{N["bez"]} {n}-mal geltend im selben Gesetz',
                 'vorschlag': '', 'ebene': 'norm', 'treffer': f'doppelt {s}'}
            out['T03'].append((b, None))
    benutzt = {N.get('gliederung') for N in G['normen']}
    for art in (False, True):
        nums = {}
        for s in basis:
            m = re.fullmatch(r'art-(\d+)[a-z]*' if art else r'(\d+)[a-z]*', s)
            if m:
                nums[int(m.group(1))] = s
        bereiche = set()
        for N in G['normen']:
            b = N.get('bereich')
            if b and b['von'].startswith('art-') == art:
                a = int(re.match(r'\d+', b['von'][4:] if art else b['von']).group())
                z = int(re.match(r'\d+', b['bis'][4:] if art else b['bis']).group())
                if z - a < 10000:
                    bereiche.update(range(a, z + 1))
        alle = set(nums) | bereiche
        if len(nums) < 3:
            continue
        hoch = max(alle)
        fehlend = [k for k in range(1, hoch + 1) if k not in alle]
        if not fehlend or len(fehlend) > 0.1 * hoch:
            continue   # lückenhafte Veröffentlichung, keine Zählfrage
        # Eine zusammenhängende Lücke ist ein Befund. Liegt zwischen den Nachbarn ein leerer Abschnitt
        # „(weggefallen)“ (StPO Dritter Abschnitt, BeamtVG Abschnitt 12), ist die Lücke erklärt.
        luecken = []
        for k in fehlend:
            if luecken and luecken[-1][1] == k - 1:
                luecken[-1][1] = k
            else:
                luecken.append([k, k])
        for von, bis in luecken:
            vor = max((x for x in nums if x < von), default=None)
            N0 = next((N for N in G['normen'] if vor is not None and N['id'].rsplit('/', 1)[1].split('~')[0] == nums[vor]), G['normen'][0])
            nach = min(x for x in alle if x > bis)
            N1 = next((N for N in G['normen'] if N['id'].rsplit('/', 1)[1].split('~')[0] == nums.get(nach)), None)
            g0, g1 = N0.get('gliederung') or '', (N1 or {}).get('gliederung') or ''
            if g0 and g1 and any(g0 < gl['id'] < g1 and gl['id'] not in benutzt and WEG_TITEL.search(gl.get('titel') or '')
                                 for gl in G.get('gliederung', [])):
                continue
            p = 'Art' if art else '§'
            bez = f'{p} {von}' if von == bis else f'{"Art" if art else "§§"} {von} bis {bis}'
            b = {'code': 'T03', 'ort': f'{G["id"]}/{"art-" if art else ""}{von}', 'absatz': None,
                 'zitat': f'nach {N0["bez"]} folgt {p} {nach}',
                 'ziel': None, 'stufe': 'kandidat', 'beleg': G['quelle'], 'notiz': f'{bez} fehlt in der Zählung, ohne Platzhalter „(weggefallen)“',
                 'vorschlag': '', 'ebene': 'norm', 'treffer': f'luecke {p} {von}'}
            out['T03'].append((b, None))
    # ---- T04 Inhaltsübersicht, T05 Vermerke der Konsolidierung
    out['T04'].extend(struktur.t04(G, beleg))
    out['T05'].extend(struktur.t05(G))
    return out


def schluessel(b):
    if b['code'].startswith('V'):
        return f"{b['ort']}|{b['absatz']}|{b['ziel']}|{b['ziel_absatz']}"
    return f"{b['ort']}|{b['absatz']}|{b.get('treffer', '')}"


def lies_urteile(code):
    """Urteile aller Runden (<code>-runde*.tsv, dann <code>.tsv; spätere überschreiben frühere)."""
    d = os.path.join(BEFUNDE, 'stichproben')
    pfade = sorted(glob.glob(os.path.join(d, f'{code}-runde*.tsv'))) + [os.path.join(d, f'{code}.tsv')]
    out = {}
    for p in pfade:
        if os.path.exists(p):
            with open(p, encoding='utf-8') as f:
                out.update({r['schluessel']: r for r in csv.DictReader(f, delimiter='\t') if r.get('urteil')})
    return out


def zweite_lesungen():
    """Bestätigte zweite Lesungen mit geprüfter Herkunft: Ort -> [Urteil]."""
    out = collections.defaultdict(list)
    for p in sorted(glob.glob(os.path.join(GEGENLESEN, '*', 'urteile.jsonl'))):
        with open(p, encoding='utf-8') as f:
            for z in f:
                if z.strip():
                    u = json.loads(z)
                    if u.get('stufe') == 'bestaetigt' and u.get('herkunft') in ('gesetzblatt', 'konsolidierung'):
                        out[u['ort']].append(u)
    return out


ART_DER_LESUNG = {'V': ('toter_verweis',), 'T': ('redaktionsfehler',)}


def passt(b, u):
    """Gehört die zweite Lesung zu diesem Befund? Art des Mangels und zitierte Stelle müssen passen
    (das bestätigte Datum in LNGG § 13 ist ein T01, nicht der Verweis „§§ 3 bis 10“ daneben)."""
    art = (u.get('zweite_lesung') or {}).get('art')
    if art and art not in ART_DER_LESUNG.get(b['code'][0], ()):
        return False
    a = re.sub(r'[^0-9a-zäöüß]+', '', (u.get('zweite_lesung') or {}).get('stelle', '').lower())
    z = re.sub(r'[^0-9a-zäöüß]+', '', b.get('treffer', '').lower()) or re.sub(r'[^0-9a-zäöüß]+', '', b['zitat'].lower())
    return bool(a and z and (z in a or a[:25] in re.sub(r'[^0-9a-zäöüß]+', '', b['zitat'].lower())))


def schreibe_befunde(gesetze, codes=('V01', 'V02', 'V05', 'V06', 'T01', 'T02', 'T03', 'T04', 'T05')):
    alle = collections.defaultdict(list)
    alle_gii = frozenset(G['gii'] for G in gesetze.values())
    for gid in sorted(gesetze):
        for code, lst in _gesetz_befunde(gesetze[gid], alle_gii).items():
            alle[code].extend(lst)
    os.makedirs(BEFUNDE, exist_ok=True)
    zusammen = {}
    zweite = zweite_lesungen()
    from .abgleich import zweitfund_schluessel, ist_zweitfund
    ihre = zweitfund_schluessel()   # abgeleitete Zuordnung zu lean-german-law, leer ohne pruefungen/abgleich-…/zuordnung.tsv
    for code in codes:
        lst = sorted(alle.get(code, []), key=lambda x: schluessel(x[0]))
        urteile = lies_urteile(code)
        kand, gef = [], []
        for b, grund in lst:
            b['schluessel'] = schluessel(b)
            b['pruefstufe'] = PRUEFSTUFE.get(code, 'L1')
            b.setdefault('herkunft', 'ungeprueft')   # geprüft wurde bisher nur an der Konsolidierung, nie am Gesetzblatt
            u = urteile.get(b['schluessel'])
            if u:
                b['stufe'] = 'gelesen' if u['urteil'] == 'echt' else 'verworfen'
                b['notiz'] = (u.get('notiz') or b['notiz']).strip()
                b['urteil'] = u['urteil']
                if u['urteil'] == 'gewollt historisch' and not grund:
                    grund = 'gewollt-historisch-gelesen'   # gelesen: der Verweis meint bewusst altes Recht
            if ihre and ist_zweitfund(b, ihre):
                b['zweitfund'] = 'lean-german-law'
            if b['ort'] in FINDER:
                b['finder'] = FINDER[b['ort']]
            for z in zweite.get(b['ort'], []):
                if passt(b, z):
                    b['stufe'] = 'bestaetigt'
                    b['herkunft'] = z['herkunft']
                    b['herkunft_beleg'] = z.get('herkunft_beleg', '')
                    b['zweite_lesung'] = (z.get('zweite_lesung') or {}).get('modell', '')
            if grund:
                b['filter'] = grund
                gef.append(b)
            else:
                kand.append(b)
        for i, b in enumerate(kand, 1):
            b['id'] = f'{code}-{i:06d}'
        for i, b in enumerate(gef, 1):
            b['id'] = f'{code}-F{i:05d}'
        for name, rows in ((code, kand), (code + '-gefiltert', gef)):
            with open(os.path.join(BEFUNDE, name + '.jsonl'), 'w', encoding='utf-8') as f:
                for b in rows:
                    f.write(json.dumps({'id': b.pop('id'), **b}, ensure_ascii=False) + '\n')
        z = {'code': code, 'vor_filter': len(lst), 'nach_filter': len(kand),
             'gefiltert_nach_grund': dict(collections.Counter(b['filter'] for b in gef)),
             'kandidaten_in_uebergangsvorschriften': sum(1 for b in kand if b.get('uebergang')),
             'kandidaten_an_bereichsgrenzen': sum(1 for b in kand if b.get('bereichsgrenze')),
             'stufen': dict(collections.Counter(b['stufe'] for b in kand)),
             'ebenen': dict(collections.Counter(b.get('ebene', '-') for b in kand))}
        with open(os.path.join(BEFUNDE, code + '-zahlen.json'), 'w', encoding='utf-8') as f:
            json.dump(z, f, ensure_ascii=False, indent=1)
        zusammen[code] = z
        print(f"{code}: {z['vor_filter']} vor Filter, {z['nach_filter']} Kandidaten, gefiltert {z['gefiltert_nach_grund']}")
    return zusammen
