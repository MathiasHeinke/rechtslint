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

### Fall 9: MSchnAusbV 2004 § 3
Verweis, um den es geht: „§ 1 Abs. 2 des Berufsbildungsgesetzes“

Text der Vorschrift:
Verordnung über die Berufsausbildung zum Maßschneider/zur Maßschneiderin
§ 3 Zielsetzung der Berufsausbildung
Die in dieser Verordnung genannten Fertigkeiten und Kenntnisse sollen bezogen auf Arbeits- und Geschäftsprozesse vermittelt werden. Sie sollen so vermittelt werden, dass die Auszubildenden zur Ausübung einer qualifizierten beruflichen Tätigkeit im Sinne von § 1 Abs. 2 des Berufsbildungsgesetzes befähigt werden, die insbesondere selbständiges Planen, Durchführen und Kontrollieren sowie das Handeln im betrieblichen Gesamtzusammenhang einschließt. Die in Satz 2 beschriebene Befähigung ist auch in den Prüfungen nach den §§ 10 und 11 nachzuweisen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BBiG 2005 § 1 Ziele und Begriffe der Berufsbildung: Text vorhanden, Beginn: (1) Berufsbildung im Sinne dieses Gesetzes sind die Berufsausbildungsvorbereitung, die Berufsausbildung, die berufliche Fortbildung und die berufliche Umschulung.
(2) Die Berufsausbildungsvorbereitung dient dem Ziel, durch die Vermittlung von Grundlagen für den Erwerb beruflicher Handlungsfähigkeit an eine Berufsausbil […] Absatz 2: (2) Die Berufsausbildungsvorbereitung dient dem Ziel, durch die Vermittlung von Grundlagen für den Erwerb beruflicher Handlungsfähigkeit an eine Berufsausbildung in einem anerkannten Ausbildungsberuf heranzuführen.

### Fall 10: IfSG § 28b
Verweis, um den es geht: „§ 28 Absatz 1 und den Absätzen 2 bis 4“

