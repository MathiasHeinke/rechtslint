"""Probelauf: Bundesrecht (gesetze-im-internet.de, XML) wie Code linten.

Aufruf: python3 -I pilot.py <ordner data/items> <ausgabeordner>
Nur Standardbibliothek. Misst Größenordnungen, keine veröffentlichungsreifen Funde.
"""
import sys, os, re, glob, json, collections
import xml.etree.ElementTree as ET

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)

WEG = re.compile(r'^\s*[\(\[]?\s*(weggefallen|aufgehoben|gestrichen|entfallen)\s*[\)\]]?\s*$', re.I)
ENBEZ = re.compile(r'^§\s*(\d+)\s*([a-z]{0,2})$')
ENRANGE = re.compile(r'§§\s*(\d+)\s*([a-z]{0,2})\s*(?:bis|und|,)\s*(\d+)\s*([a-z]{0,2})')


def txt(el):
    """Text eines Elements ohne Fußnoten."""
    if el is None:
        return ''
    parts = []

    def walk(e):
        if e.tag in ('Footnotes', 'Footnote', 'FnR', 'fussnoten'):
            if e.tail:
                parts.append(e.tail)
            return
        if e.text:
            parts.append(e.text)
        for c in e:
            walk(c)
        if e.tag in ('P', 'BR', 'DT', 'DD', 'LA', 'entry', 'row', 'Title'):
            parts.append('\n')
        if e.tail:
            parts.append(e.tail)

    walk(el)
    return re.sub(r'[ \t\r\f\v]+', ' ', ''.join(parts)).strip()


def key(num, suf=''):
    return f'{int(num)}{suf.lower()}'


laws = {}        # slug -> dict
stats = collections.Counter()

for d in sorted(glob.glob(os.path.join(SRC, '*'))):
    slug = os.path.basename(d)
    fs = glob.glob(os.path.join(d, '*.xml'))
    if not fs:
        stats['ordner_ohne_xml'] += 1
        continue
    try:
        root = ET.parse(fs[0]).getroot()
    except ET.ParseError:
        stats['xml_unlesbar'] += 1
        continue
    L = {'slug': slug, 'jurabk': None, 'amtabk': None, 'kurzue': None, 'langue': None, 'datum': None,
         'par': {}, 'weg': set(), 'wegrange': [], 'dup': False, 'norms': [], 'aufgehoben_ganz': False}
    first = True
    for n in root.iter('norm'):
        md = n.find('metadaten')
        if md is None:
            continue
        if first:
            first = False
            L['jurabk'] = (md.findtext('jurabk') or '').strip()
            L['amtabk'] = (md.findtext('amtabk') or '').strip() or None
            L['kurzue'] = re.sub(r'\s+', ' ', txt(md.find('kurzue'))) or None
            L['langue'] = re.sub(r'\s+', ' ', txt(md.find('langue'))) or None
            L['datum'] = (md.findtext('ausfertigung-datum') or '').strip() or None
            st = ' '.join(txt(s) for s in md.iter('standkommentar'))
            L['stand'] = st
        enbez = (md.findtext('enbez') or '').strip()
        if not enbez:
            continue
        titel = txt(md.find('titel'))
        body = txt(n.find('textdaten/text'))
        gone = bool(WEG.match(titel)) or bool(WEG.match(body)) or body in ('-', '')and bool(WEG.match(titel))
        stats['normen'] += 1
        m = ENBEZ.match(enbez)
        if m:
            k = key(*m.groups())
            if k in L['par']:
                L['dup'] = True
            L['par'][k] = gone
            if gone:
                L['weg'].add(k)
                stats['paragrafen_weggefallen'] += 1
            else:
                stats['paragrafen_geltend'] += 1
            # Absätze: "(2) (weggefallen)"
            abs_weg = set(a for a in re.findall(r'(?m)^\((\d+[a-z]?)\)\s*\(?(?:weggefallen|aufgehoben)\)?\s*$', body))
            abs_all = set(re.findall(r'(?m)^\((\d+[a-z]?)\)', body))
            L['norms'].append((k, enbez, body, abs_all, abs_weg))
        else:
            r = ENRANGE.search(enbez)
            if r and gone:
                a, asuf, b, bsuf = r.groups()
                L['wegrange'].append((int(a), int(b)))
                stats['paragrafen_weggefallen_bereich'] += 1
            L['norms'].append((None, enbez, body, set(), set()))
    laws[slug] = L
    stats['gesetze'] += 1

