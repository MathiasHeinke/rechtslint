"""Strang E: Größentabelle je Gesetz, Befunde Q01 und Q02.

Aufruf aus der Projektwurzel:  python3 pruefungen/groessen/pruefen.py
Eingabe: daten/bund/*.json (Strang A). Ausgabe:
  pruefungen/groessen/tabelle/<gesetz>.jsonl   (nicht im Git)
  pruefungen/groessen/uebersicht.md
  befunde/Q01.jsonl, befunde/Q02.jsonl
"""

import collections
import glob
import json
import os
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))
sys.path.insert(0, HIER)
sys.path.insert(0, WURZEL)

from groessen import groessen, saetze, RE_DATUM  # noqa: E402
from rechtslint.befunde import beleg, zitat  # noqa: E402

VERGLEICHBAR = ("geld", "prozent", "menge", "dauer", "anzahl", "alter", "anteil")
# Ganzzahlige Bereiche: Cent, ganze Tage, Köpfe, vollendete Lebensjahre
GANZZAHLIG = {("geld", "EUR"), ("alter", "Lebensjahr"), ("datum", "Tag")}
DAUER_BASIS = {"Woche": ("Tag", 7), "Jahr": ("Monat", 12)}
OBEN = ("<", "<=")
UNTEN = (">", ">=")


def ganzzahlig(g):
    return (g["art"], g["einheit"]) in GANZZAHLIG or g["art"] == "anzahl" or \
        (g["art"] == "dauer" and g["einheit"] in ("Tag", "Kalendertag", "Werktag", "Arbeitstag"))


def tageszahl(iso):
    import datetime
    j, m, t = iso.split("-")
    try:
        return datetime.date(int(j), int(m), int(t)).toordinal()
    except ValueError:
        return None


def vergleichswert(g, w=None):
    """Wert und Einheit so, dass Wochen/Tage und Jahre/Monate vergleichbar sind."""
    w = g["wert"] if w is None else w
    e = g["einheit"]
    if g["art"] == "dauer" and e in DAUER_BASIS:
        e2, f = DAUER_BASIS[e]
        return w * f, e2
    return w, e


def kurz(g):
    w = g["wert"]
    if g["art"] == "geld":
        w = w / 100
    d = {"art": g["art"], "wert": w, "einheit": g["einheit"], "zeichen": g["zeichen"], "roh": g["roh"]}
    if g.get("wert2") is not None:
        d["wert2"] = g["wert2"] / 100 if g["art"] == "geld" else g["wert2"]
    if g.get("bezug"):
        d["bezug"] = g["bezug"]
    return d


# ---------------------------------------------------------------- Q01

RELATIV = ("frühestens", "spätestens", "innerhalb", "binnen", "nach", "vor", "seit", "längstens")
RELATIV_STAFFEL = ("frühestens", "spätestens", "innerhalb", "binnen", "längstens")  # Fristen ab einem Ereignis, keine Stufen
RE_STAFFELZEILE = re.compile(r"^\s*(?:\(?\d+(?:\.\d+)*[.)]|[a-z]{1,3}\)|[–—-]|\|)")
RE_FASSUNG = re.compile(r"^\s*(?:geltende|anzuwendende|gültige|maßgebende|bestehende)")
RUNDUNG = re.compile(r"(?:volle[n]?|ganze[n]?) (?:Euro|Cent)|(?:ab|auf)gerundet|zu runden|gerundet")

RE_JAHRSPANNE = re.compile(
    r"(?:Jahre|Kalenderjahre|Haushaltsjahre|Wirtschaftsjahre|Veranlagungszeiträume|Zeitraum|Zeit|von|vom)\s+"
    r"((?:19|20)\d\d)\s*(?:bis|-|–)\s*(?:einschließlich\s+)?((?:19|20)\d\d)(?!\d)")


