"""Formhürden: wo das Bundesrecht eine Form verlangt, die eine durchgehend digitale Abwicklung bremst.

F01 Schriftform, F02 persönliches Erscheinen und Niederschrift, F03 Beurkundung, Beglaubigung,
Original und Mehrfachausfertigung, F04 Unterschrift, F05 Vordruck und Formblatt. Messgrößen, kein
Treffer ist ein Fehler. Je Treffer eine Klasse: die eigentliche Hürde, eine geöffnete Hürde (im
selben Satz steht ein elektronischer Weg), ein Gegenstück (Datensatz, Datenfernübertragung) oder ein
Fehltrefferverdacht (Prüfungsform, Änderungsbefehl, Vertragszitat …), der nicht mitzählt.

Quelle: daten/bund/*.json (Strang A), nur geltende Normen, Absätze ohne „weggefallen“.
Lesungen der Stichproben: lesungen.tsv (von Hand, hier nur eingelesen).

Aufruf aus der Projektwurzel: python3 pruefungen/formhuerden/zaehlen.py   (etwa eine Minute)
Tests: cd pruefungen/formhuerden && python3 -m unittest
"""
import collections
import csv
import glob
import json
import os
import random
import re
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(os.path.dirname(HIER))
DATEN = os.path.join(WURZEL, 'daten', 'bund')
BEFUNDE = os.path.join(WURZEL, 'befunde')
STICHPROBEN = os.path.join(BEFUNDE, 'stichproben')
SEED = 20261210
N_PROBE = 50
CODES = ('F01', 'F02', 'F03', 'F04', 'F05')

# Klassen, die als Hürde zählen (Summe, Dichte, Rangliste). Alles andere wird gezählt, aber nicht addiert.
HUERDE = {
    'F01': ('nur_schriftlich', 'elektronisch_ausgeschlossen'),
    'F02': ('erscheinen', 'anhoerung', 'niederschrift'),
    'F03': ('beurkundung', 'beglaubigung', 'original', 'mehrfach'),
    'F04': ('eigenhaendig', 'unterschrift'),
    'F05': ('vordruck_amtlich', 'vordruck'),
}
# Aus diesen Klassen wird die Stichprobe gezogen (F01 nur „nur_schriftlich“, so der Auftrag).
PROBE_KLASSEN = dict(HUERDE, F01=('nur_schriftlich',))

# Teile eines Gesetzes ohne Regelungsgehalt: weder Treffer noch Wörter.
OHNE = re.compile(r'^(?:eingangsformel|schlussformel|inhaltsuebersicht|inhaltsverzeichnis)')

B = 'A-Za-zÄÖÜäöüß'
WORT = re.compile(f'[{B}]+')


def w(muster, flags=0):
    """Muster mit Wortgrenzen; eingebaute Satznummern sind vorher entfernt."""
    return re.compile(f'(?<![{B}])(?:{muster})(?![{B}])', flags)


# ---------------------------------------------------------------- Text

# Satznummern und Sätze wie pruefungen/groessen/groessen.py (Strang E), hier ohne „|“ und „;“ als Grenze:
# Ein Satz endet an . ! ? vor einem Großbuchstaben, einer Ziffer, „ oder (, und an jedem Zeilenumbruch.
# Abweichend von dort beginnt eine Abkürzung an einer Wortgrenze, sonst endet „sind.“ nie einen Satz („d.“).
ABK = re.compile(
    r"(?<![A-Za-zÄÖÜäöüß])(?:Abs|Nr|S|Art|bzw|ggf|gem|z\. B|u\. a|v\. H|v\.H|v\. T|i\. V\. m|d\. h|ca|Ziff|lit|Buchst|"
    r"Anh|Anl|Kap|Abschn|Bek|Prot|Ges|ff|f|vgl|ABl|BGBl|RGBl|GBl|Tz|Rdnr|Rn|Mio|Mrd|St|Dr|o|s|u|z|v|i|d|e|g)\.$")
RE_SATZSTART = re.compile(r"(?:^\(\w{1,4}\) |^|[.;:?!] |\n)(?=\d)")


def normalisieren(text):
    """Entfernt angeklebte Satznummern („2Der …“). Greift nur, wenn der Absatz mit „1Wort“ beginnt."""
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
            nr, erwartet = "1", 1
        else:
            continue
        out.append(text[letzte:p])
        letzte = p + len(nr)
        erwartet += 1
    out.append(text[letzte:])
    return "".join(out)


def saetze(text):
    """Grenzen (start, ende) der Sätze."""
    grenzen = [0]
    for m in re.finditer(r"[.!?]\s+(?=[A-ZÄÖÜ„\d(])|\n", text):
        vor = text[max(0, m.start() - 12):m.start() + 1]
        if text[m.start()] == "." and (ABK.search(vor) or re.search(r"(?<![\d.])\d{1,2}\.$", vor)):
            continue
        grenzen.append(m.end())
    grenzen.append(len(text))
    return [(grenzen[i], grenzen[i + 1]) for i in range(len(grenzen) - 1) if grenzen[i + 1] > grenzen[i]]


def satz_index(grenzen, pos):
    for i, (a, b) in enumerate(grenzen):
        if a <= pos < b:
            return i
    return len(grenzen) - 1


def zitat(text, a, b, rand=300):
    """Der Satz, wenn er kurz genug ist, sonst höchstens 300 Zeichen um die Fundstelle."""
    s = text.strip()
    if len(s) <= rand:
        return ' '.join(s.split())
    luft = (rand - (b - a)) // 2
    x, y = max(0, a - luft), min(len(text), b + luft)
    s = text[x:y]
    if x > 0:
        s = '…' + s.split(' ', 1)[-1]
    if y < len(text):
        s = s.rsplit(' ', 1)[0] + '…'
    return ' '.join(s.split())


def in_anfuehrung(satz, pos):
    """Steht pos innerhalb von „…“? (Änderungsbefehle, zitierte Titel und Bezeichnungen)"""
    vor = satz[:pos]
    return vor.count('„') > vor.count('“')


# ---------------------------------------------------------------- Muster

# Eine Hürde ist geöffnet, wenn derselbe Satz einen elektronischen Weg nennt.
ELEKTRONISCH = w(r'elektronisch\w*|Textform|E-Mail|De-Mail|Datenfernübertragung|Datensatz\w*|'
                 r'Online\w*|digital\w*|qualifizierte[nr]? elektronische[nr]? Signatur')
