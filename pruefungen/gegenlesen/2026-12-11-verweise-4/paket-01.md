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

### Fall 1: LAG § 347
Verweis, um den es geht: „§§ 338ff“

Text der Vorschrift:
Lastenausgleichsgesetz
§ 347 Entscheidung des Ausgleichsausschusses
Auf den Antrag auf Wohnraumhilfe entscheidet der Leiter des Ausgleichsamtes, ob der Antragsteller als bevorzugter Anwärter auf Wohnraum anerkannt wird, durch Bescheid. Der Geschädigte kann binnen eines Monats nach Bekanntgabe des Bescheids die Entscheidung des Ausgleichsausschusses anrufen. Gegen die Entscheidung des Ausgleichsausschusses ist Einspruch oder Beschwerde nicht zulässig. Sind nach allgemeinen gesetzlichen Vorschriften die Voraussetzungen für eine verwaltungsgerichtliche Klage gegeben, so gelten die §§ 338ff entsprechend.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
LAG: Eine Einheit „338ff“ ist nicht vorhanden. Benachbarte Einheiten: § 335, § 335a, § 335b, § 336, § 337, § 338, § 339, § 340, § 341.

### Fall 2: InsO § 13a
Verweis, um den es geht: „§ 1 Absatz 3a des Kreditwesengesetzes“

Text der Vorschrift:
Insolvenzordnung
§ 13a Antrag zur Begründung eines Gruppen-Gerichtsstands
(1) In einem Antrag nach § 3a Absatz 1 sind anzugeben:
1. Name, Sitz, Unternehmensgegenstand sowie Bilanzsumme, Umsatzerlöse und die durchschnittliche Zahl der Arbeitnehmer des letzten Geschäftsjahres der anderen gruppenangehörigen Unternehmen, die nicht lediglich von untergeordneter Bedeutung für die Unternehmensgruppe sind; für die übrigen gruppenangehörigen Unternehmen sollen entsprechende Angaben gemacht werden,
2. aus welchen Gründen eine Verfahrenskonzentration am angerufenen Insolvenzgericht im gemeinsamen Interesse der Gläubiger liegt,
3. ob eine Fortführung oder Sanierung der Unternehmensgruppe oder eines Teils davon angestrebt wird,
4. welche gruppenangehörigen Unternehmen Institute im Sinne des § 1 Absatz 1b des Kreditwesengesetzes, Finanzholding-Gesellschaften im Sinne des § 1 Absatz 3a des Kreditwesengesetzes, Kapitalverwaltungsgesellschaften im Sinne des § 17 Absatz 1 des Kapitalanlagegesetzbuches, Zahlungsdienstleister im Sinne des § 1 Absatz 1 des Zahlungsdiensteaufsichtsgesetzes oder Versicherungsunternehmen im Sinne des § 7 Nummer 33 des Versicherungsaufsichtsgesetzes sind, und
5. die gruppenangehörigen Schuldner, über deren Vermögen die Eröffnung eines Insolvenzverfahrens beantragt oder ein Verfahren eröffnet wurde, einschließlich des zuständigen Insolvenzgerichts und des Aktenzeichens.
(2) Dem Antrag nach § 3a Absatz 1 ist der letzte konsolidierte Abschluss der Unternehmensgruppe beizufügen. Liegt ein solcher nicht vor, sind die letzten Jahresabschlüsse der gruppenangehörigen Unternehmen beizufügen, die nicht lediglich von untergeordneter Bedeutung für die Unternehmensgruppe sind. Die Jahresabschlüsse der übrigen gruppenangehörigen Unternehmen sollen beigefügt werden.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
KredWG § 1 Begriffsbestimmungen; Verordnungsermächtigung: Text vorhanden, Beginn: (1) Kreditinstitute sind Unternehmen, die Bankgeschäfte gewerbsmäßig oder in einem Umfang betreiben, der einen in kaufmännischer Weise eingerichteten Geschäftsbetrieb erfordert. Bankgeschäfte sind
1. die Annahme fremder Gelder als Einlagen oder anderer unbedingt rückzahlbarer Gelder des Publikums, sofern der Rückzahlun […] Absatz 3a: (3a) (weggefallen)

### Fall 3: BTGO 2025 § 16
Verweis, um den es geht: „§ 17“

