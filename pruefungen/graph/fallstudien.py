"""Fallstudien Bauvorhaben und Einkommensteuer: Daten und Abhängigkeitsbilder (Mermaid) aus dem Graphen.

Handarbeit liegt in `fallstudien/<name>/schritte.json` (Verfahrensschritte, Mehrfachprüfungen) und in den
Texten `README.md` und `vorschlaege.md`. Dieses Modul prüft jedes wörtliche Zitat der Handarbeit gegen
den Normtext und schreibt `daten.json`, `abhaengigkeit.mmd` und `verfahren.mmd`.
"""
import collections
import json
import os
import re

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
ZIEL = os.path.join(WURZEL, 'fallstudien')
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cache')

STUDIEN = {
    'bauvorhaben': {
        'gesetze': ['bund/bbaug', 'bund/baunvo', 'bund/bimschg', 'bund/bimschv-4-2026', 'bund/bimschv-9', 'bund/uvpg',
                    'bund/bnatschg-2009', 'bund/whg-2009', 'bund/geg', 'bund/vwvfg', 'bund/rog-2008', 'bund/eeg-2014',
                    'bund/windbg'],
        'fragen': {
            'mehrfamilienhaus': {'frage': 'Ist ein Mehrfamilienhaus planungsrechtlich zulässig, und was braucht es außerdem?',
                                 'start': ['bund/bbaug/30', 'bund/bbaug/34', 'bund/bbaug/36', 'bund/baunvo/4', 'bund/geg/10']},
            'windenergieanlage': {'frage': 'Wird eine Windenergieanlage über 50 m genehmigt?',
                                  'start': ['bund/bimschg/4', 'bund/bimschg/6', 'bund/bimschg/10', 'bund/bbaug/35', 'bund/uvpg/7',
                                            'bund/bnatschg-2009/45b', 'bund/windbg/6']},
        },
    },
    'einkommensteuer': {
        'gesetze': ['bund/estg', 'bund/estdv-1955', 'bund/ao-1977', 'bund/solzg-1995'],
        'fragen': {
            'erklaerungspflicht': {'frage': 'Muss eine Arbeitnehmerin, die eine Wohnung vermietet, eine Steuererklärung abgeben?',
                                   'start': ['bund/estg/46', 'bund/estg/25', 'bund/ao-1977/149']},
            # § 21 allein verweist nur auf §§ 15a, 15b. Ermittelt werden die Einkünfte als Überschuss der Einnahmen
            # (§ 8) über die Werbungskosten (§ 9, Absetzung für Abnutzung § 7), so § 2 Abs. 2 Nr. 2. Die Auswahl ist Lesart.
            'mieteinkuenfte': {'frage': 'Wie werden die Einkünfte aus der vermieteten Wohnung ermittelt?',
                               'start': ['bund/estg/21', 'bund/estg/2', 'bund/estg/8', 'bund/estg/9', 'bund/estg/7']},
        },
        'verlauf': ['estg', 'estdv_1955', 'ao_1977', 'solzg_1995'],
    },
}

# Andockstellen: Bundesnorm überlässt etwas dem Land, der Gemeinde oder einer Satzung
ANDOCK = re.compile(r'nach Landesrecht|Landesrecht|landesrechtlich|die Länder\b|Landesregierungen?\b|durch Landesgesetz|'
                    r'als Satzung|durch Satzung|Satzungen?\b|Gemeinde', re.I)


def norm_text(n):
    return n.get('text_xml') or n.get('text') or ''


def _norm_ws(s):
    s = re.sub(r'(?<![\w§])\d{1,2}(?=[A-ZÄÖÜ])', '', s)  # Satznummern aus A-Text
    return re.sub(r'\s+', ' ', s).strip()


def zitat_pruefen(g, norm, zitat):
    n = g.normen.get(norm)
    if n is None:
        return 'norm-fehlt'
    for t in (n.get('text_xml'), n.get('text')):
        if t and _norm_ws(zitat) in _norm_ws(t):
            return 'ok'
    return 'zitat-nicht-gefunden'


