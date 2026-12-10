"""Typisierte Größen aus deutschem Normtext (Stufe L2).

Zieht aus einem Absatz Geldbeträge, Dauern, Kalenderdaten, Altersgrenzen,
Prozentsätze, Mengen mit Einheit und Anzahlen, jeweils mit dem Vergleichszeichen
aus dem Wortlaut. Nur Standardbibliothek.

Eine Größe ist ein dict:
  art      geld | altwaehrung | dauer | datum | alter | prozent | menge | anzahl | anteil
  wert     Zahl in Basiseinheit (geld: Cent als int; datum: ISO-Text; sonst float)
  wert2    zweiter Wert bei Intervall (sonst None)
  einheit  normalisierte Einheit (EUR, Tag, Monat, kg, %, Arbeitnehmer …)
  zeichen  <, <=, >, >=, =, intervall, zitat (Datum in Fundstellenangabe)
  von, bis Zeichenpositionen im (normalisierten) Text
  roh      Wortlaut
  satz     Nummer des Satzes im Absatz (0-basiert)
  bezug    nächstes Bezugsnomen davor (für Q02), klein geschrieben
"""

import re

# ---------------------------------------------------------------- Zahlen

EINER = {
    "null": 0, "ein": 1, "eins": 1, "eine": 1, "einem": 1, "einen": 1, "einer": 1,
    "eines": 1, "zwei": 2, "drei": 3, "vier": 4, "fünf": 5, "sechs": 6, "sieben": 7,
    "acht": 8, "neun": 9, "zehn": 10, "elf": 11, "zwölf": 12, "dreizehn": 13,
    "vierzehn": 14, "fünfzehn": 15, "sechzehn": 16, "siebzehn": 17, "achtzehn": 18,
    "neunzehn": 19,
}
ZEHNER = {
    "zwanzig": 20, "dreißig": 30, "vierzig": 40, "fünfzig": 50, "sechzig": 60,
    "siebzig": 70, "achtzig": 80, "neunzig": 90,
}
HALBE = {"halb": 0.5, "halbe": 0.5, "halben": 0.5, "halbes": 0.5, "halbem": 0.5,
         "eineinhalb": 1.5, "anderthalb": 1.5, "zweieinhalb": 2.5, "dreieinhalb": 3.5,
         "viereinhalb": 4.5, "fünfeinhalb": 5.5}


def zahlwort(w):
    """Ausgeschriebene Grundzahl → int, sonst None. „vierundzwanzig“ → 24."""
    w = w.lower()
    if not w:
        return None
    if w in HALBE:
        return HALBE[w]
    if w in EINER:
        return EINER[w]
    if w in ZEHNER:
        return ZEHNER[w]
    if "tausend" in w:
        links, _, rechts = w.partition("tausend")
        l = zahlwort(links) if links else 1
        r = zahlwort(rechts) if rechts else 0
        if l is None or r is None:
            return None
        return l * 1000 + r
    if "hundert" in w:
        links, _, rechts = w.partition("hundert")
        l = zahlwort(links) if links else 1
        r = zahlwort(rechts) if rechts else 0
        if l is None or r is None:
            return None
        return l * 100 + r
    if "und" in w:
        e, _, z = w.partition("und")
        if e in EINER and z in ZEHNER:
            return (1 if e.startswith("ein") else EINER[e]) + ZEHNER[z]
    return None


ORDINAL_SONDER = {"er": 1, "drit": 3, "sieb": 7, "ach": 8, "siebent": 7}


def ordnungswort(w):
    """„achtzehnten“ → 18, „ersten“ → 1, sonst None."""
    w = w.lower()
    for suf in ("ten", "tem", "ter", "tes", "te", "sten", "stem", "ster", "stes", "ste"):
        if w.endswith(suf):
            basis = w[: -len(suf)]
            if basis in ORDINAL_SONDER:
                return ORDINAL_SONDER[basis]
            n = zahlwort(basis)
            if isinstance(n, int) and n > 0 and basis not in ("ein", "eine", "einen", "einem", "einer", "eines"):
                return n
    return None


# Ziffernzahl: Tausenderpunkt oder Tausenderleerzeichen, Dezimalkomma.
ZIFFER = r"\d{1,3}(?:(?:\.|[    ])\d{3})+(?:,\d+)?|\d+(?:,\d+)?"
MULT = {"millionen": 1e6, "million": 1e6, "mio.": 1e6, "milliarden": 1e9,
        "milliarde": 1e9, "mrd.": 1e9, "tausend": 1e3}
RE_ZAHL_ENDE = re.compile(
    r"(?<![\w.,])(" + ZIFFER + r")(?:\s+(Millionen|Million|Mio\.|Milliarden|Milliarde|Mrd\.|Tausend))?\s*$")
