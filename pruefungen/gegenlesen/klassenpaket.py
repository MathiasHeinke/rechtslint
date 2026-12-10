"""Blindes Lesepaket für die Klassen V06 (Ermächtigungsgrundlage) und T04 (Inhaltsübersicht).

Liest die Stichproben `befunde/stichproben/<code>.tsv`, mischt Vergleichsfälle ohne Befund darunter
und schreibt Pakete für ein Modell einer anderen Familie. Lesen wie in `verweispaket.py`.

  python3 -I pruefungen/gegenlesen/klassenpaket.py bauen  <zielordner>
  python3 -I pruefungen/gegenlesen/verweispaket.py lesen  <zielordner>
  python3 -I pruefungen/gegenlesen/klassenpaket.py werten <zielordner>
"""
import collections, csv, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verweispaket as vp

sys.path.insert(0, vp.WURZEL)
from rechtslint import struktur

JE_PAKET = 8

V06_AUFTRAG = """Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen {n} Fälle. Jeder Fall zeigt die Eingangsformel einer Rechtsverordnung des Bundes im heutigen Wortlaut der nichtamtlichen Konsolidierung (gesetze-im-internet.de), eine Ermächtigungsgrundlage, die darin genannt sein soll, und den heutigen Stand der Stelle, auf die sie zeigen soll.

Aufgabe je Fall: Lies den Text selbst und entscheide.
- "grundlage_fehlt_heute": Die Eingangsformel nennt diese Vorschrift als Ermächtigung, und im heutigen Gesetz gibt es die Vorschrift oder den genannten Absatz nicht mehr, oder sie ist weggefallen.
- "grundlage_vorhanden": Die genannte Vorschrift gibt es heute, und sie enthält erkennbar eine Ermächtigung oder passt zum Gegenstand.
- "anderer_inhalt": Die Stelle gibt es heute, sie regelt aber erkennbar etwas anderes als eine passende Ermächtigung.
- "kein_solcher_verweis": Die Eingangsformel nennt diese Vorschrift so nicht, oder sie meint erkennbar ein anderes Gesetz als angegeben.
- "unklar": aus dem gezeigten Text nicht zu entscheiden.

Sei streng in beide Richtungen. Stütze dich nur auf den gezeigten Text, benutze keine Werkzeuge. Manche Fälle sind Vergleichsfälle ohne Mangel.

Antworte ausschließlich mit einem JSON-Array mit genau {n} Objekten, eines je Fall, in der Reihenfolge der Fälle:
- "fall": Nummer
- "urteil": einer der fünf Werte
- "stelle": wörtliches Zitat aus der Eingangsformel, höchstens 160 Zeichen, sonst ""
- "begruendung": ein bis zwei Sätze
"""

T04_AUFTRAG = """Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen {n} Fälle. Jeder Fall zeigt einen Auszug aus der Inhaltsübersicht eines Bundesgesetzes oder einer Bundesverordnung (nichtamtliche Konsolidierung, gesetze-im-internet.de) und eine Vorschrift aus dem Text desselben Regelwerks.

Aufgabe je Fall: Vergleiche, wie die Inhaltsübersicht die Vorschrift führt, mit der Vorschrift im Text.
- "widerspruch": Übersicht und Text widersprechen sich in der Sache: Die Überschrift nennt einen anderen Gegenstand, die Übersicht betitelt eine weggefallene Vorschrift noch, führt eine geltende als weggefallen, oder die Vorschrift fehlt in der Übersicht, obwohl die Nachbarn dort stehen.
- "nur_schreibweise": Die Überschriften unterscheiden sich nur in Schreibweise, Abkürzung, Zeichensetzung, Wortstellung oder einem Zusatz ohne eigenen Gehalt.
- "passt": Übersicht und Text stimmen überein.
- "unklar": aus dem gezeigten Auszug nicht zu entscheiden, etwa weil die Übersicht nur Abschnitte nennt.

Sei streng in beide Richtungen. Stütze dich nur auf den gezeigten Text, benutze keine Werkzeuge. Manche Fälle sind Vergleichsfälle ohne Mangel.

Antworte ausschließlich mit einem JSON-Array mit genau {n} Objekten, eines je Fall, in der Reihenfolge der Fälle:
- "fall": Nummer
- "urteil": einer der vier Werte
- "stelle": wörtliches Zitat der betroffenen Zeile der Übersicht, höchstens 160 Zeichen, sonst ""
- "begruendung": ein bis zwei Sätze
"""


