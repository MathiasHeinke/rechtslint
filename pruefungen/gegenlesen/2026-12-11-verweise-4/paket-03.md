Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen 8 Fälle. Jeder Fall zeigt eine Vorschrift des Bundesrechts im heutigen Wortlaut der nichtamtlichen Konsolidierung (gesetze-im-internet.de), einen Verweis, der darin stehen soll, und den heutigen Stand der Vorschrift, auf die er zeigen soll.

Aufgabe je Fall: Lies den Text selbst und entscheide.
- "toter_verweis": Der Verweis steht so im Text und zeigt auf eine Vorschrift oder Gliederungsstelle, die es heute nicht gibt oder die weggefallen ist, und nichts im Text erklärt das.
- "gewollt_historisch": Der Verweis meint erkennbar altes Recht (Übergangsrecht, Altfälle, eine ausdrücklich genannte frühere Fassung, ein Gesetz mit Datum und Fundstelle).
- "verweis_in_ordnung": Die gemeinte Vorschrift gibt es heute, der Verweis trifft sie.
- "kein_solcher_verweis": Der genannte Verweis steht so nicht im Text, oder er meint erkennbar ein anderes Gesetz oder eine andere Stelle als angegeben.
- "unklar": aus dem gezeigten Text nicht zu entscheiden.

Sei streng in beide Richtungen. Stütze dich nur auf den gezeigten Text, benutze keine Werkzeuge und kein Vorwissen über spätere Änderungen. Manche Fälle sind Vergleichsfälle ohne Mangel.

Antworte ausschließlich mit einem JSON-Array mit genau 8 Objekten, eines je Fall, in der Reihenfolge der Fälle:
- "fall": Nummer
- "urteil": einer der fünf Werte
- "stelle": wörtliches Zitat des Verweises aus dem Text, höchstens 160 Zeichen, sonst ""
- "begruendung": ein bis zwei Sätze

### Fall 17: SGB 11 § 149
Verweis, um den es geht: „§ 42 Absatz 4“