Text der Vorschrift:
Infektionsschutzgesetz
§ 28b Besondere Schutzmaßnahmen zur Verhinderung der Verbreitung der Coronavirus-Krankheit-2019 (COVID-19) unabhängig von einer epidemischen Lage von nationaler Tragweite bei saisonal hoher Dynamik
[…] zum Tragen einer medizinischen Gesichtsmaske (Mund-Nasen-Schutz) oder einer Atemschutzmaske (FFP2 oder vergleichbar) für Veranstaltungen in öffentlich zugänglichen Innenräumen,
3. die Verpflichtung für den Groß- und Einzelhandel, für Betriebe, Einrichtungen, Gewerbe sowie Angebote und Veranstaltungen aus dem Freizeit-, Kultur- und Sportbereich für öffentlich zugängliche Innenräume, in denen sich mehrere Personen aufhalten, Hygienekonzepte zu erstellen, die die Bereitstellung von Desinfektionsmitteln sowie Maßnahmen zur Vermeidung unnötiger Kontakte und Lüftungskonzepte vorsehen können,
4. die Anordnung eines Abstandsgebots mit einem Abstand von 1,5 Metern (Mindestabstand) im öffentlichen Raum, insbesondere in öffentlich zugänglichen Innenräumen,
5. die Festlegung von Personenobergrenzen für Veranstaltungen in öffentlich zugänglichen Innenräumen.
Absatz 1 Satz 3 gilt entsprechend. Die Feststellung nach Satz 1 gilt als aufgehoben, sofern das Parlament in dem betroffenen Land nicht spätestens drei Monate nach der Feststellung nach Satz 1 die Feststellung erneut trifft; dies gilt entsprechend, sofern das Parlament in dem betroffenen Land nicht spätestens drei Monate nach der erneuten Feststellung erneut die Feststellung trifft.
(5) Rechtsverordnungen, die nach § 32 in Verbindung mit § 28 Absatz 1 und den Absätzen 2 bis 4 erlassen werden, sind mit einer allgemeinen Begründung zu versehen. Schutzmaßnahmen nach den Absätzen 2 bis 4 in Verbindung mit § 28 Absatz 1 und nach § 28 Absatz 1 Satz 1 und 2 und nach den §§ 29 bis 31 können jeweils auch kumulativ angeordnet werden. Individuelle Schutzmaßnahmen gegenüber Kranken, Krankheitsverdächtigen, Ansteckungsverdächtigen oder Ausscheidern nach § 28 Absatz 1 Satz 1 sowie die Schließung von Einrichtungen und Betrieben im Einzelfall nach § 28 Absatz 1 Satz 1 und 2 bleiben unberührt. Bei Entscheidungen über Schutzmaßnahmen sind soziale, gesellschaftliche und wirtschaftliche Auswirkungen auf den Einzelnen und die Allgemeinheit einzubeziehen und zu berücksichtigen, soweit dies mit der Erreichung der in Absatz 6 genannten Ziele vereinbar ist. Die besonderen Belange von Kindern und Jugendlichen sind zu berücksichtigen.
(6) Entscheidungen über Schutzmaßnahmen nach den Absätzen 2 bis 4 sind insbesondere am Schutz von Leben und Gesundheit durch Verhinderung einer Vielzahl schwerer Krankheitsverläufe, am Schutz vulnerabler Personengruppen und der Funktionsfähigkeit des Gesundheitssystems und der sonstigen Kritischen Infrastrukturen auszurichten.
(7) Eine konkrete Gefahr für die Funktionsfähigkeit des Gesundheitssystems oder der […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
IfSG § 28 Schutzmaßnahmen: Text vorhanden, Beginn: (1) Werden Kranke, Krankheitsverdächtige, Ansteckungsverdächtige oder Ausscheider festgestellt oder ergibt sich, dass ein Verstorbener krank, krankheitsverdächtig oder Ausscheider war, so trifft die zuständige Behörde die notwendigen Schutzmaßnahmen, insbesondere die in den §§ 28a, 28b und 29 bis 31 genannten, soweit u […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3.

### Fall 11: StrRehaHomG § 1
Verweis, um den es geht: „§§ 175 und 175a Nummer 3 und 4 des Strafgesetzbuches“

Text der Vorschrift:
Gesetz zur strafrechtlichen Rehabilitierung der nach dem 8. Mai 1945 wegen einvernehmlicher homosexueller Handlungen verurteilten Personen
§ 1 Aufhebung von Urteilen
(1) Wer wegen einvernehmlicher homosexueller Handlungen als Täter verurteilt wurde, wird rehabilitiert, indem mit diesem Gesetz die strafgerichtlichen Urteile aufgehoben werden, die aufgrund
1. der §§ 175 und 175a Nummer 3 und 4 des Strafgesetzbuches in der Fassung, die in der Bundesrepublik Deutschland bis einschließlich 31. August 1969 und nach dem 8. Mai 1945 in deren späterem Staatsgebiet gegolten hat,
2. der §§ 175 und 175a Nummer 3 und 4 des Strafgesetzbuches in der Fassung, die in der Deutschen Demokratischen Republik bis einschließlich 30. Juni 1968 und nach dem 8. Mai 1945 in deren späterem Staatsgebiet gegolten hat,
3. des § 175 Absatz 1 Nummer 1 und 3 des Strafgesetzbuches in der vom 1. September 1969 bis einschließlich 27. November 1973 geltenden Fassung,
4. des § 175 des Strafgesetzbuches in der vom 28. November 1973 bis einschließlich 10. Juni 1994 geltenden Fassung und
5. des § 151 des Strafgesetzbuches der Deutschen Demokratischen Republik in der vom 1. Juli 1968 bis einschließlich 30. Juni 1989 geltenden Fassung
ergangen sind, es sei denn, den Verurteilungen liegen sexuelle Handlungen mit Personen unter 16 Jahren oder Handlungen zugrunde, die den Tatbestand des § 174, des § 174a, des § 174b, des § 174c oder des § 182 des Strafgesetzbuches in der am 22. Juli 2017 geltenden Fassung erfüllen.
(2) Absatz 1 gilt für strafgerichtliche Unterbringungsanordnungen entsprechend.
(3) Die Aufhebung der Urteile nach den Absätzen 1 und 2 schließt alle darin ausgesprochenen Nebenstrafen und Nebenfolgen sowie alle Maßregeln der Besserung und Sicherung ein, die nicht in Absatz 2 genannt sind.
(4) Die Verfahren, die den in den Absätzen 1 und 2 genannten Urteilen zugrunde liegen, werden eingestellt.
(5) Über die Regelungen dieses Gesetzes hinaus entfaltet die Aufhebung der Urteile nach den Absätzen 1 und 2 keine Rechtswirkungen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
StGB: Eine Einheit „175a“ ist nicht vorhanden. Benachbarte Einheiten: § 172, § 173, § 174, § 174a, § 174b, § 174c, § 175, § 176, § 176a, § 176b, § 176c, § 176d.

### Fall 12: WeinG 1994 § 57
Verweis, um den es geht: „§ 41 Abs. 4 und § 62a Satz 1 in Verbindung mit Satz 2 Nr. 4“

Text der Vorschrift:
Weingesetz
§ 57 Fortbestehen anderer Vorschriften
(1) Solange noch nicht auf Grund der Ermächtigungen dieses Gesetzes neue Regelungen getroffen worden sind, sind
1. § 3 Abs. 3 und 4, § 4 Abs. 2, die §§ 5 bis 7, § 9 Abs. 5, § 10 Abs. 2 Satz 2, Abs. 3, 4 Satz 2 und 3, Abs. 7, 8 Satz 1, Abs. 11, 13 und 14, § 11 Abs. 2 und 5, § 14 Abs. 1, 2 und 4, § 15 Abs. 1 bis 3 und 5, § 17, § 20 Abs. 1 bis 5 und 7, § 22 Abs. 2 Nr. 2 bis 6 erster Halbsatz, § 23 Abs. 2 und 3, § 24 Abs. 2 und 3, § 27 Abs. 2 Nr. 2 bis 5, § 30 Abs. 1 bis 3 Satz 1 Nr. 8, Abs. 5 bis 7, § 31 Abs. 1 bis 4, § 32 Abs. 2 Nr. 2, § 33, § 34, § 51 Abs. 2, § 52 Abs. 2 bis 5, § 54, § 55, § 62 Abs. 1, § 67 Abs. 1 auch in Verbindung mit Anlage 1, Abs. 2 - mit Ausnahme der Verweisung auf § 38 Abs. 2 und 3 Satz 2, § 42 Abs. 3 und § 62a Satz 1 in Verbindung mit Satz 2 Nr. 3 -, Abs. 3 und 4, § 68 Abs. 1 Nr. 2 und 3, Abs. 2 Nr. 1, 2 - mit Ausnahme der Verweisung auf § 37 Abs. 3 und § 62a Satz 1 in Verbindung mit Satz 2 Nr. 1 und 2 -, Nr. 3 und 4 in Verbindung mit Anlage 2, § 69 Abs. 1, 2 Nr. 1, 2 und 7, Abs. 3 - mit Ausnahme der Verweisung auf Absatz 2 Nr. 3 -, Abs. 4 auch in Verbindung mit Anlage 3, Abs. 5 Nr. 1 - mit Ausnahme der Verweisung auf § 41 Abs. 4 und § 62a Satz 1 in Verbindung mit Satz 2 Nr. 4 -, Nr. 2 und 3 in Verbindung mit Anlage 2 und Abs. 6, § 69a und § 70 des Weingesetzes in der Fassung der Bekanntmachung vom 27. August 1982 (BGBl. I S. 1196), das zuletzt durch Artikel 3 der Verordnung vom 17. Januar 1994 (BGBl. I S. 94) geändert worden ist,
2. § 4 Abs. 2, 4 und 6, und § 5 Abs. 1, 3, 5 und 6 und § 25 Abs. 1 Nr. 2 bis 4, Abs. 2 Nr. 1 und 5 und Abs. 3 des Weinwirtschaftsgesetzes in der Fassung der Bekanntmachung vom 29. Oktober 1992 (BGBl. I S. 1824)
jeweils in der bis zum 15. Juli 1994 geltenden Fassung weiter anzuwenden.
(2) Auf Sachverhalte, die vor dem 1. September 1994 entstanden sind, sind die Vorschriften der in Absatz 1 genannten Gesetze hinsichtlich der Verfolgung von Straftaten und Ordnungswidrigkeiten weiter anzuwenden.
(3) Das Bundesministerium für Ernährung und Landwirtschaft wird ermächtigt, durch Rechtsverordnung mit Zustimmung des Bundesrates, soweit die Ermächtigungen dieses Gesetzes nicht ausreichen, auf Grund der in Absatz 1 genannten Gesetze erlassene bundesrechtliche Vorschriften aufzuheben.
(4) Die Landesregierungen werden ermächtigt, durch Rechtsverordnung, soweit die Ermächtigungen dieses Gesetzes nicht ausreichen, auf Grund der in Absatz 1 genannten Gesetze erlassene landesrechtliche Vorschriften aufzuheben.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WeinG 1994 § 41 Satzung: Text vorhanden, Beginn: Der Verwaltungsrat beschließt über die Satzung des Deutschen Weinfonds. Die Satzung bedarf der Genehmigung des Bundesministeriums für Ernährung und Landwirtschaft. Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 13: EinigVtrVbg Art 5
Verweis, um den es geht: „§ 7 Abs. 4 des Arzneimittelgesetzes“

Text der Vorschrift:
Vereinbarung zwischen der Bundesrepublik Deutschland und der Deutschen Demokratischen Republik zur Durchführung und Auslegung des am 31. August 1990 in Berlin unterzeichneten Vertrages zwischen der Bundesrepublik Deutschland und der Deutschen Demokratischen Republik über die Herstellung der Einheit Deutschlands - Einigungsvertrag -
Art 5 
Der am 31. August 1990 in Berlin unterzeichnete Vertrag über die Herstellung der Einheit Deutschlands (Einigungsvertrag) wird wie folgt berichtigt:
1. Anlage I Kapitel III wird wie folgt berichtigt:
a) In Sachgebiet B Abschnitt II Nr. 1 wird Artikel 231 § 2 Abs. 2 Satz 2 wie folgt gefaßt:"§ 55 Abs. 1 gilt mit der Maßgabe, daß die Vereinsregister statt von den Amtsgerichten von den Stellen geführt werden, die vor dem Wirksamwerden des Beitritts in dem in Artikl 3 des Vertrages genannten Gebiet zuständig waren."
b) In Sachgebiet B Abschnitt II Nr. 1 werden in Artikel 232 § 9 die Worte "am Tag vor dem Wirksamwerden des Beitritts" durch die Worte "am Tag des Wirksamwerdens des Beitritts" ersetzt.
2. In Anlage I Kapitel IV Sachgebiet B Abschnitt II Nr. 7 § 2 Nr. 5 Satz 1 werden vor den Worten "Festsetzung von Steuern" die Worte "Änderung der" eingefügt.
3. In Anlage I Kapitel VI Sachgebiet A Abschnitt III Nr. 8 Buchstabe a) ist der letzte Halbsatz wie folgt zu fassen:"wenn sie nach § 7 Abs. 4 des Arzneimittelgesetzes vom 27. November 1986 (GBl. I Nr. 37 S. 473) zugelassen oder nach dem Arzneimittelgesetz vom 5. Mai 1964 (GBl. I Nr. 7 S. 101) registriert sind."
4. In Anlage I Kapitel VIII Sachgebiet H Abschnitt III Nr. 1 Buchst. g) werden in Doppelbuchst. bb) die Worte "das Jahr 1991" durch die Worte "die Jahre 1990 und 1991" ersetzt und der Doppelbuchst. cc) gestrichen.
5. Anlage I Kapitel VIII Sachgebiet Abschnitt III wird wie folgt geändert:
a) In Nummer 1 Buchst. c) wird die Zahl "771" durch die Zahl "769" ersetzt.
b) In Nummer 1 Buchst. c) Abs. 2 wird der letzte Spiegelstrich wie folgt gefaßt:
"- Süddeutschen Eisen- und Stahl-Berufsgenossenschaft erstreckt sich auf das Land Thüringen und auf den Bezirk Chemnitz des Landes Sachsen."
6. Anlage I Kapitel X Sachgebiet D Abschnitt II wird wie folgt geändert:
a) In Nummer 21a Buchst. b) werden in § 28a Abs. 7 Nr. 3 die Worte "in dem in Artikel 3 des Einigungsvertrages genannten Gebiet" gestrichen.
b) In Nummer 21a Buchst. b) wird in § 28a Abs. 9 das Wort "ehemals" gestrichen.
c) In Nummer 33 wird in den Absätzen 1, 3 und 4 jeweils das Wort "gentechnischem" durch das Wort "genetischem" ersetzt.
7. In Anlage II Kapitel III Sachgebiet D Abschnitt I wird § 60 des D-Markbilanzgesetzes wie folgt gefaßt:
"§ 60
Anwendung
Dieses Gesetz ist mit Wirkung vom 1. Juli 1990 anzuwenden, die Bestimmungen des Abschnitts 7 jedoch erst vom Inkrafttreten des Vertrages an."
8. In Anlage II Kapitel X Sachgebiet B Abschnitt I wird Nummer 1 wie folgt gefaßt:
1. Anordnung vom 20. Juli 1990 über die Errichtung der "Stiftung Demokratische […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
AMG 1976 § 7 Radioaktive und mit ionisierenden Strahlen behandelte Arzneimittel: Text vorhanden, Beginn: (1) Es ist verboten, radioaktive Arzneimittel oder Arzneimittel, bei deren Herstellung ionisierende Strahlen verwendet worden sind, in den Verkehr zu bringen, es sei denn, dass dies durch Rechtsverordnung nach Absatz 2 zugelassen ist.
(2) Das Bundesministerium wird ermächtigt, im Einvernehmen mit dem Bundesministerium  […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: 1, 2.

### Fall 14: PTAG § 56
Verweis, um den es geht: „§ 1 in Verbindung mit Abschnitt 5“

Text der Vorschrift:
PTA-Berufsgesetz
§ 56 Ermächtigung zum Erlass der Ausbildungs- und Prüfungsverordnung
(1) Das Bundesministerium für Gesundheit wird ermächtigt, im Benehmen mit dem Bundesministerium für Bildung und Forschung durch Rechtsverordnung, die der Zustimmung des Bundesrates bedarf, in einer Ausbildungs- und Prüfungsverordnung das Nähere zu regeln über
1. die Mindestanforderungen an die schulische Ausbildung,
2. die praktische Ausbildung in der Apotheke,
3. die staatliche Prüfung einschließlich der Bestimmung einer notwendigen weiteren Ausbildung im Fall des Nichtbestehens und
4. das Praktikum in einer Apotheke während der schulischen Ausbildung.
(2) In der Rechtsverordnung nach Absatz 1 kann für antragstellende Personen mit einer außerhalb des Geltungsbereichs dieses Gesetzes erworbenen Berufsqualifikation, die eine Erlaubnis zur Führung der Berufsbezeichnung nach § 1 in Verbindung mit Abschnitt 5 beantragen, sowie für Personen, die den Beruf der pharmazeutisch-technischen Assistentin oder des pharmazeutisch-technischen Assistenten im Wege der Dienstleistungserbringung nach Abschnitt 6 in Deutschland ausüben wollen, das Nähere geregelt werden
1. zum Verfahren bei der Prüfung der Voraussetzungen nach § 2 Absatz 1 Nummer 2 und 3, insbesondere
a) zur Vorlage der von der antragstellenden Person vorzulegenden Nachweise und
b) zu den Ermittlungen durch die zuständige Behörde entsprechend Artikel 50 Absatz 1 bis 3a in Verbindung mit Anhang VII der Richtlinie 2005/36/EG,
2. zur Pflicht von Inhaberinnen und Inhabern solcher Ausbildungsnachweise, nach Maßgabe des Artikels 52 Absatz 1 der Richtlinie 2005/36/EG die in Deutschland geltende Berufsbezeichnung zu führen und deren etwaige Abkürzung zu verwenden,
3. zur Durchführung und zum Inhalt der Eignungsprüfung, der Kenntnisprüfung und des Anpassungslehrgangs,
4. zum Verfahren bei der Ausstellung eines Europäischen Berufsausweises,
5. zum Verfahren bei der Prüfung der Voraussetzungen der Dienstleistungserbringung und
6. zu Fristen für behördliche Entscheidungen.
(3) Abweichungen durch Landesrecht von den Regelungen des Verwaltungsverfahrens in der nach den Absätzen 1 und 2 erlassenen Rechtsverordnung sind ausgeschlossen. Abweichend von Satz 1 können die Länder Abweichungen von den durch Rechtsverordnung im Fall des § 81a des Aufenthaltsgesetzes erlassenen Fristenregelungen vorsehen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
PTAG § 1 Erlaubnis zum Führen der Berufsbezeichnung „pharmazeutisch-technische Assistentin“ oder „pharmazeutisch-technischer Assistent“: Text vorhanden, Beginn: Wer die Berufsbezeichnung „pharmazeutisch-technische Assistentin“ oder „pharmazeutisch-technischer Assistent“ führen will, bedarf der Erlaubnis. Einen nummerierten Absatz 5 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 15: PatAnwO § 52h
Verweis, um den es geht: „§ 52l Absatz 4“