def q01_absatz(text, gs, rundung=False):
    """Kandidaten in einem Absatz. Liefert (regel, g1, g2|None, hinweis)."""
    out = []
    # R1: Intervall mit Untergrenze über Obergrenze
    for g in gs:
        if g["zeichen"] == "intervall" and g["art"] in VERGLEICHBAR and g["wert"] > g["wert2"] \
                and g.get("wort") != "strich" and not re.match(r"(?:von\s+|zwischen\s+)?(?:unter|über|mehr als|weniger als|größer|kleiner)", g["roh"]) \
                and not re.search(r"(?:unter|über|größer|kleiner|mehr als|weniger als|als)\s*$", text[max(0, g["von"] - 15):g["von"]]) \
                and not re.match(r"\s*(?:vor|nach)\b", text[g["bis"]:g["bis"] + 6]):
            out.append(("intervall-umgekehrt", g, None, "von-Wert größer als bis-Wert"))
    # R2: Datumsspanne „vom D1 bis (zum) D2“ mit D2 vor D1
    datum = [g for g in gs if g["art"] == "datum" and g["zeichen"] != "zitat"]
    for a, b in zip(datum, datum[1:]):
        zwischen = text[a["bis"]:b["von"]]
        if a["satz"] == b["satz"] and re.fullmatch(r"\s*(?:,\s*)?(?:bis|und)\s*(?:zum|einschließlich|zu dem|dem)?\s*", zwischen) \
                and re.search(r"(?:vom|von|ab|zwischen dem|seit dem|seit|Zeit vom|beginnend am|ab dem)\s*$", text[max(0, a["von"] - 20):a["von"]]) \
                and not a["wert"].startswith("-") and not b["wert"].startswith("-"):
            ta, tb = tageszahl(a["wert"]), tageszahl(b["wert"])
            if ta and tb and tb < ta:
                out.append(("datum-umgekehrt", a, b, "Enddatum vor Anfangsdatum"))
    for m in RE_JAHRSPANNE.finditer(text):
        if int(m.group(2)) < int(m.group(1)):
            g = dict(art="datum", wert=m.group(1), wert2=m.group(2), einheit="Jahr", zeichen="intervall",
                     von=m.start(1), bis=m.end(2), roh=m.group(0), satz=0, bezug="")
            out.append(("jahre-umgekehrt", g, None, "Endjahr vor Anfangsjahr"))
    # R3: Mindest- über Höchstwert im selben Satz, unmittelbar verbunden („mindestens X und höchstens Y“)
    for a, b in zip(gs, gs[1:]):
        if a["art"] not in VERGLEICHBAR or b["art"] != a["art"] or a["satz"] != b["satz"]:
            continue
        if a["zeichen"] not in OBEN + UNTEN or b["zeichen"] not in OBEN + UNTEN:
            continue
        if (a["zeichen"] in OBEN) == (b["zeichen"] in OBEN):
            continue
        zwischen = text[a["bis"]:b["von"]]
        if len(zwischen) > 60 or not re.search(r"\b(?:und|jedoch|aber)\b|,", zwischen) \
                or re.search(r"\boder\b|von denen|davon|wobei|jeweils|\bje\b", zwischen):
            continue
        # Widerspruch nur, wenn die Untergrenze zuerst steht („mindestens X und höchstens Y“);
        # „bis X … ab Y“ mit Y > X ist eine Staffel
        if a["zeichen"] not in UNTEN:
            continue
        # Zeitpunkte relativ zu einem Ereignis („frühestens sechs Monate und spätestens drei Monate vor“)
        if any(x.get("wort", "").startswith(RELATIV) or re.match(r"\s*(?:vor|nach)\b", text[x["bis"]:x["bis"] + 6])
               for x in (a, b)):
            continue
        if not a["bezug"] or a["bezug"] != b["bezug"]:
            continue
        va, ea = vergleichswert(a)
        vb, eb = vergleichswert(b)
        if ea != eb:
            continue
        lo, hi = (a, b) if a["zeichen"] in UNTEN else (b, a)
        vlo, vhi = (va, vb) if lo is a else (vb, va)
        if vlo > vhi:
            out.append(("grenzen-widersprechen", lo, hi, "Untergrenze über Obergrenze"))
    # R4: Staffel mit Lücke oder Überlappung an der Stufengrenze
    out += staffel(text, gs, rundung)
    return out


def _schritt(g, w):
    """Kleinste Einheit an der Stufengrenze: ganzzahlig 1, sonst letzte Dezimalstelle."""
    if ganzzahlig(g):
        return 1
    return None


NORM_ZAHL = re.compile(r"\d[\d .,]*|\b(?:bis|zu|von|über|unter|ab|mehr|weniger|als|größer|kleiner|und|einschließlich)\b|"
                       r"\b(?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)\b")
