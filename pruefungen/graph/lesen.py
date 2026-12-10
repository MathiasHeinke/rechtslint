"""Korpus einlesen für Strang C (Verschachtelung).

Eine Funktion, `lade_korpus()`, liefert alles, was der Graph braucht:

- Struktur je Norm (Wörter, Sätze, Absätze, Schachtelung, Ausnahmen) kommt immer aus dem
  XML von gesetze-im-internet.de, weil nur dort die Gliederung (DL-Ebenen, Satznummern)
  erhalten ist.
- Verweise kommen aus `daten/bund/<gesetz>.json` von Strang A, sobald es die Dateien gibt.
  Bis dahin aus einer eigenen Erkennung, die der Pilotlogik (`pilot/pilot.py`) folgt und nur
  eine Verbesserung hat: Aufzählungen wie „§ 64 oder § 65 des Einkommensteuergesetzes“
  erben das Zielgesetz des letzten Glieds, statt als interne Verweise zu gelten.

Nur Standardbibliothek.
"""
import collections
import glob
import json
import os
import re
import xml.etree.ElementTree as ET

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
XML_ORDNER = os.path.join(WURZEL, 'korpus', 'gii-daten', 'data', 'items')
DATEN_A = os.path.join(WURZEL, 'daten', 'bund')

WEG = re.compile(r'^\s*[\(\[]?\s*(weggefallen|aufgehoben|gestrichen|entfallen)\s*[\)\]]?\s*$', re.I)
ABSATZ_KOPF = re.compile(r'^\s*\((\d+[a-z]?)\)')

# Ausnahme-Marker. Die ersten fünf nennt der Auftrag, die übrigen sind gleichwertige
# Formeln, die im Bundesrecht häufig eine Ausnahme einleiten.
AUSNAHME = re.compile(
    r'\bes sei denn\b|\bsoweit (?:nicht|dies nicht|sie nicht|er nicht|es nicht)\b|\bsofern (?:nicht|dies nicht)\b|'
    r'\babweichend von\b|\bunbeschadet\b|\bvorbehaltlich\b|\bgilt nicht\b|\bgelten nicht\b|'
    r'\b(?:ist|sind) nicht anzuwenden\b|\bfindet keine Anwendung\b|\bfinden keine Anwendung\b|\bausgenommen\b',
    re.I)


import sys
sys.path.insert(0, WURZEL)
try:  # Kennungen gehören Strang A (Datenvertrag); dessen Funktionen benutzen, wenn vorhanden
    from rechtslint.kennung import gesetz_kennung, norm_slug as _norm_slug_a
except ImportError:  # pragma: no cover
    _norm_slug_a = None

    def gesetz_kennung(slug):
        return 'bund/' + re.sub(r'-{2,}', '-', slug.lower().replace('_', '-')).strip('-')

ART_CONTAINER = re.compile(r'^Art(?:ikel)?\s+(\d+[a-z]?|[IVXL]+)$')  # wie rechtslint/korpus.py


def norm_teil(bez):
    """'§ 60a' -> '60a', 'Art 20' -> 'art-20', 'Anlage 1' -> 'anlage-1'."""
    if _norm_slug_a:
        return _norm_slug_a(bez) or 'text'
    b = bez.strip()
    m = re.match(r'^§+\s*(\d+)\s*([a-z]{0,3})\b', b)
    if m:
        return f'{int(m.group(1))}{m.group(2).lower()}'
    m = re.match(r'^Art(?:ikel|\.)?\s*(\d+)\s*([a-z]{0,3})\b', b, re.I)
    if m:
        return f'art-{int(m.group(1))}{m.group(2).lower()}'
    s = re.sub(r'[^a-z0-9äöüß]+', '-', b.lower()).strip('-')
    return s or 'x'


def norm_typ(bez):
    if re.match(r'^§', bez):
        return 'paragraf'
    if re.match(r'^Art', bez, re.I):
        return 'artikel'
    if re.match(r'^Anl', bez, re.I):
        return 'anlage'
    return 'sonst'


