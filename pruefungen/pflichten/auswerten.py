#!/usr/bin/env python3
"""Wertet inventar/*.jsonl aus: Zählung je Gesetz, Art, Adressat und Form; Pflichten je Schritt der Fallstudie Bau.

Aufruf: python3 auswerten.py   (schreibt uebersicht.md, zaehlung.tsv, lebenslage-bau.md)
"""
import collections
import json
from pathlib import Path

HIER = Path(__file__).resolve().parent
WURZEL = HIER.parent.parent
PRIVAT = ("buerger", "unternehmen", "jeder")
STAAT = ("behoerde", "gemeinde")


def zahl(n):
    return f"{n:,}".replace(",", ".")


def komma(x):
    return f"{x:.1f}".replace(".", ",")


def lade_inventar():
    zeilen = []
    for datei in sorted((HIER / "inventar").glob("*.jsonl")):
        if datei.name.endswith(".abgelehnt.jsonl"):
            continue
        for z in datei.read_text(encoding="utf-8").splitlines():
            if z.strip():
                zeilen.append(json.loads(z))
    return zeilen


def gesetz_von(ort):
    return "/".join(ort.split("/")[:2])


def main():
    inv = lade_inventar()
    gesetze = sorted({gesetz_von(p["ort"]) for p in inv})
    kopf = {}
    for gid in gesetze:
        g = json.loads((WURZEL / "daten" / f"{gid}.json").read_text(encoding="utf-8"))
        w = sum(len(a.get("text", "").split()) for n in g["normen"] if n.get("status") == "geltend"
                for a in n.get("absaetze", []) if not a.get("weggefallen"))
        normen = sum(1 for n in g["normen"] if n.get("status") == "geltend")
        kopf[gid] = {"abk": g.get("abk"), "titel": g.get("titel"), "woerter": w, "normen": normen,
                     "bez": {n["id"]: (n.get("bez") or "") + " " + (n.get("titel") or "") for n in g["normen"]}}
    abgelehnt = sum(len([z for z in d.read_text(encoding="utf-8").splitlines() if z.strip()])
                    for d in (HIER / "inventar").glob("*.abgelehnt.jsonl"))

    je_gesetz = collections.defaultdict(collections.Counter)
    for p in inv:
        c = je_gesetz[gesetz_von(p["ort"])]
        c["alle"] += 1
        c["wer:" + p["wer"]] += 1
        c["art:" + p["art"]] += 1
        c["privat" if p["wer"] in PRIVAT else "staat" if p["wer"] in STAAT else "dritte"] += 1
        if p.get("frist"):
            c["frist"] += 1
        for f in p.get("form", []):
            c["form:" + f] += 1

    aus = ["# Pflichteninventar: Übersicht", "",
           f"Erzeugt von `auswerten.py` aus `inventar/`. {zahl(len(inv))} Pflichten und Verfahrensschritte in "
           f"{len(gesetze)} Gesetzen, {zahl(abgelehnt)} weitere Zeilen ohne auffindbares Zitat verworfen. "
           "Eine Lesung durch ein Sprachmodell, Zitat maschinell geprüft. Kein Rechtsrat.", "",
           "## Je Gesetz", "",
           "| Gesetz | Wörter | Zeilen | je 1.000 Wörter | Private | Behörden und Gemeinden | Dritte | mit Frist |",
           "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    for gid in sorted(gesetze, key=lambda x: -je_gesetz[x]["alle"]):
        c, k = je_gesetz[gid], kopf[gid]
        aus.append(f"| {k['abk']} | {zahl(k['woerter'])} | {zahl(c['alle'])} | {komma(c['alle'] * 1000 / max(k['woerter'], 1))} | "
                   f"{zahl(c['privat'])} | {zahl(c['staat'])} | {zahl(c['dritte'])} | {zahl(c['frist'])} |")
    ges = collections.Counter()
    for c in je_gesetz.values():
        ges.update(c)
    woerter = sum(k["woerter"] for k in kopf.values())
    aus.append(f"| **Summe** | {zahl(woerter)} | {zahl(ges['alle'])} | {komma(ges['alle'] * 1000 / woerter)} | "
               f"{zahl(ges['privat'])} | {zahl(ges['staat'])} | {zahl(ges['dritte'])} | {zahl(ges['frist'])} |")

    aus += ["", "## Nach Art und Adressat", "", "| Art | alle | Bürger | Unternehmen | jeder | Behörde | Gemeinde | Dritte |",
            "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    kreuz = collections.Counter((p["art"], p["wer"]) for p in inv)
    arten = collections.Counter(p["art"] for p in inv)
    for art, n in arten.most_common():
        aus.append(f"| {art} | {zahl(n)} | " + " | ".join(zahl(kreuz[(art, w)]) for w in
                   ("buerger", "unternehmen", "jeder", "behoerde", "gemeinde", "dritte")) + " |")

    aus += ["", "## Formvorgaben", "", "Zeilen, bei denen der Text eine Form nennt. Eine Zeile kann mehrere Formen tragen.", "",
            "| Form | Zeilen | davon Private |", "| --- | ---: | ---: |"]
    formen = collections.Counter(f for p in inv for f in p.get("form", []))
    formen_privat = collections.Counter(f for p in inv if p["wer"] in PRIVAT for f in p.get("form", []))
    for f, n in formen.most_common():
        aus.append(f"| {f} | {zahl(n)} | {zahl(formen_privat[f])} |")
    nur_papier = [p for p in inv if p["wer"] in PRIVAT and set(p.get("form", [])) & {"schriftlich", "unterschrift",
                  "persoenlich", "beglaubigt", "niederschrift"} and "elektronisch" not in p.get("form", [])]
    aus += ["", f"Pflichten Privater mit Papier- oder Präsenzform und ohne genannten elektronischen Weg: {zahl(len(nur_papier))}. "
            "Ob die Schriftform nach § 3a VwVfG, § 126a BGB oder § 87a AO elektronisch ersetzt werden darf, ist damit nicht gesagt."]

    aus += ["", "## Die 25 Normen mit den meisten Zeilen", "", "| Norm | Zeilen | Private | Behörden und Gemeinden |",
            "| --- | ---: | ---: | ---: |"]
    je_norm = collections.Counter(p["ort"] for p in inv)
    for ort, n in je_norm.most_common(25):
        priv = sum(1 for p in inv if p["ort"] == ort and p["wer"] in PRIVAT)
        staat = sum(1 for p in inv if p["ort"] == ort and p["wer"] in STAAT)
        aus.append(f"| {kopf[gesetz_von(ort)]['abk']} {kopf[gesetz_von(ort)]['bez'].get(ort, ort).strip()} | {n} | {priv} | {staat} |")
    (HIER / "uebersicht.md").write_text("\n".join(aus) + "\n", encoding="utf-8")

    tsv = ["gesetz\tabk\twoerter\tnormen\tzeilen\t" + "\t".join(sorted({k for c in je_gesetz.values() for k in c if ":" in k}))]
    spalten = tsv[0].split("\t")[5:]
    for gid in gesetze:
        c, k = je_gesetz[gid], kopf[gid]
        tsv.append("\t".join(str(x) for x in [gid, k["abk"], k["woerter"], k["normen"], c["alle"]] + [c[s] for s in spalten]))
    (HIER / "zaehlung.tsv").write_text("\n".join(tsv) + "\n", encoding="utf-8")

    # Fallstudie Bau: Pflichten je Schritt
    schritte = json.loads((WURZEL / "fallstudien" / "bauvorhaben" / "schritte.json").read_text(encoding="utf-8"))
    nach_ort = collections.defaultdict(list)
    for p in inv:
        nach_ort[p["ort"]].append(p)
    lb = ["# Lebenslage Bauvorhaben: was das Bundesrecht je Schritt verlangt", "",
          "Erzeugt von `auswerten.py`. Schritte und Normen aus `fallstudien/bauvorhaben/schritte.json` (Strang C), Pflichten aus "
          "`inventar/`. Gezählt sind nur die dort je Schritt genannten Bundesnormen; Landesrecht, Satzungen und technische "
          "Regeln fehlen. Eine Lesung, kein Rechtsrat.", ""]
    for name, sz in schritte["szenarien"].items():
        lb += [f"## {sz['titel']}", "", "| Schritt | Normen | Pflichten Privater | Schritte von Behörden und Gemeinden | mit Frist | mit Formvorgabe |",
               "| --- | ---: | ---: | ---: | ---: | ---: |"]
        gesehen, summe = set(), collections.Counter()
        einzel = []
        for s in sz["schritte"]:
            ps = [p for ort in s.get("normen", []) for p in nach_ort.get(ort, [])]
            priv = [p for p in ps if p["wer"] in PRIVAT]
            staat = [p for p in ps if p["wer"] in STAAT]
            lb.append(f"| {s['nr']} {s['titel']} | {len(s.get('normen', []))} | {len(priv)} | {len(staat)} | "
                      f"{sum(1 for p in ps if p.get('frist'))} | {sum(1 for p in ps if p.get('form'))} |")
            for p in ps:
                if p["id"] not in gesehen:
                    gesehen.add(p["id"])
                    summe["privat" if p["wer"] in PRIVAT else "staat" if p["wer"] in STAAT else "dritte"] += 1
            einzel.append((s, priv, staat))
        lb += ["", f"Ohne Doppelzählung: {summe['privat']} Pflichten Privater, {summe['staat']} Schritte von Behörden und Gemeinden.", ""]
        for s, priv, staat in einzel:
            if not priv and not staat:
                continue
            lb += [f"### {s['nr']} {s['titel']}", ""]
            for titel, liste in (("Private", priv), ("Behörden und Gemeinden", staat)):
                if liste:
                    lb.append(f"**{titel}**")
                    lb.append("")
                    for p in liste:
                        zusatz = "; ".join(x for x in (p.get("frist"), ", ".join(p.get("form", []))) if x)
                        lb.append(f"- {p['was']} ({p['ort']} Abs. {p['absatz'] or '–'}, {p['art']}" + (f"; {zusatz}" if zusatz else "") + ")")
                    lb.append("")
    (HIER / "lebenslage-bau.md").write_text("\n".join(lb) + "\n", encoding="utf-8")
    print(f"{len(inv)} Zeilen, {len(gesetze)} Gesetze, {abgelehnt} verworfen")


if __name__ == "__main__":
    main()
