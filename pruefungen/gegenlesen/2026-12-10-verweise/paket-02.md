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

### Fall 9: RAG 11 § 2
Verweis, um den es geht: „§ 1282 Abs. 2 der Reichsversicherungsordnung, § 59 Abs. 2 des Angestelltenversicherungsgesetzes oder § 79 Abs. 2 des Reichsknappschaftsgesetzes“

Text der Vorschrift:
Elftes Rentenanpassungsgesetz
§ 2 
(1) Renten, die nach den §§ 1253ff. der Reichsversicherungsordnung, §§ 30ff. des Angestelltenversicherungsgesetzes oder §§ 53ff. des Reichsknappschaftsgesetzes berechnet sind, sind so anzupassen, daß sich eine Rente ergibt, wie sie sich nach Anwendung von § 1255 Abs. 1 letzter Halbsatz der Reichsversicherungsordnung, § 32 Abs. 1 letzter Halbsatz des Angestelltenversicherungsgesetzes und § 54 Abs. 1 letzter Halbsatz des Reichsknappschaftsgesetzes sowie der Kürzungs- und Ruhensvorschriften ergeben würde, wenn die Rente ohne Änderung der übrigen Berechnungsfaktoren unter Zugrundelegung der allgemeinen Bemessungsgrundlage für das Jahr 1968 und der Beitragsbemessungsgrenze der knappschaftlichen Rentenversicherung für dieses Jahr berechnet werden würde; Abweichungen infolge Abrundungen sind zulässig. Bei Leistungen oder Leistungsanteilen aus der knappschaftlichen Rentenversicherung sind die nach Artikel 2 § 9 Abs. 1a des Knappschaftsrentenversicherungs-Neuregelungsgesetzes für Versicherungsfälle des Jahres 1968 maßgebenden Jahresbeträge zu berücksichtigen. Für Knappschaftsausgleichsleistungen gilt § 98a Abs. 2 Satz 1 des Reichsknappschaftsgesetzes mit der Maßgabe, daß dem Versicherten der für den Monat Dezember 1968 zu gewährende Leistungszuschlag zu zwei Dritteln zu belassen ist. § 1282 Abs. 2 der Reichsversicherungsordnung, § 59 Abs. 2 des Angestelltenversicherungsgesetzes oder § 79 Abs. 2 des Reichsknappschaftsgesetzes gilt nicht in den Fällen, in denen die §§ 1278, 1279 der Reichsversicherungsordnung, §§ 55, 56 des Angestelltenversicherungsgesetzes oder §§ 75, 76 des Reichsknappschaftsgesetzes angewendet worden sind.
(2) Absatz 1 gilt nicht für Renten, bei denen § 1253 Abs. 2 Satz 5 allein oder in Verbindung mit § 1254 Abs. 2 Satz 2, § 1268 Abs. 2 Satz 2 der Reichsversicherungsordnung, § 30 Abs. 2 Satz 5 allein oder in Verbindung mit § 31 Abs. 2 Satz 2, § 45 Abs. 2 Satz 2 des Angestelltenversicherungsgesetzes, § 53 Abs. 3 Satz 5 allein oder in Verbindung mit § 53 Abs. 5 Satz 2, § 69 Abs. 2 Satz 2 des Reichsknappschaftsgesetzes, Artikel 2 § 38 Abs. 3 Satz 4 zweiter Halbsatz des Arbeiterrentenversicherungs-Neuregelungsgesetzes oder Artikel 2 § 37 Abs. 3 Satz 4 zweiter Halbsatz des Angestelltenversicherungs-Neuregelungsgesetzes angewendet worden ist.
(3) Absatz 1 gilt entsprechend für Renten der knappschaftlichen Rentenversicherung, die nach Artikel 2 § 24 Abs. 5 des Knappschaftsrentenversicherungs-Neuregelungsgesetzes gezahlt werden.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RVO: Eine Einheit „1282“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 10: WindSeeG § 95
Verweis, um den es geht: „§ 118 Absatz 12 des Energiewirtschaftsgesetzes“