# ---- Namensindex: Einwort-Titel und Abkürzungen -> Gesetz
name_idx = collections.defaultdict(set)
abk_idx = collections.defaultdict(set)
for s, L in laws.items():
    for t in (L['kurzue'], L['langue']):
        if t and re.fullmatch(r'[A-ZÄÖÜ][\w\-äöüßÄÖÜ]+', t):
            name_idx[t.lower()].add(s)
    for a in (L['jurabk'], L['amtabk']):
        if a:
            abk_idx[a].add(s)


def nominativ(w):
    w = w.lower()
    for a, b in (('gesetzbuches', 'gesetzbuch'), ('gesetzbuchs', 'gesetzbuch'), ('gesetzes', 'gesetz'), ('gesetzs', 'gesetz')):
        if w.endswith(a):
            return w[:-len(a)] + b
    return w


def lookup(par, L):
    """ok | weg | fehlt | unpruefbar"""
    if L['dup'] or not L['par']:
        return 'unpruefbar'
    if par in L['par']:
        return 'weg' if L['par'][par] else 'ok'
    n = int(re.match(r'\d+', par).group())
    for a, b in L['wegrange']:
        if a <= n <= b:
            return 'weg'
    return 'fehlt'


QUAL = (r'(?:\s*(?:,|und|oder|bis|sowie)?\s*(?:Abs\.|Absatz|Absätze|Absatzes|Satz|Sätze|Nr\.|Nummer|Nummern|Buchstabe|Buchstaben|'
        r'Halbsatz|Alternative|Doppelbuchstabe)\s*\d+[a-z]?\b)*')
REF = re.compile(r'§\s*(\d+)\s?([a-z]?)\b(' + QUAL + r')')
ABS1 = re.compile(r'(?:Abs\.|Absatz)\s*(\d+[a-z]?)')
EXT_NAME = re.compile(r'^\s*(?:des|der)\s+([A-ZÄÖÜ][\w\-äöüß]+(?:gesetz(?:buch)?e?s|ordnung|verordnung))\b')
EXT_ABK = re.compile(r'^\s*(?:des|der)?\s*([A-ZÄÖÜ][A-Za-zÄÖÜäöü]{0,12}[A-ZÄÖÜ][A-Za-zÄÖÜäöü]*|AO|ZPO|StPO|BGB|HGB|StGB)\b')
EXT_ANY = re.compile(r'^\s*(?:des|der|dieses|dieser|jenes|jener|a\.\s?F|aF\b|n\.\s?F|[A-ZÄÖÜ]{2,})')
HIST = re.compile(r'Fassung|geltend|a\.\s?F\.|bisherig|in der bis|am \d+\. \w+ \d{4}|vor dem \d|außer Kraft|aufgehoben|weggefallen|früher', re.I)

funde = collections.defaultdict(list)
edges = []

