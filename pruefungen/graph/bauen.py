"""Strang C: Verweisgraph, Kennzahlen, Befunde K01 bis K03, Ranglisten, Fallstudien, Auslegungskarte.

Aufruf aus dem Projektordner:  python3 pruefungen/graph/bauen.py
Erzeugt alles Maschinelle neu. Handarbeit (Lesungen, Verfahrensschritte der Fallstudien,
Texte der Fallstudien und Vorschläge) liegt in eigenen Dateien und wird nur eingelesen.
Nur Standardbibliothek, Laufzeit rund vier Minuten (davon Auslegungskarte gut zwei).
Ohne Auslegungskarte: --ohne-auslegung.
"""
import collections
import json
import math
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import lesen  # noqa: E402
import graph  # noqa: E402
import fallstudien  # noqa: E402

WURZEL = lesen.WURZEL
BEFUNDE = os.path.join(WURZEL, 'befunde')
RANG = os.path.join(HIER, 'ranglisten')
GII = 'https://www.gesetze-im-internet.de/'


# ------------------------------------------------------------------ Hilfen

def quantil(xs, p):
    xs = sorted(xs)
    if not xs:
        return 0
    return xs[int(round(p * (len(xs) - 1)))]


def zaun(xs):
    """Ausreißergrenze aus der Verteilung: Tukey-Zaun Q3 + 1,5·IQR auf log10-Skala.

    Die Verteilungen sind stark rechtsschief (viele kleine Normen, wenige riesige). Auf der
    log-Skala sind sie annähernd symmetrisch; dort ist der übliche Tukey-Zaun die Grenze, ab der ein
    Wert als Ausreißer gilt. Nur Werte > 0 gehen ein."""
    lx = sorted(math.log10(x) for x in xs if x > 0)
    q1, q3 = quantil(lx, .25), quantil(lx, .75)
    return math.ceil(10 ** (q3 + 1.5 * (q3 - q1)))


def anteil_ueber(xs, s):
    return round(sum(1 for x in xs if x >= s) / max(1, len(xs)), 5)


def beleg(G, n):
    m = re.fullmatch(r'(\d+[a-z]*)', n['teil'])
    if n['typ'] == 'paragraf' and m:
        return f"{GII}{G['slug']}/__{m.group(1)}.html"
    return f"{GII}{G['slug']}/"


def tsv(pfad, kopf, zeilen):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w') as f:
        f.write('\t'.join(kopf) + '\n')
        for z in zeilen:
            f.write('\t'.join('' if v is None else str(v).replace('\t', ' ').replace('\n', ' ') for v in z) + '\n')


def jsonl(pfad, zeilen):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w') as f:
        for z in zeilen:
            f.write(json.dumps(z, ensure_ascii=False) + '\n')


def quell_absatz(text, pos):
    """Absatznummer, in der die Textstelle pos steht (letztes „(n)“ am Zeilenanfang davor)."""
    m = None
    for m in re.finditer(r'(?:^|\n)\s*\((\d+[a-z]?)\)', text[:pos]):
        pass
    return m.group(1) if m else None


LESUNGEN = os.path.join(HIER, 'lesungen.json')


def lesungen():
    """Handlesungen: Schlüssel 'code|ort|ziel' -> {stufe, notiz}. Überlebt jeden Neubau."""
    if os.path.exists(LESUNGEN):
        return json.load(open(LESUNGEN))
    return {}


# ------------------------------------------------------------------ Köpfe K01 bis K03

def _top(bef, n, feld='notiz'):
    return '\n'.join(f"| {r['id']} | `{r['ort']}` | {r['zitat'][:60]} | {r[feld][:160]} |" for r in bef[:n])


