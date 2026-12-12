"""Baut das Material, an dem ein fremder Leser die Themen eines Laufs gegenliest.

Aufruf: python3 gegenlesematerial.py <gesetz> <abkürzung> <lauf> <zielordner>
Beispiel: python3 gegenlesematerial.py burlg BUrlG lauf-2 /tmp/gegenlesen

Schreibt nach <zielordner>/material/:
  gesetz.md          geltender Wortlaut
  bestand.tsv        alle Entscheidungen des Bestands (Kennung, Gericht, Datum, Aktenzeichen, Paragrafen)
  volltext/E###.md   jede Entscheidung des Bestands mit Leitsatz und Randnummern
  themen/T##.md      je Themennummer die Fassung des Laufs (geteilte Themen in einer Datei)
Der Zielordner liegt außerhalb von Git; alles darin ist aus Cache und Lauf neu baubar.
"""
import csv
import json
import re
import sys
from pathlib import Path

import zuordnen as z


def main():
    gesetz, abk, lauf, ziel = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4]) / "material"
    ordner = z.WURZEL / "pruefungen" / "rechtsprechung" / gesetz
    themen = json.loads((ordner / lauf / "themen.json").read_text())
    ent = list(csv.DictReader((ordner / "entscheidungen.tsv").open(), delimiter="\t"))
    recht = json.loads((z.WURZEL / "daten" / "bund" / f"{gesetz}.json").read_text())
    (ziel / "volltext").mkdir(parents=True, exist_ok=True)
    (ziel / "themen").mkdir(exist_ok=True)

    zl = [f"# {abk}, geltender Wortlaut", ""]
    for n in recht["normen"]:
        zl.append(f"## {n['bez']} {n.get('titel') or ''}".rstrip())
        zl += [(f"({a['nr']}) " if a.get("nr") else "") + a["text"] for a in n["absaetze"]]
        zl.append("")
    (ziel / "gesetz.md").write_text("\n".join(zl))

    with (ziel / "bestand.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["kennung", "gericht", "spruchkoerper", "datum", "aktenzeichen", "art", f"paragrafen_{abk}"])
        for r in ent:
            w.writerow([r[s] for s in ("kennung", "gericht", "spruchkoerper", "datum", "aktenzeichen", "art", "paragrafen")])

    for r in ent:
        _, abschnitte, rns, _ = z.lies(z.ABLAGE / f"{r['dokumentnummer']}.xml", abk)
        zl = [f"# {r['kennung']} · {r['gericht']} {r['spruchkoerper']}, {r['art']} vom {r['datum']}, {r['aktenzeichen']}", ""]
        for name, saetze in abschnitte.items():
            zl.append(f"## {name}")
            zl += saetze
            zl.append("")
        abschnitt = None
        for nr, (name, text) in rns.items():
            if name != abschnitt:
                zl += ["", f"## {name}"]
                abschnitt = name
            zl.append(f"Rn. {nr}: {text}")
        (ziel / "volltext" / f"{r['kennung']}.md").write_text("\n".join(zl) + "\n")

    def saetze(titel, liste):
        aus = [f"### {titel}"]
        if not liste:
            return aus + ["(leer)", ""]
        for i, s in enumerate(liste, 1):
            aus.append(f"{i}. {s['satz']}")
            aus.append(f"   Beleg: {s['kennung']} Rn. {s['rn']}: „{s['zitat']}“")
        return aus + [""]

    gruppen = {}
    for t in themen:
        gruppen.setdefault(re.match(r"T\d+", t["nr"]).group(0), []).append(t)
    for basis, teile in gruppen.items():
        zl = []
        for t in teile:
            zl += [f"# {t['nr']} · {t['paragraf']} · {t['thema']}", "",
                   f"Frage: {t['frage']}",
                   f"Stelle im Gesetz: „{t['wortlaut_zitat']}“",
                   f"Fund am Gesetz: {'ja' if t['fund'] else 'nein'}",
                   f"Rechtsgrundlage: {t['rechtsgrundlage']}",
                   f"Klasse: {t['klasse'] or '(keine)'} · Gewicht: {t['gewicht'] or '(keines)'}",
                   f"Stand vom: {t['stand_datum']}", ""]
            zl += saetze("Stand", t["stand"]) + saetze("Grenzen", t["grenzen"]) + saetze("Verlauf", t["verlauf"])
            offen = t.get("offen")
            zl += ["### Offen", "\n".join(offen) if isinstance(offen, list) else (offen or "(leer)"), ""]
        (ziel / "themen" / f"{basis}.md").write_text("\n".join(zl))
    print(f"{len(ent)} Volltexte, {len(gruppen)} Themendateien ({len(themen)} Themen) in {ziel}")


if __name__ == "__main__":
    main()