def frage_auswerten(g, start):
    ids = [s for s in start if s in g.idx]
    gesehen = {g.idx[s] for s in ids}
    rand = list(gesehen)
    stufen = []
    gesetze = {g.g_of[a] for a in gesehen}
    for schritt in range(1, 40):
        neu = sorted({y for x in rand for y in g.aus[x] if y not in gesehen})
        if not neu:
            break
        gesehen.update(neu)
        gesetze.update(g.g_of[y] for y in neu)
        stufen.append({'schritt': schritt, 'neue_normen': len(neu), 'normen_gesamt': len(gesehen) - len(ids),
                       'gesetze_gesamt': len(gesetze),
                       'beispiele': [g.ids[y] for y in neu[:12]] if schritt <= 2 else []})
        rand = neu
    return {'start': ids, 'start_fehlt': [s for s in start if s not in g.idx], 'stufen': stufen,
            'schritte_bis_abschluss': len(stufen), 'normen_huelle': len(gesehen) - len(ids), 'gesetze_huelle': len(gesetze),
            'direkt': [{'id': g.ids[y], 'bez': g.normen[g.ids[y]]['bez'], 'titel': g.normen[g.ids[y]]['titel']}
                       for y in sorted({y for s in ids for y in g.aus[g.idx[s]]})]}


def mermaid_gesetze(g, gesetze, kanten, extern, land):
    kurz = {gid: (gesetze[gid]['amtabk'] or gesetze[gid]['abk'] or gid.split('/')[-1]) for gid in kanten['knoten']}
    zeilen = ['%% Abhängigkeitsbild, erzeugt von pruefungen/graph/bauen.py. Pfeil = verweist auf; Zahl = Normverweise.',
              'flowchart LR']
    for gid in kanten['knoten']:
        k = gid.split('/')[-1].replace('-', '_')
        zeilen.append(f'  {k}["{kurz[gid]}<br/>{kanten["normen"][gid]} Normen"]')
    for (a, b), c in sorted(kanten['paare'].items(), key=lambda x: -x[1]):
        zeilen.append(f'  {a.split("/")[-1].replace("-", "_")} -->|{c}| {b.split("/")[-1].replace("-", "_")}')
    zeilen.append(f'  rest(("übriges Bundesrecht<br/>{extern["gesetze"]} Gesetze"))')
    for gid, c in extern['je_gesetz'].items():
        if c:
            zeilen.append(f'  {gid.split("/")[-1].replace("-", "_")} -.->|{c}| rest')
    if land:
        zeilen.append('  subgraph LAND["Landesrecht Sachsen-Anhalt und Satzungen (nur benannt)"]')
        for i, l in enumerate(land):
            zeilen.append(f'    L{i}["{l}"]')
        zeilen.append('  end')
    return '\n'.join(zeilen) + '\n'


def mermaid_verfahren(szenarien):
    zeilen = ['%% Verfahrensablauf, erzeugt aus fallstudien/bauvorhaben/schritte.json. Durchgezogen = nacheinander,',
              '%% gleiche Ebene = nebeneinander möglich. Kursiv markierte Schritte sind Lesart.', 'flowchart TD']
    for name, sz in szenarien.items():
        zeilen.append(f'  subgraph {name}["{sz["titel"]}"]')
        for s in sz['schritte']:
            frist = (s.get('frist') or '').split(';')[0]
            frist = frist[:70] + ('…' if len(frist) > 70 else '')
            titel = s['titel'].replace('"', "'")
            if s.get('lesart'):
                titel = f'<i>{titel}</i>'
            zeilen.append(f'    {s["nr"]}["{s["nr"]} {titel}' + (f'<br/><small>{frist}</small>' if frist else '') + '"]')
        for s in sz['schritte']:
            for v in s.get('nach', []):
                zeilen.append(f'    {v} --> {s["nr"]}')
            for p in s.get('parallel_zu', []):
                if s['nr'] < p:
                    zeilen.append(f'    {s["nr"]} <-.->|parallel| {p}')
        zeilen.append('  end')
    return '\n'.join(zeilen) + '\n'


