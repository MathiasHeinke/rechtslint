"""Stichprobe für Q01 und Q02: 50 zufällige Kandidaten mit festem Seed.

  python3 pruefungen/groessen/stichprobe.py lesen Q01 runde1   → Lesebogen (stdout)
  python3 pruefungen/groessen/stichprobe.py schreiben Q01 runde1
      liest Urteile aus pruefungen/groessen/urteile/Q01-runde1.tsv (id, urteil, notiz)
      und schreibt befunde/stichproben/Q01-runde1.tsv in den Spalten von V01.tsv.
"""

import csv
import json
import os
import random
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))
SEED = 20261210
N = 50
SPALTEN = ["schluessel", "id", "ort", "ziel", "ziel_absatz", "zitat", "beleg", "zitat_amtlich", "ziel_amtlich",
           "urteil", "notiz"]


def ziehen(code):
    befunde = [json.loads(z) for z in open(os.path.join(WURZEL, "befunde", code + ".jsonl"))]
    rng = random.Random(SEED)
    return rng.sample(befunde, min(N, len(befunde)))


def absatztext(ort, absatz):
    gesetz = ort.split("/")[1]
    G = json.load(open(os.path.join(WURZEL, "daten", "bund", gesetz + ".json")))
    for n in G["normen"]:
        if n["id"] == ort:
            for a in n["absaetze"]:
                if a.get("nr") == absatz:
                    return a["text"]
    return ""


def lesen(code):
    sys.path.insert(0, HIER)
    from groessen import normalisieren
    for b in ziehen(code):
        text = normalisieren(absatztext(b["ort"], b["absatz"]))
        kern = b["groessen"][0]["roh"]
        i = text.find(kern)
        ausschnitt = text[max(0, i - 250):i + 350] if i >= 0 else text[:1000]
        print("=" * 100)
        print(b["id"], b.get("regel", ""), b["ort"], "Abs.", b["absatz"], b["beleg"])
        print("GRÖSSEN:", [(g["roh"], g["zeichen"], g.get("bezug", "")) for g in b["groessen"]][:8], "paare", b.get("paare", ""))
        print("TEXT:", " ".join(ausschnitt.replace("\n", " / ").split()))
        if "gegenstelle" in b:
            gs = b["gegenstelle"]
            t2 = normalisieren(absatztext(gs["ort"], gs["absatz"]))
            k2 = b["groessen"][1]["roh"]
            j = t2.find(k2)
            print("GEGENSTELLE:", gs["ort"], "Abs.", gs["absatz"], b.get("anzahl"))
            print("TEXT2:", " ".join(t2[max(0, j - 400):j + 300].replace("\n", " / ").split()))


def schreiben(code, runde):
    urteile = {}
    with open(os.path.join(HIER, "urteile", f"{code}-{runde}.tsv")) as f:
        for zeile in csv.reader(f, delimiter="\t"):
            if zeile and not zeile[0].startswith("#") and zeile[0] != "id":
                urteile[zeile[0]] = (zeile[1], zeile[2] if len(zeile) > 2 else "")
    ziel = os.path.join(WURZEL, "befunde", "stichproben", f"{code}-{runde}.tsv")
    zaehl = {}
    with open(ziel, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(SPALTEN)
        for b in ziehen(code):
            u, notiz = urteile.get(b["id"], ("", ""))
            zaehl[u] = zaehl.get(u, 0) + 1
            gs = b.get("gegenstelle", {})
            w.writerow([b["schluessel"], b["id"], b["ort"], gs.get("ort", ""), gs.get("absatz", "") or "",
                        b["zitat"], b["beleg"], "nein", "", u, notiz])
    print(ziel, zaehl)


if __name__ == "__main__":
    was, code = sys.argv[1], sys.argv[2]
    if was == "lesen":
        lesen(code)
    else:
        schreiben(code, sys.argv[3])
