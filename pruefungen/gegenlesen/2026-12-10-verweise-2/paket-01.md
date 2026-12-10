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

### Fall 1: BBesG Anlage IV
Verweis, um den es geht: „§ 20 Absatz 2 Satz 2, § 32 Satz 2, § 37 Satz 2“

Text der Vorschrift:
Bundesbesoldungsgesetz
Anlage IV (zu § 20 Absatz 2 Satz 2, § 32 Satz 2, § 37 Satz 2) Gültig ab 1. März 2024
(Fundstelle: BGBl. 2023 I Nr. 414, S. 14 – 15)
Grundgehalt
1. Bundesbesoldungsordnung A
Besol- dungs- gruppe | Grundgehalt (Monatsbetrag in Euro)
Stufe 1 | Stufe 2 | Stufe 3 | Stufe 4 | Stufe 5 | Stufe 6 | Stufe 7 | Stufe 8
A 3 | 2 706,99 | 2 763,31 | 2 819,66 | 2 865,01 | 2 910,36 | 2 955,72 | 3 001,08 | 3 046,42
A 4 | 2 759,23 | 2 826,55 | 2 893,88 | 2 947,47 | 3 001,08 | 3 054,68 | 3 108,26 | 3 157,76
A 5 | 2 778,44 | 2 862,26 | 2 929,59 | 2 995,58 | 3 061,57 | 3 128,91 | 3 194,84 | 3 259,46
A 6 | 2 833,40 | 2 931,00 | 3 029,92 | 3 105,51 | 3 183,86 | 3 259,46 | 3 343,26 | 3 416,11
A 7 | 2 963,97 | 3 050,57 | 3 164,65 | 3 281,42 | 3 395,49 | 3 510,94 | 3 597,53 | 3 684,10
A 8 | 3 123,39 | 3 227,85 | 3 374,87 | 3 523,33 | 3 671,73 | 3 774,80 | 3 879,24 | 3 982,32
A 9 | 3 354,26 | 3 457,34 | 3 619,52 | 3 784,42 | 3 946,56 | 4 056,80 | 4 171,47 | 4 283,30
A 10 | 3 575,51 | 3 717,07 | 3 921,86 | 4 127,55 | 4 337,08 | 4 482,89 | 4 628,67 | 4 774,53
A 11 | 4 056,80 | 4 273,37 | 4 488,54 | 4 705,13 | 4 853,76 | 5 002,40 | 5 151,04 | 5 299,72
A 12 | 4 334,26 | 4 590,49 | 4 848,12 | 5 104,32 | 5 282,70 | 5 458,23 | 5 635,18 | 5 814,97
A 13 | 5 046,30 | 5 286,94 | 5 526,17 | 5 766,83 | 5 932,45 | 6 099,51 | 6 265,11 | 6 427,89
A 14 | 5 183,60 | 5 493,61 | 5 805,05 | 6 115,06 | 6 328,80 | 6 544,01 | 6 757,73 | 6 972,92
A 15 | 6 289,17 | 6 569,48 | 6 783,22 | 6 997,00 | 7 210,74 | 7 423,08 | 7 635,43 | 7 846,32
A 16 | 6 916,29 | 7 241,90 | 7 488,19 | 7 734,52 | 7 979,41 | 8 227,16 | 8 473,46 | 8 716,97
Erhöhungsbeträge für die Besoldungsgruppen A 5, A 6, A 9 und A 10
Das Grundgehalt erhöht sich in den Besoldungsgruppen A 5 und A 6
– für Beamte des mittleren Dienstes sowie
– für Soldaten in der Laufbahngruppe der Unteroffiziere sowie für Fahnenjunker und Seekadetten
um 25,15 Euro.
Es erhöht sich in den Besoldungsgruppen A 9 und A 10
– für Beamte des gehobenen Dienstes sowie
– für Offiziere
um 10,97 Euro.
Beträge für die weggefallene Besoldungsgruppe A 2
Die Beträge für die weggefallene Besoldungsgruppe A 2 macht das Bundesministerium des Innern und für Heimat im Bundesgesetzblatt bekannt.
2. Bundesbesoldungsordnung B
Besoldungsgruppe | Grundgehalt (Monatsbetrag in Euro)
B 1 | 7 846,32
B 2 | 9 080,76
B 3 | 9 603,10
B 4 | 10 149,51
B 5 | 10 776,64
B 6 | 11 372,63
B 7 | 11 947,35
B 8 | 12 548,95
B 9 | 13 294,99
B 10 | 15 612,33
B 11 | 16 084,36
3. Bundesbesoldungsordnung W
Besoldungsgruppe | Grundgehalt (Monatsbetrag in Euro)
W 1 | 5 524,76
| Stufe 1 | Stufe 2 | Stufe 3
W 2 | 6 812,67 | 7 201,04 | 7 589,39
W 3 | 7 589,39 | 8 107,20 | 8 625,02
4. Bundesbesoldungsordnu […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BBesG § 20 Bundesbesoldungsordnungen A und B: Text vorhanden, Beginn: Die Ämter der Beamten und Soldaten und die Zuordnung der Ämter entsprechend ihrer Wertigkeit zu den Besoldungsgruppen sind in Anlage I Bundesbesoldungsordnungen A und B geregelt. Die Grundgehälter der Besoldungsgruppen sind in Anlage IV ausgewiesen. Einen nummerierten Absatz 2 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 2: RAG 8 § 6
Verweis, um den es geht: „§§ 1278, 1279 der Reichsversicherungsordnung“

Text der Vorschrift:
Achtes Rentenanpassungsgesetz
§ 6 
(1) Bei Renten aus der Rentenversicherung der Arbeiter und der Rentenversicherung der Angestellten, die nach § 4 angepaßt werden, findet Artikel 2 § 34 des Arbeiterrentenversicherungs-Neuregelungsgesetzes oder Artikel 2 § 33 des Angestelltenversicherungs-Neuregelungsgesetzes unter Zugrundelegung der Werte nach § 3 Abs. 2 Anwendung.
(2) Versichertenrenten der knappschaftlichen Rentenversicherung ohne Kinderzuschuß und ohne Leistungszuschlag, die nach § 4 angepaßt werden, dürfen die für den Versicherten maßgebende Rentenbemessungsgrundlage nicht übersteigen. Satz 1 gilt bei Hinterbliebenenrenten mit der Maßgabe, daß an die Stelle der für den Versicherten maßgebenden Rentenbemessungsgrundlage bei den Renten nach den §§ 64, 65, 66 des Reichsknappschaftsgesetzes sechs Zehntel, bei Renten an Halbwaisen ein Zehntel und bei Renten an Vollwaisen ein Fünftel der für den Versicherten maßgebenden Rentenbemessungsgrundlage tritt.
(3) Versichertenrenten - ohne Kinderzuschuß und ohne Leistungszuschlag - sowie Hinterbliebenenrenten aus Versicherungsfällen nach dem 31. Dezember 1956, die mit einer Rente aus der gesetzlichen Unfallversicherung zusammentreffen und nach § 4 angepaßt werden, dürfen zusammen die in den §§ 1278, 1279 der Reichsversicherungsordnung, §§ 55, 56 des Angestelltenversicherungsgesetzes oder die in den §§ 75, 76 des Reichsknappschaftsgesetzes genannten Grenzbeträge, die bei einer Berechnung der Renten nach § 2 zu berücksichtigen sind, nicht überschreiten. Satz 1 gilt auch für Renten aus Versicherungsfällen vor dem 1. Januar 1957, wenn Leistungen oder Leistungsanteile aus der knappschaftlichen Rentenversicherung zu gewähren sind.
(4) Die übrigen Renten aus Versicherungsfällen vor dem 1. Januar 1957, die mit einer Rente aus der gesetzlichen Unfallversicherung zusammentreffen und nach § 4 angepaßt werden, dürfen zusammen die in den §§ 1278, 1279 der Reichsversicherungsordnung oder die in den §§ 55, 56 des Angestelltenversicherungsgesetzes genannten Grenzbeträge, die bei der Berechnung der Rente nach § 3 zu berücksichtigen sind, nicht überschreiten.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RVO: Eine Einheit „1278“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 3: FlüHG § 22a
Verweis, um den es geht: „§ 20 Abs. 2 des Flüchtlingshilfegesetzes“

Text der Vorschrift:
Flüchtlingshilfegesetz
§ 22a Übergangsvorschriften
Ansprüche nach § 20 Abs. 2 des Flüchtlingshilfegesetzes, die den Berechtigten vor dem 31. Juli 1992 zustehen, können noch bis zum 31. Juli 1995 geltend gemacht werden.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
FlüHG: Eine Einheit „20“ ist nicht vorhanden. Benachbarte Einheiten: §§ 17 bis 20a, § 21, § 22, § 22a, § 23.

### Fall 4: UmstBauSparkV § 23
Verweis, um den es geht: „§ 14 des Dritten Überleitungsgesetzes“

Text der Vorschrift:
Verordnung über die Umstellungsrechnung der Bausparkassen aus Anlaß der Neuordnung des Geldwesens
§ 23 Berlin-Klausel
Diese Verordnung gilt nach § 14 des Dritten Überleitungsgesetzes vom 4. Januar 1952 (Bundesgesetzbl. I S. 1) in Verbindung mit § 9 des Gesetzes über den Erlaß von Rechtsverordnungen auf dem Gebiet der Neuordnung des Geldwesens und über die Neufestsetzung des Nennkapitals von Geldinstituten in der Rechtsform von Kapitalgesellschaften vom 21. April 1953 (Bundesgesetzbl. I S. 127) im Land Berlin mit folgenden Maßgaben:
1. § 1 Abs. 2 und 3 sind in folgender Fassung anzuwenden:"(2) Soweit Absatz 1 nicht entgegensteht, dürfen Bausparkassen ihre Aktiven und ihre Passiven in der Umstellungsrechnung in den nach den Vorschriften des D-Markbilanzgesetzes des Landes Berlin zulässigen Grenzen bewerten. Bausparkassen, die eine Ausgleichsforderung nicht in Anspruch nehmen und bei der Bewertung von den Vorschriften des Absatzes 1 abweichen, haben dies in dem der Aufsichtsbehörde nach Artikel 6 Abs. 1b der Durchführungsbestimmung Nr. 7 zur Vierten Verordnung zur Neuordnung des Geldwesens (Umstellungsergänzungsverordnung) einzureichenden Bericht zu erläutern.(3) Auf Bausparkassen, die eine Ausgleichsforderung nicht in Anspruch nehmen, findet § 75 des D-Markbilanzgesetzes des Landes Berlin mit der Maßgabe Anwendung, daß an die Stelle der Wertansätze nach den Grundsätzen des D-Markbilanzgesetzes des Landes Berlin die nach Absatz 1 sich ergebenden Wertansätze treten."§ 1 Abs. 4 findet keine Anwendung.
2. § 20 Abs. 2 ist in folgender Fassung anzuwenden:"(2) Sind die Voraussetzungen des Absatzes 1 gegeben, so muß die Umstellungsrechnung berichtigt werden, wenn die Berichtigung eine Verminderung der Ausgleichsforderung zur Folge hat. Sie darf berichtigt werden, wenn die Berichtigung eine Erhöhung der Ausgleichsforderung zur Folge hat."
3. Es treten
a) in § 6 Abs. 3 und 4, §§ 7, 9 Abs. 3, § 12 Abs. 9 und § 19 Abs. 1, 2 und 4 an die Stelle der Worte "20. Juni 1948" die Worte "24. Juni 1948",
b) in §§ 2, 3, 6 Abs. 4, 6 und 7, §§ 7, 9 Abs. 2, §§ 10, 11 Abs. 1, § 12 Abs. 1, 2, 6, 8, 11 und 13 und § 19 Abs. 1 und 4 an die Stelle der Worte "21. Juni 1948" die Worte "25. Juni 1948",
c) in § 12 Abs. 4, 6 und 8 und § 13 Abs. 2 Nr. 1 Satz 1 und Nr. 2 an die Stelle der Worte "§ 1 Abs. 2 der Achtunddreißigsten Durchführungsverordnung zum Umstellungsgesetz" die Worte "Artikel 8 Abs. 1 A Buchstabe c der Durchführungsbestimmung Nr. 7 zur Vierten Verordnung zur Neuordnung des Geldwesens (Umstellungsergänzungsverordnung)",
d) in § 12 Abs. 6 an die Stelle der Worte "ohne Berücksichtigung der Achtunddreißigsten Durchführungsverordnung zum Umstellungsgesetz" die Worte "ohne Berücksichtigung der Dur […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ÜblG 3: Eine Einheit „14“ ist nicht vorhanden. Benachbarte Einheiten: § 16, §§ 17 bis 20.

