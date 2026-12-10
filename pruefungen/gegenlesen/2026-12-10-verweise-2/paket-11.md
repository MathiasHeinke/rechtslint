Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen 6 Fälle. Jeder Fall zeigt eine Vorschrift des Bundesrechts im heutigen Wortlaut der nichtamtlichen Konsolidierung (gesetze-im-internet.de), einen Verweis, der darin stehen soll, und den heutigen Stand der Vorschrift, auf die er zeigen soll.

Aufgabe je Fall: Lies den Text selbst und entscheide.
- "toter_verweis": Der Verweis steht so im Text und zeigt auf eine Vorschrift oder Gliederungsstelle, die es heute nicht gibt oder die weggefallen ist, und nichts im Text erklärt das.
- "gewollt_historisch": Der Verweis meint erkennbar altes Recht (Übergangsrecht, Altfälle, eine ausdrücklich genannte frühere Fassung, ein Gesetz mit Datum und Fundstelle).
- "verweis_in_ordnung": Die gemeinte Vorschrift gibt es heute, der Verweis trifft sie.
- "kein_solcher_verweis": Der genannte Verweis steht so nicht im Text, oder er meint erkennbar ein anderes Gesetz oder eine andere Stelle als angegeben.
- "unklar": aus dem gezeigten Text nicht zu entscheiden.

Sei streng in beide Richtungen. Stütze dich nur auf den gezeigten Text, benutze keine Werkzeuge und kein Vorwissen über spätere Änderungen. Manche Fälle sind Vergleichsfälle ohne Mangel.

Antworte ausschließlich mit einem JSON-Array mit genau 6 Objekten, eines je Fall, in der Reihenfolge der Fälle:
- "fall": Nummer
- "urteil": einer der fünf Werte
- "stelle": wörtliches Zitat des Verweises aus dem Text, höchstens 160 Zeichen, sonst ""
- "begruendung": ein bis zwei Sätze

### Fall 81: SokaSiG Anlage 29
Verweis, um den es geht: „§§ 40 a und 40 b und 52 Abs. 52a EStG“