for s, L in laws.items():
    for (k, enbez, body, abs_all, abs_weg) in L['norms']:
        if not body or WEG.match(body):
            continue
        for m in REF.finditer(body):
            stats['verweise_gesamt'] += 1
            par = key(m.group(1), m.group(2))
            qual = m.group(3) or ''
            rest = body[m.end():m.end() + 160]
            before = body[max(0, m.start() - 160):m.start()]
            ctx = (before + '»' + body[m.start():m.end()] + '«' + rest).replace('\n', ' ')
            hist = bool(HIST.search(rest[:140])) or bool(HIST.search(before[-80:]))
            quoted = before.count('„') > before.count('“')
            target = None
            mn = EXT_NAME.match(rest)
            ma = None if mn else EXT_ABK.match(rest)
            if mn:
                cands = name_idx.get(nominativ(mn.group(1)), set())
                if len(cands) == 1:
                    target = next(iter(cands))
                    stats['verweise_extern_aufgeloest'] += 1
                else:
                    stats['verweise_extern_name_unbekannt' if not cands else 'verweise_extern_mehrdeutig'] += 1
                    if not cands:
                        funde['name_unbekannt'].append({'von': s, 'wo': enbez, 'name': mn.group(1), 'ctx': ctx})
                    continue
            elif ma and ma.group(1) in abk_idx and len(abk_idx[ma.group(1)]) == 1:
                target = next(iter(abk_idx[ma.group(1)]))
                stats['verweise_extern_aufgeloest'] += 1
            elif EXT_ANY.match(rest):
                stats['verweise_extern_nicht_gelesen'] += 1
                continue
            else:
                if k is None:
                    stats['verweise_intern_ohne_paragrafenstruktur'] += 1
                    continue
                target = s
                stats['verweise_intern'] += 1
            T = laws[target]
            res = lookup(par, T)
            edges.append((s, enbez, target, par, res))
            stats['pruefung_' + res] += 1
            if res in ('weg', 'fehlt'):
                rec = {'von': s, 'von_abk': L['jurabk'], 'wo': enbez, 'ziel': target, 'ziel_abk': T['jurabk'], 'ziel_par': '§ ' + par,
                       'art': 'intern' if target == s else 'extern', 'hist': hist, 'zitat': quoted, 'ctx': ctx}
                funde[('tot_' if res == 'weg' else 'fehlt_') + rec['art'] + ('_hist' if hist or quoted else '')].append(rec)
            elif res == 'ok' and target == s:
                a = ABS1.search(qual)
                if a:
                    tb = next((x for x in T['norms'] if x[0] == par), None)
                    if tb and tb[3]:
                        if a.group(1) in tb[4]:
                            funde['absatz_weggefallen' + ('_hist' if hist or quoted else '')].append(
                                {'von': s, 'wo': enbez, 'ziel_par': f'§ {par} Abs. {a.group(1)}', 'ctx': ctx})
                        elif a.group(1) not in tb[3] and len(tb[3]) > 1:
                            funde['absatz_fehlt' + ('_hist' if hist or quoted else '')].append(
                                {'von': s, 'wo': enbez, 'ziel_par': f'§ {par} Abs. {a.group(1)}', 'vorhanden': sorted(tb[3]), 'ctx': ctx})

# ---- Textprüfungen
MON = {'januar': 1, 'februar': 2, 'märz': 3, 'april': 4, 'mai': 5, 'juni': 6, 'juli': 7, 'august': 8, 'september': 9,
       'oktober': 10, 'november': 11, 'dezember': 12}
DAT = re.compile(r'\b(\d{1,2})\.\s*(' + '|'.join(MON) + r')\s+(\d{4})\b', re.I)
REP = re.compile(r'\b([A-Za-zÄÖÜäöüß]{3,})\s+\1\b')
REP_OK = {'der', 'die', 'das', 'den', 'dem', 'des', 'sie', 'ihr', 'ihm', 'ihn', 'für', 'bei', 'sich', 'dass', 'daß', 'ist', 'sind',
          'wird', 'werden', 'hat', 'haben', 'kann', 'nach', 'von', 'mit', 'auf', 'aus', 'vor', 'und', 'oder', 'ein', 'eine',
          'einer', 'einem', 'einen', 'denen', 'deren', 'dessen', 'zum', 'zur', 'als', 'wie', 'war', 'ihnen', 'ihre', 'ihrer', 'tag'}
