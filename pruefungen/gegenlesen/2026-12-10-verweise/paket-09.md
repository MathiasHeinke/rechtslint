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

### Fall 65: AWV 2013 § 55a
Verweis, um den es geht: „§§ 5a, 5b oder § 9a der Sicherheitsüberprüfungsfeststellungsverordnung“

Text der Vorschrift:
Außenwirtschaftsverordnung
§ 55a Voraussichtliche Beeinträchtigung der öffentlichen Ordnung oder Sicherheit
[…] atmosphäre besitzen und als Energiequelle einen Laser oder Elektronenstrahl verwenden,
b) wesentlichen Komponenten der unter Buchstabe a genannten Güter oder
c) Pulvermaterialien, die durch die unter Buchstabe a genannten Fertigungsverfahren verarbeitet werden,
ist,
22. Güter entwickelt oder herstellt, die spezifisch dem Betrieb drahtloser oder drahtgebundener Datennetze dienen, insbesondere draht- oder lichtwellengebundene Übertragungstechniken, Netzkopplungselemente, Signalverstärker, Netzüberwachungs-, Netzmanagement- und Netzsteuerungsprodukte hierfür,
23. Hersteller eines
a) Smart-Meter-Gateways im Sinne des § 2 Satz 1 Nummer 19 des Messstellenbetriebsgesetzes ist, das durch das Bundesamt für Sicherheit in der Informationstechnik nach § 19 Absatz 3 in Verbindung mit § 24 des Messstellenbetriebsgesetzes zertifiziert worden ist oder sich in einem laufenden Zertifizierungsverfahren befindet, oder
b) Sicherheitsmoduls für Smart-Meter-Gateways ist, das zum Nachweis der sicherheitstechnischen Anforderungen nach § 22 Absatz 1 und 2 des Messstellenbetriebsgesetzes durch das Bundesamt für Sicherheit in der Informationstechnik zertifiziert worden ist oder sich in einem laufenden Zertifizierungsverfahren befindet,
24. Personen beschäftigt, die in lebenswichtigen Einrichtungen nach den §§ 5a, 5b oder § 9a der Sicherheitsüberprüfungsfeststellungsverordnung an sicherheitsempfindlichen Stellen im Sinne des § 1 Absatz 5 Satz 3 des Sicherheitsüberprüfungsgesetzes tätig sind,
25. Rohstoffe oder deren Erze gewinnt, aufbereitet oder raffiniert, die im Rahmen der Rohstoffinitiative der Europäischen Kommission im Anhang einer Mitteilung der Kommission als Liste der kritischen Rohstoffe festgelegt wurden und die das Bundesministerium für Wirtschaft und Klimaschutz im Bundesanzeiger bekannt gemacht hat,
26. Güter entwickelt oder herstellt, auf die sich der Schutzbereich eines nach § 50 des Patentgesetzes geheimgestellten Patentes oder eines nach § 9 des Gebrauchsmustergesetzes geheimgestellten Gebrauchsmusters erstreckt, oder
27. unmittelbar oder mittelbar eine landwirtschaftliche Fläche von mehr als 10 000 Hektar bewirtschaftet.
(2) Branchenspezifische Software im Sinne des Absatzes 1 Nummer 2 ist:
1. im Sektor Energie Software für die Kraftwerksleittechnik, für die Netzleittechnik oder für die Steuerungstechnik zum Betrieb von Anlagen oder Systemen zur Strom-, Gas-, Kraftstoff-, Heizöl- oder Fernwärmeversorgung,
2. im Sektor Wasser Software für die Leit-, Steuerungs- oder Automatisierungstechnik von Anlagen zur Trinkwasserversorgung oder Abwasserbeseitigung,
3. im Sektor […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SÜFV 2026: Eine Einheit „5a“ ist nicht vorhanden. Benachbarte Einheiten: § 2, § 3, § 4, § 5, § 6, § 7, § 8.

### Fall 66: BVerfSchG § 6
Verweis, um den es geht: „§ 3 Absatz 3 Satz 1 des MAD-Gesetzes“

Text der Vorschrift:
Bundesverfassungsschutzgesetz
§ 6 Gegenseitige Unterrichtung der Verfassungsschutzbehörden
(1) Die Landesbehörden für Verfassungsschutz und das Bundesamt für Verfassungsschutz übermitteln sich unverzüglich die für ihre Aufgaben relevanten Informationen, einschließlich der Erkenntnisse ihrer Auswertungen. Wenn eine übermittelnde Behörde sich dies vorbehält, dürfen die übermittelten Daten nur mit ihrer Zustimmung an Stellen außerhalb der Behörden für Verfassungsschutz übermittelt werden.
(2) Die Verfassungsschutzbehörden verarbeiten zur Erfüllung ihrer Unterrichtungspflichten nach Absatz 1 Informationen im gemeinsamen nachrichtendienstlichen Informationssystem. Der Militärische Abschirmdienst kann zur Erfüllung der Unterrichtungspflichten nach § 3 Absatz 3 Satz 1 des MAD-Gesetzes am nachrichtendienstlichen Informationssystem teilnehmen. Der Abruf von Daten aus dem nachrichtendienstlichen Informationssystem im automatisierten Verfahren ist im Übrigen nur entsprechend den §§ 22b und 22c zulässig. Für die Verarbeitung personenbezogener Daten im nachrichtendienstlichen Informationssystem gelten die §§ 10 und 11. Die Verantwortung einer speichernden Stelle im Sinne der allgemeinen Vorschriften des Datenschutzrechts trägt jede Verfassungsschutzbehörde nur für die von ihr eingegebenen Daten; nur sie darf diese Daten verändern, die Verarbeitung einschränken oder löschen. Die eingebende Stelle muss feststellbar sein. Eine Abfrage von Daten ist nur zulässig, soweit dies zur Erfüllung von Aufgaben, mit denen der Abfragende unmittelbar betraut ist, erforderlich ist. Die Zugriffsberechtigung auf Daten, die nicht zum Auffinden von Akten und der dazu notwendigen Identifizierung von Personen erforderlich sind, ist auf Personen zu beschränken, die mit der Erfassung von Daten oder Analysen betraut sind. Die Zugriffsberechtigung auf Unterlagen, die gespeicherte Angaben belegen, ist zudem auf Personen zu beschränken, die unmittelbar mit Arbeiten in diesem Anwendungsgebiet betraut sind.
(3) Das Bundesamt für Verfassungsschutz trifft für die gemeinsamen Dateien die technischen und organisatorischen Maßnahmen entsprechend § 64 des Bundesdatenschutzgesetzes. Es hat bei jedem Zugriff für Zwecke der Datenschutzkontrolle den Zeitpunkt, die Angaben, die die Feststellung der abgefragten Datensätze ermöglichen, sowie die abfragende Stelle zu protokollieren. Die Auswertung der Protokolldaten ist nach dem Stand der Technik zu gewährleisten. Die protokollierten Daten dürfen nur für Zwecke der Datenschutzkontrolle, der Datensicherung oder zur Sicherstellung eines ordnungsgemäßen Betriebs der Datenverarbeitungsanlage verwendet werden. Die Protokolldaten sind nach Ablauf von fünf  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
MADG 2026 § 3 Zusammenarbeit: Text vorhanden, Beginn: (1) Der Militärische Abschirmdienst und die anderen Verfassungsschutzbehörden des Bundes und der Länder arbeiten bei der Erfüllung ihrer Aufgaben zusammen. Die Zusammenarbeit besteht auch in der gemeinsamen Teilnahme am nachrichtendienstlichen Informationssystem der Verfassungsschutzbehörden sowie in gegenseitiger Unte […] Einen nummerierten Absatz 3 führt die Quelle dort nicht; nummerierte Absätze: 1, 2.

### Fall 67: WindSeeV 2 § 22
Verweis, um den es geht: „§ 48 Absatz 2 Satz 3 und Absatz 4 Satz 1 Nummer 2 oder § 57 Absatz 2, 3 und 5 des Windenergie-auf-See-Gesetzes“

Text der Vorschrift:
Zweite Windenergie-auf-See-Verordnung
§ 22 Risikomindernde Maßnahmen zur Gewährleistung der Sicherheit und Leichtigkeit des Schiffsverkehrs
(1) Zur Gewährleistung der Sicherheit und Leichtigkeit des Schiffsverkehrs kann die Planfeststellungsbehörde Maßnahmen, insbesondere die Vorhaltung zusätzlicher Schleppkapazität durch den Träger des Vorhabens, anordnen, um das Risiko für die Sicherheit und Leichtigkeit des Schiffsverkehrs zu mindern.
(2) Der Träger des Vorhabens hat der Planfeststellungsbehörde als Grundlage für die Zulassungsentscheidung mit den Planunterlagen ein Gutachten einzureichen, welches die der Eignungsfeststellung nach dieser Verordnung zugrundeliegende flächenbezogene quantitative Risikoanalyse auf der Grundlage aktueller Zahlen zum Aufkommen des Schiffsverkehrs sowie gegebenenfalls anderer aktueller für die Risikobewertung wesentlicher Rahmenbedingungen aktualisiert. Auf der Grundlage dieses Gutachtens ordnet die Planfeststellungsbehörde die zur Gewährleistung der Sicherheit und Leichtigkeit des Schiffsverkehrs erforderlichen risikomindernden Maßnahmen an. Anderweitige Verpflichtungen zur Erweiterung, Aktualisierung oder Vertiefung von Untersuchungen nach § 45 Absatz 3 in Verbindung mit § 48 Absatz 2 Satz 3 und Absatz 4 Satz 1 Nummer 2 oder § 57 Absatz 2, 3 und 5 des Windenergie-auf-See-Gesetzes oder nach § 57 Absatz 2 und 3 des Windenergie-auf-See-Gesetzes bleiben unberührt.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WindSeeG § 48: als weggefallen geführt. Text: (leer)

### Fall 68: SGB 4 § 109
Verweis, um den es geht: „§ 44c des Fünften Buches“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Viertes Buch (IV) - Gemeinsame Vorschriften für die Sozialversicherung - (Artikel I des Gesetzes vom 23. Dezember 1976, BGBl. I S. 3845)
§ 109 Meldung der Arbeitsunfähigkeitszeiten an den Arbeitgeber
[…]  oder sonstigen Unfall oder auf den Folgen eines Arbeitsunfalls oder sonstigen Unfalls beruht.
In den Fällen, in denen die Krankenkasse die Arbeitsunfähigkeitsdaten nach § 295 Absatz 1 Satz 1 Nummer 1 des Fünften Buches für einen geringfügig beschäftigten Versicherten erhält, hat sie die Daten nach Satz 1 für die nach § 2 Absatz 1 Satz 2 des Gesetzes über den Ausgleich der Arbeitgeberaufwendungen für Entgeltfortzahlung zuständige Deutsche Rentenversicherung Knappschaft-Bahn-See ausschließlich für die Zwecke des Erstattungsverfahrens nach dem Aufwendungsausgleichsgesetz zum Abruf bereitzustellen. Arbeitgeber haben die Daten nach Satz 1 in den nach Satz 2 genannten Fällen bei der zuständigen Krankenkasse durch ein nach § 95b systemgeprüftes Programm oder eine Ausfüllhilfe abzurufen. Beauftragt der Arbeitgeber einen Dritten mit dem Abruf, darf dieser die Daten verarbeiten. Unberührt bleibt die Verpflichtung des behandelnden Arztes, dem Versicherten eine ärztliche Bescheinigung über das Bestehen der Arbeitsunfähigkeit nach § 73 Absatz 2 Satz 1 Nummer 9 des Fünften Buches in Verbindung mit § 5 Absatz 1a Satz 2 des Entgeltfortzahlungsgesetzes auszuhändigen.
(2) Der Arbeitgeber ruft ab dem 1. Juli 2028 die Daten nach Absatz 1 zu einer ärztlich festgestellten Teilarbeitsunfähigkeit nach § 44c des Fünften Buches ab und teilt seine Zustimmung zur teilweisen Arbeitsleistung des Beschäftigten und den Zeitpunkt der Arbeitsaufnahme elektronisch der Krankenkasse mit. Eine vorzeitige Beendigung der Teilarbeitsunfähigkeit durch Arbeitnehmer oder Arbeitgeber ist der Krankenkasse unverzüglich durch den Arbeitgeber zu melden. Der Beendigungszeitpunkt ist anzugeben.
(3) Die Absätze 1 und 2 gelten nicht für Beschäftigte nach den §§ 8a und 12.
(3a) Die Absätze 1 bis 3 gelten entsprechend bei Eingang der Daten nach § 301 Absatz 1 Satz 1 Nummer 3 und 7 und Absatz 4 und 4a des Fünften Buches mit der Maßgabe, dass die Meldung abweichend von Absatz 1 Satz 1 nur die Daten nach Absatz 1 Satz 1 Nummer 1 und den Beginn, die voraussichtliche Dauer und das Ende des Aufenthaltes zu enthalten hat. Für die Übermittlung der Arbeitsunfähigkeitsdaten von den Krankenhäusern und Vorsorge- und Rehabilitationseinrichtungen an die Krankenkassen werden die Dienste der Telematikinfrastruktur nach dem Fünften Buch genutzt, sobald diese zur Verfügung stehen.
(3b) Die Absätze 1 bis 3 und 3a Satz 2 gelten entsprechend bei Eingang von Arbeitsunfähigkeitsdaten, wenn sie nach § 201 Absatz 2 des Siebten Buches an die Krankenkassen übermittelt werden.
(4) Das Nähere zu den Datensätzen, zum Verfahren nach den  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5: Eine Einheit „44c“ ist nicht vorhanden. Benachbarte Einheiten: § 41, § 42, § 43, § 43a, § 43b, § 43c, § 44, § 44a, § 44b, § 45, § 46, § 47.

### Fall 69: AMG 1976 § 105
Verweis, um den es geht: „§ 22 Abs. 2 Satz 2 und Abs. 4 bis 7 und § 23 Abs. 3“

Text der Vorschrift:
Arzneimittelgesetz
§ 105 
[…] nem deutlich unterscheidenden Zusatz, der Verwechslungen mit der bisherigen Bezeichnung ausschließt, zu versehen. Nach einer Frist von sechs Monaten nach der Anzeige darf der pharmazeutische Unternehmer das Arzneimittel nur noch in der geänderten Form in den Verkehr bringen. Hat die zuständige Bundesoberbehörde für bestimmte Arzneimittel durch Auflage nach § 28 Abs. 2 Nr. 3 die Verwendung einer Packungsbeilage mit einheitlichem Wortlaut vorgeschrieben, darf das Arzneimittel bei Änderungen nach Satz 2 Nr. 2 abweichend von § 109 Abs. 2 nur mit einer Packungsbeilage nach § 11 in den Verkehr gebracht werden.
(4) Dem Antrag auf Verlängerung der Zulassung sind abweichend von § 31 Abs. 2 die Unterlagen nach § 22 Abs. 1 Nr. 1 bis 6 beizufügen. Den Zeitpunkt der Einreichung der Unterlagen nach § 22 Abs. 1 Nr. 7 bis 15, Abs. 2 Nr. 1 und Abs. 3a sowie das analytische Gutachten nach § 24 Abs. 1 bestimmt die zuständige Bundesoberbehörde im Einzelnen. Auf Anforderung der zuständigen Bundesoberbehörde sind ferner Unterlagen einzureichen, die die ausreichende biologische Verfügbarkeit der arzneilich wirksamen Bestandteile des Arzneimittels belegen, sofern das nach dem jeweiligen Stand der wissenschaftlichen Erkenntnisse erforderlich ist. Ein bewertendes Sachverständigengutachten ist beizufügen. § 22 Abs. 2 Satz 2 und Abs. 4 bis 7 und § 23 Abs. 3 finden entsprechende Anwendung. Die Unterlagen nach den Sätzen 2 bis 5 sind innerhalb von vier Monaten nach Anforderung der zuständigen Bundesoberbehörde einzureichen.
(4a) Zu dem Antrag auf Verlängerung der Zulassung nach Absatz 3 sind die Unterlagen nach § 22 Absatz 2 Satz 1 Nummer 2 und 3 sowie die Gutachten nach § 24 Abs. 1 Satz 2 Nr. 2 und 3 bis zum 1. Februar 2001 nachzureichen, soweit diese Unterlagen nicht bereits vom Antragsteller vorgelegt worden sind; § 22 Abs. 3 findet entsprechende Anwendung. Satz 1 findet keine Anwendung auf Arzneimittel, die nach einer im Homöopathischen Teil des Arzneibuches beschriebenen Verfahrenstechnik hergestellt sind. Für Vollblut, Plasma und Blutzellen menschlichen Ursprungs bedarf es abweichend von Satz 1 nicht der Unterlagen nach § 22 Absatz 2 Satz 1 Nummer 2 sowie des Gutachtens nach § 24 Abs. 1 Satz 2 Nr. 2, es sei denn, dass darin Stoffe enthalten sind, die nicht im menschlichen Körper vorkommen. Ausgenommen in den Fällen des § 109a erlischt die Zulassung, wenn die in den Sätzen 1 bis 3 genannten Unterlagen nicht fristgerecht eingereicht worden sind.
(4b) (weggefallen)
(4c) Ist das Arzneimittel nach Absatz 3 bereits in einem anderen Mitgliedstaat der Europäischen Union oder anderen Ve […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
AMG 1976 § 23: als weggefallen geführt. Text: (leer)

### Fall 70: SGB 5 § 349
Verweis, um den es geht: „§ 342 Absatz 2a, 2b und 2c“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 349 Übertragung von Daten in die elektronische Patientenakte durch weitere Zugriffsberechtigte; Anspruch der Versicherten auf Übertragung des elektronischen Medikationsplans und der elektronischen Notfalldaten in die elektronische Patientenakte
(1) Über die in § 346 Absatz 2, in den §§ 347 und 348 genannten Leistungserbringer hinaus können weitere Zugriffsberechtigte nach Maßgabe der Absätze 2 bis 4 und § 352 Daten des Versicherten in die elektronische Patientenakte übermitteln und dort speichern, soweit sie an die Telematikinfrastruktur angeschlossen sind.
(2) Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, können Daten der Anwendungsfälle gemäß § 342 Absatz 2a, 2b und 2c, Daten nach § 347 Absatz 2 Satz 1 Nummer 1 bis 4 sowie Daten nach § 341 Absatz 2 Nummer 1 Buchstabe b und c und Nummer 10 und 11 in die elektronische Patientenakte übermitteln und dort speichern, soweit diese Daten im Rahmen der konkreten aktuellen Behandlung des Versicherten durch die Zugriffsberechtigten erhoben und elektronisch verarbeitet werden. Darüber hinaus können die Zugriffsberechtigten die Daten nach Satz 1 aus vorangegangenen Behandlungen in die elektronische Patientenakte übermitteln und dort speichern, soweit diese durch den Zugriffsberechtigten erhoben und elektronisch verarbeitet wurden und das aus Sicht des Zugriffsberechtigten für die Versorgung des Versicherten erforderlich ist. Eine Übermittlung und Speicherung der Daten nach den Sätzen 1 und 2 ist nur zulässig, soweit der Versicherte dem Zugriff der Leistungserbringer nach Satz 1 auf die Daten in der elektronischen Patientenakte insgesamt gemäß § 353 Absatz 2 nicht widersprochen hat. Die Zugriffsberechtigten haben die Versicherten darüber zu informieren, welche Daten in die elektronische Patientenakte übermittelt und dort gespeichert werden sollten. Erklärt der Versicherte daraufhin seinen Widerspruch, so hat der Zugriffsberechtigte nach Satz 1 diesen nachprüfbar in seiner Behandlungsdokumentation zu protokollieren. Die Übermittlung und Speicherung der Daten nach den Sätzen 1 und 2 ist nur zulässig, soweit andere Rechtsvorschriften der Übermittlung und Speicherung nicht entgegenstehen. § 347 Absatz 1 Satz 3 bis 6 gilt entsprechend.
(3) Zugriffsberechtigte nach § 352 Satz 1 Nummer 1 bis 15 und 19, auch in Verbindung mit Satz 2, haben auf Verlangen der Versicherten Daten der Versicherten nach § 341 Absatz 2 Nummer 1 bis 5, 10 bis 14 und 16 in die elektronische Patientenakte zu übermitteln und dort zu speichern, soweit diese Daten im Rahmen der konkreten aktuellen Behandlung des Versicherten durch diese Zugriffsberechtigten erhoben und elektronisch verarbeitet werden. Eine Übermittlung und Speicherung der Daten nach Satz 1 ist nur zulässig, soweit der Versicherte abweichend von § 339 Absatz 1 in die Übermittlung u […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 5 § 342 Angebot und Nutzung der elektronischen Patientenakte: Text vorhanden, Beginn: (1) Die Krankenkassen sind bis zum 14. Januar 2025 verpflichtet, jedem Versicherten auf Antrag und mit seiner Einwilligung eine nach § 325 Absatz 1 von der Gesellschaft für Telematik zugelassene elektronische Patientenakte zur Verfügung zu stellen, die den Anforderungen gemäß Absatz 2 Nummer 1 Buchstabe a bis f und n b […] Absatz 2b: (2b) Das Bundesministerium für Gesundheit wird ermächtigt, durch Rechtsverordnung mit Zustimmung des Bundesrates das Nähere zu Umfang und Nutzung der Anwendungsfälle der elektronischen Patientenakte, die Fristen für die Umsetzung der Vorgaben in Absatz 2a Numm

### Fall 71: AusglMechV 2015 § 14
Verweis, um den es geht: „§ 79 Absatz 3 des Erneuerbare-Energien-Gesetzes“

Text der Vorschrift:
Erneuerbare-Energien-Verordnung
§ 14 Subdelegation an das Umweltbundesamt
(1) Das Umweltbundesamt wird ermächtigt, durch Rechtsverordnung im Einvernehmen mit dem Bundesministerium für Wirtschaft und Klimaschutz und dem Bundesministerium für Umwelt, Naturschutz, nukleare Sicherheit und Verbraucherschutz
1. weitere Anforderungen an den Inhalt, die Gültigkeitsdauer und die Form der Herkunftsnachweise und der Regionalnachweise sowie die verwendeten Datenformate und Schnittstellen zu anderen informationstechnischen Systemen festzulegen,
2. Anforderungen zu regeln an
a) die Ausstellung, Übertragung, Entwertung und Verwendung von Herkunftsnachweisen und Regionalnachweisen und
b) die Anerkennung von Herkunftsnachweisen für Strom aus erneuerbaren Energien aus dem Ausland nach § 79 Absatz 3 des Erneuerbare-Energien-Gesetzes,
3. Voraussetzungen für die vorläufige oder dauerhafte Sperrung von Konten und den Ausschluss von Kontoinhabern von der Nutzung des Herkunftsnachweisregisters und des Regionalnachweisregisters festzulegen,
4. das Verfahren für die Ausstellung, Anerkennung, Übertragung, Entwertung und Verwendung von Herkunftsnachweisen und die Ausstellung, Übertragung, Entwertung und Verwendung von Regionalnachweisen zu regeln sowie festzulegen, wie Antragsteller dabei die Einhaltung der Anforderungen nach Nummer 2 nachweisen müssen,
5. die weitere Ausgestaltung des Herkunftsnachweisregisters und des Regionalnachweisregisters zu regeln sowie festzulegen, welche Angaben an das Herkunftsnachweisregister und das Regionalnachweisregister übermittelt werden müssen, wer zur Übermittlung verpflichtet ist und in welchem Umfang Netzbetreiber vom Umweltbundesamt Auskunft über die Ausstellung, Übertragung und Entwertung von Regionalnachweisen verlangen können; dies schließt Regelungen zum Schutz personenbezogener Daten ein, in denen Art, Umfang und Zweck der Speicherung sowie Löschungsfristen festgelegt werden müssen,
6. im Anwendungsbereich von § 79a Absatz 6 des Erneuerbare-Energien-Gesetzes zu regeln und zu veröffentlichen, welche Postleitzahlengebiete jeweils eine Region für die regionale Grünstromkennzeichnung um ein oder mehrere Postleitzahlengebiete, in denen Strom verbraucht wird, bilden,
7. für Strom aus Anlagen außerhalb des Bundesgebiets, die einen Zuschlag in einer Ausschreibung nach § 5 Absatz 2 Satz 2 des Erneuerbare-Energien-Gesetzes erhalten haben:
a) zu bestimmen, welche Gebiete in den betreffenden Staaten von der jeweiligen Region für die regionale Grünstromkennzeichnung nach § 79a Absatz 6 des Erneuerbare-Energien-Gesetzes umfasst sind und die Veröffentlichung dieser Gebiete zu regeln,
b) Anforderungen zu regeln an die Ausstel […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EEG 2014 § 79 Herkunftsnachweise: Text vorhanden, Beginn: (1) Das Umweltbundesamt
1. stellt Anlagenbetreibern auf Antrag Herkunftsnachweise für Strom aus erneuerbaren Energien aus, für den keine Zahlung nach § 19 oder § 50 in Anspruch genommen wird,
2. überträgt auf Antrag Herkunftsnachweise und
3. entwertet Herkunftsnachweise.
(2) Ausstellung, Übertragung und Entwertung erfo […] Absatz 3: (3) Für Strom aus erneuerbaren Energien, der außerhalb des Bundesgebiets erzeugt worden ist, erkennt das Umweltbundesamt auf Antrag nach Maßgabe der Erneuerbare-Energien-Verordnung ausländische Herkunftsnachweise an. Ausländische Herkunftsnachweise können nur 

### Fall 72: EnSTransV Anlage
Verweis, um den es geht: „§ 53a Absatz 6 des Energiesteuergesetzes“

Text der Vorschrift:
Energiesteuer- und Stromsteuer-Transparenzverordnung
Anlage (zu § 2 Absatz 1)
(Fundstelle: BGBl. 2025 I Nr. 340, 33 – 34)
Steuerbegünstigungen im Sinne dieser Verordnung sind
1. die Steuerbefreiungen nach
a) § 28 Absatz 2 des Energiesteuergesetzes,
b) § 9 Absatz 1 Nummer 1 des Stromsteuergesetzes und
c) § 9 Absatz 1 Nummer 3 des Stromsteuergesetzes;
2. die Steuerermäßigungen nach
a) den §§ 3 und 3a des Energiesteuergesetzes,
b) § 9 Absatz 2 des Stromsteuergesetzes und
c) § 9 Absatz 3 des Stromsteuergesetzes;
3. die Steuerentlastungen nach
a) § 47a des Energiesteuergesetzes,
b) § 53a Absatz 1 und 4 des Energiesteuergesetzes,
c) § 53a Absatz 6 des Energiesteuergesetzes,
d) § 54 des Energiesteuergesetzes,
e) § 55 des Energiesteuergesetzes,
f) § 56 des Energiesteuergesetzes,
g) § 57 des Energiesteuergesetzes,
h) § 9b des Stromsteuergesetzes,
i) § 9c des Stromsteuergesetzes,
j) § 10 des Stromsteuergesetzes,
k) § 12c der Stromsteuer-Durchführungsverordnung,
l) § 12d der Stromsteuer-Durchführungsverordnung und
m) § 14a der Stromsteuer-Durchführungsverordnung.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EnergieStG § 53a Steuerentlastung für die gekoppelte Erzeugung von Kraft und Wärme: Text vorhanden, Beginn: (1) Vorbehaltlich des § 53 wird eine teilweise Steuerentlastung auf Antrag gewährt für Energieerzeugnisse, die nachweislich nach § 2 Absatz 1 Nummer 9 und 10, Absatz 3 Satz 1 oder Absatz 4a versteuert worden sind und die zur gekoppelten Erzeugung von Kraft und Wärme in ortsfesten Anlagen mit einem Monats- oder Jahresnu […] Absatz 6: (6) (weggefallen)
