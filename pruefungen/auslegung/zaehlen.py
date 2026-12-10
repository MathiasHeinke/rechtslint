"""Auslegungskarte: wo das Recht nicht rechnet, sondern delegiert.

O01 zählt unbestimmte Rechtsbegriffe, O02 Ermessen (kann, soll, in der Regel,
Ermessen). Beides sind Messgrößen der Stufe L4, keine Fehler.

Quelle: daten/bund/*.json (Strang A), nur geltende Normen, Text aus absaetze.
Begriffe und Muster: begriffe.tsv (eine Zeile je Begriff, mit Begründung).
Lesungen der Stichproben: lesungen.tsv (von Hand, hier nur eingelesen).

Aufruf: python3 pruefungen/auslegung/zaehlen.py   (auch aus graph/bauen.py)
"""
import csv
import glob
import json
import math
import os
import hashlib
import re
import statistics

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))
DATEN = os.path.join(WURZEL, 'daten', 'bund')
BEFUNDE = os.path.join(WURZEL, 'befunde')

BUCHST = 'A-Za-zÄÖÜäöüß'
WORT = re.compile(f'[{BUCHST}]+')
STELLE = re.compile(
    r'Behörde|Finanzamt|Finanzämter|Gericht|Ministeri|Bundesregierung|Landesregierung|'
    r'Bundesanstalt|Bundesamt|Bundesagentur|Bundesnetzagentur|zuständige[nr]? Stelle|'
    r'Kommission|Träger|Kasse|Verwaltung|Kammer|Senat|Prüfstelle|Polizei|Gemeinde|'
    r'Bundesbank|Aufsicht|Bundeskartellamt|Bundesrat|Bundestag|Präsident|Vorstand|'
    r'Ausschuss|Bundesminister|Landesminister|Generalbundesanwalt|Staatsanwaltschaft|'
    r'Bundeszentralamt|Familienkasse|Stiftung|Beauftragte|Hauptzollamt|Zollverwaltung',
    re.I)
AMT = re.compile(r'(?<![a-zäöüß])(?:[A-ZÄÖÜ][a-zäöüß]*amt|Amt)(?:es|s)?(?![a-zäöüß])')
VERNEINT = re.compile(r'^\s+(?:nicht|kein\w*|weder|nur dann nicht)\b', re.I)
SATZGRENZE = re.compile(r'(?<=[.;:])\s+(?=\d?[A-ZÄÖÜ(])|\n')
KLASSEN_O02 = ('kern', 'soll', 'kann')
ANLAGE = re.compile(r'/(?:anlage|anhang)')  # Anlagen und Anhänge: oft Tabellen, verdünnen die Dichte


def begriffe():
    with open(os.path.join(HIER, 'begriffe.tsv'), encoding='utf-8') as f:
        zeilen = list(csv.DictReader(f, delimiter='\t'))
    for z in zeilen:
        z['re'] = re.compile(f'(?<![{BUCHST}])(?:{z["muster"]})(?![{BUCHST}])', re.I)
    return zeilen


def satz_um(text, a, b):
    """Satz (oder Nummer) um die Fundstelle, höchstens 400 Zeichen."""
    links = 0
    for m in SATZGRENZE.finditer(text, 0, a):
        links = m.end()
    m = SATZGRENZE.search(text, b)
    rechts = m.start() if m else len(text)
    links = max(links, a - 250)
    rechts = min(rechts, b + 250)
    return text[links:rechts].strip()


def normen():
    for pfad in sorted(glob.glob(os.path.join(DATEN, '*.json'))):
        with open(pfad, encoding='utf-8') as f:
            g = json.load(f)
        for n in g.get('normen', []):
            if n.get('status') != 'geltend':
                continue
            yield g, n


def quantil(xs, p):
    xs = sorted(xs)
    if not xs:
        return 0
    k = (len(xs) - 1) * p
    lo, hi = math.floor(k), math.ceil(k)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def wilson(k, n, z=1.96):
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (round(c - h, 3), round(c + h, 3))