# … und geschlossen, wenn dieser oder der nächste Satz die elektronische Form ausschließt.
AUSGESCHLOSSEN = re.compile(
    r'elektronische[nr]? Form[^.;]{0,40}(?:ist|sind|bleibt)? ?ausgeschlossen|'
    r'nicht in (?:der )?elektronischer Form|in elektronischer Form ist ausgeschlossen|'
    r'Ersetzung der schriftlichen Form durch die elektronische Form ist ausgeschlossen')
# „Dies gilt auch dann, wenn die Ersetzung … ausgeschlossen ist“ (§ 130e ZPO, § 46h ArbGG) öffnet den elektronischen Weg
GEOEFFNET = re.compile(r'auch dann, wenn die Ersetzung')
AENDERUNG = re.compile(r'(?:wird|werden) (?:durch|wie folgt)|ersetzt|gestrichen|eingefügt|angefügt|aufgehoben')

# ---- F01 Schriftform
F01 = w(r'[Ss]chriftlich(?:e[nrsm]?)?|Schriftform(?:erfordernis(?:ses)?)?')
# Prüfungsform statt Formanforderung: „schriftliche Prüfung“, „schriftlicher Teil“, „schriftlich zu bearbeiten“
F01_PRUEFUNG = re.compile(
    r'^\s*(?:(?:und|oder|bzw\.|sowie)\s+(?:mündlich|praktisch|fachpraktisch)\w*\s+)?(?:[\w-]+\s+){0,2}?'
    r'(?:Prüfung\w*|\w*[Pp]rüfung\w*|Prüfungsleistung\w*|Teil(?:s|e|en|prüfung\w*)?\b|Aufgabe\w*|Situationsaufgabe\w*|'
    r'Aufsichtsarbeit\w*|Arbeit(?:en)?\b|Klausur\w*|Hausarbeit\w*|Projektarbeit\w*|Ausarbeitung\w*|'
    r'Leistung\w*|Leistungsnachweis\w*|Lernerfolgskontrolle\w*|Fallstudie\w*|Fragen\b|Test\w*|'
    r'Aufgabenstellung\w*|Präsentationsunterlagen|Kenntnisprüfung|Hausaufgabe\w*|Bearbeitung\b|'
    r'Unterricht\w*|Lehrveranstaltung\w*|Übung(?:en)?\b|Teilergebnis\w*)'
    r'|^\s*(?:(?:und|oder)\s+(?:mündlich|praktisch)\w*\s+)?(?:zu\s+)?(?:bearbeiten|bearbeitet|lösen|gelöst|geprüft|prüfen|'
    r'abzulegen|abgelegt|durchzuführen|durchgeführt|zu durchführen|zu erbringen|erbracht)\b')
# Prüfungssatz: Wortschatz der Prüfungsordnungen ohne Wortschatz einer Eingabe. Dann ist „schriftlich“ die
# Prüfungsform („Die Prüfung ist schriftlich und mündlich durchzuführen“), keine Form einer Erklärung.
PRUEFUNGSSATZ = w(r'Prüfling\w*|Prüfungsteil\w*|Prüfungsleistung\w*|Prüfungsbereich\w*|Prüfungsfach|Prüfungsfächer\w*|'
                  r'Prüfungskandidat\w*|Prüfungsaufgabe\w*|Aufsichtsarbeit\w*|Klausur\w*|Situationsaufgabe\w*|'
                  r'Fachgespräch\w*|Auswahlverfahren\w*|(?:schriftliche|mündliche|praktische)[nr]? (?:Prüfung|Teil)\w*|'
                  r'Teil(?:e|s)? der (?:staatlichen )?Prüfung|\w*[Pp]rüfung (?:ist|wird) (?:\w+ )?(?:schriftlich|mündlich)|'
                  r'Arbeitsprojekt\w*|Gewichtung|gewichten|bestanden|Prüfungsdauer|Bearbeitungszeit\w*')
EINGABE = w(r'Antrag\w*|[Aa]nträge\w*|beantrag\w*|Zulassung\w*|Rücktritt\w*|zurück\w*|Widerspruch\w*|Einspruch\w*|'
            r'mitzuteilen|mitgeteilt|Mitteilung\w*|Bescheid\w*|Einwilligung\w*|Anmeldung\w*|anzumelden|angemeldet|'
            r'Rüge\w*|Beschwerde\w*|erklär\w*|Erklärung\w*|bekannt\w*|Zeugnis\w*|Bescheinigung\w*|Täuschung\w*|'
            r'Befreiung\w*|Anrechnung\w*|anzuzeigen|Anzeige\w*|Einwendung\w*|Begründung\w*|begründ\w*|Ausschluss\w*')
# Verfahrensart, keine Form einer Erklärung: „im schriftlichen Verfahren“ (ohne mündliche Verhandlung), Redetexte
F01_VERFAHREN = re.compile(r'^\s*(?:\w+\s+)?(?:Verfahren\w*|Umlaufverfahren\w*|Redetext\w*)')
# Stimmabgabe: Briefwahl und Umlaufbeschluss. Eine Papierform, aber eine Wahlart; eigene Klasse, nicht addiert.
F01_STIMME = re.compile(r'^\s*(?:\w+\s+)?(?:Stimmabgabe\w*|Abgabe der Stimme\w*|Wahl\b|gewählt|wählen|abstimmen\w*|'
                        r'abgestimmt|abzustimmen|Abstimmung\w*|Beschlussfassung\w*|Beschlußfassung\w*)')
