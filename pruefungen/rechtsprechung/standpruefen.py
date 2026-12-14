#!/usr/bin/env python3
"""Prüft die am Volltext gebauten Themen (auftrag-stand.md) und führt sie zusammen.

Aufruf: standpruefen.py <gesetz> <Abkürzung> <lauf>   (liest <gesetz>/<lauf>/T*.json)

Je Beleg: Steht das Zitat zeichengenau in der genannten Randnummer der genannten
Entscheidung, und beginnt und endet es an einer Satzgrenze? Schreibt belegpruefung.tsv
und themen.json (alle Themen mit dem Prüfergebnis je Satz).
"""
import csv
import json
import re
import sys

import zuordnen as z
from pruefen import norm

ZAEHLER = re.compile(r"^(?:\(?[a-zA-Z0-9]{1,4}\)|[IVX0-9]{1,4}\.)(?:\s*\(?[a-zA-Z0-9]{1,4}\))?\s*$")


def ganzer_satz(stelle, zitat):
    """Beginnt das Zitat an einem Satzanfang und endet es an einem Satzende?"""
    ort = stelle.find(zitat)
    davor, danach = stelle[:ort].rstrip(), stelle[ort + len(zitat):].lstrip()
    anfang = not davor or davor[-1] in '.:!?"' or bool(ZAEHLER.match(davor))
    ende = not danach or zitat[-1] in '.!?")' or danach[0] in ".;:("
    return anfang, ende


def main():
    gesetz, abk, lauf = sys.argv[1], sys.argv[2], sys.argv[3]
    ordner = z.WURZEL / "pruefungen" / "rechtsprechung" / gesetz
    ent = {r["kennung"]: r for r in csv.DictReader((ordner / "entscheidungen.tsv").open(), delimiter="\t")}
    texte = {}

    def stelle(kennung, rn):
        if kennung not in ent:
            return None
        if kennung not in texte:
            texte[kennung] = z.lies(z.ABLAGE / f"{ent[kennung]['dokumentnummer']}.xml", abk)
        _, abschnitte, rns, _ = texte[kennung]
        if str(rn).strip().lower() == "leitsatz":
            return norm(" ".join(abschnitte.get("Leitsatz", [])))
        eintrag = rns.get(re.sub(r"^Rn\.\s*", "", str(rn)).strip())
        return norm(eintrag[1]) if eintrag else None

    alle, zeilen = [], []
    zahl = {"belege": 0, "wörtlich": 0, "ganzer Satz": 0, "ohne Beleg": 0}
    einzeln = sys.argv[4:]  # nur diese Dateien prüfen und nichts schreiben (Selbstprüfung eines Lesers)
    for datei in ([ordner / lauf / n for n in einzeln] or sorted((ordner / lauf).glob("T*.json"))):
        for t in json.loads(datei.read_text()):
            t["_datei"] = datei.name
            juengste = ""
            for feld in ("stand", "grenzen", "verlauf"):
                for s in t.get(feld) or []:
                    zitat = norm(s.get("zitat", ""))
                    ort = stelle(s.get("kennung"), s.get("rn", ""))
                    if not zitat:
                        urteil = "ohne Beleg"
                        zahl["ohne Beleg"] += 1
                    elif ort is None:
                        urteil = "Randnummer fehlt"
                    elif zitat not in ort and zitat[-1] == "." and zitat[:-1] + " (" in ort:
                        # Fundstellenklammer am Satzende weggelassen, Schlusspunkt gesetzt
                        urteil = "ok"
                    elif zitat not in ort:
                        urteil = "nicht wörtlich"
                    else:
                        anfang, ende = ganzer_satz(ort, zitat)
                        urteil = "ok" if anfang and ende else ("kein Satzanfang" if not anfang else "kein Satzende")
                    zahl["belege"] += 1
                    zahl["wörtlich"] += urteil in ("ok", "kein Satzanfang", "kein Satzende")
                    zahl["ganzer Satz"] += urteil == "ok"
                    s["_pruefung"] = urteil
                    if feld == "stand" and s.get("kennung") in ent:
                        juengste = max(juengste, ent[s["kennung"]]["datum"])
                    zeilen.append([t["nr"], feld, s.get("kennung", ""), s.get("rn", ""), urteil, s.get("satz", "")])
            t["_stand_juengster_beleg"] = juengste
            alle.append(t)
    if einzeln:
        print(", ".join(f"{k}: {v}" for k, v in zahl.items()))
        for zeile in zeilen:
            if zeile[4] != "ok":
                print("  ", *zeile[:5])
        return
    with (ordner / lauf / "belegpruefung.tsv").open("w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["thema", "feld", "kennung", "rn", "pruefung", "satz"])
        w.writerows(zeilen)
    (ordner / lauf / "themen.json").write_text(json.dumps(alle, ensure_ascii=False, indent=1) + "\n")
    funde = sum(1 for t in alle if t.get("fund"))
    print(f"{len(alle)} Themen, davon {funde} Funde und {len(alle) - funde} ohne Fund am Gesetz")
    print(", ".join(f"{k}: {v}" for k, v in zahl.items()))
    for zeile in zeilen:
        if zeile[4] != "ok":
            print("  ", *zeile[:5])


if __name__ == "__main__":
    main()
