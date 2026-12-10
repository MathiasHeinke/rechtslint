"""Markdown-Zwilling: md/<kennung>.md je Norm, md/<gesetz>.md als Übersicht je Gesetz, md/<ebene>.md als Liste.

Jede Normseite: Kopf (Kennung, Gesetz, Stand, Quelle, Status), Absätze mit relativen Links auf jedes
aufgelöste Ziel, das es im Bestand gibt, Fußnote, am Ende die Befunde der Norm aus befunde/<code>.jsonl
(alle Stränge, ohne die gefilterten). Gelinkt wird nur, was eine eigene Seite hat; tote Ziele bleiben Text.
"""
import collections
import glob
import json
import os
import re

HIER = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATEN = os.path.join(HIER, 'daten')
MD = os.path.join(HIER, 'md')
BEFUNDE = os.path.join(HIER, 'befunde')
EBENEN = ('bund', 'st')


def rel(von, nach):
    """Relativer Link von Seite <von>.md auf Seite <nach>.md (beides Kennungen)."""
    return os.path.relpath(nach + '.md', os.path.dirname(von + '.md'))


def esc(t):
    """Markdown-Steuerzeichen im Gesetzestext entschärfen, ohne den Text zu verändern."""
    t = t.replace('\\', '\\\\').replace('*', '\\*').replace('_', '\\_').replace('[', '\\[').replace(']', '\\]')
    t = t.replace('<', '&lt;')
    return re.sub(r'^(\s*)(#|>|-|\+)', r'\1\\\2', t, flags=re.M)


def lade_gesetze():
    gesetze = []
    for e in EBENEN:
        for p in sorted(glob.glob(os.path.join(DATEN, e, '*.json'))):
            with open(p, encoding='utf-8') as f:
                G = json.load(f)
            if isinstance(G, dict) and 'normen' in G:
                gesetze.append(G)
    return gesetze


def lade_befunde():
    out = collections.defaultdict(list)
    for p in sorted(glob.glob(os.path.join(BEFUNDE, '*.jsonl'))):
        if p.endswith('-gefiltert.jsonl'):
            continue
        with open(p, encoding='utf-8') as f:
            for z in f:
                z = z.strip()
                if not z:
                    continue
                try:
                    b = json.loads(z)
                except json.JSONDecodeError:
                    continue
                if isinstance(b, dict) and b.get('ort'):
                    out[b['ort']].append(b)
    return out


def absatz_md(kennung, A, verweise, seiten):
    """Absatztext mit Links. Verweise tragen von/bis relativ zum Absatztext."""
    t = A['text']
    stellen = []
    for v in verweise:
        ziel = v.get('ziel')
        if not ziel or ziel not in seiten or v.get('von') is None:
            continue
        a, b = v['von'], v['bis']
        if not (0 <= a < b <= len(t)) or not re.match(r'(?:§|Art|\d)', t[a:b]):
            continue
        anker = f"#absatz-{v['ziel_absatz']}" if v.get('ziel_absatz') else ''
        stellen.append((a, b, rel(kennung, ziel) + anker))
    stellen.sort()
    teile, pos = [], 0
    for a, b, link in stellen:
        if a < pos:
            continue   # überlappende Spannen: die erste gewinnt
        teile.append(esc(t[pos:a]))
        teile.append(f'[{esc(t[a:b])}]({link})')
        pos = b
    teile.append(esc(t[pos:]))
    text = ''.join(teile).replace('\n', '  \n')
    marke = f'<a id="absatz-{A["nr"]}"></a>' if A.get('nr') else ''
    return marke + text


def norm_md(G, N, seiten, befunde, gliederung):
    k = N['id']
    zeilen = [f"# {N['bez']} {N.get('titel') or ''}".rstrip(), '']
    kopf = [f"Kennung: `{k}`",
            f"Gesetz: [{esc(G.get('abk') or G['id'])}]({rel(k, G['id'])}) – {esc(G.get('titel') or '')}",
            f"Status: {N.get('status', 'geltend')}"]
    gl = gliederung.get(N.get('gliederung'))
    if gl:
        kopf.append(f"Gliederung: {esc(gl)}")
    if G.get('stand'):
        kopf.append(f"Stand: {esc(G['stand'])}")
    if G.get('quelle'):
        kopf.append(f"Quelle: <{G['quelle']}>")
    zeilen += ['  \n'.join(kopf), '']
    nach_absatz = collections.defaultdict(list)
    for v in N.get('verweise', []):
        nach_absatz[v.get('absatz')].append(v)
    gesehen = set()
    for A in N.get('absaetze', []):
        vs = nach_absatz.get(A.get('nr'), []) if A.get('nr') not in gesehen else []
        gesehen.add(A.get('nr'))
        zeilen += [absatz_md(k, A, vs, seiten), '']
    if N.get('fussnote'):
        zeilen += ['## Fußnote', '', esc(N['fussnote']).replace('\n', '  \n'), '']
    bs = befunde.get(k, [])
    if bs:
        zeilen += ['## Befunde', '']
        for b in sorted(bs, key=lambda b: (b.get('code', ''), b.get('id', ''))):
            ziel = b.get('ziel')
            ziel_t = f" → [`{ziel}`]({rel(k, ziel)})" if ziel and ziel in seiten else (f" → `{ziel}`" if ziel else '')
            abs_t = f" Abs. {b['absatz']}" if b.get('absatz') else ''
            zeile = f"- **{b.get('code', '')}** ({b.get('stufe', 'kandidat')}){abs_t}{ziel_t}: „{esc(str(b.get('zitat') or ''))}“"
            if b.get('notiz'):
                zeile += f" – {esc(str(b['notiz']))}"
            zeilen.append(zeile)
        zeilen.append('')
    return '\n'.join(zeilen)


