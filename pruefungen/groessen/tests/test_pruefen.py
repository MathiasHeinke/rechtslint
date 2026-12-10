"""Tests der Regeln Q01 (leere Bereiche, Staffellücken) und Q02 (wechselndes Vergleichszeichen)
mit echten Absätzen aus daten/bund/."""

import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from groessen import groessen  # noqa: E402
from pruefen import q01_absatz, q02_gesetz  # noqa: E402


def regeln(text, rundung=False):
    gs, norm = groessen(text)
    return [(r, a["roh"], b["roh"] if b else None) for r, a, b, _ in q01_absatz(norm, gs, rundung)]


class Q01Staffel(unittest.TestCase):
    def test_bbesg_50d_luecke_bei_genau_zwei_stunden(self):
        # bund/bbesg/50d Abs. 2: „unterhalb von zwei Stunden“ und „oberhalb von zwei Stunden“
        t = ("(2) Die Vergütung beträgt bei einer für einen vollen Monat angeordneten ständigen Erreichbarkeit mit "
             "Rückkehrzeiten zur Dienststelle\n1. unterhalb von zwei Stunden, 500 Euro,\n"
             "2. oberhalb von zwei Stunden bis zwölf Stunden, 300 Euro,\n"
             "3. oberhalb von zwölf Stunden bis 24 Stunden, 150 Euro,\n"
             "4. oberhalb von 24 Stunden bis 48 Stunden, 75 Euro.\n"
             "Soweit die Anordnung nicht für volle Kalendermonate erfolgt, wird die Vergütung anteilig gewährt.")
        r = regeln(t)
        self.assertEqual([x[0] for x in r], ["staffel-luecke"])
        self.assertIn("zwei Stunden", r[0][1])

    def test_egovg_19_stichtag_luecke(self):
        # bund/egovg/19 Abs. 1: Daten, die am 13. Juli 2017 erhoben wurden, fallen unter keinen Satz
        t = ("(1) § 12a gilt für Daten, die nach dem 13. Juli 2017 erhoben werden. Für Daten, die vor dem "
             "13. Juli 2017 erhoben wurden, gilt § 12a nur, soweit diese Daten nach dem 13. Juli 2017 zur "
             "Erfüllung öffentlich-rechtlicher Aufgaben der Behörden nach § 12a Absatz 1 Satz 1 verwendet werden.")
        self.assertIn("staffel-luecke", [x[0] for x in regeln(t)])

    def test_stgbeg_311_stichtag_luecke(self):
        # bund/stgbeg/art-311 Abs. 1 (Anfang): Taten am 1. Januar 1975
        t = ("(1) Soweit das Offenbaren oder Verwerten eines fremden Geheimnisses nach bisherigem Recht mit Strafe "
             "oder Geldbuße bedroht war, gelten\n1. für die vor dem 1. Januar 1975 begangenen Taten die Vorschriften "
             "des bisherigen Rechts über die Verletzung eines fremden Geheimnisses weiter und\n2. für die nach dem "
             "1. Januar 1975 begangenen Taten die Strafvorschriften des neuen Rechts (§ 203 Abs. 2, § 204 des "
             "Strafgesetzbuches) entsprechend,")
        self.assertIn("staffel-luecke", [x[0] for x in regeln(t)])

    def test_cent_stufen_ohne_luecke(self):
        # bund/afbg/24 Abs. 2: „bis zu 0,49 Euro“ / „ab 0,50 Euro“ schließen in Cent lückenlos an
        t = ("(2) Der monatliche Zuschuss für den Unterhaltsbeitrag und der Zuschuss für die Kinderbetreuung nach "
             "§ 10 Absatz 3 und § 12 Absatz 2 werden bei Restbeträgen bis zu 0,49 Euro auf volle Euro abgerundet und "
             "bei Restbeträgen ab 0,50 Euro auf volle Euro aufgerundet.")
        self.assertEqual(regeln(t), [])

    def test_ausgeschlossene_bereiche_sind_kein_widerspruch(self):
        # bund/flgdv-1/6 Abs. 2: „weniger als 80 und mehr als 110 Kilogramm“ zählt zwei Ränder auf
        t = ("(2) Schweine mit einem Zweihälftengewicht von weniger als 80 Kilogramm und mehr als 110 Kilogramm "
             "sind bei den Meldungen nach Absatz 1 Satz 1 Nr. 2 nicht zu berücksichtigen.")
        self.assertEqual(regeln(t), [])

    def test_wartezeit_ist_keine_stufe(self):
        # bund/alg/12 Abs. 2
        t = ("(2) Landwirte können die Altersrente frühestens ab Vollendung des 65. Lebensjahres vorzeitig in "
             "Anspruch nehmen, wenn die Wartezeit von 35 Jahren erfüllt ist. Satz 1 gilt für mitarbeitende "
             "Familienangehörige entsprechend.")
        self.assertEqual(regeln(t), [])