### Fall 5: RAG 20 Art 1 § 6
Verweis, um den es geht: „§§ 1278 und 1279 der Reichsversicherungsordnung, §§ 55 und 56 des Angestelltenversicherungsgesetzes“

Text der Vorschrift:
Zwanzigstes Rentenanpassungsgesetz
Art 1 § 6 
(1) Bei Renten aus der Rentenversicherung der Arbeiter und der Angestellten, die nach § 4 dieses Artikels angepaßt werden, findet Artikel 2 § 34 des Arbeiterrentenversicherungs-Neuregelungsgesetzes oder Artikel 2 § 33 des Angestelltenversicherungs-Neuregelungsgesetzes unter Zugrundelegung der Werte nach § 3 Abs. 2 dieses Artikels Anwendung.
(2) Versichertenrenten der knappschaftlichen Rentenversicherung ohne Kinderzuschuß und ohne Leistungszuschlag, die nach § 4 dieses Artikels angepaßt werden, dürfen die für den Versicherten maßgebende Rentenbemessungsgrundlage nicht überschreiten. Satz 1 gilt bei Hinterbliebenenrenten mit der Maßgabe, daß an die Stelle der für den Versicherten maßgebenden Rentenbemessungsgrundlage bei den Renten nach den §§ 64, 65 und 66 des Reichsknappschaftsgesetzes sechs Zehntel, bei Renten an Halbwaisen ein Zehntel und bei Renten an Vollwaisen ein Fünftel der für den Versicherten maßgebenden Rentenbemessungsgrundlage tritt.
(3) Versichertenrenten ohne Kinderzuschuß und ohne Leistungszuschlag sowie Hinterbliebenenrenten aus Versicherungsfällen nach dem 31. Dezember 1956, die mit einer Rente aus der gesetzlichen Unfallversicherung zusammentreffen und nach § 4 dieses Artikels angepaßt werden, dürfen zusammen die in den §§ 1278 und 1279 der Reichsversicherungsordnung, §§ 55 und 56 des Angestelltenversicherungsgesetzes oder die in den §§ 75 und 76 des Reichsknappschaftsgesetzes genannten Grenzbeträge, die bei der Berechnung der Renten nach § 2 dieses Artikels zu berücksichtigen sind, nicht überschreiten. Satz 1 gilt auch für Renten aus Versicherungsfällen vor dem 1. Januar 1957, wenn Leistungen oder Leistungsanteile aus der knappschaftlichen Rentenversicherung zu gewähren sind.
(4) Die übrigen Renten aus Versicherungsfällen vor dem 1. Januar 1957, die mit einer Rente aus der gesetzlichen Unfallversicherung zusammentreffen und nach § 4 dieses Artikels angepaßt werden, dürfen zusammen die in den §§ 1278 und 1279 der Reichsversicherungsordnung oder die in den §§ 55 und 56 des Angestelltenversicherungsgesetzes genannten Grenzbeträge, die bei der Berechnung der Rente nach § 3 dieses Artikels zu berücksichtigen sind, nicht überschreiten.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RVO: Eine Einheit „1278“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 6: FinÄndG 1967 Art 3 § 3
Verweis, um den es geht: „§ 165 Abs. 1 Nr. 3 der Reichsversicherungsordnung“

