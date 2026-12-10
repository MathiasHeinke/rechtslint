"""Verweiserkennung an echten Sätzen aus dem Bundesrecht (gesetze-im-internet.de, Abzug 10.12.2026).

Jeder Fall: Quellgesetz, Satz (wörtlich aus dem Korpus, ggf. gekürzt), erwartete Ziele in Reihenfolge.
Ziel-Angabe: Kennung, oder (Kennung, ergebnis), oder ('?', art) für unaufgelöst/EU ohne Normprüfung.
"""
import os
import unittest

from rechtslint.bauen import KORPUS, lies_alle
from rechtslint.befunde import DATUM_WORT, tage, MONATE
from rechtslint.namen import Index
from rechtslint.verweise import Leser, verweise_gesetz

G = IX = None


def setUpModule():
    global G, IX
    G, _ = lies_alle(KORPUS)
    IX = Index(G)


def lies(gid, satz, slug='1'):
    L = Leser(G[gid], IX)
    N = {'id': f'{gid}/{slug}', 'absaetze': [{'nr': None, 'text': satz}]}
    return [v for v in L.absatz(N, N['absaetze'][0], slug) if not v.get('nur_absatz')]


FAELLE = [
    # Paragrafenliste nach Absatzliste: 33b ist ein Paragraf, kein Absatz (KWKG § 33c)
    ('bund/kwkg-2016', 'im Fall der §§ 33a Absatz 1 und 2 und 33b Absatz 1 mit Zustimmung des Bundestages',
     [('bund/kwkg-2016/33a', 'ok'), ('bund/kwkg-2016/33b', 'ok')]),
    # Absatzbereich „(3) und (4) (weggefallen)“: Absatz 4 gibt es, er ist weggefallen
    ('bund/ao-1977', 'nach § 44b Absatz 4 des Einkommensteuergesetzes', [('bund/estg/44b', 'weggefallen')]),
    # Ziel ohne Absatzzählung: „Absatz 2“ gibt es nicht mehr (SGB IV § 18), „Absatz 1“ ist sein Text
    ('bund/frg', 'nach § 18 Abs. 3 Viertes Buch Sozialgesetzbuch', [('bund/sgb-4/18', 'fehlt')]),
    ('bund/svbezgrv-2022', 'nach § 18 Absatz 1 des Vierten Buches Sozialgesetzbuch', [('bund/sgb-4/18', 'ok')]),
    # Ziel mit nur noch „(1)“ (LAnpG § 24); ungedruckte „(1)“ vor „(2)“ (KredAnstWiAG § 12)
    ('bund/lanpg', 'nach § 24 Abs. 2 bleibt', [('bund/lanpg/24', 'fehlt')]),
    ('bund/kredanstwiag', 'nach § 12 Abs. 1 Satz 1 bleibt', [('bund/kredanstwiag/12', 'ok')]),
    # Untitelte Norm mit Text „-“ ist aufgehoben (HdlKlG § 6)
    ('bund/hdlklg', 'die §§ 5 und 6 gelten', [('bund/hdlklg/5', 'ok'), ('bund/hdlklg/6', 'weggefallen')]),
    # 1-3 Grundfall, alte Schreibweise, Abkürzung
    ('bund/sgb-8', 'Das Gleiche gilt für die Bezifferung einer Verpflichtungserklärung nach § 790 der Zivilprozessordnung.',
     [('bund/zpo/790', 'weggefallen')]),
    ('bund/lwvfg', '§ 167 der Zivilprozeßordnung ist entsprechend anzuwenden.', [('bund/zpo/167', 'ok')]),
    ('bund/sokasig', 'Für den Beginn der Frist gilt § 199 BGB entsprechend.', [('bund/bgb/199', 'ok')]),
    ('bund/gkg-2004', 'in den Fällen des § 128 Abs. 2 ZPO vor dem Zeitpunkt, der dem Schluss der mündlichen Verhandlung entspricht',
     [('bund/zpo/128', 'ok')]),
    # 5-7 Aufzählungen mit wiederholtem Anker: der Name gilt für alle Glieder
    ('bund/flul-rmg', 'eine Plangenehmigung nach § 6 oder § 8 des Luftverkehrsgesetzes für ihre Anlegung',
     ['bund/luftvg/6', 'bund/luftvg/8']),
    ('bund/sgb-4', 'soweit sie Aufgaben nach § 2 oder § 25 des Schwarzarbeitsbekämpfungsgesetzes oder nach § 66 des Zehnten Buches wahrnehmen',
     ['bund/schwarzarbg-2004/2', 'bund/schwarzarbg-2004/25', 'bund/sgb-10/66']),
    ('bund/publg', 'einer Vorschrift a) des § 243 Abs. 1 oder 2, der §§ 244, 245, 246 des Handelsgesetzbuchs über',
     ['bund/hgb/243', 'bund/hgb/244', 'bund/hgb/245', 'bund/hgb/246']),
    # 8 Bereich und Liste: „§§ 10, 36 bis 39 des Gesetzes über die Alterssicherung der Landwirte“
    ('bund/estg', 'Geldleistungen nach den §§ 10, 36 bis 39 des Gesetzes über die Alterssicherung der Landwirte,',
     ['bund/alg/10', 'bund/alg/36', 'bund/alg/39']),
    # 9-10 Zusätze nach Trennwort: „Abs. 2 Satz 2 oder Abs. 4 des …“
    ('bund/famfg', 'wenn dieser minderjährig ist und ein Fall des § 1747 Abs. 2 Satz 2 oder Abs. 4 des Bürgerlichen Gesetzbuchs nicht vorliegt',
     [('bund/bgb/1747', 'ok')]),
    ('bund/vwdg', 'die wegen einer Straftat nach a) § 95 Absatz 1 Nummer 2 oder Nummer 3, Absatz 1a, § 96 oder § 97 des Aufenthaltsgesetzes,',
     ['bund/aufenthg-2004/95', 'bund/aufenthg-2004/96', 'bund/aufenthg-2004/97']),
    # 11-13 SGB-Bücher, ausgeschrieben und relativ
    ('bund/bbhv', 'weder einen Beitragszuschuss nach § 257 des Fünften Buches Sozialgesetzbuch erhalten noch nach § 5 des Fünften Buches Sozialgesetzbuch',
     ['bund/sgb-5/257', 'bund/sgb-5/5']),
    ('bund/sgb-4', 'gemäß § 80 des Zehnten Buches genutzt werden.', ['bund/sgb-10/80']),
    ('bund/sgb-8', 'gelten § 35 des Ersten Buches, §§ 67 bis 85a des Zehnten Buches sowie die nachfolgenden Vorschriften.',
     ['bund/sgb-1/35', 'bund/sgb-10/67', 'bund/sgb-10/85a']),
    ('bund/khg', 'gilt § 211a Satz 2 und 3 des Fünften Buches Sozialgesetzbuch entsprechend.', [('bund/sgb-5/211a', 'ok')]),
    ('bund/sgb-3', 'die Rechtsfolgen des § 175 Abs. 5 Satz 3 SGB III sind zu beachten', ['bund/sgb-3/175']),
    # 16-19 Artikel: Grundgesetz, Abkürzung, Einführungsgesetz mit Artikel und Paragraf
    ('bund/bming', 'den in Artikel 56 des Grundgesetzes vorgesehenen Eid.', [('bund/gg/art-56', 'ok')]),
    ('bund/sgb-4', '§ 839 des Bürgerlichen Gesetzbuchs und Artikel 34 des Grundgesetzes.', ['bund/bgb/839', 'bund/gg/art-34']),
    ('bund/bgb', 'Informationen nach Artikel 242 § 1 des Einführungsgesetzes zum Bürgerlichen Gesetzbuche in Textform',
     [('bund/bgbeg/art-242-1', 'ok')]),
    ('bund/bgb', 'die Informationen gemäß Artikel 248 §§ 8 und 15 des Einführungsgesetzes zum Bürgerlichen Gesetzbuche',
     ['bund/bgbeg/art-248-8', 'bund/bgbeg/art-248-15']),
    # 20-22 intern: „dieser Verordnung“, „dieses Gesetzes“, ohne Namen
    ('bund/banerkv-2016', 'ob der Antragsteller die Anforderungen des § 5 dieser Verordnung erfüllt.', [('bund/banerkv-2016/5', 'ok')]),
    ('bund/sgb-8', 'nach § 5 Absatz 1 Satz 2 dieses Gesetzes', ['bund/sgb-8/5']),
    ('bund/bgb', 'Die §§ 280 und 281 finden entsprechende Anwendung.', ['bund/bgb/280', 'bund/bgb/281']),
    # 23 „des Gesetzes“ in einer Durchführungsverordnung meint das Stammgesetz
    ('bund/bimschv-1-2010', 'Anlagen im Sinne des § 4 des Gesetzes bedürfen', ['bund/bimschg/4']),
    # 24-25 Name ohne Artikel, Name mit Jahreszahl
    ('bund/wostatg', 'können Maßnahmen gemäß § 6 Bundesstatistikgesetz durchgeführt werden', ['bund/bstatg-1987/6']),
    ('bund/umwstg-1995', 'eine Darlehensforderung im Sinne des § 17 des Berlinförderungsgesetzes 1990', ['bund/berlinfg/17']),
    ('bund/abgg', 'Bezüge nach dem Diätengesetz 1968 werden gemäß § 10 Diätengesetz 1968 nicht angerechnet', ['bund/di-teng/10']),
    ('bund/estg', 'im Sinne des § 17 des Berlinförderungsgesetzes 1985', [('?', 'unaufgeloest')]),
    # 26-27 vorangestellter Name, Aufzählung unter Überschrift
    ('bund/strafakteinv', 'in gerichtlichen Verfahren nach dem Strafvollzugsgesetz (§ 120 Absatz 1 Satz 2 des Strafvollzugsgesetzes).',
     ['bund/stvollzg/120']),
    ('bund/stpo', 'Schwere Straftaten im Sinne des Satzes 1 Nummer 1 sind:\n1. aus dem Strafgesetzbuch:\ng) Beleidigung nach den §§ 185 bis 187',
     ['bund/stgb/185', 'bund/stgb/187']),
    # 28-30 EU-Akte
    ('bund/gkg-2004', 'einstweilige Maßnahmen nach Artikel 36 Absatz 9 der Verordnung (EU) 2015/848', ['eu/32015R0848/art-36']),
    ('bund/krzwmg', 'nach Artikel 20 der Richtlinie 2008/48/EG oder Artikel 35 der Richtlinie 2014/17/EU unterliegen',
     ['eu/32008L0048/art-20', 'eu/32014L0017/art-35']),
    ('bund/gkg-2004', 'nach Artikel 34 der Verordnung (EU) Nr. 655/2014 anzuwenden', ['eu/32014R0655/art-34']),
    # 31-32 ff. und „in Verbindung mit“
    ('bund/rsiedlg', 'Die Bestimmungen der §§ 456 ff. des Bürgerlichen Gesetzbuchs finden entsprechende Anwendung.', ['bund/bgb/456']),
    ('bund/geng', 'wenn die Tat nicht in § 340m in Verbindung mit § 333 des Handelsgesetzbuchs mit Strafe bedroht ist.',
     [('bund/geng/340m', 'unpruefbar'), ('bund/hgb/333', 'ok')]),
    # 33 Satz-Zusatz mit „in Verbindung mit Satz 3“
    ('bund/finvermv', 'Erlaubnis nach § 34h Absatz 1 Satz 1 in Verbindung mit Satz 3 der Gewerbeordnung,', [('bund/gewo/34h', 'ok')]),
    # 34-35 nicht im Bestand, unbestimmt
    ('bund/sgb-8', 'nach § 5 des Warenzeichengesetzes', [('?', 'unaufgeloest')]),
    ('bund/bimschv-26', 'die nach § 5 der vorgenannten Verordnung erteilten Standortbescheinigungen', [('?', 'unaufgeloest')]),
    # 36 Vollzitat mit Datum vor der Neufassung gleichen Namens -> V05
    ('bund/sgb-8', '§ 5 des Bundesbeamtengesetzes vom 14. Juli 1953 (BGBl. I S. 551)', [('bund/bbg-2009/5', 'unpruefbar')]),
    # 37 Possessiv
    ('bund/sachenr-dv', 'nach dem Wassergesetz vom 2. Juli 1982 (GBl. I Nr. 26 S. 467) insbesondere seinen §§ 30 und 40,',
     [('?', 'unaufgeloest'), ('?', 'unaufgeloest')]),
    # 38 Zahlen, die keine Glieder sind
    ('bund/sgb-8', 'nach § 5 bis 31. Dezember 2025', ['bund/sgb-8/5']),
    # 39 Datenschutz-Grundverordnung
    ('bund/bdsg-2018', 'nach Artikel 6 Absatz 1 der Datenschutz-Grundverordnung', ['eu/32016R0679/art-6']),
    # 40 Zitat-Ende mit Satzpunkt
    ('bund/bgb', 'Die Vorschriften des § 433 gelten entsprechend. Absatz 2 bleibt unberührt.', ['bund/bgb/433']),
    # Gattungswort ist kein Kurzname: „Kostenordnung“ ist nicht die CSCGKostO
    ('bund/kredinstndlg', 'Die Gebühren richten sich nach §§ 52, 53 der Kostenordnung.', [('?', 'unaufgeloest'), ('?', 'unaufgeloest')]),
    # „dieses Gesetzes“ in einer Verordnung meint das zuvor genannte Gesetz (HypAblV § 6)
    ('bund/hypablv', 'nach § 18 Abs. 1 des Vermögensgesetzes bei der Hinterlegungsstelle gemäß § 18a dieses Gesetzes',
     [('bund/vermg/18', 'ok'), ('bund/vermg/18a', 'ok')]),
    # in einem Gesetz bleibt „dieses Gesetzes“ intern, auch wenn es „…ordnung“ heißt
    ('bund/stpo', 'eine Weisung nach § 153a Absatz 1 Satz 2 Nummer 8 dieses Gesetzes', [('bund/stpo/153a', 'ok')]),
    # Absatzkette mit „auch in Verbindung mit“: der Name gilt für die ganze Kette
    ('bund/afgbv', 'mit den Anforderungen des § 1e Absatz 2, auch in Verbindung mit Absatz 3 des Straßenverkehrsgesetzes',
     [('bund/stvg/1e', 'ok')]),
    # Bereich direkt vor dem Namen gehört ganz zu ihm
    ('bund/ensig-1975', 'Die §§ 29 bis 31 des Stabilisierungsfondsgesetzes gelten entsprechend.',
     [('bund/fmstfg/29', 'ok'), ('bund/fmstfg/31', 'fehlt')]),
    # unbekannte Abkürzung nach der Kette: anderes Regelwerk
    ('bund/garbbano', 'Auf Außenwände von offenen Kleingaragen findet § 6 Abs. 7 BauO keine Anwendung.', [('?', 'unaufgeloest')]),
    # „das X-Gesetz mit Ausnahme des § 2“: die Kette gehört zum vorangestellten Gesetz
    ('bund/absfondsforstauflg', 'ist das Holzabsatzfondsgesetz mit Ausnahme des § 2 Absatz 1 bis 3 weiter anzuwenden',
     [('?', 'unaufgeloest')]),
    # Neufassung ohne Absatzzählung: „§ 29 Abs. 1 BBiG“ einer Verordnung von 1996 meint das alte Gesetz (V05)
    ('bund/physlabausbv', 'Abweichend von § 29 Abs. 1 des Berufsbildungsgesetzes', [('bund/bbig-2005/29', 'fehlt')]),
    # „1,25 v. H.“ ist eine Menge, kein Absatz 25 (PKDBSA § 16)
    ('bund/pkdbsa', 'vorbehaltlich eines Rentenabschlags nach § 16 Abs. 1a, 1,25 v. H. des Ruhegehalts', [('bund/pkdbsa/16', 'ok')]),
    # nachgestelltes Buch ohne Artikel (SGB VI § 174)
    ('bund/sgb-6', 'gelten die Vorschriften über den Gesamtsozialversicherungsbeitrag (§§ 28d bis 28n und 28r Viertes Buch).',
     [('bund/sgb-4/28d', 'ok'), ('bund/sgb-4/28n', 'ok'), ('bund/sgb-4/28r', 'ok')]),
    # Plural: „§§ 12 Abs. 2 bis 4 und 13“ meint § 13, nicht Absatz 13 (DSLBSA § 14)
    ('bund/dslbsa', 'Die §§ 12 Abs. 2 bis 4 und 13 gelten entsprechend.', ['bund/dslbsa/12', 'bund/dslbsa/13']),
    # „dieser Verordnung“ in einem Gesetz: die zuvor genannte Verordnung (WHG § 63)
    ('bund/whg-2009', 'Druckgeräte im Sinne von § 2 Satz 1 Nummer 3 der Druckgeräteverordnung und Baugruppen im Sinne von '
                      '§ 2 Satz 1 Nummer 1 dieser Verordnung', ['bund/gsgv-14-2016/2', ('bund/gsgv-14-2016/2', 'ok')]),
    # untergliederter Artikel: Art. 102 EGInsO besteht aus Art. 102 § 1 bis § 11
    ('bund/rpflg-1969', 'Verfahren nach den Artikeln 102 und 102c des Einführungsgesetzes zur Insolvenzordnung',
     [('bund/eginso/art-102', 'ok'), ('bund/eginso/art-102c', 'ok')]),
    # Zustimmungsgesetz: ein Artikel ohne Namen kann das Abkommen meinen
    ('bund/eurocontrol-bk-ndprotg', 'Die nach Artikel 3 Abs. 2 Buchstaben b bis f in Verbindung mit Artikel 6 Abs. 1 '
                                    'Buchstabe a der Vereinbarung', [('bund/eurocontrol-bk-ndprotg/art-3', 'unpruefbar'), ('?', 'unaufgeloest')]),
    # Überschrift eines Katalogpunkts in derselben Zeile (StPO § 100b)
    ('bund/stpo', '6. aus dem Gesetz über die Kontrolle von Kriegswaffen:\na) eine Straftat nach § 19 Absatz 2,\n'
                  '8. aus dem Neue-psychoaktive-Stoffe-Gesetz:Straftaten nach § 4 Absatz 3 Nummer 1,',
     ['bund/krwaffkontrg/19', 'bund/npsg/4']),
]

