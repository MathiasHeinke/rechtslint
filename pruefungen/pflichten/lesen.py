#!/usr/bin/env python3
"""Pflichteninventar: lässt ein Sprachmodell Gesetze portionsweise lesen und je Pflicht eine Zeile schreiben.

Aufruf:
    python3 lesen.py bund/estg bund/bbaug            # ganze Gesetze
    python3 lesen.py --normen bund/estg/25,bund/ao-1977/147   # einzelne Normen (Testlauf)
    python3 lesen.py --modell sonnet --parallel 6 bund/estg

Jede Portion wird einmal gelesen und in cache/ abgelegt (nicht im Git); ein zweiter Lauf liest nur Fehlendes.
Ergebnis: inventar/<gesetz>.jsonl und laeufe.tsv (Verbrauch je Aufruf). Jedes Zitat wird gegen den Normtext
geprüft; Zeilen ohne auffindbares Zitat landen in inventar/<gesetz>.abgelehnt.jsonl.

Gelesen wird über `claude -p` (Abo), ohne Werkzeuge, ohne Nutzer-Einstellungen. Nur Standardbibliothek.
"""
import argparse
import collections
import hashlib
import json
import re
import subprocess
import sys
import tempfile
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent
DATEN = WURZEL / "daten"
CACHE = HIER / "cache"
INVENTAR = HIER / "inventar"
AUFTRAG = (HIER / "auftrag.md").read_text(encoding="utf-8")
PORTION_WOERTER = 1800
KONTINGENT_LEER = threading.Event()

WER = ["buerger", "unternehmen", "jeder", "behoerde", "gemeinde", "dritte"]
ART = ["genehmigung", "anzeige", "erklaerung", "antrag", "nachweis", "aufzeichnung", "aufbewahrung",
       "auskunft", "zahlung", "handlung", "beteiligung", "entscheidung", "bekanntmachung", "bericht"]
FORM = ["schriftlich", "elektronisch", "vordruck", "unterschrift", "persoenlich", "beglaubigt",
        "niederschrift", "oeffentlich", "textform"]
SCHEMA = {
    "type": "object",
    "properties": {"pflichten": {"type": "array", "items": {
        "type": "object",
        "properties": {
            "ort": {"type": "string"}, "absatz": {"type": "string"},
            "wer": {"type": "string", "enum": WER}, "wer_text": {"type": "string"},
            "art": {"type": "string", "enum": ART}, "was": {"type": "string"},
            "gegenueber": {"type": "string"}, "frist": {"type": "string"},
            "form": {"type": "array", "items": {"type": "string", "enum": FORM}},
            "zitat": {"type": "string"}},
        "required": ["ort", "absatz", "wer", "wer_text", "art", "was", "gegenueber", "frist", "form", "zitat"],
        "additionalProperties": False}}},
    "required": ["pflichten"], "additionalProperties": False}


def lade(gesetz_id):
    ebene, name = gesetz_id.split("/", 1)
    return json.loads((DATEN / ebene / f"{name}.json").read_text(encoding="utf-8"))


def woerter(text):
    return len(text.split())


def portionen(gesetz, nur_normen=None):
    """Teilt ein Gesetz in Portionen aus ganzen Absätzen, höchstens PORTION_WOERTER Wörter."""
    teile, laufend, laufend_w = [], [], 0
    for norm in gesetz["normen"]:
        if norm.get("status") != "geltend":
            continue
        if nur_normen is not None and norm["id"] not in nur_normen:
            continue
        absaetze = [a for a in norm.get("absaetze", []) if a.get("text") and not a.get("weggefallen")]
        if not absaetze:
            continue
        kopf = f"### {norm['id']} | {norm.get('bez', '')} {norm.get('titel') or ''}".rstrip()
        for a in absaetze:
            w = woerter(a["text"])
            if laufend and laufend_w + w > PORTION_WOERTER:
                teile.append(laufend)
                laufend, laufend_w = [], 0
            laufend.append((kopf, a.get("nr") or "", a["text"]))
            laufend_w += w
    if laufend:
        teile.append(laufend)
    aus = []
    for teil in teile:
        zeilen, letzter = [], None
        for kopf, nr, text in teil:
            if kopf != letzter:
                zeilen.append("\n" + kopf)
                letzter = kopf
            zeilen.append(f"[{nr}] {text}")
        aus.append("\n".join(zeilen).strip())
    return aus