class Q02Zeichenwechsel(unittest.TestCase):
    def eintrag(self, ort, text):
        gs, norm = groessen(text)
        return [({"id": ort}, {"nr": None}, norm, g) for g in gs]

    def test_gewo_geldbusse_200_euro(self):
        # bund/gewo/150a Abs. 2 Nr. 3 „weniger als 200 Euro“ gegen bund/gewo/153 Abs. 7 „nicht mehr als 200 Euro“
        e = self.eintrag("bund/gewo/150a", "3. den zuständigen Behörden für die Aufhebung der in § 149 Absatz 2 "
                                           "Satz 1 Nr. 3 bezeichneten Bußgeldentscheidungen, auch wenn die Geldbuße "
                                           "weniger als 200 Euro beträgt,") + \
            self.eintrag("bund/gewo/153", "(7) Absatz 6 ist entsprechend anzuwenden auf rechtskräftige "
                                          "Bußgeldentscheidungen wegen Ordnungswidrigkeiten im Sinne des § 149 Absatz 2 "
                                          "Satz 1 Nr. 3, bei denen die Geldbuße nicht mehr als 200 Euro beträgt, sofern "
                                          "seit dem Eintritt der Rechtskraft der Entscheidung mindestens drei Jahre "
                                          "vergangen sind.")
        gruppen = q02_gesetz(e)
        self.assertEqual(len(gruppen), 1)
        (art, einheit, wert, bezug, richtung), streng, weich = gruppen[0]
        self.assertEqual((art, wert, bezug, richtung), ("geld", 20000, "geldbuß", "oben"))
        self.assertEqual(streng[0][0]["id"], "bund/gewo/150a")

    def test_strafrahmen_werden_nicht_gemeldet(self):
        # bund/stgb/60 und bund/stgb/12 Abs. 1: Fristen und Strafrahmen sind von Q02 ausgenommen (Runde 1: gewollt)
        e = self.eintrag("bund/stgb/60", "Dies gilt nicht, wenn der Täter für die Tat eine Freiheitsstrafe von "
                                         "mehr als einem Jahr verwirkt hat.") + \
            self.eintrag("bund/stgb/12", "(1) Verbrechen sind rechtswidrige Taten, die im Mindestmaß mit "
                                         "Freiheitsstrafe von einem Jahr oder darüber bedroht sind.")
        self.assertEqual(q02_gesetz(e), [])

    def test_gleich_oder_mehr_als_ist_kein_wechsel(self):
        # bund/digav/23c Abs. 4: „90 Tage oder mehr als 90 Tage“; hier mit Mengen nachgestellt:
        # bund/stromvkg/anlage-6 „gleich oder mehr als 1 Megawatt“ ist ≥ und nicht >
        e = self.eintrag("bund/stromvkg/anlage-6", "Für Einzelanlagen im Anlagenpool mit jeweils einer installierten "
                                                   "Leistung von gleich oder mehr als 1 Megawatt werden die Berechnungen "
                                                   "zunächst so durchgeführt.") + \
            self.eintrag("bund/stromvkg/56", "(2) Die teilweise Übertragung ist zulässig, sofern der übertragene Teil "
                                             "eine reduzierte Leistung von mindestens 1 Megawatt umfasst.")
        self.assertEqual(q02_gesetz(e), [])

    def test_verschiedene_bezuege_werden_nicht_gepaart(self):
        # bund/abgg/46 Abs. 1 (Honorar) und bund/abgg/48 Abs. 2 (Spende): beide „übersteigt“, ohnehin gleich
        e = self.eintrag("bund/abgg/46", "Die Übernahme ist anzuzeigen, wenn das Honorar den Betrag von "
                                         "1 000 Euro übersteigt.") + \
            self.eintrag("bund/abgg/48", "(2) Eine Spende, deren Wert in einem Kalenderjahr mindestens "
                                         "1 000 Euro beträgt, ist anzuzeigen.")
        self.assertEqual(q02_gesetz(e), [])


if __name__ == "__main__":
    unittest.main()