def befunde(code):
    return {b['id']: b for b in map(json.loads, open(os.path.join(vp.WURZEL, 'befunde', code + '.jsonl'), encoding='utf-8'))}


def stichprobe(code):
    pfad = os.path.join(vp.WURZEL, 'befunde', 'stichproben', code + '.tsv')
    return [r['id'] for r in csv.DictReader(open(pfad, encoding='utf-8'), delimiter='\t')]


def gesetze_stabil(anzahl):
    namen = sorted(os.listdir(os.path.join(vp.WURZEL, 'daten', 'bund')), key=lambda s: vp.sha((s, 'klassen')))
    return [vp.gesetz(n[:-5]) for n in namen[:anzahl]]


def v06_faelle():
    B, faelle = befunde('V06'), []
    for i in stichprobe('V06'):
        b = B[i]
        faelle.append({'klasse': 'V06', 'gruppe': 'V06 ' + b['treffer'], 'id': i, 'ort': b['ort'], 'roh': b['roh'],
                       'ziel': b['ziel'], 'ziel_absatz': b.get('ziel_absatz')})
    kand = []
    for g in gesetze_stabil(900):
        for n in g['normen']:
            if not n['id'].endswith('/eingangsformel'):
                continue
            for v in n.get('verweise') or []:
                if v.get('ergebnis') == 'ok' and v.get('art') == 'extern' and v.get('ziel'):
                    kand.append({'klasse': 'V06', 'gruppe': 'V06 vergleich', 'id': '', 'ort': n['id'], 'roh': v['roh'],
                                 'ziel': v['ziel'], 'ziel_absatz': v.get('ziel_absatz')})
                    break
    return faelle + sorted(kand, key=lambda f: vp.sha((f['ort'], f['ziel'])))[:8]


def v06_text(f):
    q, z = f['ort'].split('/'), f['ziel'].split('/')
    g, n = vp.norm(q[1], vp.lab(q[2]))
    return (f"### Fall {f['fall']}: {g.get('abk') or g['titel']}\n"
            f"Ermächtigungsgrundlage, um die es geht: „{f['roh']}“\n\n"
            f"Eingangsformel:\n{g['titel']}\n{vp.ausschnitt(n, f['roh'], 3200)}\n\n"
            f"Heutiger Stand der Stelle, auf die sie zeigen soll:\n{vp.zielstand(z[1], vp.lab(z[2]), f.get('ziel_absatz'))}\n")


def toc_text(g, ort):
    T = next(n for n in g['normen'] if n['id'] == ort)
    return '\n'.join(a['text'] for a in T['absaetze'])


