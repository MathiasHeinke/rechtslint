"""Grenzwerttests für den Extraktor. Jeder Satz ist ein echter Absatz aus daten/bund/,
Kennung im Namen der Testmethode oder im Kommentar."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from groessen import groessen, zahlwort, ordnungswort  # noqa: E402


def finde(text, roh):
    """Die eine Größe, deren Rohtext `roh` ist."""
    gs = [g for g in groessen(text)[0] if g["roh"] == roh]
    if len(gs) != 1:
        raise AssertionError(f"{roh!r}: {len(gs)} Treffer in {[g['roh'] for g in groessen(text)[0]]}")
    return gs[0]


class Zahlen(unittest.TestCase):
    def test_leerzeichen_als_tausendertrenner(self):
        # bund/abgg/46 Abs. 1
        t = ("(1) Mitglieder des Bundestages, die gegen Entgelt gerichtlich oder außergerichtlich für die "
             "Bundesrepublik Deutschland auftreten, haben dem Präsidenten die Übernahme der Vertretung anzuzeigen, "
             "wenn das Honorar den Betrag von 1 000 Euro übersteigt.")
        g = finde(t, "1 000 Euro")
        self.assertEqual((g["art"], g["wert"], g["zeichen"], g["bezug"]), ("geld", 100000, ">", "honorar"))

    def test_tausenderpunkt(self):
        # bund/abgg/12 Abs. 5
        t = ("(5) Der Präsident des Bundestages erhält eine monatliche Amtsaufwandsentschädigung von 1.023 Euro, "
             "seine Stellvertreter erhalten eine monatliche Amtsaufwandsentschädigung von 307 Euro.")
        self.assertEqual(finde(t, "1.023 Euro")["wert"], 102300)
        self.assertEqual(finde(t, "307 Euro")["wert"], 30700)

    def test_dezimalkomma_vom_hundert_und_hoechstens(self):
        # bund/afbg/14 Abs. 3
        t = ("(3) Für die Verwaltung und Einziehung der Darlehen nach § 18 erhält die Kreditanstalt für Wiederaufbau "
             "neben den notwendigen Kosten der Rechtsverfolgung jeweils für zwölf Monate eine "
             "Verwaltungskostenpauschale in Höhe von 2,5 vom Hundert des Restdarlehens, höchstens jedoch 128 Euro.")
        p = finde(t, "2,5 vom Hundert")
        self.assertEqual((p["art"], p["wert"], p["einheit"]), ("prozent", 2.5, "%"))
        e = finde(t, "128 Euro")
        self.assertEqual((e["wert"], e["zeichen"]), (12800, "<="))
        # „§ 18“ ist eine Nummer, keine Größe
        self.assertFalse(any(g["roh"].startswith("18") for g in groessen(t)[0]))

    def test_dezimalkomma_im_cent_betrag(self):
        # bund/afbg/24 Abs. 2
        t = ("(2) Der monatliche Zuschuss für den Unterhaltsbeitrag und der Zuschuss für die Kinderbetreuung nach "
             "§ 10 Absatz 3 und § 12 Absatz 2 werden bei Restbeträgen bis zu 0,49 Euro auf volle Euro abgerundet und "
             "bei Restbeträgen ab 0,50 Euro auf volle Euro aufgerundet.")
        self.assertEqual((finde(t, "0,49 Euro")["wert"], finde(t, "0,49 Euro")["zeichen"]), (49, "<="))
        self.assertEqual((finde(t, "0,50 Euro")["wert"], finde(t, "0,50 Euro")["zeichen"]), (50, ">="))

    def test_millionen(self):
        # bund/aa-gerstv/2 Abs. 4
        t = ("(4) Der Erstattungsbetrag für Leistungen zur Teilhabe für das Jahr 2016 beträgt 80 Millionen Euro. "
             "Dieser Betrag wird ab dem Jahr 2017 jährlich um 4 Millionen Euro gemindert.")
        self.assertEqual(finde(t, "80 Millionen Euro")["wert"], 80_000_000 * 100)
        self.assertEqual(finde(t, "4 Millionen Euro")["wert"], 4_000_000 * 100)

    def test_ausgeschriebene_zahlen(self):
        # bund/aappo/1 Abs. 1
        t = ("(1) Die pharmazeutische Ausbildung umfaßt\n1. ein Studium der Pharmazie von vier Jahren an einer "
             "Universität;\n2. eine Famulatur von acht Wochen;\n3. eine praktische Ausbildung von zwölf Monaten;\n"
             "4. die Pharmazeutische Prüfung, die in drei Prüfungsabschnitten abzulegen ist.")
        self.assertEqual((finde(t, "vier Jahren")["wert"], finde(t, "vier Jahren")["zeichen"]), (4, "="))
        self.assertEqual(finde(t, "acht Wochen")["einheit"], "Woche")
        self.assertEqual(finde(t, "zwölf Monaten")["wert"], 12)
        # Listennummern „1.“ bis „4.“ sind keine Größen
        self.assertEqual(len(groessen(t)[0]), 3)

    def test_zahlwoerter(self):
        self.assertEqual(zahlwort("vierundzwanzig"), 24)
        self.assertEqual(zahlwort("dreihundertsechzig"), 360)
        self.assertEqual(zahlwort("anderthalb"), 1.5)
        self.assertEqual(ordnungswort("achtzehnten"), 18)

    def test_eineinhalb(self):
        # bund/gfwtdbwvdv/15 Abs. 2
        g = finde("(2) Der mündliche Teil des Auswahlverfahrens dauert in der Regel eineinhalb Arbeitstage.",
                  "eineinhalb Arbeitstage")
        self.assertEqual((g["wert"], g["einheit"]), (1.5, "Arbeitstag"))

    def test_bruch_die_haelfte(self):
        # bund/1-dm-goldm-nzg/15 Abs. 5
        g = finde("(5) Der Stiftungsrat ist beschlussfähig, wenn mehr als die Hälfte seiner Mitglieder anwesend ist.",
                  "die Hälfte")
        self.assertEqual((g["art"], g["wert"], g["zeichen"]), ("anteil", 0.5, ">"))

    def test_bruch_im_zahlwort_wird_nicht_falsch_gelesen(self):
        # bund/di-teng/1: „dreiunddreißigeindrittel vom Hundert“ kennt der Extraktor nicht (Schwäche,
        # siehe README); er darf daraus aber keine falsche Zahl machen.
        t = "Sie beträgt dreiunddreißigeindrittel vom Hundert des Amtsgehalts eines Bundesministers."
        self.assertEqual(groessen(t)[0], [])

    def test_estg_satznummern(self):
        # bund/estg/10c: angeklebte Satznummern („2Im Fall“) dürfen keine Zahl werden
        t = ("1Für Sonderausgaben nach § 10 Absatz 1 Nummer 4, 5, 7 und 9 sowie Absatz 1a und nach § 10b wird ein "
             "Pauschbetrag von 36 Euro abgezogen (Sonderausgaben-Pauschbetrag), wenn der Steuerpflichtige nicht "
             "höhere Aufwendungen nachweist. 2Im Fall der Zusammenveranlagung von Ehegatten verdoppelt sich der "
             "Sonderausgaben-Pauschbetrag.")
        gs, norm = groessen(t)
        self.assertEqual([(g["roh"], g["wert"]) for g in gs], [("36 Euro", 3600)])
        self.assertNotIn("2Im", norm)


class Daten(unittest.TestCase):
    def test_31_juni_ungueltig(self):
        # bund/lngg/13 Abs. 3 (T01 gehört Strang A; hier nur die Erkennung)
        t = ("(3) Für Verfahrensschritte, bei denen von einer Regelung nach den §§ 3 bis 10 Gebrauch gemacht worden "
             "ist und die mit Ablauf des 31. Juni 2025 noch nicht abgeschlossen sind, gelten die Bestimmungen "
             "dieses Gesetzes bis zum Abschluss des jeweiligen Verfahrensschrittes weiter.")
        g = finde(t, "31. Juni 2025")
        self.assertTrue(g.get("ungueltig"))
        # „§§ 3 bis 10“ ist kein Intervall
        self.assertFalse(any(x["zeichen"] == "intervall" for x in groessen(t)[0]))

    def test_vom_an(self):
        self.assertEqual(finde("Vom 1. Januar 2020 an gilt Folgendes.", "1. Januar 2020")["zeichen"], ">=")


class Grenzen(unittest.TestCase):
    def test_lebensjahr_ab_vollendung(self):
        # bund/alg/12 Abs. 2
        t = ("(2) Landwirte können die Altersrente frühestens ab Vollendung des 65. Lebensjahres vorzeitig in "
             "Anspruch nehmen, wenn die Wartezeit von 35 Jahren erfüllt ist.")
        g = finde(t, "ab Vollendung des 65. Lebensjahres")
        self.assertEqual((g["art"], g["wert"], g["zeichen"]), ("alter", 65, ">="))
        self.assertEqual(finde(t, "35 Jahren")["zeichen"], "=")

    def test_lebensjahr_bis_zur_vollendung(self):
        # bund/alg/19 Abs. 1
        t = ("(1) Zurechnungszeit ist die Zeit bis zur Vollendung des 67. Lebensjahres, die bei der Berechnung "
             "einer Rente wegen Erwerbsminderung oder einer Rente wegen Todes hinzugerechnet wird.")
        g = finde(t, "bis zur Vollendung des 67. Lebensjahres")
        self.assertEqual((g["wert"], g["zeichen"]), (67, "<"))

    def test_intervall_von_bis(self):
        # bund/stbgebv/34 Abs. 1
        t = ("(1) Für die erstmalige Einrichtung von Lohnkonten und die Aufnahme der Stammdaten erhält der "
             "Steuerberater eine Gebühr von 6 bis 19 Euro je Arbeitnehmer.")
        gs = groessen(t)[0]
        self.assertEqual(len(gs), 1)
        self.assertEqual((gs[0]["zeichen"], gs[0]["wert"], gs[0]["wert2"]), ("intervall", 600, 1900))

    def test_anzahl_mit_zaehlnomen(self):
        # bund/a-g/1a Abs. 1 (gekürzt am Satzende)
        t = ("(1) Keiner Erlaubnis bedarf ein Arbeitgeber mit weniger als 50 Beschäftigten, der zur Vermeidung von "
             "Kurzarbeit oder Entlassungen an einen Arbeitgeber einen Arbeitnehmer bis zur Dauer von zwölf Monaten "
             "überläßt.")
        g = finde(t, "50 Beschäftigten")
        self.assertEqual((g["art"], g["wert"], g["zeichen"]), ("anzahl", 50, "<"))
        self.assertEqual(finde(t, "zwölf Monaten")["zeichen"], "<=")

    def test_nicht_uebersteigt(self):
        # bund/abgg/48 Abs. 2 sinngemäß umgekehrt: „übersteigt“ ist >, „nicht übersteigt“ ist <=
        t = ("(2) Eine Spende, deren Wert in einem Kalenderjahr 1 000 Euro übersteigt, ist unter Angabe des Namens "
             "und der Anschrift des Spenders sowie der Gesamthöhe dem Präsidenten anzuzeigen.")
        self.assertEqual(finde(t, "1 000 Euro")["zeichen"], ">")

    def test_spaetestens(self):
        # bund/abbv/2 Abs. 5
        t = ("(5) Der Ablösungsbetrag ist von dem verpflichteten Kreuzungsbeteiligten spätestens sechs Monate nach "
             "Zugang der Berechnung zu zahlen. Erfolgt die Zahlung zu einem späteren Zeitpunkt, ist der Betrag mit "
             "4 vom Hundert für das Jahr zu verzinsen.")
        self.assertEqual(finde(t, "sechs Monate")["zeichen"], "<=")
        self.assertEqual(finde(t, "4 vom Hundert")["zeichen"], "=")


if __name__ == "__main__":
    unittest.main()
