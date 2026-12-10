"""Verweiserkennung und Auflösung.

Ein Verweis ist eine Kette: Anker (§, §§, Art., Artikel), dann Glieder mit Nummer und
Zusätzen (Absatz, Satz, Nummer, Buchstabe), verbunden durch „,“, „und“, „oder“, „bis“,
„sowie“, auch mit wiederholtem Anker („§ 64 oder § 65“). Was nach der Kette steht, sagt,
wohin alle Glieder zeigen: Gesetzesname, Abkürzung, „dieses Gesetzes“, SGB-Buch, EU-Akt
oder nichts (dann intern). Danach wird jedes Glied gegen den Normbestand des Ziels geprüft.
"""
import re

from .korpus import absatz_nummern
from .namen import MONATE, ORDNUNG, ORDNUNG_NOM, datum_aus_text

# ---------------------------------------------------------------- Grammatik der Kette
ANKER = re.compile(r'(?<![\w§])(§§?|Art\.|Artikeln|Artikels|Artikel|Art)(?=\s*\d)')
ANKER_AM_ANFANG = re.compile(r'(§§?|Art\.|Artikeln|Artikels|Artikel|Art)\s*(?=\d)')
NUM = re.compile(
    r'\s*(\d+)(?!ff\.)([a-z]{1,2})?(?![\wäöüß])'
    r'(?!\.\s*(?:\d|[A-ZÄÖÜ]?[a-zäöü]+\s+\d{4}))'
    r'(?!\s\d{3}(?!\d))'   # „15 000 Euro“
    r'(?!\s*(?:Prozent|v\.\s?H|%|Euro|EUR|DM|Jahr|Monat|Woche|Tag|Stunde|Minute|Sekunde|Kilo|Meter|Gramm|Liter|Cent|vom Hundert|Promille|Grad|Mio|Millionen))')
Q_ZAHL = (r'(?:Abs\.|Absatz|Absätze|Absätzen|Absatzes|Unterabs\.|Unterabsatz|Unterabsätze|Unterabsatzes|Satz|Sätze|Sätzen|Satzes|S\.|'
          r'Halbsatz|Halbs\.|Teilsatz|Nr\.|Nrn\.|Nummer|Nummern|Ziffer|Ziffern|Ziff\.|Alt\.|Alternative|Variante|Spiegelstrich|Unterabschnitt|Abschnitt|Kapitel)')
Q_BUCHST = r'(?:Buchst\.|Buchstaben|Buchstabe|Doppelbuchst\.|Doppelbuchstaben|Doppelbuchstabe|Dreifachbuchstabe|Unterbuchstabe|lit\.)'
ZAHLWERT = r'\d+[a-z]{0,2}(?![\wäöüß])(?!\.\s*[A-ZÄÖÜ]?[a-zäöü]+\s+\d{4})'
BUCHWERT = r'([a-z])\1{0,2}\)?(?![\wäöüß])'
LISTE = r'(?:\s*(?:,|und|oder|bis|bzw\.|sowie)\s*{w})*'
QUAL = re.compile(r'\s*,?\s*(?:(?P<qz>' + Q_ZAHL + r')\s*(?P<vz>' + ZAHLWERT + LISTE.format(w=ZAHLWERT) + r')'
                  r'|' + Q_BUCHST + r'\s*' + BUCHWERT.replace(r'\1', r'(?P=b1)').replace('([a-z])', '(?P<b1>[a-z])') +
                  r'(?:\s*(?:,|und|oder|bis|bzw\.)\s*[a-z]{1,3}\)?(?![\wäöüß]))*'
                  r'|f{1,2}\.(?=\s|,|$)'
                  r'|(?:erste[rns]?|zweite[rns]?|dritte[rns]?|vierte[rns]?|letzte[rns]?)\s+(?:Halbsatz|Teilsatz|Alternative|Variante|Spiegelstrich))')
SEP_QUAL = re.compile(r'\s*,?\s*(?:auch\s+|jeweils\s+)?(?:in Verbindung mit|i\.\s?V\.\s?m\.)\s*')
SEP = re.compile(r'\s*(?:,|und/oder|oder/und|und|oder|sowie|bis|bzw\.|beziehungsweise|u\.)\s*(?:(?:und|oder|sowie)\s+)?(?:(?:der|den|die|des|dem|im|in)\s+)?')
ART_PAR = re.compile(r'\s*§§?\s*(\d+[a-z]{0,2})(?![\wäöüß])')
ABS_ZAHL = re.compile(r'\d+[a-z]?')

# ---------------------------------------------------------------- Was nach der Kette steht
INTERN_WORT = re.compile(r'\s*(?:dieses|dieser|des vorliegenden|der vorliegenden)\s+(Gesetzes|Gesetzbuchs|Gesetzbuches|Buches|Buchs|'
                         r'Verordnung|Anordnung|Bekanntmachung|Ordnung|Satzung|Erlasses|Teils|Kapitels|Abschnitts|Unterabschnitts|Anlage|Artikels|Vertrages|Vertrags|Abkommens|Übereinkommens|Protokolls)(?![\wäöüß])')
# „des Vierten Buches“, und nachgestellt ohne Artikel: „(§§ 28d bis 28n und 28r Viertes Buch)“
SGB_BUCH = re.compile(r'\s*(?:(?:des|im|dem|das)\s+(' + '|'.join(ORDNUNG) + r')\s+Buch(?:es|s)?|(' + '|'.join(ORDNUNG_NOM) +
                      r')\s+Buch)(?:\s+(?:des\s+)?Sozialgesetzbuch(?:es|s)?)?(?![\wäöüß])')


def sgb_nr(m):
    return ORDNUNG.index(m.group(1)) + 1 if m.group(1) else ORDNUNG_NOM.index(m.group(2)) + 1
ARTIKEL_DAVOR = re.compile(r'\s*(?:des|der)\s+')
EU_AKT = re.compile(
    r'\s*(?:der|des)\s+(?:Delegierten\s+|Durchführungs)?(?P<typ>Verordnung|Richtlinie|Beschlusses|Beschluss|Entscheidung|Durchführungsverordnung|Durchführungsbeschlusses|Rahmenbeschlusses)'
    r'\s*(?:\((?P<org>EU|EG|EWG|Euratom|EGKS|EU, Euratom|EG, Euratom)\)\s*)?(?:Nr\.\s*)?(?P<a>\d{1,4})/(?P<b>\d{1,4})(?:/(?P<org2>EU|EG|EWG|Euratom|GASP|JI))?')
EU_VERTRAG = re.compile(r'\s*(?:des|der)\s+(Vertrag(?:es|s)? über die Arbeitsweise der Europäischen Union|Vertrag(?:es|s)? über die Europäische Union|'
                        r'Charta der Grundrechte der Europäischen Union|AEUV|EUV)(?![\wäöüß])')
EU_ABK = re.compile(r'\s*(AEUV|EUV|EGV|EG-Vertrag|EWGV|GRCh|DSGVO|DS-GVO|der Datenschutz-Grundverordnung)(?![\wäöüß])')
GESETZ_DES = re.compile(r'\s*des Gesetzes(?![\wäöüß-])')
GESETZ_DES_FREMD = re.compile(r'\s*(?:über|zur|zum|zu|vom|betreffend|für|gegen|zwischen|in der Fassung|Nr\.|\d|\(|,\s*(?:das|die)\b|[A-ZÄÖÜ])')
GESETZ_DES_STAMM = re.compile(r'\s*(?:[,;.)]|und\b|oder\b|sowie\b|gilt\b|gelten\b|ist\b|sind\b|bleib|find|$|in Verbindung|i\.\s?V\.|entsprechend|'
                              r'genannt|bezeichnet|vorgesehen|in der jeweils|bestimmt|festgesetzt|erlassen|zu\b|nicht\b|auch\b)')
NAME_UNBEKANNT = re.compile(r'\s*(?:des|der)\s+((?:[A-ZÄÖÜ][\w\-äöüß]*\s+){0,3}[\w\-äöüßÄÖÜ]*(?:[Gg]esetz(?:es|s)?|[Gg]esetzbuch(?:es|s)?|[Oo]rdnung|[Vv]erordnung)'
                            r'|Gesetz(?:es)?\s+(?:über|zur|zum|zu|betreffend|für|vom|gegen|zwischen)\b[^,;()§]{0,140}?(?=\s+(?:vom\s+\d|in der\b)|[,;()§]|$))(?![\wäöüß])')
