"""Änderungsverlauf einzelner Gesetze aus QuantLaw/gesetze-im-internet (Zweig data), ohne Vollklon.

Aufruf (braucht Netz und `gh`):  python3 pruefungen/graph/verlauf_holen.py estg estdv_1955 ao_1977 solzg_1995

1. Die GitHub-API liefert die Commits, die den Ordner eines Gesetzes berührt haben.
2. Für jeden Commit wird nur die eine XML-Datei über raw.githubusercontent.com geladen.
3. Gespeichert wird je Fassung nur ein Fingerabdruck je Norm (Text ohne Baudatum) und der Standvermerk,
   in `pruefungen/graph/cache/verlauf-<gesetz>.json`. Die XML-Dateien selbst werden nicht aufbewahrt.

`bauen.py` liest nur diesen Cache; fehlt er, meldet die Fallstudie den Verlauf als offen.
"""
import concurrent.futures as cf
import hashlib
import json
import os
import subprocess
import sys
import urllib.request
import xml.etree.ElementTree as ET

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import lesen  # noqa: E402

REPO = 'QuantLaw/gesetze-im-internet'
CACHE = os.path.join(HIER, 'cache')


def commits(slug):
    out = subprocess.run(['gh', 'api', '--paginate', f'repos/{REPO}/commits?sha=data&path=data/items/{slug}&per_page=100',
                          '--jq', '.[] | [.sha, .commit.committer.date] | @tsv'], capture_output=True, text=True, check=True).stdout
    return [l.split('\t') for l in out.splitlines() if l]


def datei(slug):
    out = subprocess.run(['gh', 'api', f'repos/{REPO}/contents/data/items/{slug}?ref=data', '--jq', '.[].name'],
                         capture_output=True, text=True, check=True).stdout.split()
    return next(n for n in out if n.endswith('.xml'))


def fassung(slug, name, sha):
    url = f'https://raw.githubusercontent.com/{REPO}/{sha}/data/items/{slug}/{name}'
    roh, fehler = None, ''
    for _ in range(5):  # raw.githubusercontent.com bricht große Dateien gelegentlich ab
        try:
            roh = urllib.request.urlopen(url, timeout=90).read()
            break
        except Exception as e:  # Datei hieß früher anders, fehlte oder die Leitung brach ab
            fehler = str(e)[:120]
    if roh is None:
        return {'sha': sha, 'fehler': fehler}
    root = ET.fromstring(roh)
    normen, stand = {}, ''
    gesehen = {}
    for i, n in enumerate(root.iter('norm')):
        md = n.find('metadaten')
        if md is None:
            continue
        if i == 0:
            stand = ' | '.join(''.join(s.itertext()).strip() for s in md.iter('standkommentar'))
        bez = ' '.join((md.findtext('enbez') or '').split())
        if not bez or bez.lower().startswith('inhalt'):
            continue
        teil = lesen.norm_teil(bez)
        gesehen[teil] = gesehen.get(teil, 0) + 1
        if gesehen[teil] > 1:
            teil = f'{teil}~{gesehen[teil]}'
        flach, _ = lesen._norm_struktur(n.find('textdaten/text'))
        titel = ' '.join(''.join(md.find('titel').itertext()).split()) if md.find('titel') is not None else ''
        normen[teil] = hashlib.sha1((titel + '\n' + flach).encode()).hexdigest()[:12]
    return {'sha': sha, 'stand': stand, 'normen': normen}


def main(slugs):
    os.makedirs(CACHE, exist_ok=True)
    for slug in slugs:
        cs = commits(slug)
        name = datei(slug)
        alt = {}
        pfad = os.path.join(CACHE, f'verlauf-{slug}.json')
        if os.path.exists(pfad):  # vorhandene, fehlerfreie Fassungen nicht neu laden
            alt = {f['sha']: f for f in json.load(open(pfad))['fassungen'] if 'fehler' not in f}
        with cf.ThreadPoolExecutor(4) as ex:
            fs = list(ex.map(lambda c: alt.get(c[0]) or fassung(slug, name, c[0]), cs))
        for f, (sha, datum) in zip(fs, cs):
            f['datum'] = datum
        fs.sort(key=lambda f: f['datum'])
        json.dump({'gesetz': slug, 'quelle': f'https://github.com/{REPO}/commits/data/data/items/{slug}',
                   'datei': name, 'fassungen': fs}, open(os.path.join(CACHE, f'verlauf-{slug}.json'), 'w'))
        print(slug, len(fs), 'Fassungen,', sum(1 for f in fs if 'fehler' in f), 'Fehler')


if __name__ == '__main__':
    main(sys.argv[1:] or ['estg', 'estdv_1955', 'ao_1977', 'solzg_1995'])