Text der Vorschrift:
Geschäftsordnung des Deutschen Bundestages
§ 16 Akteneinsicht und -abgabe
(1) Die Mitglieder des Bundestages sind berechtigt, alle Akten einzusehen, die sich in der Verwahrung des Bundestages oder eines Ausschusses befinden; die Arbeiten des Bundestages oder seiner Ausschüsse, ihrer Vorsitzenden oder Berichterstatter dürfen dadurch nicht behindert werden. Die Einsichtnahme in persönliche Akten und Abrechnungen, die beim Bundestag über seine Mitglieder geführt werden, ist nur dem betreffenden Mitglied des Bundestages möglich. Wünschen andere Mitglieder des Bundestages etwa als Berichterstatter oder Ausschussvorsitzende oder Persönlichkeiten außerhalb des Hauses Einsicht in diese Akten, dann kann dies nur mit Genehmigung des Präsidenten und des betreffenden Mitgliedes des Bundestages geschehen. Akten des Bundestages, die ein Mitglied des Bundestages persönlich betreffen, kann es jederzeit einsehen.
(2) Zum Gebrauch außerhalb der Liegenschaften des Deutschen Bundestages werden Akten nur an die Vorsitzenden oder Berichterstatter der Ausschüsse für ihre Arbeiten abgegeben. Ausnahmen kann der Präsident genehmigen.
(3) Für Verschlusssachen gelten die Bestimmungen der Geheimschutzordnung des Deutschen Bundestages (§ 17).

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BTGO2025Anl 1: Eine Einheit „17“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 4: RBBek 2016 (XXXX)
Verweis, um den es geht: „§ 20 Absatz 5 Satz 3 des Zweiten Buches Sozialgesetzbuch“

Text der Vorschrift:
Bekanntmachung über die Höhe der Regelbedarfe nach § 20 Absatz 5 des Zweiten Buches Sozialgesetzbuch für die Zeit ab 1. Januar 2016
(XXXX) 
Nach § 20 Absatz 5 Satz 3 des Zweiten Buches Sozialgesetzbuch – Grundsicherung für Arbeitsuchende – in der Fassung der Bekanntmachung vom 13. Mai 2011 (BGBl. I S. 850, 2094) wird hiermit Folgendes bekannt gemacht:
Als Regelbedarfe nach § 20 Absatz 2 bis 4 des Zweiten Buches Sozialgesetzbuch (SGB II) sowie nach § 23 Nummer 1 SGB II werden für die Zeit ab 1. Januar 2016 anerkannt:
1. für eine Person, die alleinstehend oder alleinerziehend ist oder deren Partnerin oder Partner minderjährig ist, monatlich 404 Euro (§ 20 Absatz 2 Satz 1 SGB II);
2. für sonstige erwerbsfähige Angehörige der Bedarfsgemeinschaft, sofern sie das 18. Lebensjahr noch nicht vollendet haben, monatlich 306 Euro (§ 20 Absatz 2 Satz 2 Nummer 1 SGB II);
3. für sonstige erwerbsfähige Angehörige der Bedarfsgemeinschaft, sofern sie das 18. Lebensjahr vollendet haben, sowie für Personen, die das 25. Lebensjahr noch nicht vollendet haben und ohne Zusicherung des zuständigen kommunalen Trägers nach § 22 Absatz 5 SGB II umziehen, bis zur Vollendung des 25. Lebensjahres, monatlich 324 Euro (§ 20 Absatz 2 Satz 2 Nummer 2 SGB II und § 20 Absatz 3 SGB II);
4. für zwei Partner der Bedarfsgemeinschaft, die das 18. Lebensjahr vollendet haben, für jede dieser Personen ein Betrag in Höhe von monatlich 364 Euro (§ 20 Absatz 4 SGB II);
5. für eine Person bis zur Vollendung des sechsten Lebensjahres monatlich 237 Euro (§ 23 Nummer 1 erste Alternative SGB II);
6. für eine Person vom Beginn des siebten bis zur Vollendung des 14. Lebensjahres monatlich 270 Euro (§ 23 Nummer 1 zweite Alternative SGB II);
7. für Leistungsberechtigte im 15. Lebensjahr monatlich 306 Euro (§ 23 Nummer 1 dritte Alternative SGB II).

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 2 § 20 Regelbedarf zur Sicherung des Lebensunterhalts: Text vorhanden, Beginn: (1) Der Regelbedarf zur Sicherung des Lebensunterhalts umfasst insbesondere Ernährung, Kleidung, Körperpflege, Hausrat, Haushaltsenergie ohne die auf die Heizung und Erzeugung von Warmwasser entfallenden Anteile sowie persönliche Bedürfnisse des täglichen Lebens. Zu den persönlichen Bedürfnissen des täglichen Lebens ge […] Absatz 5: (5) (weggefallen)

