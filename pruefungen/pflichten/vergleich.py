#!/usr/bin/env python3
"""Vergleicht Lesevarianten an denselben Zufallsportionen wie gegenlesen.py.

Einheit des Vergleichs ist der anordnende Satz: (Norm, Absatz, Satz). Jede Zeile eines Lesers wird über ihr Zitat
einem Satz zugeordnet. Alle Sätze, die irgendein Leser nennt, kommen ohne Leserangabe und gemischt in
vergleich/einheiten.json. Ein Modell einer dritten Familie urteilt je Satz (vergleich/urteile.json: nr → ja, nein,
grenzfall). Daraus: Trefferquote und Vollständigkeit je Variante.

Aufruf: python3 vergleich.py lesen | python3 vergleich.py auswerten
"""
import collections
import json
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import gegenlesen
import lesen

HIER = Path(__file__).resolve().parent
ZIEL = HIER / "vergleich"
A2 = (HIER / "auftrag-2.md").read_text(encoding="utf-8")
NACHLESE = ("\n\n## Zweiter Durchgang\n\nEin erster Leser hat diesen Ausschnitt schon gelesen. Unter dem Ausschnitt steht, "
            "welche Stellen er erfasst hat. Gib nur Zeilen zurück, die fehlen: anordnende Sätze, die in der Liste nicht "
            "vorkommen. Wiederhole nichts. Fehlt nichts, gib eine leere Liste zurück.")
GESETZE = ["bund/estg", "bund/estdv-1955", "bund/ao-1977", "bund/solzg-1995", "bund/bbaug", "bund/baunvo", "bund/bimschg",
           "bund/bimschv-4-2026", "bund/bimschv-9", "bund/uvpg", "bund/bnatschg-2009", "bund/whg-2009", "bund/geg",
           "bund/vwvfg", "bund/rog-2008", "bund/eeg-2014", "bund/windbg"]
SATZGRENZE = re.compile(r"(?<=[a-zäöüß)\"“]{2}[.;])\s+(?=\d{0,3}[A-ZÄÖÜ„(])")


def probe():
    geladen, alle = {}, []
    for gid in GESETZE:
        g = geladen[gid] = lesen.lade(gid)
        alle += [(gid, nr, text) for nr, text in enumerate(lesen.portionen(g))]
    return geladen, random.Random(gegenlesen.SEED).sample(alle, 14)


def zweiter_durchgang(text, g, modell, erste):
    liste = "\n".join(f"- {p['ort']} [{p['absatz']}]: {p['zitat']}" for p in erste) or "- (nichts)"
    erg, _ = lesen.lies_portion(text + "\n\n---\nBereits erfasst:\n" + liste, g, modell, auftrag=A2 + NACHLESE)
    return erg


def varianten(gid, nr, text, g):
    """Liefert je Variante die Zeilen und den Verbrauch dieser Portion."""
    aus = {}
    s0, _ = lesen.lies_portion(text, g, "sonnet")
    aus["S0 Sonnet, erster Auftrag"] = (s0["pflichten"], s0)
    g0 = gegenlesen.lies_fremd(text, g, "gemini-4-neon-high", HIER / "gegenlesen" / "gemini-4-neon-high" / f"{gid.replace('/', '__')}__{nr}.json")
    aus["G0 Gemini, erster Auftrag"] = (g0.get("pflichten", []), {})
    for kurz, modell in (("S1 Sonnet", "sonnet"), ("O1 Opus", "opus"), ("H1 Haiku", "haiku")):
        e, _ = lesen.lies_portion(text, g, modell, auftrag=A2)
        aus[f"{kurz}, geschärfter Auftrag"] = (e["pflichten"], e)
        if modell == "sonnet":
            z = zweiter_durchgang(text, g, "sonnet", [p for p in e["pflichten"] if lesen.pruefe(p, g)])
            aus["S2 Sonnet, geschärft, zwei Durchgänge"] = (e["pflichten"] + z["pflichten"],
                                                             {k: (e.get(k) or 0) + (z.get(k) or 0) for k in ("eingabe", "ausgabe", "dauer_ms")})
    g1 = gegenlesen.lies_fremd(text, g, "gemini-4-neon-high", ZIEL / "gemini-auftrag-2" / f"{gid.replace('/', '__')}__{nr}.json", auftrag=A2)
    aus["G1 Gemini, geschärfter Auftrag"] = (g1.get("pflichten", []), {})
    return aus


def einheit(p, g):
    """(ort, absatz, satznummer) des Satzes, in dem das Zitat beginnt, samt Satztext; None bei falschem Zitat."""
    if not isinstance(p, dict) or not lesen.pruefe(p, g):
        return None
    norm = next(n for n in g["normen"] if n["id"] == p["ort"])
    absatz = next(a for a in norm["absaetze"] if (a.get("nr") or "") == p["absatz"] and lesen.glatt(p["zitat"]) in lesen.glatt(a["text"]))
    saetze = SATZGRENZE.split(absatz["text"])
    pos, lauf = lesen.glatt(absatz["text"]).find(lesen.glatt(p["zitat"])), 0
    for i, s in enumerate(saetze):
        lauf += len(lesen.glatt(s))
        if pos < lauf:
            return (p["ort"], p["absatz"], i), s
    return (p["ort"], p["absatz"], len(saetze) - 1), saetze[-1]


