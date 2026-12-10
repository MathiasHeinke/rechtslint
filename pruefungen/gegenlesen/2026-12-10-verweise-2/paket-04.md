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

### Fall 25: SGB 5 § 280
Verweis, um den es geht: „§ 171e sowie § 12 Absatz 1 und 1a der Sozialversicherungs-Rechnungsverordnung“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Fünftes Buch (V) - Gesetzliche Krankenversicherung - (Artikel 1 des Gesetzes v. 20. Dezember 1988, BGBl. I S. 2477)
§ 280 Finanzierung, Haushalt, Aufsicht
[…] erden dem Medizinischen Dienst Aufgaben übertragen, die die Prüfung von Ansprüchen gegenüber anderen Stellen betreffen, die nicht zur Leistung der Umlage nach Absatz 1 Satz 1 verpflichtet sind, sind ihm die hierdurch entstehenden Kosten von diesen Stellen zu erstatten.
(3) Für das Haushalts- und Rechnungswesen einschließlich der Statistiken gelten die §§ 67 bis 70 Absatz 1 des Vierten Buches, § 72 Absatz 1 und 2 Satz 1 erster Halbsatz des Vierten Buches, § 73 Absatz 1, 2 Satz 1 erster Halbsatz und Absatz 3 des Vierten Buches, die §§ 74 bis 76 Absatz 1 und 2 des Vierten Buches, § 77 Absatz 1 Satz 1 und 2 des Vierten Buches und § 79 Absatz 1 und 2 in Verbindung mit Absatz 3a des Vierten Buches sowie die auf Grund des § 78 des Vierten Buches erlassenen Rechtsverordnungen entsprechend. Der Haushaltsplan bedarf der Genehmigung der Aufsichtsbehörde; der vom Vorstand aufgestellte Haushaltsplan ist der Aufsichtsbehörde spätestens am 1. Oktober vor Beginn des Kalenderjahres, für das er gelten soll, vorzulegen. Die Aufsichtsbehörde kann die Genehmigung auch für einzelne Ansätze versagen, soweit der Haushaltsplan gegen Gesetz oder sonstiges für den Medizinischen Dienst geltendes Recht verstößt. Für die Bildung von Rückstellungen und Deckungskapital von Altersversorgungsverpflichtungen gilt § 171e sowie § 12 Absatz 1 und 1a der Sozialversicherungs-Rechnungsverordnung entsprechend. Für das Vermögen gelten die §§ 80 bis 86 des Vierten Buches sowie § 220 Absatz 1 Satz 2 entsprechend.
(4) Der Medizinische Dienst untersteht der Aufsicht der für die Sozialversicherung zuständigen obersten Verwaltungsbehörde des Landes, in dem er seinen Sitz hat. Die Aufsicht erstreckt sich auf die Beachtung von Gesetzen und sonstigem Recht. Die §§ 88 und 89 des Vierten Buches sowie § 274 gelten entsprechend. § 275 Absatz 5 ist zu beachten. […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SVRV 1999: Eine Einheit „171e“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 26: SeeZustBV § 1
Verweis, um den es geht: „Absätzen 3, 5 und 6 dieses Artikels“

Text der Vorschrift:
Zuständigkeitsbezeichnungs-Verordnung See
§ 1 
Seewärts der Begrenzung des deutschen Küstenmeeres sind die Beamten der Bundespolizei sowie, soweit sie im deutschen Küstenmeer zuständig sind, die Beamten des Zollgrenz- und des Zollfahndungsdienstes zur Durchführung der Maßnahmen nach der Strafprozeßordnung zuständig bei
1. Taten, die auf Schiffen begangen worden sind, die berechtigt sind, die Bundesflagge zu führen;
2. folgenden Taten, die auf anderen als den in Nummer 1 genannten Schiffen begangen worden sind, die nicht völkerrechtliche Immunität im Sinne der Artikel 95 und 96 des Seerechtsübereinkommens der Vereinten Nationen von 1982 (BGBl. 1994 II S. 1798, 1799) genießen,
a) Seeräuberei,
b) Sklavenhandel,
c) Einsatz von Schiffen in der Ostsee zu unerlaubtem Verkehr mit Alkohol im Rahmen des Abkommens zur Bekämpfung des Alkoholschmuggels vom 19. August 1925 (RGBl. 1926 II S. 220),
d) Benutzung von Schiffen zu unerlaubtem Verkehr mit Suchtstoffen und psychotropen Stoffen auf See im Rahmen des Suchtstoffübereinkommens vom 20. Dezember 1988 (BGBl. 1993 II S. 1136),
e) auf Schiffen begangenen Verstößen im Sinne des Artikels 220 Abs. 3 des Seerechtsübereinkommens der Vereinten Nationen von 1982 in der deutschen ausschließlichen Wirtschaftszone hinsichtlich der nach den Absätzen 3, 5 und 6 dieses Artikels zulässigen Maßnahmen,
f) Benutzung von Schiffen zur Schleusung von Migranten auf dem Seeweg im Rahmen des Zusatzprotokolls vom 15. November 2000 gegen die Schleusung von Migranten auf dem Land-, See- und Luftweg zum Übereinkommen der Vereinten Nationen vom 15. November 2000 gegen die grenzüberschreitende organisierte Kriminalität (BGBl. 2005 II S. 954, 1007; 2007 II S. 1348);
3. in Nummer 2 genannten Schiffen auch zur Erledigung von Ersuchen wegen anderer Taten um die Leistung von Rechtshilfe in Strafsachen, um die die zuständigen Behörden des Flaggenstaates ersucht haben, auf Grund sonstiger völkerrechtlicher Vereinbarungen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SeeZustBV § 1 : Text vorhanden, Beginn: Seewärts der Begrenzung des deutschen Küstenmeeres sind die Beamten der Bundespolizei sowie, soweit sie im deutschen Küstenmeer zuständig sind, die Beamten des Zollgrenz- und des Zollfahndungsdienstes zur Durchführung der Maßnahmen nach der Strafprozeßordnung zuständig bei
1. Taten, die auf Schiffen begangen worden sin […] Einen nummerierten Absatz 6 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 27: AFG§116G Art 3
Verweis, um den es geht: „§ 13 Abs. 1 des Dritten Überleitungsgesetzes“