# Mündlich oder schriftlich, mündlich und schriftlich: keine ausschließliche Form, oft nur Beschreibung
F01_MUENDLICH = re.compile(r'mündlich\w*\s+(?:oder|bzw\.|und|sowie)\s+(?:\w+\s+)?$|^\s*(?:oder|bzw\.|und|sowie)\s+(?:\w+\s+)?mündlich')
# Verneint: „bedarf nicht der Schriftform“, „keine Schriftform erforderlich“. „ohne schriftliche Zustimmung“ ist
# dagegen eine Anforderung und bleibt.
F01_VERNEINT = re.compile(r'(?:nicht|kein\w*|formlos|weder)\s+(?:\w+\s+){0,1}?(?:der\s+|in\s+|einer\s+)?$')
# Dokumentation im eigenen Haus, keine Erklärung an jemanden: „schriftlich festzulegen“, „schriftliche Arbeitsanweisungen“
F01_DOKU = re.compile(
    r'^\s*(?:\w+\s+){0,2}?(?:zu\s+)?(?:festzulegen|festgelegt\w*|festlegen|niederzulegen|niedergelegt\w*|festzuhalten|'
    r'festgehalten|dokumentier\w*|zu dokumentieren|aufzuzeichnen|aufgezeichnet|Aufzeichnung\w*|Dokumentation\w*|'
    r'Arbeitsanweisung\w*|Betriebsanweisung\w*|Verfahrensanweisung\w*|Anweisung\w*|Weisung\w*|Planung\w*|planen|'
    r'darzustellen|dargestellt|darzulegen|zu fixieren|fixiert|'
    r'Geschäftsordnung\w*|Organisationsplan\w*|Verfahrensbeschreibung\w*|Arbeitsplan\w*|Konzept\w*|'
    r'Ausbildungsnachweis\w*|Berichtsheft\w*)\b')
# Gebührentatbestand: „für schriftliche Auskünfte 50 Euro“ beschreibt eine Leistung, verlangt keine Form
GEBUEHR = re.compile(r'Euro\b|Gebühr|\bDM\b|Kostenschuld')

# ---- F02 persönliches Erscheinen, Niederschrift
PRAESENZ = (r'(?:zu )?(?:erscheinen|erscheint|vorzustellen|vorstellen|vorzusprechen|vorsprechen|abzugeben|abgeben|'
            r'abgegeben|vorzulegen|vorlegen|vorgelegt|einzureichen|eingereicht|zu beantragen|beantragen|beantragt|'
            r'zu stellen|gestellt|abzuholen|abholen|abgeholt|zu übergeben|'
            r'übergeben|zu erklären|erklären|anwesend)')  # „persönlich zu unterschreiben“ ist F04, kein Erscheinen
F02_NIEDERSCHRIFT = w(r'zur Niederschrift|zu Protokoll(?! \d)(?! Nr)')
# „persönlich haftende Gesellschafter“ ist kein Erscheinen (Runde 1: aktg/290)
F02_ERSCHEINEN = w(r'[Pp]ersönliche[ns]? Erscheinen\w*|[Pp]ersönlich(?:e[nrsm]?)? Anwesenheit|persönlich anwesend|'
                   r'(?:persönliche[nr]? )?Vorsprache|persönliche[nr]? Vorstellung|'
                   rf'(?:persönlich|in Person) (?!haftend)(?:\w+ ){{0,5}}?{PRAESENZ}')
F02_ANHOERUNG = w(r'[Pp]ersönlich(?:e[nr]?)? Anhörung|persönlich (?:\w+ ){0,3}?(?:anzuhören|anhören|angehört|zu hören|gehört)')
# Stimme persönlich abgeben: Urnenwahl gegen Briefwahl, eine Wahlart wie bei F01 (eigene Klasse, nicht addiert)
F02_STIMME = re.compile(r'Stimme\w*\s+(?:\w+\s+){0,2}?persönlich|persönlich\w*\s+(?:\w+\s+){0,2}?(?:Stimme|Stimmabgabe|wählen)')
# Gerichts- oder Gremienprotokoll statt Erklärung eines Beteiligten: „Die Entscheidungen sind zu Protokoll zu vermerken“
F02_VERMERK = re.compile(r'^\s*(?:zu\s+)?(?:vermerken|vermerkt|zu vermerken)\b')

# ---- F03 Beurkundung, Beglaubigung, Original, Mehrfachausfertigung
F03_BEURKUNDUNG = w(r'(?:notariell(?:e[nrsm]?)? )?(?:[Bb]eurkundung(?:en)?|beurkunde[nt]\w*)|'
                    r'notariell(?:e[nrsm]?)? (?:Urkunde|Form|Vertrag|Vertrages)')
F03_BEGLAUBIGUNG = w(r'(?:(?:öffentlich|amtlich|notariell)(?:e[nrsm]?)? )?(?:[Bb]eglaubigung(?:en)?|beglaubig(?:t|te[nrsm]?|en))')
F03_URSCHRIFT = w(r'Urschrift(?:en)?|[Uu]rschriftlich\w*|im Original')
F03_ORIGINALDOK = w(r'Original(?:dokument|unterlage|beleg|rechnung|urkunde|bescheinigung|exemplar|ausfertigung)\w*')
F03_ORIGINAL = w(r'Original(?:e|s|en)?')
# „Original“ ist nur dann eine Formhürde, wenn es um ein Schriftstück geht, das vorzulegen oder aufzubewahren ist
# (nicht das Original eines Kunstwerks, Original-Wasserfahrzeuge, Originale als Druckvorlage).
SCHRIFTSTUECK = re.compile(r'Urkunde|Bescheinigung|Unterlage|Dokument|Nachweis|Rechnung|Beleg|[Ss]chein|Zeugnis|'
                           r'Ausweis|Pass\b|Bescheid|Vollmacht|Erklärung|Kopie|Abschrift|Ablichtung|Formular|Vordruck|'
                           r'Antrag|Exemplar|Ausfertigung|Lizenz|Genehmigung|Zertifikat|Bericht|Protokoll|Abschnitt|'
                           r'Blatt|Karte|Brief|vorzulegen|einzureichen|beizufügen|aufzubewahren|übersenden|übermitteln',
                           re.I)
F03_MEHRFACH = w(r'in (?:zwei|drei|vier|fünf|sechs|doppelter|zweifacher|dreifacher|vierfacher|fünffacher|'
                 r'mehrfacher|\d+-?facher) Ausfertigung(?:en)?|in (?:zwei|drei|vier|fünf|doppelter|zweifacher|'
                 r'dreifacher|vierfacher) Stücke[n]?|in (?:zwei|drei|vier|fünf) Exemplaren|in (?:\w+ )?Doppel')