def gesetz_md(G, befunde):
    k = G['id']
    zeilen = [f"# {esc(G.get('titel') or k)}", '']
    kopf = [f"Kennung: `{k}`"]
    for feld, name in (('abk', 'Abkürzung'), ('ausfertigung', 'Ausfertigung'), ('stand', 'Stand')):
        if G.get(feld):
            kopf.append(f"{name}: {esc(str(G[feld]))}")
    if G.get('quelle'):
        kopf.append(f"Quelle: <{G['quelle']}>")
    zeilen += ['  \n'.join(kopf), '']
    zaehl = collections.Counter(b.get('code', '') for N in G['normen'] for b in befunde.get(N['id'], []))
    if zaehl:
        zeilen += ['Befunde: ' + ', '.join(f'{c} {n}' for c, n in sorted(zaehl.items())), '']
    gl = {g['id']: g for g in G.get('gliederung', [])}
    gezeigt = set()
    for N in G['normen']:
        g = N.get('gliederung')
        if g and g not in gezeigt:
            # Überschriften der Gliederung, sobald die erste Norm darin vorkommt (übergeordnete zuerst)
            kette, x = [], g
            while x and x in gl and x not in gezeigt:
                kette.append(x)
                x = next((p for p in gl if x.startswith(p) and p != x and len(p) == len(x) - 3), None)
            for x in reversed(kette):
                e = gl[x]
                ebene = min(6, 1 + (e.get('ebene') or 1))
                zeilen += ['', '#' * ebene + f" {esc(e.get('bez') or '')} {esc(e.get('titel') or '')}".rstrip(), '']
                gezeigt.add(x)
        titel = f" {esc(N['titel'])}" if N.get('titel') else ''
        weg = ' *(weggefallen)*' if N.get('status') == 'weggefallen' and 'weggefallen' not in (N.get('titel') or '') else ''
        n = len(befunde.get(N['id'], []))
        mark = f' – {n} Befund{"e" if n > 1 else ""}' if n else ''
        zeilen.append(f"- [{esc(N['bez'])}]({rel(k, N['id'])}){titel}{weg}{mark}")
    zeilen.append('')
    return '\n'.join(zeilen)


def schreibe(pfad, text):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w', encoding='utf-8') as f:
        f.write(text)


def schreibe_md():
    gesetze = lade_gesetze()
    befunde = lade_befunde()
    seiten = {G['id'] for G in gesetze} | {N['id'] for G in gesetze for N in G['normen']}
    n = 0
    nach_ebene = collections.defaultdict(list)
    for G in gesetze:
        gliederung = {g['id']: f"{g.get('bez') or ''} {g.get('titel') or ''}".strip() for g in G.get('gliederung', [])}
        for N in G['normen']:
            schreibe(os.path.join(MD, N['id'] + '.md'), norm_md(G, N, seiten, befunde, gliederung))
            n += 1
        schreibe(os.path.join(MD, G['id'] + '.md'), gesetz_md(G, befunde))
        nach_ebene[G['id'].split('/')[0]].append(G)
    for e, gs in nach_ebene.items():
        zeilen = [f'# Gesetze ({e})', '']
        for G in sorted(gs, key=lambda G: (G.get('abk') or G['id']).lower()):
            zeilen.append(f"- [{esc(G.get('abk') or G['id'])}]({e}/{G['id'].split('/', 1)[1]}.md) – {esc(G.get('titel') or '')}")
        schreibe(os.path.join(MD, e + '.md'), '\n'.join(zeilen) + '\n')
    print(f'{n} Normseiten, {len(gesetze)} Gesetzesseiten in {MD}')