Text der Vorschrift:
Gesetz zur Sicherung der Neutralität der Bundesanstalt für Arbeit bei Arbeitskämpfen
Art 3 Berlin-Klausel
Dieses Gesetz gilt nach Maßgabe des § 13 Abs. 1 des Dritten Überleitungsgesetzes auch im Land Berlin.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ÜblG 3: Eine Einheit „13“ ist nicht vorhanden. Benachbarte Einheiten: § 16.

### Fall 28: BSIG 2025 § 66
Verweis, um den es geht: „Absatz 4“

Text der Vorschrift:
BSI-Gesetz
§ 66 Notifizierung und Akkreditierung
(1) Das Bundesamt ist die notifizierende Behörde gemäß der Verordnung (EU) 2024/2847.
(2) Die Bewertung und Überwachung von Konformitätsbewertungsstellen gemäß der Verordnung (EU) 2024/2847 obliegt der nationalen Akkreditierungsstelle im Sinne und im Einklang mit der Verordnung (EG) Nr. 765/2008. Die Akkreditierung kann unter Bedingungen oder Auflagen erteilt werden. Sie kann befristet oder mit dem Vorbehalt des Widerrufs erteilt sowie auch nachträglich um Auflagen ergänzt werden.
(3) Das Bundesamt kann abweichend von Absatz 2 die Bewertung von Konformitätsbewertungsstellen selbst durchführen, sofern an der Notifizierung der Konformitätsbewertungsstellen ein öffentliches Interesse besteht. In diesen Fällen obliegt dem Bundesamt auch die Überwachung dieser Konformitätsbewertungsstellen. § 3 Absatz 1 des Akkreditierungsstellengesetzes gilt entsprechend.
(4) Hat das Bundesamt aufgrund der Bewertung nach Absatz 2, belegt durch die Vorlage einer Akkreditierungsurkunde, oder aufgrund eigener Bewertung nach Absatz 3 festgestellt, dass eine Konformitätsbewertungsstelle die Anforderungen nach Artikel 39 der Verordnung (EU) 2024/2847 erfüllt, so erteilt sie dieser die Befugnis, Konformitätsbewertungen vorzunehmen und notifiziert diese nach Artikel 35 Absatz 1 der Verordnung (EU) 2024/2847 der Kommission und den anderen Mitgliedstaaten.
(5) Die Befugnis nach Absatz 4 kann unter Bedingungen oder Auflagen erteilt werden. Sie kann befristet oder mit dem Vorbehalt des Widerrufs erteilt werden sowie auch nachträglich um Auflagen ergänzt werden. Die Befugnis ist unter der aufschiebenden Bedingung zu erteilen, dass weder die Europäische Kommission noch ein anderer Mitgliedstaat Einwände nach Artikel 43 Absatz 5 der Verordnung (EU) 2024/2847 gegen die Notifizierung erheben.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BSIG 2025 § 66 Anwendungsbestimmungen und Übergangsregelung: Text vorhanden, Beginn: § 2 Nummer 22 und 24 sowie § 33 Absatz 2 und 5 sind erst anzuwenden, wenn eine Rechtsverordnung auf der Grundlage des § 4 Absatz 3 und § 5 Absatz 1 des KRITIS-Dachgesetzes in Kraft getreten ist. Bis zum Inkrafttreten dieser Rechtsverordnung sind § 2 Nummer 22 und 24 sowie § 33 Absatz 2 in der bis einschließlich 16. Mär […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 29: PrüfbV 2015 § 14
Verweis, um den es geht: „Anlagen 12 und 13 der Finanz- und Risikotragfähigkeitsinformationenverordnung“

Text der Vorschrift:
Prüfungsberichtsverordnung
§ 14 Zinsänderungsrisiken im Anlagebuch
(1) Es ist zu beurteilen, ob die vom Institut getroffenen Vorkehrungen zur ordnungsgemäßen Ermittlung der Auswirkungen einer nach § 25a Absatz 2 Satz 1 des Kreditwesengesetzes vorgegebenen plötzlichen und unerwarteten Zinsänderung sowie zur Handhabung der Meldepflicht gemäß den Positionen 378 bis 430 der Anlagen 12 und 13 der Finanz- und Risikotragfähigkeitsinformationenverordnung angemessen sind. Dabei ist insbesondere auf Änderungen gegenüber dem letzten Berichtszeitraum einzugehen.
(2) Die Höhe des potenziellen Verlustes gemäß der vorgegebenen Zinsänderung nach § 25a Absatz 2 Satz 1 des Kreditwesengesetzes zum letzten Berechnungszeitpunkt sowie die angewandte Berechnungsmethodik sind darzustellen.
(3) Die Absätze 1 und 2 sind auf Wohnungsunternehmen mit Spareinrichtung nicht anzuwenden.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
FinaV Anlage 12: als weggefallen geführt. Text: (leer)

### Fall 30: FrühV § 6a
Verweis, um den es geht: „§ 5 Absatz 2“

Text der Vorschrift:
Frühförderungsverordnung
§ 6a Weitere Leistungen
Weitere Leistungen der Komplexleistung Frühförderung sind insbesondere
1. die Beratung, Unterstützung und Begleitung der Erziehungsberechtigten als medizinisch-therapeutische Leistung nach § 5 Absatz 2,
2. offene, niedrigschwellige Beratungsangebote für Eltern, die ein Entwicklungsrisiko bei ihrem Kind vermuten. Dieses Beratungsangebot soll vor der Einleitung der Eingangsdiagnostik in Anspruch genommen werden können,
3. Leistungen zur Sicherstellung der Interdisziplinarität; diese sind insbesondere:
a) Durchführung regelmäßiger interdisziplinärer Team- und Fallbesprechungen, auch der im Wege der Kooperation eingebundenen Mitarbeiter,
b) die Dokumentation von Daten und Befunden,
c) die Abstimmung und der Austausch mit anderen, das Kind betreuenden Institutionen,
d) Fortbildung und Supervision,
4. mobil aufsuchende Hilfen für die Erbringung heilpädagogischer und medizinisch-therapeutischer Leistungen außerhalb von interdisziplinären Frühförderstellen, nach Landesrecht zugelassenen Einrichtungen mit vergleichbarem interdisziplinärem Förder-, Behandlungs- und Beratungsspektrum und sozialpädiatrischen Zentren.
Für die mobile Form der Frühförderung kann es sowohl fachliche als auch organisatorische Gründe geben, etwa unzumutbare Anfahrtswege in ländlichen Gegenden. Eine medizinische Indikation ist somit nicht die notwendige Voraussetzung für die mobile Erbringung der Komplexleistung Frühförderung.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
FrühV § 5 Leistungen zur medizinischen Rehabilitation: Text vorhanden, Beginn: (1) Die im Rahmen von Leistungen zur medizinischen Rehabilitation nach § 46 des Neunten Buches Sozialgesetzbuch zur Früherkennung und Frühförderung zu erbringenden medizinischen Leistungen umfassen insbesondere
1. ärztliche Behandlung einschließlich der zur Früherkennung und Diagnostik erforderlichen ärztlichen Tätigke […] Absatz 2: (2) Die Leistungen nach Absatz 1 umfassen auch die Beratung der Erziehungsberechtigten, insbesondere
1. das Erstgespräch,
2. anamnestische Gespräche mit Eltern und anderen Bezugspersonen,
3. die Vermittlung der Diagnose,
4. Erörterung und Beratung des Förder- 

