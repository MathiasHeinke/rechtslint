"""Blindes Lesepaket für strittige Verweisfunde (Strang F).

Vergleicht unsere Befunde V01 und V02 mit den Fehlerlisten des Nachbarprojekts
lean-german-law (MIT, Kevin Gruetters), zieht je Gruppe eine stabile
Stichprobe und schreibt Lesepakete für ein Modell einer anderen Familie.
Der Leser erfährt nicht, wer den Fund hat.

  python3 -I pruefungen/gegenlesen/verweispaket.py bauen  <zielordner>
  python3 -I pruefungen/gegenlesen/verweispaket.py bauen-aus-abgleich <zielordner> [nur-wir|rest]
  python3 -I pruefungen/gegenlesen/verweispaket.py lesen  <zielordner> [--parallel 3]
  python3 -I pruefungen/gegenlesen/verweispaket.py werten <zielordner>
"""
import collections, csv, hashlib, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

WURZEL = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NACHBAR = os.path.join(WURZEL, 'nachbar', 'lean-german-law', 'results')
MODELL = 'gemini-4-neon-high'
JE_GRUPPE, JE_PAKET = 12, 8

AUFTRAG = """Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen {n} Fälle. Jeder Fall zeigt eine Vorschrift des Bundesrechts im heutigen Wortlaut der nichtamtlichen Konsolidierung (gesetze-im-internet.de), einen Verweis, der darin stehen soll, und den heutigen Stand der Vorschrift, auf die er zeigen soll.

Aufgabe je Fall: Lies den Text selbst und entscheide.
- "toter_verweis": Der Verweis steht so im Text und zeigt auf eine Vorschrift oder Gliederungsstelle, die es heute nicht gibt oder die weggefallen ist, und nichts im Text erklärt das.
- "gewollt_historisch": Der Verweis meint erkennbar altes Recht (Übergangsrecht, Altfälle, eine ausdrücklich genannte frühere Fassung, ein Gesetz mit Datum und Fundstelle).
- "verweis_in_ordnung": Die gemeinte Vorschrift gibt es heute, der Verweis trifft sie.
- "kein_solcher_verweis": Der genannte Verweis steht so nicht im Text, oder er meint erkennbar ein anderes Gesetz oder eine andere Stelle als angegeben.
- "unklar": aus dem gezeigten Text nicht zu entscheiden.

Sei streng in beide Richtungen. Stütze dich nur auf den gezeigten Text, benutze keine Werkzeuge und kein Vorwissen über spätere Änderungen. Manche Fälle sind Vergleichsfälle ohne Mangel.

Antworte ausschließlich mit einem JSON-Array mit genau {n} Objekten, eines je Fall, in der Reihenfolge der Fälle:
- "fall": Nummer
- "urteil": einer der fünf Werte
- "stelle": wörtliches Zitat des Verweises aus dem Text, höchstens 160 Zeichen, sonst ""
- "begruendung": ein bis zwei Sätze
"""


def nl(s):
    return re.sub(r'^-+', '', s.replace('_', '-').lower())


def lab(s):
    return re.sub(r'\s+', '', str(s or '')).lower()


def sha(k):
    return hashlib.sha1('|'.join(k).encode()).hexdigest()


def ihre(datei, mit_absatz=False):
    d = collections.defaultdict(list)
    for r in csv.DictReader(open(os.path.join(NACHBAR, datei), encoding='utf-8')):
        m = re.match(r'abs:([^/]+)', r.get('target_path') or '')
        k = (nl(r['law']), lab(r['src_label']), nl(r['target_slug']), lab(r['target_label']))
        if mit_absatz:
            if not m:
                continue
            k += (lab(m.group(1)),)
        d[k].append((None, r['text'], m.group(1) if m else None))
    return d


def unsere(code, absatzebene=False):
    """Normebene: Schlüssel ohne Zielabsatz. Absatzebene: mit Zielabsatz."""
    d = collections.defaultdict(list)
    for name in (code, code + '-gefiltert'):
        pfad = os.path.join(WURZEL, 'befunde', name + '.jsonl')
        if not os.path.exists(pfad):
            continue
        for z in open(pfad, encoding='utf-8'):
            b = json.loads(z)
            o, zi = b['ort'].split('/'), (b.get('ziel') or '//').split('/')
            if (b.get('ebene') != 'norm') != absatzebene:
                continue
            if len(o) >= 3 and len(zi) >= 3:
                d[(o[1], lab(o[2]), zi[1], lab(zi[2])) + ((lab(b.get('ziel_absatz')),) if absatzebene else ())].append((name, b.get('roh') or '', b.get('ziel_absatz')))
    return d


_gesetze = {}


