"""V03: Verweise auf Gesetze, die nicht im geltenden Bestand stehen.

1. Gesetzesnamen im geltenden Normtext finden („des Warenzeichengesetzes“, „nach dem Bundessozialhilfegesetz“).
2. Gegen den Bestand auflösen (Titel, Langtitel, Abkürzung; alte Schreibung ß/ss, Schiffahrt).
3. Ungelöste Namen klären: Verlauf gesetze-im-internet.de seit 2019 (cache/verschwunden_meta.json),
   Handtabelle aufgehoben_hand.tsv (je Zeile Quelle), Belegsätze aus dem Korpus selbst,
   Landes- und DDR-Recht, Gattungsnamen.
4. Ausgaben: aufgehobene-gesetze.tsv, ../../befunde/V03.jsonl, zaehlung/V03.tsv, cache/v03_belege.json

Aufruf: python3 pruefungen/altlasten/v03.py
"""
import collections
import csv
import json
import os
import re

from quelle import BEFUNDE, CACHE, HIER, gesetze, beleg, ausschnitt, schreibe_jsonl, lies_jsonl

NAME = re.compile(r'(?<![\wäöüß-])([A-ZÄÖÜ][\wäöüß]*(?:-[A-ZÄÖÜ]?[\wäöüß]+)*'
                  r'(?:gesetz(?:es|s|e)?|gesetzbuch(?:es|s)?|ordnung|verordnung))(?![\wäöüß-])')
GATTUNG = re.compile(r'^(?:Gesetz|Verordnung|Ordnung|Rechtsverordnung|Einführungsgesetz|Ausführungsgesetz|Durchführungsverordnung|'
                     r'Durchführungsgesetz|Geschäftsordnung|Anordnung|Haushaltsgesetz|Änderungsgesetz|Änderungsverordnung|'
                     r'Bundesgesetz|Landesgesetz|Vertragsgesetz|Zustimmungsgesetz|Bundesrecht|Landesrecht|Mantelgesetz|'
                     r'Artikelgesetz|Begleitgesetz|Rahmenordnung|Prüfungsordnung|Ausbildungsordnung|Studienordnung|'
                     r'Gebührenordnung|Satzung|Dienstordnung|Wahlordnung|Laufbahnverordnung|Zulassungsverordnung|'
                     r'Approbationsordnung|Berufsordnung|Kostenordnung|Gefahrgutverordnung|Zuständigkeitsverordnung|'
                     r'Ermächtigungsverordnung|Übertragungsverordnung|Bekanntmachung|Ordnungswidrigkeit|Bauordnung|'
                     r'Ausbildungs- und Prüfungsordnung|Fortbildungsordnung|Weiterbildungsordnung|Bundesverordnung|'
                     r'Landesverordnung|Rechtsordnung|Grundordnung|Verfahrensordnung|Kapitalanlageverordnung|'
                     r'Haushaltsordnung|Verwaltungsverfahrensgesetz|Feststellungsgesetz|Zuteilungsgesetz|Ausgleichsgesetz|'
                     r'Bereinigungsgesetz|Maßnahmengesetz|Errichtungsgesetz|Anpassungsgesetz|Überleitungsgesetz|'
                     r'Einführungsverordnung|Zuständigkeitsanpassungsverordnung|Neuregelungsgesetz|Haushaltsbegleitgesetz)$')
LAND = re.compile(r'^(?:Landes|Bayerische|Hessische|Sächsische|Thüringer|Brandenburgische|Berliner|Hamburgische|Bremische|'
                  r'Niedersächsische|Saarländische|Schleswig|Mecklenburg|Rheinland|Nordrhein|Baden|Württemberg|Kommunal|'
                  r'Gemeinde|Kreis|Polizei|Schul|Hochschul|Bauordnung|Kirchen)', re.I)
LAND_KONTEXT = re.compile(r'(?:des|eines) Landes|landesrechtlich|der Länder|Landesrecht', re.I)
DDR_NAME = re.compile(r'^(?:Zivilgesetzbuch|Arbeitsgesetzbuch|Familiengesetzbuch|Vertragsgesetz|Strafgesetzbuch|Zivilprozessordnung)', re.I)
DDR_KONTEXT = re.compile(r'Deutschen Demokratischen Republik|\bDDR\b|Beitrittsgebiet|Einigungsvertrag', re.I)
KEIN_GESETZ = re.compile(r'(?:anordnung|abordnung|tagesordnung|rangordnung|größenordnung|grössenordnung|neuordnung|zuordnung|'
                         r'einordnung|unterordnung|überordnung|beiordnung|nebenordnung|entgeltordnung|versorgungsordnung|'
                         r'grundordnung|sitzordnung|hausordnung|benutzungsordnung|lagerordnung|sozialordnung)$')
