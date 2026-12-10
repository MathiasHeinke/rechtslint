"""Typische Treffer und typische Fehltreffer der Formhürden. Aufruf: cd pruefungen/formhuerden && python3 -m unittest"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import zaehlen as z  # noqa: E402


def klassen(text, code, formteil=False, gesetz='bund/test'):
    """[(wort, klasse, grund)] der Treffer eines Codes."""
    return [(t['wort'], t['klasse'], t['grund']) for t in z.finde(text, formteil, gesetz) if t['code'] == code]


def eine(text, code, **kw):
    k = klassen(text, code, **kw)
    assert len(k) == 1, k
    return k[0]


class Text(unittest.TestCase):
    def test_satznummern_weg(self):
        t = z.normalisieren('(1) 1Der Antrag ist schriftlich zu stellen. 2Er ist zu begründen.')
        self.assertEqual(t, '(1) Der Antrag ist schriftlich zu stellen. Er ist zu begründen.')

    def test_sind_endet_einen_satz(self):
        # „sind.“ endet auf „d.“; ohne Wortgrenze vor der Abkürzung bliebe das ein Satz
        t = 'Die Fristen gelten, soweit Gründe vorhanden sind. Die Behörde entscheidet.'
        self.assertEqual(len(z.saetze(t)), 2)

    def test_abs_endet_keinen_satz(self):
        self.assertEqual(len(z.saetze('Nach Abs. 2 ist der Antrag zu stellen.')), 1)


class F01Schriftform(unittest.TestCase):
    def test_nur_schriftlich(self):
        self.assertEqual(eine('Der Antrag ist schriftlich zu stellen.', 'F01')[1], 'nur_schriftlich')

    def test_ohne_schriftliche_zustimmung_bleibt_huerde(self):
        t = 'Die Überlassung ist ohne schriftliche Zustimmung des Vermieters unzulässig.'
        self.assertEqual(eine(t, 'F01')[1], 'nur_schriftlich')

    def test_623_bgb_elektronisch_ausgeschlossen(self):
        t = ('Die Beendigung von Arbeitsverhältnissen durch Kündigung oder Auflösungsvertrag bedürfen zu ihrer '
             'Wirksamkeit der Schriftform; die elektronische Form ist ausgeschlossen.')
        self.assertEqual(eine(t, 'F01')[1], 'elektronisch_ausgeschlossen')

    def test_130e_zpo_oeffnet_statt_auszuschliessen(self):
        t = ('Ist eine Willenserklärung, die der schriftlichen Form bedarf, in einem Schriftsatz enthalten, so gilt '
             'die Form als gewahrt. Dies gilt auch dann, wenn die Ersetzung der schriftlichen Form durch die '
             'elektronische Form ausgeschlossen ist.')
        self.assertNotIn('elektronisch_ausgeschlossen', [k for _, k, _ in klassen(t, 'F01')])

    def test_schriftlich_oder_elektronisch(self):
        t = 'Der Antrag kann schriftlich oder elektronisch gestellt werden.'
        self.assertEqual(eine(t, 'F01')[1], 'schriftlich_oder_elektronisch')

    def test_pruefungsform(self):
        self.assertEqual(eine('Der Prüfling hat die Aufgaben schriftlich zu bearbeiten.', 'F01')[1:],
                         ('fehltreffer_verdacht', 'pruefungsform'))

    def test_verneint(self):
        self.assertEqual(eine('Die Bestellung bedarf dann nicht der Schriftform.', 'F01')[2], 'verneint')

    def test_kostenrecht(self):
        t = 'Für schriftliche Auskünfte wird eine Gebühr erhoben.'
        self.assertEqual(eine(t, 'F01', gesetz='bund/gnotkg')[2], 'kostenrecht')


class F02Erscheinen(unittest.TestCase):
    def test_niederschrift(self):
        t = 'Der Antrag kann schriftlich oder zu Protokoll der Geschäftsstelle gestellt werden.'
        self.assertEqual(eine(t, 'F02')[1], 'niederschrift')

    def test_erscheinen(self):
        t = 'Das Gericht kann das persönliche Erscheinen der Parteien anordnen.'
        self.assertEqual(eine(t, 'F02')[1], 'erscheinen')

    def test_persoenlich_haftend_kein_treffer(self):
        t = 'Die Bestellung von Abwicklern kann auch jeder persönlich haftende Gesellschafter beantragen.'
        self.assertEqual(klassen(t, 'F02'), [])

    def test_gerichtsprotokoll(self):
        self.assertEqual(eine('Die Entscheidungen sind zu Protokoll zu vermerken.', 'F02')[2], 'gerichtsprotokoll')

    def test_stimmabgabe(self):
        t = ('Einem Wahlberechtigten, der verhindert ist, seine Stimme persönlich abzugeben, hat der Wahlvorstand '
             'die Unterlagen auszuhändigen.')
        self.assertEqual(eine(t, 'F02')[1], 'stimmabgabe')

    def test_bildübertragung_oeffnet(self):
        t = 'Die persönliche Anhörung kann im Wege der Bild- und Tonübertragung erfolgen.'
        self.assertEqual(eine(t, 'F02')[1], 'mit_elektronischer_alternative')

    def test_rechtsbehelf_nur_erwaehnt(self):
        t = 'Gegen die Anordnung des persönlichen Erscheinens findet die sofortige Beschwerde statt.'
        self.assertEqual(eine(t, 'F02')[1], 'erwaehnt')


class F03Beurkundung(unittest.TestCase):
    def test_beglaubigt_und_mehrfach(self):
        t = 'Der Anmeldung ist eine beglaubigte Abschrift in dreifacher Ausfertigung beizufügen.'
        self.assertEqual(sorted(k for _, k, _ in klassen(t, 'F03')), ['beglaubigung', 'mehrfach'])

    def test_notariell_beurkundet(self):
        self.assertEqual(eine('Der Verschmelzungsvertrag muss notariell beurkundet werden.', 'F03')[1], 'beurkundung')

    def test_verneint(self):
        t = 'Für die sonstigen Erklärungen bedarf es nicht der öffentlich beglaubigten Form.'
        self.assertEqual(eine(t, 'F03')[2], 'verneint')

    def test_befugnis(self):
        self.assertEqual(eine('Die Behörden sind befugt, Abschriften zu beglaubigen.', 'F03')[2], 'befugnis')

    def test_ersetzt(self):
        t = 'Statt einer beglaubigten Abschrift genügt eine Verweisung auf die Akten.'
        self.assertEqual(eine(t, 'F03')[2], 'ersetzt_oder_gleichgestellt')

    def test_original_oder_kopie(self):
        self.assertEqual(eine('Die Nachweise sind im Original oder in Kopie vorzulegen.', 'F03')[1],
                         'original_oder_kopie')

    def test_original_ohne_schriftstueck(self):
        t = 'Das Original eines Werkes der Baukunst wird in die Denkmalliste eingetragen.'
        self.assertEqual(eine(t, 'F03')[2], 'kein_schriftstueck')

    def test_gebuehr(self):
        self.assertEqual(eine('Die Gebühr für eine Beurkundung beträgt 20 Euro.', 'F03')[2], 'kostenrecht')

    def test_personenstand(self):
        self.assertEqual(eine('Die Geburt eines Kindes wird im Geburtenregister beurkundet.', 'F03')[2],
                         'personenstand')

    def test_aufzaehlung_erbt_einleitung(self):
        t = 'Dem Antrag sind beizufügen:\n1. Originalbelege (Rechnung, Verordnung),\n2. ein Nachweis des Kurses.'
        self.assertEqual(eine(t, 'F03')[1], 'original')


class F04Unterschrift(unittest.TestCase):
    def test_eigenhaendig(self):
        self.assertEqual(sorted(k for _, k, _ in klassen('Der Antrag ist eigenhändig zu unterschreiben.', 'F04')),
                         ['eigenhaendig', 'unterschrift'])

    def test_vertragszitat(self):
        t = 'Das am 3. März 1999 in Wien unterzeichnete Übereinkommen wird angewendet.'
        self.assertEqual(eine(t, 'F04')[2], 'vertragszitat')

    def test_formularfeld(self):
        self.assertEqual(eine('(Ort, Datum) (Unterschrift)', 'F04', formteil=True)[1], 'formularfeld')

    def test_unterdeckte_ausschreibung(self):
        t = 'Im Fall einer drohenden Unterzeichnung soll das Ausschreibungsvolumen verringert werden.'
        self.assertEqual(eine(t, 'F04')[2], 'unterdeckung')

    def test_namenswiedergabe_oeffnet(self):
        t = 'Die Prüfungsniederschrift ist zu unterschreiben oder mit einer Namenswiedergabe zu versehen.'
        self.assertEqual(eine(t, 'F04')[1], 'mit_elektronischer_alternative')

    def test_haftungsregel_nur_erwaehnt(self):
        t = 'Wer auf einen Wechsel seine Unterschrift als Vertreter setzt, haftet selbst.'
        self.assertEqual(eine(t, 'F04')[1], 'erwaehnt')

    def test_inhalt_des_wahlausschreibens(self):
        t = ('Das Wahlausschreiben muss folgende Angaben enthalten:\n1. das Datum;\n'
             '2. die Mindestzahl der Wahlberechtigten, von denen ein Wahlvorschlag unterzeichnet sein muss;')
        self.assertEqual(eine(t, 'F04')[2], 'hinweisinhalt')


class F05Vordruck(unittest.TestCase):
    def test_amtlicher_vordruck(self):
        t = 'Der Antrag ist nach amtlich vorgeschriebenem Vordruck zu stellen.'
        self.assertEqual(eine(t, 'F05')[1], 'vordruck_amtlich')

    def test_datensatz_ist_gegenstueck(self):
        t = 'Die Erklärung ist nach amtlich vorgeschriebenem Datensatz durch Datenfernübertragung zu übermitteln.'
        self.assertEqual({k for _, k, _ in klassen(t, 'F05')}, {'datensatz_dfue'})

    def test_vordruck_benutzen(self):
        self.assertEqual(eine('Für die Meldung ist der Vordruck der Kasse zu verwenden.', 'F05')[1], 'vordruck')

    def test_vordruck_nur_erwaehnt(self):
        self.assertEqual(eine('Die Daten aus dem Formblatt sind vertraulich.', 'F05')[1], 'vordruck_erwaehnt')

    def test_gliederungsschema(self):
        self.assertEqual(eine('Die Bilanz ist nach Formblatt 1 aufzustellen.', 'F05')[2], 'gliederungsschema')


if __name__ == '__main__':
    unittest.main()