class _Flach:
    """Ein Durchlauf durch <text>: flacher Text, Satzgrenzen, Struktur."""

    def __init__(self):
        self.teile = []
        self.dl_max = 0
        self.saetze_nummeriert = False
        self.absaetze = 0
        self.tabelle = False

    def lauf(self, e, dl=0):
        tag = e.tag
        if tag in ('Footnotes', 'Footnote', 'FnR', 'fussnoten'):
            if e.tail:
                self.teile.append(e.tail)
            return
        if tag == 'SUP' and e.get('class') == 'Rec':
            self.saetze_nummeriert = True
            self.teile.append('\x01')
            if e.tail:
                self.teile.append(e.tail)
            return
        if tag == 'P':
            self.teile.append('\x01')
            kopf = (e.text or '')
            if ABSATZ_KOPF.match(kopf):
                self.absaetze += 1
        if tag in ('table', 'TOC'):
            self.tabelle = True
        if tag == 'DL':
            dl += 1
            self.dl_max = max(self.dl_max, dl)
        if e.text:
            self.teile.append(e.text)
        for c in e:
            self.lauf(c, dl)
        if tag in ('P', 'BR', 'DT', 'DD', 'LA', 'entry', 'row', 'Title'):
            self.teile.append('\n')
        if e.tail:
            self.teile.append(e.tail)


def _norm_struktur(text_el):
    f = _Flach()
    if text_el is not None:
        f.lauf(text_el)
    roh = ''.join(f.teile)
    flach = re.sub(r'[ \t\r\f\v]+', ' ', roh.replace('\x01', ' ')).strip()
    saetze = [len(s.split()) for s in roh.split('\x01')]
    saetze = [n for n in saetze if n > 0]
    seg = [s for s in roh.split('\x01') if s.strip()]
    ausn = AUSNAHME.findall(flach)
    rueck = sum(1 for s in seg if len(AUSNAHME.findall(s)) >= 2)
    return flach, {
        'woerter': len(flach.split()),
        'saetze': len(saetze),
        'satz_mittel': round(sum(saetze) / len(saetze), 1) if saetze else 0,
        'satz_max': max(saetze) if saetze else 0,
        'absaetze': f.absaetze,
        'dl_tiefe': f.dl_max,
        'adresstiefe': (1 if f.absaetze else 0) + (1 if f.saetze_nummeriert else 0) + f.dl_max,
        'ausnahmen': len(ausn),
        'rueckausnahmen': rueck,
        'tabelle': f.tabelle,
    }


def _lies_xml(slug):
    fs = glob.glob(os.path.join(XML_ORDNER, slug, '*.xml'))
    if not fs:
        return None
    try:
        root = ET.parse(fs[0]).getroot()
    except ET.ParseError:
        return None
    G = {'slug': slug, 'id': gesetz_kennung(slug), 'abk': None, 'amtabk': None, 'titel': None,
         'kurz': None, 'ausfertigung': None, 'stand': '', 'normen': []}
    erste = True
    gesehen = collections.Counter()
    for n in root.iter('norm'):
        md = n.find('metadaten')
        if md is None:
            continue
        if erste:
            erste = False
            G['abk'] = (md.findtext('jurabk') or '').strip() or None
            G['amtabk'] = (md.findtext('amtabk') or '').strip() or None
            G['kurz'] = re.sub(r'\s+', ' ', ''.join(md.find('kurzue').itertext())).strip() if md.find('kurzue') is not None else None
            G['titel'] = re.sub(r'\s+', ' ', ''.join(md.find('langue').itertext())).strip() if md.find('langue') is not None else G['kurz']
            G['ausfertigung'] = (md.findtext('ausfertigung-datum') or '').strip() or None
            G['stand'] = ' '.join(''.join(s.itertext()) for s in md.iter('standkommentar'))
        bez = re.sub(r'\s+', ' ', (md.findtext('enbez') or '')).strip()
        if not bez or bez.lower().startswith('inhalt'):
            continue
        ge = md.find('gliederungseinheit')
        if ge is not None and bez.startswith('§') and ART_CONTAINER.match((ge.findtext('gliederungsbez') or '').strip()):
            bez = (ge.findtext('gliederungsbez') or '').strip() + ' ' + bez  # wie Strang A: „Art 229 § 6“
        bez = bez.replace('(XXXX) ', '')
        titel_el = md.find('titel')
        titel = re.sub(r'\s+', ' ', ''.join(titel_el.itertext())).strip() if titel_el is not None else ''
        flach, st = _norm_struktur(n.find('textdaten/text'))
        weg = bool(WEG.match(titel)) or bool(WEG.match(flach)) or (flach in ('', '-') and bool(WEG.match(titel)))
        teil = norm_teil(bez)
        gesehen[teil] += 1
        if gesehen[teil] > 1:
            teil = f'{teil}~{gesehen[teil]}'
        G['normen'].append({'id': f"{G['id']}/{teil}", 'teil': teil, 'bez': bez, 'titel': titel,
                            'typ': norm_typ(bez), 'status': 'weggefallen' if weg else 'geltend',
                            'text': flach, **st})
    return G