RE_WORT_ENDE = re.compile(
    r"(?<![\w])([a-zäöüß]+)(?:\s+(Millionen|Million|Milliarden|Milliarde|Tausend))?\s*$")
# Bezeichner, nach denen eine Zahl eine Nummer ist und keine Größe.
LABEL = re.compile(
    r"(?:§§?|Art\.|Artikel|Absatz|Absätze|Abs\.|Nummer|Nr\.|Satz|Sätze|Buchstabe|Anlage|Anhang|"
    r"Kapitel|Teil|Abschnitt|Seite|S\.|Gruppe|Klasse|Stufe|Tarifstelle|Position|Ziffer|Zeichen|"
    r"Spalte|Zeile|Kennzahl|Richtlinie|Verordnung|Rn\.|Randnummer|Band|Heft|Unterabsatz)\s*$")


def ziffer_wert(s):
    """„1.000,50“ → 1000.5; „1 000“ → 1000; „1,5“ → 1.5."""
    s = re.sub(r"[    .]", "", s)
    return float(s.replace(",", "."))


def zahl_vor(text, pos):
    """Sucht direkt vor pos eine Zahl. Gibt (wert, start) oder None."""
    vor = text[max(0, pos - 60):pos]
    basis = pos - len(vor)
    m = RE_ZAHL_ENDE.search(vor)
    if m:
        roh = m.group(1)
        start = basis + m.start(1)
        # „Absatz 2 500 Euro“: Leerzeichen-Tausender nicht über ein Label hinweg verbinden
        if re.search(r"[    ]", roh):
            if LABEL.search(text[max(0, start - 25):start]):
                teile = re.split(r"[    ]", roh)
                roh = teile[-1]
                start = basis + m.end(1) - len(roh)
        elif LABEL.search(text[max(0, start - 25):start]):
            return None
        w = ziffer_wert(roh)
        if m.group(2):
            w *= MULT[m.group(2).lower()]
        return w, start
    m = RE_WORT_ENDE.search(vor)
    if m:
        w = zahlwort(m.group(1))
        if w is None:
            return None
        if m.group(2):
            w *= MULT[m.group(2).lower()]
        return float(w), basis + m.start(1)
    return None


# ---------------------------------------------------------------- Einheiten

def _e(art, einheit, faktor=1.0):
    return (art, einheit, faktor)


EINHEITEN = [
    # Geld (Basis Cent)
    (r"Euro|EUR|€", _e("geld", "EUR", 100)),
    (r"Cent", _e("geld", "EUR", 1)),
    (r"Deutsche[n]? Mark|DM", _e("altwaehrung", "DM")),
    (r"Reichsmark|RM", _e("altwaehrung", "RM")),
    # Prozent
    (r"vom Hundert|v\.\s?H\.|Prozent(?!punkt)|%", _e("prozent", "%")),
    (r"Prozentpunkte[n]?", _e("prozent", "Prozentpunkt")),
    (r"vom Tausend|v\.\s?T\.|Promille|‰", _e("prozent", "‰")),
    # Dauer
    (r"Kalendertage[n]?|Kalendertag(?:e[sn]?)?", _e("dauer", "Kalendertag")),
    (r"Werktage[n]?|Werktag(?:e[sn]?)?", _e("dauer", "Werktag")),
    (r"Arbeitstage[n]?|Arbeitstag(?:e[sn]?)?", _e("dauer", "Arbeitstag")),
    (r"Tage[ns]?|Tag", _e("dauer", "Tag")),
    (r"Wochen|Woche", _e("dauer", "Woche")),
    (r"Kalendermonate[n]?|Kalendermonat[s]?", _e("dauer", "Monat")),
    (r"Monate[n]?|Monat[s]?", _e("dauer", "Monat")),
    (r"Kalenderjahre[n]?|Kalenderjahr(?:e?s)?", _e("dauer", "Jahr")),
    (r"Jahre[n]?|Jahr(?:e?s)?", _e("dauer", "Jahr")),
    (r"Stunden|Stunde", _e("dauer", "Stunde")),
    (r"Minuten|Minute", _e("dauer", "Minute")),
    # Mengen (Basis in Klammern)
    (r"Kilogramm|kg", _e("menge", "kg")),
    (r"Milligramm|mg", _e("menge", "kg", 1e-6)),
    (r"Gramm|g", _e("menge", "kg", 1e-3)),
    (r"Tonnen|Tonne|t", _e("menge", "kg", 1e3)),
    (r"Kilometer pro Stunde|Kilometer je Stunde|km/h", _e("menge", "km/h")),
    (r"Quadratkilometer|km²|km2", _e("menge", "m²", 1e6)),
    (r"Quadratmeter[n]?|m²|m2|qm", _e("menge", "m²")),
    (r"Hektar|ha", _e("menge", "m²", 1e4)),
    (r"Kubikmeter[n]?|m³|m3", _e("menge", "m³")),
    (r"Kubikzentimeter[n]?|cm³|cm3|ccm", _e("menge", "m³", 1e-6)),
    (r"Hektoliter[n]?|hl", _e("menge", "m³", 0.1)),
    (r"Milliliter[n]?|ml", _e("menge", "m³", 1e-6)),
    (r"Liter[n]?|l", _e("menge", "m³", 1e-3)),
    (r"Kilometer[n]?|km", _e("menge", "m", 1e3)),
    (r"Zentimeter[n]?|cm", _e("menge", "m", 1e-2)),
    (r"Millimeter[n]?|mm", _e("menge", "m", 1e-3)),
    (r"Meter[n]?|m", _e("menge", "m")),
    (r"Gigawattstunden|GWh", _e("menge", "kWh", 1e6)),
    (r"Megawattstunden|MWh", _e("menge", "kWh", 1e3)),
    (r"Kilowattstunden|kWh", _e("menge", "kWh")),
    (r"Gigawatt|GW", _e("menge", "kW", 1e6)),
    (r"Megawatt|MW", _e("menge", "kW", 1e3)),
    (r"Kilowatt|kW", _e("menge", "kW")),
    (r"Watt|W", _e("menge", "kW", 1e-3)),
    (r"Kilovolt|kV", _e("menge", "V", 1e3)),
    (r"Volt|V", _e("menge", "V")),
    (r"Dezibel|dB\s?\(A\)|dB", _e("menge", "dB")),
    (r"Grad Celsius|°C", _e("menge", "°C")),
    (r"Pferdestärken|PS", _e("menge", "PS")),
    (r"Großvieheinheiten|GV", _e("menge", "GV")),
]