# Personenstand: „Beurkundung der Geburt“ ist die Eintragung ins Register, keine Form einer Erklärung
F03_PERSONENSTAND = re.compile(r'Geburt|Sterbefall|Eheschließung|Personenstand|Standesamt|Lebenspartnerschaft|'
                               r'Tod|Namensführung|Kindes|Register')
# „im Original oder in Kopie“: das Original ist nicht verlangt (die beglaubigte Abschrift zählt eigens)
F03_KOPIE = re.compile(r'Original\w*\s+oder\s+(?:\w+\s+){0,3}?(?:Foto)?(?:[Kk]opie|Ablichtung|Abschrift|Ausfertigung)|'
                       r'(?:[Kk]opie|Ablichtung|Abschrift)\w*\s+oder\s+(?:\w+\s+){0,2}?(?:im\s+)?Original')
# Die Form wird ersetzt oder gleichgestellt, nicht verlangt: „Statt einer beglaubigten Abschrift genügt …“,
# „gilt als beglaubigte Abschrift“, „stehen beglaubigten Abschriften gleich“
F03_ERSETZT_VOR = re.compile(r'(?:[Ss]tatt|[Aa]nstelle|[Aa]n Stelle|gilt als|gelten als)\s+(?:\w+\s+){0,3}?$')
F03_GLEICH_NACH = re.compile(r'^[^.;]{0,25}?\bgleich(?:gestellt)?\b')

# ---- F02 bis F04: Anordnung, Befugnis, Hinweis
# Ein Treffer zählt als Hürde nur, wenn sein Satz (bei Aufzählungen samt Einleitungssatz) etwas anordnet oder
# erlaubt: Modalverb, zu-Infinitiv, „bedarf“, „erforderlich“. Sonst ist die Form nur erwähnt (Bedingung,
# Rechtsfolge, Rechtsbehelf, Begriffsbestimmung), wie bei F05 „vordruck_erwaehnt“.
ANORDNUNG = w(r'muss|müssen|muß|soll|sollen|kann|können|darf|dürfen|bedarf|bedürfen|erfordert|erfordern|'
              r'erforderlich|notwendig|verpflichtet|verlangen|verlangt|vorgeschrieben|nichtig|unwirksam|wirksam|'
              r'setzt voraus|genügt|genügen|gewahrt|nur zulässig|'
              r'zu (?!(?:den|denen|deren|ihren|seinen|einen|diesen|jenen|allen|welchen|anderen|beiden|unseren|'
              r'keinen|eigenen|gleichen|einzelnen|folgenden|übrigen|sonstigen|Lasten)\b)[a-zäöü]+(?:en|ern|eln)|'
              r'(?:ab|an|auf|aus|bei|bekannt|bereit|da|dar|durch|ein|entgegen|fest|fort|frei|gegen|gegenüber|'
              r'gleich|her|heraus|herbei|hin|hinzu|kund|mit|nach|nieder|offen|statt|teil|um|vor|voran|vorbei|'
              r'weg|weiter|wieder|zurück|zusammen|zu|über|unter)zu[a-zäöü]{3,}(?:en|ern|eln)')
# Zuständigkeit statt Formanordnung: „Der Notar ist befugt, … zu beglaubigen“, „zur Unterzeichnung befugt“
BEFUGNIS = w(r'befugt|zuständig|Befugnis(?:se)?|Zu (?:ihren|seinen|deren) Aufgaben')
# Inhalt eines Hinweises oder Wahlausschreibens: „7. dass der Wahlvorschlag … unterzeichnet sein muss“
HINWEIS = re.compile(r'^\s*(?:\d+[a-z]?\.|[a-z]{1,2}\))\s+(?:den Hinweis,?\s+)?dass\b|Hinweis\w*,? dass|'
                     r'darauf hinzuweisen|hingewiesen')
# … oder ein Aufzählungsglied, dessen Einleitungssatz einen Hinweistext einleitet („Das Wahlausschreiben muss enthalten:“)
HINWEIS_EINL = re.compile(r'Wahlausschreiben|Bekanntmachung|Ausschreiben|Hinweis|Belehrung|Merkblatt')
# Statt Unterschrift genügt die Namenswiedergabe: kein Handzeichen nötig
F04_NAME = w(r'Namenswiedergabe|maschinell\w*')
LISTE = re.compile(r'\s*(?:\d+[a-z]?\.|[a-z]{1,2}\)|[a-z]\.)\s')
# Bildübertragung öffnet Erscheinen und Beglaubigung („Beglaubigung mittels Videokommunikation“)
VIDEO = w(r'Video\w*|Bild- und Tonübertragung\w*|Videokonferenz\w*')
NEIN_VOR = re.compile(r'(?:nicht|kein\w*|ohne|weder)\s+(?:\w+\s+){0,1}?(?:der\s+|einer\s+|in\s+)?(?:zu\s+)?$')

# ---- F04 Unterschrift
F04_EIGENHAENDIG = w(r'[Ee]igenhändig\w*|[Hh]andschriftlich\w*|Namensunterschrift(?:en)?')
F04_UNTERSCHRIFT = w(r'Unterschrift(?:en)?|unterschreib\w*|unterschrieb\w*|[Uu]nterzeichn(?:et|en|ung|ete[nrs]?)\w*|'
                     r'gegenzuzeichnen|gegengezeichnet|Gegenzeichnung')
# Völkerrechtliche Verträge: „das am 3. März 1999 unterzeichnete Abkommen“, „seit der Unterzeichnung“
F04_VERTRAG = re.compile(
    r'(?:unterzeichnete[nrs]?|Unterzeichnung)\s+(?:\w+\s+){0,3}?(?:Abkommen|Übereinkommen|Vertrag|Vertrages|Vertrags|'
    r'Protokoll|Protokolls|Notenwechsel|Vereinbarung|Zusatzabkommen|Änderungsprotokoll|Abkommens|Übereinkommens|'
    r'Schlussakte|Charta|Konvention|Statut|Satzung)|'
    r'(?:Abkommen|Übereinkommen|Vertrag|Protokoll|Notenwechsel|Vereinbarung)\w*\s+(?:\w+\s+){0,6}?unterzeichnet|'
    r'(?:\d{4}|\d\.)\s+(?:in|zu)\s+[A-ZÄÖÜ][\w-]+\s+unterzeichnet|unterzeichnet(?:e[nrs]?)?\s+(?:in|zu)\s+[A-ZÄÖÜ]|'
    r'Unterzeichnerstaat\w*|zur Unterzeichnung aufgelegt|'
    r'(?:unterzeichnete[nrs]?|Unterzeichnung)\s+[^.;]{0,160}?(?:Abkommen|Übereinkommen|Vertrag|Vertrages|Vertrags|'
    r'Notenwechsel|Konvention|Charta)')
