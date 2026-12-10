#!/usr/bin/env python3
"""Zweite, unabhängige Lesung durch eine andere Modellfamilie und Vergleich mit der ersten.

Zieht zufällig Portionen (fester Seed), lässt sie mit demselben Auftrag von Gemini lesen (über `agy`, Abo) und
vergleicht Zeile für Zeile mit der ersten Lesung aus cache/. Der zweite Leser sieht die erste Lesung nicht.

Aufruf: python3 gegenlesen.py [--portionen 14] [--modell gemini-4-neon-high] gesetz …
Ergebnis: gegenlesen/<modell>/<nr>.json, gegenlesen/vergleich.tsv, gegenlesen/zusammenfassung.json
"""
import argparse
import difflib
import json
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import lesen

HIER = Path(__file__).resolve().parent
ZIEL = HIER / "gegenlesen"
SEED = 20261210


def lies_fremd(text, gesetz, modell, ablage, auftrag=None):
    if ablage.exists():
        return json.loads(ablage.read_text(encoding="utf-8"))
    felder = ", ".join(lesen.SCHEMA["properties"]["pflichten"]["items"]["required"])
    prompt = ((auftrag or lesen.AUFTRAG) + "\n\nAusgabeform: ein JSON-Objekt {\"pflichten\": [ … ]}, jede Zeile mit den Feldern "
              + felder + ". Kein Text davor oder danach.\n\n---\n\n"
              + f"Gesetz: {gesetz.get('titel')} ({gesetz.get('abk')})\n\n{text}")
    fehler = ""
    for _ in range(2):
        try:
            lauf = subprocess.run(["agy", "--model", modell, "--output-format", "text", "-p", prompt],
                                  capture_output=True, text=True, timeout=600)
            roh = lauf.stdout
            daten = json.loads(roh[roh.index("{"): roh.rindex("}") + 1])
            ablage.parent.mkdir(parents=True, exist_ok=True)
            ablage.write_text(json.dumps(daten, ensure_ascii=False), encoding="utf-8")
            return daten
        except Exception as e:
            fehler = f"{type(e).__name__}: {str(e)[:200]} | {lauf.stderr[:200] if 'lauf' in dir() else ''}"
    return {"pflichten": [], "fehler": fehler}


def gleich(a, b):
    """Zwei Zeilen meinen dieselbe Stelle: gleiche Norm und ein gemeinsames Zitatstück von mindestens 25 Zeichen."""
    if a.get("ort") != b.get("ort"):
        return False
    x, y = lesen.glatt(a.get("zitat", "")), lesen.glatt(b.get("zitat", ""))
    if not x or not y:
        return False
    m = difflib.SequenceMatcher(None, x, y, autojunk=False).find_longest_match(0, len(x), 0, len(y))
    return m.size >= min(25, len(x), len(y))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("gesetze", nargs="+")
    p.add_argument("--portionen", type=int, default=14)
    p.add_argument("--modell", default="gemini-4-neon-high")
    a = p.parse_args()
    alle = []
    geladen = {}
    for gid in a.gesetze:
        g = geladen[gid] = lesen.lade(gid)
        alle += [(gid, nr, text) for nr, text in enumerate(lesen.portionen(g))]
    probe = random.Random(SEED).sample(alle, a.portionen)

    def eine(eintrag):
        gid, nr, text = eintrag
        g = geladen[gid]
        erste, _ = lesen.lies_portion(text, g, "sonnet")
        zweite = lies_fremd(text, g, a.modell, ZIEL / a.modell / f"{gid.replace('/', '__')}__{nr}.json")
        return gid, nr, text, erste, zweite

    with ThreadPoolExecutor(max_workers=4) as pool:
        ergebnisse = list(pool.map(eine, probe))

    zeilen = ["portion\tort\tabsatz\tstatus\tart_erste\tart_zweite\twer_erste\twer_zweite\tform_erste\tform_zweite\twas\tzitat"]
    summe = {"portionen": len(probe), "woerter": 0, "beide": 0, "nur_erste": 0, "nur_zweite": 0, "art_gleich": 0,
             "wer_gleich": 0, "form_gleich": 0, "zweite_zitat_falsch": 0, "fehler": []}
    for gid, nr, text, erste, zweite in ergebnisse:
        summe["woerter"] += len(text.split())
        if zweite.get("fehler"):
            summe["fehler"].append(f"{gid} {nr}: {zweite['fehler']}")
            continue
        g = geladen[gid]
        e = [x for x in erste["pflichten"] if lesen.pruefe(x, g)]
        z = []
        for x in zweite.get("pflichten", []):
            if isinstance(x, dict) and lesen.pruefe(x, g):
                z.append(x)
            else:
                summe["zweite_zitat_falsch"] += 1
        frei = list(z)
        for x in e:
            partner = next((y for y in frei if gleich(x, y)), None)
            if partner is None:
                summe["nur_erste"] += 1
                zeilen.append("\t".join([f"{gid}#{nr}", x["ort"], x["absatz"], "nur_erste", x["art"], "", x["wer"], "",
                                         ",".join(x["form"]), "", x["was"], x["zitat"]]))
                continue
            frei.remove(partner)
            summe["beide"] += 1
            summe["art_gleich"] += x["art"] == partner.get("art")
            summe["wer_gleich"] += x["wer"] == partner.get("wer")
            summe["form_gleich"] += sorted(x["form"]) == sorted(partner.get("form") or [])
            zeilen.append("\t".join([f"{gid}#{nr}", x["ort"], x["absatz"], "beide", x["art"], str(partner.get("art")), x["wer"],
                                     str(partner.get("wer")), ",".join(x["form"]), ",".join(partner.get("form") or []),
                                     x["was"], x["zitat"]]))
        for y in frei:
            summe["nur_zweite"] += 1
            zeilen.append("\t".join([f"{gid}#{nr}", y["ort"], y.get("absatz", ""), "nur_zweite", "", str(y.get("art")), "",
                                     str(y.get("wer")), "", ",".join(y.get("form") or []), str(y.get("was")), y["zitat"]]))
    ZIEL.mkdir(exist_ok=True)
    (ZIEL / "vergleich.tsv").write_text("\n".join(zeilen) + "\n", encoding="utf-8")
    summe["modell_zweite"] = a.modell
    summe["seed"] = SEED
    (ZIEL / "zusammenfassung.json").write_text(json.dumps(summe, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(summe, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    sys.exit(main())