EREIGNIS_STOP = {"dem", "den", "der", "die", "das", "des", "und", "oder", "sind", "ist", "wird", "werden", "wurden", "wurde",
                 "worden", "haben", "hat", "nach", "vor", "bis", "zum", "auch", "noch", "nicht", "eines", "einer", "einem",
                 "eine", "ein", "jahres", "jahr", "sowie", "dieser", "diesem", "dieses", "gilt", "gelten", "soweit", "wenn"}


RUNDUNG_TITEL = []  # Titelreste von Gesetzen mit Rundungsregel („über die Alterssicherung der Landwirte“)


def titel_mit_rundung(text):
    return any(t in text for t in RUNDUNG_TITEL)


def aehnlich(x, y):
    """Ähnlichkeit zweier Zeilen ohne Zahlen und Grenzwörter (0 bis 1)."""
    import difflib
    nx = " ".join(NORM_ZAHL.sub(" ", x.lower()).split())
    ny = " ".join(NORM_ZAHL.sub(" ", y.lower()).split())
    return difflib.SequenceMatcher(None, nx, ny).ratio()


def ereignis(text, g):
    """Inhaltswörter direkt nach einem Datum („… erhoben werden“ → {erhoben})."""
    nach = RE_DATUM.sub(" ", text[g["bis"]:g["bis"] + 80])
    nach = re.split(r"[,;:]|\.\s+(?=[A-ZÄÖÜ])", nach)[0][:45]
    woerter = [w.lower()[:7] for w in re.findall(r"[A-Za-zÄÖÜäöüß]{4,}", nach) if w.lower()[:7] not in EREIGNIS_STOP]
    return set(woerter[:1])


def staffel(text, gs, rundung=False):
    """Benachbarte Stufen derselben Größe: obere Grenze von Stufe k, untere von Stufe k+1.

    Eine Stufe ist eine Bedingung mit Grenze (<, <=, >, >=, Intervall). Geprüft
    werden nur aufeinanderfolgende Bedingungen derselben Art und Einheit, deren
    Grenzwerte gleich sind oder um genau einen Schritt auseinanderliegen. Größere
    Abstände sind verschiedene Schwellen, kein Stufenpaar.
    """
    out = []
    segmente = saetze(text)
    tabelle = " | " in text
    bed = [g for g in gs if g["art"] in VERGLEICHBAR + ("datum",) and g["zeichen"] in OBEN + UNTEN + ("intervall",)
           and not (g["art"] == "datum" and (g["wert"].startswith("-") or g.get("ungueltig")
                                              or RE_FASSUNG.match(text[g["bis"]:g["bis"] + 20])))
           # absteigend geschriebene Intervalle („100 % bis 91 %“) und Zeitpunkte relativ zu einem Ereignis
           and not (g["zeichen"] == "intervall" and g["art"] != "datum" and g["wert"] > g["wert2"])
           # Gebührenrahmen als letzte Tabellenzelle („| 200 bis 500 EUR“ am Zeilenende) sind Werte, keine Stufen
           and not (g["zeichen"] == "intervall" and g["art"] == "geld" and re.search(r"\|\s*$", text[max(0, g["von"] - 3):g["von"]])
                    and re.match(r"\s*(?:\n|$)", text[g["bis"]:]))
           and not (g["art"] != "datum" and (g.get("wort", "").startswith(RELATIV_STAFFEL)
                                             or re.match(r"\s*(?:vor|nach)\b", text[g["bis"]:g["bis"] + 6])))]
    for a, b in zip(bed, bed[1:]):
        if a["art"] != b["art"] or a["einheit"] != b["einheit"]:
            continue
        # absteigend geschrieben („nach dem X … vor dem X“): Rollen tauschen
        if a["zeichen"] in UNTEN and b["zeichen"] in OBEN:
            a, b = b, a
        # Stufenpaar nur in Staffelform: im selben Satz dicht beieinander oder in benachbarten
        # Listen- oder Tabellenzeilen
        if b["satz"] == a["satz"]:
            zw = text[a["bis"]:b["von"]]
            if len(zw) > 80 or not re.search(r"\b(?:und|oder|sowie)\b|,|;", zw):
                continue
        else:
            if b["satz"] - a["satz"] > 3:
                continue
            za = text[segmente[a["satz"]][0]:segmente[a["satz"]][1]]
            zb = text[segmente[b["satz"]][0]:segmente[b["satz"]][1]]
            if not (tabelle or a["art"] == "datum" or aehnlich(za, zb) >= 0.6):
                continue
            if tabelle and len(za) > 25 and len(zb) > 25 and aehnlich(za, zb) < 0.5:
                continue
        # Stichtage: beide Grenzen müssen dasselbe Ereignis betreffen („erhoben“ … „erhoben“)
        if a["art"] == "datum" and not ereignis(text, a) & ereignis(text, b):
            continue
        # obere Grenze von a
        if a["zeichen"] == "intervall":
            hi, hi_inkl = a["wert2"], "unter" not in a.get("wort", "")
        elif a["zeichen"] in OBEN:
            hi, hi_inkl = a["wert"], a["zeichen"] == "<="
        else:
            continue
        # untere Grenze von b
        if b["zeichen"] == "intervall":
            lo, lo_inkl = b["wert"], not re.search(r"(?:über|mehr als|größer als|größer|oberhalb)\s*$", text[max(0, b["von"] - 14):b["von"]])
            if re.match(r"(?:von\s+)?(?:über|mehr als|größer|oberhalb)", b["roh"]):
                lo_inkl = False
        elif b["zeichen"] in UNTEN:
            lo, lo_inkl = b["wert"], b["zeichen"] == ">="
        else:
            continue
        if a["art"] == "datum":
            hi, lo = tageszahl(hi), tageszahl(lo)
            if hi is None or lo is None:
                continue
        if ganzzahlig(a):
            hi_e = hi if hi_inkl else hi - 1
            lo_e = lo if lo_inkl else lo + 1
            if lo_e == hi_e:
                out.append(("staffel-ueberlappung", a, b, "Grenzwert gehört zu beiden Stufen"))
            elif lo_e == hi_e + 2:
                out.append(("staffel-luecke", a, b, "Grenzwert gehört zu keiner Stufe"))
            elif a["art"] == "geld" and not rundung and not titel_mit_rundung(text) \
                    and hi_e + 2 < lo_e <= hi_e + 101 and hi % 100 == 0 and lo % 100 == 0:
                out.append(("staffel-luecke-cent", a, b, "Beträge zwischen den vollen Euro gehören zu keiner Stufe"))
        else:
            if lo == hi and hi_inkl and lo_inkl:
                out.append(("staffel-ueberlappung", a, b, "Grenzwert gehört zu beiden Stufen"))
            elif lo == hi and not hi_inkl and not lo_inkl:
                out.append(("staffel-luecke", a, b, "Grenzwert gehört zu keiner Stufe"))
    return out


