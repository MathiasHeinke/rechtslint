"""Korpus lesen, Verweise erkennen und auflösen, daten/bund/<gesetz>.json schreiben."""
import glob
import json
import multiprocessing as mp
import os
import time

from .korpus import lese_gesetz

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KORPUS = os.path.join(WURZEL, 'korpus', 'gii-daten', 'data', 'items')
DATEN = os.path.join(WURZEL, 'daten')


def _lies(d):
    slug = os.path.basename(d)
    fs = sorted(glob.glob(os.path.join(d, '*.xml')))
    if not fs:
        return None
    try:
        return lese_gesetz(fs[0], slug)
    except Exception as e:  # ein kaputtes Gesetz soll den Lauf nicht anhalten
        return {'fehler': f'{slug}: {e!r}'}


_GESETZE = None
_INDEX = None


def _verweise(gid):
    from .verweise import verweise_gesetz
    G = _GESETZE[gid]
    verweise_gesetz(G, _INDEX)
    return G


def lies_alle(korpus=KORPUS, prozesse=None):
    ordner = sorted(d for d in glob.glob(os.path.join(korpus, '*')) if os.path.isdir(d))
    with mp.get_context('fork').Pool(prozesse) as p:
        res = p.map(_lies, ordner, chunksize=20)
    gesetze, fehler = {}, []
    for G in res:
        if G is None:
            continue
        if 'fehler' in G:
            fehler.append(G['fehler'])
            continue
        if G['id'] in gesetze:
            fehler.append(f'Kennung doppelt: {G["id"]} ({G["gii"]})')
            continue
        gesetze[G['id']] = G
    return gesetze, fehler


def bauen(ziel=DATEN, korpus=KORPUS, mit_verweisen=True, prozesse=None):
    global _GESETZE, _INDEX
    t0 = time.time()
    gesetze, fehler = lies_alle(korpus, prozesse)
    t1 = time.time()
    print(f'{len(gesetze)} Gesetze gelesen in {t1 - t0:.0f} s, {len(fehler)} Fehler')
    for f in fehler[:20]:
        print('  ', f)
    if mit_verweisen:
        from .namen import Index
        _INDEX = Index(gesetze)
        _GESETZE = gesetze
        with mp.get_context('fork').Pool(prozesse) as p:
            res = p.map(_verweise, list(gesetze), chunksize=20)
        gesetze = {G['id']: G for G in res}
        print(f'Verweise erkannt und aufgelöst in {time.time() - t1:.0f} s')
    out = os.path.join(ziel, 'bund')
    os.makedirs(out, exist_ok=True)
    index = []
    for gid, G in sorted(gesetze.items()):
        name = gid.split('/', 1)[1]
        with open(os.path.join(out, name + '.json'), 'w', encoding='utf-8') as f:
            json.dump(G, f, ensure_ascii=False, separators=(',', ':'))
        index.append({'id': gid, 'gii': G['gii'], 'abk': G['abk'], 'amtabk': G['amtabk'], 'titel': G['titel'],
                      'ausfertigung': G['ausfertigung'], 'stand': G['stand'], 'normen': len(G['normen']),
                      'verweise': sum(len(N['verweise']) for N in G['normen'])})
    with open(os.path.join(ziel, 'bund-index.json'), 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=0)
    print(f'{len(index)} Dateien in {out}, gesamt {time.time() - t0:.0f} s')
    return gesetze
