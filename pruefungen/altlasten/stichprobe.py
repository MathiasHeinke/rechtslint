"""Stichproben je Klasse: ziehen, zum Lesen ausgeben, Urteile eintragen, Trefferquote messen.

  python3 stichprobe.py ziehen <code> <klasse|*> [n=50]   -> befunde/stichproben/<datei>.tsv, Ausgabe zum Lesen
  python3 stichprobe.py urteil <datei> <urteile.tsv>       -> trägt urteil/begruendung ein (id<TAB>urteil<TAB>begruendung)
  python3 stichprobe.py quote                              -> Trefferquoten aller Dateien

Seed fest (20261210). Urteil: echt | falsch | unklar. „echt“ heißt: die Befundaussage der Klasse trifft am Text zu.
"""
import csv
import os
import random
import re
import sys

from quelle import BEFUNDE, gesetz, normtext, lies_jsonl

SEED = 20261210
ORDNER = os.path.join(BEFUNDE, 'stichproben')
FRAGE = {
    'A01:norm_ganz': 'Ist der gesamte Regelungsgehalt der Norm an vergangene Daten gebunden (erledigt)?',
    'A01:gesetz_ganz': 'Ist das ganze Gesetz durch Zeitablauf erledigt (nur noch für Altzeiträume relevant)?',
    'A02:regelbetrag': 'Steht ein DM-Betrag in einer fortgeltenden Regel (nicht bloß historisch)?',
    'A03:bezeichnung_in_regel': 'Nennt eine fortgeltende Regel eine nicht mehr bestehende Stelle als handelnde oder zuständige Stelle?',
    'A04:*': 'Ist das Wort alte Rechtschreibung (heute anders geschrieben)?',
    'V03:regel': 'Verweist eine fortgeltende Regel auf das aufgehobene Gesetz (nicht nur historisch)?',
    'V04:regel': 'Verweist eine fortgeltende Regel für ihren Inhalt auf den nicht mehr geltenden EU-Akt?',
}


def datei(code, klasse):
    return os.path.join(ORDNER, f"{code}{'' if klasse in ('*', 'regel') and code in ('V03', 'V04', 'A04') else '-' + klasse.replace('_', '-')}.tsv")


def ziehen(code, klasse, n=50):
    zeilen = lies_jsonl(os.path.join(BEFUNDE, f'{code}.jsonl'))
    if klasse != '*':
        zeilen = [z for z in zeilen if z.get('klasse', z.get('art')) == klasse]
    rnd = random.Random(SEED)
    probe = rnd.sample(zeilen, min(n, len(zeilen)))
    os.makedirs(ORDNER, exist_ok=True)
    pfad = datei(code, klasse)
    with open(pfad, 'w') as f:
        w = csv.writer(f, delimiter='\t', lineterminator='\n')
        w.writerow(['id', 'ort', 'klasse', 'zitat', 'beleg', 'urteil', 'begruendung'])
        for z in probe:
            w.writerow([z['id'], z['ort'], z.get('klasse', z.get('art', '')), re.sub(r'\s+', ' ', z['zitat'])[:400], z['beleg'], '', ''])
    print('#', pfad, len(zeilen), 'Kandidaten,', len(probe), 'gezogen. Frage:', FRAGE.get(f'{code}:{klasse}', ''))
    voll = code == 'A01'
    for z in probe:
        print(f"\n== {z['id']} {z['ort']}")
        if voll and z.get('klasse') == 'norm_ganz':
            g = gesetz(z['ort'].rsplit('/', 1)[0] if z['ort'].count('/') == 2 else z['ort'])
            n_ = next((x for x in g['normen'] if x['id'] == z['ort']), None)
            print((n_.get('titel') or '') + ' | ' + re.sub(r'\s+', ' ', normtext(n_))[:900] if n_ else z['zitat'])
        elif voll:
            g = gesetz(z['ort'])
            gl = [x for x in g['normen'] if x['status'] == 'geltend']
            print(g['titel'][:160], '|', len(gl), 'Normen |', ' / '.join(re.sub(r'\s+', ' ', normtext(x))[:160] for x in gl[:3]))
        else:
            print(re.sub(r'\s+', ' ', z['zitat'])[:420])


def urteil(name, quelle):
    pfad = os.path.join(ORDNER, name)
    u = {}
    for l in open(quelle):
        teile = l.rstrip('\n').split('\t')
        if len(teile) >= 2:
            u[teile[0]] = (teile[1], teile[2] if len(teile) > 2 else '')
    rows = list(csv.reader(open(pfad), delimiter='\t'))
    for r in rows[1:]:
        if r[0] in u:
            r[5], r[6] = u[r[0]]
    with open(pfad, 'w') as f:
        csv.writer(f, delimiter='\t', lineterminator='\n').writerows(rows)


def woerter(n=50):
    """A04 einzeln: zufällige Wortstellen statt Gesetze, damit die Quote das Wortmuster misst."""
    import altlasten as A
    from quelle import gesetz, beleg
    treffer = []
    for b in lies_jsonl(os.path.join(BEFUNDE, 'A04.jsonl')):
        g = gesetz(b['ort'].split('/')[1])
        for nm in g['normen']:
            if nm['status'] != 'geltend':
                continue
            for a in nm['absaetze']:
                if a.get('weggefallen'):
                    continue
                for m in A.ALT_RS.finditer(a['text']):
                    if not A.ALT_RS_NICHT.search(m.group(0)):
                        treffer.append((nm['id'], a['text'], m.start(), m.end(), beleg(g, nm)))
    random.seed(SEED)
    with open(os.path.join(ORDNER, 'A04.tsv'), 'w') as o:
        w = csv.writer(o, delimiter='\t', lineterminator='\n')
        w.writerow(['id', 'ort', 'klasse', 'zitat', 'beleg', 'urteil', 'begruendung'])
        for i, (ort, t, s, e, bl) in enumerate(random.sample(treffer, n), 1):
            w.writerow([f'A04-wort-{i:02d}', ort, 'wort', re.sub(r'\s+', ' ', t[max(0, s - 60):s] + '»' + t[s:e] + '«' + t[e:e + 40]), bl, '', ''])
    print(len(treffer), 'Wortstellen')


def quote():
    for f in sorted(os.listdir(ORDNER)):
        if not f.endswith('.tsv'):
            continue
        rows = list(csv.DictReader(open(os.path.join(ORDNER, f)), delimiter='\t'))
        c = {k: sum(1 for r in rows if r['urteil'] == k) for k in ('echt', 'falsch', 'unklar')}
        n = c['echt'] + c['falsch']
        print(f"{f}\t{len(rows)} gelesen\techt {c['echt']}\tfalsch {c['falsch']}\tunklar {c['unklar']}\tTrefferquote {c['echt'] / n:.0%}" if n else f)


if __name__ == '__main__':
    if sys.argv[1] == 'woerter':
        woerter()
    elif sys.argv[1] == 'ziehen':
        ziehen(sys.argv[2], sys.argv[3], int(sys.argv[4]) if len(sys.argv) > 4 else 50)
    elif sys.argv[1] == 'urteil':
        urteil(sys.argv[2], sys.argv[3])
    else:
        quote()
