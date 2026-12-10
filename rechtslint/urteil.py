"""Urteile in eine Stichprobe eintragen: python3 -m rechtslint.urteil <code> <id|schluessel>=<urteil>[:notiz] ..."""
import csv
import os
import sys

from .befunde import BEFUNDE
from .stichprobe import FELDER


def eintragen(code, urteile):
    p = os.path.join(BEFUNDE, 'stichproben', code + '.tsv')
    with open(p, encoding='utf-8') as f:
        rows = list(csv.DictReader(f, delimiter='\t'))
    n = 0
    for r in rows:
        for k, (u, notiz) in urteile.items():
            if k in (r['id'], r['schluessel']):
                r['urteil'] = u
                if notiz:
                    r['notiz'] = notiz
                n += 1
    with open(p, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FELDER, delimiter='\t')
        w.writeheader()
        w.writerows(rows)
    return n


if __name__ == '__main__':
    code = sys.argv[1]
    u = {}
    for a in sys.argv[2:]:
        k, rest = a.split('=', 1)
        urteil, _, notiz = rest.partition(':')
        u[k] = (urteil, notiz)
    print(eintragen(code, u), 'eingetragen')