# „drohende Unterzeichnung“ im EEG und KVBG: Ausschreibung unterdeckt, keine Unterschrift
F04_UNTERDECKUNG = re.compile(r'Gebot|Ausschreibung|Zuschlag')
# Formularfeld in Anlagen: „(Unterschrift)“, „| Unterschrift |“, „……… Unterschrift“
F04_FELD_VOR = re.compile(r'(?:\(|\||\.{3}|…|_{3})\s*(?:\w+\s+){0,2}?$')
F04_FELD_NACH = re.compile(r'^\w*\s*(?:\)|\|)|^[^.;()|]{0,50}\)')
# Verneint oder erlassen: „nicht zu unterzeichnende Hinweis“, „der Unterschrift bedarf es nicht“, „können fehlen“
VERNEINT_VOR = re.compile(r'(?:nicht|kein\w*|ohne)\s+(?:\w+\s+){0,1}?(?:zu\s+)?$')
VERNEINT_NACH = re.compile(r'^[^;]{0,70}?(?:bedarf es nicht|nicht erforderlich|ist nicht|sind nicht|fehlen|entfällt|'
                           r'nicht unterschrieben|nicht unterzeichnet)')

# ---- F05 Vordruck, Formblatt
F05_AMTLICH = w(r'amtlich (?:vorgeschriebene[mnr]?|bestimmte[mnr]?|festgelegte[mnr]?) (?:Vordruck\w*|Muster\w*|Formular\w*|Formblatt\w*)')
F05_VORDRUCK = w(rf'[{B}]*(?:[Vv]ordruck|[Ff]ormblatt|[Ff]ormblätt|[Ff]ormular)(?:e|s|es|en|n|er|ern)?')
F05_GEGEN = w(r'amtlich (?:vorgeschriebene[mnr]?|bestimmte[mnr]?) Datensatz\w*|Datenfernübertragung|'
              r'elektronische[ns]? (?:Formular|Vordruck)\w*|Online-Formular\w*|amtlich bestimmte[nr]? Schnittstelle')
F05_KEIN = re.compile(r'Formularverwend|Formularvertr|Formularbuch|Lastschrift')
# Ein Vordruck ist eine Hürde, wenn der Satz seine Benutzung verlangt; sonst ist er nur erwähnt.
F05_BENUTZEN = w(r'verwenden|zu verwenden|verwendet|benutzen|zu benutzen|benutzt|auszufüllen|ausgefüllt\w*|'
                 r'zu stellen|zu beantragen|abzugeben|einzureichen|mitzuteilen|anzuzeigen|anzumelden|zu erstatten|'
                 r'zu übermitteln|vorzulegen|zu erteilen|auszustellen|zu erklären|zu führen|zu leisten|'
                 r'(?:nach|auf|mit|mittels|gemäß) (?:dem |den |einem |der )?(?:\w+ ){0,2}?'
                 r'(?:[\w]*[Vv]ordruck|[\w]*[Ff]ormblatt|[\w]*[Ff]ormular)\w*|unter Verwendung')
# Formblatt als Gliederung eines Abschlusses oder Meldebogens (RechKredV, BerVersV): Aufbau, kein Papier
F05_GLIEDERUNG = re.compile(r'Bilanz|Gewinn- und Verlust|Posten|Gliederung|Jahresabschluss|Konzernabschluss|'
                            r'Formblatt \d|Formular [A-Z]\.\d|Formblätter \d|Kontoform|Staffelform|Abschlussstichtag')

# ---- für alle Codes
# Kosten- und Gebührenrecht beschreibt Leistungen („beglaubigte Abschrift: 15 Euro“), verlangt keine Form
KOSTENRECHT = re.compile(r'^bund/(?:gnotkg|gkg\b|gkg-|famgkg|jveg|rvg|[\w-]*kostv|[\w-]*gebv|[\w-]*gebo|'
                         r'[\w-]*kostg|[\w-]*gebg)')
ERMAECHTIGUNG = re.compile(r'wird ermächtigt|werden ermächtigt|durch Rechtsverordnung (?:\w+ ){0,6}?(?:zu )?'
                           r'(?:bestimmen|regeln|vorschreiben|festlegen|einzuführen)')

KLASSEN = {
    'F01': ('nur_schriftlich', 'elektronisch_ausgeschlossen', 'schriftlich_oder_elektronisch',
            'neben_muendlich', 'dokumentation', 'stimmabgabe', 'fehltreffer_verdacht'),
    'F02': ('erscheinen', 'anhoerung', 'niederschrift', 'mit_elektronischer_alternative', 'stimmabgabe', 'erwaehnt',
            'fehltreffer_verdacht'),
    'F03': ('beurkundung', 'beglaubigung', 'original', 'mehrfach', 'mit_elektronischer_alternative',
            'original_oder_kopie', 'erwaehnt', 'fehltreffer_verdacht'),
    'F04': ('eigenhaendig', 'unterschrift', 'mit_elektronischer_alternative', 'formularfeld', 'erwaehnt',
            'fehltreffer_verdacht'),
    'F05': ('vordruck_amtlich', 'vordruck', 'vordruck_erwaehnt', 'vordruck_oder_elektronisch', 'datensatz_dfue',
            'fehltreffer_verdacht'),
}


# ---------------------------------------------------------------- Erkennung