def lies_portion(text, gesetz, modell, zeitlimit=420, auftrag=None, nur_cache=False, stufe=""):
    auftrag = auftrag or AUFTRAG
    schluessel = hashlib.sha1((modell + (":" + stufe if stufe else "") + "\0" + auftrag + "\0" + text).encode()).hexdigest()[:16]
    ziel = CACHE / gesetz["id"].replace("/", "__") / f"{schluessel}.json"
    if ziel.exists():
        return json.loads(ziel.read_text(encoding="utf-8")), True
    if KONTINGENT_LEER.is_set() or nur_cache:
        return {"pflichten": [], "fehler": "nicht gelesen", "woerter": woerter(text)}, False
    eingabe = f"Gesetz: {gesetz.get('titel')} ({gesetz.get('abk')})\n\n{text}"
    befehl = ["claude", "-p", "--model", modell, "--setting-sources", "project", "--strict-mcp-config",
              "--tools", "", "--disable-slash-commands", "--no-session-persistence",
              "--system-prompt", auftrag, "--json-schema", json.dumps(SCHEMA), "--output-format", "json"]
    if stufe:
        befehl += ["--effort", stufe]
    fehler = ""
    for versuch in range(3):
        try:
            lauf = subprocess.run(befehl, input=eingabe, capture_output=True, text=True, timeout=zeitlimit,
                                  cwd=tempfile.gettempdir())
            antwort = json.loads(lauf.stdout)
            daten = antwort.get("structured_output")
            if daten is None:
                roh = antwort.get("result") or ""
                daten = json.loads(roh[roh.index("{"): roh.rindex("}") + 1])
            if antwort.get("is_error") or "pflichten" not in daten:
                raise ValueError(str(antwort.get("result"))[:300])
            nutzung = antwort.get("usage") or {}
            ergebnis = {"pflichten": daten["pflichten"], "modell": next(iter(antwort.get("modelUsage") or {}), modell),
                        "eingabe": (nutzung.get("input_tokens") or 0) + (nutzung.get("cache_creation_input_tokens") or 0)
                        + (nutzung.get("cache_read_input_tokens") or 0),
                        "aus_zwischenspeicher": nutzung.get("cache_read_input_tokens") or 0,
                        "ausgabe": nutzung.get("output_tokens") or 0, "dauer_ms": antwort.get("duration_ms"),
                        "woerter": woerter(text)}
            ziel.parent.mkdir(parents=True, exist_ok=True)
            ziel.write_text(json.dumps(ergebnis, ensure_ascii=False), encoding="utf-8")
            return ergebnis, False
        except Exception as e:  # Netz, Zeitlimit, kaputtes JSON: noch einmal
            fehler = f"{type(e).__name__}: {str(e)[:200]}"
            roh = (lauf.stdout + lauf.stderr) if "lauf" in locals() else ""
            if re.search(r"hit your .{0,20}limit|usage limit", roh, re.I):
                KONTINGENT_LEER.set()   # leeres Abo-Kontingent: nicht weiter anrennen
                return {"pflichten": [], "fehler": "Kontingent leer", "woerter": woerter(text)}, False
            time.sleep(5 * (versuch + 1))
    return {"pflichten": [], "fehler": fehler, "woerter": woerter(text)}, False


def glatt(text):
    """Vergleichsform: Satznummern am Satzanfang und Leerraum entfernt, Anführungszeichen vereinheitlicht."""
    text = re.sub(r"(?<![\w§])\d{1,3}(?=[A-ZÄÖÜ„(])", "", text)
    text = text.replace("„", '"').replace("“", '"').replace("”", '"').replace("‚", "'").replace("‘", "'")
    return re.sub(r"\s+", "", text)


def pruefe(pflicht, gesetz):
    """Setzt absatz richtig und meldet, ob das Zitat im Normtext steht."""
    norm = next((n for n in gesetz["normen"] if n["id"] == pflicht.get("ort")), None)
    zitat = glatt(pflicht.get("zitat", ""))
    if norm is None or len(zitat) < 12:
        return False
    absaetze = norm.get("absaetze", [])
    eigener = [a for a in absaetze if (a.get("nr") or "") == pflicht.get("absatz", "")]
    for a in eigener + absaetze:
        if zitat in glatt(a.get("text", "")):
            pflicht["absatz"] = a.get("nr") or ""
            textform_trennen(pflicht)
            return True
    return False