def sammeln():
    geladen, stichprobe = probe()
    with ThreadPoolExecutor(max_workers=5) as pool:
        ergebnisse = list(pool.map(lambda e: (e, varianten(e[0], e[1], e[2], geladen[e[0]])), stichprobe))
    funde = collections.defaultdict(set)          # variante → einheiten
    falsch = collections.Counter()                # variante → Zeilen mit falschem Zitat
    zeilen = collections.Counter()
    verbrauch = collections.defaultdict(collections.Counter)
    texte, hinweise = {}, collections.defaultdict(list)
    for (gid, nr, text), aus in ergebnisse:
        for name, (pflichten, v) in aus.items():
            for k in ("eingabe", "ausgabe", "dauer_ms"):
                verbrauch[name][k] += v.get(k) or 0
            for p in pflichten:
                zeilen[name] += 1
                e = einheit(p, geladen[gid])
                if e is None:
                    falsch[name] += 1
                    continue
                funde[name].add(e[0])
                texte[e[0]] = e[1]
                if p.get("was") and p["was"] not in hinweise[e[0]] and len(hinweise[e[0]]) < 3:
                    hinweise[e[0]].append(f"{p.get('wer')}/{p.get('art')}: {p['was']}")
    return funde, falsch, zeilen, verbrauch, texte, hinweise


def main():
    funde, falsch, zeilen, verbrauch, texte, hinweise = sammeln()
    ZIEL.mkdir(exist_ok=True)
    schluessel = sorted(texte)
    random.Random(gegenlesen.SEED).shuffle(schluessel)
    nummer = {k: i for i, k in enumerate(schluessel, 1)}
    if sys.argv[1:] == ["lesen"]:
        (ZIEL / "einheiten.json").write_text(json.dumps([{"nr": nummer[k], "ort": k[0], "absatz": k[1], "satz": texte[k][:1500],
                                             "gelesen_als": hinweise[k]} for k in schluessel], ensure_ascii=False, indent=1), "utf-8")
        print(len(schluessel), "Sätze;", {n: len(f) for n, f in funde.items()}, "falsche Zitate:", dict(falsch))
        return
    urteile = {}
    for datei in sorted(ZIEL.glob("urteile*.json")):
        for u in json.loads(datei.read_text(encoding="utf-8")):
            urteile[int(u["nr"])] = u["urteil"]
    gueltig = {k for k in schluessel if urteile.get(nummer[k]) == "ja"}
    grenz = {k for k in schluessel if urteile.get(nummer[k]) == "grenzfall"}
    funde["S0 + G0 vereinigt"] = funde["S0 Sonnet, erster Auftrag"] | funde["G0 Gemini, erster Auftrag"]
    funde["S1 + G1 vereinigt"] = funde["S1 Sonnet, geschärfter Auftrag"] | funde["G1 Gemini, geschärfter Auftrag"]
    funde["S1 + O1 vereinigt"] = funde["S1 Sonnet, geschärfter Auftrag"] | funde["O1 Opus, geschärfter Auftrag"]
    aus = [f"Sätze gesamt {len(schluessel)}, davon ja {len(gueltig)}, grenzfall {len(grenz)}, nein {len(schluessel) - len(gueltig) - len(grenz)}, "
           f"ohne Urteil {sum(1 for k in schluessel if nummer[k] not in urteile)}", "",
           "| Variante | Sätze | davon ja | Grenzfall | nein | Vollständigkeit | Zeilen | falsche Zitate | Eingabe | Ausgabe | Rechenzeit |",
           "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"]
    tab = {}
    for name in funde:
        f, v = funde[name], verbrauch.get(name, {})
        ja, gr = len(f & gueltig), len(f & grenz)
        tab[name] = {"saetze": len(f), "ja": ja, "grenzfall": gr, "nein": len(f) - ja - gr, "vollstaendigkeit": ja / max(len(gueltig), 1)}
        aus.append(f"| {name} | {len(f)} | {ja} | {gr} | {len(f) - ja - gr} | {ja * 100 / max(len(gueltig), 1):.0f} % | {zeilen.get(name, '')} | "
                   f"{falsch.get(name, 0) if name in zeilen else ''} | {v.get('eingabe') or ''} | {v.get('ausgabe') or ''} | "
                   f"{(str(round(v['dauer_ms'] / 1000)) + ' s') if v.get('dauer_ms') else ''} |")
    (ZIEL / "ergebnis.md").write_text("\n".join(aus) + "\n", "utf-8")
    (ZIEL / "ergebnis.json").write_text(json.dumps(tab, ensure_ascii=False, indent=1), "utf-8")
    print("\n".join(aus))


if __name__ == "__main__":
    main()