def koepfe(v, schwelle, anteil, bef1, bef2, bef3, klassen):
    quelle = (f"Verweise: {'Strang A (daten/bund)' if v['verweisquelle'] == 'a' else 'eigene Erkennung nach Pilotlogik'}; "
              f"{v['normen']} Normen, {v['kanten_normebene']} Verweiskanten zwischen Normen (nur auflösbare, ohne Selbstverweise "
              f"und ohne Eingangsformeln).")
    kopf = '| Befund | Ort | Norm | Notiz |\n|---|---|---|---|\n'
    open(os.path.join(BEFUNDE, 'K01.md'), 'w').write(f"""# K01 Verweiskette über Schwellwert

Erzeugt von `pruefungen/graph/bauen.py`. Daten: `K01.jsonl`, eine Zeile je Norm. {quelle}

**Was gemessen wird.** Für jede Norm die Zahl der Normen, die man öffnen muss, wenn man jedem Verweis folgt:
direkt (n1), über zwei Schritte (n2), über drei Schritte (n3), bis nichts mehr hinzukommt (Hülle).

**Schwellwerte, aus der Verteilung der {v['normen_mit_aufgeloestem_verweis']} Normen mit mindestens einem auflösbaren Verweis.**

- Direkt: n1 ≥ {schwelle['K01_n1']}. Das ist der Tukey-Zaun (Q3 + 1,5·IQR) auf log10-Skala; die Verteilung ist stark
  rechtsschief (Median {v['n1']['p50']}, 99. Perzentil {v['n1']['p99']}, Höchstwert {v['n1']['max']}) und auf log-Skala annähernd
  symmetrisch. Darüber liegen {anteil['K01_n1']:.2%} der Normen.
- Drei Schritte: n3 ≥ {schwelle['K01_n3']}, das 99. Perzentil. Der Tukey-Zaun läge hier bei {schwelle['K01_n3_tukey_zum_vergleich']}
  und träfe fast keine Norm, weil die Verteilung keinen abgesetzten Schwanz hat (Median {v['n3']['p50']}, 90. Perzentil
  {v['n3']['p90']}, 99,9. Perzentil {v['n3']['p999']}). Darüber liegen {anteil['K01_n3']:.2%}.
- Befund ist, wer eine der beiden Schwellen erreicht: {len(bef1)} Normen.

**Was es nicht heißt.** Ein Verweis verlangt nicht immer, die Zielnorm zu lesen (Zuständigkeiten, Bußgeldkataloge,
Kostenverzeichnisse verweisen viel, ohne dass ein Leser alles braucht). Die Hülle misst die Struktur, nicht die
Lesepflicht. Anlagen (Gebühren- und Kostenverzeichnisse) stehen oben, weil sie viele Tatbestände auflisten.

**Hülle.** {v['normen_die_riesenkomponente_erreichen']} der {v['normen_mit_aufgeloestem_verweis']} Normen erreichen über ihre Verweise
die größte stark zusammenhängende Komponente ({v['riesenkomponente']['normen']} Normen in {v['riesenkomponente']['gesetze']} Gesetzen,
in der jede Norm jede andere erreicht). Für sie umfasst die Hülle rund {v['huelle_normen']['p75']} Normen in
{v['huelle_gesetze']['p75']} Gesetzen.

Stufe aller Einträge: `kandidat`. Die Messung ist maschinell; eine Lesung prüft nur, ob die Verweise richtig erkannt sind.

## Die ersten 25

{kopf}{_top(bef1, 25)}
""")
    open(os.path.join(BEFUNDE, 'K02.md'), 'w').write(f"""# K02 Verweiszyklus

Erzeugt von `pruefungen/graph/bauen.py`. Daten: `K02.jsonl`. Handlesungen: `pruefungen/graph/lesungen.json`. {quelle}

**Was gemessen wird.** Paare von Normen, die gegenseitig aufeinander verweisen ({v['gegenseitige_normpaare']} Paare, davon
{v['gegenseitige_normpaare_zwischen_gesetzen']} zwischen zwei Gesetzen), und stark zusammenhängende Komponenten
({v['komponenten_groesser_1']} mit mehr als einer Norm, die größte mit {v['riesenkomponente']['normen']} Normen).

**Gegenseitige Verweise sind meist gewollt.** Deshalb werden die Paare in Klassen sortiert, maschinell nach dem Wortlaut
vor dem Verweis:

| Klasse | Paare | Bedeutung |
|---|---|---|
| zirkeldefinition-kandidat | {klassen.get('zirkeldefinition-kandidat', 0)} | Beide Normen gebrauchen „im Sinne des …“ der anderen, für einen Begriff mit gleichem Wortstamm, und keine Seite beginnt mit einer Begriffsbestimmung. |
| gegenseitige-begriffsbezuege | {klassen.get('gegenseitige-begriffsbezuege', 0)} | Beide Seiten „im Sinne des …“, aber verschiedene Begriffe. |
| definition-mit-rueckbezug | {klassen.get('definition-mit-rueckbezug', 0)} | Eine Seite bestimmt den Begriff („(1) Kennzeichen im Sinne des § 138d … sind:“) und nennt die andere nur als Ort der Verwendung. Kein Zirkel. |
| rueckverweis | {klassen.get('rueckverweis', 0)} | Bloßer Rückverweis (Anwendung, Verfahren, Ausnahme). Nur gezählt, nicht als Befund geführt. |

Zusätzlich markiert: {klassen.get('absatzgenau_geschlossen', 0)} Paare schließen sich absatzgenau (A Abs. x → B Abs. y und B Abs. y → A Abs. x).
Diese stehen als Befund in der Datei, auch wenn sie sonst bloße Rückverweise wären.

**Ergebnis der ersten Lesung.** Die sechs zuerst gelesenen Kandidaten (alle maschinellen Zirkeldefinitionen eines
früheren Laufs) sind keine Zirkeldefinitionen. Typisch ist eine Begriffsbestimmung, die ihren Verwendungsort nennt,
oder eine Schleife entsprechender Anwendung, die über verschiedene Sätze läuft. Bis zu einer zweiten Lesung gilt deshalb:
**Bisher ist keine echte Zirkeldefinition belegt.**

## Kandidaten ohne bloße Rückverweise (Auszug)

{kopf}{_top([r for r in bef2 if r['klasse'] != 'rueckverweis'], 40)}
""")
    open(os.path.join(BEFUNDE, 'K03.md'), 'w').write(f"""# K03 Riesennorm

Erzeugt von `pruefungen/graph/bauen.py`. Daten: `K03.jsonl`.

**Was gemessen wird.** Wortzahl je Inhaltsnorm (geltende Paragrafen und Artikel, ohne Anlagen; {v['woerter_inhaltsnormen']['n']} Normen).

**Schwellwert.** {schwelle['K03_woerter']} Wörter: der Tukey-Zaun (Q3 + 1,5·IQR) auf log10-Skala. Median {v['woerter_inhaltsnormen']['p50']},
99. Perzentil {v['woerter_inhaltsnormen']['p99']}, Höchstwert {v['woerter_inhaltsnormen']['max']}. Darüber liegen {anteil['K03_woerter']:.2%}
der Normen, also {len(bef3)}. Jede Zeile nennt dazu Absätze, Sätze, den längsten Satz (in Wörtern, ein Satz mit
Aufzählung zählt als ein Satz, wie im Gesetz) und die Zahl der Ausnahmeformeln.

**Was es nicht heißt.** Länge ist kein Fehler. Eine Riesennorm ist ein Kandidat zum Aufteilen, die Entscheidung
gehört in den Teil „Vorschläge“.

## Die ersten 25

{kopf}{_top(bef3, 25)}
""")


