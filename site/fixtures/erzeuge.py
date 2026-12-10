"""Wegwerf-Fixtures für Strang W: XML von gesetze-im-internet.de -> Datenvertrag (PLAN.md).

Ersatz, bis Strang A `daten/bund/*.json` und `befunde/*.jsonl` liefert. Grober Parser,
nur Standardbibliothek. Keine veröffentlichungsreifen Funde: alles hier ist `kandidat`,
außer den zwei am amtlichen Text gegengelesenen Beispielen aus PLAN.md.

Aufruf (aus rechtslint/):
  python3 -I site/fixtures/erzeuge.py [--nur bgb,stgb,gg,zpo,sgb_8] [--ziel site/fixtures]
Ohne --nur werden alle Gesetze erzeugt (für Messungen und eine vollständig verlinkte Vorschau).
"""
import argparse, collections, glob, json, os, re, sys
import xml.etree.ElementTree as ET

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.abspath(os.path.join(HIER, '..', '..'))
KORPUS = os.path.join(WURZEL, 'korpus', 'gii-daten', 'data', 'items')

ap = argparse.ArgumentParser()
ap.add_argument('--nur', default='')
ap.add_argument('--ziel', default=HIER)
args = ap.parse_args()

WEG = re.compile(r'^\s*[\(\[]?\s*(weggefallen|aufgehoben|gestrichen|entfallen|-)\s*[\)\]]?\s*\.?\s*$', re.I)
SKIP = {'Footnotes', 'Footnote', 'FnR', 'fussnoten', 'noindex', 'TOC', 'colspec'}
ORD = ['Ersten', 'Zweiten', 'Dritten', 'Vierten', 'Fünften', 'Sechsten', 'Siebten', 'Achten', 'Neunten',
       'Zehnten', 'Elften', 'Zwölften', 'Dreizehnten', 'Vierzehnten']
ROEM = {'I': 1, 'II': 2, 'III': 3, 'IV': 4, 'V': 5, 'VI': 6, 'VII': 7, 'VIII': 8, 'IX': 9, 'X': 10, 'XI': 11,
        'XII': 12, 'XIII': 13, 'XIV': 14}
UML = str.maketrans({'ä': 'ae', 'ö': 'oe', 'ü': 'ue', 'ß': 'ss', 'Ä': 'ae', 'Ö': 'oe', 'Ü': 'ue'})


def slug(s):
    s = s.translate(UML).lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def gesetz_slug(ordner):
    return slug(ordner.replace('_', '-')) or 'x'


def norm_slug(enbez):
    e = re.sub(r'^\(XXXX\)\s*', '', enbez.strip())
    m = re.fullmatch(r'§\s*(\d+[a-z]*(?:\.\d+[a-z]*)?)', e)
    if m:
        return m.group(1)
    m = re.fullmatch(r'Art\.?\s*(\d+[a-z]*)', e)
    if m:
        return 'art-' + m.group(1)
    e = e.replace('§§', '').replace('§', '')
    return slug(e) or 'norm'


def key_par(num):
    return re.sub(r'\s+', '', num).lower()


def text_of(el):
    """Absatztext: Listen als eigene Zeilen, Tabellen als Zeilen mit ' | '."""
    out = []

    def walk(e, depth):
        if e.tag in SKIP:
            if e.tail:
                out.append(e.tail)
            return
        if e.tag == 'DT':
            out.append('\n' + '  ' * depth + (e.text or '').strip() + ' ')
            for c in e:
                walk(c, depth)
            if e.tail and e.tail.strip():
                out.append(e.tail)
            return
        if e.tag == 'DL':
            if e.text and e.text.strip():
                out.append(e.text)
            for c in e:
                walk(c, depth + 1)
            out.append('\n')
            if e.tail and e.tail.strip():
                out.append(e.tail)
            return
        if e.tag == 'row':
            cells = [re.sub(r'\s+', ' ', ''.join(x.itertext())).strip() for x in e.findall('entry')]
            out.append('\n' + ' | '.join(c for c in cells))
            if e.tail and e.tail.strip():
                out.append(e.tail)
            return
        if e.tag == 'BR':
            out.append('\n')
        if e.text:
            out.append(e.text)
        for c in e:
            walk(c, depth if e.tag != 'DD' else depth)
        if e.tail:
            out.append(e.tail)

    walk(el, 0)
    t = ''.join(out)
    t = re.sub(r'[ \t\r\f\v ]+', ' ', t)
    t = re.sub(r' *\n *', '\n', t)
    t = re.sub(r'\n{2,}', '\n', t)
    return t.strip()