def finde(text, formteil=False, gesetz=''):
    """Alle Treffer eines (rohen) Absatztextes.

    formteil: Der Absatz gehört zu einer Anlage, einem Muster oder einer Tabelle (Formularfelder, Tabellenzeilen).
    gesetz: Kennung des Gesetzes („bund/gnotkg“), für die Regel zum Kostenrecht.
    Ergebnis: Liste von dict(code, klasse, grund, start, ende, wort, satz, satz_start, text) mit Positionen im
    normalisierten Text.
    """
    text = normalisieren(text)
    grenzen = saetze(text)
    out = []
    belegt = []  # (start, ende, code) schon vergebener Stellen, damit sich Muster eines Codes nicht doppeln
    kosten = bool(KOSTENRECHT.match(gesetz))

    def satz_von(pos):
        i = satz_index(grenzen, pos)
        a, b = grenzen[i]
        nach = grenzen[i + 1] if i + 1 < len(grenzen) else (b, b)
        return a, b, text[a:b], text[nach[0]:nach[1]]

    def neu(code, m, klasse, grund=''):
        for a, b, c in belegt:
            if c == code and a < m.end() and m.start() < b:
                return
        belegt.append((m.start(), m.end(), code))
        sa, sb, satz, _ = satz_von(m.start())
        out.append({'code': code, 'klasse': klasse, 'grund': grund, 'start': m.start(), 'ende': m.end(),
                    'wort': m.group(0), 'satz': satz.strip(), 'satz_start': sa, 'text': text})

    def gemeinsam(m, satz, sa):
        """Regeln, die für alle Codes gelten: Zitat, Änderungsbefehl, Kostenrecht, Ermächtigung."""
        if in_anfuehrung(satz, m.start() - sa):
            return 'aenderungsbefehl' if AENDERUNG.search(satz) else 'zitat'
        if kosten or (GEBUEHR.search(satz) and (formteil or re.match(r'\d+[a-z]?\.\s', satz))):
            return 'kostenrecht'
        if ERMAECHTIGUNG.search(satz):
            return 'ermaechtigung'
        return ''

    # F01
    for m in F01.finditer(text):
        sa, sb, satz, folgesatz = satz_von(m.start())
        g = gemeinsam(m, satz, sa)
        nach = text[m.end():sb]
        vor = text[max(sa, m.start() - 30):m.start()]
        if g:
            neu('F01', m, 'fehltreffer_verdacht', g)
        elif F01_VERNEINT.search(vor):
            neu('F01', m, 'fehltreffer_verdacht', 'verneint')
        elif F01_PRUEFUNG.search(nach) or (PRUEFUNGSSATZ.search(satz) and not EINGABE.search(satz)):
            neu('F01', m, 'fehltreffer_verdacht', 'pruefungsform')
        elif F01_VERFAHREN.search(nach):
            neu('F01', m, 'fehltreffer_verdacht', 'verfahrensart')
        elif F01_STIMME.search(nach):
            neu('F01', m, 'stimmabgabe')
        elif formteil and ' | ' in satz:
            neu('F01', m, 'fehltreffer_verdacht', 'tabelle')
        elif ((AUSGESCHLOSSEN.search(satz) or AUSGESCHLOSSEN.search(folgesatz))
              and not GEOEFFNET.search(satz + folgesatz)):
            neu('F01', m, 'elektronisch_ausgeschlossen')
        elif F01_MUENDLICH.search(vor) or F01_MUENDLICH.search(nach[:25]):
            neu('F01', m, 'neben_muendlich')
        elif ELEKTRONISCH.search(satz):
            neu('F01', m, 'schriftlich_oder_elektronisch')
        elif F01_DOKU.search(nach):
            neu('F01', m, 'dokumentation')
        else:
            neu('F01', m, 'nur_schriftlich')

    def mit_einleitung(pos):
        """Satz samt Einleitungssatz, wenn er ein Aufzählungsglied ist („Dem Antrag sind beizufügen:“ / „1. …“)."""
        i = satz_index(grenzen, pos)
        satz = text[grenzen[i][0]:grenzen[i][1]]
        j = i
        while j > 0 and LISTE.match(text[grenzen[j][0]:grenzen[j][1]]) and i - j < 40:
            j -= 1
        if j < i:
            einl = text[grenzen[j][0]:grenzen[j][1]]
            if len(einl) < 80 and j > 0:  # „Es muss folgende Angaben enthalten:“ – wer „es“ ist, steht davor
                einl = text[grenzen[j - 1][0]:grenzen[j - 1][1]] + ' ' + einl
            if einl.rstrip().endswith(':') or not LISTE.match(einl):
                return einl + ' ' + satz
        return satz

    def hinweis_befugnis_verneint(code, m, satz, sa, sb):
        """Gemeinsame Ausschlüsse für F02 bis F04; gibt den Grund oder ''."""
        vor = text[max(sa, m.start() - 30):m.start()]
        mit = mit_einleitung(m.start())
        # Einleitung: der Satz davor bei Aufzählungsgliedern, sonst der Satzteil bis zum letzten „:“ vor dem Treffer
        einl = mit[:len(mit) - len(satz)] + satz[:max(0, satz.rfind(':', 0, m.start() - sa))]
        if HINWEIS.search(satz) or HINWEIS_EINL.search(einl):
            return 'hinweisinhalt'
        if code != 'F02' and BEFUGNIS.search(mit):
            return 'befugnis'
        if NEIN_VOR.search(vor) or VERNEINT_NACH.search(text[m.end():sb]):
            return 'verneint'
        return ''

    # F02
    for muster, klasse in ((F02_ERSCHEINEN, 'erscheinen'), (F02_ANHOERUNG, 'anhoerung'),
                           (F02_NIEDERSCHRIFT, 'niederschrift')):
        for m in muster.finditer(text):
            sa, sb, satz, _ = satz_von(m.start())
            g = gemeinsam(m, satz, sa) or hinweis_befugnis_verneint('F02', m, satz, sa, sb)
            if g:
                neu('F02', m, 'fehltreffer_verdacht', g)
            elif formteil and '|' in text[max(0, m.start() - 100):m.end() + 100]:
                neu('F02', m, 'fehltreffer_verdacht', 'tabelle')
            elif klasse == 'niederschrift' and F02_VERMERK.search(text[m.end():sb]):
                neu('F02', m, 'fehltreffer_verdacht', 'gerichtsprotokoll')
            elif klasse == 'erscheinen' and F02_STIMME.search(satz):
                neu('F02', m, 'stimmabgabe')
            elif ELEKTRONISCH.search(satz) or VIDEO.search(satz):
                neu('F02', m, 'mit_elektronischer_alternative')
            elif not ANORDNUNG.search(mit_einleitung(m.start())):
                neu('F02', m, 'erwaehnt')
            else:
                neu('F02', m, klasse)

    # F03
    for muster, klasse in ((F03_MEHRFACH, 'mehrfach'), (F03_BEURKUNDUNG, 'beurkundung'),
                           (F03_BEGLAUBIGUNG, 'beglaubigung'), (F03_URSCHRIFT, 'original'),
                           (F03_ORIGINALDOK, 'original'), (F03_ORIGINAL, 'original')):
        for m in muster.finditer(text):
            sa, sb, satz, _ = satz_von(m.start())
            g = gemeinsam(m, satz, sa) or hinweis_befugnis_verneint('F03', m, satz, sa, sb)
            if g:
                neu('F03', m, 'fehltreffer_verdacht', g)
            elif GEBUEHR.search(satz):
                neu('F03', m, 'fehltreffer_verdacht', 'kostenrecht')
            elif klasse == 'beurkundung' and F03_PERSONENSTAND.search(satz):
                neu('F03', m, 'fehltreffer_verdacht', 'personenstand')
            elif muster is F03_ORIGINAL and not SCHRIFTSTUECK.search(satz):
                neu('F03', m, 'fehltreffer_verdacht', 'kein_schriftstueck')
            elif formteil and '|' in text[max(0, m.start() - 100):m.end() + 100]:
                neu('F03', m, 'fehltreffer_verdacht', 'tabelle')
            elif (F03_ERSETZT_VOR.search(text[max(sa, m.start() - 40):m.start()])
                  or F03_GLEICH_NACH.search(text[m.end():sb])):
                neu('F03', m, 'fehltreffer_verdacht', 'ersetzt_oder_gleichgestellt')
            elif ELEKTRONISCH.search(satz) or VIDEO.search(satz):
                neu('F03', m, 'mit_elektronischer_alternative')
            elif klasse == 'original' and F03_KOPIE.search(satz):
                neu('F03', m, 'original_oder_kopie')
            elif not ANORDNUNG.search(mit_einleitung(m.start())):
                neu('F03', m, 'erwaehnt')
            else:
                neu('F03', m, klasse)

    # F04
    for muster, klasse in ((F04_EIGENHAENDIG, 'eigenhaendig'), (F04_UNTERSCHRIFT, 'unterschrift')):
        for m in muster.finditer(text):
            sa, sb, satz, _ = satz_von(m.start())
            g = gemeinsam(m, satz, sa) or hinweis_befugnis_verneint('F04', m, satz, sa, sb)
            vor = text[max(sa, m.start() - 30):m.start()]
            if g:
                neu('F04', m, 'fehltreffer_verdacht', g)
            elif F04_VERTRAG.search(satz):
                neu('F04', m, 'fehltreffer_verdacht', 'vertragszitat')
            elif m.group(0).lower().startswith('unterzeichn') and F04_UNTERDECKUNG.search(satz):
                neu('F04', m, 'fehltreffer_verdacht', 'unterdeckung')
            elif formteil and (F04_FELD_VOR.search(vor) or F04_FELD_NACH.search(text[m.end():sb])
                               or (len(satz) <= 80 and not re.search(
                                   r'\b(?:ist|sind|muss|müssen|hat|haben|wird|werden)\b', satz))):
                neu('F04', m, 'formularfeld')
            elif ELEKTRONISCH.search(satz) or F04_NAME.search(satz):
                neu('F04', m, 'mit_elektronischer_alternative')
            elif not ANORDNUNG.search(mit_einleitung(m.start())):
                neu('F04', m, 'erwaehnt')
            else:
                neu('F04', m, klasse)

    # F05: zuerst das Gegenstück, dann der amtliche Vordruck, dann jeder Vordruck
    for m in F05_GEGEN.finditer(text):
        neu('F05', m, 'datensatz_dfue')
    for muster, klasse in ((F05_AMTLICH, 'vordruck_amtlich'), (F05_VORDRUCK, 'vordruck')):
        for m in muster.finditer(text):
            if F05_KEIN.search(m.group(0)):
                continue
            sa, sb, satz, _ = satz_von(m.start())
            g = gemeinsam(m, satz, sa)
            if g:
                neu('F05', m, 'fehltreffer_verdacht', g)
            elif F05_GLIEDERUNG.search(satz):
                neu('F05', m, 'fehltreffer_verdacht', 'gliederungsschema')
            elif F05_GEGEN.search(satz) or ELEKTRONISCH.search(satz):
                neu('F05', m, 'vordruck_oder_elektronisch')
            elif klasse == 'vordruck' and not F05_BENUTZEN.search(satz):
                neu('F05', m, 'vordruck_erwaehnt')
            else:
                neu('F05', m, klasse)
    out.sort(key=lambda t: (t['start'], t['code']))
    return out