Text der Vorschrift:
Sozialkassenverfahrensicherungsgesetz
Anlage 29 (zu § 7 Absatz 4) Tarifvertrag über das Sozialkassenverfahren im Baugewerbe (VTV) vom 3. Mai 2013
[…] Bruttolohnsumme an die Einzugsstelle abzuführen. Der in dem Gesamtbetrag enthaltene Prozentsatz für das Urlaubsverfahren beträgt 14,3 v. H. und für die Zusatzversorgung 3,2 v. H.
(3) Der Arbeitgeber mit Betriebssitz im Westteil des Landes Berlin hat zur Aufbringung der Mittel für die tarifvertraglich festgelegten Leistungen im Urlaubs-, Berufsbildungs- und Zusatzversorgungsverfahren abweichend von Abs. 1 einen Gesamtbetrag von 25,80 v. H. der Bruttolohnsumme an die Einzugsstelle abzuführen. Der in dem Gesamtbetrag enthaltene Prozentsatz für die Zusatzversorgung beträgt 3,2 v. H. Abweichend von Satz 1 hat der Arbeitgeber mit Betriebssitz im Ostteil des Landes Berlin einen um den Beitrag für die Zusatzversorgung verminderten Gesamtbeitrag von 22,6 v. H. abzuführen. Der in dem jeweiligen Gesamtbetrag enthaltene Prozentsatz für das Urlaubsverfahren beträgt 14,3 v. H.
(4) Bruttolohn ist
a) bei Arbeitnehmern, die dem deutschen Lohnsteuerrecht unterliegen, der für die Berechnung der Lohnsteuer zugrunde zu legende und in die Lohnsteuerkarte oder die Lohnsteuerbescheinigung einzutragende Bruttoarbeitslohn einschließlich der Sachbezüge, die nicht pauschal nach § 40 EStG versteuert werden, der nach § 3 Nr. 39 EStG bei geringfügiger Beschäftigung steuerfreie Bruttoarbeitslohn sowie der nach §§ 40 a und 40 b und 52 Abs. 52a EStG pauschal zu versteuernde Bruttoarbeitslohn mit Ausnahme des Beitrages für die tarifliche Zusatzversorgung der Arbeitnehmer (Abs. 2 Satz 2 und Abs. 3 Satz 2 und § 16 Abs. 1), des Arbeitgeberanteils an der Finanzierung der Tariflichen Zusatzrente (§ 2 Absätze 1 bis 5 des Tarifvertrages über eine Zusatzrente im Baugewerbe) sowie des Beitrages zu einer Gruppen-Unfallversicherung;
b) bei Arbeitnehmern, die nicht dem deutschen Lohnsteuerrecht unterliegen, der Bruttoarbeitslohn einschließlich der Sachbezüge, der bei Anwendung des deutschen Steuerrechts nach Buchst. a) als Bruttolohn gelten würde. Zum Bruttolohn gehören nicht das tarifliche 13. Monatseinkommen oder betriebliche Zahlungen mit gleichem Charakter (z. B. Weihnachtsgeld, Jahressonderzahlung), Urlaubsabgeltungen nach § 8 Nr. 6 BRTV und Abfindungen, die für die Beendigung des Arbeitsverhältnisses gezahlt werden.
(5) Erstattungsforderungen des Arbeitgebers einschließlich seiner Forderungen gemäß § 13 Abs. 2 Satz 1 sind mit der Maßgabe zweckgebunden, dass der Arbeitgeber über sie nur verfügen kann, wenn das bei der Einzugsstelle bestehende Beitragskonto einschließlich der darauf gebuchten Verzugszinsen und Kosten ausgeglichen ist und er seinen Meldepflichten entsprochen hat. Eine Aufrechnung  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EStG § 52 Anwendungsvorschriften: Text vorhanden, Beginn: (1) 1Diese Fassung des Gesetzes ist, soweit in den folgenden Absätzen nichts anderes bestimmt ist, erstmals für den Veranlagungszeitraum 2026 anzuwenden. 2Beim Steuerabzug vom Arbeitslohn gilt Satz 1 mit der Maßgabe, dass diese Fassung erstmals auf den laufenden Arbeitslohn anzuwenden ist, der für einen nach dem 31. De […] Einen nummerierten Absatz 52a führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4, 4a, 5, 6, 7, 8, 8a, 8b, 8c, 8d, 9, 10, 11, 12, 13, 14, 14a, 15, 15a, 15b, 16, 16a, 16b, 17, 18, 18a, 18b, 19, 20, 21, 22, 22a, 22b, 22c, 23, 24, 25, 25a, 26, 26a, 27, 28, 29, 30, 30a, 30b, 31, 32, 32a, 33, 33a, 33b, 33c, 34, 34a, 34b, 35, 35a, 35b, 35c, 35d, 36, 37, 37a, 37b, 37c, 38, 39, 40, 40a, 41, 42, 42a, 42b, 43, 44, 44a, 44b, 44c, 45, 45a, 46, 47, 47a, 47b, 47c, 48, 48a, 49, 49a, 50, 51, 51a, 52, 53, 54.

### Fall 82: EBO § 28
Verweis, um den es geht: „§ 15 Absatz 2 Satz 1“