Text der Vorschrift:
Windenergie-auf-See-Gesetz
§ 95 Netzanbindungskapazität; Zulassung, Errichtung, Betrieb und Beseitigung
(1) Zur Anbindung einer Pilotwindenergieanlage auf See kann der Betreiber die zugewiesene Netzanbindungskapazität nutzen, die er
1. aufgrund eines Zuschlags nach den §§ 20, 21, 34 oder 54 auf einer nach dem Flächenentwicklungsplan vorgesehenen Offshore-Anbindungsleitung oder auf einer Offshore-Anbindungsleitung nach § 31 Absatz 1 Satz 1 Nummer 3 hat,
2. aufgrund einer unbedingten Netzanbindungszusage nach § 118 Absatz 12 des Energiewirtschaftsgesetzes oder einer Zuweisung nach § 17d Absatz 3 Satz 1 des Energiewirtschaftsgesetzes in der vor dem 1. Januar 2017 geltenden Fassung auf einer vorhandenen Offshore-Anbindungsleitung hat, oder
3. aufgrund einer Zuweisung nach Absatz 2 auf einer Offshore-Anbindungsleitung.
Zur Anbindung einer Pilotwindenergieanlage auf See, die sich in einem nach § 5 Absatz 2 festgelegten Testfeld befindet, kann der Betreiber des Testfelds die zugewiesene Netzanbindungskapazität nutzen, die ihm nach Absatz 5 zugewiesen wird.
(2) Auf Antrag, der zusammen mit dem Antrag auf Feststellung einer Pilotwindenergieanlage auf See nach § 93 gestellt werden muss, weist die Bundesnetzagentur im Benehmen mit dem Bundesamt für Seeschifffahrt und Hydrographie dem Betreiber für eine Pilotwindenergieanlage auf See durch Bescheid Netzanbindungskapazität auf einer Offshore-Anbindungsleitung, die im Flächenentwicklungsplan nach § 5 Absatz 2 Satz 1 Nummer 2 als verfügbar ausgewiesen ist, zu. Später gestellte Anträge von anderen Betreibern von Pilotwindenergieanlagen auf See auf Zuweisung derselben Netzanbindungskapazität sind mit der Zuweisung nach Satz 1 abzulehnen. Die Zuweisung erfolgt im Fall des Satzes 1 höchstens in dem Umfang, der im Flächenentwicklungsplan als verfügbar ausgewiesen ist. Die Bundesnetzagentur kann
1. die Zuweisung von Netzanbindungskapazität für Pilotwindenergieanlagen auf See mit Nebenbestimmungen nach § 36 des Verwaltungsverfahrensgesetzes versehen, oder
2. durch Festlegung nach § 29 Absatz 1 des Energiewirtschaftsgesetzes nähere Bestimmungen zum Verfahren zur Zuweisung treffen; dies schließt insbesondere Festlegungen zur Art und Ausgestaltung des Zuweisungsverfahrens und zu den Mindestvoraussetzungen für die Zuweisung von Netzanbindungskapazitäten für Pilotwindenergieanlagen auf See ein.
(3) § 69 Absatz 3 Satz 3 und Absatz 6 ist für Pilotwindenergieanlagen auf See in der ausschließlichen Wirtschaftszone mit der Maßgabe anzuwenden, dass auch ohne Vorliegen eines Zuschlags der Plan festgestellt oder die Plangenehmigung erteilt werden darf, wenn der Vorhabenträger für die Pilotwindenergieanlagen auf See über Netzanbindungskapazi […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EnWG 2005 § 118 Übergangsregelungen: Text vorhanden, Beginn: (1) Das Bundesministerium für Wirtschaft und Energie legt spätestens zum 1. Juli 2027 einen Bericht zur Evaluierung der Grundversorgung nach § 36 vor, in dem insbesondere das Verfahren zur Bestimmung des Grundversorgers nach § 36 Absatz 2 und mögliche alternative Verfahren untersucht werden.
(2) Solange und soweit die  […] Absatz 12: (12) (weggefallen)

### Fall 11: NSVerbG § 23a
Verweis, um den es geht: „§ 1242b der Reichsversicherungsordnung“

Text der Vorschrift:
Gesetz zur Regelung der Verbindlichkeiten nationalsozialistischer Einrichtungen und der Rechtsverhältnisse an deren Vermögen
§ 23a Nachversicherung in Sonderfällen
(1) Personen, die nach Maßgabe des § 1242b der Reichsversicherungsordnung, des § 18 des Angestelltenversicherungsgesetzes in der bis zum 8. Mai 1945 geltenden Fassung in Verbindung mit § 20 der Verordnung über die Nachversicherung von freiwillig länger dienenden Soldaten der Wehrmacht und Angehörigen des Reichsarbeitsdienstes vom 21. Juli 1939 (Reichsgesetzbl. I S. 1314) bei Ausscheiden aus dem Dienstverhältnis ohne Versorgung in der gesetzlichen Rentenversicherung nachzuversichern gewesen wären, gelten für die zwei Jahre übersteigende Dienstzeit vor dem 1. Januar 1940 in der allgemeinen Rentenversicherung als nachversichert, es sei denn, daß die Nachversicherung für diese Zeit bereits erfolgt ist oder diese Zeit bei der Bemessung einer Versorgung nach beamtenrechtlichen Vorschriften oder Grundsätzen berücksichtigt wird. Dies gilt auch für den Fall des Todes, wenn rentenberechtigte Hinterbliebene vorhanden sind. Änderungen des § 20 der in Satz 1 bezeichneten Verordnung bleiben unberücksichtigt.
(2) Soweit eine Nachversicherung als durchgeführt gilt, gelten die daraus erworbenen Anwartschaften sowie Anwartschaften aus Beiträgen, die für Zeiten entrichtet sind, die vor den in Absatz 1 genannten Zeiten liegen, als bis zum 31. Dezember 1956 erhalten.
(3) Die Gewährung von Leistungen richtet sich nach den Vorschriften der allgemeinen Rentenversicherung.
(4) § 20 Abs. 4 und §§ 21 bis 23 gelten entsprechend.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RVO: Eine Einheit „1242b“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 12: LuftKostV Anlage
Verweis, um den es geht: „§ 28b LuftVZO“

Text der Vorschrift:
Kostenverordnung der Luftfahrtverwaltung
Anlage Gebührenverzeichnis (zu § 2 Absatz 1)
[…] ngene Stunde für alle Tätigkeiten im Zusammenhang mit der Mitwirkung | 46 bis 92 EUR
| c) | Nachprüfung | 5/10 der erhobenen Grundgebühr zuzüglich Zuschlag nach Buchstabe b
10. | Erlaubnis zum Weiterflug (§ 100 LuftVZO) für Luftfahrzeuge mit einer Höchstabflugmasse |
| a) | bis 5 700 kg | 25 bis 360 EUR
| b) | über 5 700 kg | 140 bis 720 EUR
11. | Gutachtliche Stellungnahme |
| a) | weggefallen |
| b) | § 31 Abs. 3 in Verbindung mit Abs. 2 Nr. 4 LuftVG | 180 bis 3 500 EUR
| c) | § 31 Abs. 3 in Verbindung mit Abs. 2 Nr. 6, 7 und 9 LuftVG | 60 bis 1 250 EUR
| d) | § 31 Abs. 3 in Verbindung mit Abs. 2 Nr. 12 LuftVG | 50 bis 210 EUR
12. | Genehmigung zum Durchfliegen von Gebieten mit Flugbeschränkungen (§ 17 Absatz 2 LuftVO) | 15 bis 65 EUR
13. | Anerkennung oder Genehmigungen von Ausbildungslehrgängen (z. B. § 95a Absatz 1 Satz 1 Nummer 4 LuftPersV; Anhang I FCL.115 der Verordnung (EU) Nr. 1178/2011)) |
| a) | in Fällen der Zuständigkeit eines Landes | 45 bis 150 EUR
| b) | in Fällen der Zuständigkeit des Luftfahrt-Bundesamtes | 60 bis 430 EUR
14. | Qualifikation synthetischer Flugübungsgeräte (JAR-STD 1A.015, 2A.015, 3A.015, 4A.015, 1H.015, 2H.015, 3H.015 Anhang VI ARA.FSTD.100 der Verordnung (EU) Nr. 1178/2011) | 100 bis 7 000 EUR
15. | Anerkennung synthetischer Flugübungsgeräte (§ 28b LuftVZO, JAR-FCL 1.005, JAR-FCL 2.005, JAR-FCL 4.005 § 15 LuftPersV; Anhang VII ORA.GEN.105 der Verordnung (EU) Nr. 1178/2011) | 100 bis 2 000 EUR
16. | Anerkennung von Schulungsprogrammen (§ 1 Abs. 2 LuftBO in Verbindung mit OPS 1.965 und OPS 1.978 oder OPS 1.1005 oder OPS 1.1015 oder JAR-OPS 3.965 deutsch) | 260 bis 770 EUR
17. | Anerkennung |
| a) | von Schulungsprogrammen zur Ausbildung an synthetischen Flugübungsgeräten (JAR-FCL 4.405 deutsch; Anhang VII ORA.ATO.105 der Verordnung (EU) Nr. 1178/2011) | 100 bis 400 EUR
| b) | von Lehrpersonal für die Ausbildung an synthetischen Flugübungsgeräten (JAR-FCL 4.405 deutsch; Anhang VII ORA.ATO.105 der Verordnung (EU) Nr. 1178/2011) | 80 bis 300 EUR
18. | Anerkennung als flugmedizinisches Zentrum oder als flugmedizinischer Sachverständiger (Anhang VI ARA.AeMC.110 der Verordnung (EU) Nr. 1178/2011) | 70 bis 910 EUR
19. | Prüfung des Fortbestehens der Anerkennungsvoraussetzungen von flugmedizinischen Zentren und flugmedizinischen Sachverständigen mittels Ortstermin (Anhang VI ARA.AeMC.110 und ARA.MED.200 der Verordnung (EU) Nr. 1178/2011) | 200 bis 2 600 EUR
20. | Anerkennung eines Grund- oder Aufbaulehrgangs für flugmedizinische Sachverständige (Anhang IV MED.D.020 der Verordnung (EU) Nr. 1178/2011) | 500 bis 1 500 EUR
21. | An […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
LuftVZO: Eine Einheit „28b“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 13: KrWaffKontrG § 22b
Verweis, um den es geht: „§ 59 Absatz 4 des Waffengesetzes“

Text der Vorschrift:
Gesetz über die Kontrolle von Kriegswaffen
§ 22b Verletzung von Ordnungsvorschriften
(1) Ordnungswidrig handelt, wer vorsätzlich oder fahrlässig
1. eine Auflage nach § 10 Abs. 1 nicht, nicht vollständig oder nicht rechtzeitig erfüllt,
2. das Kriegswaffenbuch nach § 12 Abs. 2 nicht, unrichtig oder nicht vollständig führt,
3. Meldungen nach § 12 Abs. 5 oder Anzeigen nach § 12 Abs. 6 nicht, unrichtig, nicht vollständig oder nicht rechtzeitig erstattet sowie in den Fällen des § 12 Absatz 6 Nummer 1 Kriegswaffen im Bundesgebiet ohne Genehmigung nach § 3 Absatz 2 selbst befördert oder eine Auflage nach § 12 Abs. 6 Satz 4 oder 5 nicht erfüllt,
3a. einer nach § 12a Abs. 1 oder § 13a erlassenen Rechtsverordnung zuwiderhandelt, soweit sie für einen bestimmten Tatbestand auf diese Bußgeldvorschrift verweist,
4. Auskünfte nach § 14 Abs. 5 nicht, unrichtig, nicht vollständig oder nicht rechtzeitig erteilt,
5. Betriebsaufzeichnungen und sonstige Unterlagen entgegen § 14 Abs. 5 nicht, nicht vollständig oder nicht rechtzeitig vorlegt,
6. der Pflicht nach § 14 Abs. 5 zur Duldung des Betretens von Räumen und Grundstücken zuwiderhandelt,
7. als Inhaber einer Erlaubnis gemäß § 59 Absatz 4 des Waffengesetzes von 1972 außerhalb eines befriedeten Besitztums Kriegswaffen ohne Genehmigung nach § 3 Absatz 2 selbst befördert.
(2) Die Ordnungswidrigkeit kann mit einer Geldbuße bis zu fünftausend Euro geahndet werden.
(3) Ordnungswidrig handelt ferner, wer vorsätzlich oder fahrlässig entgegen § 12 Abs. 3 bei der Übergabe zur Beförderung von Kriegswaffen eine Ausfertigung der Genehmigungsurkunde nicht übergibt oder entgegen § 12 Abs. 4 bei der Beförderung eine Ausfertigung der Genehmigungsurkunde nicht mitführt. Die Ordnungswidrigkeit kann mit einer Geldbuße geahndet werden.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WaffG 2002 § 59 Verwaltungsvorschriften: Text vorhanden, Beginn: Das Bundesministerium des Innern, für Bau und Heimat erlässt allgemeine Verwaltungsvorschriften über den Erwerb und das Führen von Schusswaffen durch Behörden und Bedienstete seines Geschäftsbereichs sowie über das Führen von Schusswaffen durch erheblich gefährdete Hoheitsträger im Sinne von § 55 Abs. 2; die anderen ob […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 14: RTrAbwG§11Abs3DV § 1
Verweis, um den es geht: „§§ 37b, 37c, 37d“

Text der Vorschrift:
Verordnung zur Durchführung des § 11 Abs. 3 des Rechtsträger-Abwicklungsgesetzes
§ 1 
(1) Ein Anspruch auf Alters- und Hinterbliebenenversorgung nach § 11 Abs. 2 des Gesetzes gilt an den Träger der Versorgungslast in der Höhe als abgetreten, in der dieser an die anspruchsberechtigte Person nach den Vorschriften des Kapitels I des Gesetzes zur Regelung der Rechtsverhältnisse der unter Artikel 131 des Grundgesetzes fallenden Personen und den ergänzenden Übergangs- und Schlußvorschriften Zahlungen der folgenden Art geleistet hat oder leistet:
1. Ruhegehalt, Witwengeld, Witwergeld, Waisengeld, Unterhaltsbeitrag, Übergangsgehalt,
2. Ruhevergütung, Ruhelohn, Übergangsvergütung, Übergangslohn, Übergangsbezüge,
3. Bezüge nach den §§ 37b, 37c, 37d,
4. Kapitalabfindung,
5. Entlassungsgeld.
(2) Zu den Zahlungen nach Absatz 1 gehören auch jährliche Sonderzuwendungen nach dem Gesetz vom 15. Juli 1965 (Bundesgesetzbl. I S. 609) und frühere auf Gesetz beruhende einmalige Zahlungen (z.B. Weihnachtszuwendungen, Überbrückungszulagen).

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RTrAbwG§11Abs3DV: Eine Einheit „37b“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 15: LAG § 232
Verweis, um den es geht: „§ 304“

Text der Vorschrift:
Lastenausgleichsgesetz
§ 232 Ausgleichsleistungen mit Rechtsanspruch
(1) Als Ausgleichsleistungen mit Rechtsanspruch werden gewährt
1. Hauptentschädigung (§§ 243 bis 252),
2. Kriegsschadenrente (§§ 261 bis 292c),
3. Hausratentschädigung (§§ 293 bis 297),
4. Entschädigung im Währungsausgleich für Sparguthaben Vertriebener (§ 304),
5. Entschädigung nach dem Altsparergesetz.
(2) Der Rechtsanspruch gilt als mit dem 1. April 1952 in der Person des Geschädigten (§ 229) entstanden; in den Fällen des Absatzes 1 Nr. 4 und 5 gelten insoweit die entsprechenden Vorschriften des Währungsausgleichsgesetzes und des Altsparergesetzes.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
LAG § 304: als weggefallen geführt. Text: (weggefallen)

### Fall 16: KredInstNdlG § 12
Verweis, um den es geht: „§§ 52, 53 der Kostenordnung“

Text der Vorschrift:
Gesetz über den Niederlassungsbereich von Kreditinstituten
§ 12 
(1) Gerichtsgebühren und notarielle Beurkundungsgebühren, die anläßlich der Auflösung und Ausgründung von Kreditinstituten auf Grund dieses Gesetzes entstehen, werden auf die Hälfte ermäßigt. Die ermäßigte Gebühr für eine Beurkundung beträgt höchstens 2.500 Deutsche Mark.
(2) Werden Beschlüsse oder Rechtsgeschäfte, für deren Beurkundung die Gebühren nach Absatz 1 zu ermäßigen sind, zugleich mit anderen nicht unter Absatz 1 fallenden Beschlüssen oder Rechtsgeschäften beurkundet, angemeldet oder eingetragen und ist dafür eine einheitliche Gebühr zu erheben, so wird nur der Teilbetrag der Gesamtgebühr nach Maßgabe des Absatzes 1 auf die Hälfte ermäßigt, der die Gebühr, die für das nicht unter Absatz 1 fallende Geschäft bei gesonderter Vornahme zu erheben wäre, übersteigt.
(3) Die Ermäßigung erstreckt sich nicht auf die Zusatzgebühr für Beurkundungen außerhalb der Gerichtsstelle und für fremdsprachliche Erklärungen (§§ 52, 53 der Kostenordnung). Die Gebühr für die Beurkundung außerhalb der Gerichtsstelle darf jedoch den Betrag der für das Geschäft selbst zu erhebenden ermäßigten Gebühr nicht übersteigen.
(4) Die Bestimmungen über die Mindestgebühr (§ 26 Abs. 3, § 72 der Kostenordnung) bleiben unberührt.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
CSCGKostO: Eine Einheit „52“ ist nicht vorhanden. Benachbarte Einheiten: keine.