# „Folgende Vorschriften des Vierten Buches“, „Die Vorschrift des Gebrauchsmustergesetzes über …“: ein Gesetz als
# Quelle der folgenden Paragrafen, nicht „im Sinne des § 50 des Weingesetzes“
VORSCHRIFTEN_DES = re.compile(r'(?:Vorschrift(?:en)?|Bestimmung(?:en)?|Regelung(?:en)?)(?:\s+(?:des|der|im|in))?\s*$')
# „Leistungen nach dem Bundesversorgungsgesetz in der am 31. Dezember 2023 geltenden Fassung: 1. … nach § 26c“
ALTE_FASSUNG_GENANNT = re.compile(r'(?:[Gg]esetz(?:es|s)?|[Gg]esetzbuch(?:es|s)?|[Oo]rdnung|[Vv]erordnung)\s+in der (?:am|bis zum|vor dem)\s+\d[^:;\n]{0,40}?geltenden Fassung')
ABK_UNBEKANNT = re.compile(r'\s+([A-ZÄÖÜ][a-zäöüß]*[A-ZÄÖÜ][\wäöüß]*)(?=[\s,.;:)]|$)')
AUSNAHME_VON = re.compile(r'\b(?:das|die|der)\s+((?:[A-ZÄÖÜ][\w\-äöüß]*\s+){0,3}[A-ZÄÖÜ]?[\w\-äöüß]*(?:[Gg]esetz|[Gg]esetzbuch|[Oo]rdnung|[Vv]erordnung))'
                          r'\s*,?\s+mit Ausnahme\s+(?:des|der|von)\s+(?:(?:den|dem|der|des)\s+)?$')
DURCH = re.compile(r'\bdurch\s+(?:(?:die|den|das)\s+)?(?:§§?\s*|Art(?:ikel|\.)?\s*)?$')
MONAT = r'(?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)'
# „des bis zum 31. Dezember 1992 geltenden Kriegsgefangenenentschädigungsgesetzes“, „des entsprechend anzuwendenden
# Abkommens“: Beifügung zwischen Artikel und Name
BEIFUEGUNG = re.compile(r'\s*(?:des|der|dem)\s+(?!vorliegenden)((?:(?:[a-zäöü][\wäöüß]*|\d{1,4}\.?|' + MONAT + r')\s+){0,7}?'
                        r'[a-zäöü][\wäöüß]*(?:en|er|es))\s+(?=[A-ZÄÖÜ])')
HISTORISCH_BEIF = re.compile(r'\b(?:bis zum|bis|vor dem|am|vom)\s+\d|\bfrüheren\b|\bbisherigen\b|\balten\b|\d{4}\s+geltenden')
UNBESTIMMT = re.compile(r'\s*(?:des|der|dem)\s+(?!vorliegenden)[a-zäöü]\w*(?:en|er|es)\s+[A-ZÄÖÜ]')
ORDINAL = (r'(?:Erst|Zweit|Dritt|Viert|Fünft|Sechst|Sieb(?:en)?t|Acht|Neunt|Zehnt|Elft|Zwölft|\w+zehnt|\w+zigst|\w+ßigst|Hundert\w*)(?:e[nrs]?)')
ALLGEMEINER_NAME = re.compile(r'(?:' + ORDINAL + r'\s+)?(?:[A-ZÄÖÜ]\w*(?:en|er|es)\s+)?'
                              r'(?:Gesetz(?:es)?|Verordnung|Durchführungsverordnung|Anordnung|Ordnung|Rechtsverordnung|Geschäftsordnung|'
                              r'Ausführungsgesetz(?:es)?|Änderungsgesetz(?:es)?|Änderungsverordnung|Einführungsgesetz(?:es)?|'
                              r'Delegierten Verordnung|Durchführungsgesetz(?:es)?|Gesetzbuch(?:es|s)?|Vertragsgesetz(?:es)?|Zustimmungsgesetz(?:es)?|'
                              r'Haushaltsgesetz(?:es)?|Landesgesetz(?:es)?|Bundesgesetz(?:es)?|Landesverordnung|Kommissionsverordnung|Ratsverordnung)')
# Eingangsformel ohne eigene Norm (Bekanntmachungen im Block „text“): „Auf Grund des § 5 … wird bekannt gemacht“
ERMAECHTIGUNG = re.compile(r'(?:\d+\.\s*)?(?:Auf Grund|Aufgrund|Nach|Gemäß)\b[^\n]{0,1500}?\b(?:verordne[nt]|wird bekannt(?:gemacht|gegeben)?|werden bekannt(?:gemacht|gegeben)?|beschlie(?:ß|ss)t|beschlossen|erlässt|erläßt|bestimm(?:t|en)|ordne(?:n|t)?\b[^\n]{0,40}\ban|übertrage(?:n)?|wird\b[^\n.]{0,200}?übertragen)\b')
WORT_ANFANG = re.compile(r'(?<![\wäöüßÄÖÜ-])[A-ZÄÖÜ][\wäöüß-]{3,}')
FREMD = re.compile(r'\s*(?:des|der)\s+[A-ZÄÖÜ0-9]')
POSSESSIV = re.compile(r'(?:seine[nmrs]?|ihre[nmrs]?|dessen|deren)\s+$')
NAME_KOMMA = re.compile(r',\s*(?=(?:des|der)\s+[A-ZÄÖÜ])')
UEBERSCHRIFT = re.compile(r'(?:aus dem|aus der|nach dem|nach der|des|der|im|in dem|in der)\s+(.{3,160}?)\s*:\s*$')
ABS_HINWEIS = re.compile(r'\s*\((?:BGBl|RGBl|GBl|Gesetzbl|BAnz|Amtsbl|ABl|GVBl)[^()]{0,200}\)')

# ---------------------------------------------------------------- Historische Bezüge
VOLLDATUM = r'\d{1,2}\.\s*(?:' + '|'.join(MONATE) + r')\s+\d{4}'
FASSUNG_ALT = re.compile(
    r'^[^;§]{0,160}?(?:'
    r'\bin der (?:bis|vor|am|zum|ab)\b[^;§]{0,120}?(?:geltenden|gültigen|anzuwendenden|maßgebenden|maßgeblichen|bestehenden|gegoltenen|anwendbaren) Fassung'
    r'|\ba\.\s?F\.|\baF\b|\balter Fassung|\bin der bisherigen Fassung|\bin der bisher geltenden Fassung|\bin der früheren Fassung'
    r'|\bin der ursprünglichen Fassung|\bin der vor\b|\bin der Fassung vor\b|\bin der bis\b'
    r'|\bin der Fassung (?:des|der) (?!Bekanntmachung)[^;§]{0,80}?vom ' + VOLLDATUM +
    r'|\bvor (?:dem |seinem |ihrem )?Inkrafttreten|\bbis zum Inkrafttreten|\bvor Aufhebung|\bin der (?:vor|bis) (?:dem|zum) Inkrafttreten'
    r')', re.I)
VORHER_ALT = re.compile(
    r'(?:(?:geändert|eingefügt|aufgehoben|neu gefasst|ersetzt|gestrichen)\s+(?:durch|mit|gemäß)\s+$)|'
    r'(?:geltend(?:en|e|er)|gültig(?:en|e|er)|bisherig\w*|früher\w*|ehemalig\w*|alt(?:en|er|e)|aufgehoben\w*|weggefallen\w*|außer Kraft getreten\w*|vormalig\w*)'
    r'\s+(?:(?:Fassung|Vorschrift(?:en)?|Bestimmung(?:en)?|Regelung(?:en)?)\s+(?:des|der|von)\s+)?(?:den\s+|dem\s+|der\s+|des\s+)?$', re.I)