ZAEHLNOMEN = (
    r"Arbeitnehmer(?:innen|n)?|Arbeitnehmerinnen und Arbeitnehmer[n]?|[A-ZÄÖÜ]?[a-zäöü]*[Bb]eschäftigte[n]?|"
    r"Mitarbeiter(?:innen|n)?|Mitglieder[n]?|Personen|Einwohner(?:innen|n)?|Stimmen|Sitze[n]?|"
    r"Betten|[A-ZÄÖÜ]?[a-zäöü]*[Pp]lätze[n]?|Wohnungen|Wohneinheiten|Tiere[n]?|Fahrzeuge[n]?|"
    r"Kinder[n]?|Schüler(?:innen|n)?|Teilnehmer(?:innen|n)?|Gesellschafter[n]?|Abgeordnete[n]?|"
    r"Richter(?:innen|n)?|Beamte[n]?|Auszubildende[n]?|Aktionäre[n]?|Unternehmen|Mitgliedstaaten|"
    r"Länder[n]?|Gemeinden|Vertreter(?:innen|n)?|Beisitzer(?:innen|n)?|Wahlberechtigte[n]?|"
    r"Versicherte[n]?|Mieter[n]?|Wohnungseigentümer[n]?|Seiten|Exemplare[n]?|Stück|Fälle[n]?|"
    r"Tagessätze[n]?|Unterschriften|Sachverständige[n]?"
)

RE_EINHEIT = re.compile(
    r"(?<![\wäöüÄÖÜß])(?:" + "|".join("(" + p + ")" for p, _ in EINHEITEN) + r"|(" + ZAEHLNOMEN + r"))"
    r"(?![\wäöüÄÖÜß²³]|\s?\(A\))")

MONATE = {"Januar": 1, "Jänner": 1, "Februar": 2, "März": 3, "April": 4, "Mai": 5, "Juni": 6,
          "Juli": 7, "August": 8, "September": 9, "Oktober": 10, "November": 11, "Dezember": 12}
TAGE_IM_MONAT = {1: 31, 2: 29, 3: 31, 4: 30, 5: 31, 6: 30, 7: 31, 8: 31, 9: 30, 10: 31, 11: 30, 12: 31}

RE_DATUM = re.compile(
    r"(?<![\d.])(\d{1,2})\.\s?(" + "|".join(MONATE) + r")(?:\s+(\d{4}))?(?![\d])"
    r"|(?<![\d.])(\d{1,2})\.(\d{1,2})\.(\d{4})(?!\d)")

