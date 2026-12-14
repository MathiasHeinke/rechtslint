"""Baut je Thema einen Prüfzettel für den zweiten Durchgang am ganzen Bestand.

Aufruf: python3 pruefzettel.py <gesetz> <abkürzung> <lauf> <zielordner>
Beispiel: python3 pruefzettel.py burlg BUrlG lauf-2 /tmp/gegenlesen

Setzt voraus, dass gegenlesematerial.py denselben Zielordner schon gefüllt hat
(material/gesetz.md, bestand.tsv, volltext/, themen/). Schreibt material/zettel/T##.md:
  1. Entscheidungen des Bestands zur selben Gesetzesstelle, die die Fassung nicht zitiert,
     jüngste zuerst, mit Leitsatz und den Randnummern, die die Stelle nennen
  1b. jüngere Entscheidungen, die eine zitierte Entscheidung beim Aktenzeichen nennen
  2. Wenden: Randnummern mit einer Aufgabe-Formel aus Entscheidungen, die die Fassung
     zitiert oder die zur Stelle ergangen sind, die den Paragrafen nennen oder eine
     Entscheidung des Themas beim Aktenzeichen nennen
  3. Nachbarthemen desselben Paragrafen mit ihren Sätzen
Der Zettel sagt dem Leser, wo er nachlesen muss; gelesen wird im Volltext.
"""
import csv
import json
import re
import sys
from pathlib import Path

import zuordnen as z
from akten import AUFGABE, GRUENDE, kurz

NICHT_ZITIERT = 40   # so viele Entscheidungen zur Stelle je Zettel
WENDEN = 40
BEZUG = 15        # so viele jüngere Bezugnahmen je Zettel


def main():
    gesetz, abk, lauf, ziel = sys.argv[1], sys.argv[2], sys.argv[3], Path(sys.argv[4]) / "material" / "zettel"
    ordner = z.WURZEL / "pruefungen" / "rechtsprechung" / gesetz
    themen = json.loads((ordner / lauf / "themen.json").read_text())
    ent = {r["kennung"]: r for r in csv.DictReader((ordner / "entscheidungen.tsv").open(), delimiter="\t")}
    texte = {}
    for k, r in ent.items():
        _, abschnitte, rns, _ = z.lies(z.ABLAGE / f"{r['dokumentnummer']}.xml", abk)
        texte[k] = (abschnitte, [(nr, text) for nr, (name, text) in rns.items() if name in GRUENDE])
    nach_datum = sorted(ent, key=lambda k: ent[k]["datum"], reverse=True)
    ziel.mkdir(parents=True, exist_ok=True)

    def kopf(k):
        r = ent[k]
        return f"{k} · {r['gericht']} {r['spruchkoerper']}, {r['datum']}, {r['aktenzeichen']}"

    def muster(paragraf):
        m = re.match(r"§\s*(\d+[a-z]?)(?:\s*Abs\.\s*(\d+))?", paragraf)
        para, absatz = m.group(1), m.group(2)
        weit = re.compile(rf"§§?[^.;§]{{0,30}}?(?<![\d])\b{para}\b(?!\d)[^.;§]{{0,80}}?{re.escape(abk)}")
        eng = re.compile(rf"(?<![\d])\b{para}\s*Abs\.\s*{absatz}\b[^.;§]{{0,80}}?{re.escape(abk)}") if absatz else weit
        return para, weit, eng

    gruppen = {}
    for t in themen:
        gruppen.setdefault(re.match(r"T\d+", t["nr"]).group(0), []).append(t)
    for basis, teile in gruppen.items():
        para, weit, eng = muster(teile[0]["paragraf"])
        zitiert = {s["kennung"] for t in teile for f in ("stand", "grenzen", "verlauf") for s in t[f]}
        zl = [f"# Prüfzettel {basis} · {teile[0]['paragraf']}", "",
              f"Die Fassung des vorigen Laufs steht in material/themen/{basis}.md.",
              f"Sie zitiert: {', '.join(sorted(zitiert, key=lambda k: ent[k]['datum']))}", "",
              f"## 1. Entscheidungen zu {teile[0]['paragraf']}, die die Fassung nicht zitiert (jüngste zuerst)"]
        zahl, zur_stelle = 0, set()
        for k in nach_datum:
            if k in zitiert:
                continue
            treffer = [nr for nr, text in texte[k][1] if eng.search(text)]
            if not treffer:
                continue
            zahl += 1
            zur_stelle.add(k)
            zl.append(f"- {kopf(k)} · nennt die Stelle in Rn. {', '.join(treffer[:10])}")
            for satz in texte[k][0].get("Leitsatz", [])[:3]:
                zl.append(f"  Leitsatz: {kurz(satz, 600)}")
            if zahl == NICHT_ZITIERT:
                zl.append("  (Liste gekürzt; ältere über material/bestand.tsv)")
                break
        if not zahl:
            zl.append("(keine)")

        eigene_az = {re.sub(r"\s*\([A-Z]\)$", "", ent[k]["aktenzeichen"]): k for k in zitiert}
        nennung = {q: re.compile(r"(?<!\d)" + re.escape(a) + r"(?!\d)") for a, q in eigene_az.items()}
        zl += ["", "## 1b. Jüngere Entscheidungen, die eine zitierte Entscheidung beim Aktenzeichen nennen"]
        zahl = 0
        for k in nach_datum:
            if k in zitiert or k in zur_stelle:
                continue
            nennt = sorted(q for q, m in nennung.items() if ent[q]["datum"] < ent[k]["datum"]
                           and any(m.search(text) for _, text in texte[k][1]))
            if not nennt:
                continue
            zahl += 1
            zl.append(f"- {kopf(k)} · nennt {', '.join(nennt)}")
            for satz in texte[k][0].get("Leitsatz", [])[:1]:
                zl.append(f"  Leitsatz: {kurz(satz, 400)}")
            if zahl == BEZUG:
                break
        if not zahl:
            zl.append("(keine)")

        zl += ["", "## 2. Wenden: Randnummern, in denen ein Gericht eine frühere Linie aufgibt"]
        zahl = 0
        for k in nach_datum:
            for nr, text in texte[k][1]:
                if not AUFGABE.search(text):
                    continue
                if k in zitiert or k in zur_stelle or weit.search(text) \
                        or any(a in text and q != k for a, q in eigene_az.items()):
                    zahl += 1
                    zl.append(f"- {kopf(k)} Rn. {nr}: {kurz(text, 1800)}")
            if zahl >= WENDEN:
                zl.append("  (Liste gekürzt)")
                break
        if not zahl:
            zl.append("(keine)")

        zl += ["", f"## 3. Nachbarthemen zu § {para} (zum Abgleich; ihre Belege stehen in material/themen/)"]
        for t in themen:
            if t in teile or muster(t["paragraf"])[0] != para:
                continue
            zl.append(f"### {t['nr']} · {t['paragraf']} · {t['thema']} (Fund: {'ja' if t['fund'] else 'nein'})")
            zl.append(f"Frage: {t['frage']}")
            for feld in ("stand", "grenzen"):
                zl += [f"- {feld}: {s['satz']} [{s['kennung']} Rn. {s['rn']}]" for s in t[feld]]
        (ziel / f"{basis}.md").write_text("\n".join(zl) + "\n")
    groessen = sorted((p.stat().st_size, p.name) for p in ziel.glob("T*.md"))
    print(f"{len(groessen)} Zettel, kleinster {groessen[0]}, größter {groessen[-1]}")


if __name__ == "__main__":
    main()