# ---------------------------------------------------------------- Verweise, Pilotlogik

_STUFE = (r'(?:Abs\.|Absatz|Absätze|Absatzes|Satz|Sätze|Satzes|Nr\.|Nummer|Nummern|Buchstabe|Buchstaben|Buchst\.|'
          r'Halbsatz|Alternative|Doppelbuchstabe|Unterabsatz)')
_WERT = r'(?:\d+[a-z]{0,2}|[a-z]{1,2}(?![a-zäöüß]))'
# Qualifizierer nach „§ n“: „Abs. 1 Satz 2 und 3, Nr. 4 Buchstabe a“, auch Zahlenlisten „§§ 116a, 123 und 124“
# und „in Verbindung mit Absatz 2“. Wird alles verbraucht, steht das Zielgesetz direkt dahinter.
QUAL = (r'(?:\s*' + _STUFE + r'\s*' + _WERT + r'\b'
        r'|\s*(?:,|und|oder|bis|sowie)\s*(?:' + _STUFE + r'\s*)?' + _WERT + r'\b'
        r'|\s*(?:in Verbindung mit|i\.\s?V\.\s?m\.)\s*' + _STUFE + r'\s*' + _WERT + r'\b)*')
REF = re.compile(r'§\s*(\d+)\s?([a-z]?)\b(' + QUAL + r')')
ABS1 = re.compile(r'(?:Abs\.|Absatz)\s*(\d+[a-z]?)')
EXT_NAME = re.compile(r'^\s*(?:des|der)\s+([A-ZÄÖÜ][\w\-äöüß]+(?:gesetz(?:buch)?e?s|ordnung|verordnung))\b')
EXT_ABK = re.compile(r'^\s*(?:des|der)?\s*([A-ZÄÖÜ][A-Za-zÄÖÜäöü]{0,12}[A-ZÄÖÜ][A-Za-zÄÖÜäöü]*|AO|ZPO|StPO|BGB|HGB|StGB)\b')
EXT_ANY = re.compile(r'^\s*(?:des|der|dieses|dieser|jenes|jener|a\.\s?F|aF\b|n\.\s?F|[A-ZÄÖÜ]{2,})')
HIST = re.compile(r'Fassung|geltend|a\.\s?F\.|bisherig|in der bis|am \d+\. \w+ \d{4}|vor dem \d|außer Kraft|aufgehoben|weggefallen|früher', re.I)
VERBINDER = re.compile(r'^\s*(?:,|und|oder|bis|sowie|sowie\s+nach|und\s+nach|oder\s+nach)?\s*$')