RE_LEBENSJAHR = re.compile(
    r"(?:(vor|bis zur|bis zum|nach|ab|mit|von der|seit|nach der|ab der|mit der|vor der|bis)\s+)?"
    r"(?:der\s+|dem\s+)?Vollendung\s+(?:ihres\s+|seines\s+|des\s+)?(\d{1,3})\.\s?Lebensjahr(?:e?s)?"
    r"|(?:das|ihr|sein)\s+(\d{1,3})\.\s?Lebensjahr\s+(noch nicht |nicht |bereits |schon )?vollendet"
    r"|(?:(vor|bis zur|bis zum|nach|ab|mit|von der|seit)\s+)?(?:der\s+|dem\s+)?Vollendung\s+"
    r"(?:ihres\s+|seines\s+|des\s+)?([a-zäöüß]+)\s+Lebensjahr(?:e?s)?"
    r"|(?:das|ihr|sein)\s+([a-zäöüß]+)\s+Lebensjahr\s+(noch nicht |nicht |bereits |schon )?vollendet")

# ---------------------------------------------------------------- Vergleichszeichen

FUELL = (r"(?:\s+(?:von|vom|jeweils|insgesamt|zusammen|je|des|der|dem|den|zum|zur|jährlich|"
         r"monatlich|täglich|wöchentlich|nur|jedoch|aber|noch|um|auf|"
         r"(?:den|dem|einen|einem|eines|eine|einer)\s+(?:Betrag|Wert|Zeitraum|Dauer|Höhe|Umfang|Anteil|Satz)"
         r"(?:es|s)?(?:\s+von)?|"
         r"(?:in|bis zur|bis zu einer)\s+Höhe\s+von|(?:Höchst)?[Dd]auer\s+von))*\s*$")

VOR = [
    (r"nicht mehr als", "<="), (r"nicht weniger als", ">="), (r"nicht unter", ">="),
    (r"gleich oder mehr als|gleich oder größer als", ">="), (r"gleich oder weniger als|gleich oder kleiner als", "<="),
    (r"nicht über", "<="), (r"nicht vor", ">="), (r"nicht nach", "<="),
    (r"nicht länger als", "<="), (r"nicht kürzer als", ">="),
    (r"vor dem oder am|vor oder am|bis zum oder am|am oder vor dem", "<="),
    (r"am oder nach dem|nach dem oder am|an oder nach dem", ">="),
    (r"höchstens|maximal|längstens|spätestens|bis zu|bis höchstens|bis zum|bis zur|bis einschließlich|"
     r"innerhalb(?: von)?|binnen", "<="),
    (r"mindestens|wenigstens|frühestens|von mindestens|ab|ab dem|ab einschließlich|"
     r"vom|seit|seit dem|mit Wirkung vom|beginnend mit dem", ">="),
    (r"mehr als|über|größer als|größer|oberhalb von|länger als|seit mehr als|nach|nach dem|nach Ablauf von|später als", ">"),
    (r"weniger als|unter|kleiner als|kleiner|unterhalb von|kürzer als|vor|vor dem|vor Ablauf von|früher als", "<"),
    (r"bis", "<="),
]
RE_VOR = [(re.compile(r"(?<![\wäöüß])(?:" + p + r")" + FUELL, re.I), z) for p, z in VOR]

NACH = [
    (r"(?:übersteig|überschreit)\w*", ">"),
    (r"unterschreit\w*", "<"),
    (r"erreich\w*", ">="),
    (r"oder (?:mehr|darüber|länger)|und (?:mehr|darüber)", ">="),
    (r"oder (?:weniger|darunter|kürzer)|und (?:weniger|darunter)", "<="),
    # „vom 1. Januar an“; nicht „vier Jahren an einer Universität“
    (r"an(?=\s*(?:[,.;:)]|$|und\b|oder\b|gerechnet|gilt|gelten|ist|sind|wird|werden|beträgt|darf|dürfen|kann|können|muss|müssen))", ">="),
]
RE_NACH = [(re.compile(r"^\s*(?:(?:nicht|jährlich|monatlich|insgesamt|im Kalenderjahr|je \w+)\s+)?(?:" + p + ")"), z)
           for p, z in NACH]
# „nicht“ vor übersteigt hängt am Anfang; Varianten mit Zwischenwort
RE_NACH_NICHT = re.compile(r"^\s*(?:\w+\s+){0,2}?nicht\s+(?:mehr\s+|um mehr als\s+)?(übersteig|überschreit|unterschreit|erreich)\w*")
NICHT_ZEICHEN = {"übersteig": "<=", "überschreit": "<=", "unterschreit": ">=", "erreich": "<"}

