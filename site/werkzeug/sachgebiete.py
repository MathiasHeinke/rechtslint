"""Sachgebiete des Bundesrechts aus dem amtlichen Fundstellennachweis A.

Liest den Fundstellennachweis A (PDF von www.recht.bund.de, Bundesgesetzblatt Teil I, Beilage) und ordnet jedem
Regelwerk aus daten/bund-index.json seine Gliederungsnummer zu. Die erste Ziffer ist das Hauptsachgebiet.
Ergebnis: site/vorlagen/sachgebiete.json, die Startseite gruppiert danach die Säulen.

    pip install pymupdf
    python3 site/werkzeug/sachgebiete.py FNA_2025.pdf

Vier Durchgänge, vom sicheren zum unsicheren:
1. Ausfertigungsdatum und Titel gegen die Kopfzeilen des Hauptteils,
2. Titelanfang und Datum im Fließtext, davorstehende Gliederungsnummer,
3. Abkürzung gegen das Register „Gliederungsnummern zu Abkürzungen",
4. Näherung: alle zugeordneten Regelwerke derselben Abkürzungsfamilie liegen im selben Hauptsachgebiet.
Was danach offen bleibt, bleibt ohne Zuordnung. Die Namen der neun Hauptsachgebiete stehen in der Vorlage
und werden beim Neulauf übernommen.
"""
import bisect, collections, difflib, json, os, re, sys

HIER = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
ZIEL = os.path.join(HIER, 'site', 'vorlagen', 'sachgebiete.json')
import pymupdf
t = '\n\f'.join(p.get_text() for p in pymupdf.open(sys.argv[1]))
seiten = t.split('\f')
erste = next(i for i, s in enumerate(seiten) if 'Nummern zu A b k ü r z u n g e n' in s)
letzte = max(i for i, s in enumerate(seiten) if 'Nummern zu A b k ü r z u n g e n' in s)
num = r'\[?\d[\d\-/a-z]*\]?'
pat = re.compile(r'^(.+?)\s+((?:%s)(?:,\s*(?:%s))*),?\s*$' % (num, num))
def nk(a): return re.sub(r'[\s\.\-_/§]', '', a or '').lower()
R = {}
for s in seiten[erste - 1:letzte + 1]:
    for l in s.split('\n'):
        m = pat.match(l.strip())
        if not m: continue
        ns = [x.strip() for x in m.group(2).split(',')]
        echte = [n for n in ns if not n.startswith('[')]
        R.setdefault(nk(m.group(1)), ((echte or ns)[0].strip('[]'), bool(echte)))
# Hauptteil: Kopfzeilen
kopf = re.compile(r'^(\d{2,4}(?:-\d+[a-z]?)*(?:/\d+)?)\s*$')
vom = re.compile(r'^vom\s+(\d{1,2})\.\s*(\d{1,2})\.\s*(\d{4})\b')
H = collections.defaultdict(list)
zeilen = [l.strip() for s in seiten[10:1008] for l in s.split('\n')]
i = 0
while i < len(zeilen):
    m = kopf.match(zeilen[i])
    if m and i + 1 < len(zeilen) and not kopf.match(zeilen[i + 1]) and not zeilen[i + 1].startswith(('vom', '–', 'durch')):
        titel = []; j = i + 1
        while j < len(zeilen) and j < i + 14:
            v = vom.match(zeilen[j])
            if v:
                d = '%s-%02d-%02d' % (v.group(3), int(v.group(2)), int(v.group(1)))
                tt = ' '.join(titel).replace('- ', '')
                H[d].append((m.group(1), tt))
                break
            if zeilen[j].startswith(('–', 'durch')): break
            titel.append(zeilen[j]); j += 1
    i += 1
print('Register', len(R), 'Hauptteil-Köpfe', sum(len(v) for v in H.values()), file=sys.stderr)
def ng(s): return re.sub(r'[^a-zäöüß0-9 ]', '', (s or '').lower())
idx = json.load(open(os.path.join(HIER, 'daten', 'bund-index.json')))
out = {}; art = collections.Counter()
for e in idx:
    f = None
    kand = H.get(e['ausfertigung'] or '', [])
    if kand:
        t0 = ng(e['titel'])
        def aehn(k):
            t1 = ng(k[1]); n = max(20, min(len(t0), len(t1)))
            return difflib.SequenceMatcher(None, t0[:n], t1[:n]).ratio()
        best = max(kand, key=aehn)
        r = aehn(best)
        abkdrin = any(a and re.search(r'[\(–\-] ?' + re.escape(a) + r'\)', best[1]) for a in (e['abk'], e['amtabk']))
        drin = [k for k in kand if len(t0) >= 9 and t0 in ng(k[1])]
        if r < .72 and not abkdrin and len({k[0][0] for k in drin}) == 1:
            best = drin[0]; r = 1
        if r >= .72 or abkdrin or (len(kand) == 1 and r >= .5):
            f = best[0]; art['datum+titel'] += 1
    if not f:
        for a in (e['amtabk'], e['abk']):
            if nk(a) in R and R[nk(a)][1]:
                f = R[nk(a)][0]; art['abkürzung'] += 1; break
    if f: out[e['id']] = f
    else: art['ohne'] += 1