def _nominativ(w):
    w = w.lower().replace('ß', 'ss')
    for a, b in (('gesetzbuches', 'gesetzbuch'), ('gesetzbuchs', 'gesetzbuch'), ('gesetzes', 'gesetz'), ('gesetzs', 'gesetz')):
        if w.endswith(a):
            return w[:-len(a)] + b
    return w


def _verweise_eigen(gesetze):
    name_idx = collections.defaultdict(set)
    abk_idx = collections.defaultdict(set)
    for gid, G in gesetze.items():
        for t in (G['kurz'], G['titel']):
            if t and re.fullmatch(r'[A-ZÄÖÜ][\w\-äöüßÄÖÜ]+', t):
                name_idx[t.lower().replace('ß', 'ss')].add(gid)
        for a in (G['abk'], G['amtabk']):
            if a:
                abk_idx[a].add(gid)
    # Paragrafenindex je Gesetz: teil -> norm
    par = {gid: {n['teil']: n for n in G['normen'] if n['typ'] == 'paragraf'} for gid, G in gesetze.items()}
    bereich = collections.defaultdict(list)  # „§§ 3 bis 5 (weggefallen)“
    for gid, G in gesetze.items():
        for n in G['normen']:
            m = re.match(r'^§§\s*(\d+)\w*\s*(?:bis|und|,|-)\s*(\d+)', n['bez'])
            if m and n['status'] == 'weggefallen':
                bereich[gid].append((int(m.group(1)), int(m.group(2)), n['id']))
    zaehl = collections.Counter()
    for gid, G in gesetze.items():
        for n in G['normen']:
            n['verweise'] = []
            if n['status'] != 'geltend' or not n['text']:
                continue
            body = n['text']
            roh = []
            for m in REF.finditer(body):
                p = f'{int(m.group(1))}{m.group(2).lower()}'
                rest = body[m.end():m.end() + 160]
                vor = body[max(0, m.start() - 160):m.start()]
                ziel = None
                art = None
                mn = EXT_NAME.match(rest)
                ma = None if mn else EXT_ABK.match(rest)
                if mn:
                    c = name_idx.get(_nominativ(mn.group(1)), set())
                    if len(c) == 1:
                        ziel, art = next(iter(c)), 'extern'
                    else:
                        art = 'unaufgeloest'
                elif ma and ma.group(1) in abk_idx and len(abk_idx[ma.group(1)]) == 1:
                    ziel, art = next(iter(abk_idx[ma.group(1)])), 'extern'
                elif EXT_ANY.match(rest):
                    art = 'unaufgeloest'
                else:
                    ziel, art = gid, 'intern'
                a = ABS1.search(m.group(3) or '')
                roh.append({'von': m.start(), 'bis': m.end(), 'p': p, 'ziel_g': ziel, 'art': art,
                            'ziel_absatz': a.group(1) if a else None,
                            'historisch': bool(HIST.search(rest[:140])) or bool(HIST.search(vor[-80:])) or vor.count('„') > vor.count('“')})
            # Aufzählungen: internes Glied vor einem externen Glied erbt dessen Gesetz
            for i in range(len(roh) - 2, -1, -1):
                r, s = roh[i], roh[i + 1]
                if r['art'] == 'intern' and s['art'] in ('extern', 'unaufgeloest') and VERBINDER.match(body[r['bis']:s['von']]):
                    r['art'], r['ziel_g'] = s['art'], s['ziel_g']
                    zaehl['aufzaehlung_geerbt'] += 1
            for r in roh:
                zaehl['verweise'] += 1
                if r['art'] == 'unaufgeloest' or r['ziel_g'] is None:
                    ergebnis, ziel = 'unpruefbar', None
                else:
                    t = par[r['ziel_g']].get(r['p'])
                    if not par[r['ziel_g']]:
                        ergebnis, ziel = 'unpruefbar', None
                    elif t is None:
                        zahl = int(re.match(r'\d+', r['p']).group())
                        b = next((x for x in bereich[r['ziel_g']] if x[0] <= zahl <= x[1]), None)
                        ergebnis, ziel = ('weggefallen', b[2]) if b else ('fehlt', f"{r['ziel_g']}/{r['p']}")
                    else:
                        ergebnis, ziel = ('weggefallen' if t['status'] == 'weggefallen' else 'ok'), t['id']
                zaehl['ergebnis_' + ergebnis] += 1
                n['verweise'].append({'von': r['von'], 'bis': r['bis'], 'roh': body[r['von']:r['bis']].strip(),
                                      'ziel': ziel, 'ziel_absatz': r['ziel_absatz'], 'art': r['art'],
                                      'ergebnis': ergebnis, 'historisch': r['historisch']})
    return dict(zaehl)