Text der Vorschrift:
Patentanwaltsordnung
§ 52h Erlöschen, Rücknahme und Widerruf der Zulassung; Abwickler
[…] 
(2) Die Zulassung ist mit Wirkung für die Zukunft zurückzunehmen, wenn sich ergibt, dass die Zulassung hätte versagt werden müssen. § 21 Absatz 1 Satz 2 ist entsprechend anzuwenden.
(3) Die Zulassung ist zu widerrufen, wenn die Berufsausübungsgesellschaft
1. die Voraussetzungen der §§ 52b, 52c Absatz 1, des § 52d Absatz 5, der §§ 52i, 52j, 52m oder des § 52n nicht mehr erfüllt, es sei denn, dass sie innerhalb einer von der Patentanwaltskammer zu bestimmenden angemessenen Frist einen den genannten Vorschriften entsprechenden Zustand herbeiführt,
2. in Vermögensverfall geraten ist, es sei denn, dass dadurch die Interessen der Rechtssuchenden nicht gefährdet sind, oder
3. der Patentanwaltskammer gegenüber schriftlich auf die Rechte aus der Zulassung verzichtet hat.
Ein Vermögensverfall nach Satz 1 Nummer 2 wird vermutet, wenn ein Insolvenzverfahren über das Vermögen der Berufsausübungsgesellschaft eröffnet ist oder die Berufsausübungsgesellschaft in das Schuldnerverzeichnis (§ 882b der Zivilprozessordnung) eingetragen ist.
(4) Die Zulassung kann widerrufen werden, wenn die Berufsausübungsgesellschaft
1. nicht innerhalb von drei Monaten nach der Zulassung durch die Patentanwaltskammer nach § 52l Absatz 1 eine Kanzlei einrichtet,
2. nicht innerhalb von drei Monaten, nachdem sie nach § 52l Absatz 4 in Verbindung mit § 27 Absatz 2 von der Pflicht, eine Kanzlei zu unterhalten, befreit worden ist oder ein bisheriger Zustellungsbevollmächtigter weggefallen ist, einen Zustellungsbevollmächtigten bestellt oder
3. nicht innerhalb von drei Monaten einen Zustellungsbevollmächtigen bestellt, nachdem
a) sie nach § 59l Absatz 4 in Verbindung mit § 27 Absatz 2 von der Pflicht, eine Kanzlei zu unterhalten, befreit worden ist oder
b) ein bisheriger Zustellungsbevollmächtigter weggefallen ist, oder
4. ihre Kanzlei aufgibt, ohne dass sie von der Pflicht des § 52l befreit worden ist.
(5) Ordnet die Patentanwaltskammer die sofortige Vollziehung an, sind § 137 Absatz 2, 4 und 5, § 138 Absatz 2 und § 143 entsprechend anzuwenden. Wird die Zulassung widerrufen, weil die Berufsausübungsgesellschaft die vorgeschriebene Berufshaftpflichtversicherung nicht unterhält, ist die Anordnung der sofortigen Vollziehung in der Regel zu treffen.
(6) Hat die Berufsausübungsgesellschaft die Zulassung verloren, kann für sie ein Abwickler bestellt werden, wenn die zur gesetzlichen Vertretung bestellten Personen keine hinreichende Gewähr zur ordnungsgemäßen Abwicklung der schwebenden Angelegenheiten bieten. § 48 ist entsprechend anzuwenden. Für die festgesetzte Vergütung des Abwicklers haften die Ges […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
PatAnwO § 52l Kanzlei der Berufsausübungsgesellschaft: Text vorhanden, Beginn: (1) Die Berufsausübungsgesellschaft muss an ihrem Sitz eine Kanzlei unterhalten, in der zumindest ein geschäftsführender Patentanwalt tätig ist.
(2) § 26 Absatz 2 und die §§ 27 und 28 sind entsprechend anzuwenden.
(3) Berufsausübungsgesellschaften, die keinen Sitz im Inland haben, sind verpflichtet, eine Zweigniederlas […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3.

### Fall 16: BMVI-WS-BGebV Anlage
Verweis, um den es geht: „§ 57 Absatz 3 WindSeeG“

Text der Vorschrift:
Besondere Gebührenverordnung Wasserstraßen und Schifffahrt
Anlage (zu § 2) Gebühren- und Auslagenverzeichnis
[…] zw. Übertragung von Energie aus Wind durch eine Person betreiben zu lassen, die die Gewähr für den ordnungsgemäßen Betrieb der Anlage bietet | § 16 Absatz 5 Satz 2 SeeAnlV | 310
105 | Vollziehung der Übertragung des Planfeststellungsbeschlusses, der Plangenehmigung oder der erteilten Genehmigung auf einen anderen Inhaber/Betreiber | § 15 Absatz 5 SeeAnlV | 123
106 | Zielabweichung bei Raumordnungsplänen des Bundes | § 19 ROG | 15 404 – 34 951
107 | Planfeststellungsbeschluss oder Plangenehmigung von Einrichtungen nach dem WindSeeG in der bis zum 31.12.2022 geltenden Fassung | § 45 Absatz 1 WindSeeG | 164 060 – 345 817
108 | Planfeststellung oder Plangenehmigung einer wesentlichen Änderung einer Einrichtung nach demWindSeeG in der bis zum 31.12.2022 geltenden Fassung | § 45 Absatz 1 WindSeeG | 36 593 – 94 459
109 | Feststellung über eine unwesentliche Änderung der Planfeststellung oder Plangenehmigung einer Einrichtung nach dem WindSeeG in der bis zum 31.12.2022 geltenden Fassung | § 45 Absatz 3 WindSeeG i. V. m. § 76 Absatz 2 VwVfG, § 57 Absatz 2 WindSeeG | 7 201 – 39 197
110 | Aufhebung eines Planfeststellungsbeschlusses oder einer Plangenehmigung nach dem WindSeeG in der bis zum 31.12.2022 geltenden Fassung | § 48 Absatz 5 Nummer 1 und 2, Absatz 3 Wind SeeG i. V. m. § 77 VwVfG § 57 Absatz 3 WindSeeG | 11 713 – 16 844
111 | Verlängerung oder Nichtverlängerung der Befristung eines Planfeststellungsbeschlusses oder einer Plangenehmigung für die Errichtung und den Betrieb von Windenergieanlagen auf See nach demWindSeeG in der bis zum 31.12.2022 geltenden Fassung | § 48 Absatz 7 WindSeeG | 36 593 – 79 166
112 | Freigabe der Errichtung von Windenergieanlagen auf See nach dem WindSeeG in der bis zum 31.12.2022 geltenden Fassung | § 48 Absatz 2 Satz 2 WindSeeG | 487 570 + (L x 4 300 x 25 x 0,035 x 0,002) Insgesamt höchstens 5 192 970
L =Wert aus dem Kapazitätszuweisungsbeschluss der BNetzA in Kilowatt (Zahl ohne Einheit auf ganze Kilowatt gerundet)
4 300 =Stunden Jahreslaufleistung25 =Jahre Gesamtlaufzeit0,035 =Cent pro Kilowattstunde Strompreis0,002 =davon 0,2 Prozent Äquivalenzaufschlag
113 | Freigabe für die Errichtung von Anlagen zur Übertragung von Strom aus Windenergieanlagen auf See (Offshore-Anbindungsleitungen) nach dem WindSeeG in der bis zum 31.12.2022 geltenden Fassung | § 48 Absatz 2 Satz 2 WindSeeG | 255 984 +(I x Z x 0,002) insgesamt höchstens 1 697 970
I =Investitionssumme des Netzanbindungssystems, sollte kein ausreichender Nachweis der Investtitionssumme erfolgen, kann das BSH diese schätzenZ =geltenderEigenkapitalzinssatz für eine Neuanlage  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WindSeeG § 57 Zweckbindung der Zahlungen: Text vorhanden, Beginn: Die Einnahmen aus den gebotenen Zahlungen nach § 53 Absatz 1 Satz 1 Nummer 1 werden anteilig für den Bereich des Bundesministeriums für Umwelt, Klimaschutz, Naturschutz und nukleare Sicherheit insbesondere für Maßnahmen des Meeresnaturschutzes, für den Bereich des Bundesministeriums für Landwirtschaft, Ernährung und He […] Einen nummerierten Absatz 3 führt die Quelle dort nicht; nummerierte Absätze: keine.
