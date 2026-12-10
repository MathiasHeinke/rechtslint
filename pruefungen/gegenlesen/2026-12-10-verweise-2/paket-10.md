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

### Fall 73: HRG § 74
Verweis, um den es geht: „§ 72 Abs. 1 Satz 9“

Text der Vorschrift:
Hochschulrahmengesetz
§ 74 Bisherige Dienstverhältnisse und Berufungsvereinbarungen
(1) Die bei Inkrafttreten des jeweiligen nach § 72 Abs. 1 Satz 9 zu erlassenden Landesgesetzes vorhandenen wissenschaftlichen und künstlerischen Assistentinnen und Assistenten, Oberassistentinnen und Oberassistenten, Oberingenieurinnen und Oberingenieure sowie Hochschuldozentinnen und Hochschuldozenten verbleiben in ihren bisherigen Dienstverhältnissen. Ihre mitgliedschaftsrechtliche Stellung bleibt unverändert.
(2) Soweit Berufungsvereinbarungen über die personelle und sächliche Ausstattung der Professuren von Änderungen des 2. Abschnitts des 3. Kapitels betroffen sind, sind sie unter angemessener Berücksichtigung der beiderseitigen Interessen der neuen Rechtslage anzupassen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
HRG § 72 Anpassungsfristen: Text vorhanden, Beginn: Innerhalb von drei Jahren nach Inkrafttreten dieses Gesetzes in der Fassung vom 26. Januar 1976 (BGBl. I S. 185) sind den Vorschriften der Kapitel 1 bis 5 entsprechende Landesgesetze zu erlassen. Innerhalb von zwei Jahren nach Inkrafttreten des Dritten Gesetzes zur Änderung des Hochschulrahmengesetzes vom 14. November  […] Einen nummerierten Absatz 1 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 74: SGB 5 § 343
Verweis, um den es geht: „§ 342 Absatz 2a, 2b und 2c“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 343 Informationspflichten der Krankenkassen
[…] he Datenverarbeitung durch die Krankenkassen und die Anbieter der elektronischen Patientenakte gemäß § 344 Absatz 1 und die Löschung der elektronischen Patientenakte nach § 344 Absatz 6,
9. das Recht gemäß § 337 auf selbstständige Speicherung, Löschung und Beschränkung des Zugriffs beziehungsweise auf Aufhebung einer Beschränkung des Zugriffs auf Daten in der elektronischen Patientenakte sowie Informationen über die Verarbeitung dieser Daten durch die Krankenkassen und Anbieter der elektronischen Patientenakte in der elektronischen Patientenakte einschließlich des Hinweises, dass die Krankenkassen keinen Zugriff auf die in der elektronischen Patientenakte gespeicherten Daten haben,
10. die Übermittlung von bei der Krankenkasse gespeicherten Daten in die elektronische Patientenakte nach § 350 Absatz 1 sowie über die Verarbeitung dieser Daten durch die Krankenkassen und Anbieter der elektronischen Patientenakte in der elektronischen Patientenakte, die Möglichkeit des Widerspruchs gegen diese Übermittlung sowie die Möglichkeit des Widerrufs des Widerspruchs,
11. die Möglichkeit, den Zugriff von Zugriffsberechtigten nach § 352 Satz 1 Nummer 16 bis 18, auch in Verbindung mit Satz 2, auf Daten in der elektronischen Patientenakte insgesamt oder alternativ lediglich auf Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, zu erteilen sowie über das Erfordernis der vorherigen Einwilligung in die damit verbundene Datenverarbeitung gemäß § 339 Absatz 1a,
12. die Übermittlung von Daten nach den §§ 346 bis 349 in die elektronische Patientenakte,
13. die Möglichkeit des Widerspruchs gegen die Übermittlung von Daten in die elektronische Patientenakte nach § 346 Absatz 2, § 347 Absatz 1 und 2, § 348 Absatz 1 und 3 und § 349 Absatz 2, insbesondere die Möglichkeit des Widerspruchs gegen die Übermittlung von Daten, deren Bekanntwerden Anlass zu Diskriminierung oder Stigmatisierung des Versicherten geben kann, insbesondere zu sexuell übertragbaren Infektionen, psychischen Erkrankungen und Schwangerschaftsabbrüchen, sowie die Möglichkeit des Widerrufs des Widerspruchs,
14. die Möglichkeit, die Übermittlung und Speicherung von Daten nach § 347 Absatz 4, § 348 Absatz 4 und § 349 Absatz 3 und 4 zu verlangen, sowie über das Erfordernis der vorherigen Einwilligung in die Übermittlung und Speicherung von Ergebnissen genetischer Untersuchungen oder Analysen im Sinne des Gendiagnostikgesetzes in die elektronische Patientenakte gemäß § 347 Absatz 1 Satz 3, auch in Verbindung mit § 347 Absatz 3 Satz 5, § 348 Abs […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5 § 342 Angebot und Nutzung der elektronischen Patientenakte: Text vorhanden, Beginn: (1) Die Krankenkassen sind bis zum 14. Januar 2025 verpflichtet, jedem Versicherten auf Antrag und mit seiner Einwilligung eine nach § 325 Absatz 1 von der Gesellschaft für Telematik zugelassene elektronische Patientenakte zur Verfügung zu stellen, die den Anforderungen gemäß Absatz 2 Nummer 1 Buchstabe a bis f und n b […] Absatz 2c: (2c) Sobald die Festlegungen nach § 355 zu den Informationsobjekten nach § 341 Absatz 2 Nummer 2 bis 5 vorliegen und in der vertragsärztlichen Versorgung, in der vertragszahnärztlichen Versorgung sowie in zugelassenen Krankenhäusern in den informationstechnisc

### Fall 75: SGB 5 § 343
Verweis, um den es geht: „§ 342 Absatz 2a, 2b und 2c“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 343 Informationspflichten der Krankenkassen
[…] he Datenverarbeitung durch die Krankenkassen und die Anbieter der elektronischen Patientenakte gemäß § 344 Absatz 1 und die Löschung der elektronischen Patientenakte nach § 344 Absatz 6,
9. das Recht gemäß § 337 auf selbstständige Speicherung, Löschung und Beschränkung des Zugriffs beziehungsweise auf Aufhebung einer Beschränkung des Zugriffs auf Daten in der elektronischen Patientenakte sowie Informationen über die Verarbeitung dieser Daten durch die Krankenkassen und Anbieter der elektronischen Patientenakte in der elektronischen Patientenakte einschließlich des Hinweises, dass die Krankenkassen keinen Zugriff auf die in der elektronischen Patientenakte gespeicherten Daten haben,
10. die Übermittlung von bei der Krankenkasse gespeicherten Daten in die elektronische Patientenakte nach § 350 Absatz 1 sowie über die Verarbeitung dieser Daten durch die Krankenkassen und Anbieter der elektronischen Patientenakte in der elektronischen Patientenakte, die Möglichkeit des Widerspruchs gegen diese Übermittlung sowie die Möglichkeit des Widerrufs des Widerspruchs,
11. die Möglichkeit, den Zugriff von Zugriffsberechtigten nach § 352 Satz 1 Nummer 16 bis 18, auch in Verbindung mit Satz 2, auf Daten in der elektronischen Patientenakte insgesamt oder alternativ lediglich auf Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, zu erteilen sowie über das Erfordernis der vorherigen Einwilligung in die damit verbundene Datenverarbeitung gemäß § 339 Absatz 1a,
12. die Übermittlung von Daten nach den §§ 346 bis 349 in die elektronische Patientenakte,
13. die Möglichkeit des Widerspruchs gegen die Übermittlung von Daten in die elektronische Patientenakte nach § 346 Absatz 2, § 347 Absatz 1 und 2, § 348 Absatz 1 und 3 und § 349 Absatz 2, insbesondere die Möglichkeit des Widerspruchs gegen die Übermittlung von Daten, deren Bekanntwerden Anlass zu Diskriminierung oder Stigmatisierung des Versicherten geben kann, insbesondere zu sexuell übertragbaren Infektionen, psychischen Erkrankungen und Schwangerschaftsabbrüchen, sowie die Möglichkeit des Widerrufs des Widerspruchs,
14. die Möglichkeit, die Übermittlung und Speicherung von Daten nach § 347 Absatz 4, § 348 Absatz 4 und § 349 Absatz 3 und 4 zu verlangen, sowie über das Erfordernis der vorherigen Einwilligung in die Übermittlung und Speicherung von Ergebnissen genetischer Untersuchungen oder Analysen im Sinne des Gendiagnostikgesetzes in die elektronische Patientenakte gemäß § 347 Absatz 1 Satz 3, auch in Verbindung mit § 347 Absatz 3 Satz 5, § 348 Abs […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5 § 342 Angebot und Nutzung der elektronischen Patientenakte: Text vorhanden, Beginn: (1) Die Krankenkassen sind bis zum 14. Januar 2025 verpflichtet, jedem Versicherten auf Antrag und mit seiner Einwilligung eine nach § 325 Absatz 1 von der Gesellschaft für Telematik zugelassene elektronische Patientenakte zur Verfügung zu stellen, die den Anforderungen gemäß Absatz 2 Nummer 1 Buchstabe a bis f und n b […] Absatz 2b: (2b) Das Bundesministerium für Gesundheit wird ermächtigt, durch Rechtsverordnung mit Zustimmung des Bundesrates das Nähere zu Umfang und Nutzung der Anwendungsfälle der elektronischen Patientenakte, die Fristen für die Umsetzung der Vorgaben in Absatz 2a Numm

### Fall 76: EnSiG 1975 § 29
Verweis, um den es geht: „§§ 29 bis 31 des Stabilisierungsfondsgesetzes“

Text der Vorschrift:
Energiesicherungsgesetz
§ 29 Erleichterungen zur Durchführung von Stabilisierungsmaßnahmen
[…] sellschafts-, Vereins-, Genossenschafts- und Wohnungseigentumsrecht zur Bekämpfung der Auswirkungen der COVID-19-Pandemie genannten Zeitpunkt hinaus anzuwenden.
(5) Bei der Anwendung der in Absatz 2 bezeichneten Vorschriften tritt im Übrigen jeweils an die Stelle
1. des Fonds, des Wirtschaftsstabilisierungsfonds und des Finanzmarktstabilisierungsfonds der Bund,
2. des Unternehmens der Realwirtschaft das Unternehmen im Sinne des § 29 Absatz 1 des Energiesicherungsgesetzes,
3. des Wortes „Rekapitalisierung” das Wort „Stabilisierung”,
4. des Wortes „Rekapitalisierungsmaßnahme” oder des Wortes „Rekapitalisierungsmaßnahmen” das Wort „Stabilisierungsmaßnahme” oder das Wort „Stabilisierungsmaßnahmen” und
5. der Wörter „§ 7 oder § 22 des Stabilisierungsfondsgesetzes” die Wörter „§ 29 des Energiesicherungsgesetzes”.
(6) Der Bund ist befugt, sich bei der Wahrnehmung seiner Aufgaben nach den Absätzen 2 bis 5 der Kreditanstalt für Wiederaufbau oder juristischen Personen des Privatrechts, deren Anteile ausschließlich vom Bund unmittelbar oder mittelbar gehalten werden, zu bedienen. In diesem Fall tritt die Kreditanstalt für Wiederaufbau oder die juristische Person des Privatrechts im Sinne des Satzes 1 an die Stelle des Bundes in den in den Absätzen 2 bis 5 bezeichneten Vorschriften.
(7) Die §§ 29 bis 31 des Stabilisierungsfondsgesetzes gelten entsprechend.
(8) Die Absätze 1 bis 6 sind mit Ablauf des 31. Dezember 2027 nicht mehr anzuwenden. […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
FMStFG: Eine Einheit „31“ ist nicht vorhanden. Benachbarte Einheiten: § 28, § 29, § 30.

### Fall 77: RheinSchPersV § 9.05
Verweis, um den es geht: „§ 2.19 der Binnenschiffsuntersuchungsordnung“

Text der Vorschrift:
Schiffspersonalverordnung-Rhein
§ 9.05 Sachkundebescheinigung für die Nutzung von Flüssigerdgas (LNG) als Brennstoff
Besatzungsmitglieder von Fahrzeugen, die vor dem 1. Juli 2016 mit der Nutzung von Flüssigerdgas (LNG) als Brennstoff begonnen haben, erhalten von den zuständigen Behörden eine Bescheinigung gemäß § 4a.02, wenn sie aufgrund einer Empfehlung der ZKR nach Anhang II § 2.19 der Binnenschiffsuntersuchungsordnung geschult wurden und mindestens 90 Tage Fahrzeit auf derartigen Schiffen nachweisen können.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BinSchUO 2018: Eine Einheit „2-19“ ist nicht vorhanden. Benachbarte Einheiten: § 1, § 2, § 3, § 4, § 5.

### Fall 78: RAG 3 § 3
Verweis, um den es geht: „§ 1282 Abs. 2 der Reichsversicherungsordnung und § 59 Abs. 2 des Angestelltenversicherungsgesetzes“

Text der Vorschrift:
Drittes Rentenanpassungsgesetz
§ 3 
(1) Bei Renten aus der Rentenversicherung der Arbeiter und der Rentenversicherung der Angestellten, die auf Versicherungsfällen der Jahre 1957, 1958 und 1959 beruhen und nach § 1253ff. der Reichsversicherungsordnung oder § 30ff. des Angestelltenversicherungsgesetzes berechnet worden sind, sowie bei Renten aus der knappschaftlichen Rentenversicherung und Renten aus der Rentenversicherung der Arbeiter und der Rentenversicherung der Angestellten mit einem Leistungsteil aus der knappschaftlichen Rentenversicherung darf der nach § 1 Abs. 1 erster Halbsatz errechnete Betrag den Betrag nicht überschreiten, der sich ergeben würde, wenn die Rente ohne Änderung der übrigen Berechnungsfaktoren unter Zugrundelegung der allgemeinen Bemessungsgrundlage für das Jahr 1960 und der Beitragsbemessungsgrenze für dieses Jahr berechnet werden würde. Auf die übrigen Renten aus der Rentenversicherung der Arbeiter und der Rentenversicherung der Angestellten findet Artikel 2 § 34 des Arbeiterrentenversicherungs-Neuregelungsgesetzes oder Artikel 2 § 33 des Angestelltenversicherungs-Neuregelungsgesetzes Anwendung. Die in diesen Vorschriften angegebenen Werte werden durch folgende Werte ersetzt:
"Bei einer Versicherungsdauer von ... Jahren | Versichertenrente DM/Monat | Witwen- und Witwer-Rente DM/Monat
50 | 637,50 | 382,50
49 | 624,80 | 374,90
48 | 612,00 | 367,20
47 | 599,30 | 359,60
46 | 586,50 | 351,90
45 | 573,80 | 344,30
44 | 561,00 | 336,60
43 | 548,30 | 329,00
42 | 535,50 | 321,30
41 | 522,80 | 313,70
40 u. weniger | 510,00 | 306,00".
(2) § 1282 Abs. 2 der Reichsversicherungsordnung und § 59 Abs. 2 des Angestelltenversicherungsgesetzes gelten; im übrigen gilt in den Fällen, in denen § 1282 Abs. 2 der Reichsversicherungsordnung und § 59 Abs. 2 des Angestelltenversicherungsgesetzes anzuwenden sind, Absatz 1 sinngemäß.
(3) Absatz 1 Satz 1 gilt nicht für Renten aus der knappschaftlichen Rentenversicherung, die nach Artikel 2 § 11 oder Artikel 2 § 25 des Knappschaftsrentenversicherungs-Neuregelungsgesetzes berechnet worden sind.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RVO: Eine Einheit „1282“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 79: RAG 3 § 3
Verweis, um den es geht: „§ 1282 Abs. 2 der Reichsversicherungsordnung und § 59 Abs. 2 des Angestelltenversicherungsgesetzes“

Text der Vorschrift:
Drittes Rentenanpassungsgesetz
§ 3 
(1) Bei Renten aus der Rentenversicherung der Arbeiter und der Rentenversicherung der Angestellten, die auf Versicherungsfällen der Jahre 1957, 1958 und 1959 beruhen und nach § 1253ff. der Reichsversicherungsordnung oder § 30ff. des Angestelltenversicherungsgesetzes berechnet worden sind, sowie bei Renten aus der knappschaftlichen Rentenversicherung und Renten aus der Rentenversicherung der Arbeiter und der Rentenversicherung der Angestellten mit einem Leistungsteil aus der knappschaftlichen Rentenversicherung darf der nach § 1 Abs. 1 erster Halbsatz errechnete Betrag den Betrag nicht überschreiten, der sich ergeben würde, wenn die Rente ohne Änderung der übrigen Berechnungsfaktoren unter Zugrundelegung der allgemeinen Bemessungsgrundlage für das Jahr 1960 und der Beitragsbemessungsgrenze für dieses Jahr berechnet werden würde. Auf die übrigen Renten aus der Rentenversicherung der Arbeiter und der Rentenversicherung der Angestellten findet Artikel 2 § 34 des Arbeiterrentenversicherungs-Neuregelungsgesetzes oder Artikel 2 § 33 des Angestelltenversicherungs-Neuregelungsgesetzes Anwendung. Die in diesen Vorschriften angegebenen Werte werden durch folgende Werte ersetzt:
"Bei einer Versicherungsdauer von ... Jahren | Versichertenrente DM/Monat | Witwen- und Witwer-Rente DM/Monat
50 | 637,50 | 382,50
49 | 624,80 | 374,90
48 | 612,00 | 367,20
47 | 599,30 | 359,60
46 | 586,50 | 351,90
45 | 573,80 | 344,30
44 | 561,00 | 336,60
43 | 548,30 | 329,00
42 | 535,50 | 321,30
41 | 522,80 | 313,70
40 u. weniger | 510,00 | 306,00".
(2) § 1282 Abs. 2 der Reichsversicherungsordnung und § 59 Abs. 2 des Angestelltenversicherungsgesetzes gelten; im übrigen gilt in den Fällen, in denen § 1282 Abs. 2 der Reichsversicherungsordnung und § 59 Abs. 2 des Angestelltenversicherungsgesetzes anzuwenden sind, Absatz 1 sinngemäß.
(3) Absatz 1 Satz 1 gilt nicht für Renten aus der knappschaftlichen Rentenversicherung, die nach Artikel 2 § 11 oder Artikel 2 § 25 des Knappschaftsrentenversicherungs-Neuregelungsgesetzes berechnet worden sind.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RVO: Eine Einheit „1282“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 80: EBeV 2030 Anlage 1
Verweis, um den es geht: „§ 23 des Energiesteuergesetzes“

Text der Vorschrift:
Emissionsberichterstattungsverordnung 2030
Anlage 1 (zu § 3 Absatz 1 und 4) Mindestinhalt des Überwachungsplans und des vereinfachten Überwachungsplans
[…] häftssitz und ggf. abweichender Ort der Geschäftsleitung sowie Rechtsform,
b) Kontaktdaten einer Ansprechperson,
c) Version des Überwachungsplans und das Datum, ab dem diese Version des Überwachungsplans gilt, und
d) Bezeichnung, nachverfolgbare Referenz, Zuständigkeit für und Ort der Aufbewahrung der Verfahren für die Datenverwaltung und die Kontrollaktivitäten gemäß § 18.
2. Angaben im Fall von nach § 2 Absatz 2 Satz 1 des Brennstoffemissionshandelsgesetzes in Verkehr gebrachten Brennstoffen:
a) zuständiges Hauptzollamt,
b) Unternehmensnummer beim zuständigen Hauptzollamt,
c) Angabe, ob eine energiesteuerrechtliche Erlaubnis nach § 6 Absatz 3, § 7 Absatz 2, § 15a Absatz 2 oder § 18 Absatz 3 des Energiesteuergesetzes vorliegt,
d) Angaben zu Brennstoffen:
aa) Bezeichnung des Brennstoffs nach Anlage 2 Teil 4 oder die Beschreibung des spezifischen Stoffs,
bb) Angabe der Methode zur Bestimmung der Brennstoffmenge nach § 6 Absatz 1,
cc) Bestätigung der Methode zur Bestimmung der Berechnungsfaktoren nach § 7 Absatz 1 und 2 oder Beschreibung der gemäß § 7 Absatz 3 in Verbindung mit Anlage 4 Teil 1 gewählten Methode und Begründung der Eignung dieser Methode mit dem Überwachungsplan,
dd) Beschreibung der Abgrenzung von Brennstoffmengen, die aufgrund des Entstehens der Energiesteuer nach § 23 des Energiesteuergesetzes nicht als in Verkehr gebracht gelten, soweit diese in der Steueranmeldung aggregiert mit dem Brennstoff erfasst werden.
3. Angaben im Fall von nach § 2 Absatz 2 Satz 2 des Brennstoffemissionshandelsgesetzes in Verkehr gebrachten Brennstoffen:
a) zuständiges Hauptzollamt,
b) Unternehmensnummer beim zuständigen Hauptzollamt,
c) Nachweise zu energiesteuerrechtlichen Erlaubnissen des Erlaubnisinhabers,
d) Angaben zu Brennstoffen:
aa) Bezeichnung des Brennstoffs nach Anlage 2 Teil 4,
bb) Bestätigung der Methode zur Bestimmung der Brennstoffmenge nach § 6 Absatz 2,
cc) Kennzeichnung und Beschreibung der Methode zur Bestimmung der Berechnungsfaktoren nach § 7 Absatz 1, 2 oder 3; sofern eine in § 7 Absatz 3 in Verbindung mit Anlage 4 Teil 1 beschriebene Methode angewendet wird, ist die gewählte Methode zu beschreiben und deren Eignung für den jeweiligen Brennstoff mit dem Überwachungsplan zu begründen.
4. Angaben im Fall von nach § 2 Absatz 2a des Brennstoffemissionshandelsgesetzes in Verkehr gebrachten Brennstoffen:
a) zuständiges Hauptzollamt, sofern vorhanden,
b) Unternehmensnummer beim zuständigen Hauptzollamt, sofern vorhanden,
c) Angaben zum Betreiber der Anlage und zur Anlage:
aa) Name des Betreibers,
bb) Name der Anlage,
cc) Ordnungsnummer des Anhan […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EnergieStG § 23 Entstehung der Steuer für sonstige Energieerzeugnisse: Text vorhanden, Beginn: (1) Für andere als in § 4 genannte Energieerzeugnisse, ausgenommen Kohle und Erdgas, entsteht die Steuer vorbehaltlich § 20 Absatz 1 dadurch, dass sie
1. erstmals im Steuergebiet als Kraft- oder Heizstoff oder als Zusatz oder Verlängerungsmittel von Kraft- oder Heizstoffen abgegeben werden,
2. im Steuergebiet als Kraft […]