def zaehlen():
    B = begriffe()
    norm_zeilen, treffer = [], []
    for g, n in normen():
        z = {'id': n['id'], 'gesetz': g['id'], 'woerter': 0}
        for b in B:
            z[b['schluessel']] = 0
        z['kann_stelle'] = 0
        for ab in n.get('absaetze', []):
            text = ab.get('text') or ''
            if not text:
                continue
            z['woerter'] += len(WORT.findall(text))
            for b in B:
                for m in b['re'].finditer(text):
                    z[b['schluessel']] += 1
                    t = {'ort': n['id'], 'absatz': ab.get('nr'), 'code': b['code'],
                         'schluessel': b['schluessel'], 'klasse': b['klasse'],
                         'wort': m.group(0), 'start': m.start(),
                         'satz': None, 'stelle': False}
                    if b['schluessel'] == 'kann':
                        satz = satz_um(text, m.start(), m.end())
                        t['satz'] = satz
                        t['stelle'] = bool(STELLE.search(satz) or AMT.search(satz)) and not VERNEINT.match(text[m.end():m.end() + 20])
                        if t['stelle']:
                            z['kann_stelle'] += 1
                    t['_text'] = text
                    treffer.append(t)
        norm_zeilen.append(z)
    return B, norm_zeilen, treffer


def summen(z, B):
    o01k = sum(z[b['schluessel']] for b in B if b['code'] == 'O01' and b['klasse'] == 'kern')
    o01w = sum(z[b['schluessel']] for b in B if b['code'] == 'O01' and b['klasse'] == 'weit')
    o02k = sum(z[b['schluessel']] for b in B if b['code'] == 'O02' and b['klasse'] == 'kern')
    return o01k, o01w, o02k, z['soll'], z['kann'], z['kann_stelle']


def schreibe_tsv(pfad, kopf, zeilen):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(kopf)
        w.writerows(zeilen)


def je1000(x, w):
    return round(1000 * x / w, 2) if w else 0.0


# ---------------------------------------------------------------- Stichproben

def stichprobe(treffer):
    """Stabile Stichprobe, gewichtet nach Treffern: O01 25 kern + 25 weit,
    O02 10 kern + 15 soll + 25 kann. Je Klasse die Treffer mit dem kleinsten
    SHA-1 ihres Schlüssels; ändert sich ein Muster, fallen nur betroffene
    Treffer heraus und die Nachrücker brauchen eine neue Lesung."""
    plan = {('O01', 'kern'): 25, ('O01', 'weit'): 25,
            ('O02', 'kern'): 10, ('O02', 'soll'): 15, ('O02', 'kann'): 25}
    out = {'O01': [], 'O02': []}
    for (code, kl), k in plan.items():
        pool = [t for t in treffer if t['code'] == code and t['klasse'] == kl]
        def h(t):
            return hashlib.sha1(f"{t['ort']}|{t['absatz']}|{t['start']}|{t['schluessel']}|2026-12-10".encode()).hexdigest()
        for t in sorted(pool, key=h)[:k]:
            text = t['_text']
            a = max(0, t['start'] - 160)
            b = min(len(text), t['start'] + len(t['wort']) + 160)
            ctx = (text[a:t['start']] + '[[' + t['wort'] + ']]' +
                   text[t['start'] + len(t['wort']):b]).replace('\n', ' ').replace('\t', ' ')
            out[code].append({'schluessel_lesung': f"{t['ort']}|{t['absatz']}|{t['start']}|{t['schluessel']}",
                              'ort': t['ort'], 'absatz': t['absatz'] or '',
                              'schluessel': t['schluessel'], 'klasse': kl,
                              'stelle': 'ja' if t['stelle'] else ('nein' if t['schluessel'] == 'kann' else ''),
                              'kontext': ctx})
    return out


def lesungen():
    pfad = os.path.join(HIER, 'lesungen.tsv')
    if not os.path.exists(pfad):
        return {}
    with open(pfad, encoding='utf-8') as f:
        return {z['schluessel_lesung']: z for z in csv.DictReader(f, delimiter='\t')}