Text der Vorschrift:
Sozialgesetzbuch (SGB) - Elftes Buch (XI) - Soziale Pflegeversicherung (Artikel 1 des Gesetzes vom 26. Mai 1994, BGBl. I S. 1014)
§ 149 Einrichtungen zur Inanspruchnahme von Kurzzeitpflege und anderweitige vollstationäre pflegerische Versorgung
(1) Bis einschließlich 30. September 2020 besteht der Anspruch auf Kurzzeitpflege in Einrichtungen, die stationäre Leistungen zur medizinischen Vorsorge oder Rehabilitation erbringen, abweichend von § 42 Absatz 4 auch ohne, dass gleichzeitig eine Maßnahme der medizinischen Vorsorge oder Rehabilitation für eine Pflegeperson erbracht wird. Die Vergütung richtet sich nach dem durchschnittlichen Vergütungssatz gemäß § 111 Absatz 5 des Fünften Buches der Vorsorge- oder Rehabilitationseinrichtung.
(2) Abweichend von § 42 Absatz 2 Satz 2 übernehmen die Pflegekassen bei Kurzzeitpflege in dem Zeitraum vom 28. März 2020 bis einschließlich 30. September 2020 in Einrichtungen, die stationäre Leistungen zur medizinischen Vorsorge oder Rehabilitation erbringen, Aufwendungen bis zu einem Gesamtbetrag von 2 418 Euro.
(3) Ist eine pflegerische Versorgung von bereits vollstationär versorgten Pflegebedürftigen in einer vollstationären Pflegeeinrichtung auf Grund der SARS-CoV-2-Pandemie quarantänebedingt nicht zu gewährleisten, kann diese für die Dauer von maximal 14 Kalendertagen in dem Zeitraum vom 23. Mai 2020 bis einschließlich 30. September 2020 auch in einer Einrichtung erbracht werden, die Leistungen zur medizinischen Vorsorge oder Rehabilitation erbringt (anderweitige vollstationäre pflegerische Versorgung). Im begründeten Einzelfall kann in Abstimmung mit der Pflegekasse des Pflegebedürftigen auch eine pflegerische Versorgung von mehr als 14 Tagen in einer Einrichtung erbracht werden, die Leistungen zur medizinischen Vorsorge oder Rehabilitation erbringt. Der Pflegeplatz des Pflegebedürftigen ist von der bisherigen vollstationären Pflegeeinrichtung während seiner Abwesenheit freizuhalten. Die Berechnung des Heimentgeltes und seine Zahlung an die bisherige vollstationäre Pflegeeinrichtung sowie der nach § 43 von der Pflegekasse an die bisherige vollstationäre Pflegeeinrichtung zu gewährende Leistungsbetrag bleiben unverändert. Die Vergütung der anderweitigen vollstationären pflegerischen Versorgung richtet sich nach dem durchschnittlichen Vergütungssatz nach § 111 Absatz 5 des Fünften Buches für die Vorsorge-oder Rehabilitationseinrichtung. Sie wird der Einrichtung von den Pflegekassen entsprechend dem Verfahren nach § 150 Absatz 2 Satz 2 bis 4 erstattet. Der Spitzenverband Bund der Pflegekassen kann im Benehmen mit den Verbänden der Träger von vollstationären Pflegeeinrichtungen sowie im Benehmen mit den Verbänden der stationären medizinischen Rehabilitations- und Vorsorgeeinrichtungen Empfehlungen zur formellen Abwicklung des Abrechnungsverfahrens abgeben.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 11 § 42 Kurzzeitpflege: Text vorhanden, Beginn: (1) Kann die häusliche Pflege zeitweise nicht, noch nicht oder nicht im erforderlichen Umfang erbracht werden und reicht auch teilstationäre Pflege nicht aus, besteht für Pflegebedürftige der Pflegegrade 2 bis 5 Anspruch auf Pflege in einer vollstationären Einrichtung. Dies gilt:
1. für eine Übergangszeit im Anschluß a […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3.

### Fall 18: WeinAlkoAbsV § 4
Verweis, um den es geht: „§ 2a“

Text der Vorschrift:
Wein-Alkohol-Absatz-Verordnung
§ 4 Verwendung oder Verarbeitung
(1) Soll Alkohol aus einem Interventionslager im Geltungsbereich dieser Verordnung verwendet oder verarbeitet werden, so hat der Verwender oder Verarbeiter unverzüglich nach jeder Zuschlagserteilung der überwachenden Stelle nach § 3 Abs. 2 mitzuteilen
1. die Betriebsstätte, in der die Verwendung oder Verarbeitung erfolgen soll (Verwendungs- oder Verarbeitungsbetrieb),
2. Beginn und Ende der Beförderung des erworbenen Alkohols vom Interventionslager zum Verwendungs- oder Verarbeitungsbetrieb, die nach den Vorschriften des Alkoholsteuergesetzes und den dazu ergangenen Ausführungsbestimmungen im Steueraussetzungsverfahren zu erfolgen hat,
3. Beginn und Ende des Zeitraums, in der die Verwendung oder Verarbeitung stattfinden soll.
Der Mitteilung ist der von der Bundesanstalt ausgestellte Abholschein beizufügen.
(2) Die Übernahme des erworbenen Alkohols im Verwendungs- oder Verarbeitungsbetrieb darf erst erfolgen, nachdem die überwachende Stelle nach § 3 Abs. 2 vor Ort eine materielle Überprüfung der transportierten Alkoholmenge durchgeführt hat. Der Verwender oder Verarbeiter hat den erworbenen Alkohol unverzüglich nach der Übernahme in einen in dem Verwendungs- oder Verarbeitungsbetrieb gelegenen oder von der überwachenden Stelle nach § 3 Abs. 2 zugelassenen Lagerraum zu verbringen und bis zur Verwendung oder Verarbeitung in den ursprünglichen Behältnissen zu belassen. In Tankwagen bezogener Alkohol ist in von der überwachenden Stelle nach § 3 Abs. 2 zugelassene Lagerbehältnisse zu verbringen. Soweit es sich um ein nach § 2a zugelassenes Unternehmen handelt, sind die in der Zulassung aufgeführten Lagermöglichkeiten in Anspruch zu nehmen.
(3) Auf Verlangen der überwachenden Stelle nach § 3 Abs. 2 hat der Verwender oder Verarbeiter
1. einen Orts- und Lageplan der Betriebsräume, in denen der Alkohol gelagert und verwendet oder verarbeitet werden soll, und
2. eine Beschreibung der vorgesehenen Verwendung oder Verarbeitung, im Falle der Verarbeitung unter Angabe von Art und Menge der Zutaten sowie der voraussichtlichen Ausbeute,
vorzulegen, sofern dies nicht bereits nach dem Alkoholsteuergesetz sowie aus den zu seiner Ausführung erlassenen Rechtsverordnungen erforderlich ist.
(4) Die überwachende Stelle nach § 3 Abs. 2 kann dem Verwender oder Verarbeiter weitere Auflagen erteilen, soweit es der Überwachungszweck erfordert.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WeinAlkoAbsV: Eine Einheit „2a“ ist nicht vorhanden. Benachbarte Einheiten: § 1, § 2, § 3, § 4, § 5.

### Fall 19: WindSeeG § 81
Verweis, um den es geht: „§ 17d Absatz 2 Satz 8“

Text der Vorschrift:
Windenergie-auf-See-Gesetz
§ 81 Realisierungsfristen
(1) Die Fristen für bezuschlagte Bieter, ihre Windenergieanlagen auf See technisch betriebsbereit herzustellen, werden in Abhängigkeit vom Zeitpunkt des Zuschlags und von den Fertigstellungsterminen für die Offshore-Anbindungsleitung bestimmt. Die Fertigstellungstermine bestimmen sich nach dem in § 17d Absatz 2 des Energiewirtschaftsgesetzes festgelegten Verfahren.
(2) Bezuschlagte Bieter müssen
1. innerhalb von
a) zwölf Monaten nach Erteilung der Zuschläge nach § 54 den Antrag auf Erteilung einer Plangenehmigung nach § 66 Absatz 1 Satz 2 stellen und die für die Plangenehmigung erforderlichen Unterlagen beim Bundesamt für Seeschifffahrt und Hydrographie einreichen oder
b) 24 Monaten nach Erteilung der Zuschläge nach § 20 oder § 21 die zur Durchführung des Anhörungsverfahrens über den Plan nach § 73 Absatz 1 des Verwaltungsverfahrensgesetzes erforderlichen Unterlagen beim Bundesamt für Seeschifffahrt und Hydrographie einreichen,
2. spätestens zwei Monate nachdem der Fertigstellungstermin nach § 17d Absatz 2 Satz 8 verbindlich geworden ist, gegenüber der Bundesnetzagentur den Nachweis über eine bestehende Finanzierung für die Errichtung von Windenergieanlagen auf See in dem Umfang der bezuschlagten Gebotsmenge erbringen; für den Nachweis über eine bestehende Finanzierung sind verbindliche Verträge über die Bestellung der Windenergieanlagen, der Fundamente, sofern für das gewählte Anbindungskonzept erforderlich, der für die Windenergieanlagen vorgesehenen Umspannanlage und der parkinternen Verkabelung vorzulegen,
3. spätestens sechs Monate vor dem verbindlichen Fertigstellungstermin gegenüber der Bundesnetzagentur den Nachweis erbringen, dass mit der Errichtung der Windenergieanlagen auf See begonnen worden ist,
4. spätestens zum verbindlichen Fertigstellungstermin gegenüber der Bundesnetzagentur den Nachweis erbringen, dass die technische Betriebsbereitschaft mindestens einer Windenergieanlage auf See einschließlich der zugehörigen parkinternen Verkabelung hergestellt worden ist, und
5. innerhalb von zwölf Monaten nach dem verbindlichen Fertigstellungstermin gegenüber der Bundesnetzagentur den Nachweis erbringen, dass die technische Betriebsbereitschaft der Windenergieanlagen auf See insgesamt hergestellt worden ist; diese Anforderung ist erfüllt, wenn die installierte Leistung der betriebsbereiten Anlagen mindestens zu 95 Prozent der bezuschlagten Gebotsmenge entspricht,
vorbehaltlich der ausnahmsweisen Festsetzung abweichender Realisierungsfristen in der Übergangsphase nach § 37 Absatz 1 Nummer 1 fünfter Halbsatz. Auf Zuschläge nach § 34 sind die Realisi […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WindSeeG: Eine Einheit „17d“ ist nicht vorhanden. Benachbarte Einheiten: § 14, § 14a, § 15, § 16, § 17, § 18, § 19, § 20.

### Fall 20: BMinUZustAnO I.
Verweis, um den es geht: „§ 33 Abs. 5, § 34 Abs. 2 Satz 2, § 42 Abs. 1 Satz 2 und § 84 Satz 2 des Bundesdisziplinargesetzes“

Text der Vorschrift:
Anordnung zur Übertragung disziplinarrechtlicher Zuständigkeiten und Befugnisse im Geschäftsbereich des Bundesministeriums für Umwelt, Naturschutz und Reaktorsicherheit
I. 
Nach § 33 Abs. 5, § 34 Abs. 2 Satz 2, § 42 Abs. 1 Satz 2 und § 84 Satz 2 des Bundesdisziplinargesetzes vom 9. Juli 2001 (BGBl. I S. 1510) werden den Präsidenten oder Präsidentinnen der Behörden des Geschäftsbereichs jeweils für ihren Geschäftsbereich
1. die Befugnis zur Festsetzung der Kürzung der Dienstbezüge bis zum Höchstmaß gemäß § 33 Abs. 3 Nr. 1 des Bundesdisziplinargesetzes,
2. die Befugnis, gemäß § 34 Abs. 2 Satz 1 des Bundesdisziplinargesetzes Disziplinarklage zu erheben,
3. die Befugnis zur Ausübung der Disziplinarbefugnisse bei Ruhestandsbeamten oder Ruhestandsbeamtinnen gemäß § 84 des Bundesdisziplinargesetzes,
4. die Zuständigkeit zum Erlass von Widerspruchsbescheiden gemäß § 42 Abs. 1 des Bundesdisziplinargesetzes, soweit sie oder er zum Erlass der angefochtenen Entscheidung zuständig war,
übertragen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BDG § 33 Disziplinarverfügung: Text vorhanden, Beginn: (1) Disziplinarmaßnahmen werden durch Disziplinarverfügung ausgesprochen.
(2) Die Disziplinarverfügung ist zu begründen und zuzustellen. Die Begründung muss mindestens enthalten:
1. die Tatsachen, die ein Dienstvergehen begründen,
2. die anderen Tatsachen, die für die Entscheidung bedeutsam sind, und
3. die Beweismitte […] Einen nummerierten Absatz 5 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4.

### Fall 21: StromVKG § 83
Verweis, um den es geht: „§§ 91 und 93 sowie Abschnitt 7 des Energiewirtschaftsgesetzes“

Text der Vorschrift:
Strom-Versorgungssicherheits-und-Kapazitätengesetz
§ 83 Rechtsschutz, Rechtsweg, bürgerliche Rechtsstreitigkeiten
(1) Rechtsbehelfe gegen Entscheidungen der Bundesnetzagentur richten sich nach Teil 8 Abschnitt 2 und 3 sowie Abschnitt 4 mit Ausnahme der §§ 91 und 93 sowie Abschnitt 7 des Energiewirtschaftsgesetzes. Rechtsbehelfe nach Satz 1, die unmittelbar das Ausschreibungsverfahren nach Abschnitt 6 betreffen, sind begründet, wenn der Beschwerdeführer im Zuschlagsverfahren nach Abschnitt 7 ohne den Rechtsverstoß einen Zuschlag erhalten hätte. Die Anfechtung eines Zuschlags durch Dritte ist nicht zulässig. Die Bundesnetzagentur erteilt bei einem Rechtsbehelf nach Satz 2 über das nach den §§ 4 bis 6 bestimmte Ausschreibungsvolumen hinaus einen entsprechenden Zuschlag, soweit das Begehren des Rechtsbehelfsführers Erfolg hat und sobald die gerichtliche Entscheidung formell rechtskräftig ist.
(2) Die Entscheidung der Übertragungsnetzbetreiber nach § 32 kann nur im Rahmen des Rechtsbehelfsverfahrens nach Absatz 1 Satz 2 überprüft werden. Die für diese Entscheidung nach § 32 zuständigen Übertragungsnetzbetreiber sind zum Beschwerdeverfahren notwendig beizuladen. § 65 Absatz 2 der Verwaltungsgerichtsordnung ist insofern entsprechend anzuwenden.
(3) Der Bundesgerichtshof muss die Bundesnetzagentur über alle bürgerlichen Rechtsstreitigkeiten, die sich aus diesem Gesetz ergeben, unterrichten. Er muss der Bundesnetzagentur auf Verlangen Abschriften von allen Schriftsätzen, Protokollen, Verfügungen und Entscheidungen übersenden.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EnWG 2005 § 93 Mitteilung der Bundesnetzagentur: Text vorhanden, Beginn: Die Bundesnetzagentur veröffentlicht einen jährlichen Überblick über ihre Verwaltungskosten und die insgesamt eingenommenen Abgaben. Soweit erforderlich, werden Gebühren- und Beitragssätze in den Verordnungen nach § 91 Abs. 8 und § 92 Abs. 3 für die Zukunft angepasst. Einen nummerierten Absatz 7 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 22: UnterlagenBergV § 8
Verweis, um den es geht: „§ 1 Abs. 1 Satz 2, Abs. 2 und 3, §§ 2, 4, 5 Abs. 2 bis 5 und § 7 sowie die Absätze 2 bis 5“

Text der Vorschrift:
Unterlagen-Bergverordnung
§ 8 Sondervorschrift für den Festlandsockel und die Küstengewässer
(1) Für den Bereich des Festlandsockels und für Felder, die sich ausschließlich oder überwiegend in Küstengewässer erstrecken, gelten § 1 Abs. 1 Satz 2, Abs. 2 und 3, §§ 2, 4, 5 Abs. 2 bis 5 und § 7 sowie die Absätze 2 bis 5.
(2) Den Karten und Lagerissen sind die Seekarten oder topographischen Karten des Seegrundes (Arbeitskarten) des Bundesamtes für Seeschiffahrt und Hydrographie in der neuesten Ausgabe zugrunde zu legen.
(3) Die Karten und Lagerisse sollen in dem größten Maßstab angefertigt werden, in dem Seekarten oder Arbeitskarten für das Gebiet vorliegen, auf das sich der Antrag bezieht.
(4) Die Feldeseckpunkte sind in geographischen Koordinaten (Europäisches Datum) anzugeben, die Eckpunkte der Felder, die sich ausschließlich oder überwiegend in Küstengewässer erstrecken, zusätzlich in Gauß-Krügerschen Koordinaten.
(5) Bei einem Antrag auf Bewilligung sind die Fundstellen
1. durch Anschluß an Festpunkte der Landesvermessung,
2. mit Hilfe der nichtnavigatorischen Funkortung oder
3. mit Hilfe der Satellitengeodäsie
in geographischen Koordinaten (Europäisches Datum) und zusätzlich in Gauß-Krügerschen Koordinaten zu bestimmen, wenn sich das Feld, auf das sich der Antrag bezieht, ausschließlich oder überwiegend in Küstengewässer erstreckt. Es ist das für die jeweilige Fundstelle genaueste Verfahren anzuwenden und die mit ihm erzielte Genauigkeit nachzuweisen. Die Koordinaten der Fundstellen sind in einer Zahlentafel aufzuführen. Abweichungen zwischen den Fundstellen und den Ansatzpunkten der Bohrungen sind, soweit möglich, in den Lagerissen darzustellen. Die zu den Fundstellen gehörenden Wassertiefen sind anzugeben. § 6 Abs. 2 gilt mit der Maßgabe, daß die nächstgelegenen festen Gegenstände einzutragen sind. Liegt die Fundstelle in der Nähe der Grenze des Festlandsockels, so ist auch deren Verlauf einzutragen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
UnterlagenBergV § 7 Unterlagen: Text vorhanden, Beginn: Den Karten und Lagerissen sind die ihnen zugrunde liegenden Berechnungen und Vermessungsunterlagen mit erläuternden Handzeichnungen beizufügen. Sofern sie nicht in Urschrift oder in amtlich beglaubigter Abschrift beigefügt werden, sind sie mit Datum und Unterschrift dessen zu versehen, der sie angefertigt hat. Einen nummerierten Absatz 2 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 23: TierSchNutztV § 44
Verweis, um den es geht: „§ 35 Absatz 7“

Text der Vorschrift:
Tierschutz-Nutztierhaltungsverordnung
§ 44 Ordnungswidrigkeiten
[…] ass ein Kaninchen jederzeit Zugang zu grob strukturiertem Raufutter und zu Nagematerial hat,
41a. entgegen § 35 Absatz 1 Nummer 4 nicht sicherstellt, dass während der Lichtstunden die Beleuchtungsstärke mindestens 40 Lux, in Kopfhöhe der Tiere gemessen, beträgt,
42. entgegen § 35 Absatz 1 Nummer 6 nicht sicherstellt, dass bei Verwendung künstlicher Beleuchtung die künstliche Beleuchtung für mindestens acht Stunden ununterbrochen während der Nacht zurückgeschaltet wird,
42a. entgegen § 35 Absatz 1 Nummer 7 nicht sicherstellt, dass die Dauer der ununterbrochenen Lichtstunden mit einer Stärke von mindestens 40 Lux mindestens acht Stunden beträgt,
42b. entgegen § 35 Absatz 2 Satz 1 nicht sicherstellt, dass die Kaninchen in der dort genannten Weise in Augenschein genommen werden,
43. entgegen § 35 Absatz 4 Satz 1, § 36 Absatz 4 Satz 1, auch in Verbindung mit § 37 Absatz 4, oder § 37 Absatz 5 Satz 1 oder Satz 2 eine Aufzeichnung nicht, nicht richtig oder nicht vollständig führt,
44. entgegen § 35 Absatz 5, auch in Verbindung mit § 37 Absatz 5 Satz 3, oder § 36 Absatz 4 Satz 2, auch in Verbindung mit § 37 Absatz 4, eine Aufzeichnung nicht oder nicht mindestens drei Jahre aufbewahrt oder nicht oder nicht rechtzeitig vorlegt,
44a. entgegen § 35a Absatz 1 ein Kaninchen hält,
44b. entgegen § 35 Absatz 7 nicht sicherstellt, dass eine dort genannte Person in den dort genannten Kenntnissen und Fertigkeiten angewiesen und angeleitet wird,
45. entgegen § 36 Absatz 3 Nummer 1, auch in Verbindung mit § 37 Absatz 4, eine Ursache nicht oder nicht rechtzeitig feststellen lässt,
45a. entgegen § 37 Absatz 1 eine Häsin besamt oder deckt oder
46. entgegen § 37 Absatz 2 Satz 1 ein Jungtier absetzt.
(2) Ordnungswidrig im Sinne des § 18 Abs. 1 Nr. 3 Buchstabe b des Tierschutzgesetzes handelt, wer vorsätzlich oder fahrlässig entgegen § 4 Abs. 2 Satz 1 oder 3 auch in Verbindung mit § 14 Abs. 2 Satz 2, oder § 14 Abs. 2 Satz 1 eine Aufzeichnung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig macht, nicht oder nicht mindestens drei Jahre aufbewahrt oder nicht oder nicht rechtzeitig vorlegt. […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
TierSchNutztV § 35 Allgemeine Anforderungen an das Halten von Kaninchen: Text vorhanden, Beginn: (1) Wer Kaninchen hält, hat sicherzustellen, dass
1. alle Kaninchen jederzeit Zugang zu grob strukturiertem Raufutter wie Stroh oder Heu und zu geeignetem Nagematerial haben,
1a. die Tiere jederzeit Zugang zu Tränkwasser haben,
2. Umgruppierungen möglichst vermieden werden,
3. Teile von Haltungseinrichtungen, Ausrüstun […] Einen nummerierten Absatz 7 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4, 5.

### Fall 24: KredWG § 35
Verweis, um den es geht: „§ 33 Absatz 1 Satz 1 Nummer 1 bis 8, Absatz 1a oder Absatz 2 Nummer 1 bis 3“

Text der Vorschrift:
Kreditwesengesetz
§ 35 Erlöschen und Aufhebung der Erlaubnis
[…] rf nach Artikel 14 Absatz 5 der Verordnung (EU) Nr. 1024/2013 vor. Die Erlaubnis erlischt auch dann, wenn im Zuge einer Umwandlung nach § 305, § 320 oder § 333 des Umwandlungsgesetzes ein als juristische Person verfasstes Institut seinen juristischen Sitz ins Ausland verlegt. Die Erlaubnis für das Betreiben von Bankgeschäften im Sinne des § 1 Absatz 1 Satz 2 Nummer 12 erlischt auch dann, wenn die Zulassung der zentralen Gegenpartei nach Artikel 14 der Verordnung (EU) Nr. 648/2012 zur Erbringung von Clearingdienstleistungen durch die Bundesanstalt abgelehnt wurde und die Ablehnung bestandskräftig ist. Die Erlaubnis für das Betreiben von Bankgeschäften im Sinne des § 1 Absatz 1 Satz 2 Nummer 4 und 10 sowie zum Erbringen von Finanzdienstleistungen im Sinne des § 1 Absatz 1a Satz 2 Nummer 1 bis 4 erlischt mit Aufhebung oder Erlöschen der Erlaubnis des Instituts zum Betreiben sonstiger Bankgeschäfte.
(2) Die Aufsichtsbehörde kann die Erlaubnis außer nach den Vorschriften des Verwaltungsverfahrensgesetzes aufheben, wenn
1. der Geschäftsbetrieb, auf den sich die Erlaubnis bezieht, seit mehr als sechs Monaten nicht mehr ausgeübt worden ist;
2. ein Kreditinstitut in der Rechtsform des Einzelkaufmanns betrieben wird;
3. ihr Tatsachen bekannt werden, welche die Versagung der Erlaubnis nach § 33 Absatz 1 Satz 1 Nummer 1 bis 8, Absatz 1a oder Absatz 2 Nummer 1 bis 3 rechtfertigen würden;
4. Gefahr für die Erfüllung der Verpflichtungen des Instituts gegenüber seinen Gläubigern, insbesondere für die Sicherheit der dem Institut anvertrauten Vermögenswerte, besteht und die Gefahr nicht durch andere Maßnahmen nach diesem Gesetz abgewendet werden kann; eine Gefahr für die Sicherheit der dem Institut anvertrauten Vermögenswerte besteht auch
a) bei einem Verlust in Höhe der Hälfte der nach Artikel 72 der Verordnung (EU) Nr. 575/2013 in der jeweils geltenden Fassung maßgebenden Eigenmittel oder
b) bei einem Verlust in Höhe von jeweils mehr als 10 vom Hundert der nach Artikel 72 der Verordnung (EU) Nr. 575/2013 in der jeweils geltenden Fassung maßgebenden Eigenmittel in mindestens drei aufeinanderfolgenden Geschäftsjahren;
5. (weggefallen)
6. das Institut nachhaltig gegen Bestimmungen dieses Gesetzes, des Geldwäschegesetzes, des Wertpapierhandelsgesetzes, der Verordnung (EU) 2023/1113 oder die zur Durchführung dieser Gesetze erlassenen Verordnungen oder Anordnungen verstoßen hat;
7. das Institut nachhaltig gegen die Artikel 14, 15, 16 Absatz 1 oder Absatz 2, Artikel 17 Absatz 1, 2, 4, 5 oder 8, Artikel 18 Absatz 1 bis 6, Artikel 19 Absatz 1 bis 3, 5 bis 7 oder 11 oder Artikel  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
KredWG § 33 Versagung der Erlaubnis: Text vorhanden, Beginn: (1) Die Erlaubnis ist zu versagen, wenn
1. die zum Geschäftsbetrieb erforderlichen Mittel, insbesondere ein ausreichendes Anfangskapital bestehend aus hartem Kernkapital nach Artikel 50 der Verordnung (EU) Nr. 575/2013 abzüglich des Postens nach Artikel 26 Absatz 1 Buchstabe f der Verordnung (EU) Nr. 575/2013, im Inlan […] Absatz 1a: (1a) (weggefallen)