AENDERUNG = re.compile(
    r'\b(?:wird|werden)\s+(?:wie folgt\s+)?(?:geändert|aufgehoben|gestrichen|eingefügt|ersetzt|angefügt|neu gefasst|vorangestellt|nachgestellt)'
    r'|\b(?:werden|wird) die (?:Wörter|Wörter und Angabe|Angabe|Angaben|Zahl|Zahlen)\b|\bdie Angabe\b|\bdie Wörter\b|\bdurch die Angabe\b'
    r'|\bfolgender? (?:Satz|Absatz|Paragraph|Nummer)\b[^.]{0,40}\b(?:angefügt|eingefügt)'
    r'|\berh(?:ält|alten)\b[^.]{0,80}\bdie Bezeichnung\b')


AENDERUNGSGESETZ = re.compile(r'\b(?:Gesetz|Verordnung)\s+zur\s+Änderung|Änderungs(?:gesetz|verordnung)|\bNeuregelungsgesetz|'
                              r'Gesetz zur (?:Neuordnung|Neuregelung|Reform|Modernisierung|Umsetzung|Stärkung|Bereinigung|Anpassung)')
# „Artikel 5 Abs. 3 und Artikel 16 Abs. 1 Buchstabe a (jv) des Abkommens“: ein Vertragstext, den wir nicht prüfen
VERTRAGSWORT = re.compile(r'\s*(?:\([^()\n]{1,12}\)\s*)?(?:des|der)\s+(?:Abkommens|Übereinkommens|Vereinbarung|Vertrag(?:e)?s|'
                          r'(?:Zusatz)?[Pp]rotokolls|Konvention|Statuts|Richtlinie|Bestimmungen|Charta)(?![\wäöüß])')
# „§ 6 Abs. 2, § 8 der in § 1 Abs. 1 Nr. 1 genannten Verordnung“
GENANNT = re.compile(r'\s*(?:des|der|dem)\s+(?:in|im|nach|unter)\s+[^,;\n]{1,80}?\s(?:genannten|bezeichneten|aufgeführten|angeführten)\s+[A-ZÄÖÜ]')
# „8. aus dem Neue-psychoaktive-Stoffe-Gesetz:Straftaten nach § 4 Absatz 3“: Überschrift in derselben Zeile
UEBERSCHRIFT_ZEILE = re.compile(r'(?:aus dem|aus der)\s+([^:\n]{3,160}?)\s*:')
# Stellen, zu denen ein bloßes „Absatz 3“ gehören kann: ein Paragraf, ein Artikel, ein fremdes Regelwerk
# nur als Dokument, nicht als Wort des Alltags („als eine Anlage“, „den Vertrag kündigen“)
FREMDES_WERK = (r'\b(?:Anh[aä]ng\w*|Anlage)\s+[IVXLC\d]|\bRegel\s+[A-Z\d]|Unterabschnitt|Richtlinie|\((?:EU|EG|EWG)\)|'
                r'Übereinkommen|Abkommen|(?:Vereinbarung|Vertrag(?:e)?s?|Protokolls?)\s+(?:vom|über|zwischen|zur|zum)\b|'
                r'\bder Bestimmungen(?!\s+(?:des|der|dieses|dieser|nach|über|in|im|zu))|\bADR\b|\bRID\b')
FREMDES_WERK_RE = re.compile(FREMDES_WERK)
FREMDE_STELLE = re.compile(r'§\s*\d|\bArt(?:ikel[sn]?|\.)?\s*\d|' + FREMDES_WERK)
# „Gemäß § 33 WindSeeG in der bis zum 31. Dezember 2022 geltenden Fassung …“: ein Satz, der eine datierte Fassung nennt
DATIERT = re.compile(r'\bin der (?:bis|vor|am|zum|ab)\b[^;§\n]{0,120}?(?:geltenden|gültigen|anzuwendenden|maßgebenden|maßgeblichen|'
                     r'bestehenden|gegoltenen|anwendbaren) Fassung|\bin der Fassung der Bekanntmachung vom\s+\d', re.I)
# „1,25 v. H.“, „15 000 Euro“, „7 Cent“: eine Menge, kein Absatz
MENGE_NACH = r'(?:,\d+)?\s*(?:(?:Prozent|vom Hundert|v\.\s?H\.|Euro|Cent)(?![\wäöü])|%)|\s\d{3}(?!\d)'
MENGE = re.compile(MENGE_NACH)
UEBERSICHT = re.compile(r'^(?:inhaltsuebersicht|inhaltsverzeichnis)')
KEIN_INTERN = re.compile(r'^(?:inhaltsuebersicht|inhaltsverzeichnis|anlage|anhang|muster|tabelle|verzeichnis|schlussformel|schlussformel)')
# Satzende ohne Zeilenwechsel: eine Aufzählung „1. … 2. …“ gehört zum Satz ihres Einleitungssatzes
SATZ = re.compile(r'(?<!\bAbs)(?<!\bArt)(?<!\bNr)(?<!\bNrn)(?<!\bvgl)(?<!\bbzw)(?<!\bZiff)(?<!\bBuchst)(?<!\blit)(?<!\bAlt)(?<!\bHalbs)(?<!\b[A-Za-z])(?<!\d)\.\s+(?=[A-ZÄÖÜ„])')
SATZENDE = re.compile(r'(?<!\bAbs)(?<!\bArt)(?<!\bNr)(?<!\bNrn)(?<!\bvgl)(?<!\bbzw)(?<!\bZiff)(?<!\bBuchst)(?<!\blit)(?<!\bAlt)(?<!\bHalbs)(?<!\b[A-Za-z])\.\s+(?=[A-ZÄÖÜ„])|\n')


def _datum(s):
    m = re.match(r'\s*(\d{1,2})\.\s*([A-Za-zä]+)\s+(\d{4})', s)
    if m and m.group(2).lower() in MONATE:
        return f'{int(m.group(3)):04d}-{MONATE[m.group(2).lower()]:02d}-{int(m.group(1)):02d}'
    return None


VOLLZITAT_DATUM = re.compile(r'\s*(?:\(\w[^()]{0,60}\)\s*)?,?\s*(?:in der Fassung der Bekanntmachung vom|in der Fassung vom|vom)\s+(' + VOLLDATUM + ')', re.I)


def in_anfuehrung(text, pos):
    vor = text[:pos]
    return vor.count('„') > vor.count('“') or vor.count('‚') > vor.count('‘')


def _celex(typ, a, b, org, org2):
    t = {'Verordnung': 'R', 'Durchführungsverordnung': 'R', 'Richtlinie': 'L'}.get(typ, 'D')
    if t == 'R' and org and org2 is None and not (len(a) == 4 and int(a) >= 2015 and org == 'EU'):
        nr, jahr = a, b         # (EG) Nr. 1907/2006
    else:
        jahr, nr = a, b         # (EU) 2016/679, Richtlinie 2006/123/EG
    j = int(jahr)
    if j < 100:
        j += 1900 if j >= 50 else 2000
    return f'3{j}{t}{int(nr):04d}'


# ---------------------------------------------------------------- Kette lesen
def grenzen(vz):
    """Absatznummern, die in „2 bis 5“ eine Bereichsgrenze bilden."""
    return {x for m in re.finditer(r'(\d+[a-z]?)\s*bis\s*(\d+[a-z]?)', vz) for x in m.groups()}


