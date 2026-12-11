#!/usr/bin/env python3
"""Das Pflichteninventar für das ganze Bundesrecht auswerten und eine Stichprobe fremd lesen lassen.

    python3 -I bund.py auswerten              schreibt bund/uebersicht.md und bund/zaehlung.tsv
    python3 -I bund.py stichprobe <ordner>    baut Lesepakete (Zufallszeilen, zwei Gruppen, Scheinzeilen)
    python3 -I bund.py werten <ordner>        Tabelle der Urteile, urteile.jsonl

Gelesen werden die Pakete mit `../gegenlesen/verweispaket.py lesen <ordner>`. Quelle ist `inventar-bund/`
(nicht im Git, erzeugt von `lesen.py --alle`). Nur Standardbibliothek.
"""
import collections
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent
QUELLE = HIER / "inventar-bund"
ZIEL = HIER / "bund"
PRIVAT = ("buerger", "unternehmen", "jeder")
STAAT = ("behoerde", "gemeinde")
PAPIER = {"schriftlich", "unterschrift", "persoenlich", "beglaubigt", "niederschrift"}
SAAT = "20261211"
GRENZJAHR = 2015
JE_PAKET = 8
PRUEFLING = re.compile(r"Prüfling|zu prüfende Person|Prüfungsteilnehm")
AUSBILDUNG = re.compile(r"Berufsausbildung|Prüfung|Meister|Fortbildung|Ausbildung")
SCHEIN = re.compile(r"[^.;]*\b(Im Sinne dieses Gesetzes|im Sinne dieser Verordnung|wird ermächtigt|Ordnungswidrig handelt)\b[^.;]*")

AUFTRAG = """Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen {n} Fälle. Jeder Fall zeigt eine
Zeile aus einem Verzeichnis von Pflichten und Verfahrensschritten und den Gesetzestext, aus dem sie stammen soll.
Prüfe jede Zeile nur am gezeigten Text.

Eine Zeile ist berechtigt, wenn der Text an der zitierten Stelle eine der vier Sachen anordnet: eine Pflicht für
Private (etwas tun, lassen, dulden, zahlen, melden, nachweisen, aufbewahren), einen Genehmigungsvorbehalt, ein
Antragserfordernis oder einen Verfahrensschritt, den eine Behörde oder Gemeinde vornehmen muss.
Keine Zeile verdienen: Rechenregeln, Begriffsbestimmungen, Ermächtigungen zum Erlass von Verordnungen, bloße
Befugnisse („kann“), Bußgeld- und Straftatbestände, Rechte anderer, Inhalte von Plänen, bloße Verweise, reine
Zuständigkeitsregeln, Inhalte von Prüfungen und technische Messvorschriften, die niemandem eine Handlung auferlegen.

Antworte nur mit einem JSON-Array, ein Objekt je Fall, in der Reihenfolge der Fälle:
{{"fall": <Nummer>, "urteil": "pflicht" | "grenzfall" | "keine_pflicht", "adressat": "stimmt" | "falsch",
"art": "stimmt" | "falsch", "begruendung": "<ein bis zwei Sätze>"}}
„adressat“ und „art“ beziehen sich auf die Angaben der Zeile. Adressaten: buerger, unternehmen, jeder (beide),
behoerde, gemeinde, dritte (Kammern, Kassen, Verbände, Gerichte als Beteiligte und Ähnliche).
"""


def zahl(n):
    return f"{n:,}".replace(",", ".")


def komma(x):
    return f"{x:.1f}".replace(".", ",")


def lade():
    zeilen, abgelehnt, dateien = [], 0, 0
    for d in sorted(QUELLE.glob("*.jsonl")):
        inhalt = [z for z in d.read_text(encoding="utf-8").splitlines() if z.strip()]
        if d.name.endswith(".abgelehnt.jsonl"):
            abgelehnt += len(inhalt)
        else:
            dateien += 1
            zeilen += [json.loads(z) for z in inhalt]
    return zeilen, abgelehnt, dateien


def slug(p):
    return p["ort"].split("/")[1]


