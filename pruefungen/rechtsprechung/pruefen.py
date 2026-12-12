#!/usr/bin/env python3
"""Zitate eines Leselaufs maschinell gegen die Quellen prüfen.

Jede Meldung eines Lesers trägt ein Zitat des Wortlauts und je Beleg ein Zitat aus
einer Entscheidung. Geprüft wird zeichengenau nach Glättung von Leerraum und
Anführungszeichen: Steht das Zitat im Wortlaut des genannten Paragrafen, und steht
das Belegzitat im Text der genannten Entscheidung (ganze Entscheidung, nicht nur Auszug)?

Aufruf: python3 pruefungen/rechtsprechung/pruefen.py burlg BUrlG lauf-1
Ausgang: <gesetz>/<lauf>/zitatpruefung.tsv und <gesetz>/<lauf>/meldungen.jsonl
(alle Meldungen mit Prüfergebnis, eine je Zeile).
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from zuordnen import ABLAGE, WURZEL, lies  # noqa: E402


def norm(text):
    text = (text or "").replace(" ", " ").replace("­", "")
    text = re.sub(r"[„“”‚‘’»«\"']", '"', text)
    text = re.sub(r"[–—]", "-", text)
    return re.sub(r"\s+", " ", text).strip()


def main():
    gesetz, abk, lauf = sys.argv[1], sys.argv[2], sys.argv[3]
    ordner = WURZEL / "pruefungen" / "rechtsprechung" / gesetz
    schluessel = json.loads((ordner / "pakete" / "schluessel.json").read_text())
    recht = json.loads((WURZEL / "daten" / "bund" / f"{gesetz}.json").read_text())
    wortlaut = {}
    for n in recht["normen"]:
        m = re.match(r"§\s*(\d+[a-z]?)$", n["bez"])
        if m:
            wortlaut[m.group(1)] = norm(" ".join(a["text"] for a in n["absaetze"]))
    volltext = {}

    def entscheidung(kennung):
        if kennung not in volltext:
            nummer = schluessel.get(kennung)
            if not nummer:
                volltext[kennung] = None
            else:
                _, abschnitte, randnummern, _ = lies(ABLAGE / f"{nummer}.xml", abk)
                volltext[kennung] = norm(" ".join(t for ts in abschnitte.values() for t in ts) + " "
                                         + " ".join(t for _, t in randnummern.values()))
        return volltext[kennung]

    zeilen, meldungen = [], []
    for datei in sorted((ordner / lauf).glob("p*.json")):
        try:
            liste = json.loads(datei.read_text())
        except json.JSONDecodeError as fehler:
            zeilen.append((datei.name, "-", "datei", "unlesbar", str(fehler)[:80]))
            continue
        for i, m in enumerate(liste, 1):
            kennzeichen = f"{datei.stem}#{i}"
            p = re.search(r"§\s*(\d+[a-z]?)", m.get("paragraf", ""))
            quelle = wortlaut.get(p.group(1)) if p else None
            zitat = norm(m.get("wortlaut_zitat")).strip('"')
            if quelle is None:
                w = "paragraf unbekannt"
            elif not zitat:
                w = "fehlt"
            else:
                w = "ok" if zitat in quelle else "nicht im Wortlaut"
            zeilen.append((kennzeichen, m.get("paragraf", ""), "wortlaut", w, zitat[:80]))
            ergebnisse = []
            for b in m.get("belege", []):
                text = entscheidung(b.get("kennung", ""))
                z = norm(b.get("zitat")).strip('"')
                if text is None:
                    e = "kennung unbekannt"
                elif not z:
                    e = "fehlt"
                else:
                    e = "ok" if z in text else "nicht in der Entscheidung"
                ergebnisse.append(e)
                zeilen.append((kennzeichen, b.get("kennung", ""), "beleg", e, z[:80]))
            m["_paket"] = datei.stem
            m["_kennzeichen"] = kennzeichen
            m["_wortlaut_ok"] = w == "ok"
            m["_belege_ok"] = [e == "ok" for e in ergebnisse]
            meldungen.append(m)

    with open(ordner / lauf / "zitatpruefung.tsv", "w") as f:
        f.write("meldung\tbezug\tart\tergebnis\tzitat_anfang\n")
        for z in zeilen:
            f.write("\t".join(z) + "\n")
    with open(ordner / lauf / "meldungen.jsonl", "w") as f:
        for m in meldungen:
            f.write(json.dumps(m, ensure_ascii=False) + "\n")

    belege = [z for z in zeilen if z[2] == "beleg"]
    worte = [z for z in zeilen if z[2] == "wortlaut"]
    print(f"{len(meldungen)} Meldungen")
    print(f"Wortlautzitate: {sum(1 for z in worte if z[3] == 'ok')} von {len(worte)} ok")
    print(f"Belegzitate: {sum(1 for z in belege if z[3] == 'ok')} von {len(belege)} ok")
    ohne = sum(1 for m in meldungen if not any(m["_belege_ok"]))
    print(f"Meldungen ohne einen einzigen bestätigten Beleg: {ohne}")
    for z in zeilen:
        if z[3] != "ok":
            print("  ", *z)


if __name__ == "__main__":
    main()