def lies_kette(text, start):
    """Liest ab einem Anker eine Kette. -> (glieder, ende). Glied: dict(kind, nr, von, bis, quals, range_end)."""
    glieder = []
    pos = start
    m = ANKER_AM_ANFANG.match(text, pos)
    if not m:
        return [], start
    kind = 'par' if m.group(1).startswith('§') else 'art'
    plural = m.group(1).startswith('§§')
    pos = m.end()
    glied_start = start

    def abs_qual(q, g):
        """Absatzliste eines Qualifiers. In „§§ 33a Absatz 1 und 2 und 33b“ und „§§ 18 Absatz 1, 18b“ endet die
        Liste vor der Nummer mit demselben Stamm wie der Paragraf: Das ist der nächste Paragraf, kein Absatz."""
        a, vz, ende = q.start('vz'), q.group('vz'), q.end()
        if plural and g['kind'] == 'par':
            stamm = int(re.match(r'\d+', g['nr']).group())
            zahlen = list(re.finditer(r'\d+[a-z]?', vz))
            for i, z in enumerate(zahlen[1:], 1):
                m2 = re.fullmatch(r'(\d+)([a-z]?)', z.group())
                vor = re.search(r'\s*(?:,|und|oder|sowie)\s*$', vz[:z.start()])
                # „§§ 12 Abs. 2 bis 4 und 13“: die 13 ist der nächste Paragraf (Plural), kein Absatz
                if m2 and ((int(m2.group(1)) == stamm and m2.group(2)) or (int(m2.group(1)) > stamm and vor)) \
                        and all(int(re.match(r'\d+', y.group()).group()) < stamm for y in zahlen[:i]):
                    ende = a + (vor.start() if vor else z.start())
                    vz = text[a:ende]
                    break
        # „§ 16 Abs. 1a, 1,25 v. H.“, „Absatz 6 oder 7, 60 v. H.“: eine Menge beendet die Absatzliste
        for z in list(re.finditer(r'\d+[a-z]?', vz))[1:]:
            if MENGE.match(text, a + z.end()):
                vor = re.search(r'\s*(?:,|und|oder|sowie)\s*$', vz[:z.start()])
                ende = a + (vor.start() if vor else z.start())
                vz = text[a:ende]
                break
        # „Artikel 134 Abs. 4 und 135 Abs. 5“: eine Zahl, der selbst ein Absatz folgt, ist das nächste Glied
        for z in list(re.finditer(r'\d+[a-z]?', vz))[1:]:
            if re.match(r'\s*(?:Abs\.|Absatz|Absätze)', text[a + z.end():]):
                vor = re.search(r'\s*(?:,|und|oder|sowie)\s*$', vz[:z.start()])
                ende = a + (vor.start() if vor else z.start())
                vz = text[a:ende]
                break
        return ('abs', ABS_ZAHL.findall(vz), grenzen(vz)), ende
    range_end = False
    artikel = None   # „Artikel 248 §§ 8 und 15“: Paragrafen innerhalb eines Artikels
    while True:
        n = NUM.match(text, pos)
        if not n or MENGE.match(text, n.end()):   # „§ 16 Abs. 1a, 1,25 v. H.“: die Kette endet vor der Menge
            break
        nr = f'{int(n.group(1))}{n.group(2) or ""}'
        if artikel and kind == 'par':
            g = {'kind': 'art', 'nr': f'{artikel}-{nr}', 'von': glied_start, 'bis': n.end(), 'quals': [], 'bis_glied': range_end}
        else:
            g = {'kind': kind, 'nr': nr, 'von': glied_start, 'bis': n.end(), 'quals': [], 'bis_glied': range_end}
        pos = n.end()
        if kind == 'art':
            artikel = None
            ap = ART_PAR.match(text, pos)
            if ap:
                artikel = nr
                g['nr'] = f'{nr}-{ap.group(1)}'
                pos = g['bis'] = ap.end()
                kind = 'par'
        while True:
            q = QUAL.match(text, pos)
            if not q or '\n' in q.group(0):
                break
            if q.group('qz') and q.group('qz').startswith(('Abs', 'Absatz', 'Absätze', 'Absatzes')):
                qual, ende = abs_qual(q, g)
                g['quals'].append(qual)
                if ende < q.end():
                    pos = ende
                    break
            pos = q.end()
        while True:
            s = SEP_QUAL.match(text, pos) or SEP.match(text, pos)
            if not s or s.end() == pos or '\n' in s.group(0):
                break
            q = QUAL.match(text, s.end())
            if not q or '\n' in q.group(0) or not q.group(0).strip().split()[0][:1].isupper():
                break
            while q and '\n' not in q.group(0):   # „und Absatz 2 Satz 1“: weitere Qualifier anhängen
                if q.group('qz') and q.group('qz').startswith(('Abs', 'Absatz', 'Absätze', 'Absatzes')):
                    qual, ende = abs_qual(q, g)
                    g['quals'].append(qual)
                    if ende < q.end():
                        pos = ende
                        break
                pos = q.end()
                q = QUAL.match(text, pos)
        glieder.append(g)
        s = SEP.match(text, pos)
        if not s or s.end() == pos or '\n' in s.group(0):
            break
        sep_text = s.group(0)
        nach = s.end()
        a = ANKER_AM_ANFANG.match(text, nach)
        if a:
            k2 = 'par' if a.group(1).startswith('§') else 'art'
            if not NUM.match(text, a.end()):
                break
            if k2 == 'art':
                artikel = None
            kind = k2
            glied_start = nach
            pos = a.end()
        else:
            if not NUM.match(text, nach):
                break
            glied_start = nach + (len(text[nach:]) - len(text[nach:].lstrip()))
            pos = nach
        range_end = bool(re.search(r'\bbis\b', sep_text))
    if not glieder:
        return [], start
    return glieder, pos