### Fall 5: WeinG 1994 § 57
Verweis, um den es geht: „§ 3 Abs. 3 und 4, § 4 Abs. 2, die §§ 5 bis 7, § 9 Abs. 5, § 10 Abs. 2 Satz 2, Abs. 3, 4 Satz 2 und 3, Abs. 7, 8 Satz 1, Abs. 11, 13 und 14, § 11 Abs. 2 und 5, § 14 Abs. 1, 2 und 4, § 15 Abs. 1 bis 3 und 5, § 17, § 20 Abs. 1 bis 5 und 7, § 22 Abs. 2 Nr. 2 bis 6 erster Halbsatz, § 23 Abs. 2 und 3, § 24 Abs. 2 und 3, § 27 Abs. 2 Nr. 2 bis 5, § 30 Abs. 1 bis 3 Satz 1 Nr. 8, Abs. 5 bis 7, § 31 Abs. 1 bis 4, § 32 Abs. 2 Nr. 2, § 33, § 34, § 51 Abs. 2, § 52 Abs. 2 bis 5, § 54, § 55, § 62 Abs. 1, § 67 Abs. 1“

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
WeinG 1994 § 11 Destillation: Text vorhanden, Beginn: (1) Übersteigt in einem Weinbaubetrieb die Erntemenge den Gesamthektarertrag im Sinne des § 9 Abs. 1 Satz 1 oder 2 um mehr als 20 vom Hundert, so darf die Menge, die diesen Wert überschreitet nur zur Weinbereitung im eigenen Betrieb verwendet werden und ist bis zum 15. Dezember des auf die Ernte folgenden Jahres zu des […] Einen nummerierten Absatz 5 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4.

### Fall 6: PKDBSa § 16
Verweis, um den es geht: „§ 16 Abs. 1a, 1,25“

Text der Vorschrift:
Satzung der Pensionskasse Deutscher Eisenbahnen und Straßenbahnen VVaG Köln (Anlage zur Verordnung über die Feststellung der Satzung der Pensionskasse Deutscher Eisenbahnen und Straßenbahnen VVaG)
§ 16 Höhe der Versichertenrente
(1) Die Monatsrente beträgt, vorbehaltlich eines Rentenabschlags nach § 16 Abs. 1a, 1,25 v. H. der Summe der bis zum 31. Dezember 1999 für den Arbeitnehmer insgesamt entrichteten Beiträge und 1,13 v. H. der Summe der ab dem 1. Januar 2000 für den Arbeitnehmer insgesamt entrichteten Beiträge; zugeflossene Altersvorsorgezulagen (§§ 79 ff. EStG) stehen Beiträgen gleich, soweit sie nicht zurückgefordert werden. Im Falle einer Rente wegen teilweiser Erwerbsminderung (§§ 43, 240 SGB VI) beträgt die Höhe der Rente 50 v. H. der sich nach Satz 1 ergebenden Rente.
(1a) Wird in den gesetzlich (SGB VI) zugelassenen Fällen von dem Recht zur vorzeitigen Inanspruchnahme von Altersrente Gebrauch gemacht, so wird der für die Versichertengemeinschaft hierdurch entstehende Nachteil dadurch ausgeglichen, dass für jeden Kalendermonat, für den der Arbeitnehmer die Rente vorzeitig in Anspruch nimmt, ein dauerhafter versicherungsmathematischer Abschlag von dem Teil der Rente erfolgt, der auf Beiträgen beruht, die für die Zeit nach dem 31. Dezember 1999 entrichtet wurden; dies gilt auch in den Fällen der stufenweisen Anhebung der Altersgrenzen. Die Höhe des versicherungsmathematischen Abschlags beträgt 0,15 v. H. je Monat der vorzeitigen Inanspruchnahme der Altersrente vor Vollendung des 65. Lebensjahres bzw. der Inanspruchnahme der Erwerbsminderungsrente vor Vollendung des 63. Lebensjahres. In den Fällen der vorzeitigen Inanspruchnahme von Altersrente für Schwerbehinderte beträgt der Rentenabschlag jedoch höchstens 4,5 v. H. (= 0,15 v. H. pro Monat x 30 Monate); ist die Schwerbehinderung durch einen Arbeitsunfall (§ 8 SGB VII) verursacht, entfällt der Rentenabschlag vollständig. In den Fällen der Inanspruchnahme einer Rente wegen Erwerbsminderung vor Vollendung des 63. Lebensjahres beträgt der Rentenabschlag ebenfalls höchstens 4,5 v. H. (= 0,15 v. H. pro Monat x 30 Monate); ist die Erwerbsminderung durch einen Arbeitsunfall (§ 8 SGB VII) verursacht, entfällt der Rentenabschlag vollständig. *)
(2) Tritt der Versicherungsfall ein, bevor der Arbeitnehmer das 45. Lebensjahr vollendet hat, beträgt die Monatsrente mindestens 10 v. H. des während der Versicherungsdauer durchschnittlich versicherten Einkommens, sofern nicht für den Arbeitnehmer nur ermäßigte Beiträge entrichtet worden sind.
(3) Sind für den Arbeitnehmer freiwillige Beitragszuschläge entrichtet worden, so werden für sie jährliche Steigerungsbeträge gemäß § 36 Abs. 2 gewährt.
(4) Für Arbeitnehmer, die vor dem 1. Juli 1967 aufgenommen worden sind und die Wartezeit vollendet haben, bleibt die bis zu diesem Zeitpunkt nach  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
PKDBSa § 16 Höhe der Versichertenrente: Text vorhanden, Beginn: (1) Die Monatsrente beträgt, vorbehaltlich eines Rentenabschlags nach § 16 Abs. 1a, 1,25 v. H. der Summe der bis zum 31. Dezember 1999 für den Arbeitnehmer insgesamt entrichteten Beiträge und 1,13 v. H. der Summe der ab dem 1. Januar 2000 für den Arbeitnehmer insgesamt entrichteten Beiträge; zugeflossene Altersvorsorge […] Einen nummerierten Absatz 25 führt die Quelle dort nicht; nummerierte Absätze: 1, 1a, 2, 3, 4, 5, 6, 7, 8.

