#!/usr/bin/env python3
"""Baut je Thema eine Akte, an der der Stand der Rechtsprechung am Volltext bestimmt wird.

Aufruf: akten.py <gesetz> <Abkürzung> <lauf>      (liest <gesetz>/<lauf>/themen.json)

Eine Akte enthält den Wortlaut, die Fragen der Meldungen (ohne deren Zusammenfassungen),
die jüngsten Entscheidungen des Themas im Volltext der Gründe, die Belegstellen der
älteren, dazu aus dem ganzen Bestand: Randnummern, in denen ein Gericht eine frühere
Linie ausdrücklich aufgibt (Wendesignale), und spätere Bezugnahmen auf die Entscheidungen
des Themas. Die Auswahl ist rein mechanisch. Die Akten liegen nicht in Git.
"""
import csv
import json
import re
import sys
from pathlib import Path

import zuordnen as z

VOLL = 3              # so viele jüngste Entscheidungen im Volltext der Gründe
VOLL_ZEICHEN = 45000  # darüber nur Randnummern, die den Paragrafen nennen, samt Nachbarn
BEZUG = 8             # spätere Bezugnahmen je Akte
STELLE = 6            # jüngere Fundstellen derselben Stelle je Akte
RN_ZEICHEN = 2500
AUFGABE = re.compile(
    r"nicht (?:mehr |länger |weiter )?fest(?:ge)?halten|h[äa]lt (?:der Senat|er)[^.]{0,80}nicht"
    r"(?: mehr| länger| weiter)? fest|(?:daran|hieran) (?:hält|halte) (?:der Senat|er)[^.]{0,40}nicht"
    r"|gibt der Senat[^.]{0,120} auf\b|unter Aufgabe|aufgegeben"
    r"|Aufgabe (?:der|seiner|dieser) (?:bisherigen |früheren |ständigen |entgegenstehenden )?(?:Rechtsprechung|Rspr|Surrogat)"
    r"|Rechtsprechungsänderung|Änderung (?:der|seiner) Rechtsprechung")
GRUENDE = ("Entscheidungsgründe", "Gründe")


def kurz(text, grenze=RN_ZEICHEN):
    return text if len(text) <= grenze else text[:grenze] + " […]"