def mermaid_frage(name, q, g, gesetze):
    """Stufenbild einer Frage: Startnormen, direkt verwiesene Normen nach Gesetz, dann nur noch Zahlen je Schritt."""
    def abk(gid):
        G = gesetze.get(gid, {})
        return G.get('amtabk') or G.get('abk') or gid.split('/')[-1]
    z = [f'%% Frage „{q["frage"]}“. Erzeugt von pruefungen/graph/bauen.py aus dem Verweisgraphen.', 'flowchart LR']
    z.append('  subgraph S0["Ausgangsnormen"]')
    for i, s in enumerate(q['start']):
        n = g.normen[s]
        z.append(f'    s{i}["{n["bez"]} {abk(g.gesetz_von[s])}"]')
    z.append('  end')
    je = collections.defaultdict(list)
    for d in q['direkt']:
        je[g.gesetz_von[d['id']]].append(d['id'])
    z.append(f'  subgraph S1["Schritt 1: {len(q["direkt"])} Normen"]')
    for i, (gid, ids) in enumerate(sorted(je.items(), key=lambda x: -len(x[1]))):
        teile = ', '.join(g.normen[k]['bez'] for k in ids[:8]) + (' …' if len(ids) > 8 else '')
        z.append(f'    d{i}["{abk(gid)}: {teile}"]')
    z.append('  end')
    z.append('  S0 --> S1')
    vor = 'S1'
    for st in q['stufen'][1:4]:
        k = f'S{st["schritt"]}'
        z.append(f'  {k}(["Schritt {st["schritt"]}: {st["normen_gesamt"]} Normen in {st["gesetze_gesamt"]} Gesetzen"])')
        z.append(f'  {vor} --> {k}')
        vor = k
    z.append(f'  H(["bis zum Abschluss nach {q["schritte_bis_abschluss"]} Schritten: {q["normen_huelle"]} Normen in {q["gesetze_huelle"]} Gesetzen"])')
    z.append(f'  {vor} -.-> H')
    return '\n'.join(z) + '\n'


def _kanten(g, gids):
    x = {g.gidx[gid] for gid in gids if gid in g.gidx}
    paare = collections.Counter()
    extern_je = collections.Counter()
    extern_ges = set()
    normen = collections.Counter()
    for a in range(len(g.ids)):
        if g.g_of[a] in x:
            normen[g.gids[g.g_of[a]]] += 1
            for b in g.aus[a]:
                if g.g_of[b] == g.g_of[a]:
                    continue
                if g.g_of[b] in x:
                    paare[(g.gids[g.g_of[a]], g.gids[g.g_of[b]])] += 1
                else:
                    extern_je[g.gids[g.g_of[a]]] += 1
                    extern_ges.add(g.g_of[b])
    return ({'knoten': [gid for gid in gids if gid in g.gidx], 'paare': paare, 'normen': normen},
            {'gesetze': len(extern_ges), 'je_gesetz': {gid: extern_je[gid] for gid in gids}})


def andockstellen(g, gids):
    out = []
    for gid in gids:
        for k in g.ids:
            if g.gesetz_von[k] != gid:
                continue
            n = g.normen[k]
            if n['status'] != 'geltend':
                continue
            t = norm_text(n)
            treffer = [m for m in ANDOCK.finditer(t)]
            if treffer:
                m = treffer[0]
                out.append({'norm': k, 'bez': n['bez'], 'titel': n['titel'], 'treffer': len(treffer),
                            'arten': sorted({x.group(0).lower() for x in treffer})[:6],
                            'beispiel': t[max(0, m.start() - 100):m.end() + 100].replace('\n', ' ')})
    return out