# ---------------------------------------------------------------- Q02

Q02_WORTE = ("mehr als", "über", "weniger als", "unter", "mindestens", "höchstens", "bis zu", "nicht mehr als",
             "nicht weniger als", "nicht unter", "nicht über", "oder mehr", "oder weniger", "und mehr", "und weniger",
             "übersteig", "überschreit", "nicht übersteig", "nicht überschreit", "unterschreit", "nicht unterschreit",
             "ab", "bis", "länger als", "kürzer als", "wenigstens", "maximal", "oberhalb", "unterhalb", "oder darüber",
             "oder darunter")


def q02_wort(w):
    w = w or ""
    return any(w == x or w.startswith(x + " ") or (x.endswith("t") and w.startswith(x)) for x in Q02_WORTE) \
        and not w.startswith(("bis zum", "bis zur", "ab dem", "bis einschließlich"))


def q02_gesetz(eintraege):
    """eintraege: (norm, absatz, text, g). Gruppiert nach Größe, Wert und Bezug."""
    gruppen = collections.defaultdict(list)
    for e in eintraege:
        g = e[3]
        # Fristen und Strafrahmen („mehr als einem Jahr“ / „mindestens einem Jahr“) mischen Ober- und
        # Untergrenzen verschiedener Regeln; in Runde 1 waren 11 von 13 Dauer-Kandidaten gewollt oder Lesefehler.
        if g["art"] not in VERGLEICHBAR or g["art"] == "dauer" or not g["bezug"] or g["zeichen"] not in OBEN + UNTEN or not q02_wort(g.get("wort")):
            continue
        w, ein = vergleichswert(g)
        richtung = "oben" if g["zeichen"] in OBEN else "unten"
        gruppen[(g["art"], ein, w, g["bezug"], richtung)].append(e)
    out = []
    for k, es in gruppen.items():
        streng = [e for e in es if e[3]["zeichen"] in ("<", ">")]
        weich = [e for e in es if e[3]["zeichen"] in ("<=", ">=")]
        # nur Paare aus verschiedenen Sätzen („90 Tage oder mehr als 90 Tage“ ist eine Größe)
        satz = lambda e: (e[0]["id"], e[1].get("nr"), e[3].get("satz"))
        if streng and weich and len({satz(e) for e in streng + weich}) > 1 \
                and not ({satz(e) for e in streng} == {satz(e) for e in weich} and len({satz(e) for e in streng}) == 1):
            out.append((k, streng, weich))
    return out


