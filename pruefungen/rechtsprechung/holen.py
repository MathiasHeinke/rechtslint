#!/usr/bin/env python3
"""Entscheidungen zu einem Gesetz aus dem Rechtsinformationsportal des Bundes holen.

Quelle: testphase.rechtsinformationen.bund.de (NeuRIS, Testphase), Suche über
/v1/rechtsprechung, je Treffer die Entscheidung als XML (LegalDocML).
Ablage: daten/cache/rechtsprechung/<Dokumentnummer>.xml und
daten/cache/rechtsprechung/<gesetz>-liste.json. `daten/` liegt außerhalb von Git.

Aufruf: python3 pruefungen/rechtsprechung/holen.py burlg BUrlG Bundesurlaubsgesetz
Nur Standardbibliothek. Ein Abruf nach dem anderen, mit Pause.
"""
import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASIS = "https://testphase.rechtsinformationen.bund.de"
WURZEL = Path(__file__).resolve().parents[2]
ABLAGE = WURZEL / "daten" / "cache" / "rechtsprechung"
PAUSE = 0.2


def hole(pfad, versuche=4):
    for n in range(versuche):
        try:
            anfrage = urllib.request.Request(BASIS + pfad, headers={"User-Agent": "rechtslint/0.1"})
            with urllib.request.urlopen(anfrage, timeout=40) as antwort:
                return antwort.read()
        except Exception as fehler:  # Netzfehler: warten, neu versuchen
            if n == versuche - 1:
                raise
            print(f"  erneut ({fehler})", file=sys.stderr)
            time.sleep(2 + 3 * n)


def suche(begriff):
    treffer, seite = [], 0
    while True:
        frage = urllib.parse.urlencode({"searchTerm": begriff, "size": 100, "pageIndex": seite})
        daten = json.loads(hole("/v1/rechtsprechung?" + frage))
        for eintrag in daten.get("member", []):
            treffer.append(eintrag.get("item", eintrag))
        if not (daten.get("view") or {}).get("next"):
            return treffer, daten.get("totalItems")
        seite += 1
        time.sleep(PAUSE)


def main():
    gesetz, begriffe = sys.argv[1], sys.argv[2:]
    ABLAGE.mkdir(parents=True, exist_ok=True)
    liste = {}
    for begriff in begriffe:
        treffer, gesamt = suche(begriff)
        print(f"{begriff}: {len(treffer)} geholt, {gesamt} gemeldet")
        for t in treffer:
            eintrag = liste.setdefault(t["documentNumber"], {
                "nummer": t["documentNumber"], "ecli": t.get("ecli"), "gericht": t.get("courtName"),
                "spruchkoerper": t.get("judicialBody"), "datum": t.get("decisionDate"),
                "aktenzeichen": t.get("fileNumbers") or [], "art": t.get("documentType"),
                "titelzeile": t.get("titleLine"), "begriffe": []})
            eintrag["begriffe"].append(begriff)
    neu = 0
    for nummer in sorted(liste):
        ziel = ABLAGE / f"{nummer}.xml"
        if ziel.exists() and ziel.stat().st_size > 500:
            continue
        ziel.write_bytes(hole(f"/v1/rechtsprechung/{nummer}.xml"))
        neu += 1
        time.sleep(PAUSE)
    (ABLAGE / f"{gesetz}-liste.json").write_text(
        json.dumps({"quelle": BASIS, "geholt": time.strftime("%Y-%m-%dT%H:%M:%S"), "begriffe": begriffe,
                    "entscheidungen": [liste[n] for n in sorted(liste)]}, ensure_ascii=False, indent=1))
    print(f"{len(liste)} Entscheidungen, {neu} neu geladen, Ablage {ABLAGE}")


if __name__ == "__main__":
    main()