def gesetz(slug):
    if slug not in _gesetze:
        pfad = os.path.join(WURZEL, 'daten', 'bund', slug + '.json')
        _gesetze[slug] = json.load(open(pfad, encoding='utf-8')) if os.path.exists(pfad) else None
    return _gesetze[slug]


def norm(slug, label):
    g = gesetz(slug)
    if not g:
        return None, None
    for n in g['normen']:
        if lab(n['id'].split('/')[-1]) == label:
            return g, n
    return g, None


def absatztext(a):
    text, nr = a.get('text') or '', a.get('nr')
    return text if not nr or text.lstrip().startswith(f'({nr})') else f'({nr}) {text}'


def normtext(n, grenze):
    t = '\n'.join(absatztext(a) for a in n['absaetze'])
    return t if len(t) <= grenze else t[:grenze] + ' […]'


def ausschnitt(n, roh, grenze=2600):
    t = normtext(n, 10 ** 9)
    if len(t) <= grenze:
        return t
    kern = re.sub(r'\s+', ' ', roh)[:40]
    i = t.find(kern) if kern else -1
    if i < 0:
        return t[:grenze] + ' […]'
    a = max(0, i - grenze // 2)
    return ('[…] ' if a else '') + t[a:a + grenze] + ' […]'


def zielstand(slug, label, absatz=None):
    g, n = norm(slug, label)
    if g is None:
        return f'Ein Gesetz mit der Kennung „{slug}“ ist im heutigen Bestand nicht vorhanden.'
    kopf = f"{g.get('abk') or g['titel']}"
    if n is None:
        nah = [x['bez'] for x in g['normen'] if x.get('bez')][:400]
        zahl = re.match(r'\d+', label)
        if zahl:
            z = int(zahl.group())
            nah = [b for b in nah if re.search(r'\d+', b) and abs(int(re.search(r'\d+', b).group()) - z) <= 3][:12]
        else:
            nah = nah[:12]
        return f'{kopf}: Eine Einheit „{label}“ ist nicht vorhanden. Benachbarte Einheiten: {", ".join(nah) or "keine"}.'
    if n.get('status') == 'weggefallen' or all(a.get('weggefallen') for a in n['absaetze'] or [{}]):
        return f"{kopf} {n['bez']}: als weggefallen geführt. Text: {normtext(n, 200) or '(leer)'}"
    zusatz = ''
    if absatz:
        nrn = [str(a.get('nr')) for a in n['absaetze'] if a.get('nr')]
        treffer = [a for a in n['absaetze'] if str(a.get('nr')) == str(absatz)]
        if treffer:
            zusatz = f" Absatz {absatz}: {absatztext(treffer[0])[:260]}"
        else:
            zusatz = f" Einen nummerierten Absatz {absatz} führt die Quelle dort nicht; nummerierte Absätze: {', '.join(nrn) or 'keine'}."
    return f"{kopf} {n['bez']} {n.get('titel') or ''}: Text vorhanden, Beginn: {normtext(n, 320)}{zusatz}"


def bauen(ziel):
    os.makedirs(ziel, exist_ok=True)
    weg, fehlt = ihre('faults-repealed-target.csv'), ihre('faults-unit-missing.csv')
    pfad = ihre('faults-path-missing.csv', mit_absatz=True)
    v01, v02 = unsere('V01'), unsere('V02')
    v01a, v02a = unsere('V01', True), unsere('V02', True)
    offen = lambda d: {k for k, v in d.items() if any(e[0] in ('V01', 'V02') for e in v)}
    gruppen = {
        'weggefallen_nur_sie': (set(weg) - set(v01), weg),
        'weggefallen_nur_wir': (offen(v01) - set(weg), v01),
        'weggefallen_beide': (set(weg) & offen(v01), v01),
        'fehlt_nur_sie': (set(fehlt) - set(v02), fehlt),
        'fehlt_nur_wir': (offen(v02) - set(fehlt), v02),
        'fehlt_beide': (set(fehlt) & offen(v02), v02),
        'absatz_fehlt_nur_sie': (set(pfad) - set(v02a) - set(v01a), pfad),
        'absatz_fehlt_nur_wir': (offen(v02a) - set(pfad), v02a),
        'absatz_fehlt_beide': (set(pfad) & offen(v02a), v02a),
        'absatz_weggefallen_nur_wir': (offen(v01a), v01a),
    }
    for name, (menge, _) in gruppen.items():
        print(f'{name}: {len(menge)}')
    faelle = []
    for name, (menge, quelle) in gruppen.items():
        n_ok = 0
        for k in sorted(menge, key=sha):
            g, n = norm(k[0], k[1])
            if n is None:
                continue
            faelle.append({'gruppe': name, 'schluessel': list(k), 'roh': quelle[k][0][1], 'ziel_absatz': quelle[k][0][2]})
            n_ok += 1
            if n_ok >= (JE_GRUPPE if 'beide' not in name else JE_GRUPPE // 2):
                break
    schreiben(ziel, faelle + vergleichsfaelle(10))


def vergleichsfaelle(anzahl):
    """Aufgelöste Verweise ohne Befund, stabil gezogen."""
    kand = []
    for datei in sorted(os.listdir(os.path.join(WURZEL, 'daten', 'bund')), key=lambda s: sha((s,)))[:60]:
        g = gesetz(datei[:-5])
        for n in g['normen']:
            for v in n.get('verweise') or []:
                if v.get('ergebnis') == 'ok' and v.get('art') == 'extern' and v.get('ziel') and not v.get('historisch'):
                    zi = v['ziel'].split('/')
                    kand.append({'gruppe': 'vergleich', 'roh': v['roh'], 'ziel_absatz': v.get('ziel_absatz'),
                                 'schluessel': [datei[:-5], lab(n['id'].split('/')[-1]), zi[1], lab(zi[2])]})
    return sorted(kand, key=lambda f: sha(tuple(f['schluessel'])))[:anzahl]


def schreiben(ziel, faelle):
    faelle.sort(key=lambda f: sha(tuple(f['schluessel']) + ('misch',)))
    for i, f in enumerate(faelle, 1):
        f['fall'] = i
    json.dump(faelle, open(os.path.join(ziel, 'schluessel.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for p in range(0, len(faelle), JE_PAKET):
        teil = faelle[p:p + JE_PAKET]
        stuecke = [AUFTRAG.format(n=len(teil))]
        for f in teil:
            k = f['schluessel']
            g, n = norm(k[0], k[1])
            stuecke.append(
                f"### Fall {f['fall']}: {g.get('abk') or g['titel']} {n['bez']}\n"
                f"Verweis, um den es geht: „{f['roh']}“\n\n"
                f"Text der Vorschrift:\n{g['titel']}\n{n['bez']} {n.get('titel') or ''}\n{ausschnitt(n, f['roh'])}\n\n"
                f"Heutiger Stand der Stelle, auf die der Verweis zeigen soll:\n{zielstand(k[2], k[3], f.get('ziel_absatz'))}\n")
        open(os.path.join(ziel, f'paket-{p // JE_PAKET + 1:02d}.md'), 'w', encoding='utf-8').write('\n'.join(stuecke))
    zaehl = collections.Counter(f['gruppe'] for f in faelle)
    print(len(faelle), 'Fälle,', (len(faelle) + JE_PAKET - 1) // JE_PAKET, 'Pakete:', dict(zaehl))


ABGLEICH = os.path.join(WURZEL, 'pruefungen', 'abgleich-lean-german-law')
# (Datei, Seite, Anfang des Grundes, Fälle)
AUSWAHL = [
    ('repealed-target', 'nur_sie', 'unser-parser', 12),
    ('unit-missing', 'nur_sie', 'unser-parser', 12),
    ('path-missing', 'nur_sie', 'unser-parser', 12),
    ('path-missing', 'nur_sie', 'absatz-steht-im-zieltext', 12),
    ('path-missing', 'nur_sie', 'absatz-1-einer-norm-ohne-zaehlung', 8),
    ('repealed-target', 'nur_sie', 'unser-filter: berlin-klausel', 6),
    ('repealed-target', 'nur_sie', 'unser-filter: erledigtes-gesetz', 8),
    ('repealed-target', 'nur_sie', 'unser-filter: uebergangsvorschrift', 8),
]


# Nachlesung nach einer Parserkorrektur: was jetzt noch nur wir melden
AUSWAHL_NUR_WIR = [
    ('unit-missing', 'nur_wir', 'nicht-in-ihren-listen', 16),
    ('path-missing', 'nur_wir', 'nicht-in-ihren-listen', 20),
    ('path-missing', 'nur_wir', 'blosser-absatzverweis', 12),
    ('repealed-target', 'nur_wir', 'nicht-in-ihren-listen', 12),
]


# Alles, was nach den Stichproben in V02 noch nur wir melden und nie gelesen wurde
AUSWAHL_REST = [
    ('unit-missing', 'nur_wir', '', 999),
    ('path-missing', 'nur_wir', '', 999),
]


def schon_gelesen(ziel):
    """Schlüssel aller Fälle aus früheren Läufen in den Nachbarordnern."""
    oben, eigen, s = os.path.dirname(os.path.abspath(ziel)), os.path.basename(os.path.abspath(ziel)), set()
    for ordner in os.listdir(oben):
        pfad = os.path.join(oben, ordner, 'schluessel.json')
        if ordner != eigen and os.path.exists(pfad):
            s |= {tuple(f['schluessel']) for f in json.load(open(pfad, encoding='utf-8')) if 'schluessel' in f}
    return s


def bauen_aus_abgleich(ziel, auswahl=None):
    """Stichproben aus den Tabellen des Abgleichs (Strang A), je Seite und Grund."""
    os.makedirs(ziel, exist_ok=True)
    faelle = []
    gelesen = schon_gelesen(ziel)
    for datei, seite, grund, anzahl in auswahl or AUSWAHL:
        zeilen = [r for r in csv.DictReader(open(os.path.join(ABGLEICH, datei + '.tsv'), encoding='utf-8'), delimiter='\t')
                  if r['seite'] == seite and r['grund'].startswith(grund)]
        gewaehlt = 0
        for r in sorted(zeilen, key=lambda r: sha((r['quelle'], r['ziel'], r['ziel_absatz'], r['text']))):
            q, z = r['quelle'].split('/'), r['ziel'].split('/')
            if len(q) < 3 or len(z) < 3 or norm(q[1], lab(q[2]))[1] is None:
                continue
            if (q[1], lab(q[2]), z[1], lab(z[2])) in gelesen:   # eine Nachlesung nimmt nur frische Fälle
                continue
            faelle.append({'gruppe': f'{datei} | {seite} | {grund}', 'grund': r['grund'], 'roh': r['text'],
                           'schluessel': [q[1], lab(q[2]), z[1], lab(z[2])], 'ziel_absatz': r['ziel_absatz'] or None})
            gewaehlt += 1
            if gewaehlt >= anzahl:
                break
        print(f'{datei} | {seite} | {grund}: {gewaehlt} von {len(zeilen)}')
    schreiben(ziel, faelle + vergleichsfaelle(8))


def lies_paket(ziel, name):
    aus = os.path.join(ziel, name.replace('paket-', MODELL + '-').replace('.md', '.json'))
    if os.path.exists(aus):
        return name, 'vorhanden'
    r = subprocess.run(['agy', '--model', MODELL, '--output-format', 'text', '-p',
                        open(os.path.join(ziel, name), encoding='utf-8').read()],
                       capture_output=True, text=True, timeout=900, cwd=ziel)
    m = re.search(r'\[\s*\{.*\}\s*\]', r.stdout, re.S)
    if not m:
        open(aus + '.fehler.txt', 'w', encoding='utf-8').write(r.stdout[-4000:] + '\n---\n' + r.stderr[-2000:])
        return name, 'keine Antwort als JSON'
    json.loads(m.group())
    open(aus, 'w', encoding='utf-8').write(m.group())
    return name, 'gelesen'


def lesen(ziel, parallel):
    pakete = sorted(f for f in os.listdir(ziel) if re.fullmatch(r'paket-\d+\.md', f))
    with ThreadPoolExecutor(parallel) as ex:
        for name, stand in ex.map(lambda p: lies_paket(ziel, p), pakete):
            print(name, stand, flush=True)


def werten(ziel):
    faelle = {f['fall']: f for f in json.load(open(os.path.join(ziel, 'schluessel.json'), encoding='utf-8'))}
    tab = collections.defaultdict(collections.Counter)
    zeilen = []
    for datei in sorted(os.listdir(ziel)):
        if datei.startswith(MODELL) and datei.endswith('.json'):
            for u in json.load(open(os.path.join(ziel, datei), encoding='utf-8')):
                f = faelle.get(u.get('fall'))
                if f:
                    tab[f['gruppe']][u.get('urteil')] += 1
                    zeilen.append({**f, **u})
    with open(os.path.join(ziel, 'urteile.jsonl'), 'w', encoding='utf-8') as aus:
        for z in sorted(zeilen, key=lambda z: z['fall']):
            aus.write(json.dumps(z, ensure_ascii=False) + '\n')
    werte = ['toter_verweis', 'gewollt_historisch', 'verweis_in_ordnung', 'kein_solcher_verweis', 'unklar']
    print('| Gruppe | Fälle | ' + ' | '.join(werte) + ' |\n| --- | --- | ' + ' | '.join('---' for _ in werte) + ' |')
    for g in sorted(tab):
        print(f"| {g} | {sum(tab[g].values())} | " + ' | '.join(str(tab[g][w]) for w in werte) + ' |')
    print(len(zeilen), 'von', len(faelle), 'Fällen beurteilt')


if __name__ == '__main__':
    befehl, ziel = sys.argv[1], sys.argv[2]
    if befehl == 'bauen':
        bauen(ziel)
    elif befehl == 'bauen-aus-abgleich':
        bauen_aus_abgleich(ziel, AUSWAHL_REST if 'rest' in sys.argv else AUSWAHL_NUR_WIR if 'nur-wir' in sys.argv else None)
    elif befehl == 'lesen':
        lesen(ziel, int(sys.argv[sys.argv.index('--parallel') + 1]) if '--parallel' in sys.argv else 3)
    else:
        werten(ziel)