STOP_BEZUG = set("""
euro eur prozent hundert absatz absatzes absätze satz satzes nummer buchstabe buchstaben jahr jahre jahres jahren
monat monate monaten monats woche wochen tag tage tagen tages deutsche mark kalenderjahr kalenderjahres
stunde stunden minute minuten höhe betrag betrages beträge zeitraum zeitraums dauer umfang anteil fall falle fällen gesetz gesetzes
verordnung vorschrift vorschriften artikel anlage anhang buch buches sinne maßgabe grund grundes
""".split()) | set(m.lower() for m in MONATE)


def lemma(w):
    w = w.lower()
    for suf in ("innen", "ern", "es", "en", "s", "n", "e"):
        if w.endswith(suf) and len(w) - len(suf) >= 4:
            return w[: -len(suf)]
    return w


RE_NOMEN = re.compile(r"(?<![\wäöüß])([A-ZÄÖÜ][a-zäöüß]{3,}(?:-[A-ZÄÖÜ]?[a-zäöüß]+)?)")


def bezug_vor(text, pos, satzanfang):
    """Nächstes inhaltliches Nomen vor pos im selben Satz (lemmatisiert)."""
    fenster = text[max(satzanfang, pos - 90):pos]
    nomen = [m.group(1) for m in RE_NOMEN.finditer(fenster)]
    for n in reversed(nomen):
        if n.lower() not in STOP_BEZUG and lemma(n) not in STOP_BEZUG:
            return lemma(n)
    return ""


# ---------------------------------------------------------------- Sätze

ABK = re.compile(
    r"(?:Abs|Nr|S|Art|bzw|ggf|gem|z\. B|u\. a|v\. H|v\.H|v\. T|i\. V\. m|d\. h|ca|Ziff|lit|Buchst|"
    r"Anh|Anl|Kap|Abschn|Bek|Prot|Ges|ff|f|vgl|ABl|BGBl|RGBl|GBl|Tz|Rdnr|Rn|Mio|Mrd|St|Dr|o|s|u|z|v|i|d|e|g)\.$")


def saetze(text):
    """Grenzen (start, ende) der Sätze. Zeilenumbrüche und „|“ trennen auch."""
    grenzen = [0]
    for m in re.finditer(r"[.;:!?]\s+(?=[A-ZÄÖÜ„\d(])|\n|\s\|\s", text):
        vor = text[max(0, m.start() - 12):m.start() + 1]
        if text[m.start()] == "." and (ABK.search(vor) or re.search(r"(?<![\d.])\d{1,2}\.$", vor)):
            # Abkürzung oder Ordnungszahl („1. Januar“, „18. Lebensjahr“)
            continue
        grenzen.append(m.end())
    grenzen.append(len(text))
    return [(grenzen[i], grenzen[i + 1]) for i in range(len(grenzen) - 1) if grenzen[i + 1] > grenzen[i]]


RE_SATZSTART = re.compile(r"(?:^\(\w{1,4}\) |^|[.;:?!] |\n)(?=\d)")


def normalisieren(text):
    """Entfernt angeklebte Satznummern („2Der …“, EStG-Stil) mit Zähler je Absatz.

    Greift nur, wenn der Absatz mit „1Wort“ beginnt. Abgezogen wird an einem
    Satzanfang genau die erwartete Nummer, auch vor einer Ziffer („3500 Euro“ im
    dritten Satz wird zu „500 Euro“), sonst nichts.
    """
    if not re.match(r"(?:\(\w{1,4}\) )?1[A-ZÄÖÜ„]", text):
        return text
    out, letzte, erwartet = [], 0, 1
    for m in RE_SATZSTART.finditer(text):
        p = m.end()
        nr = str(erwartet)
        if text.startswith(nr, p) and p + len(nr) < len(text) and (text[p + len(nr)].isupper() or text[p + len(nr)] in "„"):
            pass
        elif text.startswith(nr, p) and p + len(nr) < len(text) and text[p + len(nr)].isdigit():
            pass
        elif text.startswith("1", p) and p + 1 < len(text) and text[p + 1].isupper():
            nr, erwartet = "1", 1  # neuer Absatz oder neue Nummer innerhalb einer Liste
        else:
            continue
        out.append(text[letzte:p])
        letzte = p + len(nr)
        erwartet += 1
    out.append(text[letzte:])
    return "".join(out)


# ---------------------------------------------------------------- Erkennung

def _zeichen_vor(text, start, satzanfang, mit_wort=False):
    vor = text[max(satzanfang, start - 70):start]
    for rx, z in RE_VOR:
        m = rx.search(vor)
        if m:
            wort = m.group(0).split()[0].lower() if m.group(0).split() else ""
            wort = " ".join(m.group(0).lower().split()[:3])
            if mit_wort:
                return z, start - (len(vor) - m.start()), wort
            return z, start - (len(vor) - m.start())
    if mit_wort:
        return None, start, ""
    return None, start