HISTORISCH = [
    # die datierte Fassung steht im selben Satz, nicht direkt hinter der Kette
    ('bund/bgbeg', 'Für § 578 Absatz 1 gilt das Bürgerliche Gesetzbuch in der bis zum 31. Dezember 2024 geltenden Fassung.', True),
    ('bund/beeg', 'sind § 8 Absatz 1 und § 9 des Bundeserziehungsgeldgesetzes in der bis zum 31. Dezember 2006 geltenden Fassung weiter anzuwenden.', True),
    ('bund/bgbeg', '§ 578 Absatz 1 des Bürgerlichen Gesetzbuchs in der bis einschließlich 31. Dezember 2024 geltenden Fassung', True),
    ('bund/bgbeg', '§ 1092 Absatz 3 Satz 1 des Bürgerlichen Gesetzbuchs in der seit dem 17. Oktober 2024 geltenden Fassung ist anzuwenden', False),
    ('bund/sgb-8', 'In § 5 Absatz 1 wird die Angabe „§ 3“ durch die Angabe „§ 4“ ersetzt.', True),
    ('bund/sgb-8', 'nach dem bis zum 31. Dezember 2011 geltenden § 790 der Zivilprozessordnung', True),
]


class Verweise(unittest.TestCase):
    def test_saetze(self):
        self.assertGreaterEqual(len(FAELLE), 40)
        for i, (gid, satz, erwartet) in enumerate(FAELLE, 1):
            vs = lies(gid, satz)
            with self.subTest(i=i, satz=satz):
                self.assertEqual(len(vs), len(erwartet), [(v['ziel'], v['art'], v['ergebnis']) for v in vs])
                for v, e in zip(vs, erwartet):
                    if isinstance(e, str):
                        self.assertEqual(v['ziel'], e)
                    elif e[0] == '?':
                        self.assertEqual(v['art'], e[1])
                    else:
                        self.assertEqual((v['ziel'], v['ergebnis']), e)
                    # Zeichenposition zeigt auf die Nummer des Glieds
                    self.assertRegex(satz[v['von']:v['bis']], r'\d')

    def test_historisch(self):
        for gid, satz, hist in HISTORISCH:
            vs = lies(gid, satz)
            with self.subTest(satz=satz):
                self.assertTrue(vs)
                self.assertEqual(vs[0]['historisch'], hist, vs[0])

    def test_sgb8_60_zpo_790(self):
        """Bekannter Fall: SGB VIII § 60 verweist zweimal auf den weggefallenen § 790 ZPO."""
        g = verweise_gesetz({**G['bund/sgb-8'], 'normen': [dict(N) for N in G['bund/sgb-8']['normen']]}, IX)
        N = next(N for N in g['normen'] if N['id'] == 'bund/sgb-8/60')
        tote = [v for v in N['verweise'] if v['ziel'] == 'bund/zpo/790']
        self.assertEqual(len(tote), 2)
        for v in tote:
            self.assertEqual((v['art'], v['ergebnis'], v['historisch']), ('extern', 'weggefallen', False))
            text = N['absaetze'][0]['text']
            self.assertEqual(text[v['von']:v['bis']], '§ 790')

    def test_lngg_13_datum(self):
        """Bekannter Fall: LNG-Beschleunigungsgesetz § 13 Abs. 3 nennt den 31. Juni 2025."""
        N = next(N for N in G['bund/lngg']['normen'] if N['id'] == 'bund/lngg/13')
        A = next(a for a in N['absaetze'] if a['nr'] == '3')
        falsch = [m.group(0) for m in DATUM_WORT.finditer(A['text'])
                  if int(m.group(1)) > tage(MONATE[m.group(2).lower()], int(m.group(3)))]
        self.assertEqual(falsch, ['31. Juni 2025'])


if __name__ == '__main__':
    unittest.main()