def verlauf(slug, g):
    pfad = os.path.join(CACHE, f'verlauf-{slug}.json')
    if not os.path.exists(pfad):
        return {'gesetz': slug, 'status': 'offen: Cache fehlt, erst pruefungen/graph/verlauf_holen.py laufen lassen'}
    d = json.load(open(pfad))
    fs = [f for f in d['fassungen'] if 'normen' in f]
    je_norm = collections.Counter()
    textfassungen = 0
    prev = None
    for f in fs:
        if prev is not None:
            diff = [k for k in set(prev) | set(f['normen']) if prev.get(k) != f['normen'].get(k)]
            if diff:
                textfassungen += 1
            for k in diff:
                je_norm[k] += 1
        prev = f['normen']
    gesetze_aend = set()
    for f in fs:
        for m in re.finditer(r'(?:Art\.\s*\d+\w*\s+)?(?:G|V)\s+v\.\s*\d{1,2}\.\d{1,2}\.\d{4}', f['stand']):
            gesetze_aend.add(re.sub(r'^Art\.\s*\d+\w*\s+', '', m.group(0)).replace(' ', ''))
    gid = 'bund/' + slug.replace('_', '-')
    return {'gesetz': gid, 'quelle': d['quelle'], 'erste_fassung': fs[0]['datum'][:10], 'letzte_fassung': fs[-1]['datum'][:10],
            'fassungen_im_verlauf': len(fs), 'fassungen_mit_textaenderung': textfassungen,
            'aendernde_rechtsakte_in_standangaben': len(gesetze_aend),
            'stand_erste': fs[0]['stand'], 'stand_letzte': fs[-1]['stand'],
            'normen_geaendert': len(je_norm),
            'haeufigste': [{'norm': f'{gid}/{k}', 'bez': g.normen.get(f'{gid}/{k}', {}).get('bez', k), 'fassungen_mit_aenderung': c}
                           for k, c in je_norm.most_common(25)],
            'fehlende_fassungen': sum(1 for f in d['fassungen'] if 'fehler' in f),
            'hinweis': 'Zählt Abrufe der Konsolidierung, in denen sich der Text der Norm geändert hat. Ein Änderungsgesetz mit gestaffeltem Inkrafttreten kann mehrere Fassungen erzeugen; mehrere Gesetze am selben Tag zählen einmal. Der Verlauf beginnt mit dem ersten Commit des Zweigs data am 02.05.2020, nicht 2019.'}


def p52(g, K, gesetze):
    n = g.normen['bund/estg/52']
    t = norm_text(n)
    jahre = [int(j) for j in re.findall(r'(?:Veranlagungszeitraum|Kalenderjahr|Wirtschaftsjahr|Erhebungszeitraum)\s+(\d{4})', t)]
    zeitpunkte = re.findall(r'\b(19\d\d|20\d\d)\b', t)
    estg_ein = sum(1 for a in g.ein[g.idx['bund/estg/52']])
    ziele = collections.Counter(g.ids[b] for b in g.aus[g.idx['bund/estg/52']])
    estg = [k for k in g.ids if g.gesetz_von[k] == 'bund/estg' and g.normen[k]['status'] == 'geltend']
    woerter_estg = sum(g.normen[k]['woerter'] for k in estg)
    r = K['bund/estg/52']
    return {'woerter': r['woerter'], 'anteil_an_estg_woertern': round(r['woerter'] / woerter_estg, 4), 'absaetze': r['absaetze'],
            'saetze': r['saetze'], 'verwiesene_normen': r['aus_normen'], 'verweise_roh': r['verweise_roh'],
            'eingehend_normen': estg_ein, 'ausnahmeformeln': r['ausnahmen'],
            'jahreszahlen_genannt': len(zeitpunkte), 'aelteste_jahreszahl': min(map(int, zeitpunkte)) if zeitpunkte else None,
            'veranlagungsjahre_genannt': {'anzahl': len(jahre), 'min': min(jahre) if jahre else None, 'max': max(jahre) if jahre else None,
                                          'vor_2015': sum(1 for j in jahre if j < 2015)},
            'erstmals': len(re.findall(r'\berstmals\b', t)), 'letztmals': len(re.findall(r'\bletztmals\b', t)),
            'satz_max': r['satz_max']}


def ausnahmen_tabelle(K, gid):
    rows = [r for r in K.values() if r['gesetz'] == gid and r['status'] == 'geltend' and r['typ'] == 'paragraf']
    rows.sort(key=lambda r: -r['ausnahmen'])
    vert = collections.Counter(min(r['ausnahmen'], 10) for r in rows)
    return {'paragrafen': len(rows), 'mit_ausnahme': sum(1 for r in rows if r['ausnahmen']),
            'ausnahmen_gesamt': sum(r['ausnahmen'] for r in rows), 'rueckausnahme_saetze': sum(r['rueckausnahmen'] for r in rows),
            'verteilung_0_bis_10plus': {str(k): vert[k] for k in sorted(vert)},
            'spitze': [{'id': r['id'], 'bez': r['bez'], 'titel': r['titel'], 'ausnahmen': r['ausnahmen'],
                        'rueckausnahmen': r['rueckausnahmen'], 'woerter': r['woerter']} for r in rows[:20]]}