def _zeichen_nach(text, ende, satzende, mit_wort=False):
    nach = text[ende:min(satzende, ende + 50)]
    m = RE_NACH_NICHT.match(nach)
    if m:
        z, w = NICHT_ZEICHEN[m.group(1)], "nicht " + m.group(1)
        return (z, w) if mit_wort else z
    for rx, z in RE_NACH:
        m = rx.match(nach)
        if m:
            return (z, m.group(0).strip()) if mit_wort else z
    return (None, "") if mit_wort else None


def _satz_von(grenzen, pos):
    for i, (a, b) in enumerate(grenzen):
        if a <= pos < b:
            return i, a, b
    return len(grenzen) - 1, grenzen[-1][0], grenzen[-1][1]


def datum_wert(tag, monat, jahr):
    """ISO-Text; unmögliche Daten wie 31. Juni bleiben als Text und tragen ungueltig."""
    j = f"{int(jahr):04d}" if jahr else "----"
    iso = f"{j}-{int(monat):02d}-{int(tag):02d}"
    ok = 1 <= int(monat) <= 12 and 1 <= int(tag) <= TAGE_IM_MONAT.get(int(monat), 0)
    if ok and jahr and int(monat) == 2 and int(tag) == 29:
        y = int(jahr)
        ok = y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)
    return iso, ok


RE_ZITAT_DATUM_NACH = re.compile(r"^\s*(?:\(|,\s*(?:BGBl|BAnz|ABl|veröffentlicht)|in der|über|zur|zum|zu)")
RE_ZITAT_DATUM_VOR = re.compile(
    r"(?:Gesetz|Gesetzes|Verordnung|Richtlinie|Fassung|Bekanntmachung|Abkommen|Abkommens|Vertrag|Vertrages|"
    r"Übereinkommen|Übereinkommens|Beschluss|Beschlusses|Urteil|Urteils|Erlass|Erlasses|Protokoll|Protokolls|"
    r"Vereinbarung|Satzung|Ordnung|Schreiben|Entscheidung|Akte|Statut|Regelung|Notenwechsel|Mitteilung|"
    r"Durchführungsverordnung|Anordnung|Erklärung)[\w\s,()./-]{0,90}?\b(?:vom|v\.)\s*$")


RE_IV_ZAHL = r"(?<![\w.,/])(" + ZIFFER + r"|[a-zäöüß]+)"


def intervall_vor(text, start, sa, einheit, y=None):
    """Erkennt „von X bis“, „zwischen X und“, „X bis“ direkt vor der zweiten Zahl.

    Gibt (X, Anfangsposition, Art) oder None. Ohne „von“/„zwischen“ nur, wenn X
    eine Ziffernzahl ist und davor kein Bezeichner (Nummer, Absatz, bis) steht.
    """
    vor = text[max(sa, start - 90):start]
    basis = start - len(vor)
    mi = re.search(r"(?:(?<![\wäöüß])(von|zwischen|vom)\s+(?:(?:mehr als|über|unter|weniger als|größer als|kleiner als|größer|kleiner|oberhalb von|unterhalb von)\s+)?)?" + RE_IV_ZAHL +
                   r"(?:\s+(Millionen|Million|Milliarden|Milliarde|Mio\.|Mrd\.|Tausend))?(\s+(?:" + re.escape(einheit) +
                   r"))?\s*(bis(?:\s+(?:zu|unter|einschließlich))?(?:\s+zum|\s+zur)?|und|-|–)\s+$", vor)
    if not mi:
        return None
    einleit, x, mult, wiederholt, trenner = mi.group(1), mi.group(2), mi.group(3), mi.group(4), mi.group(5)
    if trenner == "und" and einleit != "zwischen":
        return None
    if einleit == "zwischen" and trenner != "und":
        return None
    a = basis + mi.start()
    if einleit is None:
        if not re.fullmatch(ZIFFER, x):
            return None
        davor = text[max(0, a - 25):a]
        if LABEL.search(davor) or re.search(r"(?:\d|bis|und|oder|,|\d\s?[-–])\s*$", davor):
            return None
    if re.fullmatch(ZIFFER, x):
        xv = ziffer_wert(x)
    else:
        xv = zahlwort(x)
        if xv is None:
            return None
    if mult:
        xv *= MULT[mult.lower()]
    # mehrdeutiger Leerzeichen-Tausender links: lieber die letzte Gruppe, wenn nur so aufsteigend
    if re.search(r"[ \u00a0\u202f\u2009]", x):
        letzte = ziffer_wert(re.split(r"[ \u00a0\u202f\u2009]", x)[-1])
        if y is not None and xv > y and letzte <= y:
            xv = letzte
            a = basis + mi.end(2) - len(re.split(r"[ \u00a0\u202f\u2009]", x)[-1])
    if trenner in ("-", "–") and einleit is None:
        art = "strich"
    else:
        art = (einleit or "") + " " + trenner
    return xv, a, art.strip()