EU_NAME = re.compile(r'grundverordnung|^eu|^eg|marktmissbrauch|eurojust|europol|kommissionsverordnung|emcs|mrv|prospektverordnung|'
                     r'ratingverordnung|basisverordnung|durchführungsverordnungeu|kontrollverordnung|zollkodex|verordnungeu|'
                     r'gmoverordnung|direktzahlungen|tierarzneimittelverordnung|medizinprodukteverordnung|bauproduktenverordnung|'
                     r'chemikalienverordnung|reachverordnung|clpverordnung|abfallverbringungsverordnung|ökodesign|taxonomie', re.I)
MANTEL = re.compile(r'(?:modernisierungs|umsetzungs|änderungs|aenderungs|neuregelungs|reform|begleit|anpassungs|entlastungs|'
                    r'stärkungs|verbesserungs|beschleunigungs|bereinigungs|einführungs|überleitungs|vereinfachungs|'
                    r'weiterentwicklungs|förderungs|sicherungs|haushaltsbegleit|ergänzungs)gesetz$|^(?:erstes|zweites|drittes|viertes|fünftes)', re.I)
HIST = re.compile(r'in der (?:bis|vor|am|vom)\b|in der Fassung|aufgehoben|außer Kraft|zuletzt (?:gültigen|geltenden)|'
                  r'bis zum \d|vor dem \d|weggefallen|a\. ?F\.|früher|bisherig|nach Maßgabe des bis|vor Inkrafttreten', re.I)
ZITATART = re.compile(r'(?:Gesetz|Verordnung) vom \d|\(BGBl|BGBl\.', re.I)


def nz(s):
    s = (s or '').lower().replace('ß', 'ss').replace('schiffahrt', 'schifffahrt').replace('-', '')
    return re.sub(r'[^a-z0-9äöü]', '', s)


def stamm(name):
    """Genitiv weg, normalisiert: 'Warenzeichengesetzes' -> 'warenzeichengesetz'."""
    s = nz(name)
    for a, b in (('gesetzbuches', 'gesetzbuch'), ('gesetzbuchs', 'gesetzbuch'), ('gesetzes', 'gesetz'), ('gesetzs', 'gesetz'),
                 ('gesetze', 'gesetz')):
        if s.endswith(a):
            return s[:-len(a)] + b
    return s


def namen_aus(text):
    return {stamm(m.group(0)) for m in re.finditer(r'[A-ZÄÖÜ][\wäöüß\-]*(?:gesetz(?:buch)?|ordnung|verordnung)\b', text or '')}


def eigene_namen(g):
    """Nur der eigene Name eines Gesetzes: ganzer Titel, ganzer Langtitel, Klammername, Abkürzung."""
    out = set()
    for t in (g.get('titel'), g.get('langtitel'), g.get('abk'), g.get('amtabk')):
        if not t:
            continue
        out.add(stamm(t))
        out.add(stamm(re.sub(r'\s*\(.*$', '', t)))
        for k in re.findall(r'\(([A-ZÄÖÜ][\wäöüß\-]+(?:gesetz|gesetzbuch|ordnung|verordnung))\b', t):
            out.add(stamm(k))
        m = re.match(r'^(?:(?:Erste|Zweite|Dritte|Vierte|Fünfte)s?\s+)?([A-ZÄÖÜ][\wäöüß\-]+(?:gesetz|gesetzbuch|ordnung|verordnung))(?=\s|$|[-–(])', t)
        if m:
            out.add(stamm(m.group(1)))
        m = re.search(r'([A-ZÄÖÜ][\wäöüß]+(?:gesetz|gesetzbuch|ordnung|verordnung))\s*$', re.sub(r'\s*\(.*$', '', t))
        if m:
            out.add(stamm(m.group(1)))
    out.discard('')
    return out


def erledigte_gesetze():
    """Zitierende Gesetze, die selbst erledigt sind: dort ist ein Verweis auf altes Recht historisch, keine Altlast.
    Ganz erledigte Gesetze aus A01, Änderungs- und Anpassungsgesetze (Abkürzung) und der Einigungsvertrag."""
    from altlasten import SPENT_ABK
    from quelle import index
    out = {z['ort'] for z in lies_jsonl(os.path.join(BEFUNDE, 'A01.jsonl')) if z.get('klasse') == 'gesetz_ganz'}
    out |= {x['id'] for x in index() if SPENT_ABK.search(x.get('abk') or '') or x['id'].startswith('bund/einigvtr')}
    return out