def quoten(proben, les):
    erg = {}
    for code, zs in proben.items():
        for z in zs:
            l = les.get(z['schluessel_lesung'])
            z['urteil'] = l['urteil'] if l else ''
            z['grund'] = l['grund'] if l else ''
        gruppen = {}
        for z in zs:
            gruppen.setdefault(z['klasse'], []).append(z)
            if z['schluessel'] == 'kann':
                gruppen.setdefault('kann_stelle_' + z['stelle'], []).append(z)
        for kl, g in gruppen.items():
            gelesen = [z for z in g if z['urteil'] in ('treffer', 'fehltreffer')]
            k = sum(z['urteil'] == 'treffer' for z in gelesen)
            erg[f'{code}_{kl}'] = {'n': len(g), 'gelesen': len(gelesen), 'treffer': k,
                                   'quote': round(k / len(gelesen), 3) if gelesen else None,
                                   'wilson95': wilson(k, len(gelesen))}
    return erg


# ---------------------------------------------------------------- Hauptlauf

def bauen():
    B, NZ, T = zaehlen()
    keys = [b['schluessel'] for b in B]

    # je Norm
    zeilen = []
    for z in NZ:
        o01k, o01w, o02k, soll, kann, ks = summen(z, B)
        zeilen.append([z['id'], z['woerter'], o01k, o01w, o02k, soll, kann, ks,
                       je1000(o01k, z['woerter']), je1000(o02k + soll + ks, z['woerter'])]
                      + [z[k] for k in keys])
    kopf_n = ['id', 'woerter', 'o01_kern', 'o01_weit', 'o02_kern', 'o02_soll', 'o02_kann',
              'o02_kann_stelle', 'o01_kern_je_1000', 'o02_eng_je_1000'] + keys
    schreibe_tsv(os.path.join(HIER, 'kennzahlen-normen.tsv'), kopf_n, zeilen)

    # je Gesetz
    G = {}
    for z in NZ:
        a = G.setdefault(z['gesetz'], {'normen': 0, 'woerter': 0, **{k: 0 for k in keys}, 'kann_stelle': 0,
                                       'normen_mit_o01_kern': 0, 'normen_mit_o02_eng': 0})
        a['normen'] += 1
        a['woerter'] += z['woerter']
        for k in keys + ['kann_stelle']:
            a[k] += z[k]
        o01k, _, o02k, soll, _, ks = summen(z, B)
        a['normen_mit_o01_kern'] += o01k > 0
        a['normen_mit_o02_eng'] += (o02k + soll + ks) > 0
    gz = []
    for gid, a in sorted(G.items()):
        o01k, o01w, o02k, soll, kann, ks = summen(a, B)
        gz.append([gid, a['normen'], a['woerter'], o01k, o01w, o02k, soll, kann, ks,
                   je1000(o01k, a['woerter']), je1000(o02k + soll + ks, a['woerter']),
                   a['normen_mit_o01_kern'], a['normen_mit_o02_eng']])
    kopf_g = ['id', 'normen', 'woerter', 'o01_kern', 'o01_weit', 'o02_kern', 'o02_soll', 'o02_kann',
              'o02_kann_stelle', 'o01_kern_je_1000', 'o02_eng_je_1000',
              'normen_mit_o01_kern', 'normen_mit_o02_eng']
    schreibe_tsv(os.path.join(HIER, 'kennzahlen-gesetze.tsv'), kopf_g, gz)

    # je Begriff
    bz = []
    for b in B:
        k = b['schluessel']
        ts = [t for t in T if t['schluessel'] == k]
        bz.append([b['code'], k, b['klasse'], len(ts), len({t['ort'] for t in ts}),
                   len({t['ort'].rsplit('/', 1)[0] for t in ts})])
    bz.sort(key=lambda r: (r[0], -r[3]))
    schreibe_tsv(os.path.join(HIER, 'begriffe-zaehlung.tsv'),
                 ['code', 'schluessel', 'klasse', 'treffer', 'normen', 'gesetze'], bz)

    # Ranglisten: Dichte je Gesetz, nur Gesetze ab 5.000 Wörtern
    MINW = 5000
    gross = [r for r in gz if r[2] >= MINW]
    rl = os.path.join(HIER, 'ranglisten')
    schreibe_tsv(os.path.join(rl, 'o01-dichteste-gesetze-30.tsv'), kopf_g,
                 sorted(gross, key=lambda r: -r[9])[:30])
    schreibe_tsv(os.path.join(rl, 'o02-dichteste-gesetze-30.tsv'), kopf_g,
                 sorted(gross, key=lambda r: -r[10])[:30])
    schreibe_tsv(os.path.join(rl, 'o01-duennste-gesetze-30.tsv'), kopf_g,
                 sorted(gross, key=lambda r: r[9])[:30])

    # Stichproben und Quoten
    proben = stichprobe(T)
    les = lesungen()
    q = quoten(proben, les)
    for code, zs in proben.items():
        schreibe_tsv(os.path.join(HIER, 'stichproben', f'{code}.tsv'),
                     ['schluessel_lesung', 'ort', 'absatz', 'schluessel', 'klasse', 'stelle',
                      'urteil', 'grund', 'kontext'],
                     [[z[k] for k in ('schluessel_lesung', 'ort', 'absatz', 'schluessel', 'klasse',
                                      'stelle', 'urteil', 'grund', 'kontext')] for z in zs])

    # Verteilung und Schwellen für die Befundlisten
    mit_text = [z for z in NZ if z['woerter'] >= 50]
    o01k_n = [summen(z, B)[0] for z in mit_text]
    o02e_n = [summen(z, B)[2] + summen(z, B)[3] + summen(z, B)[5] for z in mit_text]
    s01 = max(1, math.ceil(quantil(o01k_n, 0.99)))
    s02 = max(1, math.ceil(quantil(o02e_n, 0.99)))

    je_ort = {}
    for t in T:
        je_ort.setdefault(t['ort'], []).append(t)

    def befund(code, schwelle, wert):
        rows = []
        for z in mit_text:
            v = wert(z)
            if v < schwelle:
                continue
            o01k, o01w, o02k, soll, kann, ks = summen(z, B)
            if code == 'O01':
                tt = [t for t in je_ort[z['id']] if t['code'] == 'O01' and t['klasse'] == 'kern']
            else:
                tt = [t for t in je_ort[z['id']] if t['code'] == 'O02' and
                      (t['klasse'] in ('kern', 'soll') or t['stelle'])]
            haeufig = {}
            for t in tt:
                k = 'kann-stelle' if t['schluessel'] == 'kann' else t['schluessel']
                haeufig[k] = haeufig.get(k, 0) + 1
            erst = tt[0]
            gii = z['id'].split('/')[1]
            rows.append({'code': code, 'ort': z['id'], 'absatz': erst['absatz'],
                         'zitat': satz_um(erst['_text'], erst['start'], erst['start'] + len(erst['wort']))[:300],
                         'ziel': None, 'stufe': 'kandidat', 'pruefstufe': 'L4', 'art': 'messgroesse',
                         'beleg': f"bund/{gii}", 'notiz': (
                             f"Messgröße, kein Fehler: {v} Stellen ({_k(je1000(v, z['woerter']))} je 1.000 Wörter, "
                             f"Schwelle {schwelle}); " + ', '.join(f'{k} {n}' for k, n in
                                                                  sorted(haeufig.items(), key=lambda x: -x[1]))),
                         'vorschlag': '',
                         'werte': {'woerter': z['woerter'], 'o01_kern': o01k, 'o01_weit': o01w,
                                   'o02_kern': o02k, 'o02_soll': soll, 'o02_kann': kann, 'o02_kann_stelle': ks}})
        rows.sort(key=lambda r: -(r['werte']['o01_kern'] if code == 'O01' else
                                  r['werte']['o02_kern'] + r['werte']['o02_soll'] + r['werte']['o02_kann_stelle']))
        for i, r in enumerate(rows, 1):
            r['id'] = f'{code}-{i:06d}'
        with open(os.path.join(BEFUNDE, f'{code}.jsonl'), 'w', encoding='utf-8') as f:
            for r in rows:
                r = {'id': r.pop('id'), **r}
                f.write(json.dumps(r, ensure_ascii=False) + '\n')
        return len(rows)

    n01 = befund('O01', s01, lambda z: summen(z, B)[0])
    n02 = befund('O02', s02, lambda z: summen(z, B)[2] + summen(z, B)[3] + summen(z, B)[5])

    ges = {k: sum(z[k] for z in NZ) for k in keys + ['kann_stelle']}
    ohne = [z for z in NZ if not ANLAGE.search(z['id'])]
    ohne_w = sum(z['woerter'] for z in ohne)
    ohne_o01 = sum(summen(z, B)[0] for z in ohne)
    ohne_o02 = sum(summen(z, B)[2] + summen(z, B)[3] + summen(z, B)[5] for z in ohne)

    def schaetzung(teile):
        mitte, lo, hi = 0.0, 0.0, 0.0
        for anzahl, schl in teile:
            e = q.get(schl) or {}
            if not e.get('gelesen'):
                return None
            mitte += anzahl * e['quote']
            lo += anzahl * e['wilson95'][0]
            hi += anzahl * e['wilson95'][1]
        return {'schaetzung': round(mitte), 'unten95': round(lo), 'oben95': round(hi)}
    ges_w = sum(z['woerter'] for z in NZ)
    o01k, o01w, o02k, soll, kann, ks = summen(ges, B)
    v = {
        'quelle': 'daten/bund (Strang A), nur geltende Normen',
        'normen': len(NZ), 'normen_ab_50_woertern': len(mit_text), 'woerter': ges_w,
        'gesetze': len(G),
        'o01_kern': o01k, 'o01_weit': o01w, 'o02_kern': o02k, 'o02_soll': soll,
        'o02_kann': kann, 'o02_kann_stelle': ks,
        'o01_kern_je_1000': je1000(o01k, ges_w), 'o02_eng_je_1000': je1000(o02k + soll + ks, ges_w),
        'o01_kern_je_1000_ohne_anlagen': je1000(ohne_o01, ohne_w),
        'o02_eng_je_1000_ohne_anlagen': je1000(ohne_o02, ohne_w),
        'normen_mit_o01_kern': sum(1 for x in o01k_n if x > 0),
        'normen_mit_o02_eng': sum(1 for x in o02e_n if x > 0),
        'anteil_normen_mit_o01_kern': round(sum(1 for x in o01k_n if x > 0) / len(mit_text), 3),
        'anteil_normen_mit_o02_eng': round(sum(1 for x in o02e_n if x > 0) / len(mit_text), 3),
        'verteilung_o01_kern_je_norm': {p: quantil(o01k_n, p / 100) for p in (50, 75, 90, 99)} | {'max': max(o01k_n)},
        'verteilung_o02_eng_je_norm': {p: quantil(o02e_n, p / 100) for p in (50, 75, 90, 99)} | {'max': max(o02e_n)},
        'schwelle_O01': s01, 'schwelle_O02': s02, 'befunde_O01': n01, 'befunde_O02': n02,
        'stichproben': q,
        'hochrechnung_o01': schaetzung([(o01k, 'O01_kern'), (o01w, 'O01_weit')]),
        'hochrechnung_o02': schaetzung([(o02k, 'O02_kern'), (soll, 'O02_soll'), (kann, 'O02_kann')]),
        'hochrechnung_hinweis': ('Summe aus Treffern je Klasse mal gelesener Trefferquote; Grenzen aus den '
                                 'Wilson-Intervallen je Klasse, aufsummiert (grob, eher zu weit).'),
        'ranglisten_mindestgroesse_woerter': MINW,
    }
    with open(os.path.join(HIER, 'verteilung.json'), 'w', encoding='utf-8') as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    return v, NZ, T, B