def groessen(text):
    """Alle Größen eines Absatztextes (bereits normalisiert oder roh)."""
    text = normalisieren(text)
    grenzen = saetze(text)
    erg = []
    belegt = []  # (von, bis) schon vergebener Text

    def frei(a, b):
        return all(b <= x or a >= y for x, y in belegt)

    # 1. Alter über Lebensjahr
    for m in RE_LEBENSJAHR.finditer(text):
        if m.group(2):
            praep, n, neg = m.group(1), int(m.group(2)), None
            art = "vollendung"
        elif m.group(3):
            praep, n, neg = None, int(m.group(3)), m.group(4)
            art = "vollendet"
        elif m.group(6):
            praep, n, neg = m.group(5), ordnungswort(m.group(6)), None
            art = "vollendung"
        else:
            praep, n, neg = None, ordnungswort(m.group(7)), m.group(8)
            art = "vollendet"
        if not n:
            continue
        if art == "vollendung":
            z = {"vor": "<", "bis zur": "<", "bis zum": "<", "bis": "<", "vor der": "<"}.get(praep or "", ">=" if praep else "=")
        else:
            z = "<" if neg and "nicht" in neg else ">="
        i, sa, se = _satz_von(grenzen, m.start())
        erg.append(dict(art="alter", wert=float(n), wert2=None, einheit="Lebensjahr", zeichen=z,
                        von=m.start(), bis=m.end(), roh=m.group(0), satz=i,
                        bezug=bezug_vor(text, m.start(), sa)))
        belegt.append((m.start(), m.end()))

    # 1b. „im 15. Lebensjahr“: vollendet sind 14 Jahre
    for m in re.finditer(r"(?<![\wäöüß])im\s+(\d{1,3})\.\s?Lebensjahr\b", text):
        if not frei(m.start(), m.end()):
            continue
        n = int(m.group(1)) - 1
        i, sa, se = _satz_von(grenzen, m.start())
        erg.append(dict(art="alter", wert=float(n), wert2=float(n), einheit="Lebensjahr", zeichen="intervall",
                        von=m.start(), bis=m.end(), roh=m.group(0), satz=i, wort="im",
                        bezug=bezug_vor(text, m.start(), sa)))
        belegt.append((m.start(), m.end()))

    # 2. Kalenderdaten
    for m in RE_DATUM.finditer(text):
        if not frei(m.start(), m.end()):
            continue
        if m.group(1):
            tag, monat, jahr = m.group(1), MONATE[m.group(2)], m.group(3)
        else:
            tag, monat, jahr = m.group(4), m.group(5), m.group(6)
            if not (1 <= int(monat) <= 12):
                continue
        iso, ok = datum_wert(tag, monat, jahr)
        i, sa, se = _satz_von(grenzen, m.start())
        vor = text[max(0, m.start() - 140):m.start()]
        nach = text[m.end():m.end() + 25]
        if RE_ZITAT_DATUM_VOR.search(vor) or (re.search(r"\b(?:vom|v\.)\s*$", vor) and RE_ZITAT_DATUM_NACH.match(nach)):
            z, a = "zitat", m.start()
        else:
            z, a, wort = _zeichen_vor(text, m.start(), sa, mit_wort=True)
            if z is None:
                z = _zeichen_nach(text, m.end(), se) or "="
        g = dict(art="datum", wert=iso, wert2=None, einheit="Tag", zeichen=z, von=m.start(), bis=m.end(),
                 roh=m.group(0), satz=i, bezug=bezug_vor(text, a, sa))
        if not ok:
            g["ungueltig"] = True
        erg.append(g)
        belegt.append((m.start(), m.end()))

    # 3. Zahl + Einheit
    for m in RE_EINHEIT.finditer(text):
        if not frei(m.start(), m.end()):
            continue
        idx = next(k for k in range(1, len(EINHEITEN) + 2) if m.group(k) is not None)
        if idx <= len(EINHEITEN):
            art, einheit, faktor = EINHEITEN[idx - 1][1]
        else:
            art, einheit, faktor = "anzahl", lemma(re.sub(r"innen und \w+$", "", m.group(0))), 1.0
        z_ = zahl_vor(text, m.start())
        if z_ is None:
            continue
        wert, start = z_
        # Einbuchstabige Einheiten nur direkt nach Ziffern
        if len(m.group(0)) <= 2 and not text[start].isdigit() and art in ("menge",):
            continue
        # „ein“, „eine“ … als Zahl nur bei Dauer, Geld, Alter
        wortzahl = not text[start].isdigit()
        if wortzahl and text[start:start + 3].lower() == "ein" and art not in ("dauer", "geld"):
            continue
        if art == "anzahl" and wortzahl and text[start:start + 3].lower() == "ein":
            continue
        i, sa, se = _satz_von(grenzen, start)
        roh = text[start:m.end()]
        w = wert * faktor
        if art == "geld":
            w = int(round(w))
        # Alter aus „Alter von 18 Jahren“, „18 Jahre alt“, „Kinder unter 14 Jahren“
        if art == "dauer" and einheit == "Jahr":
            if (re.search(r"(?:Alter|Lebensalter|Altersgrenze)\w*\s+(?:von\s+)?(?:\w+\s+){0,3}$", text[max(sa, start - 50):start])
                    or re.match(r"\s+alt\b", text[m.end():m.end() + 6])
                    or re.search(r"(?:Kinder|Kindern|Jugendliche|Jugendlichen|Personen|Person)\s+(?:unter|über|bis zu|ab|von)\s+$",
                                 text[max(sa, start - 40):start])):
                art, einheit = "alter", "Lebensjahr"
        g = dict(art=art, wert=w, wert2=None, einheit=einheit, zeichen=None, von=start, bis=m.end(),
                 roh=roh, satz=i, bezug="")
        # Intervall „von X bis Y Einheit“, „X bis Y Einheit“, „zwischen X und Y Einheit“
        iv = intervall_vor(text, start, sa, m.group(0), wert)
        if iv:
            xv, a, art_iv = iv
            # Leerzeichen-Tausender: „46 900 bis 1.300 m“ ist Spalte 46 und 900
            xv = xv * faktor
            if art == "geld":
                xv = int(round(xv))
            g.update(zeichen="intervall", wert=xv, wert2=w, von=a, roh=text[a:m.end()], wort=art_iv)
        else:
            z, a, wort = _zeichen_vor(text, start, sa, mit_wort=True)
            if z is None:
                z, wort = _zeichen_nach(text, m.end(), se, mit_wort=True)
                z = z or "="
                a = start
            elif wort in ("seit", "nach", "vor") and art == "dauer":
                # „seit drei Jahren“, „nach 30 Jahren“: Zeitpunkt, keine Schwelle
                z = "="
            g["zeichen"], g["wort"] = z, wort
        bz = bezug_vor(text, a, sa)
        g["bezug"] = (bz + "/" if bz else "") + g["einheit"].lower() if art == "anzahl" else bz
        erg.append(g)
        belegt.append((g["von"], g["bis"]))

    # 4. Anteile: „ein Drittel“, „zwei Dritteln“, „die Hälfte“
    for m in re.finditer(r"(?<![\wäöüß])(?:(\w+)\s+(Hälfte|Drittel|Viertel|Fünftel|Sechstel|Achtel|Zehntel)n?"
                         r"|(\d+)\s?/\s?(\d+))(?![\wäöüß])", text):
        if not frei(m.start(), m.end()):
            continue
        if m.group(3):
            if not (re.match(r"\s*(?:der|des|aller|seiner|ihrer)\b", text[m.end():m.end() + 8])):
                continue
            w = int(m.group(3)) / int(m.group(4)) if int(m.group(4)) else None
        else:
            nenner = {"Hälfte": 2, "Drittel": 3, "Viertel": 4, "Fünftel": 5, "Sechstel": 6, "Achtel": 8,
                      "Zehntel": 10}[m.group(2)]
            z = 1 if m.group(1).lower() in ("die", "der", "einer", "zur") and m.group(2) == "Hälfte" else zahlwort(m.group(1))
            if z is None:
                continue
            w = z / nenner
        if w is None:
            continue
        i, sa, se = _satz_von(grenzen, m.start())
        z, a = _zeichen_vor(text, m.start(), sa)
        if z is None:
            z = _zeichen_nach(text, m.end(), se) or "="
            a = m.start()
        erg.append(dict(art="anteil", wert=w, wert2=None, einheit="Anteil", zeichen=z, von=m.start(),
                        bis=m.end(), roh=m.group(0), satz=i, bezug=bezug_vor(text, a, sa)))
    # Größen, die in einem Intervall aufgehen („von mehr als 10 Millionen Euro bis …“), entfallen
    iv = [(g["von"], g["bis"]) for g in erg if g["zeichen"] == "intervall"]
    erg = [g for g in erg if g["zeichen"] == "intervall" or not any(a <= g["von"] and g["bis"] <= b for a, b in iv)]
    erg.sort(key=lambda g: g["von"])
    return erg, text