Text der Vorschrift:
Finanzänderungsgesetz 1967
Art 3 § 3 
Wer bei Inkrafttreten dieses Gesetzes einen Betrag nach § 381 Abs. 4 der Reichsversicherungsordnung erhält, weil er bei einem Krankenversicherungsunternehmen versichert ist, gilt von der Versicherungspflicht nach § 165 Abs. 1 Nr. 3 der Reichsversicherungsordnung als befreit, es sei denn, er erklärt bis 30. Juni 1968, daß die Versicherungspflicht wirksam werden soll. Die Mitgliedschaft beginnt in diesem Fall am Ersten des auf die Erklärung folgenden Monats.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
RVO: Eine Einheit „165“ ist nicht vorhanden. Benachbarte Einheiten: § 162, § 163, § 164, §§ 165 bis 178.

### Fall 7: PhysLabAusbV § 2
Verweis, um den es geht: „§ 29 Abs. 1 des Berufsbildungsgesetzes“

Text der Vorschrift:
Verordnung über die Berufsausbildung zum Physiklaboranten/zur Physiklaborantin
§ 2 Ausbildungsdauer
(1) Die Ausbildung dauert dreieinhalb Jahre.
(2) Auszubildende, denen der Besuch eines nach landesrechtlichen Vorschriften eingeführten schulischen Berufsgrundbildungsjahres nach einer Rechtsverordnung gemäß § 29 Abs. 1 des Berufsbildungsgesetzes als erstes Jahr der Berufsausbildung anzurechnen ist, beginnen die betriebliche Ausbildung im zweiten Ausbildungsjahr.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BBiG 2005 § 29 Persönliche Eignung: Text vorhanden, Beginn: Persönlich nicht geeignet ist insbesondere, wer
1. Kinder und Jugendliche nicht beschäftigen darf oder
2. wiederholt oder schwer gegen dieses Gesetz oder die auf Grund dieses Gesetzes erlassenen Vorschriften und Bestimmungen verstoßen hat. Einen nummerierten Absatz 1 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 8: EStG § 10e
Verweis, um den es geht: „§ 7b Absatz 5 Satz 4 sowie des § 15 Absatz 1 und des § 15b Absatz 1 des Berlinförderungsgesetzes“