def alles():
    v, NZ, T, B = bauen()
    koepfe(v)
    v['bauvorhaben'] = {n: [{x: k[x] for x in ('weg', 'normen', 'woerter', 'o01_kern', 'o02_eng',
                                                'o01_kern_je_1000', 'o02_eng_je_1000',
                                                'o01_kern_je_1000_ohne_anlagen', 'o02_eng_je_1000_ohne_anlagen')}
                            for k in e['ketten']] for n, e in bau(NZ, T, B, v['stichproben']).items()}
    with open(os.path.join(HIER, 'verteilung.json'), 'w', encoding='utf-8') as f:
        json.dump(v, f, ensure_ascii=False, indent=1)
    return v


# ---------------------------------------------------------------- Fallstudie Bauvorhaben

def bau(NZ, T, B, quoten_):
    """Offene Begriffe je Verfahrensschritt und entlang der Schrittketten.

    Zählt ganze Normen, weil schritte.json Normen und keine Absätze nennt; § 35 BauGB
    zählt also auch dort mit, wo der Schritt nur einen Absatz braucht. Eine Norm wird
    auf einer Kette nur einmal gezählt."""
    pfad = os.path.join(WURZEL, 'fallstudien', 'bauvorhaben', 'schritte.json')
    with open(pfad, encoding='utf-8') as f:
        S = json.load(f)
    nz = {z['id']: z for z in NZ}
    je_ort = {}
    for t in T:
        je_ort.setdefault(t['ort'], []).append(t)

    def offen(nid):
        """Kernbegriffe O01 und enges Ermessen O02 (Ermessen, in der Regel, soll, kann mit Stelle)."""
        out = {}
        for t in je_ort.get(nid, []):
            if (t['code'] == 'O01' and t['klasse'] == 'kern') or \
               (t['code'] == 'O02' and (t['klasse'] in ('kern', 'soll') or t['stelle'])):
                out[t['schluessel']] = out.get(t['schluessel'], 0) + 1
        return out

    erg = {}
    for name, sz in S['szenarien'].items():
        schritte = {s['nr']: s for s in sz['schritte']}
        zeilen = []
        for s in sz['schritte']:
            normen = []
            for nid in s['normen']:
                o = offen(nid)
                z = nz.get(nid)
                normen.append({'norm': nid, 'woerter': z['woerter'] if z else None,
                               'o01_kern': sum(v for k, v in o.items() if k in O01_KERN(B)),
                               'o02_eng': sum(v for k, v in o.items() if k not in O01_KERN(B)),
                               'begriffe': o, 'im_bestand': z is not None})
            zeilen.append({'nr': s['nr'], 'titel': s['titel'], 'nach': s['nach'],
                           'o01_kern': sum(n['o01_kern'] for n in normen),
                           'o02_eng': sum(n['o02_eng'] for n in normen),
                           'woerter': sum(n['woerter'] or 0 for n in normen),
                           'normen': normen})
        # Ketten: alle Wege von einem Startschritt bis zu einem Endschritt
        nachf = {nr: [x for x in schritte if nr in schritte[x]['nach']] for nr in schritte}
        starts = [nr for nr, s in schritte.items() if not s['nach']]
        ketten = []

        def gehe(nr, weg):
            weg = weg + [nr]
            if not nachf[nr]:
                ketten.append(weg)
            for x in nachf[nr]:
                gehe(x, weg)
        for s0 in starts:
            gehe(s0, [])
        zz = {z['nr']: z for z in zeilen}
        kett = []
        for weg in ketten:
            gesehen, o1, o2, begr, wo = set(), 0, 0, {}, 0
            wo_x, o1_x, o2_x = 0, 0, 0
            stufen = []
            for nr in weg:
                for n in zz[nr]['normen']:
                    if n['norm'] in gesehen:
                        continue
                    gesehen.add(n['norm'])
                    wo += n['woerter'] or 0
                    if not ANLAGE.search(n['norm']):
                        wo_x += n['woerter'] or 0
                        o1_x += n['o01_kern']
                        o2_x += n['o02_eng']
                    o1 += n['o01_kern']
                    o2 += n['o02_eng']
                    for k, v in n['begriffe'].items():
                        begr[k] = begr.get(k, 0) + v
                stufen.append({'nr': nr, 'o01_kern_kumuliert': o1, 'o02_eng_kumuliert': o2})
            kett.append({'weg': weg, 'normen': len(gesehen), 'woerter': wo, 'o01_kern': o1, 'o02_eng': o2,
                         'o01_kern_je_1000': je1000(o1, wo), 'o02_eng_je_1000': je1000(o2, wo),
                         'o01_kern_je_1000_ohne_anlagen': je1000(o1_x, wo_x),
                         'o02_eng_je_1000_ohne_anlagen': je1000(o2_x, wo_x),
                         'begriffe': dict(sorted(begr.items(), key=lambda x: -x[1])), 'stufen': stufen})
        kett.sort(key=lambda k: -(k['o01_kern'] + k['o02_eng']))
        erg[name] = {'schritte': zeilen, 'ketten': kett}

    hinweis = ('Messgröße, kein Fehler. Gezählt sind Kernbegriffe O01 und enges Ermessen O02 '
               '(Ermessen, in der Regel, soll, kann mit einer Stelle im Satz) in den ganzen Normen, '
               'die schritte.json je Schritt nennt. Die Rohzahlen enthalten Fehltreffer; Trefferquoten '
               'aus den gelesenen Stichproben stehen in pruefungen/auslegung/verteilung.json. '
               'Hypothese (unbelegt, keine Quelle zu Verfahrensdauern): Verfahren hängen dort, '
               'wo sich offene Begriffe hintereinander stapeln.')
    out = {'hinweis': hinweis, 'stichprobenquoten': quoten_, **erg}
    ziel = os.path.join(WURZEL, 'fallstudien', 'bauvorhaben', 'auslegung.json')
    with open(ziel, 'w', encoding='utf-8') as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    # Mermaid: Schritte mit Zahl offener Stellen
    zl = ['%% Offene Begriffe je Verfahrensschritt (O01 Kern / O02 eng), erzeugt aus schritte.json',
          '%% und pruefungen/auslegung. Messgröße, kein Fehler; Rohzahlen ohne Abzug der Fehltreffer.',
          'flowchart LR']
    for name, e in erg.items():
        zl.append(f'  subgraph {name}')
        for z in e['schritte']:
            zl.append(f'    {z["nr"]}["{z["nr"]} {z["titel"][:38]}<br/>O01 {z["o01_kern"]} · O02 {z["o02_eng"]}"]')
        for z in e['schritte']:
            for v in z['nach']:
                zl.append(f'    {v} --> {z["nr"]}')
        zl.append('  end')
    with open(os.path.join(WURZEL, 'fallstudien', 'bauvorhaben', 'auslegung.mmd'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(zl) + '\n')
    return erg


def O01_KERN(B):
    return {b['schluessel'] for b in B if b['code'] == 'O01' and b['klasse'] == 'kern'}


# ---------------------------------------------------------------- Köpfe der Befunddateien

def _k(x):
    return str(x).replace('.', ',')


def _z(x):
    return f'{x:,}'.replace(',', '.')


def koepfe(v):
    q = v['stichproben']

    def qs(k):
        e = q.get(k) or {}
        if not e.get('gelesen'):
            return 'ungelesen'
        lo, hi = e['wilson95']
        return f"{e['treffer']} von {e['gelesen']} ({round(100 * lo)}–{round(100 * hi)} % bei 95 %)"

    for code in ('O01', 'O02'):
        rows = [json.loads(l) for l in open(os.path.join(BEFUNDE, f'{code}.jsonl'), encoding='utf-8')]
        if code == 'O01':
            titel = 'O01 Unbestimmte Rechtsbegriffe (Messgröße, kein Fehler)'
            was = ('Stellen, an denen ein Gesetz statt einer Regel einen Wertungsbegriff setzt („angemessen“, '
                   '„unverzüglich“, „wichtiger Grund“, „zumutbar“, „öffentliches Interesse“, „Treu und Glauben“ …). '
                   'Liste, Muster und Begründung je Begriff: `pruefungen/auslegung/begriffe.tsv`. Klasse *kern* sind '
                   'klassische Wertungsbegriffe, Klasse *weit* sind Wörter wie „erforderlich“ oder „wesentlich“, die oft, '
                   'aber nicht immer Wertung verlangen.')
            zahlen = (f"Treffer im Bundesrecht: kern {_z(v['o01_kern'])}, weit {_z(v['o01_weit'])} "
                      f"({_k(v['o01_kern_je_1000'])} Kerntreffer je 1.000 Wörter). "
                      f"{_z(v['normen_mit_o01_kern'])} von {_z(v['normen_ab_50_woertern'])} Normen ab 50 Wörtern "
                      f"({round(100 * v['anteil_normen_mit_o01_kern'])} %) enthalten mindestens einen Kernbegriff.")
            quote = f"Trefferquote, gelesen: kern {qs('O01_kern')}, weit {qs('O01_weit')}."
            hr = v.get('hochrechnung_o01')
            schwelle = v['schwelle_O01']
            mass = 'Kerntreffer je Norm'
        else:
            titel = 'O02 Ermessen: kann, soll, in der Regel (Messgröße, kein Fehler)'
            was = ('Stellen, an denen das Gesetz einer Behörde, einem Gericht, Prüfer oder Normgeber einen '
                   'Entscheidungsspielraum lässt. Gezählt: „Ermessen“ und „in der Regel“ (Klasse kern), „soll/sollen“, '
                   '„kann/können“. Für „kann“ zusätzlich die Teilmenge *kann-stelle*: Im selben Satz steht eine '
                   'Stelle (Behörde, Amt, Gericht, Ministerium, Kasse …) und kein „nicht“ direkt dahinter.')
            zahlen = (f"Treffer im Bundesrecht: Ermessen und in der Regel {_z(v['o02_kern'])}, soll {_z(v['o02_soll'])}, "
                      f"kann {_z(v['o02_kann'])}, davon kann-stelle {_z(v['o02_kann_stelle'])}. "
                      f"Eng gezählt (kern + soll + kann-stelle) {_k(v['o02_eng_je_1000'])} je 1.000 Wörter; "
                      f"{_z(v['normen_mit_o02_eng'])} Normen ab 50 Wörtern ({round(100 * v['anteil_normen_mit_o02_eng'])} %) "
                      f"haben mindestens eine solche Stelle.")
            quote = (f"Trefferquote, gelesen: kern {qs('O02_kern')}, soll {qs('O02_soll')}, kann {qs('O02_kann')}; "
                     f"innerhalb „kann“: mit Stelle {qs('O02_kann_stelle_ja')}, ohne Stelle {qs('O02_kann_stelle_nein')}. "
                     f"Viele „kann“ sind Rechte Privater oder bloße Möglichkeit.")
            hr = v.get('hochrechnung_o02')
            schwelle = v['schwelle_O02']
            mass = 'engen Ermessensstellen (kern + soll + kann-stelle)'
        hrt = (f"Hochgerechnet mit den Quoten etwa {_z(hr['schaetzung'])} echte Stellen "
               f"(grob {_z(hr['unten95'])} bis {_z(hr['oben95'])}).") if hr else ''
        zl = [f'# {titel}', '',
              'Erzeugt von `pruefungen/auslegung/zaehlen.py`. Daten: '
              f'`{code}.jsonl`, je Norm `pruefungen/auslegung/kennzahlen-normen.tsv`, je Gesetz `kennzahlen-gesetze.tsv`.', '',
              '**Stufe L4.** Das Recht rechnet hier nicht, es delegiert an Wertung. Das ist so gewollt und oft '
              'richtig. Diese Datei misst, wo und wie dicht. **Kein Eintrag ist ein Fehler**; das Feld `stufe` '
              'steht nur wegen des gemeinsamen Formats auf „kandidat“, `art` ist „messgroesse“.', '',
              f'**Was gezählt wird.** {was}', '',
              f'**Zahlen.** {zahlen}', '',
              f'**Genauigkeit.** {quote} {hrt} Gelesen von Claude Opus 5.5 (eine Lesung), Kriterien und Urteile in '
              '`pruefungen/auslegung/lesungen.tsv`, Stichproben in `pruefungen/auslegung/stichproben/`.', '',
              f'**Welche Normen hier stehen.** Normen ab 50 Wörtern mit mindestens {schwelle} {mass}: das 99. Perzentil '
              f'der Verteilung (Median 0, 90. Perzentil 2). {len(rows)} Normen. Gezählt sind Rohtreffer; die Zahl '
              'enthält Fehltreffer im Umfang der Quote oben.', '',
              '**Was es nicht heißt.** Viele offene Begriffe machen eine Norm nicht schlecht. Ob eine Wertung '
              'besser durch eine Zahl ersetzt würde, ist eine Frage für den Teil „Vorschläge“, nicht für diese Liste.', '',
              '## Die ersten 25', '', '| Befund | Ort | Wörter | Notiz |', '|---|---|---|---|']
        for r in rows[:25]:
            zl.append(f"| {r['id']} | `{r['ort']}` | {r['werte']['woerter']} | {r['notiz']} |")
        with open(os.path.join(BEFUNDE, f'{code}.md'), 'w', encoding='utf-8') as f:
            f.write('\n'.join(zl) + '\n')


if __name__ == '__main__':
    v = alles()
    print(json.dumps({k: v[k] for k in v if k != 'stichproben'}, ensure_ascii=False, indent=1))
    print(json.dumps(v['stichproben'], ensure_ascii=False))
