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

### Fall 65: WindSeeV 1 § 40
Verweis, um den es geht: „§ 57 Absatz 2 bis 5 des Windenergie-auf-See-Gesetzes“

Text der Vorschrift:
Erste Windenergie-auf-See-Verordnung
§ 40 Besondere Bestimmungen zur Sicherheit und Leichtigkeit des Schiffsverkehrs
Der Träger des Vorhabens hat der Planfeststellungsbehörde als Grundlage für die Zulassungsentscheidung mit den Planunterlagen ein Gutachten einzureichen, welches die der Eignungsfeststellung nach dieser Verordnung zugrunde liegende flächenbezogene quantitative Risikoanalyse auf der Grundlage aktueller Zahlen zum Aufkommen des Schiffsverkehrs überprüft. Die Planfeststellungsbehörde kann etwaige danach zusätzlich erforderliche Minderungsmaßnahmen, wie die Vorhaltung zusätzlicher Schleppkapazität durch den Träger des Vorhabens, anordnen. Anderweitige Verpflichtungen zur Aktualisierung von gutachterlichen Aussagen nach § 48 Absatz 4 Satz 3 des Windenergie-auf-See-Gesetzes oder nach § 57 Absatz 2 bis 5 des Windenergie-auf-See-Gesetzes bleiben unberührt.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WindSeeG § 57 Zweckbindung der Zahlungen: Text vorhanden, Beginn: Die Einnahmen aus den gebotenen Zahlungen nach § 53 Absatz 1 Satz 1 Nummer 1 werden anteilig für den Bereich des Bundesministeriums für Umwelt, Klimaschutz, Naturschutz und nukleare Sicherheit insbesondere für Maßnahmen des Meeresnaturschutzes, für den Bereich des Bundesministeriums für Landwirtschaft, Ernährung und He […] Einen nummerierten Absatz 5 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 66: SGB 5 § 349
Verweis, um den es geht: „§ 342 Absatz 2a, 2b und 2c“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 349 Übertragung von Daten in die elektronische Patientenakte durch weitere Zugriffsberechtigte; Anspruch der Versicherten auf Übertragung des elektronischen Medikationsplans und der elektronischen Notfalldaten in die elektronische Patientenakte
(1) Über die in § 346 Absatz 2, in den §§ 347 und 348 genannten Leistungserbringer hinaus können weitere Zugriffsberechtigte nach Maßgabe der Absätze 2 bis 4 und § 352 Daten des Versicherten in die elektronische Patientenakte übermitteln und dort speichern, soweit sie an die Telematikinfrastruktur angeschlossen sind.
(2) Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, können Daten der Anwendungsfälle gemäß § 342 Absatz 2a, 2b und 2c, Daten nach § 347 Absatz 2 Satz 1 Nummer 1 bis 4 sowie Daten nach § 341 Absatz 2 Nummer 1 Buchstabe b und c und Nummer 10 und 11 in die elektronische Patientenakte übermitteln und dort speichern, soweit diese Daten im Rahmen der konkreten aktuellen Behandlung des Versicherten durch die Zugriffsberechtigten erhoben und elektronisch verarbeitet werden. Darüber hinaus können die Zugriffsberechtigten die Daten nach Satz 1 aus vorangegangenen Behandlungen in die elektronische Patientenakte übermitteln und dort speichern, soweit diese durch den Zugriffsberechtigten erhoben und elektronisch verarbeitet wurden und das aus Sicht des Zugriffsberechtigten für die Versorgung des Versicherten erforderlich ist. Eine Übermittlung und Speicherung der Daten nach den Sätzen 1 und 2 ist nur zulässig, soweit der Versicherte dem Zugriff der Leistungserbringer nach Satz 1 auf die Daten in der elektronischen Patientenakte insgesamt gemäß § 353 Absatz 2 nicht widersprochen hat. Die Zugriffsberechtigten haben die Versicherten darüber zu informieren, welche Daten in die elektronische Patientenakte übermittelt und dort gespeichert werden sollten. Erklärt der Versicherte daraufhin seinen Widerspruch, so hat der Zugriffsberechtigte nach Satz 1 diesen nachprüfbar in seiner Behandlungsdokumentation zu protokollieren. Die Übermittlung und Speicherung der Daten nach den Sätzen 1 und 2 ist nur zulässig, soweit andere Rechtsvorschriften der Übermittlung und Speicherung nicht entgegenstehen. § 347 Absatz 1 Satz 3 bis 6 gilt entsprechend.
(3) Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, haben auf Verlangen der Versicherten Daten der Versicherten nach § 341 Absatz 2 Nummer 1 bis 5, 10 bis 14 und 16 in die elektronische Patientenakte zu übermitteln und dort zu speichern, soweit diese Daten im Rahmen der konkreten aktuellen Behandlung des Versicherten durch diese Zugriffsberechtigten erhoben und elektronisch verarbeitet werden. Eine Übermittlung und Speicherung der Daten nach Satz 1 ist nur zulässig, soweit der Versicherte abweichend von § 339 Absatz 1 in die Übermittlung u […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5 § 342 Angebot und Nutzung der elektronischen Patientenakte: Text vorhanden, Beginn: (1) Die Krankenkassen sind bis zum 14. Januar 2025 verpflichtet, jedem Versicherten auf Antrag und mit seiner Einwilligung eine nach § 325 Absatz 1 von der Gesellschaft für Telematik zugelassene elektronische Patientenakte zur Verfügung zu stellen, die den Anforderungen gemäß Absatz 2 Nummer 1 Buchstabe a bis f und n b […] Absatz 2c: (2c) Sobald die Festlegungen nach § 355 zu den Informationsobjekten nach § 341 Absatz 2 Nummer 2 bis 5 vorliegen und in der vertragsärztlichen Versorgung, in der vertragszahnärztlichen Versorgung sowie in zugelassenen Krankenhäusern in den informationstechnisc

### Fall 67: SGB 5 § 349
Verweis, um den es geht: „§ 342 Absatz 2a, 2b und 2c“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 349 Übertragung von Daten in die elektronische Patientenakte durch weitere Zugriffsberechtigte; Anspruch der Versicherten auf Übertragung des elektronischen Medikationsplans und der elektronischen Notfalldaten in die elektronische Patientenakte
(1) Über die in § 346 Absatz 2, in den §§ 347 und 348 genannten Leistungserbringer hinaus können weitere Zugriffsberechtigte nach Maßgabe der Absätze 2 bis 4 und § 352 Daten des Versicherten in die elektronische Patientenakte übermitteln und dort speichern, soweit sie an die Telematikinfrastruktur angeschlossen sind.
(2) Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, können Daten der Anwendungsfälle gemäß § 342 Absatz 2a, 2b und 2c, Daten nach § 347 Absatz 2 Satz 1 Nummer 1 bis 4 sowie Daten nach § 341 Absatz 2 Nummer 1 Buchstabe b und c und Nummer 10 und 11 in die elektronische Patientenakte übermitteln und dort speichern, soweit diese Daten im Rahmen der konkreten aktuellen Behandlung des Versicherten durch die Zugriffsberechtigten erhoben und elektronisch verarbeitet werden. Darüber hinaus können die Zugriffsberechtigten die Daten nach Satz 1 aus vorangegangenen Behandlungen in die elektronische Patientenakte übermitteln und dort speichern, soweit diese durch den Zugriffsberechtigten erhoben und elektronisch verarbeitet wurden und das aus Sicht des Zugriffsberechtigten für die Versorgung des Versicherten erforderlich ist. Eine Übermittlung und Speicherung der Daten nach den Sätzen 1 und 2 ist nur zulässig, soweit der Versicherte dem Zugriff der Leistungserbringer nach Satz 1 auf die Daten in der elektronischen Patientenakte insgesamt gemäß § 353 Absatz 2 nicht widersprochen hat. Die Zugriffsberechtigten haben die Versicherten darüber zu informieren, welche Daten in die elektronische Patientenakte übermittelt und dort gespeichert werden sollten. Erklärt der Versicherte daraufhin seinen Widerspruch, so hat der Zugriffsberechtigte nach Satz 1 diesen nachprüfbar in seiner Behandlungsdokumentation zu protokollieren. Die Übermittlung und Speicherung der Daten nach den Sätzen 1 und 2 ist nur zulässig, soweit andere Rechtsvorschriften der Übermittlung und Speicherung nicht entgegenstehen. § 347 Absatz 1 Satz 3 bis 6 gilt entsprechend.
(3) Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, haben auf Verlangen der Versicherten Daten der Versicherten nach § 341 Absatz 2 Nummer 1 bis 5, 10 bis 14 und 16 in die elektronische Patientenakte zu übermitteln und dort zu speichern, soweit diese Daten im Rahmen der konkreten aktuellen Behandlung des Versicherten durch diese Zugriffsberechtigten erhoben und elektronisch verarbeitet werden. Eine Übermittlung und Speicherung der Daten nach Satz 1 ist nur zulässig, soweit der Versicherte abweichend von § 339 Absatz 1 in die Übermittlung u […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5 § 342 Angebot und Nutzung der elektronischen Patientenakte: Text vorhanden, Beginn: (1) Die Krankenkassen sind bis zum 14. Januar 2025 verpflichtet, jedem Versicherten auf Antrag und mit seiner Einwilligung eine nach § 325 Absatz 1 von der Gesellschaft für Telematik zugelassene elektronische Patientenakte zur Verfügung zu stellen, die den Anforderungen gemäß Absatz 2 Nummer 1 Buchstabe a bis f und n b […] Absatz 2c: (2c) Sobald die Festlegungen nach § 355 zu den Informationsobjekten nach § 341 Absatz 2 Nummer 2 bis 5 vorliegen und in der vertragsärztlichen Versorgung, in der vertragszahnärztlichen Versorgung sowie in zugelassenen Krankenhäusern in den informationstechnisc

### Fall 68: BGSG § 53
Verweis, um den es geht: „§ 33 Abs. 5 und 8 sowie § 35 Abs. 1 des Wehrpflichtgesetzes“

Text der Vorschrift:
Bundesgrenzschutzgesetz
§ 53 Zuständigkeit, Verfahren, anwendbare Vorschriften
(1) Verpflichtung und Heranziehung zum Polizeivollzugsdienst im Bundesgrenzschutz erfolgen auf Anforderung des Bundesministers des Innern, für Bau und Heimat durch die Kreiswehrersatzämter.
(2) Vor der Heranziehung von Grenzschutzdienstpflichtigen, die bereits Polizeivollzugsdienst im Bundesgrenzschutz geleistet haben, ist deren Verfügbarkeit zu prüfen. Sie sind zu hören, wenn seit dem Ausscheiden aus dem Bundesgrenzschutz mehr als zwei Jahre verstrichen sind, und erneut ärztlich zu untersuchen, soweit sie es beantragen oder Anhaltspunkte für eine Veränderung des Gesundheitszustandes bestehen.
(3) Bei Widerspruch und Anfechtungsklage gegen den Verpflichtungsbescheid und den Bescheid, mit dem die Verpflichtung zum Polizeivollzugsdienst im Bundesgrenzschutz aufgehoben wird, gelten § 33 Abs. 5 und 8 sowie § 35 Abs. 1 des Wehrpflichtgesetzes entsprechend.
(4) Im übrigen sind auf die Grenzschutzdienstpflicht und den Grenzschutzdienst, soweit in diesem Gesetz nichts anderes bestimmt ist, die Vorschriften über die Wehrpflicht und den Wehrdienst entsprechend anzuwenden.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WehrPflG § 33 Besondere Vorschriften für das Vorverfahren: Text vorhanden, Beginn: (1) Der Widerspruch gegen Verwaltungsakte, die auf Grund dieses Gesetzes durch die Wehrersatzbehörden ergehen, ist binnen zwei Wochen nach Zustellung des Bescheides schriftlich oder zur Niederschrift bei der Behörde zu erheben, die den Verwaltungsakt erlassen hat. Die Frist wird auch durch Einlegung bei der Behörde, di […] Einen nummerierten Absatz 8 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4, 5.

### Fall 69: SGB 5 § 353
Verweis, um den es geht: „§ 342 Absatz 2a, 2b und 2c“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 353 Erklärung des Widerspruchs; Erteilung der Einwilligung
(1) Die Versicherten können der Verarbeitung von Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, insgesamt widersprechen. Der Widerspruch erfolgt über die Benutzeroberfläche eines geeigneten Endgeräts oder durch Erklärung gegenüber der Ombudsstelle nach § 342a. Ferner können Versicherte dem Zugriff auf Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, durch einzelne Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, widersprechen. Der Widerspruch kann abweichend von Satz 2 nur über die Benutzeroberfläche eines geeigneten Endgeräts erfolgen. Der Widerspruch gilt bis auf Widerruf.
(2) Versicherte können dem Zugriff auf Daten der elektronischen Patientenakte insgesamt durch einzelne Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, widersprechen. Der Widerspruch erfolgt über die Benutzeroberfläche eines geeigneten Endgeräts oder durch Erklärung gegenüber der Ombudsstelle nach § 342a. Der Widerspruch gilt bis auf Widerruf.
(3) Soweit die Versicherten nicht nach Absatz 1 oder Absatz 2 widersprochen haben, erteilen sie die nach § 347 Absatz 1 Satz 3, auch in Verbindung mit § 347 Absatz 3 Satz 5, § 348 Absatz 2 Satz 2, Absatz 3 Satz 6 oder § 349 Absatz 2 Satz 6, erforderliche ausdrückliche Einwilligung in die Übermittlung und Speicherung von Ergebnissen genetischer Untersuchungen oder Analysen im Sinne des Gendiagnostikgesetzes in die elektronische Patientenakte gegenüber der verantwortlichen ärztlichen Person schriftlich oder in elektronischer Form.
(4) Die Versicherten erteilen die Einwilligung in den Zugriff auf Daten in der elektronischen Patientenakte durch einzelne Zugriffsberechtigte nach § 352 Satz 1 Nummer 16 bis 18, auch in Verbindung mit Satz 2 über die Benutzeroberfläche eines geeigneten Endgeräts. Eine nach Satz 1 erteilte Einwilligung kann sich entweder auf den Zugriff auf Daten in der elektronischen Patientenakte insgesamt oder lediglich auf Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, erstrecken.
(5) Abweichend von Absatz 4 können die Versicherten die Einwilligung auch gegenüber einem nach § 352 Satz 1 Nummer 16 bis 18, auch in Verbindung mit Satz 2, Zugriffsberechtigten in der Umgebung des Zugriffsberechtigten erteilen. Die Einwilligung erfolgt in der Umgebung des Zugriffsberechtigten mittels der elektronischen Gesundheitskarte […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5 § 342 Angebot und Nutzung der elektronischen Patientenakte: Text vorhanden, Beginn: (1) Die Krankenkassen sind bis zum 14. Januar 2025 verpflichtet, jedem Versicherten auf Antrag und mit seiner Einwilligung eine nach § 325 Absatz 1 von der Gesellschaft für Telematik zugelassene elektronische Patientenakte zur Verfügung zu stellen, die den Anforderungen gemäß Absatz 2 Nummer 1 Buchstabe a bis f und n b […] Absatz 2b: (2b) Das Bundesministerium für Gesundheit wird ermächtigt, durch Rechtsverordnung mit Zustimmung des Bundesrates das Nähere zu Umfang und Nutzung der Anwendungsfälle der elektronischen Patientenakte, die Fristen für die Umsetzung der Vorgaben in Absatz 2a Numm

### Fall 70: SGB 5 § 353
Verweis, um den es geht: „§ 342 Absatz 2a, 2b und 2c“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 353 Erklärung des Widerspruchs; Erteilung der Einwilligung
(1) Die Versicherten können der Verarbeitung von Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, insgesamt widersprechen. Der Widerspruch erfolgt über die Benutzeroberfläche eines geeigneten Endgeräts oder durch Erklärung gegenüber der Ombudsstelle nach § 342a. Ferner können Versicherte dem Zugriff auf Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, durch einzelne Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, widersprechen. Der Widerspruch kann abweichend von Satz 2 nur über die Benutzeroberfläche eines geeigneten Endgeräts erfolgen. Der Widerspruch gilt bis auf Widerruf.
(2) Versicherte können dem Zugriff auf Daten der elektronischen Patientenakte insgesamt durch einzelne Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, widersprechen. Der Widerspruch erfolgt über die Benutzeroberfläche eines geeigneten Endgeräts oder durch Erklärung gegenüber der Ombudsstelle nach § 342a. Der Widerspruch gilt bis auf Widerruf.
(3) Soweit die Versicherten nicht nach Absatz 1 oder Absatz 2 widersprochen haben, erteilen sie die nach § 347 Absatz 1 Satz 3, auch in Verbindung mit § 347 Absatz 3 Satz 5, § 348 Absatz 2 Satz 2, Absatz 3 Satz 6 oder § 349 Absatz 2 Satz 6, erforderliche ausdrückliche Einwilligung in die Übermittlung und Speicherung von Ergebnissen genetischer Untersuchungen oder Analysen im Sinne des Gendiagnostikgesetzes in die elektronische Patientenakte gegenüber der verantwortlichen ärztlichen Person schriftlich oder in elektronischer Form.
(4) Die Versicherten erteilen die Einwilligung in den Zugriff auf Daten in der elektronischen Patientenakte durch einzelne Zugriffsberechtigte nach § 352 Satz 1 Nummer 16 bis 18, auch in Verbindung mit Satz 2 über die Benutzeroberfläche eines geeigneten Endgeräts. Eine nach Satz 1 erteilte Einwilligung kann sich entweder auf den Zugriff auf Daten in der elektronischen Patientenakte insgesamt oder lediglich auf Daten, die gemäß § 342 Absatz 2a, 2b und 2c als Anwendungsfälle in der elektronischen Patientenakte verarbeitet werden können, erstrecken.
(5) Abweichend von Absatz 4 können die Versicherten die Einwilligung auch gegenüber einem nach § 352 Satz 1 Nummer 16 bis 18, auch in Verbindung mit Satz 2, Zugriffsberechtigten in der Umgebung des Zugriffsberechtigten erteilen. Die Einwilligung erfolgt in der Umgebung des Zugriffsberechtigten mittels der elektronischen Gesundheitskarte […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5 § 342 Angebot und Nutzung der elektronischen Patientenakte: Text vorhanden, Beginn: (1) Die Krankenkassen sind bis zum 14. Januar 2025 verpflichtet, jedem Versicherten auf Antrag und mit seiner Einwilligung eine nach § 325 Absatz 1 von der Gesellschaft für Telematik zugelassene elektronische Patientenakte zur Verfügung zu stellen, die den Anforderungen gemäß Absatz 2 Nummer 1 Buchstabe a bis f und n b […] Absatz 2b: (2b) Das Bundesministerium für Gesundheit wird ermächtigt, durch Rechtsverordnung mit Zustimmung des Bundesrates das Nähere zu Umfang und Nutzung der Anwendungsfälle der elektronischen Patientenakte, die Fristen für die Umsetzung der Vorgaben in Absatz 2a Numm

### Fall 71: ÜblG 3 Anlage 3
Verweis, um den es geht: „§ 6“

Text der Vorschrift:
Drittes Überleitungsgesetz
Anlage 3 (§ 13 Abs. 2) Bundesrecht, das mit dem Inkrafttreten des Dritten Überleitungsgesetzes im Land Berlin in Kraft tritt
[…] m Gebiete der Ernährungswirtschaft vom 28. Juli 1950 (Bundesgesetzbl. S. 340)
8. Gesetz über Reichsmarkverbindlichkeiten zwischen Gebietskörperschaften vom 15. August 1950 (Bundesgesetzbl. S. 365)
9. Gesetz über die Übernahme von Sicherheitsleistungen und Gewährleistungen im Ausfuhrgeschäft vom 4. September 1950 (Bundesgesetzblatt S. 447)
10. Gesetz über den Verkehr mit Getreide und Futtermitteln (Getreidegesetz) vom 4. November 1950 (Bundesgesetzbl. S. 721) in der Fassung der Bekanntmachung vom 24. November 1951 (Bundesgesetzbl. I S. 900)
11. Gesetz über den Verkehr mit Zucker (Zuckergesetz) vom 5. Januar 1951 (Bundesgesetzbl. I S. 47)
12. Verordnung über die Bereitstellung von Lagern und über die Verteilung der in das Bundesgebiet aufgenommenen Deutschen aus den unter fremder Verwaltung stehenden deutschen Gebietsteilen, aus Polen und der Tschechoslowakei auf die Länder des Bundesgebietes vom 8. Februar 1951 (Bundesanzeiger Nr. 29 vom 10. Februar 1951)
13. Gesetz über den Verkehr mit Milch, Milcherzeugnissen und Fetten (Milch- und Fettgesetz) vom 28. Februar 1951 (Bundesgesetzbl. I S. 135)
14. Gesetz über die vermögensrechtlichen Verhältnisse der Bundesautobahnen und sonstigen Bundesstraßen des Fernverkehrs vom 2. März 1951 (Bundesgesetzbl. I S. 157) mit der Abweichung, daß in § 6 jeweils die Worte "1. April 1950" durch die Worte "1. April 1951" und die Worte "31. März 1950" durch die Worte "31. März 1951" ersetzt werden.
15. Gesetz zur Änderung des Gesetzes über Arbeitsvermittlung und Arbeitslosenversicherung vom 29. März 1951 (Bundesgesetzbl. I S. 219)
16. Gesetz über die Bemessung und Höhe der Arbeitslosenfürsorgeunterstützung vom 29. März 1951 (Bundesgesetzbl. I S. 221)
17. Zweites Gesetz über die Übernahme von Sicherheitsleistungen und Gewährleistungen im Ausfuhrgeschäft vom 20. April 1951 (Bundesgesetzbl. I S. 255)
18. Gesetz über die Rechtsstellung heimatloser Ausländer im Bundesgebiet vom 25. April 1951 (Bundesgesetzbl. I S. 269)
19. Gesetz über den Verkehr mit Vieh und Fleisch (Vieh- und Fleischgesetz) vom 25. April 1951 (Bundesgesetzbl. I S. 272)
20. Gesetz über die Rechtsstellung der in den ersten Deutschen Bundestag gewählten Angehörigen des öffentlichen Dienstes vom 11. Mai 1951 (Bundesgesetzbl. I S. 297)
21. Gesetz über eine Bundesbürgschaft für Kredite zur Finanzierung der Lebensmittelbevorratung vom 14. Juli 1951 (Bundesgesetzbl. I S. 450)
22. Gesetz über die Übernahme von Sicherheitsleistungen und Gewährleistungen zur Förderung der deutschen Wirtschaft vom 21. Juli 1951 (Bundesgesetzbl. I S. 471)
23. Gesetz über Preise für Getreide inl […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ÜblG 3: Eine Einheit „6“ ist nicht vorhanden. Benachbarte Einheiten: Anlage 3, Anlage 4.

### Fall 72: PostBATZV § 2
Verweis, um den es geht: „§ 45 des Bundesbeamtengesetzes“

Text der Vorschrift:
Postbeamtenaltersteilzeitverordnung
§ 2 Post-Altersteilzeitzuschlag
(1) Beamtinnen und Beamten, denen Altersteilzeit nach § 1 bewilligt worden ist, erhalten einen nicht ruhegehaltfähigen Zuschlag zur Besoldung (Post-Altersteilzeitzuschlag).
(2) Der Post-Altersteilzeitzuschlag wird gewährt in Höhe des Unterschiedsbetrages zwischen der Nettobesoldung, die sich aus dem Umfang der Teilzeitbeschäftigung ergibt, und dem in Absatz 4 festgelegten Prozentsatz der Nettobesoldung, die nach der bisherigen Arbeitszeit, die für die Bemessung der ermäßigten Arbeitszeit während der Altersteilzeit zugrunde gelegt worden ist, den Beamtinnen und Beamten mit begrenzter Dienstfähigkeit (§ 45 des Bundesbeamtengesetzes) unter Berücksichtigung der Besoldung nach § 6a des Bundesbesoldungsgesetzes, zustehen würde. Zur Ermittlung dieser letztgenannten Nettobesoldung ist die Bruttobesoldung um die Lohnsteuer entsprechend der individuellen Steuerklasse (§§ 38a, 38b des Einkommensteuergesetzes), den Solidaritätszuschlag (§ 4 Satz 1 des Solidaritätszuschlaggesetzes 1995) und um einen Abzug in Höhe von 8 Prozent der Lohnsteuer zu vermindern; Freibeträge (§ 39a des Einkommensteuergesetzes) oder sonstige individuelle Merkmale werden nicht berücksichtigt.
(3) Brutto- und Nettobesoldung im Sinne des Absatzes 2 sind
1. das Grundgehalt,
2. der Familienzuschlag,
3. Amtszulagen,
4. Stellenzulagen,
5. Überleitungszulagen und
6. Ausgleichszulagen, die wegen des Wegfalls oder der Verminderung der Bezüge nach den Nummern 1 bis 5 zustehen.
§ 78 Absatz 1 des Bundesbesoldungsgesetzes ist anzuwenden.
(4) Der Prozentsatz der Nettobesoldung nach Absatz 2 Satz 1 beträgt
1. bei einem Statusgrundgehalt, das nicht höher ist als das Endgrundgehalt der Besoldungsgruppe A 4: 81 Prozent;
2. bei einem Statusgrundgehalt, das mindestens dem Endgrundgehalt der Besoldungsgruppe A 14 entspricht: 73 Prozent.
In den übrigen Fällen ergibt sich der Prozentsatz aus der folgenden Formel:
(5) Maßgeblich sind jeweils die am Tag vor dem Beginn der Altersteilzeit geltenden persönlichen und rechtlichen Bedingungen. Das Statusgrundgehalt ist das der Beamtin oder dem Beamten im Fall einer Vollzeitbeschäftigung zustehende Grundgehalt. Der Prozentsatz wird auf eine Stelle nach dem Komma kaufmännisch gerundet.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BBG 2009 § 45 Begrenzte Dienstfähigkeit: Text vorhanden, Beginn: (1) Von der Versetzung in den Ruhestand wegen Dienstunfähigkeit ist abzusehen, wenn die Beamtin oder der Beamte unter Beibehaltung des übertragenen Amtes die Dienstpflichten noch während mindestens der Hälfte der regelmäßigen Arbeitszeit erfüllen kann (begrenzte Dienstfähigkeit). Von der begrenzten Dienstfähigkeit soll […]