### Fall 7: HRG § 50
Verweis, um den es geht: „§§ 44a und 44b“

Text der Vorschrift:
Hochschulrahmengesetz
§ 50 Dienstrechtliche Sonderregelungen
(1) Die Vorschriften des Beamtenrechtsrahmengesetzes über die Laufbahnen und den einstweiligen Ruhestand sind auf Hochschullehrerinnen und Hochschullehrer nicht anzuwenden. Die Vorschriften über die Probezeit gelten nur im Falle des § 46 zweiter Halbsatz. Die Vorschriften des Beamtenrechtsrahmengesetzes über die Arbeitszeit mit Ausnahme der §§ 44a und 44b sind auf Hochschullehrerinnen und Hochschullehrer nicht anzuwenden; erfordert jedoch der Aufgabenbereich einer Hochschuleinrichtung eine regelmäßige oder planmäßige Anwesenheit, können für bestimmte Beamtengruppen diese Vorschriften für anwendbar erklärt werden; die Vorschriften über den Verlust der Bezüge wegen nicht genehmigten schuldhaften Fernbleibens vom Dienst sind anzuwenden.
(2) Beamtete Hochschullehrerinnen und Hochschullehrer können nur mit ihrer Zustimmung abgeordnet oder versetzt werden. Abordnung und Versetzung in ein gleichwertiges Amt an einer anderen Hochschule sind auch ohne Zustimmung der Hochschullehrerin oder des Hochschullehrers zulässig, wenn die Hochschule oder die Hochschuleinrichtung, an der sie oder er tätig ist, aufgelöst oder mit einer anderen Hochschule zusammengeschlossen wird, oder wenn die Studien- oder Fachrichtung, in der sie oder er tätig ist, ganz oder teilweise aufgegeben oder an eine andere Hochschule verlegt wird; in diesen Fällen beschränkt sich eine Mitwirkung der aufnehmenden Hochschule oder Hochschuleinrichtung bei der Einstellung auf eine Anhörung.
(3) Soweit Hochschullehrerinnen und Hochschullehrer oder wissenschaftliche und künstlerische Mitarbeiterinnen und Mitarbeiter Beamtinnen oder Beamte auf Zeit sind, ist das Dienstverhältnis, sofern dienstliche Gründe nicht entgegenstehen, auf Antrag der Beamtin oder des Beamten nach näherer Maßgabe des Landesrechts zu verlängern, insbesondere im Falle eines mutterschutzrechtlichen Beschäftigungsverbots, bei Inanspruchnahme von Elternzeit sowie bei Beurlaubung oder Herabsetzung der Arbeitszeit wegen Betreuung oder Pflege eines Kindes unter 18 Jahren oder eines pflegebedürftigen sonstigen Angehörigen.
(4) Soweit für Hochschullehrerinnen und Hochschullehrer ein befristetes Angestelltenverhältnis begründet worden ist, gilt Absatz 3 entsprechend.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
HRG: Eine Einheit „44b“ ist nicht vorhanden. Benachbarte Einheiten: § 41, § 42, § 43, § 44, § 45, § 46, § 47.