ALT = {
    'waehrung_dm': re.compile(r'\b(?:Deutsche(?:n|r)? Mark|DM)\b'),
    'waehrung_reichsmark': re.compile(r'\bReichsmark\b|\bRM\b'),
    'reich': re.compile(r'\bReichs(?:minister|regierung|kanzler|gesetzbl|bahn|post|arbeits|versicherungs)\w*'),
    'ddr': re.compile(r'Deutschen? Demokratischen? Republik'),
    'bundespost_bundesbahn': re.compile(r'Deutschen? Bundespost|Deutschen? Bundesbahn|Oberpostdirektion|Bundesgrenzschutz'),
    'bundesanstalt_fuer_arbeit': re.compile(r'Bundesanstalt für Arbeit\b'),
    'eg_ewg': re.compile(r'Europäischen? (?:Wirtschaftsg|G)emeinschaft(?:en)?\b|EG-Vertrag|EWG-Vertrag'),
    'eu_richtlinie_alt': re.compile(r'Richtlinie(?:n)?\s+(?:\(E(?:W)?G\)\s*)?(?:Nr\.\s*)?\d{2,4}/\d{1,4}/E(?:W)?G'),
    'eu_verordnung_alt': re.compile(r'Verordnung\s+\(E(?:W)?G\)\s+Nr\.\s*\d+/\d{2,4}'),
    'alte_rechtschreibung_dass': re.compile(r'\bdaß\b'),
}
alt_n = collections.Counter(); alt_g = collections.defaultdict(set)
frist = collections.Counter()
FRIST = re.compile(r'\b(?:bis zum|spätestens (?:am|bis zum)|bis spätestens(?: zum)?)\s+(\d{1,2})\.\s*(' + '|'.join(MON) + r')\s+(\d{4})\b', re.I)


def tage(m, j):
    if m == 2:
        return 29 if (j % 4 == 0 and j % 100 != 0) or j % 400 == 0 else 28
    return 30 if m in (4, 6, 9, 11) else 31


words = 0
for s, L in laws.items():
    for (k, enbez, body, _, _) in L['norms']:
        if not body:
            continue
        words += len(body.split())
        for m in DAT.finditer(body):
            t, mo, j = int(m.group(1)), MON[m.group(2).lower()], int(m.group(3))
            if not (1 <= t <= tage(mo, j)):
                funde['datum_unmoeglich'].append({'von': s, 'wo': enbez, 'treffer': m.group(0), 'ctx': body[max(0, m.start() - 120):m.end() + 60].replace('\n', ' ')})
        for m in REP.finditer(body):
            if m.group(1).lower() in REP_OK or m.group(1)[0].isupper() and False:
                continue
            funde['wort_doppelt'].append({'von': s, 'wo': enbez, 'treffer': m.group(0), 'ctx': body[max(0, m.start() - 80):m.end() + 80].replace('\n', ' ')})
        for name, rx in ALT.items():
            c = len(rx.findall(body))
            if c:
                alt_n[name] += c; alt_g[name].add(s)
        for m in FRIST.finditer(body):
            j = int(m.group(3))
            frist['fristen_gesamt'] += 1
            if j < 2026:
                frist['fristen_vor_2026'] += 1
            if j < 2000:
                frist['fristen_vor_2000'] += 1

stats['woerter'] = words
out = {
    'stats': dict(stats),
    'funde_anzahl': {k: len(v) for k, v in sorted(funde.items())},
    'altlasten_treffer': dict(alt_n), 'altlasten_gesetze': {k: len(v) for k, v in alt_g.items()},
    'fristen': dict(frist),
    'gesetze_mit_doppelter_paragrafenzaehlung': sum(1 for L in laws.values() if L['dup']),
    'namen_einwort': len(name_idx), 'abkuerzungen': len(abk_idx),
}
json.dump(out, open(os.path.join(OUT, 'uebersicht.json'), 'w'), ensure_ascii=False, indent=1)
for kname, v in funde.items():
    with open(os.path.join(OUT, f'funde_{kname}.jsonl'), 'w') as f:
        for r in v:
            f.write(json.dumps(r, ensure_ascii=False) + '\n')
unb = collections.Counter(r['name'] for r in funde['name_unbekannt'])
json.dump(unb.most_common(150), open(os.path.join(OUT, 'namen_unbekannt_top.json'), 'w'), ensure_ascii=False, indent=1)
with open(os.path.join(OUT, 'kanten.tsv'), 'w') as f:
    for e in edges:
        f.write('\t'.join(e) + '\n')
meta = {s: {'abk': L['jurabk'], 'titel': L['kurzue'] or L['langue'], 'datum': L['datum'], 'stand': L.get('stand', ''),
            'paragrafen': len(L['par']), 'woerter': sum(len(n[2].split()) for n in L['norms'])} for s, L in laws.items()}
json.dump(meta, open(os.path.join(OUT, 'gesetze.json'), 'w'), ensure_ascii=False)
print('ok')