# ---------------------------------------------------------------- Lauf

def gesetze():
    for pfad in sorted(glob.glob(os.path.join(DATEN, '*.json'))):
        with open(pfad, encoding='utf-8') as f:
            yield json.load(f)


def beleg_fn():
    sys.path.insert(0, WURZEL)
    from rechtslint.befunde import beleg  # Linkform von Strang A, eine Stelle für alle Befunddateien
    return beleg


def zaehlen():
    beleg = beleg_fn()
    treffer, zeilen, gesehen = [], [], set()
    for g in gesetze():
        z = collections.Counter()
        woerter = 0
        for n in g.get('normen', []):
            if n.get('status') != 'geltend':
                continue
            slug = n['id'].rsplit('/', 1)[1]
            if OHNE.match(slug):
                continue
            formteil = bool(re.match(r'(?:anlage|anhang|muster|formblatt|tabelle)', slug))
            for ab in n.get('absaetze', []):
                if ab.get('weggefallen'):
                    continue
                text = ab.get('text') or ''
                if not text:
                    continue
                woerter += len(WORT.findall(text))
                for t in finde(text, formteil or bool(ab.get('tabelle')), g['id']):
                    t.update(ort=n['id'], absatz=ab.get('nr'), gesetz=g['id'], beleg=beleg(g, n))
                    t['schluessel'] = f"{n['id']}|{ab.get('nr')}|{t['start']}|{t['code']}"
                    while t['schluessel'] in gesehen:  # doppelte Absatznummer in einer Anlage
                        t['schluessel'] += '#'
                    gesehen.add(t['schluessel'])
                    treffer.append(t)
                    z[(t['code'], t['klasse'])] += 1
        zeilen.append((g, woerter, z))
    return treffer, zeilen