def bauen(gesetze, g, K, st):
    ergebnis = {}
    for name, cfg in STUDIEN.items():
        ordner = os.path.join(ZIEL, name)
        os.makedirs(ordner, exist_ok=True)
        gids = cfg['gesetze']
        kanten, extern = _kanten(g, gids)
        hand = {}
        hp = os.path.join(ordner, 'schritte.json')
        if os.path.exists(hp):
            hand = json.load(open(hp))
        pruef = collections.Counter()
        land = []
        for sz in hand.get('szenarien', {}).values():
            for s in sz['schritte']:
                s['normen_status'] = {n: ('ok' if n in g.idx else 'norm-fehlt') for n in s['normen']}
                for fb in s.get('frist_beleg', []):
                    fb['pruefung'] = zitat_pruefen(g, fb['norm'], fb['zitat'])
                    pruef[fb['pruefung']] += 1
                for l in s.get('landesrecht', []):
                    if l not in land:
                        land.append(l)
                pruef.update(s['normen_status'].values())
        for m in hand.get('mehrfachpruefungen', []):
            for st_ in m['stellen']:
                st_['pruefung'] = zitat_pruefen(g, st_['norm'], st_['zitat'])
                pruef[st_['pruefung']] += 1
        for m in hand.get('nacheinander', []):
            if m.get('zitat'):
                m['zitat']['pruefung'] = zitat_pruefen(g, m['zitat']['norm'], m['zitat']['zitat'])
                pruef[m['zitat']['pruefung']] += 1
        daten = {
            'studie': name, 'erzeugt_von': 'pruefungen/graph/bauen.py',
            'gesetze': [{'id': gid, 'abk': gesetze[gid]['amtabk'] or gesetze[gid]['abk'], 'titel': gesetze[gid]['kurz'] or gesetze[gid]['titel'],
                         'normen': kanten['normen'][gid],
                         'woerter': sum(g.normen[k]['woerter'] for k in g.ids if g.gesetz_von[k] == gid)}
                        for gid in gids if gid in gesetze],
            'kanten_gesetze': [{'von': a, 'nach': b, 'normverweise': c} for (a, b), c in kanten['paare'].most_common()],
            'verweise_ins_uebrige_bundesrecht': extern,
            'fragen': {f: {'frage': q['frage'], **frage_auswerten(g, q['start'])} for f, q in cfg['fragen'].items()},
            'andockstellen': andockstellen(g, gids),
            'handarbeit': hand,
            'zitatpruefung': dict(pruef),
        }
        daten['andockstellen_zahl'] = {gid: sum(1 for a in daten['andockstellen'] if a['norm'].startswith(gid + '/')) for gid in gids}
        if name == 'einkommensteuer':
            daten['p52_estg'] = p52(g, K, gesetze)
            daten['ausnahmen_estg'] = ausnahmen_tabelle(K, 'bund/estg')
            daten['ausnahmen_ao'] = ausnahmen_tabelle(K, 'bund/ao-1977')
            daten['aenderungen'] = [verlauf(s, g) for s in cfg['verlauf']]
        json.dump(daten, open(os.path.join(ordner, 'daten.json'), 'w'), ensure_ascii=False, indent=1)
        open(os.path.join(ordner, 'abhaengigkeit.mmd'), 'w').write(mermaid_gesetze(g, gesetze, kanten, extern, land))
        for f, q in daten['fragen'].items():
            open(os.path.join(ordner, f'frage-{f}.mmd'), 'w').write(mermaid_frage(f, q, g, gesetze))
        if hand.get('szenarien'):
            open(os.path.join(ordner, 'verfahren.mmd'), 'w').write(mermaid_verfahren(hand['szenarien']))
        ergebnis[name] = {'zitatpruefung': dict(pruef),
                          'fragen': {f: {k: v for k, v in d.items() if k in ('schritte_bis_abschluss', 'normen_huelle', 'gesetze_huelle')}
                                     | {'n1': len(d['direkt']), 'n2': d['stufen'][1]['normen_gesamt'] if len(d['stufen']) > 1 else None,
                                        'n3': d['stufen'][2]['normen_gesamt'] if len(d['stufen']) > 2 else None,
                                        'g3': d['stufen'][2]['gesetze_gesamt'] if len(d['stufen']) > 2 else None}
                                     for f, d in daten['fragen'].items()}}
    return ergebnis