def textform_trennen(pflicht):
    """Der Auftrag führt Textform unter `schriftlich`. Textform (§ 126b BGB) genügt aber eine E-Mail und ist keine
    Papierhürde. Nennt das Zitat nur Textform, wird die Form hier zu `textform`. Im Auftrag bleibt es beim alten
    Stand, weil jede Änderung dort alle Portionen neu lesen ließe."""
    z = pflicht.get("zitat", "")
    if "schriftlich" in pflicht.get("form", []) and "Textform" in z and "chriftlich" not in z and "Schriftform" not in z:
        pflicht["form"] = ["textform" if f == "schriftlich" else f for f in pflicht["form"]]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("gesetze", nargs="*")
    p.add_argument("--normen", default="")
    p.add_argument("--modell", default="sonnet")
    p.add_argument("--parallel", type=int, default=6)
    p.add_argument("--ziel", default=str(INVENTAR))
    p.add_argument("--auftrag", default="", help="Datei mit dem Leseauftrag, Vorgabe auftrag.md")
    p.add_argument("--alle", action="store_true", help="das ganze Bundesrecht nach daten/bund-index.json")
    p.add_argument("--grenze", type=int, default=0, help="höchstens so viele neue Portionen lesen, Rest bleibt offen")
    a = p.parse_args()
    auftrag = Path(a.auftrag).read_text(encoding="utf-8") if a.auftrag else AUFTRAG
    nur = set(filter(None, a.normen.split(",")))
    gesetz_ids = list(a.gesetze) or sorted({"/".join(n.split("/")[:2]) for n in nur})
    if a.alle:
        gesetz_ids = [g["id"] for g in json.loads((DATEN / "bund-index.json").read_text(encoding="utf-8"))]
    ziel = Path(a.ziel)
    ziel.mkdir(parents=True, exist_ok=True)
    auftraege = []
    geladen = {}
    for gid in gesetz_ids:
        g = geladen[gid] = lade(gid)
        for nr, text in enumerate(portionen(g, nur or None)):
            auftraege.append((gid, nr, text))
    if a.alle:   # große Gesetze zuerst: Bricht der Lauf ab, sind die Kerngesetze gelesen
        umfang = collections.Counter()
        for gid, _, text in auftraege:
            umfang[gid] += woerter(text)
        auftraege.sort(key=lambda x: (-umfang[x[0]], x[0], x[1]))
    print(f"{len(gesetz_ids)} Gesetze, {len(auftraege)} Portionen, {sum(woerter(t) for _, _, t in auftraege)} Wörter",
          flush=True)
    ergebnisse = {}
    with ThreadPoolExecutor(max_workers=a.parallel) as pool:
        offen, neu = {}, 0
        for gid, nr, text in auftraege:
            schl = hashlib.sha1((a.modell + "\0" + auftrag + "\0" + text).encode()).hexdigest()[:16]
            da = (CACHE / gid.replace("/", "__") / f"{schl}.json").exists()
            neu += not da
            ueber = bool(a.grenze) and not da and neu > a.grenze
            offen[pool.submit(lies_portion, text, geladen[gid], a.modell, 420, auftrag, ueber)] = (gid, nr)
        print(f"  davon neu zu lesen: {min(neu, a.grenze) if a.grenze else neu} (offen danach: {max(neu - a.grenze, 0) if a.grenze else 0})", flush=True)
        for fertig, zukunft in enumerate(as_completed(offen), 1):
            ergebnisse[offen[zukunft]] = zukunft.result()
            if fertig % 50 == 0 or fertig == len(offen):
                print(f"  {fertig}/{len(offen)} Portionen", flush=True)
    laeufe = ["gesetz\tportion\twoerter\teingabe\teingabe_zwischengespeichert\tausgabe\tdauer_ms\tpflichten\taus_cache\tfehler"]
    for gid in gesetz_ids:
        g, gut, schlecht = geladen[gid], [], []
        for (gid2, nr), (erg, aus_cache) in sorted(ergebnisse.items()):
            if gid2 != gid:
                continue
            laeufe.append("\t".join(str(x) for x in (gid, nr, erg.get("woerter"), erg.get("eingabe", ""),
                          erg.get("aus_zwischenspeicher", ""), erg.get("ausgabe", ""), erg.get("dauer_ms", ""), len(erg["pflichten"]), int(aus_cache),
                          erg.get("fehler", ""))))
            for pf in erg["pflichten"]:
                (gut if pruefe(pf, g) else schlecht).append(pf)
        name = gid.split("/", 1)[1]
        for i, pf in enumerate(gut, 1):
            pf["id"] = f"P-{name}-{i:04d}"
        (ziel / f"{name}.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in gut), "utf-8")
        abgelehnt = ziel / f"{name}.abgelehnt.jsonl"
        if schlecht:
            abgelehnt.write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in schlecht), "utf-8")
        elif abgelehnt.exists():
            abgelehnt.write_text("", "utf-8")
        print(f"{gid}: {len(gut)} Pflichten, {len(schlecht)} ohne auffindbares Zitat", flush=True)
    (ziel / "laeufe.tsv").write_text("\n".join(laeufe) + "\n", "utf-8")
    ungelesen = sum(1 for erg, _ in ergebnisse.values() if erg.get("fehler"))
    print(f"FERTIG: {len(ergebnisse) - ungelesen} Portionen gelesen, {ungelesen} offen oder fehlgeschlagen"
          + (" (Kontingent leer)" if KONTINGENT_LEER.is_set() else ""), flush=True)
    return 3 if KONTINGENT_LEER.is_set() else 0


if __name__ == "__main__":
    sys.exit(main())