def main():
    gesetz, abk, lauf = sys.argv[1], sys.argv[2], sys.argv[3]
    ordner = z.WURZEL / "pruefungen" / "rechtsprechung" / gesetz
    themen = json.loads((ordner / lauf / "themen.json").read_text())
    meldungen = {}
    for zeile in (ordner / lauf / "meldungen.jsonl").read_text().splitlines():
        m = json.loads(zeile)
        meldungen[m["_kennzeichen"]] = m
    ent = {r["kennung"]: r for r in csv.DictReader((ordner / "entscheidungen.tsv").open(), delimiter="\t")}
    recht = json.loads((z.WURZEL / "daten" / "bund" / f"{gesetz}.json").read_text())
    wortlaut = {}
    for n in recht["normen"]:
        m = re.match(r"§\s*(\d+[a-z]?)$", n["bez"])
        if m:
            wortlaut[m.group(1)] = f"{n['bez']} {n.get('titel') or ''}\n" + "\n".join(
                (f"({a['nr']}) " if a.get("nr") else "") + a["text"] for a in n["absaetze"])
    texte = {}
    for k, r in ent.items():
        _, abschnitte, rns, _ = z.lies(z.ABLAGE / f"{r['dokumentnummer']}.xml", abk)
        texte[k] = (abschnitte, rns)

    def az(k):
        return re.sub(r"\s*\([A-Z]\)$", "", ent[k]["aktenzeichen"])

    def kopf(k):
        r = ent[k]
        return f"{k} · {r['gericht']} {r['spruchkoerper']}, {r['art']} vom {r['datum']}, {r['aktenzeichen']}"

    ziel = ordner / "akten"
    ziel.mkdir(exist_ok=True)
    groessen = []
    for t in themen:
        para = re.match(r"§\s*(\d+[a-z]?)", t["paragraf"]).group(1)
        eigene = sorted({e["kennung"] for e in t["entscheidungen"]}, key=lambda k: ent[k]["datum"])
        zl = [f"# Akte {t['nr']} · {t['paragraf']} · {t['thema']}", "", "## Wortlaut", wortlaut.get(para, ""), ""]
        zl.append("## Fragen der Meldungen (Zusammenfassungen weggelassen)")
        for kz in t["meldungen"]:
            m = meldungen[kz]
            zl.append(f"- {kz}: {m['frage']} Stelle im Gesetz: „{m['wortlaut_zitat']}“")
        zl += ["", "## Entscheidungen des Themas nach Datum"]
        for k in eigene:
            zl.append(f"- {kopf(k)}")
            for satz in texte[k][0].get("Leitsatz", []):
                zl.append(f"  Leitsatz: {satz}")
        voll = eigene[-VOLL:]
        zl += ["", "## Jüngste Entscheidungen des Themas, Gründe"]
        for k in reversed(voll):
            rns = [(nr, text) for nr, (name, text) in texte[k][1].items() if name in GRUENDE]
            hinweis = ""
            if sum(len(x) for _, x in rns) > VOLL_ZEICHEN:
                treffer = {i for i, (_, text) in enumerate(rns) if any(para in f for f in z.fundstellen(text, abk))}
                nimm = sorted(treffer | {i + 1 for i in treffer if i + 1 < len(rns)})
                rns = [rns[i] for i in nimm]
                hinweis = f" (Auszug: nur Randnummern, die § {para} {abk} nennen, und die jeweils folgende)"
            zl.append(f"### {kopf(k)}{hinweis}")
            zl += [f"Rn. {nr}: {text}" for nr, text in rns]
            zl.append("")
        zl.append("## Belegstellen der älteren Entscheidungen des Themas")
        for k in eigene:
            if k in voll:
                continue
            zitate = [z.glatt(b["zitat"]) for kz in t["meldungen"] for b in meldungen[kz]["belege"] if b["kennung"] == k]
            for nr, (name, text) in texte[k][1].items():
                if any(zt[:80] in text for zt in zitate):
                    zl.append(f"{k} ({ent[k]['datum']}) Rn. {nr}: {kurz(text)}")
        zl += ["", "## Wendesignale: Randnummern, in denen ein Gericht eine frühere Linie aufgibt"]
        eigene_az = {az(k): k for k in eigene}
        fertig = set()
        for k in sorted(ent, key=lambda k: ent[k]["datum"]):
            for nr, (name, text) in texte[k][1].items():
                if name not in GRUENDE or not AUFGABE.search(text):
                    continue
                nennt = [a for a, quelle in eigene_az.items() if a in text and quelle != k]
                if nennt or k in eigene:
                    fertig.add((k, nr))
                    zl.append(f"{k} ({ent[k]['datum']}, {ent[k]['aktenzeichen']}) Rn. {nr}: {kurz(text)}")
        zl += ["", "## Spätere Bezugnahmen aus Entscheidungen außerhalb des Themas"]
        bezug = []
        juengste = ent[eigene[0]]["datum"]
        for k in ent:
            if k in eigene or ent[k]["datum"] <= juengste:
                continue
            for nr, (name, text) in texte[k][1].items():
                if name in GRUENDE and (k, nr) not in fertig and any(a in text for a in eigene_az) \
                        and any(para in f for f in z.fundstellen(text, abk)):
                    bezug.append((ent[k]["datum"], k, nr, text))
        gesehen = set()
        for datum, k, nr, text in sorted(bezug, reverse=True):
            if k in gesehen:
                continue
            gesehen.add(k)
            zl.append(f"{k} ({datum}, {ent[k]['aktenzeichen']}) Rn. {nr}: {kurz(text)}")
            if len(gesehen) == BEZUG:
                break
        # Jüngere Entscheidungen außerhalb des Themas, die dieselbe Stelle des Gesetzes nennen
        stelle = re.escape(t["paragraf"]).replace(r"\ ", r"\s*").replace("Satz", r"(?:Satz|S\.)")
        genau = re.compile(stelle + r"(?![\d.])[^.;§]{0,60}?" + re.escape(abk))
        zl += ["", f"## Jüngere Fundstellen zu {t['paragraf']} aus Entscheidungen außerhalb des Themas"]
        neuer = sorted((k for k in ent if k not in eigene and k not in gesehen and ent[k]["datum"] > ent[eigene[-1]]["datum"]),
                       key=lambda k: ent[k]["datum"], reverse=True)
        zahl = 0
        for k in neuer:
            treffer = [(nr, text) for nr, (name, text) in texte[k][1].items() if name in GRUENDE and genau.search(text)]
            if treffer:
                zahl += 1
                for nr, text in treffer[:2]:
                    zl.append(f"{k} ({ent[k]['datum']}, {ent[k]['aktenzeichen']}) Rn. {nr}: {kurz(text)}")
            if zahl == STELLE:
                break
        inhalt = "\n".join(zl) + "\n"
        (ziel / f"{t['nr']}.md").write_text(inhalt)
        groessen.append((t["nr"], len(inhalt)))
    print(f"{len(groessen)} Akten, zusammen {sum(g for _, g in groessen)} Zeichen, "
          f"größte {max(groessen, key=lambda g: g[1])}, kleinste {min(groessen, key=lambda g: g[1])}")


if __name__ == "__main__":
    main()