class Leser:
    """Erkennt Verweise in einem Gesetz und löst sie gegen den Index auf."""

    def __init__(self, G, index):
        self.G = G
        self.ix = index
        self.gid = G['id']
        self.ist_sgb = self.gid.startswith('bund/sgb-')
        self.stamm = index.stammgesetz.get(self.gid)
        t = (G['langtitel'] or '') + ' ' + (G['titel'] or '')
        # Änderungs- und Mantelgesetze: ein Verweis ohne Gesetzesnamen meint das geänderte Gesetz
        kopf = ' '.join((G['langtitel'] or G['titel'] or '').split()[:3])
        self.ist_vo = bool(re.search(r'verordnung|anordnung|bekanntmachung|erlass|erlaß', kopf, re.I)) and \
            not re.match(r'\S*[Gg]esetz\b', G['langtitel'] or G['titel'] or '')
        # „Gesetz zu dem Internationalen Abkommen vom 26. Oktober 1961“: Artikel ohne Namen meinen oft das Abkommen
        self.vertrag = bool(re.match(r'(?:Gesetz|Verordnung)\s+zu\s+(?:de[mnr]|den)\b', G['langtitel'] or G['titel'] or ''))
        # ein Gesetz, keine Verordnung (die StVZO ist eine „Ordnung“ und doch Verordnung)
        self.ist_gesetz = bool(re.search(r'gesetz', kopf, re.I)) and not self.ist_vo
        self.aendert = bool(AENDERUNGSGESETZ.search(t)) or G['gii'].endswith('ndg') or bool(re.search(r'ndg_\d+$|ndg\d*$', G['gii']))

    # ---- Ziel nach der Kette bestimmen
    def ziel_nach(self, text, ende, anker_pos):
        """-> dict(art, gid|None, eu|None, laenge, name|None, datum|None)"""
        # „§ 3 Absatz 1, auch in Verbindung mit Absatz 2 und 6, des Binnenschifffahrtsaufgabengesetzes“
        k = re.match(r',(?=\s*des\s)', text[ende:ende + 10])
        if k:
            z = self.ziel_nach(text, ende + k.end(), anker_pos)
            if z['n'] and not z.get('ohne_name') and not z.get('vorangestellt'):
                return dict(z, n=z['n'] + k.end())
        rest = text[ende:ende + 600]
        m = INTERN_WORT.match(rest)
        if m:
            if m.group(1) in ('Gesetzes', 'Gesetzbuchs', 'Gesetzbuches') and self.ist_vo:
                # „§ 18a dieses Gesetzes“ in einer Verordnung meint das zuvor genannte Gesetz (HypAblV § 6)
                vor = self.letztes_gesetz(text[:anker_pos])
                if vor:
                    return {'art': 'extern', 'gid': vor, 'n': m.end()}
                return {'art': 'unaufgeloest', 'gid': None, 'n': m.end()}
            if m.group(1) == 'Verordnung' and self.ist_gesetz:
                # „§ 2 Satz 1 Nummer 1 dieser Verordnung“ im WHG: die zuvor genannte Verordnung
                vor = self.letztes_gesetz(text[:anker_pos], 'erordnung')
                if vor:
                    return {'art': 'extern', 'gid': vor, 'n': m.end()}
                return {'art': 'unaufgeloest', 'gid': None, 'n': m.end(), 'fremd': True}
            return {'art': 'intern', 'gid': self.gid, 'n': m.end(), 'container': m.group(1) == 'Artikels', 'dieses': True}
        if re.search(r'\b(?:Anlagen?|Anhang|Anhangs|Anlage)\s+[IVXLC\d]+[a-z]?\s*(?:zu[mr]?\s+)?$', text[max(0, anker_pos - 40):anker_pos]):
            # „Anlage I Artikel 8 § 5 des Vertrages“: eine Stelle in der Anlage, nicht der Artikel des Vertrages selbst
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0, 'fremd': True}
        m = SGB_BUCH.match(rest)
        if m:
            gid = self.ix.sgb.get(sgb_nr(m))
            hat_sgb = 'Sozialgesetzbuch' in m.group(0)
            if gid and (hat_sgb or self.ist_sgb or True):
                return {'art': 'extern' if gid != self.gid else 'intern', 'gid': gid, 'n': m.end()}
        m = EU_AKT.match(rest)
        if m:
            celex = _celex(m.group('typ'), m.group('a'), m.group('b'), m.group('org'), m.group('org2'))
            return {'art': 'eu', 'eu': f'eu/{celex}', 'n': m.end()}
        m = EU_VERTRAG.match(rest) or EU_ABK.match(rest)
        if m:
            w = m.group(1)
            k = '32016R0679' if 'DS' in w or 'Datenschutz' in w else 'aeuv' if 'Arbeitsweise' in w or w == 'AEUV' else 'euv' if ('Europäische Union' in w or w == 'EUV') else \
                'grch' if ('Charta' in w or w == 'GRCh') else 'egv'
            return {'art': 'eu', 'eu': f'eu/{k}', 'n': m.end()}
        if GENANNT.match(rest):
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0, 'fremd': True}
        bf = BEIFUEGUNG.match(rest)
        if bf:
            r = self.ix.name_am_anfang(rest[bf.end():]) or self.ix.abk_am_anfang(rest[bf.end():])
            if r and not HISTORISCH_BEIF.search(bf.group(1)):
                return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': bf.end() + r[1]}
            # früher geltende Fassung oder unbekanntes Regelwerk: nicht gegen den heutigen Bestand prüfbar
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0, 'fremd': True}
        if UNBESTIMMT.match(rest):
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0}
        if POSSESSIV.search(text[max(0, anker_pos - 30):anker_pos]):
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0}
        nk = NAME_KOMMA.match(rest)
        if nk:
            r = self.ix.name_am_anfang(rest[ARTIKEL_DAVOR.match(rest, nk.end()).end():])
            if r:
                off = ARTIKEL_DAVOR.match(rest, nk.end()).end()
                return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': off + r[1]}
        a = ARTIKEL_DAVOR.match(rest)
        off = a.end() if a else 0
        r = self.ix.name_am_anfang(rest[off:]) if a else (
            self.ix.name_am_anfang(rest.lstrip()) if re.match(r' [A-ZÄÖÜ]', rest) else None)
        if r and not a:
            off = len(rest) - len(rest.lstrip())
        if r:
            jm = re.match(r'\s+(\d{4})(?![\d.])', rest[off + r[1]:])
            if jm:
                info = self.ix.gesetze[r[0]]
                jahr = jm.group(1)
                if jahr not in (info['titel'] or '') + (info['abk'] or '') + (info['langtitel'] or '') and not (info['ausfertigung'] or '').startswith(jahr):
                    return {'art': 'unaufgeloest', 'gid': None, 'n': off + r[1] + jm.end(), 'nicht_im_bestand': True,
                            'name': ' '.join(rest[off:off + r[1] + jm.end()].split())}
                return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': off + r[1] + jm.end()}
            return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': off + r[1]}
        r = self.ix.abk_am_anfang(rest[off:].lstrip()) if (a or re.match(r'\s+[A-ZÄÖÜ]', rest)) else None
        if r:
            lead = len(rest[off:]) - len(rest[off:].lstrip())
            return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': off + lead + r[1]}
        if GESETZ_DES.match(rest):
            g_end = GESETZ_DES.match(rest).end()
            if self.stamm and not GESETZ_DES_FREMD.match(rest[g_end:]):
                return {'art': 'extern', 'gid': self.stamm, 'n': g_end, 'stamm': True}
        m = NAME_UNBEKANNT.match(rest)
        if m and ALLGEMEINER_NAME.fullmatch(' '.join(m.group(1).split())):
            m = None
        if m:
            return {'art': 'unaufgeloest', 'gid': None, 'n': m.end(), 'name': ' '.join(m.group(1).split()), 'nicht_im_bestand': True}
        m = VERTRAGSWORT.match(rest)
        if m:
            return {'art': 'unaufgeloest', 'gid': None, 'n': m.end(), 'fremd': True}
        if FREMD.match(rest):
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0}
        m = ABK_UNBEKANNT.match(rest)
        if m and not re.fullmatch(r'[IVXLC]+', m.group(1)):
            # „§ 6 Abs. 7 BauO“: eine Abkürzung, die wir nicht kennen, ist ein anderes Regelwerk
            return {'art': 'unaufgeloest', 'gid': None, 'n': m.end(), 'fremd': True}
        # vorangestellter Name: „Bürgerliches Gesetzbuch (§§ 1 bis 5)“ oder „BGB § 823“
        vor = text[max(0, anker_pos - 300):anker_pos]
        # „ist das Holzabsatzfondsgesetz mit Ausnahme des § 2 … anzuwenden“: die Kette gehört zum genannten Gesetz
        m = AUSNAHME_VON.search(vor)
        if m:
            r = self.ix.name_am_anfang(m.group(1))
            if r and r[1] >= len(m.group(1)) - 1:
                return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': 0, 'vorangestellt': True}
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0, 'nicht_im_bestand': True, 'name': m.group(1)}
        # „(vgl. Gesetz § 11 Abs. 2)“ in einer Verordnung: das Stammgesetz
        if self.ist_vo and re.search(r'(?:\(|vgl\.)\s*(?:das\s+)?Gesetz(?:es)?\s*$', vor):
            if self.stamm:
                return {'art': 'extern', 'gid': self.stamm, 'n': 0, 'vorangestellt': True, 'stamm': True}
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0, 'fremd': True}
        if re.search(r'\(\s*(?:vgl\.\s*|siehe\s*)?$', vor):
            v = re.sub(r'\(\s*(?:vgl\.\s*|siehe\s*)?$', '', vor).rstrip()
            words = list(re.finditer(r'[\w\-äöüßÄÖÜ]+', v))
            for k in range(min(len(words), self.ix.max_len), 0, -1):
                s = v[words[-k].start():]
                r = self.ix.name_am_anfang(s)
                if r and r[1] >= len(s) - 1:
                    return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': 0, 'vorangestellt': True}
        m = re.search(r'(?<![\w])([A-ZÄÖÜ][\w\-äöüÄÖÜ]*[A-ZÄÖÜ][\w\-äöüÄÖÜ]*(?:\s+(?:[IVX]+|\d{4}))?)\s+$', vor)
        if m:
            r = self.ix.abk_am_anfang(m.group(1))
            if r and r[1] == len(m.group(1)):
                return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': 0, 'vorangestellt': True}
        km = list(UEBERSCHRIFT_ZEILE.finditer(text, text.rfind('\n', 0, anker_pos) + 1, anker_pos))
        if km:
            r = self.ix.name_am_anfang(km[-1].group(1))
            if r and r[1] >= len(km[-1].group(1)) - 1:
                return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': 0, 'vorangestellt': True}
            return {'art': 'unaufgeloest', 'gid': None, 'n': 0, 'fremd': True}
        zeilen = text[:anker_pos].split('\n')[:-1]
        for z in reversed(zeilen):
            m = UEBERSCHRIFT.search(z)
            if m:
                r = self.ix.name_am_anfang(m.group(1))
                if r and r[1] >= len(m.group(1)) - 1:
                    return {'art': 'intern' if r[0] == self.gid else 'extern', 'gid': r[0], 'n': 0, 'vorangestellt': True}
                break
        return {'art': 'intern', 'gid': self.gid, 'n': 0, 'ohne_name': True}

    # ---- Glied gegen den Bestand prüfen
    def pruefe(self, gid, slug, absaetze):
        B = self.ix.bestand[gid]
        art = slug.startswith('art-')
        if (art and not B.hat_art) or (not art and not B.hat_par):
            return 'unpruefbar', None
        basis = slug
        e = B.normen.get(basis)
        if e is None:
            if basis in B.gegliedert:
                return ('unpruefbar' if absaetze else 'ok'), None
            if B.im_bereich(basis):
                return 'weggefallen', None
            if B.im_bereich(basis, B.ohne_text):
                return 'unpruefbar', None
            if (B.luecke_art if art else B.luecke_par):
                return 'unpruefbar', None
            return 'fehlt', None
        status, abs_nr = e
        if status == 'weggefallen':
            return 'weggefallen', None
        if status == 'zukuenftig':
            return 'unpruefbar', None
        for a in absaetze:
            if a in abs_nr:
                if abs_nr[a]:
                    return 'weggefallen', a
            elif abs_nr:   # auch eine Norm, die nur noch „(1)“ hat (LAnpG § 24): „Abs. 2“ fehlt
                return 'fehlt', a
            elif not abs_nr and a != '1' and re.fullmatch(r'\d+[a-z]?', a):
                # Norm ohne Absatzzählung: „Absatz 1“ ist ihr Text, „Absatz 2“ gibt es nicht (SGB IV § 18)
                return 'fehlt', a
        return 'ok', None

    # ---- alles in einem Absatz
    def absatz(self, N, A, norm_slug):
        text = A['text']
        out = []
        belegt = []
        aend = None
        pos = 0
        for m in ANKER.finditer(text):
            if m.start() < pos:
                continue
            glieder, ende = lies_kette(text, m.start())
            if not glieder:
                continue
            z = self.ziel_nach(text, ende, m.start())
            roh_ende = ende + z['n']
            pos = roh_ende
            belegt.append((m.start(), roh_ende))
            roh = ' '.join(text[m.start():roh_ende].split())
            nach = text[roh_ende:roh_ende + 400]
            # Vollzitat mit Datum: „des Bundesbeamtengesetzes vom 14. Juli 1953“
            datum = None
            vd = VOLLZITAT_DATUM.match(nach)
            if vd and z.get('gid') and not z.get('ohne_name') and z['n'] > 0:
                datum = _datum(vd.group(1))
            nach2 = ABS_HINWEIS.sub('', nach[:300])
            grund = None
            if in_anfuehrung(text, m.start()):
                grund = 'zitat'
            elif FASSUNG_ALT.match(nach2) or VORHER_ALT.search(text[max(0, m.start() - 90):m.start()]) or (
                    # ein eigenes Vollzitat mit Datum prüft V05, eine Eingangsformel V06
                    not datum and not norm_slug.startswith(('eingangsformel', 'praeambel')) and not ERMAECHTIGUNG.match(text)
                    and self._satz_datiert(text, m.start())):
                grund = 'fassung'
            else:
                if aend is None:
                    aend = bool(AENDERUNG.search(text))
                if aend and self._satz_aendert(text, m.start()):
                    grund = 'aenderung'
            v05 = None
            if datum and z.get('gid'):
                ausf = self.ix.gesetze[z['gid']]['ausfertigung'] or ''
                if datum < ausf and datum not in self.ix.neufassungen[z['gid']]:
                    v05 = datum
            for i_g, g in enumerate(glieder):
                v = {'absatz': A['nr'], 'von': g['von'], 'bis': g['bis'], 'roh': roh, 'ziel': None, 'ziel_absatz': None,
                     'art': z['art'], 'ergebnis': 'unpruefbar', 'historisch': grund is not None}
                if grund:
                    v['grund'] = grund
                slug = ('art-' if g['kind'] == 'art' else '') + g['nr']
                absaetze = [x for q in g['quals'] if q[0] == 'abs' for x in q[1]]
                if absaetze:
                    v['ziel_absatz'] = absaetze[0]
                if z['art'] == 'eu':
                    v['ziel'] = f"{z['eu']}/{slug if slug.startswith('art-') else 'par-' + slug}"
                elif z.get('gid'):
                    gid = z['gid']
                    if z['art'] == 'intern' and g['kind'] == 'par' and norm_slug.startswith('art-') and '-' in norm_slug[4:]:
                        # „§ 6“ innerhalb von „Art 229 § 7“: zuerst im selben Artikel suchen
                        cont = norm_slug.rsplit('-', 1)[0]
                        if f'{cont}-{g["nr"]}' in self.ix.bestand[gid].normen or z.get('container'):
                            slug = f'{cont}-{g["nr"]}'
                    v['ziel'] = f'{gid}/{slug}'
                    if v05:
                        v['ergebnis'] = 'unpruefbar'
                        v['v05'] = v05
                    else:
                        erg, abs_ = self.pruefe(gid, slug, absaetze)
                        neue_klammer = any(text[g2['von']:g2['von'] + 3].startswith(('§', 'Art')) for g2 in glieder[i_g + 1:])
                        # „§§ 29 bis 31 des X“: ein Bereich direkt vor dem Namen gehört ganz zu ihm
                        bereich_am_namen = not neue_klammer and (
                            g.get('bis_glied') or (i_g + 1 < len(glieder) and glieder[i_g + 1].get('bis_glied')))
                        if (erg == 'fehlt' or (erg == 'weggefallen' and neue_klammer)) \
                                and gid != self.gid and len(glieder) > 1 and not bereich_am_namen:
                            # „§ 68a, die §§ 247 und 247a sowie die §§ 171b und 172 des GVG“, „§ 42 Absatz 4 sowie § 3
                            # Nummer 40 des Einkommensteuergesetzes“: der Name gilt vielleicht nur für den letzten Teil;
                            # im eigenen Gesetz gibt es die Vorschrift
                            eigen = self.pruefe(self.gid, slug, absaetze)[0]
                            beginnt = text[g['von']:g['von'] + 3].startswith(('§', 'Art'))
                            if eigen == 'ok' or (eigen == 'weggefallen' and (erg == 'fehlt' or not beginnt)):
                                erg, abs_ = 'unpruefbar', None
                                v['mehrdeutig'] = True
                        v['ergebnis'] = erg
                        if abs_:
                            v['ziel_absatz'] = abs_
                            alle = [x for x in absaetze if self.pruefe(gid, slug, [x])[0] in ('fehlt', 'weggefallen')]
                            if len(alle) > 1:
                                v['fehlende_absaetze'] = alle
                        if erg in ('fehlt', 'weggefallen'):
                            v['fehlt_ebene'] = 'absatz' if abs_ else 'norm'   # was fehlt: die Norm oder nur ihr Absatz
                        # Grenze eines Bereichs („§§ 4 bis 7k“, „Absatz 2 bis 5“): der Bereich deckt, was noch da ist
                        if erg == 'weggefallen' and (
                                (abs_ and any(abs_ in q[2] for q in g['quals'] if q[0] == 'abs')) or
                                (not abs_ and (g.get('bis_glied') or (i_g + 1 < len(glieder) and glieder[i_g + 1].get('bis_glied'))))):
                            v['bereichsgrenze'] = True
                    aelter = (gid != self.gid and gid in self.ix.neufassung_gleichen_namens
                              and (self.G['ausfertigung'] or '9') < (self.ix.gesetze[gid]['ausfertigung'] or '0'))
                    if aelter and v['ergebnis'] == 'ok' and '1' in absaetze:
                        # „§ 29 Abs. 1 des Berufsbildungsgesetzes“ in einer Verordnung von 2002: die Neufassung von 2005
                        # zählt in § 29 keine Absätze; der zitierte Absatz 1 stammt aus dem alten Gesetz
                        e = self.ix.bestand[gid].normen.get(slug)
                        if e and not e[1]:
                            v['ergebnis'], v['ziel_absatz'], v['fehlt_ebene'] = 'fehlt', '1', 'absatz'
                            v['absatz1_ohne_zaehlung'] = True
                    if aelter and v['ergebnis'] in ('fehlt', 'weggefallen'):
                        v['v05'] = 'aelter'
                    elif aelter and v['ergebnis'] == 'ok' and (
                            norm_slug.startswith(('eingangsformel', 'praeambel')) or ERMAECHTIGUNG.match(text)):
                        # „Auf Grund des § 25 des Berufsbildungsgesetzes“ in einer Verordnung von 1996: gemeint ist das
                        # Gesetz von 1969; dass die Neufassung von 2005 auch einen § 25 hat, belegt nichts
                        v['v05'] = 'aelter'
                        v['v05_ziel_vorhanden'] = True
                    if z.get('stamm'):
                        v['stammgesetz'] = True
                    if z.get('ohne_name'):
                        v['ohne_name'] = True
                    if z.get('dieses'):
                        v['dieses'] = True
                if z.get('fremd'):
                    v['fremd'] = True
                elif z.get('nicht_im_bestand'):
                    v['ergebnis'] = 'gesetz-nicht-im-bestand'
                    v['name'] = z['name']
                if g.get('bis_glied'):
                    v['bereich_ende'] = True
                if v.get('ohne_name') and v['ergebnis'] in ('fehlt', 'weggefallen', 'ok') and (
                        KEIN_INTERN.match(norm_slug) or A.get('tabelle') or self.aendert):
                    v['ergebnis'] = 'unpruefbar'
                if (norm_slug.startswith(('eingangsformel', 'praeambel')) or ERMAECHTIGUNG.match(text)) and not v['historisch']:
                    v['historisch'] = True
                    v['grund'] = 'eingangsformel'
                if DURCH.search(text, max(0, g['von'] - 40), g['von']):
                    # „§ 32 LuftVG, der durch Artikel 1 Nr. 15 des Zehnten Gesetzes … eingefügt worden ist“:
                    # nennt die Änderung, nicht die Ermächtigung
                    v['aenderungsnachweis'] = True
                out.append(v)
        self.mehrdeutig(text, out)
        out.extend(self.absatz_bezuege(N, A, text, belegt))
        return out

    def mehrdeutig(self, text, vs):
        """„§ 1059a in Verbindung mit § 1092 des BGB“: scheitert ein namenloser Verweis intern, passt aber
        auf ein im selben Satz genanntes Gesetz, ist er nicht beweisbar intern."""
        ext = [v for v in vs if v['art'] == 'extern' and v.get('ziel')]
        weitere = None   # Gesetze, die irgendwo im Absatz genannt sind, und das Stammgesetz
        # ein benanntes Regelwerk, das wir nicht prüfen: EU-Recht, ein Gesetz außerhalb des Bestands, eine alte Fassung
        zitiert = {e['ziel'].rsplit('/', 1)[0] for e in ext}
        # … oder eine alte Fassung: „die §§ 42 und 48 des Hochschulrahmengesetzes in der bis zum 30. Dezember 2004 geltenden Fassung“
        fremde = [v for v in vs if v['art'] == 'eu' or v['ergebnis'] == 'gesetz-nicht-im-bestand' or v.get('fremd')
                  or (v['art'] == 'extern' and v.get('grund') == 'fassung')]
        for v in vs:
            if v.get('dieses') and v['ergebnis'] in ('fehlt', 'weggefallen'):
                # „§ 9 Abs. 1 des Stabilitätszuschlaggesetzes … nach § 9 Abs. 2 dieses Gesetzes“: im selben Satz zuvor
                # ein anderes Regelwerk genannt; „dieses“ meint vielleicht jenes
                slug = v['ziel'].rsplit('/', 1)[1]
                abs_ = [v['ziel_absatz']] if v['ziel_absatz'] else []
                # Fundstellen in Klammern („(Bundesgesetzbl. I S. 676)“) enden keinen Satz
                ohne_klammer = re.sub(r'\([^()]*\)', lambda k: ' ' * len(k.group()), text)
                for e in ext + fremde:
                    if e['von'] < v['von'] and not SATZ.search(ohne_klammer, e['von'], v['von']) and (
                            e not in ext or self.pruefe(e['ziel'].rsplit('/', 1)[0], slug, abs_)[0] == 'ok'):
                        v['ergebnis'] = 'unpruefbar'
                        v['mehrdeutig'] = e['ziel'].rsplit('/', 1)[0] if e in ext else 'fremdes-regelwerk'
                        break
                continue
            if not v.get('ohne_name') or v['ergebnis'] not in ('fehlt', 'weggefallen'):
                continue
            slug = v['ziel'].rsplit('/', 1)[1]
            abs_ = [v['ziel_absatz']] if v['ziel_absatz'] else []
            for e in ext:
                a, b = sorted((e['von'], v['von']))
                if SATZENDE.search(text, a, b):
                    continue
                gid = e['ziel'].rsplit('/', 1)[0]
                if self.pruefe(gid, slug, abs_)[0] == 'ok':
                    v['ergebnis'] = 'unpruefbar'
                    v['mehrdeutig'] = gid
                    break
            else:
                # „die Vorschriften … der Strafprozessordnung mit Ausnahme der §§ 139, 140“, „Folgende Vorschriften
                # des Vierten Buches gelten entsprechend: die §§ 37, …“: der Name steht vor der Kette oder weit weg;
                # passt die Vorschrift dort, ist der Verweis nicht beweisbar intern
                if weitere is None:
                    weitere = self.genannte_gesetze(text)
                if v['ergebnis'] == 'fehlt':
                    kandidaten = [g for g, _ in weitere]
                else:
                    # weggefallen heißt: die Vorschrift gab es hier. Nur ein Gesetz, das im selben Satz davor
                    # genannt ist („Folgende Vorschriften des Vierten Buches gelten entsprechend: die §§ 37, …“),
                    # macht den Verweis mehrdeutig
                    kandidaten = [g for g, o in weitere if o is not None and o < v['von'] and not SATZ.search(text, o, v['von'])
                                  and VORSCHRIFTEN_DES.search(text[max(0, o - 40):o])]
                for gid in dict.fromkeys(kandidaten):
                    if self.pruefe(gid, slug, abs_)[0] == 'ok':
                        v['ergebnis'] = 'unpruefbar'
                        v['mehrdeutig'] = gid
                        break
                else:
                    if self.vertrag and slug.startswith('art-'):
                        # Zustimmungsgesetz: „Artikel 3 Abs. 2 … der Vereinbarung“ meint das Abkommen
                        v['ergebnis'] = 'unpruefbar'
                        v['mehrdeutig'] = 'abkommen'
                        continue
                    if v['ergebnis'] != 'fehlt':
                        continue   # weggefallen heißt: die Vorschrift gab es hier, der Verweis ist intern
                    satz = text[max([0] + [m.end() for m in SATZ.finditer(text, 0, v['von'])]):v['von']]
                    # das fremde Regelwerk im selben Satz und im selben Listenpunkt (nicht „d) nach § 2a, e) nach § 2b“
                    # neben einer EU-Verordnung drei Punkte weiter)
                    if any(not SATZ.search(text, *sorted((f['von'], v['von']))) and '\n' not in text[min(f['von'], v['von']):max(f['von'], v['von'])]
                           for f in fremde) or ALTE_FASSUNG_GENANNT.search(satz):
                        # derselbe Absatz nennt ein Regelwerk, das wir nicht prüfen können (BVG in alter Fassung,
                        # ein Abkommen, eine EU-Verordnung): eine hier fehlende Nummer gehört vermutlich dorthin
                        v['ergebnis'] = 'unpruefbar'
                        v['mehrdeutig'] = 'fremdes-regelwerk'
                    elif self.jenseits(slug):
                        # „§ 563b“ im BKleingG mit 22 Paragrafen: hinter der eigenen Zählung, gemeint ist ein anderes Gesetz
                        v['ergebnis'] = 'unpruefbar'
                        v['mehrdeutig'] = 'jenseits-der-zaehlung'

    def jenseits(self, slug):
        """Nummer liegt hinter der höchsten Nummer des eigenen Gesetzes (gleiche Art: Paragraf oder Artikel)."""
        art = slug.startswith('art-')
        m = re.match(r'(\d+)', slug[4:] if art else slug)
        if not m:
            return False
        B = self.ix.bestand[self.gid]
        nums = [int(x.group(1)) for k in B.normen for x in [re.fullmatch(r'art-(\d+)[a-z]*' if art else r'(\d+)[a-z]*', k)] if x]
        nums += [int(re.match(r'\d+', (b[4:] if art else b)).group()) for _, b in B.bereiche + B.ohne_text
                 if b.startswith('art-') == art and re.match(r'\d+', b[4:] if art else b)]
        return bool(nums) and int(m.group(1)) > max(nums)

    def genannte_gesetze(self, text):
        """Stammgesetz und jede Nennung eines Gesetzes im Text: Paare (gid, Stelle; beim Stammgesetz None)."""
        out = []
        st = self.ix.stammgesetz.get(self.gid)
        if st:
            out.append((st, None))
        for mm in SGB_BUCH.finditer(text):   # „Vorschriften des Vierten Buches“
            gid = self.ix.sgb.get(sgb_nr(mm))
            if gid and gid != self.gid:
                out.append((gid, mm.start()))
        for mm in WORT_ANFANG.finditer(text):
            r = self.ix.name_am_anfang(text[mm.start():mm.start() + 200]) or self.ix.abk_am_anfang(text[mm.start():mm.start() + 30])
            if r and r[0] != self.gid:
                out.append((r[0], mm.start()))
        return out

    def letztes_gesetz(self, text, art='[Gg]esetz'):
        """Das zuletzt genannte Gesetz (oder mit art='erordnung' die Verordnung) in text, sonst None."""
        out = None
        for mm in WORT_ANFANG.finditer(text):
            r = self.ix.name_am_anfang(text[mm.start():mm.start() + 200])
            if r and r[0] != self.gid and re.search(art, text[mm.start():mm.start() + r[1]]):
                out = r[0]
        return out

    def _satz_datiert(self, text, pos):
        """Nennt der Satz (in derselben Zeile) eine datierte Fassung? Fundstellen in Klammern enden keinen Satz."""
        ok = re.sub(r'\([^()]*\)', lambda k: ' ' * len(k.group()), text)
        a = max([text.rfind('\n', 0, pos)] + [s.end() - 1 for s in SATZ.finditer(ok, 0, pos)])
        e = min([len(text)] + [i for i in (text.find('\n', pos),) if i >= 0] + [s.start() for s in [SATZ.search(ok, pos)] if s])
        return bool(DATIERT.search(text, a + 1, e))

    def _satz_aendert(self, text, pos):
        a = max(text.rfind('\n', 0, pos), text.rfind('. ', 0, pos))
        b = text.find('\n', pos)
        b = len(text) if b < 0 else b
        return bool(AENDERUNG.search(text[a + 1:b]))

    # ---- „Absatz 3“ ohne Paragraf: zeigt in die eigene Norm
    ABS_BLANK = re.compile(r'(?<![\w.§])(?:Absatz|Absätze|Absätzen|Absatzes|Abs\.)\s*(\d+[a-z]?)(?![\w.])(?!' + MENGE_NACH + ')'
                           r'((?:\s*(?:,|und|oder|bis|sowie)\s*(?:(?:Absatz|Abs\.)\s*)?\d+[a-z]?(?![\w.])(?!' + MENGE_NACH + '))*)')
    ABS_FREMD = re.compile(r'\s*(?:(?:Satz|Sätze|S\.|Nr\.|Nummer|Buchstabe)\s*\d*[a-z]?\s*)*(?:des|der|dieses|dieser|von|im|in|zu|zum|zur|nach|einer?|eines|gemäß)\b(?!\s+(?:Fall|Fällen|Satz|Sätze|Nummer|Nummern|Halbsatz|Buchstabe|Vorschrift|Regelung|Absatz))')

    def absatz_bezuege(self, N, A, text, belegt):
        abs_nr = {nr: bool(a.get('weggefallen')) for a in N['absaetze'] for nr in absatz_nummern(a)}
        if len(N['absaetze']) > 1 and not N['absaetze'][0].get('nr') and N['absaetze'][1].get('nr') == '2':
            abs_nr['1'] = False   # GII druckt die „(1)“ nicht immer mit (KredAnstWiAG § 12)
        out = []
        ohne_klammer = None
        for m in self.ABS_BLANK.finditer(text):
            if any(a <= m.start() < b for a, b in belegt):
                continue
            if self.ABS_FREMD.match(text, m.end()):
                continue
            vor = text[max(0, m.start() - 40):m.start()]
            if re.search(r'(?:§§?|Art\.|Artikel|Anlage|Anhang)\s*\d+[a-z]?\s*,?\s*$', vor) or \
                    re.search(r'(?<![\wäöü])[A-ZÄÖÜ][\wäöüß]*\.?\s+(?:\d+[a-z]?|[IVXLC]+|[A-Z])\s*,?\s*$', vor):
                # die Absatzangabe gehört zu „Regel 5“, „Abschnitt B“, „Teil VI“, nicht zur eigenen Norm
                continue
            # „§ 11 Absatz 1, auch in Verbindung mit Absatz 3“, „§ 14a, auch in Verbindung mit dessen Absätzen 6“:
            # der Absatz gehört zum zuvor genannten Paragrafen, nicht zur eigenen Norm
            if re.search(r'(?:in Verbindung mit|i\.\s?V\.\s?m\.|dessen|deren)\s*$', vor):
                continue
            # „§ 36 Absatz 1 Nummer 1, auch in Verbindung mit Absatz 3, … oder Absatz 5“: steht im selben
            # Satzglied schon ein Paragraf oder Artikel, gehört der Absatz vermutlich zu ihm
            glied = text[max(text.rfind('\n', 0, m.start()), text.rfind(';', 0, m.start())) + 1:m.start()]
            if re.search(r'(?:§|\bArt(?:ikel|\.)?)\s*\d', glied):
                continue
            # „entgegen § 26 … c) Absatz 2“, „Artikel 5 Absatz 1 in Verbindung mit den Absätzen 4 und 5“, „Regel B-2
            # Absatz 3 und 5“: nennt der Satz (über Listenzeilen hinweg) zuvor einen Paragrafen, Artikel oder ein fremdes
            # Regelwerk, oder danach ein fremdes Regelwerk, gehört die Angabe vermutlich dorthin
            if ohne_klammer is None:
                ohne_klammer = re.sub(r'\([^()]*\)', lambda k: ' ' * len(k.group()), text)
            satz_anfang = max([0] + [s.end() for s in SATZ.finditer(ohne_klammer, 0, m.start())])
            se = SATZENDE.search(text, m.end())
            if FREMDE_STELLE.search(text, satz_anfang, m.start()) or \
                    FREMDES_WERK_RE.search(text, m.end(), se.start() if se else len(text)):
                continue
            # „entgegen § 5\na) Absatz 4 …\nb) Absatz 6 …“: Aufzählung unter einem Paragrafen
            if re.search(r'§\s*\d+[a-z]?\s*\n(?:[a-z]{1,2}\)[^\n]*\n)*[a-z]{1,2}\)\s*$', text[max(0, m.start() - 300):m.start()]):
                continue
            nrs = [m.group(1)] + ABS_ZAHL.findall(m.group(2) or '')
            erg, bad = 'ok', None
            if len(abs_nr) < 2:
                erg = 'unpruefbar'
            else:
                for a in nrs:
                    if a not in abs_nr:
                        erg, bad = 'fehlt', a
                        break
                    if abs_nr[a]:
                        erg, bad = 'weggefallen', a
                        break
            grund = None
            if in_anfuehrung(text, m.start()):
                grund = 'zitat'
            elif AENDERUNG.search(text) and self._satz_aendert(text, m.start()):
                grund = 'aenderung'
            v = {'absatz': A['nr'], 'von': m.start(), 'bis': m.end(), 'roh': m.group(0), 'ziel': N['id'],
                 'ziel_absatz': bad or nrs[0], 'art': 'intern', 'ergebnis': erg, 'historisch': grund is not None,
                 'nur_absatz': True}
            if grund:
                v['grund'] = grund
            out.append(v)
        return out


def verweise_gesetz(G, index):
    L = Leser(G, index)
    for N in G['normen']:
        slug = N['id'].rsplit('/', 1)[1].split('~')[0]
        if UEBERSICHT.match(slug):
            N['verweise'] = []   # eine Inhaltsübersicht nennt Überschriften, keine Verweise (GAPKondV: „§ 14 GAPAusnV“)
            continue
        vs = []
        for A in N['absaetze']:
            vs.extend(L.absatz(N, A, slug))
        N['verweise'] = vs
    return G
