"""Stellen: fester Schlüssel je Absatz, Nummer und Buchstabe einer Norm (Datenvertrag in PLAN.md).

Absatz mit Nummer: abs<nr> (abs1, abs2a); Absatz ohne Nummer: t<laufende Nummer> (t1).
Nummer und Buchstabe einer Aufzählung im Absatz: abs1-nr2, abs1-nr2-a. Sätze trägt der Datenvertrag nicht.
Adresse einer Stelle: <kennung>/<schluessel>, etwa bund/bgb/823/abs1. Genutzt von bau.py und mcp/server.py.
"""
import re

def verweis_absaetze(n):
    """Verweis-Index -> Absatz-Index. Mehrere Absätze ohne Nummer: der, dessen Text an der Stelle zum Rohtext passt."""
    aus = {}
    abs_ = n['absaetze']
    for vi, v in enumerate(n.get('verweise', [])):
        if v.get('i') is not None:
            aus[vi] = v['i']
            continue
        nr = v.get('absatz') or None
        kand = [i for i, a in enumerate(abs_) if (a.get('nr') or None) == nr]
        if len(kand) == 1:
            aus[vi] = kand[0]
            continue
        for i in kand:
            seg = abs_[i]['text'][v['von']:v['bis']]
            if seg and seg.strip() and seg in (v.get('roh') or ''):
                aus[vi] = i
                break
    return aus


NUMMER = re.compile(r'^(\d+[a-z]?)\.(?:\s|$)')
BUCHST = re.compile(r'^([a-z]{1,2})\)(?:\s|$)')


def absatz_schluessel(ab, ai):
    nr = ab.get('nr')
    if not nr:
        m = MARKE_L.match(ab['text'])
        nr = m.group(1) if m else None
    return f'abs{nr}' if nr else f't{ai + 1}'


def nummern_schluessel(key, text):
    """Zeilenindex -> Schlüssel für Aufzählungszeilen eines Absatzes"""
    aus, nr = {}, None
    for zi, z in enumerate(text.split('\n')):
        z = z.strip()
        m = NUMMER.match(z)
        if m:
            nr = m.group(1)
            aus[zi] = f'{key}-nr{nr}'
            continue
        m = BUCHST.match(z)
        if m and nr:
            aus[zi] = f'{key}-nr{nr}-{m.group(1)}'
    return aus


def stellen_von(n):
    if '_stellen' not in n:
        n['_stellen'] = [absatz_schluessel(ab, ai) for ai, ab in enumerate(n['absaetze'])]
    return n['_stellen']


def stelle_fuer_absatz(n, nr):
    """Absatzangabe eines Befunds oder Verweises -> Schlüssel; ohne Angabe bei nur einem Absatz dieser."""
    st = stellen_von(n)
    if nr:
        k = f'abs{nr}'
        return k if k in st else None
    return st[0] if len(st) == 1 else None


MARKE_L = re.compile(r'^\((\d+[a-z]?)\)\s*')
