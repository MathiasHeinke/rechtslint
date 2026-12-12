#!/usr/bin/env python3
"""Geholte Entscheidungen den Paragrafen eines Gesetzes zuordnen und Lesepakete bauen.

Eingang: daten/cache/rechtsprechung/<gesetz>-liste.json und die XML-Dateien (holen.py),
daten/bund/<gesetz>.json (Wortlaut).
Ausgang in pruefungen/rechtsprechung/<gesetz>/:
  entscheidungen.tsv   je Entscheidung: Kennung, Gericht, Datum, Aktenzeichen, Paragrafen, Leitsatz ja/nein
  kennzahlen.tsv       je Paragraf: Entscheidungen, davon mit Leitsatz, erstes und letztes Jahr
  pakete/<n>.md        Lesepaket: Wortlaut des Paragrafen, dazu je Entscheidung Leitsatz,
                       Orientierungssatz und die Randnummern, auf die der Leitsatz zeigt
  pakete/schluessel.json  Kennung im Paket (E001 ...) zu Dokumentnummer

Auswahl der Textstellen rein mechanisch: was das Gericht selbst als Leitsatz oder
Orientierungssatz gesetzt hat, die dort verlinkten Randnummern, sonst die ersten
Randnummern der Gründe, die den Paragrafen zusammen mit dem Gesetz nennen.
Kein Stichwortfilter, kein Vorwissen über den Inhalt.

Aufruf: python3 pruefungen/rechtsprechung/zuordnen.py burlg BUrlG
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[2]
ABLAGE = WURZEL / "daten" / "cache" / "rechtsprechung"
AKN = "{http://docs.oasis-open.org/legaldocml/ns/akn/3.0}"
RIS = "{http://rechtsinformationen.bund.de/schema/ris/0.1}"
BEGRIFF = RIS + "domainTerm"
RN_HOECHST = 3          # Randnummern je Entscheidung und Paragraf (ohne Leitsatz: 2)
RN_LAENGE = 2000        # Zeichen je Randnummer
UNTEN = r"(?:Abs\.|Absatz|Satz|S\.|Nr\.|Buchst\.|Halbs\.|Hs\.|Alt\.)"
GLIED = r"(?:" + UNTEN + r"|ff?\.|und|bis|iVm\.?|\d+[a-z]?|[a-z]\b)"


def fundstellen(text, abk):
    """Paragrafen, die im Text zusammen mit dem Gesetz genannt sind, je Fundstelle."""
    kette = re.compile(r"§§?\s*\d+[a-z]?(?:[\s,]+" + GLIED + r")*\s+" + re.escape(abk) + r"\b")
    for m in kette.finditer(text):
        rest = re.sub(UNTEN + r"\s*\d+[a-z]?(?:\s*(?:und|bis)\s*\d+[a-z]?)?", " ", m.group(0))
        yield set(re.findall(r"\b(\d+[a-z]?)\b", rest))
PAKET_ZEICHEN = 150000  # Obergrenze je Paketdatei


def glatt(text):
    return re.sub(r"\s+", " ", text or "").strip()


def text_ohne_verweise(element):
    """Text eines Elements ohne die Randnummern-Verlinkungen (die nur Ziffern tragen)."""
    teile = []

    def lauf(e):
        if e.tag == AKN + "ref" and e.get(BEGRIFF) == "Randnummernverlinkung":
            if e.tail:
                teile.append(e.tail)
            return
        if e.text:
            teile.append(e.text)
        for kind in e:
            lauf(kind)
        if e.tail:
            teile.append(e.tail)

    if element.text:
        teile.append(element.text)
    for kind in element:
        lauf(kind)
    return glatt("".join(teile))


def lies(pfad, abk):
    wurzel = ET.parse(pfad).getroot()
    normen = set()
    for ref in wurzel.iter(RIS + "referenzNorm"):
        if glatt(ref.findtext(RIS + "abkuerzung")) != abk:
            continue
        for einzel in ref.iter(RIS + "bezeichnung"):
            normen.add(glatt(einzel.text))
    koerper = wurzel.find(f".//{AKN}judgmentBody")
    abschnitte, randnummern = defaultdict(list), {}
    verlinkt = defaultdict(list)
    if koerper is not None:
        for teil in koerper:
            name = teil.get(BEGRIFF) or teil.tag.replace(AKN, "")
            rns = [h for h in teil.iter(AKN + "hcontainer") if h.get(BEGRIFF) == "Randnummer"]
            if rns:
                for h in rns:
                    nr = glatt(h.findtext(AKN + "num"))
                    inhalt = h.find(AKN + "content")
                    randnummern[nr] = (name, text_ohne_verweise(inhalt if inhalt is not None else h))
            else:
                for absatz in teil.iter(AKN + "p"):
                    t = text_ohne_verweise(absatz)
                    if t:
                        abschnitte[name].append(t)
                for ref in teil.iter(AKN + "ref"):
                    if ref.get(BEGRIFF) == "Randnummernverlinkung":
                        verlinkt[name].append(glatt(ref.text))
    return normen, abschnitte, randnummern, verlinkt


def paragraf(bezeichnung):
    m = re.match(r"§\s*(\d+[a-z]?)\b", bezeichnung)
    return m.group(1) if m else None


def main():
    gesetz, abk = sys.argv[1], sys.argv[2]
    liste = json.loads((ABLAGE / f"{gesetz}-liste.json").read_text())["entscheidungen"]
    recht = json.loads((WURZEL / "daten" / "bund" / f"{gesetz}.json").read_text())
    wortlaut = {}
    for norm in recht["normen"]:
        m = re.match(r"§\s*(\d+[a-z]?)$", norm["bez"])
        if m and norm.get("status") == "geltend":
            wortlaut[m.group(1)] = (norm["titel"], norm["absaetze"])

    ziel = WURZEL / "pruefungen" / "rechtsprechung" / gesetz
    (ziel / "pakete").mkdir(parents=True, exist_ok=True)
    faelle, je_paragraf = [], defaultdict(list)
    for eintrag in sorted(liste, key=lambda e: (e.get("datum") or "", e["nummer"])):
        pfad = ABLAGE / f"{eintrag['nummer']}.xml"
        if not pfad.exists():
            continue
        normen, abschnitte, randnummern, verlinkt = lies(pfad, abk)
        paragrafen = {paragraf(n) for n in normen} - {None}
        gesamt = " ".join(t for ts in abschnitte.values() for t in ts) + " " + " ".join(t for _, t in randnummern.values())
        aus_text = set().union(*fundstellen(gesamt, abk))
        if abk not in gesamt and not normen:
            continue  # Treffer der Volltextsuche ohne das Gesetz im Text
        alle = sorted((paragrafen | aus_text) & set(wortlaut), key=lambda p: (int(re.sub(r"\D", "", p)), p))
        leit = [n for n in abschnitte if "eitsatz" in n or "rientierungssatz" in n]
        fall = dict(eintrag, paragrafen=alle, vermerkt=sorted(paragrafen & set(wortlaut)), normen=sorted(normen),
                    abschnitte=abschnitte, randnummern=randnummern, verlinkt=verlinkt, leit=leit)
        faelle.append(fall)
        for p in alle:
            je_paragraf[p].append(fall)

    for n, fall in enumerate(faelle, 1):
        fall["kennung"] = f"E{n:03d}"

    with open(ziel / "entscheidungen.tsv", "w") as f:
        f.write("kennung\tdokumentnummer\tgericht\tspruchkoerper\tdatum\taktenzeichen\tart\tparagrafen\tdavon_vermerkt\tleitsatz\ttitelzeile\n")
        for fall in faelle:
            f.write("\t".join([fall["kennung"], fall["nummer"], fall.get("gericht") or "", fall.get("spruchkoerper") or "",
                               fall.get("datum") or "", "; ".join(fall["aktenzeichen"]), fall.get("art") or "",
                               ",".join(fall["paragrafen"]), ",".join(fall["vermerkt"]),
                               "ja" if fall["leit"] else "nein", glatt(fall.get("titelzeile"))]) + "\n")

    with open(ziel / "kennzahlen.tsv", "w") as f:
        f.write("paragraf\ttitel\tentscheidungen\tdavon_mit_leitsatz\tdavon_bag\terstes_jahr\tletztes_jahr\n")
        for p in sorted(wortlaut, key=lambda p: (int(re.sub(r"\D", "", p)), p)):
            fs = je_paragraf.get(p, [])
            jahre = sorted((x.get("datum") or "")[:4] for x in fs if x.get("datum"))
            f.write("\t".join([f"§ {p}", wortlaut[p][0], str(len(fs)), str(sum(1 for x in fs if x["leit"])),
                               str(sum(1 for x in fs if x.get("gericht") == "BAG")),
                               jahre[0] if jahre else "", jahre[-1] if jahre else ""]) + "\n")

    schluessel = {fall["kennung"]: fall["nummer"] for fall in faelle}
    (ziel / "pakete" / "schluessel.json").write_text(json.dumps(schluessel, indent=1))
    for alt in (ziel / "pakete").glob("p*.md"):
        alt.unlink()

    uebersicht = []
    for p, fs in sorted(je_paragraf.items(), key=lambda kv: (int(re.sub(r"\D", "", kv[0])), kv[0])):
        titel, absaetze = wortlaut[p]
        kopf = [f"# § {p} {abk}: {titel}", "", "## Wortlaut (geltende Fassung)", ""]
        for a in absaetze:
            kopf.append((f"({a['nr']}) " if a.get("nr") else "") + glatt(a["text"]))
            kopf.append("")
        kopf += ["## Entscheidungen", ""]
        bloecke, gesehen = [], {}
        for fall in fs:
            zeilen = [f"### {fall['kennung']} · {fall.get('gericht') or ''} {fall.get('spruchkoerper') or ''}, "
                      f"{fall.get('art') or ''} vom {fall.get('datum') or ''}, {'; '.join(fall['aktenzeichen'])}"]
            if fall.get("titelzeile"):
                zeilen.append(f"Titelzeile: {glatt(fall['titelzeile'])}")
            for name in fall["leit"]:
                zeilen.append(f"{name}:")
                zeilen += [f"- {t}" for t in fall["abschnitte"][name]]
            gewaehlt = []
            for name in fall["leit"]:
                for nr in fall["verlinkt"].get(name, []):
                    if nr in fall["randnummern"] and nr not in gewaehlt:
                        gewaehlt.append(nr)
            passend = [nr for nr, (bereich, t) in fall["randnummern"].items()
                       if "atbestand" not in bereich and any(p in f for f in fundstellen(t, abk))]
            gewaehlt = [nr for nr in gewaehlt if nr in passend] or gewaehlt
            hoechst = RN_HOECHST if fall["leit"] else 2
            for nr in passend:
                if len(gewaehlt) >= hoechst:
                    break
                if nr not in gewaehlt:
                    gewaehlt.append(nr)
            for nr in gewaehlt[:hoechst]:
                t = fall["randnummern"][nr][1]
                if len(t) > RN_LAENGE:
                    schnitt = t.rfind(". ", 0, RN_LAENGE)
                    t = t[: schnitt + 1 if schnitt > 400 else RN_LAENGE] + " […]"
                zeilen.append(f"Rn. {nr}: {t}")
            inhalt = "\n".join(z for z in zeilen[1:] if not z.startswith("Titelzeile:"))
            if inhalt and inhalt in gesehen:
                zeilen = [zeilen[0], f"Auszug wortgleich mit {gesehen[inhalt]} (Parallelentscheidung)."]
            elif inhalt:
                gesehen[inhalt] = fall["kennung"]
            bloecke.append("\n".join(zeilen) + "\n")
        teile, lauf, groesse = [], [], 0
        for block in bloecke:
            if lauf and groesse + len(block) > PAKET_ZEICHEN:
                teile.append(lauf)
                lauf, groesse = [], 0
            lauf.append(block)
            groesse += len(block)
        if lauf:
            teile.append(lauf)
        for i, teil in enumerate(teile, 1):
            name = f"p{p}" + (f"-{i}" if len(teile) > 1 else "") + ".md"
            (ziel / "pakete" / name).write_text("\n".join(kopf) + "\n".join(teil))
            uebersicht.append((name, len(teil), sum(len(b) for b in teil)))

    print(f"{len(faelle)} Entscheidungen mit {abk} im Text, {sum(1 for f in faelle if f['leit'])} mit Leitsatz oder Orientierungssatz")
    for name, zahl, zeichen in uebersicht:
        print(f"  {name}: {zahl} Entscheidungen, {zeichen} Zeichen")


if __name__ == "__main__":
    main()