# ---------------------------------------------------------------- Lauf

def lauf(daten=os.path.join(WURZEL, "daten", "bund"), tabelle=os.path.join(HIER, "tabelle")):
    os.makedirs(tabelle, exist_ok=True)
    zaehl = collections.Counter()
    zeichen = collections.Counter()
    einheiten = collections.Counter()
    q01, q02 = [], []
    gesetze_mit = 0
    MIT_RUNDUNG = set()
    for pfad in glob.glob(os.path.join(daten, "*.json")):
        roh = open(pfad).read()
        if RUNDUNG.search(roh):
            MIT_RUNDUNG.add(os.path.basename(pfad)[:-5])
            m = re.search(r'"langtitel":\s*"(?:Gesetz|Verordnung)\s+(über [^"]{20,})"', roh) or \
                re.search(r'"titel":\s*"(?:Gesetz|Verordnung)\s+(über [^"]{20,})"', roh)
            if m:
                RUNDUNG_TITEL.append(m.group(1).split(" (")[0])
    for pfad in sorted(glob.glob(os.path.join(daten, "*.json"))):
        G = json.load(open(pfad))
        name = G["id"].split("/", 1)[1]
        # Rundungsregel im Gesetz selbst oder in einem Gesetz, auf das es verweist (ALG § 32 Abs. 2)
        rundung_gesetz = name in MIT_RUNDUNG
        zeilen = []
        eintraege = []
        for N in G["normen"]:
            if N.get("status") != "geltend":
                continue
            for A in N["absaetze"]:
                if A.get("weggefallen"):
                    continue
                gs, text = groessen(A["text"])
                for g in gs:
                    zaehl[g["art"]] += 1
                    zeichen[g["zeichen"]] += 1
                    einheiten[(g["art"], g["einheit"] if g["art"] != "anzahl" else "Zählnomen")] += 1
                    zeile = {"ort": N["id"], "absatz": A.get("nr"), **{k: g[k] for k in
                             ("satz", "von", "bis", "art", "wert", "wert2", "einheit", "zeichen", "roh", "bezug")}}
                    if g.get("ungueltig"):
                        zeile["ungueltig"] = True
                    zeilen.append(zeile)
                    eintraege.append((N, A, text, g))
                ziele = {v["ziel"].split("/")[1] for v in N.get("verweise", []) if v.get("ziel")}
                rundung = rundung_gesetz or bool(ziele & MIT_RUNDUNG)
                kandidaten = q01_absatz(text, gs, rundung)
                # Staffeln: ein Befund je Absatz und Regel, alle Stufenpaare in groessen
                gesammelt = collections.OrderedDict()
                for regel, a, b, hinweis in kandidaten:
                    schl = regel if regel.startswith("staffel") else (regel, a["von"], (b or a)["von"])
                    gesammelt.setdefault(schl, []).append((regel, a, b, hinweis))
                for paare in gesammelt.values():
                    regel, a, b, hinweis = paare[0]
                    von = min(a["von"], (b or a)["von"])
                    bis = max(a["bis"], (b or a)["bis"])
                    gr = []
                    for _, x, y, _ in paare:
                        gr.append(kurz(x))
                        if y:
                            gr.append(kurz(y))
                    q01.append({"code": "Q01", "ort": N["id"], "absatz": A.get("nr"),
                                "zitat": zitat(text, von, bis),
                                "stufe": "kandidat", "pruefstufe": "L2", "herkunft": "ungeprueft",
                                "beleg": beleg(G, N), "regel": regel, "notiz": hinweis, "vorschlag": "",
                                "groessen": gr, "paare": len(paare),
                                "schluessel": f"{N['id']}|{A.get('nr')}|{regel}|{a['roh']}|{(b or a)['roh']}"})
        if zeilen:
            gesetze_mit += 1
            with open(os.path.join(tabelle, name.replace("/", "_") + ".jsonl"), "w") as f:
                for z in zeilen:
                    f.write(json.dumps(z, ensure_ascii=False) + "\n")
        for k, streng, weich in q02_gesetz(eintraege):
            # Minderheit ist der Ort, Mehrheit die Gegenstelle
            minder, mehr = (streng, weich) if len(streng) <= len(weich) else (weich, streng)
            N, A, text, g = minder[0]
            N2, A2, text2, g2 = mehr[0]
            q02.append({"code": "Q02", "ort": N["id"], "absatz": A.get("nr"),
                        "zitat": zitat(text, g["von"], g["bis"]),
                        "stufe": "kandidat", "pruefstufe": "L2", "herkunft": "ungeprueft",
                        "beleg": beleg(G, N), "notiz": "", "vorschlag": "",
                        "gegenstelle": {"ort": N2["id"], "absatz": A2.get("nr"), "zitat": zitat(text2, g2["von"], g2["bis"]),
                                        "beleg": beleg(G, N2)},
                        "groessen": [kurz(g), kurz(g2)],
                        "anzahl": {g["zeichen"]: len(minder), g2["zeichen"]: len(mehr)},
                        "schluessel": f"{G['id']}|{k[0]}|{k[1]}|{k[2]}|{k[3]}|{k[4]}"})
    for code, liste in (("Q01", q01), ("Q02", q02)):
        liste.sort(key=lambda b: b["schluessel"])
        with open(os.path.join(WURZEL, "befunde", code + ".jsonl"), "w") as f:
            for i, b in enumerate(liste, 1):
                b = {"id": f"{code}-{i:06d}", **b}
                f.write(json.dumps(b, ensure_ascii=False) + "\n")
    return dict(zaehl=zaehl, zeichen=zeichen, einheiten=einheiten, q01=q01, q02=q02, gesetze=gesetze_mit)


