"""Einlesen für Strang B (Altlasten und EU).

Eine Stelle für die Datenquelle: `gesetze()` liest `daten/bund/<gesetz>.json`
nach Datenvertrag (erzeugt von Strang A, `python3 -m rechtslint nurtext`).
Alles andere in diesem Ordner liest nur über diese Funktionen.

Aufruf zum Nachlesen einer Norm:
    python3 pruefungen/altlasten/quelle.py <gesetz-kennung> [<bez-anfang>]
"""
import glob
import json
import os
import re
import sys

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DATEN = os.path.join(WURZEL, 'daten', 'bund')
HIER = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HIER, 'cache')
BEFUNDE = os.path.join(WURZEL, 'befunde')
STICHTAG = '2026-12-10'


def _lade(f):
    """Liest eine Datei; Strang A schreibt daten/bund mitunter gerade neu, dann kurz warten."""
    import time
    for versuch in range(20):
        try:
            with open(f, encoding='utf-8') as fh:
                return json.load(fh)
        except (json.JSONDecodeError, FileNotFoundError):
            time.sleep(1.5)
    raise RuntimeError('nicht lesbar: ' + f)


def gesetze():
    """Alle Bundesgesetze als Dicts nach Datenvertrag, sortiert nach Kennung."""
    for f in sorted(glob.glob(os.path.join(DATEN, '*.json'))):
        if os.path.exists(f):
            yield _lade(f)


def gesetz(kennung):
    name = kennung.split('/', 1)[1] if '/' in kennung else kennung
    return _lade(os.path.join(DATEN, name + '.json'))


def index():
    with open(os.path.join(WURZEL, 'daten', 'bund-index.json'), encoding='utf-8') as fh:
        return json.load(fh)


def normtext(n):
    return '\n'.join(a['text'] for a in n['absaetze'] if not a.get('weggefallen'))


def beleg(g, n=None):
    """Link auf den Text bei gesetze-im-internet.de."""
    base = g['quelle'] if g.get('quelle') else f"https://www.gesetze-im-internet.de/{g['gii']}/"
    if n is None:
        return base
    bez = n['bez']
    m = re.fullmatch(r'§\s*(\d+[a-z]*)', bez)
    if m:
        return base + f'__{m.group(1)}.html'
    m = re.fullmatch(r'Art\.?\s*(\d+[a-z]*)', bez)
    if m:
        return base + f'art_{m.group(1)}.html'
    return base + 'index.html'


def ausschnitt(text, a, b, rand=140):
    s = text[max(0, a - rand):a] + '»' + text[a:b] + '«' + text[b:b + rand]
    return re.sub(r'\s+', ' ', s).strip()


PRUEFSTUFE = {'V03': 'L1', 'V04': 'L1', 'A01': 'L2', 'A02': 'L2', 'A03': 'L1', 'A04': 'L1'}   # PLAN.md, Datenvertrag


def schreibe_jsonl(pfad, zeilen):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w', encoding='utf-8') as f:
        for z in zeilen:
            if z.get('code') in PRUEFSTUFE:
                z.setdefault('pruefstufe', PRUEFSTUFE[z['code']])
                z.setdefault('herkunft', 'ungeprueft')
            f.write(json.dumps(z, ensure_ascii=False) + '\n')


def lies_jsonl(pfad):
    with open(pfad, encoding='utf-8') as f:
        return [json.loads(l) for l in f if l.strip()]


if __name__ == '__main__':
    g = gesetz(sys.argv[1])
    print(g['id'], g['abk'], '|', g['titel'][:120], '|', g.get('stand', ''))
    pref = sys.argv[2] if len(sys.argv) > 2 else None
    for n in g['normen']:
        if pref is None or n['bez'].startswith(pref) or pref == n['id'].split('/')[-1]:
            print('---', n['bez'], n.get('titel') or '', f"[{n['status']}]")
            if pref is not None:
                print(normtext(n)[:int(os.environ.get('MAX', 4000))])