print(dict(art), file=sys.stderr)
print(sorted(collections.Counter(v[0] for v in out.values()).items()), file=sys.stderr)
ohne = [e for e in idx if e['id'] not in out]

# Zweiter Durchgang: Titelanfang im Hauptteil suchen, davorstehende Gliederungsnummer nehmen
kopf2 = re.compile(r'^(\d{2,4}(?:-\d+[a-z]?)+(?:/\d+)?)\s*$')
teile = []; pos = []; nrn = []; laenge = 0; akt = None
for l in zeilen:
    m = kopf2.match(l)
    if m: akt = m.group(1); continue
    if l.startswith(('–', 'durch')): continue
    x = ng(l.rstrip('-')) + ('' if l.endswith('-') else ' ')
    pos.append(laenge); nrn.append(akt); teile.append(x); laenge += len(x)
body = ''.join(teile)
neu = 0
for e in ohne:
    t0 = ng(e['titel'])
    d = e['ausfertigung'] or ''
    if len(t0) < 18 or not d: continue
    y, mo, ta = d.split('-'); dat = 'vom %d %d %s' % (int(ta), int(mo), y)
    schl = t0[:60]
    treffer = []; a = body.find(schl)
    while a >= 0 and len(treffer) < 30:
        # Datum muss kurz nach dem Titel folgen
        if dat in body[a:a + len(t0) + 260]:
            treffer.append(nrn[bisect.bisect_right(pos, a) - 1])
        a = body.find(schl, a + 1)
    haupt = {x[0] for x in treffer if x}
    if len(haupt) == 1:
        out[e['id']] = treffer[0]; neu += 1
print('zweiter Durchgang', neu, 'ohne jetzt', len(idx) - len(out), file=sys.stderr)
print(sorted(collections.Counter(v[0] for v in out.values()).items()), file=sys.stderr)
ohne2 = [e for e in idx if e['id'] not in out]
praef = collections.Counter(re.sub(r'[\d\s§/\-].*', '', e['abk'])[:10] for e in ohne2)
print(praef.most_common(25), file=sys.stderr)
print('Normen ohne', sum(e['normen'] for e in ohne2), 'von', sum(e['normen'] for e in idx), file=sys.stderr)
print('größte ohne', [(e['abk'], e['normen']) for e in sorted(ohne2, key=lambda e: -e['normen'])[:25]], file=sys.stderr)

# Dritter Durchgang: Abkürzungsregister auch mit geklammertem Standort, römische Buchzahlen
ROEM = {'1': 'I', '2': 'II', '3': 'III', '4': 'IV', '5': 'V', '6': 'VI', '7': 'VII', '8': 'VIII', '9': 'IX', '10': 'X', '11': 'XI', '12': 'XII', '14': 'XIV'}
art3 = collections.Counter(); weg = {}
for e in [e for e in idx if e['id'] not in out]:
    for a in (e['amtabk'], e['abk']):
        if not a: continue
        m = re.fullmatch(r'SGB (\d+)', a)
        k = nk('SGB ' + ROEM[m.group(1)]) if m and m.group(1) in ROEM else nk(a)
        k2 = nk(re.sub(r' (19|20)\d\d$', '', a))
        for kk in (k, k2):
            if kk in R:
                out[e['id']] = R[kk][0]; weg[e['id']] = 'register'; art3['register'] += 1; break
        if e['id'] in out: break
# Vierter Durchgang (Näherung): gleiche Abkürzungsfamilie, alle zugeordneten Geschwister im selben Hauptsachgebiet
def fam(a): return re.sub(r'[\d\s§/].*', '', a or '')
F = collections.defaultdict(collections.Counter)
for e in idx:
    if e['id'] in out and len(fam(e['abk'])) >= 3: F[fam(e['abk'])][out[e['id']][0]] += 1
naeh = {}
for e in [e for e in idx if e['id'] not in out]:
    c = F.get(fam(e['abk']))
    if c and len(c) == 1 and sum(c.values()) >= (2 if len(fam(e['abk'])) >= 4 else 5):
        naeh[e['id']] = list(c)[0]
print('dritter', dict(art3), 'näherung', len(naeh), 'ohne jetzt', len(idx) - len(out) - len(naeh), file=sys.stderr)
rest = [e for e in idx if e['id'] not in out and e['id'] not in naeh]
print(collections.Counter(fam(e['abk'])[:10] for e in rest).most_common(20), file=sys.stderr)
print('Normen ohne', sum(e['normen'] for e in rest), file=sys.stderr)
print('größte ohne', [(e['abk'], e['normen']) for e in sorted(rest, key=lambda e: -e['normen'])[:20]], file=sys.stderr)
alt = json.load(open(ZIEL, encoding='utf-8')) if os.path.exists(ZIEL) else {}
alt.update({'fna': out, 'naeherung': naeh})
json.dump(alt, open(ZIEL, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
print('geschrieben:', ZIEL, file=sys.stderr)