ARTEN = {"datum": "Kalenderdatum", "dauer": "Frist, Dauer", "menge": "Menge mit Einheit", "geld": "Euro-Betrag",
         "prozent": "Prozent, Promille", "anteil": "Bruchteil", "anzahl": "Anzahl (Personen, Tiere …)",
         "altwaehrung": "DM, RM (nur markiert)", "alter": "Altersgrenze"}


def uebersicht(r, pfad=os.path.join(HIER, "uebersicht.md")):
    """Zählungen eines Laufs als Markdown; wird bei jedem Lauf neu geschrieben."""
    z = ["# Größen und Grenzen: Übersicht des letzten Laufs", "",
         f"Gesetze mit mindestens einer Größe: {r['gesetze']}. "
         f"Größen insgesamt: {sum(r['zaehl'].values())}.", "",
         "## Größen nach Art", "", "| Art | Anzahl |", "| --- | ---: |"]
    z += [f"| {ARTEN.get(k, k)} | {v} |" for k, v in r["zaehl"].most_common()]
    z += ["", "## Vergleichszeichen", "",
          "`=` heißt: Größe ohne Grenzwort. `zitat` heißt: Datum eines zitierten Gesetzes, keine Grenze.", "",
          "| Zeichen | Anzahl |", "| --- | ---: |"]
    z += [f"| `{k}` | {v} |" for k, v in r["zeichen"].most_common()]
    z += ["", "## Häufigste Einheiten", "", "| Art | Einheit | Anzahl |", "| --- | --- | ---: |"]
    z += [f"| {a} | {e} | {v} |" for (a, e), v in r["einheiten"].most_common(25)]
    z += ["", "## Kandidaten", "", f"- Q01: {len(r['q01'])}"]
    z += [f"  - {k}: {v}" for k, v in collections.Counter(b["regel"] for b in r["q01"]).most_common()]
    z += [f"- Q02: {len(r['q02'])}", "",
          "Alle Kandidaten sind ungeprüft (`stufe: kandidat`); Trefferquoten der Stichproben stehen in der README.", ""]
    with open(pfad, "w") as f:
        f.write("\n".join(z))


if __name__ == "__main__":
    r = lauf()
    uebersicht(r)
    print("Gesetze mit Größen:", r["gesetze"])
    print(r["zaehl"].most_common())
    print(r["zeichen"].most_common())
    print("Q01", len(r["q01"]), collections.Counter(b["regel"] for b in r["q01"]))
    print("Q02", len(r["q02"]))