def _verweise_aus_a(gesetze):
    """Verweise aus Strang A übernehmen (Datenvertrag in PLAN.md)."""
    zaehl = collections.Counter()
    nach_id = {n['id']: n for G in gesetze.values() for n in G['normen']}
    for n in nach_id.values():
        n['verweise'] = []
    for f in sorted(glob.glob(os.path.join(DATEN_A, '*.json'))):
        d = json.load(open(f))
        for an in d.get('normen', []):
            n = nach_id.get(an['id'])
            if n is None:
                zaehl['norm_ohne_xml_gegenstueck'] += 1
                continue
            if an.get('status'):  # A ist maßgeblich, auch für „zukuenftig“ (PLAN.md, Commit 6612b40)
                n['status'] = an['status']
            # A zählt von/bis je Absatz. Für Zitate den Normtext aus A's Absätzen zusammensetzen
            # (die Struktur-Kennzahlen sind dann schon aus dem XML berechnet) und Versatz je Absatz merken.
            versatz, teile, pos = {}, [], 0
            for ab in an.get('absaetze', []):
                versatz.setdefault(ab.get('nr'), pos)
                teile.append(ab.get('text') or '')
                pos += len(teile[-1]) + 1
            if teile:
                n['text_xml'] = n['text']  # ohne Satznummern, für wörtliche Zitate
                n['text'] = '\n'.join(teile)
            for v in an.get('verweise', []):
                zaehl['verweise'] += 1
                d0 = versatz.get(v.get('absatz'), 0)
                if v.get('von') is not None:
                    v = dict(v, von=v['von'] + d0, bis=v['bis'] + d0)
                zaehl['ergebnis_' + str(v.get('ergebnis'))] += 1
                n['verweise'].append({'von': v.get('von'), 'bis': v.get('bis'), 'roh': v.get('roh', ''),
                                      'ziel': v.get('ziel'), 'ziel_absatz': v.get('ziel_absatz'),
                                      'art': v.get('art'), 'ergebnis': v.get('ergebnis'),
                                      'historisch': bool(v.get('historisch'))})
    return dict(zaehl)


def _a_hat_verweise():
    """True, sobald Strang A in mindestens einer Datei Verweise ausliefert (Stichprobe EStG, BGB)."""
    for name in ('estg.json', 'bgb.json'):
        f = os.path.join(DATEN_A, name)
        if os.path.exists(f) and any(n.get('verweise') for n in json.load(open(f)).get('normen', [])):
            return True
    return False


def lade_korpus(quelle='auto'):
    """Gibt (gesetze, info) zurück. gesetze: id -> Gesetz mit normen und verweisen.

    quelle: 'auto' (A, falls daten/bund/*.json existiert, sonst eigen), 'a', 'eigen'.
    """
    gesetze = {}
    for d in sorted(glob.glob(os.path.join(XML_ORDNER, '*'))):
        G = _lies_xml(os.path.basename(d))
        if G:
            gesetze[G['id']] = G
    if quelle == 'auto':
        quelle = 'a' if _a_hat_verweise() else 'eigen'
    zaehl = _verweise_aus_a(gesetze) if quelle == 'a' else _verweise_eigen(gesetze)
    return gesetze, {'verweisquelle': quelle, 'gesetze': len(gesetze),
                     'normen': sum(len(G['normen']) for G in gesetze.values()), **zaehl}