### Fall 31: AKG § 111
Verweis, um den es geht: „§ 14 des Dritten Überleitungsgesetzes“

Text der Vorschrift:
Allgemeines Kriegsfolgengesetz
§ 111 Berlin-Klausel
Dieses Gesetz gilt nach Maßgabe der §§ 12, 13 Abs. 1 des Dritten Überleitungsgesetzes vom 4. Januar 1952 (Bundesgesetzbl. I S. 1) auch in Berlin (West). Rechtsverordnungen, die auf Grund dieses Gesetzes erlassen werden, gelten in Berlin (West) nach § 14 des Dritten Überleitungsgesetzes.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ÜblG 3: Eine Einheit „14“ ist nicht vorhanden. Benachbarte Einheiten: § 16, §§ 17 bis 20.

### Fall 32: VVG 2008 § 7
Verweis, um den es geht: „Absätze 1 bis 4“

Text der Vorschrift:
Versicherungsvertragsgesetz
§ 7 Information des Versicherungsnehmers; Verordnungsermächtigung
[…]  2011/83/EU in der Fassung vom 28. Februar 2024,
3. die vorgeschriebenen Angaben nach der Richtlinie (EU) 2016/97 in der Fassung vom 5. Dezember 2023,
4. die technischen Durchführungsstandards, die die Europäische Aufsichtsbehörde für das Versicherungswesen und die betriebliche Altersversorgung nach der Richtlinie (EU) 2016/97 in der Fassung vom 5. Dezember 2023 erarbeitet und die von der Kommission der Europäischen Union nach Artikel 15 der Verordnung (EU) Nr. 1094/2010 in der Fassung vom 27. November 2024 erlassen worden sind, und
5. die delegierten Rechtsakte, die von der Kommission nach Artikel 29 Absatz 4 Buchstabe b und Artikel 30 Absatz 6 der Richtlinie (EU) 2016/97 in der Fassung vom 5. Dezember 2023, jeweils in Verbindung mit Artikel 38 der Richtlinie (EU) 2016/97 in der Fassung vom 5. Dezember 2023, erlassen worden sind.
(4) In der Rechtsverordnung nach Absatz 2 ist ferner zu bestimmen, was der Versicherer während der Laufzeit des Vertrags in Textform mitteilen muss; dies gilt insbesondere bei Änderungen früherer Informationen, ferner bei der Krankenversicherung bei Prämienerhöhungen und hinsichtlich der Möglichkeit eines Tarifwechsels sowie bei der Lebensversicherung mit Überschussbeteiligung hinsichtlich der Entwicklung der Ansprüche des Versicherungsnehmers.
(5) Die Absätze 1 bis 4 sind auf Versicherungsverträge über ein Großrisiko im Sinn des § 210 Absatz 2 nicht anzuwenden. Ist bei einem solchen Vertrag der Versicherungsnehmer eine natürliche Person, hat ihm der Versicherer vor Vertragsschluss das anwendbare Recht und die zuständige Aufsichtsbehörde in Textform mitzuteilen. […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
VVG 2008 § 7 Information des Versicherungsnehmers; Verordnungsermächtigung: Text vorhanden, Beginn: (1) Der Versicherer hat dem Versicherungsnehmer rechtzeitig vor Abgabe von dessen Vertragserklärung seine Vertragsbestimmungen einschließlich der Allgemeinen Versicherungsbedingungen sowie die in einer Rechtsverordnung nach Absatz 2 bestimmten Informationen in Textform mitzuteilen. Die Mitteilungen sind in einer dem ei […] Absatz 4: (4) In der Rechtsverordnung nach Absatz 2 ist ferner zu bestimmen, was der Versicherer während der Laufzeit des Vertrags in Textform mitteilen muss; dies gilt insbesondere bei Änderungen früherer Informationen, ferner bei der Krankenversicherung bei Prämienerh