Text der Vorschrift:
Einkommensteuergesetz
§ 10e Steuerbegünstigung der zu eigenen Wohnzwecken genutzten Wohnung im eigenen Haus
[…] genen Wohnzwecken und kann er deshalb die Abzugsbeträge nach den Absätzen 1 und 2 nicht mehr in Anspruch nehmen, so kann er die Abzugsbeträge nach Absatz 1 bei einer weiteren Wohnung im Sinne des Absatzes 1 Satz 1 (Folgeobjekt) in Anspruch nehmen, wenn er das Folgeobjekt innerhalb von zwei Jahren vor und drei Jahren nach Ablauf des Veranlagungszeitraums, in dem er das Erstobjekt letztmals zu eigenen Wohnzwecken genutzt hat, anschafft oder herstellt; Entsprechendes gilt bei einem Ausbau oder einer Erweiterung einer Wohnung. 5Im Fall des Satzes 4 ist der Abzugszeitraum für das Folgeobjekt um die Anzahl der Veranlagungszeiträume zu kürzen, in denen der Steuerpflichtige für das Erstobjekt die Abzugsbeträge nach den Absätzen 1 und 2 hätte abziehen können; hat der Steuerpflichtige das Folgeobjekt in einem Veranlagungszeitraum, in dem er das Erstobjekt noch zu eigenen Wohnzwecken genutzt hat, hergestellt oder angeschafft oder ausgebaut oder erweitert, so beginnt der Abzugszeitraum für das Folgeobjekt mit Ablauf des Veranlagungszeitraums, in dem der Steuerpflichtige das Erstobjekt letztmals zu eigenen Wohnzwecken genutzt hat. 6Für das Folgeobjekt sind die Prozentsätze der vom Erstobjekt verbliebenen Jahre maßgebend. 7Dem Erstobjekt im Sinne des Satzes 4 steht ein Erstobjekt im Sinne des § 7b Absatz 5 Satz 4 sowie des § 15 Absatz 1 und des § 15b Absatz 1 des Berlinförderungsgesetzes gleich. 8Ist für den Steuerpflichtigen Objektverbrauch nach den Sätzen 1 bis 3 eingetreten, kann er die Abzugsbeträge nach den Absätzen 1 und 2 für ein weiteres, in dem in Artikel 3 des Einigungsvertrages genannten Gebiet belegenes Objekt abziehen, wenn der Steuerpflichtige oder dessen Ehegatte, bei denen die Voraussetzungen des § 26 Absatz 1 vorliegen, in dem in Artikel 3 des Einigungsvertrages genannten Gebiet zugezogen ist und
1. seinen ausschließlichen Wohnsitz in diesem Gebiet zu Beginn des Veranlagungszeitraums hat oder ihn im Laufe des Veranlagungszeitraums begründet oder
2. bei mehrfachem Wohnsitz einen Wohnsitz in diesem Gebiet hat und sich dort überwiegend aufhält.
9Voraussetzung für die Anwendung des Satzes 8 ist, dass die Wohnung im eigenen Haus oder die Eigentumswohnung vor dem 1. Januar 1995 hergestellt oder angeschafft oder der Ausbau oder die Erweiterung vor diesem Zeitpunkt fertig gestellt worden ist. 10Die Sätze 2 und 4 bis 6 sind für im Satz 8 bezeichnete Objekte sinngemäß anzuwenden.
(5) 1Sind mehrere Steuerpflichtige Eigentümer einer zu eigenen Wohnzwecken genutzten Wohnung, so ist Absatz 4 mit der Maßgabe anzuwenden, dass der Anteil des Steuerpflichtigen an der W […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BerlinFG: Eine Einheit „7b“ ist nicht vorhanden. Benachbarte Einheiten: § 4, § 5, § 6, § 6a, § 6b, § 6c, § 7, § 8, § 9, § 10.