Text der Vorschrift:
Eisenbahn-Bau- und Betriebsordnung
§ 28 Ausrüstung und Anschriften
(1) Triebfahrzeuge und andere führende Fahrzeuge müssen folgende Ausrüstung haben:
1. Einrichtungen zum Geben hörbarer Signale,
2. Bahnräumer,
3. Geschwindigkeitsanzeiger,
4. Zugbeeinflussung, durch die ein Zug selbsttätig zum Halten gebracht und bei Fahrzeugen mit einer zulässigen Geschwindigkeit von mehr als 30 km/h ein unzulässiges Anfahren gegen Halt zeigende Signale überwacht werden kann, wenn die Fahrzeuge auf Strecken mit Zugbeeinflussung nach § 15 Absatz 2 Satz 1 verkehren,
4a. Zugbeeinflussung, durch die ein Zug selbsttätig zum Halten gebracht werden kann, wenn die Fahrzeuge auf Strecken mit Zugbeeinflussung nach § 15 Absatz 2 Satz 2 verkehren,
4b. technische Einrichtung, durch die ein Zug selbsttätig zum Halten gebracht werden kann, wenn die Fahrzeuge auf Strecken mit technischen Einrichtungen nach § 15 Absatz 2 Satz 3 verkehren,
4c. Zugbeeinflussung oder technische Einrichtung, durch die ein Zug selbsttätig zum Halten gebracht werden kann, wenn die Fahrzeuge auf Strecken mit Zugbeeinflussung oder technischen Einrichtungen verkehren, auf denen eine solche Ausrüstung nach § 15 Absatz 4 vorgeschrieben worden ist,
5. Zugbeeinflussung, durch die ein Zug selbsttätig zum Halten gebracht und außerdem geführt werden kann, wenn die zulässige Geschwindigkeit der Fahrzeuge mehr als 160 km/h beträgt,
6. Sicherheitsfahrschaltung, die bei Geschwindigkeiten von 20 km/h und mehr anspricht und bei Dienstunfähigkeit des Triebfahrzeugführers selbsttätig das Anhalten des Zuges oder der Rangierfahrt bewirkt. Bei vorhandenen Kleinlokomotiven ist diese Ausrüstung nur erforderlich, wenn das Fahrzeug in Zügen mit dem Triebfahrzeugführer oder Bediener allein besetzt werden soll,
7. Zugfunkeinrichtungen, wenn
a) die zulässige Geschwindigkeit der Fahrzeuge mehr als 100 km/h beträgt oder
b) die Fahrzeuge auf Strecken nach § 16 Abs. 4 Nr. 2 verkehren,
8. Funkenfänger und verschließbare Aschkasten, wenn feste Brennstoffe verfeuert werden.
(2) Einsteigetüren der Reisezugwagen müssen sicher wirkende Verschlußeinrichtungen erhalten. Nach außen aufschlagende Einsteigetüren in den Seitenwänden der Reisezugwagen müssen Verschlußeinrichtungen haben, bei denen durch Zuschlagen der Tür ein doppelter Verschluß selbsttätig herbeigeführt wird. Der doppelte Verschluß muß durch zwei getrennte Verschlußteile herbeigeführt werden oder durch einen Verschlußteil, der in zwei Stufen schließt. Bei neu zu bauenden Reisezugwagen müssen die Verschlußeinrichtungen darüber hinaus so beschaffen sein, daß die Türen - ausgenommen im Notfall - während der Fahrt von innen nicht geöffnet werden können; Re […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EBO § 15 Streckenblock, Zugbeeinflussung: Text vorhanden, Beginn: (1) Auf Bahnen mit besonders dichter Zugfolge muß das Signal für die Fahrt in eine Blockstrecke unter Verschluß der nächsten Blockstelle liegen. |
(2) Strecken | mit Signalen, die nach § 14 vorgeschrieben sind und auf denen mehr als 80 km/h zugelassen sind,
müssen mit Zugbeeinflussung ausgerüstet sein, durch die ein Zu […] Absatz 2: (2) Strecken | mit Signalen, die nach § 14 vorgeschrieben sind und auf denen mehr als 80 km/h zugelassen sind,
müssen mit Zugbeeinflussung ausgerüstet sein, durch die ein Zug selbsttätig zum Halten gebracht und ein unzulässiges Anfahren gegen Halt zeigende Sig

### Fall 83: BesÜV2Bek 1993-06-02 Anlage III A
Verweis, um den es geht: „Anlage IV“

Text der Vorschrift:
Bekanntmachung der Dienstbezüge und Anwärterbezüge nach § 2 Abs. 1 und § 3 Abs. 2 der Zweiten Besoldungs-Übergangsverordnung
Anlage III A (Anlage IV des BBesG) Gültig ab 1. Juni 1992
(Fundstelle des Originaltextes: BGBl. I 1993, 798 - 800)
Besoldungsgruppe | Ortszuschlag Tarifklasse | Dienstaltersstufe
1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15
A 1 | II | 976,40 | 1.010,19 | 1.043,98 | 1.077,77 | 1.111,56 | 1.145,35 | 1.179,14 | 1.212,93 | | | | | | |
A 2 | 1.060,66 | 1.094,20 | 1.127,74 | 1.161,28 | 1.194,82 | 1.228,36 | 1.261,90 | 1.295,44 | | | | | | |
A 3 | 1.128,25 | 1.163,93 | 1.199,61 | 1.235,29 | 1.270,97 | 1.306,65 | 1.342,33 | 1.378,01 | | | | | | |
A 4 | 1.166,62 | 1.208,62 | 1.250,62 | 1.292,62 | 1.334,62 | 1.376,62 | 1.418,62 | 1.460,62 | | | | | | |
A 5 | 1.180,58 | 1.224,98 | 1.269,38 | 1.313,78 | 1.358,18 | 1.402,58 | 1.446,98 | 1.491,38 | 1.535,78 | | | | | |
A 6 | 1.221,70 | 1.269,28 | 1.316,86 | 1.364,44 | 1.412,02 | 1.459,60 | 1.507,18 | 1.554,76 | 1.602,34 | 1.649,92 | | | | |
A 7 | 1.299,94 | 1.348,05 | 1.396,16 | 1.444,27 | 1.492,38 | 1.540,49 | 1.588,60 | 1.636,71 | 1.684,82 | 1.732,93 | 1.781,04 | 1.829,15 | | |
A 8 | 1.358,88 | 1.416,42 | 1.473,96 | 1.531,50 | 1.589,04 | 1.646,58 | 1.704,12 | 1.761,66 | 1.819,20 | 1.876,74 | 1.934,28 | 1.991,82 | 2.049,36 | |
A 9 | Ic | 1.459,83 | 1.514,15 | 1.570,76 | 1.627,81 | 1.685,92 | 1.749,24 | 1.812,56 | 1.875,88 | 1.939,20 | 2.002,52 | 2.065,84 | 2.129,16 | 2.192,48 | |
A 10 | 1.598,50 | 1.677,18 | 1.755,86 | 1.834,54 | 1.913,22 | 1.991,90 | 2.070,58 | 2.149,26 | 2.227,94 | 2.306,62 | 2.385,30 | 2.463,98 | 2.542,66 | |
A 11 | 1.862,28 | 1.942,90 | 2.023,52 | 2.104,14 | 2.184,76 | 2.265,38 | 2.346,00 | 2.426,62 | 2.507,24 | 2.587,86 | 2.668,48 | 2.749,10 | 2.829,72 | 2.910,34 |
A 12 | 2.028,32 | 2.124,45 | 2.220,58 | 2.316,71 | 2.412,84 | 2.508,97 | 2.605,10 | 2.701,23 | 2.797,36 | 2.893,49 | 2.989,62 | 3.085,75 | 3.181,88 | 3.278,01 |
A 13 | Ib | 2.298,04 | 2.401,84 | 2.505,64 | 2.609,44 | 2.713,24 | 2.817,04 | 2.920,84 | 3.024,64 | 3.128,44 | 3.232,24 | 3.336,04 | 3.439,84 | 3.543,64 | 3.647,44 |
A 14 | 2.365,43 | 2.500,03 | 2.634,63 | 2.769,23 | 2.903,83 | 3.038,43 | 3.173,03 | 3.307,63 | 3.442,23 | 3.576,83 | 3.711,43 | 3.846,03 | 3.980,63 | 4.115,23 |
A 15 | 2.667,08 | 2.815,06 | 2.963,04 | 3.111,02 | 3.259,00 | 3.406,98 | 3.554,96 | 3.702,94 | 3.850,92 | 3.998,90 | 4.146,88 | 4.294,86 | 4.442,84 | 4.590,82 | 4.738,80
A 16 | 2.964,32 | 3.135,47 | 3.306,62 | 3.477,77 | 3.648,92 | 3.820,07 | 3.991,22 | 4.162,37 | 4.333,52 | 4.504,67 | 4.675,82 | 4.846,97 | 5.018,12 | 5.189,27 | 5.360,42
Besoldungsgruppe | Ortszuschlag Tarifklasse |
B 1 | Ib | 4.738,80
B 2 | 5.620,26
B 3 | Ia | 5.880,07
B 4 | 6.270,91
B 5 | 6.719,28
B 6 | 7.142,71
B 7 | 7.554,5 […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BesÜV2Bek 1993-06-02: Eine Einheit „anlage-iv“ ist nicht vorhanden. Benachbarte Einheiten: Eingangsformel, Anlage I, Anlage II A, Anlage II B, Anlage II C, Anlage II D, Anlage II E, Anlage III A, Anlage III B, Anlage III C, Anlage IV A, Anlage IV B.

### Fall 84: StRSaarEG § 54
Verweis, um den es geht: „§ 14 Abs. 1 Ziff. 2“

Text der Vorschrift:
Gesetz über die Einführung des deutschen Rechts auf dem Gebiete der Steuern, Zölle und Finanzmonopole im Saarland
§ 54 Überleitungsvorschriften zu § 10 des Einkommensteuergesetzes
(1) Beiträge und Versicherungsprämien im Sinn des § 14 Abs. 1 Ziff. 2 des saarländischen Einkommensteuergesetzes in der Fassung der Bekanntmachung vom 5. März 1958 (Amtsblatt des Saarlandes S. 257) in der Fassung des Zweiten Gesetzes zur Änderung des Einkommensteuergesetzes vom 27. März 1958 (Amtsblatt des Saarlandes S. 715) - Einkommensteuergesetz (Saar) -, die auf Grund von bis zum Ablauf der Übergangszeit abgeschlossenen Verträgen geleistet werden, können unter der Voraussetzung des § 10 Abs. 1 vorletzter und letzter Satz des Einkommensteuergesetzes im Rahmen der Höchstbeträge nach § 10 Abs. 3 Ziff. 3 des Einkommensteuergesetzes in Verbindung mit § 45 Abs. 1 Ziff. 1 Buchstabe c dieses Gesetzes weiterhin als Sonderausgaben abgezogen werden; bei Versicherungen gegen Einmalbeitrag, die bis zum Ablauf der Übergangszeit abgeschlossen worden sind, ist § 10 Abs. 2 Ziff. 1 des Einkommensteuergesetzes nicht anzuwenden.
(2) Beiträge an Bausparkassen im Sinn des § 14 Abs. 1 Ziff. 3 des Einkommensteuergesetzes (Saar), § 20 der saarländischen Verordnung zur Durchführung des Einkommensteuergesetzes in der Fassung der Bekanntmachung vom 1. August 1958 (Amtsblatt des Saarlandes S. 971) - Einkommensteuer-Durchführungsverordnung (Saar) -, die auf Grund von bis zum Ablauf der Übergangszeit abgeschlossenen Verträgen geleistet werden, können nach Maßgabe dieser Vorschriften unter der Voraussetzung des § 10 Abs. 1 vorletzter und letzter Satz des Einkommensteuergesetzes im Rahmen der Höchstbeträge nach § 10 Abs. 3 Ziff. 3 des Einkommensteuergesetzes in Verbindung mit § 45 Abs. 1 Ziff. 1 Buchstabe c dieses Gesetzes weiterhin als Sonderausgaben abgezogen werden; bei Beiträgen, die auf Grund von bis zum Ablauf der Übergangszeit abgeschlossenen Verträgen geleistet worden sind, ist § 10 Abs. 2 Ziff. 2 des Einkommensteuergesetzes nicht anzuwenden.
(3) Beiträge auf Grund von bis zum Ablauf der Übergangszeit abgeschlossenen Sparverträgen mit festgelegten Sparraten im Sinn des § 14 Abs. 1 Ziff. 3 des Einkommensteuergesetzes (Saar), § 24 der Einkommensteuer-Durchführungsverordnung (Saar) können nach Maßgabe dieser Vorschriften unter der Voraussetzung des § 10 Abs. 1 letzter und vorletzter Satz des Einkommensteuergesetzes im Rahmen der Höchstbeträge nach § 10 Abs. 3 Ziff. 3 des Einkommensteuergesetzes in Verbindung mit § 45 Abs. 1 Ziff. 1 Buchstabe c dieses Gesetzes weiterhin als Sonderausgaben abgezogen werden; Voraussetzung ist, daß mindestens die erste Einzahlung bis zum Ablauf der Übergangszeit geleistet worden ist.
(4) Bei Beiträgen, die auf Grund von bis zum Ablauf der Übergangs […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
StRSaarEG: Eine Einheit „14“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 85: LuftPersVDV 2 § 15
Verweis, um den es geht: „§ 85 LuftPersV“

Text der Vorschrift:
Zweite Durchführungsverordnung zur Verordnung über Luftfahrtpersonal (Anwendungsbestimmungen für die Ausbildung und Prüfung für den Erwerb von Lizenzen und Berechtigungen für Luftfahrer gemäß der Verordnung über Luftfahrtpersonal)
§ 15 Wolkenflugberechtigung für Segelflugzeugführer (zu § 85 LuftPersV)
(1) Für den Erwerb der Wolkenflugberechtigung für Segelflugzeugführer sind die in Anlage 12A enthaltenen Instrumentenflugübungen durchzuführen.
(2) In der praktischen Prüfung hat der Bewerber gemäß Anlage 12B nachzuweisen, dass er die zur Durchführung von Wolkenflügen notwendigen Fähigkeiten besitzt.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
LuftPersV § 85: als weggefallen geführt. Text: (leer)

### Fall 86: WpHG § 3
Verweis, um den es geht: „§ 32 Absatz 1 des Kreditwesengesetzes“

Text der Vorschrift:
Wertpapierhandelsgesetz
§ 3 Ausnahmen; Verordnungsermächtigung
[…]  gemeinsame Anlagen in Wertpapieren (OGAW) (ABl. L 302 vom 17.11.2009, S. 32, L 269 vom 13.10.2010, S. 27), die zuletzt durch die Richtlinie 2014/91/EU (ABl. L 257 vom 28.8.2014, S. 186) geändert worden ist, oder nach Artikel 6 der Richtlinie 2011/61/EU des Europäischen Parlaments und des Rates vom 8. Juni 2011 über die Verwalter alternativer Investmentfonds und zur Änderung der Richtlinien 2003/41/EG und 2009/65/EG und der Verordnungen (EG) Nr. 1060/2009 und (EU) Nr. 1095/2010 (ABl. L 174 vom 1.7.2011, S. 1, L 115 vom 27.4.2012, S. 35), die zuletzt durch die Richtlinie 2014/65/EU (ABl. L 173 vom 12.6.2014, S. 349, L 74 vom 18.3.2015, S. 38) geändert worden ist, hat, oder auf Anteile oder Aktien an EU-Investmentvermögen oder ausländischen AIF, die nach dem Kapitalanlagegesetzbuch vertrieben werden dürfen, mit Ausnahme solcher AIF, die nach § 330a des Kapitalanlagegesetzbuchs vertrieben werden dürfen, oder auf Vermögensanlagen im Sinne des § 1 Absatz 2 des Vermögensanlagengesetzes, die erstmals öffentlich angeboten werden, beschränken und die Unternehmen nicht befugt sind, sich bei der Erbringung dieser Finanzdienstleistungen Eigentum oder Besitz an Geldern oder Anteilen von Kunden zu verschaffen, es sei denn, das Unternehmen beantragt und erhält eine entsprechende Erlaubnis nach § 32 Absatz 1 des Kreditwesengesetzes oder § 15 Absatz 1 des Wertpapierinstitutsgesetzes; Anteile oder Aktien an Hedgefonds im Sinne des § 283 des Kapitalanlagegesetzbuchs gelten nicht als Anteile an Investmentvermögen im Sinne dieser Vorschrift,
8. Unternehmen, die bezüglich Warenderivaten, Emissionszertifikaten oder Derivaten auf Emissionszertifikate Eigengeschäft oder Market-Making betreiben oder ausschließlich Wertpapierdienstleistungen im Sinne des § 2 Absatz 8 Nummer 1 und 3 bis 10 gegenüber den Kunden und Zulieferern ihrer Haupttätigkeit erbringen, sofern
a) diese Tätigkeiten in jedem dieser Fälle sowohl auf individueller als auch auf auf Ebene der Unternehmensgruppe aggregierter Basis eine Nebentätigkeit zur Haupttätigkeit darstellen; die Kriterien, wann eine Nebentätigkeit vorliegt, werden in einem auf der Grundlage von Artikel 2 Absatz 4 und Artikel 89 der Richtlinie 2014/65/EU in der jeweils geltenden Fassung erlassenen delegierten Rechtsakt bestimmt,
b) das Unternehmen nicht Teil einer Unternehmensgruppe ist, deren Haupttätigkeit in der Erbringung von Wertpapierdienstleistungen im Sinne des § 2 Absatz 8 Satz 1 Nummer 1, 2 Buchstabe b bis d, Nummer 3 bis 10 oder Satz 2, oder in der Tätigkeit als Market Maker in Bezug auf Warenderivate oder in der Erbringung von Bankges […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
KredWG § 32 Erlaubnis: Text vorhanden, Beginn: (1) Wer im Inland gewerbsmäßig oder in einem Umfang, der einen in kaufmännischer Weise eingerichteten Geschäftsbetrieb erfordert, Bankgeschäfte betreiben oder Finanzdienstleistungen erbringen will, bedarf der schriftlichen oder elektronischen Erlaubnis der Aufsichtsbehörde; die Bundesanstalt hat § 37 Absatz 4 des Verwa […] Absatz 1: (1) Wer im Inland gewerbsmäßig oder in einem Umfang, der einen in kaufmännischer Weise eingerichteten Geschäftsbetrieb erfordert, Bankgeschäfte betreiben oder Finanzdienstleistungen erbringen will, bedarf der schriftlichen oder elektronischen Erlaubnis der Auf