def absaetze_of(text_el):
    if text_el is None:
        return []
    content = text_el.find('Content')
    if content is None:
        t = text_of(text_el)
        return [{'nr': '', 'text': t}] if t else []
    res = []
    for p in content:
        if p.tag in SKIP:
            continue
        t = text_of(p)
        if not t:
            continue
        m = re.match(r'^\((\d+[a-z]?)\)\s*', t)
        if m:
            res.append({'nr': m.group(1), 'text': t[m.end():]})
        else:
            res.append({'nr': '', 'text': t})
    return res


# ---------------------------------------------------------------- Pass 1: lesen
ordner = sorted(d for d in os.listdir(KORPUS) if os.path.isdir(os.path.join(KORPUS, d)))
nur = set(x for x in args.nur.split(',') if x)
laws = {}
for d in ordner:
    fs = glob.glob(os.path.join(KORPUS, d, '*.xml'))
    if not fs:
        continue
    try:
        root = ET.parse(fs[0]).getroot()
    except ET.ParseError:
        continue
    gid = 'bund/' + gesetz_slug(d)
    L = {'id': gid, 'ordner': d, 'abk': None, 'amtabk': None, 'titel': None, 'langtitel': None,
         'ausfertigung': None, 'stand': '', 'neufassung': '', 'abruf': root.get('builddate', '')[:8],
         'quelle': f'https://www.gesetze-im-internet.de/{d}/', 'gliederung': [], 'normen': []}
    cur_g = None
    seen = collections.Counter()
    first = True
    for n in root.iter('norm'):
        md = n.find('metadaten')
        if md is None:
            continue
        if first:
            first = False
            L['abk'] = (md.findtext('jurabk') or '').strip() or d
            L['amtabk'] = (md.findtext('amtabk') or '').strip() or None
            L['titel'] = re.sub(r'\s+', ' ', ''.join(md.find('kurzue').itertext())).strip() if md.find('kurzue') is not None else None
            L['langtitel'] = re.sub(r'\s+', ' ', ''.join(md.find('langue').itertext())).strip() if md.find('langue') is not None else None
            L['titel'] = L['titel'] or L['langtitel'] or L['abk']
            L['ausfertigung'] = (md.findtext('ausfertigung-datum') or '').strip() or None
            for sa in md.iter('standangabe'):
                typ = (sa.findtext('standtyp') or '').strip()
                kom = re.sub(r'\s+', ' ', ''.join(sa.find('standkommentar').itertext())).strip() if sa.find('standkommentar') is not None else ''
                if typ == 'Stand':
                    L['stand'] = kom
                elif typ == 'Neuf':
                    L['neufassung'] = kom
        ge = md.find('gliederungseinheit')
        enbez = (md.findtext('enbez') or '').strip()
        if ge is not None and not enbez:
            kz = (ge.findtext('gliederungskennzahl') or '').strip()
            cur_g = 'g' + kz
            L['gliederung'].append({'id': cur_g, 'bez': (ge.findtext('gliederungsbez') or '').strip(),
                                    'titel': re.sub(r'\s+', ' ', (ge.findtext('gliederungstitel') or '')).strip(),
                                    'ebene': max(1, len(kz) // 3)})
            continue
        if not enbez:
            continue
        titel_el = md.find('titel')
        titel = re.sub(r'\s+', ' ', ''.join(titel_el.itertext())).strip() if titel_el is not None else ''
        abs_ = absaetze_of(n.find('textdaten/text'))
        body = ' '.join(a['text'] for a in abs_)
        weg = bool(WEG.match(titel)) or (not body and bool(WEG.match(titel))) or bool(WEG.match(body)) \
            or enbez.startswith('(XXXX)')
        s = norm_slug(enbez)
        seen[s] += 1
        if seen[s] > 1:
            s = f'{s}-{seen[s]}'
        L['normen'].append({'id': f'{gid}/{s}', 'bez': re.sub(r'^\(XXXX\)\s*', '', enbez), 'titel': titel,
                            'status': 'weggefallen' if weg else 'geltend', 'gliederung': cur_g,
                            'absaetze': abs_, 'verweise': []})
    laws[gid] = L

# ---------------------------------------------------------------- Indizes
def name_key(s):
    ws = re.findall(r'[A-Za-zÄÖÜäöüß\-]+', s)
    return ' '.join(re.sub(r'(es|en|er|e|s)$', '', w.lower()) for w in ws)


name_idx = collections.defaultdict(set)
abk_idx = collections.defaultdict(set)
sgb = {}
for gid, L in laws.items():
    for t in (L['titel'], L['langtitel']):
        if t:
            name_idx[name_key(t)].add(gid)
            short = re.split(r'\s[\(\-–]', t)[0]
            name_idx[name_key(short)].add(gid)
    for a in (L['abk'], L['amtabk']):
        if a:
            abk_idx[a].add(gid)
    m = re.fullmatch(r'sgb-(\d+)', gid.split('/')[1])
    if m:
        sgb[int(m.group(1))] = gid

par_idx = {}
for gid, L in laws.items():
    idx = {}
    for nm in L['normen']:
        loc = nm['id'].rsplit('/', 1)[1]
        idx.setdefault(loc, nm)
        r = re.search(r'§§\s*(\d+)\s*(?:bis|-)\s*(\d+)\b', nm['bez'])
        if r and nm['status'] == 'weggefallen':
            for k in range(int(r.group(1)), int(r.group(2)) + 1):
                idx.setdefault(str(k), nm)
        r = re.search(r'Art\s*(\d+)\s*(?:bis|-)\s*(\d+)\b', nm['bez'])
        if r and nm['status'] == 'weggefallen':
            for k in range(int(r.group(1)), int(r.group(2)) + 1):
                idx.setdefault(f'art-{k}', nm)
    par_idx[gid] = idx

# ---------------------------------------------------------------- Pass 2: Verweise
NUM = r'\d+[a-z]?\b'
QUAL = (r'(?:\s*,?\s*(?:Abs\.|Absatz|Absätze|Absatzes|Satz|Sätze|Satzes|Nr\.|Nummer|Nummern|Buchstabe|Buchstaben|'
        r'Halbsatz|Alternative|Doppelbuchstabe)\s*\d+[a-z]?\b(?:\s*(?:,|und|oder|bis)\s*\d+[a-z]?\b(?!\s*(?:des|der)\b))*)*')
SEP = r'\s*(?:,|und|oder|bis|sowie|u\.)\s*(?:§\s*)?'
REF = re.compile(r'(?P<pre>§§?|Artikeln?|Art\.)\s*(?P<body>' + NUM + QUAL + r'(?:' + SEP + NUM + QUAL + r')*)')
TOK = re.compile(r'(?<![\w.])(\d+[a-z]?)\b(' + QUAL + r')')
ABS1 = re.compile(r'(?:Abs\.|Absatz)\s*(\d+[a-z]?)')
HIST = re.compile(r'Fassung|geltend|a\.\s?F\.|bisherig|in der bis|am \d+\. \w+ \d{4}|vor dem \d|außer Kraft|aufgehoben|weggefallen|früher', re.I)
R_INTERN = re.compile(r'^\s*(?:dieses|dieser)\s+(?:Gesetzes|Verordnung|Buches|Ordnung|Vertrages|Abkommens|Satzung)\b')
R_SGB = re.compile(r'^\s*(?:des\s+)?(' + '|'.join(ORD) + r')\s+Buch(?:es|s)?(?:\s+(?:des\s+)?Sozialgesetzbuch(?:es|s)?)?')
R_SGB2 = re.compile(r'^\s*(?:des\s+)?(?:SGB|Sozialgesetzbuch(?:es|s)?)\s+([IVX]+)\b')
R_NAME = re.compile(r'^\s*(?:des|der)\s+((?:[A-ZÄÖÜ][\wäöüß\-]*\s+){0,3}[A-ZÄÖÜ][\wäöüß\-]*'
                    r'(?:gesetz(?:buch)?(?:es|s)?|ordnung|verordnung|abkommens|vertrag(?:es|s)?|Grundgesetzes))\b')
R_ABK = re.compile(r'^\s*(?:des\s+|der\s+)?([A-ZÄÖÜ][A-Za-zÄÖÜäöü]*[A-ZÄÖÜ][A-Za-zÄÖÜäöü\-]*(?:\s\d+)?)\b')
R_EU = re.compile(r'^\s*(?:der|des)\s+(?:Richtlinie|Verordnung\s*\((?:EU|EG|EWG)|Durchführungsverordnung|Delegierten|Vertrag(?:es|s)? über die Arbeitsweise|Vertrag(?:es|s)? über die Europäische|Charta)')
R_FREMD = re.compile(r'^\s*(?:des|der|dieses|dieser|jenes|jener|eines|einer)\s|^\s*a\.\s?F\.|^\s*(?:Satz|Absatz)\b')


def ziel_gesetz(rest, self_gid):
    """-> (gid|None, art)"""
    if R_INTERN.match(rest):
        return self_gid, 'intern'
    m = R_SGB.match(rest)
    if m:
        g = sgb.get(ORD.index(m.group(1)) + 1)
        return (g, 'extern') if g else (None, 'unaufgeloest')
    m = R_SGB2.match(rest)
    if m and m.group(1) in ROEM:
        g = sgb.get(ROEM[m.group(1)])
        return (g, 'extern') if g else (None, 'unaufgeloest')
    if R_EU.match(rest):
        return None, 'eu'
    m = R_NAME.match(rest)
    if m:
        ws = m.group(1).split()
        for k in range(len(ws)):
            c = name_idx.get(name_key(' '.join(ws[k:])), set())
            if len(c) == 1:
                g = next(iter(c))
                return g, ('intern' if g == self_gid else 'extern')
            if len(c) > 1:
                break
        return None, 'unaufgeloest'
    m = R_ABK.match(rest)
    if m:
        a = m.group(1)
        c = abk_idx.get(a) or abk_idx.get(a.split(' ')[0])
        if c and len(c) == 1:
            g = next(iter(c))
            return g, ('intern' if g == self_gid else 'extern')
    if R_FREMD.match(rest):
        return None, 'unaufgeloest'
    return self_gid, 'intern'


stat = collections.Counter()
for gid, L in laws.items():
    art_gesetz = any(n['bez'].startswith('Art') for n in L['normen']) and not any(n['bez'].startswith('§') for n in L['normen'])
    for nm in L['normen']:
        if nm['status'] == 'weggefallen' or nm['bez'] in ('Inhaltsübersicht', 'Inhaltsverzeichnis'):
            continue
        for ai, ab in enumerate(nm['absaetze']):
            t = ab['text']
            for m in REF.finditer(t):
                pre = m.group('pre')
                rest = t[m.end():m.end() + 200]
                before = t[max(0, m.start() - 120):m.start()]
                tgid, art = ziel_gesetz(rest, gid)
                hist = bool(HIST.search(rest[:140])) or bool(HIST.search(before[-80:])) or before.count('„') > before.count('“')
                is_art = pre.startswith('Art')
                if art == 'intern' and not is_art and art_gesetz:
                    art = 'unaufgeloest'; tgid = None
                bstart = m.start('body')
                for i, tk in enumerate(TOK.finditer(m.group('body'))):
                    num = key_par(tk.group(1))
                    loc = ('art-' + num) if is_art else num
                    von = m.start() if i == 0 else bstart + tk.start(1)
                    bis = bstart + tk.end(1)
                    a = ABS1.search(tk.group(2) or '')
                    v = {'absatz': ab['nr'], 'i': ai, 'von': von, 'bis': bis, 'roh': t[von:bis],
                         'ziel': None, 'ziel_absatz': a.group(1) if a else None, 'art': art,
                         'ergebnis': 'unpruefbar', 'historisch': hist}
                    if tgid:
                        tn = par_idx[tgid].get(loc)
                        v['ziel'] = f'{tgid}/{loc}'
                        if tn is not None:
                            v['ziel'] = tn['id']
                            v['ergebnis'] = 'weggefallen' if tn['status'] == 'weggefallen' else 'ok'
                        else:
                            has_kind = any(k.startswith('art-') if is_art else k[:1].isdigit() for k in par_idx[tgid])
                            v['ergebnis'] = 'fehlt' if has_kind else 'unpruefbar'
                    nm['verweise'].append(v)
                    stat[v['art'] + ':' + v['ergebnis']] += 1

# ---------------------------------------------------------------- Befunde (Kandidaten)
MON = {'januar': 1, 'februar': 2, 'märz': 3, 'april': 4, 'mai': 5, 'juni': 6, 'juli': 7, 'august': 8, 'september': 9,
       'oktober': 10, 'november': 11, 'dezember': 12}
DAT = re.compile(r'\b(\d{1,2})\.\s*(' + '|'.join(MON) + r')\s+(\d{4})\b', re.I)


def tage(m, j):
    if m == 2:
        return 29 if (j % 4 == 0 and j % 100 != 0) or j % 400 == 0 else 28
    return 30 if m in (4, 6, 9, 11) else 31


def beleg(L, nm):
    b = nm['bez']
    m = re.fullmatch(r'§\s*(\d+[a-z]*)', b)
    if m:
        return f"{L['quelle']}__{m.group(1)}.html"
    m = re.fullmatch(r'Art\s*(\d+[a-z]*)', b)
    if m:
        return f"{L['quelle']}art_{m.group(1)}.html"
    return L['quelle']


def zitat(t, von, bis, w=60):
    a = max(0, von - w); b = min(len(t), bis + w)
    s = t[a:b].replace('\n', ' ')
    return ('…' if a > 0 else '') + s.strip() + ('…' if b < len(t) else '')


bef = collections.defaultdict(list)
for gid in sorted(laws):
    L = laws[gid]
    for nm in L['normen']:
        if nm['status'] == 'weggefallen':
            continue
        for v in nm['verweise']:
            if v['historisch']:
                continue
            t = nm['absaetze'][v['i']]['text']
            if v['ergebnis'] == 'weggefallen':
                code = 'V01'
            elif v['ergebnis'] == 'fehlt' and v['art'] == 'extern':
                code = 'V02'
            else:
                continue
            bef[code].append({'code': code, 'ort': nm['id'], 'absatz': v['absatz'], 'zitat': zitat(t, v['von'], v['bis']),
                              'ziel': v['ziel'], 'stufe': 'kandidat', 'beleg': beleg(L, nm), 'notiz': '', 'vorschlag': ''})
        for ai, ab in enumerate(nm['absaetze']):
            for m in DAT.finditer(ab['text']):
                tg, mo, j = int(m.group(1)), MON[m.group(2).lower()], int(m.group(3))
                if not (1 <= tg <= tage(mo, j)):
                    bef['T01'].append({'code': 'T01', 'ort': nm['id'], 'absatz': ab['nr'], 'zitat': zitat(ab['text'], m.start(), m.end()),
                                       'ziel': None, 'stufe': 'kandidat', 'beleg': beleg(L, nm), 'notiz': '', 'vorschlag': ''})

# Zwei am amtlichen Text gegengelesene Beispiele (PLAN.md, Probelauf 10.12.2026)
GELESEN = {
    ('T01', 'bund/lngg/13'): ('Am amtlichen Text geprüft: Den 31. Juni gibt es nicht. Gemeint ist vermutlich der 30. Juni '
                              'oder der 31. Juli 2025; welcher, lässt sich nur aus den Gesetzesmaterialien klären.',
                              'Datum in § 13 Absatz 3 berichtigen; Zieltag aus der Begründung des Änderungsgesetzes ableiten.'),
    ('V01', 'bund/sgb-8/60'): ('Am amtlichen Text geprüft: § 790 ZPO ist weggefallen. Die Bezifferung dynamisierter '
                               'Unterhaltstitel für das Ausland regelt heute § 245 FamFG.',
                               'Verweise auf § 790 der Zivilprozessordnung durch § 245 des Gesetzes über das Verfahren in '
                               'Familiensachen und in den Angelegenheiten der freiwilligen Gerichtsbarkeit ersetzen.'),
}
for code, lst in bef.items():
    for i, b in enumerate(lst, 1):
        b['id'] = f'{code}-{i:06d}'
        g = GELESEN.get((code, b['ort']))
        if g:
            b['stufe'] = 'gelesen'; b['notiz'], b['vorschlag'] = g

# ---------------------------------------------------------------- schreiben
ziel_d = os.path.join(args.ziel, 'daten', 'bund')
ziel_b = os.path.join(args.ziel, 'befunde')
os.makedirs(ziel_d, exist_ok=True); os.makedirs(ziel_b, exist_ok=True)
n_out = 0
for gid, L in laws.items():
    if nur and L['ordner'] not in nur:
        continue
    out = {k: L[k] for k in ('id', 'abk', 'titel', 'langtitel', 'ausfertigung', 'stand', 'neufassung', 'abruf', 'quelle', 'gliederung', 'normen')}
    with open(os.path.join(ziel_d, gid.split('/')[1] + '.json'), 'w') as f:
        json.dump(out, f, ensure_ascii=False, separators=(',', ':'))
    n_out += 1
nur_ids = {laws[g]['id'] for g in laws if not nur or laws[g]['ordner'] in nur}
for code, lst in bef.items():
    with open(os.path.join(ziel_b, f'{code}.jsonl'), 'w') as f:
        for b in lst:
            if b['ort'].rsplit('/', 1)[0] in nur_ids or b['stufe'] != 'kandidat':
                f.write(json.dumps({k: b[k] for k in ('id', 'code', 'ort', 'absatz', 'zitat', 'ziel', 'stufe', 'beleg', 'notiz', 'vorschlag')},
                                   ensure_ascii=False) + '\n')
print(json.dumps({'gesetze': n_out, 'normen': sum(len(L['normen']) for L in laws.values()),
                  'befunde': {k: len(v) for k, v in bef.items()}, 'verweise': dict(stat.most_common())}, ensure_ascii=False, indent=1))
