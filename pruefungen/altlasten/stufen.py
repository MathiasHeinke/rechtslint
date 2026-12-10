"""Setzt in den eigenen Befunddateien stufe=gelesen für Kandidaten, die in einer Stichprobe als echt gelesen wurden.

Abgleich über Ort und Zitat (mit der Markierung »…«), bei A01 und A02 über den Ort allein, weil dort je Norm
bzw. je Gesetz ein Befund steht. A04 bleibt kandidat: gelesen wurden Einzelwörter, nicht die Zählung je Gesetz.
Nie „bestaetigt“: das verlangt eine zweite Lesung.
"""
import csv
import os
import re

from quelle import BEFUNDE, lies_jsonl, schreibe_jsonl

ORDNER = os.path.join(BEFUNDE, 'stichproben')
NUR_ORT = {'A01', 'A02'}


def norm(z):
    return re.sub(r'\s+', ' ', z).strip()[:300]   # Markierung »…« bleibt: sie unterscheidet zwei Zitate im selben Ausschnitt


def main():
    echt = {}
    for f in sorted(os.listdir(ORDNER)):
        code = f[:3]
        if code not in ('A01', 'A02', 'A03', 'V03', 'V04') or not f.endswith('.tsv'):
            continue
        for r in csv.DictReader(open(os.path.join(ORDNER, f)), delimiter='\t'):
            if r.get('urteil') == 'echt':
                echt.setdefault(code, set()).add((r['ort'], r['klasse']) if code in NUR_ORT else (r['ort'], norm(r['zitat'])))
    for code in ('V03', 'V04', 'A01', 'A02', 'A03', 'A04'):   # jede Datei neu schreiben: ergänzt pruefstufe und herkunft
        keys = echt.get(code, set())
        pfad = os.path.join(BEFUNDE, f'{code}.jsonl')
        zeilen = lies_jsonl(pfad)
        n = 0
        for z in zeilen:
            k = (z['ort'], z.get('klasse', z.get('art'))) if code in NUR_ORT else (z['ort'], norm(z['zitat']))
            if k in keys:
                z['stufe'] = 'gelesen'
                n += 1
        schreibe_jsonl(pfad, zeilen)
        print(code, 'gelesen', n, 'Befunde aus', len(keys), 'echten Lesungen')


if __name__ == '__main__':
    main()