### Fall 8: AO 1977 § 89a
Verweis, um den es geht: „Absatzes 1 sowie 15“

Text der Vorschrift:
Abgabenordnung
§ 89a Vorabverständigungsverfahren
[…]  auf Antrag verlängert werden. Die Vorabverständigungsvereinbarung kann auf Antrag auf Veranlagungszeiträume, die dem Geltungszeitraum der Vereinbarung vorangehen, angewendet werden; die Fristen für Verständigungsverfahren des jeweils maßgebenden Abkommens zur Vermeidung der Doppelbesteuerung sind zu beachten. Die Sätze 1 und 2 setzen das Einvernehmen mit der zuständigen obersten Landesfinanzbehörde oder mit der von dieser beauftragten Behörde und der zuständigen Behörde des anderen Vertragsstaates voraus.
(7) Die nach Absatz 1 Satz 1 zuständige Behörde erhebt für die Bearbeitung eines Antrags nach Absatz 1 oder Absatz 6 Satz 1 Gebühren, die vor Einleitung des Vorabverständigungsverfahrens oder der Bearbeitung eines Verlängerungsantrags festzusetzen sind. Die Einleitung des Vorabverständigungsverfahrens oder die Bearbeitung eines Verlängerungsantrags erfolgt durch die Versendung des ersten Schriftsatzes an den anderen Vertragsstaat. Die Gebühr ist vom Antragsteller innerhalb eines Monats nach Bekanntgabe ihrer Festsetzung zu entrichten. Das Vorabverständigungsverfahren oder die Bearbeitung eines Verlängerungsantrags wird erst eingeleitet, wenn die Gebührenfestsetzung unanfechtbar geworden und die Gebühr entrichtet ist. Die Gebühr beträgt 30 000 Euro für jeden Antrag im Sinne des Absatzes 1 sowie 15 000 Euro für jeden Verlängerungsantrag nach Absatz 6 Satz 1. Sofern es sich bei dem Antrag nicht um einen Verrechnungspreisfall handelt, beträgt die Gebühr für jeden Antrag ein Viertel der Gebühren nach Satz 5; Verrechnungspreisfälle sind Fälle, die die grenzüberschreitende Gewinnabgrenzung zwischen nahestehenden Personen und die Gewinnzuordnung zu Betriebsstätten betreffen. Bezieht sich der Antrag auf einen Sachverhalt, für dessen steuerliche Beurteilung im Zeitpunkt der Antragstellung bereits eine koordinierte bilaterale oder multilaterale steuerliche Außenprüfung durchgeführt wurde, die zu einem übereinstimmend festgestellten Sachverhalt und zu einer übereinstimmenden steuerlichen Würdigung geführt hat, wird die Gebühr um 75 Prozent reduziert. Sofern die Summe der von dem Vorabverständigungsverfahren erfassten Geschäftsvorfälle eines Verrechnungspreisfalls die Beträge des § 6 Absatz 2 Satz 1 der Gewinnabgrenzungsaufzeichnungs-Verordnung vom 12. Juli 2017 (BGBl. I S. 2367) voraussichtlich nicht überschreitet, beträgt die Gebühr 10 000 Euro für jeden Antrag im Sinne des Absatzes 1 und 7 500 Euro für jeden Antrag nach Absatz 6 Satz 1. In den Fällen des Absatzes 1 Satz 4 und 7 liegt ein Antrag vor, für den nur eine Gebühr festzusetzen und zu entrichten ist. In  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
AO 1977 § 89a Vorabverständigungsverfahren: Text vorhanden, Beginn: (1) Bei Anwendbarkeit eines Abkommens zur Vermeidung der Doppelbesteuerung, welches ein Verständigungsverfahren zur Vermeidung der Doppelbesteuerung zwischen der Bundesrepublik Deutschland und einem anderen Staat oder Hoheitsgebiet (Vertragsstaat) vorsieht, kann die zuständige Behörde nach § 5 Absatz 1 Satz 1 Nummer 5  […] Einen nummerierten Absatz 15 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4, 5, 6, 7, 8.
