"""Stichproben je Klasse am amtlichen Text von gesetze-im-internet.de.

python3 -m rechtslint stichprobe <code> [n] [seed]
  zieht n Kandidaten (fester Seed), lädt Quell- und Zielseite (Zwischenspeicher daten/cache/gii),
  prüft, ob das Zitat dort steht und ob das Ziel dort weggefallen ist oder fehlt,
  und legt befunde/stichproben/<code>.tsv an (Spalte urteil bleibt leer, bis gelesen wurde).
Urteile: echt | historisch | lesefehler. Bestehende Urteile bleiben erhalten.
"""
import csv
import hashlib
import html
import json
import os
import random
import re
import sys
import time
import urllib.error
import urllib.request

from .befunde import BEFUNDE, WURZEL, beleg

CACHE = os.path.join(WURZEL, 'daten', 'cache', 'gii')
FELDER = ['schluessel', 'id', 'ort', 'ziel', 'ziel_absatz', 'zitat', 'beleg', 'zitat_amtlich', 'ziel_amtlich', 'urteil', 'notiz']


def hole(url):
    os.makedirs(CACHE, exist_ok=True)
    p = os.path.join(CACHE, hashlib.sha1(url.encode()).hexdigest() + '.html')
    if os.path.exists(p):
        with open(p, encoding='utf-8', errors='replace') as f:
            return f.read()
    req = urllib.request.Request(url, headers={'User-Agent': 'rechtslint-stichprobe/0.1 (Forschung, offene Daten)'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            raw = r.read()
            cs = re.search(rb'charset=([\w-]+)', raw[:600])
            body = raw.decode(cs.group(1).decode() if cs else 'utf-8', errors='replace')
    except urllib.error.HTTPError as e:
        body = f'HTTP {e.code}'
    time.sleep(0.3)
    with open(p, 'w', encoding='utf-8') as f:
        f.write(body)
    return body


def seitentext(h):
    m = re.search(r'<div class="jnnorm".*', h, re.S)
    t = m.group(0) if m else h
    t = re.split(r'<div class="jnfootnote|<div id="fusszeile|<div class="footer', t)[0]
    t = re.sub(r'<(?:br|/p|/dd|/dt|/tr)[^>]*>', '\n', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    return ' '.join(html.unescape(t).split())


def norm(s):
    return re.sub(r'[^0-9a-zäöüß§]+', '', s.lower())


def ziel_url(ziel, ix):
    gid, slug = ziel.rsplit('/', 1)
    if gid not in ix:
        return None
    return beleg({'gii': ix[gid]['gii']}, {'id': ziel})


def ziel_lage(h):
    if h.startswith('HTTP 404') or 'Seite nicht gefunden' in h:
        return 'Seite fehlt'
    titel = re.search(r'jnentitel">([^<]*)<', h)
    titel = html.unescape(titel.group(1)) if titel else ''
    t = seitentext(h)
    if re.search(r'weggefallen|aufgehoben', titel) or re.match(r'^\s*\S*\s*\S*\s*-\s*$', t[:40]):
        return 'weggefallen: ' + titel
    return 'vorhanden: ' + titel + ' | ' + t[:200]


def ziehen(code, n=50, seed=2026):
    rows = [json.loads(l) for l in open(os.path.join(BEFUNDE, code + '.jsonl'), encoding='utf-8')]
    pfad = os.path.join(BEFUNDE, 'stichproben', code + '.tsv')
    alt = {}
    if os.path.exists(pfad):
        with open(pfad, encoding='utf-8') as f:
            alt = {r['schluessel']: r for r in csv.DictReader(f, delimiter='\t')}
    ix = {x['id']: x for x in json.load(open(os.path.join(WURZEL, 'daten', 'bund-index.json'), encoding='utf-8'))}
    # gezogen wird aus allen heutigen Kandidaten, auch schon gelesenen: sonst wäre die Quote verzerrt.
    # Urteile früherer Runden (<code>-runde*.tsv) werden vorbelegt, Lesearbeit geht nicht verloren.
    from .befunde import lies_urteile
    frueher = lies_urteile(code)
    kand = list(rows)
    if seed == 'sha1':   # stabile Auswahl: kleinster SHA-1 des Befundschlüssels, unabhängig von Reihenfolge und Laufnummer
        kand.sort(key=lambda b: hashlib.sha1(b['schluessel'].encode()).hexdigest())
    else:
        random.Random(seed).shuffle(kand)
    wahl = [b for b in kand if b['schluessel'] in alt]
    for b in kand:
        if len(wahl) >= max(n, len(wahl)):
            break
        if b not in wahl:
            wahl.append(b)
    out = []
    for b in wahl[:max(n, len(alt))]:
        r = alt.get(b['schluessel']) or frueher.get(b['schluessel'], {})
        h = hole(b['beleg'])
        t = seitentext(h)
        if b['code'] in ('V06', 'T04', 'T05'):   # treffer ist dort eine Fehlerart, kein Textstück
            kern = b.get('roh') or re.sub(r'^(?:Sonst|Hinweis):\s*', '', b['zitat']).split(' | ')[0]
        else:
            kern = b.get('treffer') or b.get('roh') or b['zitat']
        steht = norm(kern[:60]) in norm(t) if kern else False
        if not steht and kern and b['beleg'].endswith('/index.html'):   # Eingangsformel, Kopfvermerk: auf der Gesamtseite
            m = re.search(r'href="\.?/?(BJNR\w+\.html)"', h)
            if m:
                steht = norm(kern[:60]) in norm(seitentext(hole(b['beleg'].rsplit('/', 1)[0] + '/' + m.group(1))))
        zl = ''
        if b.get('ziel') and b['ziel'].startswith('bund/'):
            u = ziel_url(b['ziel'], ix)
            zl = ziel_lage(hole(u)) if u else 'kein Ziel'
        out.append({'schluessel': b['schluessel'], 'id': b['id'], 'ort': b['ort'], 'ziel': b.get('ziel') or '',
                    'ziel_absatz': b.get('ziel_absatz') or '', 'zitat': b['zitat'], 'beleg': b['beleg'],
                    'zitat_amtlich': 'ja' if steht else ('Seite fehlt' if h.startswith('HTTP') else 'nein'),
                    'ziel_amtlich': zl, 'urteil': r.get('urteil', ''), 'notiz': r.get('notiz', '')})
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FELDER, delimiter='\t')
        w.writeheader()
        w.writerows(out)
    print(f'{len(out)} Fälle in {pfad}')
    return out


def quote(code):
    pfad = os.path.join(BEFUNDE, 'stichproben', code + '.tsv')
    with open(pfad, encoding='utf-8') as f:
        rows = [r for r in csv.DictReader(f, delimiter='\t') if r['urteil']]
    from collections import Counter
    c = Counter(r['urteil'] for r in rows)
    n = len(rows)
    return {'gelesen': n, **c, 'trefferquote': round(c.get('echt', 0) / n, 3) if n else None}


if __name__ == '__main__':
    ziehen(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 50, sys.argv[3] if len(sys.argv) > 3 else 2026)