def ist_huerde(t):
    return t['klasse'] in HUERDE[t['code']]


def lesungen():
    pfad = os.path.join(HIER, 'lesungen.tsv')
    if not os.path.exists(pfad):
        return {}
    with open(pfad, encoding='utf-8') as f:
        return {z['schluessel']: z for z in csv.DictReader(f, delimiter='\t')}


def schreibe_tsv(pfad, kopf, zeilen):
    os.makedirs(os.path.dirname(pfad), exist_ok=True)
    with open(pfad, 'w', newline='', encoding='utf-8') as f:
        wr = csv.writer(f, delimiter='\t', lineterminator='\n')
        wr.writerow(kopf)
        wr.writerows(zeilen)


def kontext(t, rand=160):
    text, a, b = t['text'], t['start'], t['ende']
    s = text[max(0, a - rand):a] + '[[' + text[a:b] + ']]' + text[b:b + rand]
    return ' '.join(s.replace('\t', ' ').split())


def stichprobe(treffer):
    """Je Code 50 zufällige Treffer aus den Hürdenklassen, Seed 20261210, Pool nach Schlüssel sortiert."""
    proben = {}
    for code in CODES:
        pool = sorted((t for t in treffer if t['code'] == code and t['klasse'] in PROBE_KLASSEN[code]),
                      key=lambda t: t['schluessel'])
        proben[code] = random.Random(SEED).sample(pool, min(N_PROBE, len(pool)))
    return proben


def main():
    treffer, zeilen = zaehlen()
    les = lesungen()

    # befunde/F0x.jsonl
    for code in CODES:
        with open(os.path.join(BEFUNDE, f'{code}.jsonl'), 'w', encoding='utf-8') as f:
            for i, t in enumerate(x for x in treffer if x['code'] == code):
                l = les.get(t['schluessel'])
                notiz = f"Messgröße, kein Fehler; Wort „{t['wort']}“"
                if t['grund']:
                    notiz += f"; Verdacht: {t['grund']}"
                if l and l.get('urteil'):
                    notiz += f"; Stichprobe: {l['urteil']}, {l['begruendung']}"
                f.write(json.dumps({
                    'id': f'{code}-{i + 1:06d}', 'code': code, 'ort': t['ort'], 'absatz': t['absatz'],
                    'zitat': zitat(t['satz'], t['start'] - t['satz_start'], t['ende'] - t['satz_start']),
                    'stufe': 'kandidat', 'pruefstufe': 'L2', 'herkunft': 'ungeprueft', 'beleg': t['beleg'],
                    'notiz': notiz, 'vorschlag': '', 'klasse': t['klasse'], 'wort': t['wort'],
                    'schluessel': t['schluessel']}, ensure_ascii=False) + '\n')

    # zaehlung.tsv
    spalten = [(c, k) for c in CODES for k in KLASSEN[c]]
    kopf = ['gesetz', 'abk', 'woerter', 'huerden', 'huerden_je_10000'] + \
           [c for c in CODES] + [f'{c}_{k}' for c, k in spalten]
    rows = []
    for g, woerter, z in zeilen:
        h = sum(v for (c, k), v in z.items() if k in HUERDE[c])
        rows.append([g['id'], g.get('abk', ''), woerter, h, round(10000 * h / woerter, 2) if woerter else 0.0] +
                    [sum(z[(c, k)] for k in KLASSEN[c] if k in HUERDE[c]) for c in CODES] +
                    [z[s] for s in spalten])
    rows.sort(key=lambda r: (-r[3], r[0]))
    schreibe_tsv(os.path.join(HIER, 'zaehlung.tsv'), kopf, rows)

    # Stichproben
    proben = stichprobe(treffer)
    quoten = {}
    for code, zs in proben.items():
        out = []
        for i, t in enumerate(zs, 1):
            l = les.get(t['schluessel'], {})
            out.append([f'{code}-probe-{i:02d}', t['schluessel'], t['ort'], t['absatz'] or '', t['klasse'],
                        t['wort'], kontext(t), t['beleg'], l.get('urteil', ''), l.get('begruendung', '')])
        schreibe_tsv(os.path.join(STICHPROBEN, f'{code}.tsv'),
                     ['nr', 'schluessel', 'ort', 'absatz', 'klasse', 'wort', 'kontext', 'beleg', 'urteil',
                      'begruendung'], out)
        u = collections.Counter(r[8] for r in out)
        quoten[code] = u

    # Frühere Runden (F0x-runde1.tsv …): von Hand aufgehoben, hier nur die Lesungen nachgetragen
    for pfad in sorted(glob.glob(os.path.join(STICHPROBEN, 'F0?-runde*.tsv'))):
        with open(pfad, encoding='utf-8') as f:
            alt = list(csv.reader(f, delimiter='\t'))
        kopf, zeilen_alt = alt[0], alt[1:]
        iu, ib, isch = kopf.index('urteil'), kopf.index('begruendung'), kopf.index('schluessel')
        for r in zeilen_alt:
            l = les.get(r[isch], {})
            r[iu], r[ib] = l.get('urteil', ''), l.get('begruendung', '')
        schreibe_tsv(pfad, kopf, zeilen_alt)
        quoten[os.path.basename(pfad)[:-4]] = collections.Counter(r[iu] for r in zeilen_alt)

    # Übersicht auf die Konsole
    print(f'{len(zeilen)} Gesetze, {sum(r[2] for r in rows)} Wörter, {len(treffer)} Treffer')
    for code in CODES:
        ts = [t for t in treffer if t['code'] == code]
        k = collections.Counter(t['klasse'] for t in ts)
        hg = {t['gesetz'] for t in ts if ist_huerde(t)}
        print(f"{code}: {len(ts)} Treffer, Hürden {sum(v for kl, v in k.items() if kl in HUERDE[code])} "
              f"in {len(hg)} Gesetzen; " + ', '.join(f'{kl} {k[kl]}' for kl in KLASSEN[code]))
        for name in sorted(q for q in quoten if q.startswith(code)):
            print(f"     Stichprobe {name}: {dict(quoten[name])}")


if __name__ == '__main__':
    main()