def gruppe(p):
    return "privat" if p["wer"] in PRIVAT else "staat" if p["wer"] in STAAT else "dritte"


def auswerten():
    inv, abgelehnt, dateien = lade()
    index = {x["id"].split("/")[1]: x for x in json.loads((WURZEL / "daten" / "bund-index.json").read_text("utf-8"))}
    laeufe = list(csv.DictReader((QUELLE / "laeufe.tsv").open(encoding="utf-8"), delimiter="\t"))
    woerter = collections.Counter()
    for r in laeufe:
        woerter[r["gesetz"].split("/")[1]] += int(r["woerter"] or 0)
    summe = lambda k: sum(int(r[k] or 0) for r in laeufe)

    je = collections.defaultdict(collections.Counter)
    for p in inv:
        c = je[slug(p)]
        c["alle"] += 1
        c[gruppe(p)] += 1
        c["wer:" + p["wer"]] += 1
        c["art:" + p["art"]] += 1
        if p.get("frist"):
            c["frist"] += 1
        for f in p.get("form", []):
            c["form:" + f] += 1
    ges = collections.Counter()
    for c in je.values():
        ges.update(c)
    w_alle = sum(woerter.values())

    aus = ["# Pflichteninventar Bundesrecht: Übersicht", "",
           f"Erzeugt von `bund.py auswerten` aus dem Lauf vom 10. auf den 11.12.2026. {zahl(len(inv))} Zeilen aus "
           f"{zahl(dateien)} Gesetzen und Verordnungen ({zahl(dateien - len(je))} davon ohne Zeile), {zahl(w_alle)} Wörter "
           f"gelesen, {zahl(abgelehnt)} weitere Zeilen ohne auffindbares Zitat verworfen. Eine Lesung durch ein Sprachmodell "
           "(Haiku 5.5, geschärfter Auftrag `auftrag-2.md`), Zitat maschinell geprüft. Die Zeilen sind Kandidaten: Nach "
           "der fremden Stichprobe (README) ist ein Teil keine Pflicht. Kein Rechtsrat.", "",
           "## Adressaten", "", "| Adressat | Zeilen | Anteil | mit Frist |", "| --- | ---: | ---: | ---: |"]
    for wer, n in collections.Counter(p["wer"] for p in inv).most_common():
        aus.append(f"| {wer} | {zahl(n)} | {komma(100 * n / len(inv))} % | {zahl(sum(1 for p in inv if p['wer'] == wer and p.get('frist')))} |")
    aus.append(f"| **Summe** | {zahl(len(inv))} | | {zahl(ges['frist'])} |")
    aus += ["", f"Private zusammen: {zahl(ges['privat'])}. Behörden und Gemeinden: {zahl(ges['staat'])}. Dritte: {zahl(ges['dritte'])}. "
            f"Dichte: {komma(len(inv) * 1000 / w_alle)} Zeilen je 1.000 Wörter."]

    aus += ["", "## Nach Art und Adressat", "", "| Art | alle | Bürger | Unternehmen | jeder | Behörde | Gemeinde | Dritte |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    kreuz = collections.Counter((p["art"], p["wer"]) for p in inv)
    for art, n in collections.Counter(p["art"] for p in inv).most_common():
        aus.append(f"| {art} | {zahl(n)} | " + " | ".join(zahl(kreuz[(art, w)]) for w in
                   ("buerger", "unternehmen", "jeder", "behoerde", "gemeinde", "dritte")) + " |")

    aus += ["", "## Formvorgaben", "", "Eine Zeile kann mehrere Formen tragen.", "", "| Form | Zeilen | davon Private |",
            "| --- | ---: | ---: |"]
    formen = collections.Counter(f for p in inv for f in p.get("form", []))
    formen_privat = collections.Counter(f for p in inv if p["wer"] in PRIVAT for f in p.get("form", []))
    for f, n in formen.most_common():
        aus.append(f"| {f} | {zahl(n)} | {zahl(formen_privat[f])} |")
    nur_papier = [p for p in inv if p["wer"] in PRIVAT and set(p.get("form", [])) & PAPIER and "elektronisch" not in p.get("form", [])]
    aus += ["", f"Pflichten Privater mit Papier- oder Präsenzform und ohne genannten elektronischen Weg: {zahl(len(nur_papier))}. "
            "Ob die Schriftform nach § 3a VwVfG, § 126a BGB oder § 87a AO elektronisch ersetzt werden darf, ist damit nicht gesagt."]

    ent = [p for p in inv if p["wer"] in STAAT and p["art"] == "entscheidung"]
    ent_frist = [p for p in ent if p.get("frist")]
    beziffert = [p for p in ent_frist if re.search(r"\d|zwei|drei|vier|sechs|einem Monat|einer Woche", p["frist"])]
    aus += ["", "## Fristen", "",
            f"Von {zahl(len(ent))} Entscheidungspflichten der Behörden und Gemeinden nennen {zahl(len(ent_frist))} eine Frist, "
            f"{zahl(len(beziffert))} davon eine bezifferte. Von {zahl(ges['privat'])} Zeilen für Private nennen "
            f"{zahl(sum(1 for p in inv if p['wer'] in PRIVAT and p.get('frist')))} eine Frist."]

    pruefling = [p for p in inv if PRUEFLING.search(p.get("wer_text", "") + " " + p["zitat"])]
    anlagen = [p for p in inv if re.search(r"/(anlage|anhang)", p["ort"])]
    ausb = sum(c["alle"] for s, c in je.items() if AUSBILDUNG.search(index[s]["titel"] or ""))
    aus += ["", "## Gruppen, die die Zählung aufblähen können", "",
            f"- {zahl(len(pruefling))} Zeilen nennen den Prüfling oder die zu prüfende Person; ein Teil davon beschreibt den "
            "Inhalt einer Prüfung und keine Pflicht.",
            f"- {zahl(ausb)} Zeilen stammen aus Ausbildungs-, Prüfungs-, Meister- und Fortbildungsverordnungen.",
            f"- {zahl(len(anlagen))} Zeilen stammen aus Anlagen und Anhängen; darunter technische Vorgaben und Messverfahren."]

    alt = []
    for p in inv:
        jahre = [int(j) for j in re.findall(r"\b(19[5-9]\d|20[0-2]\d)\b", p.get("frist") or "")]
        if jahre and max(jahre) <= GRENZJAHR and re.search(r"bis (zum|spätestens|einschließlich)|vor dem|spätestens", p["frist"]):
            alt.append((max(jahre), p))
    aus += ["", "## Pflichten mit längst abgelaufener Frist", "",
            f"{zahl(len(alt))} Zeilen nennen eine datierte Frist, deren spätestes Jahr {GRENZJAHR} oder früher ist "
            f"({zahl(sum(1 for _, p in alt if p['wer'] in PRIVAT))} für Private, "
            f"{zahl(sum(1 for _, p in alt if p['wer'] in STAAT))} für Behörden und Gemeinden). Liste in "
            "`abgelaufene-fristen.tsv`. Das sind Kandidaten für die Rechtsbereinigung, keine Streichliste: Eine "
            "abgelaufene Frist kann weiter Rechtsfolgen tragen (Ausschlussfristen, Stichtage für Altfälle)."]
    liste = ["jahr\tid\tort\tabsatz\twer\tart\twas\tfrist\tzitat"]
    for jahr, p in sorted(alt, key=lambda x: (x[1]["ort"], x[1]["id"])):
        liste.append("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in
                               (jahr, p["id"], p["ort"], p.get("absatz", ""), p["wer"], p["art"], p["was"], p["frist"], p["zitat"])))
    ZIEL.mkdir(exist_ok=True)
    (ZIEL / "abgelaufene-fristen.tsv").write_text("\n".join(liste) + "\n", encoding="utf-8")

    aus += ["", "## Die 40 Gesetze und Verordnungen mit den meisten Zeilen", "",
            "| Gesetz | Wörter | Zeilen | je 1.000 Wörter | Private | Behörden und Gemeinden | Dritte | mit Frist |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for s in sorted(je, key=lambda x: -je[x]["alle"])[:40]:
        c = je[s]
        aus.append(f"| {index[s]['abk']} | {zahl(woerter[s])} | {zahl(c['alle'])} | {komma(c['alle'] * 1000 / max(woerter[s], 1))} | "
                   f"{zahl(c['privat'])} | {zahl(c['staat'])} | {zahl(c['dritte'])} | {zahl(c['frist'])} |")

    aus += ["", "## Verbrauch des Laufs", "",
            f"{zahl(len(laeufe))} Portionen, kein Aufruf fehlgeschlagen. {komma(summe('eingabe') / 1e6)} Mio. Token Eingabe "
            f"(davon {komma(summe('eingabe_zwischengespeichert') / 1e6)} Mio. aus dem Zwischenspeicher des Anbieters), "
            f"{komma(summe('ausgabe') / 1e6)} Mio. Token Ausgabe, {komma(summe('dauer_ms') / 3.6e6)} Stunden Rechenzeit in Summe "
            "bei rund neun Stunden Laufzeit."]
    ZIEL.mkdir(exist_ok=True)
    (ZIEL / "uebersicht.md").write_text("\n".join(aus) + "\n", encoding="utf-8")

    spalten = sorted({k for c in je.values() for k in c if ":" in k})
    tsv = ["gesetz\tabk\twoerter\tzeilen\tprivat\tstaat\tdritte\tfrist\t" + "\t".join(spalten)]
    for s in sorted(index):
        c = je.get(s, collections.Counter())
        tsv.append("\t".join(str(x) for x in ["bund/" + s, index[s]["abk"], woerter[s], c["alle"], c["privat"], c["staat"],
                                              c["dritte"], c["frist"]] + [c[k] for k in spalten]))
    (ZIEL / "zaehlung.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")
    print(f"{len(inv)} Zeilen, {dateien} Gesetze, {len(je)} mit Zeilen, {abgelehnt} verworfen, nur Papier {len(nur_papier)}")


def sha(text):
    return hashlib.sha1((SAAT + text).encode()).hexdigest()


def normtext(p, zitat, grenze=2200):
    g = json.loads((WURZEL / "daten" / "bund" / f"{slug(p)}.json").read_text("utf-8"))
    n = next((x for x in g["normen"] if x["id"] == p["ort"]), None)
    if n is None:
        return g, None, ""
    teile = [(f"({a['nr']}) " if a.get("nr") and not a.get("text", "").startswith(f"({a['nr']})") else "") + a.get("text", "")
             for a in n.get("absaetze", [])
             if not p.get("absatz") or str(a.get("nr") or "") == str(p["absatz"])]
    text = "\n".join(teile) or "\n".join(a.get("text", "") for a in n.get("absaetze", []))
    if len(text) > grenze:
        i = max(text.find(zitat[:40]), 0)
        a = max(0, i - grenze // 2)
        text = ("… " if a else "") + text[a:a + grenze] + " …"
    return g, n, text


def scheinzeilen(anzahl):
    index = json.loads((WURZEL / "daten" / "bund-index.json").read_text("utf-8"))
    aus = []
    for x in sorted(index, key=lambda x: sha("schein" + x["id"])):
        g = json.loads((WURZEL / "daten" / f"{x['id']}.json").read_text("utf-8"))
        for n in g["normen"]:
            for a in n.get("absaetze", []):
                m = SCHEIN.search(a.get("text", ""))
                if m and 60 < len(m.group(0).strip()) < 400 and n.get("status") == "geltend":
                    satz = m.group(0).strip()
                    aus.append({"ort": n["id"], "absatz": str(a.get("nr") or ""), "wer": "jeder", "wer_text": "",
                                "art": "handlung", "was": satz[:110], "zitat": satz, "id": "S-" + sha(satz)[:8]})
                    break
            else:
                continue
            break
        if len(aus) >= anzahl:
            return aus
    return aus


def stichprobe(ordner):
    inv, _, _ = lade()
    inv.sort(key=lambda p: sha(p["id"]))
    faelle = [dict(p, gruppe="zufall") for p in inv[:120]]
    gewaehlt = {p["id"] for p in faelle}
    for name, regel in (("pruefling", lambda p: PRUEFLING.search(p.get("wer_text", "") + " " + p["zitat"])),
                        ("anlage", lambda p: re.search(r"/(anlage|anhang)", p["ort"]))):
        faelle += [dict(p, gruppe=name) for p in [q for q in inv if regel(q) and q["id"] not in gewaehlt][:20]]
    faelle += [dict(p, gruppe="schein") for p in scheinzeilen(12)]
    faelle.sort(key=lambda p: sha("misch" + p["id"]))
    ordner.mkdir(parents=True, exist_ok=True)
    fertig = []
    for p in faelle:
        g, n, text = normtext(p, p["zitat"])
        if n is None or not text:
            continue
        p["fall"] = len(fertig) + 1
        p["_kopf"] = f"{g.get('abk') or g['titel']} {n.get('bez') or ''} {n.get('titel') or ''}".strip()
        p["_text"] = text
        fertig.append(p)
    for i in range(0, len(fertig), JE_PAKET):
        teil = fertig[i:i + JE_PAKET]
        stuecke = [AUFTRAG.format(n=len(teil))]
        for p in teil:
            stuecke.append(f"### Fall {p['fall']}: {p['_kopf']}\n"
                           f"Zeile: Adressat {p['wer']}" + (f" („{p['wer_text']}“)" if p.get("wer_text") else "") +
                           f", Art {p['art']}. {p['was']}\nZitat der Zeile: „{p['zitat']}“\n\nText der Vorschrift"
                           + (f", Absatz {p['absatz']}" if p.get("absatz") else "") + f":\n{p['_text']}\n")
        (ordner / f"paket-{i // JE_PAKET + 1:02d}.md").write_text("\n".join(stuecke), encoding="utf-8")
    for p in fertig:
        p.pop("_text"), p.pop("_kopf")
    (ordner / "schluessel.json").write_text(json.dumps(fertig, ensure_ascii=False, indent=1), encoding="utf-8")
    print(len(fertig), "Fälle,", (len(fertig) + JE_PAKET - 1) // JE_PAKET, "Pakete:", dict(collections.Counter(p["gruppe"] for p in fertig)))


def werten(ordner):
    faelle = {p["fall"]: p for p in json.loads((ordner / "schluessel.json").read_text("utf-8"))}
    tab, neben, zeilen = collections.defaultdict(collections.Counter), collections.defaultdict(collections.Counter), []
    for d in sorted(ordner.glob("gemini-*.json")):
        for u in json.loads(d.read_text("utf-8")):
            p = faelle.get(u.get("fall"))
            if p:
                tab[p["gruppe"]][u.get("urteil")] += 1
                if u.get("urteil") != "keine_pflicht":
                    neben[p["gruppe"]]["adressat_falsch"] += u.get("adressat") == "falsch"
                    neben[p["gruppe"]]["art_falsch"] += u.get("art") == "falsch"
                zeilen.append({**p, **u})
    with (ordner / "urteile.jsonl").open("w", encoding="utf-8") as aus:
        for z in sorted(zeilen, key=lambda z: z["fall"]):
            aus.write(json.dumps(z, ensure_ascii=False) + "\n")
    print("| Gruppe | Fälle | Pflicht | Grenzfall | keine Pflicht | Adressat falsch | Art falsch |\n| --- | ---: | ---: | ---: | ---: | ---: | ---: |")
    for g in ("zufall", "pruefling", "anlage", "schein"):
        t = tab[g]
        print(f"| {g} | {sum(t.values())} | {t['pflicht']} | {t['grenzfall']} | {t['keine_pflicht']} | "
              f"{neben[g]['adressat_falsch']} | {neben[g]['art_falsch']} |")
    print(len(zeilen), "von", len(faelle), "Fällen beurteilt")


if __name__ == "__main__":
    befehl = sys.argv[1]
    if befehl == "auswerten":
        auswerten()
    elif befehl == "stichprobe":
        stichprobe(Path(sys.argv[2]).resolve())
    else:
        werten(Path(sys.argv[2]).resolve())