# ------------------------------------------------------------------ Hauptlauf

def main():
    gesetze, info = lesen.lade_korpus()
    print('eingelesen', json.dumps(info, ensure_ascii=False))
    g = graph.Graph(gesetze)
    hn, hg, komps, komp_von = g.huelle()
    st = [g.stufen(a) for a in range(len(g.ids))]
    gross = max(komps, key=len)
    gross_set = set(gross)
    komp_gr = [len(komps[komp_von[v]]) for v in range(len(g.ids))]
    # erreicht die Riesenkomponente?
    erreicht_riese = [False] * len(g.ids)
    ri = komp_von[gross[0]]
    for ci, k in enumerate(komps):  # Senken zuerst
        r = ci == ri or any(erreicht_riese[w] for v in k for w in g.aus[v] if komp_von[w] != ci)
        for v in k:
            erreicht_riese[v] = r

    # ---------------- Kennzahlen je Norm
    zeilen_n = []
    roh_verweise = {}
    for a, k in enumerate(g.ids):
        n = g.normen[k]
        gid = g.gesetz_von[k]
        aus_g = {g.g_of[b] for b in g.aus[a]} - {g.g_of[a]}
        ein_g = {g.g_of[b] for b in g.ein[a]} - {g.g_of[a]}
        roh_verweise[k] = len(n.get('verweise', []))
        zeilen_n.append([k, gid, n['bez'], n['titel'], n['typ'], n['status'], n['woerter'], n['saetze'], n['satz_mittel'],
                         n['satz_max'], n['absaetze'], n['dl_tiefe'], n['adresstiefe'], n['ausnahmen'], n['rueckausnahmen'],
                         roh_verweise[k], len(g.aus[a]), len(aus_g), len(g.ein[a]), len(ein_g),
                         *st[a][0], *st[a][1], hn[a], hg[a], komp_gr[a], int(erreicht_riese[a])])
    kopf_n = ['id', 'gesetz', 'bez', 'titel', 'typ', 'status', 'woerter', 'saetze', 'satz_mittel', 'satz_max', 'absaetze',
              'dl_tiefe', 'adresstiefe', 'ausnahmen', 'rueckausnahmen', 'verweise_roh', 'aus_normen', 'aus_gesetze',
              'ein_normen', 'ein_gesetze', 'n1', 'n2', 'n3', 'g1', 'g2', 'g3', 'huelle_normen', 'huelle_gesetze',
              'komponente', 'erreicht_riesenkomponente']
    tsv(os.path.join(HIER, 'kennzahlen-normen.tsv'), kopf_n, zeilen_n)
    K = {z[0]: dict(zip(kopf_n, z)) for z in zeilen_n}

    # ---------------- Kennzahlen je Gesetz
    gg = graph.gesetzesgraph(g)
    g_aus = collections.defaultdict(set)
    g_ein = collections.defaultdict(set)
    g_aus_n = collections.Counter()
    g_ein_n = collections.Counter()
    for (x, y), c in gg.items():
        g_aus[x].add(y)
        g_ein[y].add(x)
        g_aus_n[x] += c
        g_ein_n[y] += c
    g_erm = collections.defaultdict(set)   # Gesetz -> Gesetze, mit denen es nur über Eingangsformeln verbunden ist
    for a, b in g.ermaechtigung:
        if g.g_of[a] != g.g_of[b]:
            g_erm[g.g_of[a]].add(g.g_of[b])
            g_erm[g.g_of[b]].add(g.g_of[a])
    _erm = collections.defaultdict(set)    # Norm -> Verordnungen (Gesetze), die sie als Ermächtigung nennen
    for a, b in g.ermaechtigung:
        if g.g_of[a] != g.g_of[b]:
            _erm[b].add(g.g_of[a])
    erm_ein = {b: len(s) for b, s in _erm.items()}
    # Hülle auf Gesetzesebene (grober als auf Normebene: jedes Gesetz gilt als ganz geöffnet)
    g_huelle = {}
    for x in range(len(g.gids)):
        ges, rand = {x}, [x]
        while rand:
            rand = [y for z in rand for y in g_aus[z] if y not in ges]
            ges.update(rand)
        g_huelle[x] = len(ges) - 1
    zeilen_g = []
    nach_g = collections.defaultdict(list)
    for a, k in enumerate(g.ids):
        nach_g[g.g_of[a]].append(a)
    for x, gid in enumerate(g.gids):
        G = gesetze[gid]
        ns = nach_g[x]
        geltend = [a for a in ns if g.normen[g.ids[a]]['status'] == 'geltend']
        intern = sum(1 for a in ns for b in g.aus[a] if g.g_of[b] == x)
        n3max = max(ns, key=lambda a: st[a][0][2]) if ns else None
        zeilen_g.append([gid, G['abk'], G['kurz'] or G['titel'], G['ausfertigung'], len(ns), len(geltend),
                         sum(g.normen[g.ids[a]]['woerter'] for a in ns),
                         max((g.normen[g.ids[a]]['satz_max'] for a in ns), default=0),
                         sum(g.normen[g.ids[a]]['ausnahmen'] for a in ns),
                         sum(roh_verweise[g.ids[a]] for a in ns), intern, g_aus_n[x], g_ein_n[x],
                         len(g_aus[x]), len(g_ein[x]), len(g_aus[x] | g_ein[x]), g_huelle[x],
                         st[n3max][0][2] if n3max is not None else 0, g.ids[n3max] if n3max is not None else '',
                         sum(1 for a in ns if a in gross_set), len(g_erm[x])])
    kopf_g = ['id', 'abk', 'titel', 'ausfertigung', 'normen', 'normen_geltend', 'woerter', 'satz_max', 'ausnahmen',
              'verweise_roh', 'verweise_intern', 'verweise_aus_extern', 'verweise_ein_extern', 'ziel_gesetze',
              'quell_gesetze', 'nachbar_gesetze', 'huelle_gesetze_gesetzesgraph', 'max_n3', 'norm_mit_max_n3',
              'normen_in_riesenkomponente', 'ermaechtigungs_nachbarn']
    tsv(os.path.join(HIER, 'kennzahlen-gesetze.tsv'), kopf_g, zeilen_g)
    KG = {z[0]: dict(zip(kopf_g, z)) for z in zeilen_g}

    # ---------------- Verteilungen und Schwellwerte
    mit = [K[k] for k in g.ids if K[k]['aus_normen'] > 0]
    inhalt = [K[k] for k in g.ids if K[k]['status'] == 'geltend' and K[k]['typ'] in ('paragraf', 'artikel')]
    schwelle = {
        'K01_n1': zaun([r['n1'] for r in mit]),
        # Für die Drei-Schritt-Last trägt der Tukey-Zaun nicht: Q1 liegt bei 1 bis 2 Normen, die Spreizung
        # auf log-Skala ist so breit, dass der Zaun (rund 1.000) nur eine einzige Norm trifft. Die Verteilung
        # hat keinen abgesetzten Schwanz; deshalb gilt hier das oberste Hundertstel. Beim direkten Verweisgrad
        # fallen Zaun und 99. Perzentil zusammen (16).
        'K01_n3': quantil([r['n3'] for r in mit], .99),
        'K01_n3_tukey_zum_vergleich': zaun([r['n3'] for r in mit]),
        'K03_woerter': zaun([r['woerter'] for r in inhalt]),
    }
    schwelle_anteil = {'K01_n1': anteil_ueber([r['n1'] for r in mit], schwelle['K01_n1']),
                       'K01_n3': anteil_ueber([r['n3'] for r in mit], schwelle['K01_n3']),
                       'K03_woerter': anteil_ueber([r['woerter'] for r in inhalt], schwelle['K03_woerter'])}

    def vert(xs):
        return {p: quantil(xs, q) for p, q in (('p50', .5), ('p75', .75), ('p90', .9), ('p99', .99), ('p999', .999))} | {'max': max(xs), 'n': len(xs)}

    paare = {(a, b) for a in range(len(g.ids)) for b in g.aus[a] if a < b and a in g.aus[b]}
    verteilung = {
        'verweisquelle': info['verweisquelle'],
        'einlesen': info,
        'normen': len(g.ids),
        'normen_mit_aufgeloestem_verweis': len(mit),
        'kanten_normebene': sum(len(s) for s in g.aus),
        'kanten_gesetzesebene': len(gg),
        'aus_normen': vert([r['aus_normen'] for r in mit]),
        'n1': vert([r['n1'] for r in mit]), 'n2': vert([r['n2'] for r in mit]), 'n3': vert([r['n3'] for r in mit]),
        'g3': vert([r['g3'] for r in mit]),
        'huelle_normen': vert([r['huelle_normen'] for r in mit]),
        'huelle_gesetze': vert([r['huelle_gesetze'] for r in mit]),
        'ein_normen': vert([r['ein_normen'] for r in K.values() if r['ein_normen']]),
        'woerter_inhaltsnormen': vert([r['woerter'] for r in inhalt]),
        'satz_max_inhaltsnormen': vert([r['satz_max'] for r in inhalt]),
        'ausnahmen_inhaltsnormen': vert([r['ausnahmen'] for r in inhalt]),
        'adresstiefe_inhaltsnormen': dict(collections.Counter(r['adresstiefe'] for r in inhalt)),
        'riesenkomponente': {'normen': len(gross), 'gesetze': len({g.g_of[v] for v in gross}),
                             'groesste_gesetze': [[g.gids[x], c] for x, c in collections.Counter(g.g_of[v] for v in gross).most_common(12)]},
        'normen_die_riesenkomponente_erreichen': sum(1 for r in mit if r['erreicht_riesenkomponente']),
        'komponenten_groesser_1': sum(1 for k in komps if len(k) > 1),
        'gegenseitige_normpaare': len(paare),
        'gegenseitige_normpaare_zwischen_gesetzen': sum(1 for a, b in paare if g.g_of[a] != g.g_of[b]),
        'gegenseitige_gesetzespaare': sum(1 for (x, y) in gg if x < y and (y, x) in gg),
        'schwellwerte': schwelle,
        'schwellwerte_anteil_darueber': schwelle_anteil,
        'ermaechtigungskanten_normebene': len(g.ermaechtigung),
    }

    # ---------------- K01 Ketten
    les = lesungen()
    k01 = sorted((r for r in mit if r['n3'] >= schwelle['K01_n3'] or r['n1'] >= schwelle['K01_n1']),
                 key=lambda r: -(r['n3'] / schwelle['K01_n3'] + r['n1'] / schwelle['K01_n1']))
    bef1 = []
    for i, r in enumerate(k01, 1):
        a = g.idx[r['id']]
        G = gesetze[r['gesetz']]
        t = g.tiefe(a)
        bef1.append({'id': f'K01-{i:06d}', 'code': 'K01', 'ort': r['id'], 'absatz': None,
                     'zitat': f"{r['bez']} {r['titel']}".strip(), 'ziel': None, 'stufe': 'kandidat', 'pruefstufe': 'L1',
                     'beleg': beleg(G, g.normen[r['id']]),
                     'notiz': (f"{'direkt über Schwelle ' + str(schwelle['K01_n1']) + '; ' if r['n1'] >= schwelle['K01_n1'] else ''}"
                               f"{'drei Schritte über Schwelle ' + str(schwelle['K01_n3']) + '; ' if r['n3'] >= schwelle['K01_n3'] else ''}"
                               f"Über drei Verweisschritte {r['n3']} Normen in {r['g3']} fremden Gesetzen; "
                               f"direkt {r['aus_normen']} Normen; Hülle {r['huelle_normen']} Normen nach {t} Schritten."),
                     'vorschlag': '', 'werte': {'n1': r['n1'], 'n2': r['n2'], 'n3': r['n3'], 'g3': r['g3'],
                                                'huelle_normen': r['huelle_normen'], 'huelle_gesetze': r['huelle_gesetze'],
                                                'tiefe': t}})
    jsonl(os.path.join(BEFUNDE, 'K01.jsonl'), bef1)

    # ---------------- K02 Zyklen
    def bezuege(a, b):
        n = g.normen[g.ids[a]]
        out = []
        for v in n.get('verweise', []):
            if v['ziel'] == g.ids[b] and v['ergebnis'] == 'ok':
                vor = n['text'][max(0, v['von'] - 60):v['von']]
                m = re.search(r'([A-Za-zÄÖÜäöüß\-]+)(?:\s+[a-zäöüß]+)?(?:\s+[A-ZÄÖÜa-zäöüß\-]+)?\s+im Sinne (?:des|der|von|dieses|dieser)\s*$', vor)
                nach = n['text'][v['bis']:v['bis'] + 50]
                # Definitionskopf: „(1) Kennzeichen im Sinne des § 138d … sind:“ – der Satz beginnt mit dem
                # Begriff, der Verweis nennt nur, wo er gebraucht wird, und danach folgt die Bestimmung.
                kopf = bool(re.search(r'(?:^|\n)\s*(?:\(\d+[a-z]?\)\s*)?[^.;:\n]{0,90}$', vor)) and bool(
                    re.match(r'[^.;]{0,40}?\b(?:sind|ist|liegen|gelten|umfassen|werden)\b', nach))
                out.append({'zitat': (vor[-45:] + n['text'][v['von']:v['bis']]).replace('\n', ' ').strip(), 'kopf': kopf,
                            'im_sinne': bool(re.search(r'im Sinne (?:des|der|von|dieses|dieser)\s*$', vor)),
                            'begriff': m.group(0).split(' im Sinne')[0].strip() if m else None,
                            'quell_absatz': quell_absatz(n['text'], v['von']), 'ziel_absatz': v.get('ziel_absatz')})
        return out

    def stamm(w):
        w = (w or '').split()[-1].lower() if w else ''
        return re.sub(r'(en|er|es|e|n|s)$', '', w)[:7]

    bef2 = []
    klassen = collections.Counter()
    for a, b in sorted(paare, key=lambda p: (g.ids[p[0]], g.ids[p[1]])):
        ab, ba = bezuege(a, b), bezuege(b, a)
        def_ab = [x for x in ab if x['im_sinne']]
        def_ba = [x for x in ba if x['im_sinne']]
        if def_ab and def_ba and any(x['kopf'] for x in def_ab + def_ba):
            klasse = 'definition-mit-rueckbezug'
        elif def_ab and def_ba:
            gleich = any(stamm(x['begriff']) and stamm(x['begriff']) == stamm(y['begriff']) for x in def_ab for y in def_ba)
            klasse = 'zirkeldefinition-kandidat' if gleich else 'gegenseitige-begriffsbezuege'
        else:
            klasse = 'rueckverweis'
        # absatzgenau geschlossen: a verweist aus Absatz x auf b Absatz y, b aus Absatz y zurück auf a Absatz x
        geschlossen = any(x['ziel_absatz'] and y['ziel_absatz'] and x['quell_absatz'] == y['ziel_absatz'] and y['quell_absatz'] == x['ziel_absatz']
                          for x in ab for y in ba)
        klassen[klasse] += 1
        if geschlossen:
            klassen['absatzgenau_geschlossen'] += 1
        if klasse == 'rueckverweis' and not geschlossen:
            continue  # bloße Rückverweise werden gezählt, aber nicht als Befund geführt
        x0 = (def_ab or ab)[0]
        y0 = (def_ba or ba)[0]
        ka, kb = g.ids[a], g.ids[b]
        bef2.append({'code': 'K02', 'ort': ka, 'absatz': x0['quell_absatz'], 'zitat': x0['zitat'], 'ziel': kb,
                     'stufe': 'kandidat', 'pruefstufe': 'L1', 'beleg': beleg(gesetze[g.gesetz_von[ka]], g.normen[ka]),
                     'notiz': f"{klasse}{', absatzgenau geschlossen' if geschlossen else ''}. Rückweg aus {kb}"
                              f"{' Abs. ' + y0['quell_absatz'] if y0['quell_absatz'] else ''}: „{y0['zitat']}“",
                     'vorschlag': '', 'klasse': klasse, 'absatzgenau': geschlossen,
                     'rueckzitat': y0['zitat'], 'zwischen_gesetzen': g.g_of[a] != g.g_of[b]})
    rang = {'zirkeldefinition-kandidat': 0, 'gegenseitige-begriffsbezuege': 1, 'definition-mit-rueckbezug': 2, 'rueckverweis': 3}
    bef2.sort(key=lambda r: (rang[r['klasse']], not r['absatzgenau'], r['ort']))
    for i, r in enumerate(bef2, 1):
        r['id'] = f'K02-{i:06d}'
        l = les.get(f"K02|{r['ort']}|{r['ziel']}") or les.get(f"K02|{r['ziel']}|{r['ort']}")
        if l:
            r['stufe'], r['notiz'] = l['stufe'], r['notiz'] + ' LESUNG: ' + l['notiz']
            r['lesung'] = {k: l[k] for k in ('urteil', 'gelesen_von', 'datum') if k in l}
    bef2 = [{k: r[k] for k in ['id'] + [k for k in r if k != 'id']} for r in bef2]
    jsonl(os.path.join(BEFUNDE, 'K02.jsonl'), bef2)
    # längere Zyklen: Komponenten > 2 ohne die Riesenkomponente
    mehr = sorted((k for k in komps if len(k) > 2), key=len, reverse=True)
    verteilung['zyklen'] = {'klassen_gegenseitige_paare': dict(klassen),
                            'komponenten_groesse_3_plus': len(mehr),
                            'groesste_komponenten': [{'normen': len(k), 'gesetze': sorted({g.gids[g.g_of[v]] for v in k})[:8]}
                                                     for k in mehr[:10]]}

    # ---------------- K03 Riesennormen
    k03 = sorted((r for r in inhalt if r['woerter'] >= schwelle['K03_woerter']), key=lambda r: -r['woerter'])
    bef3 = []
    for i, r in enumerate(k03, 1):
        G = gesetze[r['gesetz']]
        grund = [f"{r['woerter']} Wörter (Schwelle {schwelle['K03_woerter']})", f"{r['aus_normen']} verwiesene Normen"]
        bef3.append({'id': f'K03-{i:06d}', 'code': 'K03', 'ort': r['id'], 'absatz': None,
                     'zitat': f"{r['bez']} {r['titel']}".strip(), 'ziel': None, 'stufe': 'kandidat', 'pruefstufe': 'L1',
                     'beleg': beleg(G, g.normen[r['id']]),
                     'notiz': '; '.join(grund) + f"; {r['absaetze']} Absätze, {r['saetze']} Sätze, längster Satz {r['satz_max']} Wörter, "
                                                 f"{r['ausnahmen']} Ausnahmeformeln.",
                     'vorschlag': '', 'werte': {k: r[k] for k in ('woerter', 'aus_normen', 'absaetze', 'saetze', 'satz_max',
                                                                  'ausnahmen', 'rueckausnahmen', 'adresstiefe')}})
    jsonl(os.path.join(BEFUNDE, 'K03.jsonl'), bef3)
    verteilung['befunde'] = {'K01': len(bef1), 'K02': len(bef2), 'K03': len(bef3)}

    # ---------------- Ranglisten
    def prozentrang(werte):
        s = sorted(werte)
        pos = {}
        for i, v in enumerate(s):
            pos.setdefault(v, []).append(i)
        return {v: (sum(p) / len(p)) / max(1, len(s) - 1) for v, p in pos.items()}

    gz = sorted(KG.values(), key=lambda r: (-r['nachbar_gesetze'], -(r['verweise_aus_extern'] + r['verweise_ein_extern'])))
    tsv(os.path.join(RANG, 'verflochtene-gesetze-50.tsv'), ['rang'] + kopf_g,
        [[i] + [r[k] for k in kopf_g] for i, r in enumerate(gz[:50], 1)])
    masse = ('woerter', 'aus_normen', 'ausnahmen', 'n3')
    pr = {m: prozentrang([r[m] for r in inhalt]) for m in masse}
    for r in inhalt:
        r['_gewicht'] = round(sum(pr[m][r[m]] for m in masse) / len(masse), 4)
    sn = sorted(inhalt, key=lambda r: (-r['_gewicht'], -r['woerter']))
    kopf_s = ['rang', 'gewicht', 'id', 'bez', 'titel', 'woerter', 'aus_normen', 'ausnahmen', 'n3', 'g3', 'satz_max', 'adresstiefe', 'huelle_normen']
    tsv(os.path.join(RANG, 'schwerste-normen-100.tsv'), kopf_s,
        [[i, r['_gewicht']] + [r[k] for k in kopf_s[2:]] for i, r in enumerate(sn[:100], 1)])
    kb = sorted((r for r in K.values() if r['ein_normen']), key=lambda r: (-r['ein_gesetze'], -r['ein_normen']))
    kopf_k = ['rang', 'id', 'bez', 'titel', 'ein_gesetze', 'ein_normen', 'woerter', 'status']
    tsv(os.path.join(RANG, 'kernbibliotheken-100.tsv'), kopf_k,
        [[i] + [r[k] for k in kopf_k[1:]] for i, r in enumerate(kb[:100], 1)])
    verw = [r for r in KG.values() if r['nachbar_gesetze'] == 0 and r['ermaechtigungs_nachbarn'] == 0]
    verw.sort(key=lambda r: (-r['woerter'], r['id']))
    eg = sorted(erm_ein.items(), key=lambda x: -x[1])[:50]
    tsv(os.path.join(RANG, 'ermaechtigungsgrundlagen-50.tsv'), ['rang', 'id', 'bez', 'titel', 'verordnungen'],
        [[i, g.ids[b], g.normen[g.ids[b]]['bez'], g.normen[g.ids[b]]['titel'], c] for i, (b, c) in enumerate(eg, 1)])
    kopf_v = ['id', 'abk', 'titel', 'ausfertigung', 'normen', 'woerter', 'verweise_roh', 'verweise_intern']
    tsv(os.path.join(RANG, 'verwaiste-gesetze.tsv'), kopf_v, [[r[k] for k in kopf_v] for r in verw])
    verteilung['verwaiste_gesetze'] = {'anzahl': len(verw),
                                       'davon_mit_unaufgeloesten_verweisen': sum(1 for r in verw if r['verweise_roh'] > r['verweise_intern']),
                                       'davon_unter_500_woertern': sum(1 for r in verw if r['woerter'] < 500)}

    # ---------------- Köpfe der Befunddateien
    koepfe(verteilung, schwelle, schwelle_anteil, bef1, bef2, bef3, klassen)

    # ---------------- Fallstudien
    verteilung['fallstudien'] = fallstudien.bauen(gesetze, g, K, st)

    json.dump(verteilung, open(os.path.join(HIER, 'verteilung.json'), 'w'), ensure_ascii=False, indent=1)

    # ---------------- Auslegungskarte (O01, O02), eigene Verteilung in pruefungen/auslegung/
    if '--ohne-auslegung' not in sys.argv:
        sys.path.insert(0, os.path.join(os.path.dirname(HIER), 'auslegung'))
        import zaehlen  # noqa: E402
        a = zaehlen.alles()
        print(json.dumps({k: a[k] for k in ('befunde_O01', 'befunde_O02', 'hochrechnung_o01', 'hochrechnung_o02')},
                         ensure_ascii=False))
    print(json.dumps({k: verteilung[k] for k in ('normen_mit_aufgeloestem_verweis', 'schwellwerte', 'befunde', 'riesenkomponente',
                                                 'normen_die_riesenkomponente_erreichen', 'gegenseitige_normpaare', 'verwaiste_gesetze')},
                     ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