def fenster(text, marke, breite=3600):
    if len(text) <= breite:
        return text
    i = text.find(marke) if marke else -1
    if i < 0:
        return None
    a = max(0, i - breite // 2)
    return ('[…]\n' if a else '') + text[a:a + breite] + '\n[…]'


def t04_faelle():
    B, faelle = befunde('T04'), []
    for i in stichprobe('T04'):
        b = B[i]
        faelle.append({'klasse': 'T04', 'gruppe': 'T04 ' + b['treffer'].split(':')[0], 'id': i, 'ort': b['ort'],
                       'ziel': b['ziel'], 'zeile': b['zitat']})
    kand = []
    for g in gesetze_stabil(1500):
        tocs = [n for n in g['normen'] if struktur.KOPF.match(n['bez'] or '')]
        normen = {n['id'].rsplit('/', 1)[1]: n for n in g['normen']}
        for T in tocs[:1]:
            for art, nr, bis, titel, zeile in struktur.toc_eintraege('\n'.join(a['text'] for a in T['absaetze'])):
                n = normen.get(struktur.slug_von(art, nr))
                if not bis and n and titel and n['status'] == 'geltend' and n.get('titel') \
                        and struktur.norm_titel(titel) == struktur.norm_titel(n['titel']):
                    kand.append({'klasse': 'T04', 'gruppe': 'T04 vergleich', 'id': '', 'ort': T['id'], 'ziel': n['id'], 'zeile': zeile})
                    break
    return faelle + sorted(kand, key=lambda f: vp.sha((f['ort'], f['ziel'])))[:10]


def t04_text(f):
    q = f['ort'].split('/')
    g = vp.gesetz(q[1])
    toc = toc_text(g, f['ort'])
    n = next((x for x in g['normen'] if x['id'] == f['ziel']), None)
    marke = f['zeile'].split(' | ')[0][:40]
    auszug = fenster(toc, f['zeile'][:40]) or fenster(toc, marke)
    if auszug is None and n is not None:   # Norm fehlt in der Übersicht: Fenster um die Vorgängerin
        i = g['normen'].index(n)
        for vor in reversed(g['normen'][max(0, i - 4):i]):
            auszug = fenster(toc, vor['bez'])
            if auszug:
                break
    auszug = auszug or toc[:3600] + '\n[…]'
    if n is None:
        stand = f"Eine Vorschrift mit der Bezeichnung „{f['ziel'].rsplit('/', 1)[1]}“ gibt es im Text nicht."
    else:
        stand = (f"{n['bez']} {n.get('titel') or '(ohne Überschrift)'}\nStand: {n['status']}\n"
                 f"Textbeginn: {vp.normtext(n, 260) or '(leer)'}")
    return (f"### Fall {f['fall']}: {g.get('abk') or g['titel']}, {f['ziel'].rsplit('/', 1)[1]}\n"
            f"Inhaltsübersicht (Auszug):\n{auszug}\n\nVorschrift im Text:\n{stand}\n")


def bauen(ziel):
    os.makedirs(ziel, exist_ok=True)
    alle, nr, paket = [], 0, 0
    for faelle, auftrag, text in ((v06_faelle(), V06_AUFTRAG, v06_text), (t04_faelle(), T04_AUFTRAG, t04_text)):
        faelle.sort(key=lambda f: vp.sha((f['ort'], f['ziel'] or '', 'misch')))
        for f in faelle:
            nr += 1
            f['fall'] = nr
        for p in range(0, len(faelle), JE_PAKET):
            teil = faelle[p:p + JE_PAKET]
            paket += 1
            open(os.path.join(ziel, f'paket-{paket:02d}.md'), 'w', encoding='utf-8').write(
                '\n'.join([auftrag.format(n=len(teil))] + [text(f) for f in teil]))
        alle += faelle
    json.dump(alle, open(os.path.join(ziel, 'schluessel.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(alle), 'Fälle,', paket, 'Pakete:', dict(collections.Counter(f['gruppe'] for f in alle)))


def werten(ziel):
    faelle = {f['fall']: f for f in json.load(open(os.path.join(ziel, 'schluessel.json'), encoding='utf-8'))}
    tab, zeilen = collections.defaultdict(collections.Counter), []
    for datei in sorted(os.listdir(ziel)):
        if datei.startswith(vp.MODELL) and datei.endswith('.json'):
            for u in json.load(open(os.path.join(ziel, datei), encoding='utf-8')):
                f = faelle.get(u.get('fall'))
                if f:
                    tab[f['gruppe']][u.get('urteil')] += 1
                    zeilen.append({**f, **u})
    with open(os.path.join(ziel, 'urteile.jsonl'), 'w', encoding='utf-8') as aus:
        for z in sorted(zeilen, key=lambda z: z['fall']):
            aus.write(json.dumps(z, ensure_ascii=False) + '\n')
    for g in sorted(tab):
        print(f"{g}: {sum(tab[g].values())} | " + ', '.join(f'{k} {v}' for k, v in tab[g].most_common()))
    print(len(zeilen), 'von', len(faelle), 'Fällen beurteilt')


if __name__ == '__main__':
    (bauen if sys.argv[1] == 'bauen' else werten)(sys.argv[2])