def main():
    idx_titel = collections.defaultdict(set)
    korpus = []
    belege = collections.defaultdict(list)       # name -> Sätze mit aufgehoben/außer Kraft
    BELEG = re.compile(r'[^.\n]{0,200}(?:aufgehoben|außer Kraft|aufgeh\.|ersetzt durch|tritt an die Stelle)[^.\n]{0,200}')
    for g in gesetze():
        for s in eigene_namen(g):
            idx_titel[s].add(g['id'])
        korpus.append(g)
    vers = json.load(open(os.path.join(CACHE, 'verschwunden_meta.json')))
    idx_weg = collections.defaultdict(list)
    for r in vers:
        for t in (r['kurz'], r['lang'], r['abk'], r['amtabk']):
            for s in namen_aus(t) | ({nz(t)} if t else set()):
                idx_weg[s].append(r)
    hand = {}
    hp = os.path.join(HIER, 'aufgehoben_hand.tsv')
    if os.path.exists(hp):
        for z in csv.DictReader(open(hp), delimiter='\t'):
            hand[stamm(z['name'])] = z

    # Nennungen sammeln
    nennungen = collections.defaultdict(list)
    for g in korpus:
        for n in g['normen']:
            if n['status'] != 'geltend':
                continue
            for a in n['absaetze']:
                if a.get('weggefallen'):
                    continue
                t = a['text']
                for m in NAME.finditer(t):
                    roh = m.group(1)
                    s = stamm(roh)
                    if s in idx_titel or GATTUNG.match(roh) or len(s) < 9 or KEIN_GESETZ.search(s):
                        continue
                    nennungen[s].append((g, n, a.get('nr'), roh, m.start(), m.end(), t))
        # Belegsätze aus Text, Fußnoten, Hinweisen, Standangaben
        txt = ' '.join([g.get('hinweis') or '', g.get('stand') or ''] + [(n.get('fussnote') or '') for n in g['normen']]
                       + ['\n'.join(a['text'] for a in n['absaetze']) for n in g['normen']])
        for m in BELEG.finditer(txt):
            for s in namen_aus(m.group(0)):
                if s not in idx_titel and len(belege[s]) < 5:
                    belege[s].append((g['id'], re.sub(r'\s+', ' ', m.group(0)).strip()))
    json.dump(belege, open(os.path.join(CACHE, 'v03_belege.json'), 'w'), ensure_ascii=False, indent=0)

    # Klären je Name
    tabelle = []
    status_von = {}
    for s, ns in sorted(nennungen.items(), key=lambda kv: -len(kv[1])):
        roh = collections.Counter(x[3] for x in ns).most_common(1)[0][0]
        ctx_ddr = sum(1 for x in ns if DDR_KONTEXT.search(x[6][max(0, x[4] - 200):x[5] + 200]))
        ctx_land = sum(1 for x in ns if LAND_KONTEXT.search(x[6][max(0, x[4] - 120):x[5] + 60]))
        z = {'name': roh, 'stamm': s, 'status': '', 'datum': '', 'aufhebungsakt': '', 'nachfolger': '', 'quelle': '',
             'nennungen': len(ns), 'gesetze': len({x[0]['id'] for x in ns})}
        if s in hand:
            h = hand[s]
            z.update({k: h[k] for k in ('status', 'datum', 'aufhebungsakt', 'nachfolger', 'quelle')})
        elif s in idx_weg:
            r = sorted(idx_weg[s], key=lambda r: r['verschwunden'])[-1]
            st = r['stand']
            m = re.search(r'aufgeh\. durch ([^|]*?)(?:mWv|mit Ablauf|$)', st)
            d = re.search(r'(?:mWv|mit Ablauf d(?:es|\.)?)\s*([\d.]+)', st)
            if r['status'] == 'aufgehoben':
                z['status'] = 'aufgehoben'
            elif r['verschwunden'] in ('2026-05-08', '2026-05-12', '2026-05-13'):
                z['status'] = 'aus Portal entfernt (Vertragstext, Mai 2026)'
            else:
                z['status'] = 'aus Portal verschwunden, Grund offen'
            z['datum'] = d.group(1) if d else ''
            z['aufhebungsakt'] = m.group(1).strip() if m else ''
            e = re.search(r'Ersetzt durch ([^|]*)', st)
            z['nachfolger'] = e.group(1).strip() if e else ''
            z['quelle'] = (f"gesetze-im-internet.de, Verlauf QuantLaw/gesetze-im-internet: {r['slug']} zuletzt vorhanden vor Commit "
                           f"{r['commit'][:10]} vom {r['verschwunden']}; Standangabe: {st[:200]}")
        elif EU_NAME.search(s) or sum(1 for x in ns if re.search(r'\((?:EU|EG|EWG)\)', x[6][x[5]:x[5] + 40])) > len(ns) / 2:
            z['status'] = 'EU-Recht (Kurzname), siehe V04'
            z['quelle'] = 'Name oder Zitat „(EU)/(EG)“ hinter dem Namen'
        elif MANTEL.search(s):
            z['status'] = 'Änderungs- oder Mantelgesetz, im Portal nicht konsolidiert'
            z['quelle'] = 'Namensform; Mantelgesetze stehen bei gesetze-im-internet.de nur als eingearbeitete Änderungen'
        elif DDR_NAME.match(roh) or ctx_ddr > len(ns) / 2:
            z['status'] = 'DDR-Recht'
            z['quelle'] = 'Kontext der Nennungen (DDR, Beitrittsgebiet, Einigungsvertrag)'
        elif LAND.match(roh) or ctx_land > len(ns) / 2:
            z['status'] = 'Landesrecht oder Gattungsbegriff'
            z['quelle'] = 'Name oder Kontext der Nennungen'
        else:
            z['status'] = 'offen'
            if belege.get(s):
                z['quelle'] = 'Belegsatz im Korpus: ' + belege[s][0][0] + ': ' + belege[s][0][1][:250]
        status_von[s] = z
        tabelle.append(z)

    felder = ['name', 'status', 'datum', 'aufhebungsakt', 'nachfolger', 'quelle', 'nennungen', 'gesetze', 'stamm']
    with open(os.path.join(HIER, 'aufgehobene-gesetze.tsv'), 'w') as f:
        w = csv.DictWriter(f, felder, delimiter='\t', extrasaction='ignore', lineterminator='\n')
        w.writeheader()
        for z in tabelle:
            w.writerow(z)

    # Befunde: Nennungen von Namen mit Status aufgehoben (Handtabelle oder Verlauf)
    zeilen = []
    zaehl = collections.defaultdict(collections.Counter)
    erledigt = erledigte_gesetze()
    for s, ns in nennungen.items():
        z = status_von[s]
        if not z['status'].startswith('aufgehoben'):
            continue
        for g, n, absatz, roh, a, b, t in ns:
            hist = (bool(HIST.search(t[b:b + 160])) or bool(HIST.search(t[max(0, a - 80):a])) or bool(ZITATART.search(t[b:b + 40]))
                    or g['id'] in erledigt or n['id'].rsplit('/', 1)[-1] in ('inhaltsuebersicht', 'inhaltsverzeichnis')
                    or t[b:b + 40].lstrip().startswith('der Deutschen Demokratischen Republik'))
            art = 'historisch' if hist else 'regel'
            zaehl[g['id']][art] += 1
            zeilen.append({'id': '', 'code': 'V03', 'ort': n['id'], 'absatz': absatz, 'zitat': ausschnitt(t, a, b),
                           'ziel': z['name'], 'stufe': 'kandidat', 'beleg': beleg(g, n),
                           'notiz': f"„{z['name']}“ steht nicht im geltenden Bestand: {z['status']}"
                                    + (f" mit Wirkung vom {z['datum']}" if z['datum'] else '')
                                    + (f" durch {z['aufhebungsakt']}" if z['aufhebungsakt'] else '')
                                    + (f"; Nachfolger {z['nachfolger']}" if z['nachfolger'] else '')
                                    + f". Zitatart: {art}. Überleitungsklauseln des Aufhebungsgesetzes können den Verweis retten; dann überholt, nicht ins Leere.",
                           'vorschlag': f"Verweis auf {z['nachfolger']} umstellen" if z['nachfolger'] and art == 'regel' else '',
                           'art': art})
    zeilen.sort(key=lambda z: (z['ort'], z['ziel']))
    for i, z in enumerate(zeilen, 1):
        z['id'] = f'V03-{i:06d}'
    schreibe_jsonl(os.path.join(BEFUNDE, 'V03.jsonl'), zeilen)
    os.makedirs(os.path.join(HIER, 'zaehlung'), exist_ok=True)
    with open(os.path.join(HIER, 'zaehlung', 'V03.tsv'), 'w') as f:
        f.write('gesetz\tregel\thistorisch\tsumme\n')
        for g, c in sorted(zaehl.items(), key=lambda kv: -sum(kv[1].values())):
            f.write(f"{g}\t{c['regel']}\t{c['historisch']}\t{sum(c.values())}\n")
    st = collections.Counter()
    for z in tabelle:
        st[z['status'].split(' (')[0]] += 1
    print('Namen', len(tabelle), dict(st))
    print('Nennungen nach Status', dict(collections.Counter(status_von[s]['status'].split(' (')[0] for s, ns in nennungen.items() for _ in ns)))
    print('V03 Kandidaten', len(zeilen), dict(collections.Counter(z['art'] for z in zeilen)), 'Gesetze', len(zaehl))


if __name__ == '__main__':
    main()
