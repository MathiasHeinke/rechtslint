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

### Fall 49: ErstrG § 14
Verweis, um den es geht: „§ 19 des Patentgesetzes“

Text der Vorschrift:
Erstreckungsgesetz
§ 14 Überleitung von Berichtigungsverfahren
Berichtigungsverfahren nach § 19 des Patentgesetzes der Deutschen Demokratischen Republik, die am 1. Mai 1992 beim Deutschen Patentamt noch anhängig sind, werden in der Lage, in der sie sich befinden, als Beschränkungsverfahren nach § 64 des Patentgesetzes weitergeführt.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
PatG: Eine Einheit „19“ ist nicht vorhanden. Benachbarte Einheiten: § 16, § 16a, § 17, §§ 18 und 19, § 20, § 21, § 22.

### Fall 50: AusglMechV 2015 § 7
Verweis, um den es geht: „§ 79 Absatz 4 des Erneuerbare-Energien-Gesetzes“

Text der Vorschrift:
Erneuerbare-Energien-Verordnung
§ 7 Herkunftsnachweisregister
(1) Das Umweltbundesamt betreibt das Herkunftsnachweisregister nach § 79 Absatz 4 des Erneuerbare-Energien-Gesetzes nach Maßgabe der Rechtsverordnung nach § 14.
(2) Jede natürliche oder juristische Person und jede rechtsfähige Personengesellschaft erhält auf Antrag nach Maßgabe der Rechtsverordnung nach § 14 ein Konto im Herkunftsnachweisregister, in dem die Ausstellung, Inhaberschaft, Anerkennung, Übertragung, Verwendung und Entwertung von Herkunftsnachweisen registriert werden.
(3) Das Umweltbundesamt kann nach Maßgabe der Rechtsverordnung nach § 14 bei Vorliegen eines berechtigten Interesses Konten vorläufig sperren oder schließen sowie Kontoinhaber vorläufig oder dauerhaft von der weiteren Nutzung des Herkunftsnachweisregisters ausschließen.
(4) Das Umweltbundesamt hat bei der Einrichtung und bei dem Betrieb des Herkunftsnachweisregisters die erforderlichen technischen und organisatorischen Maßnahmen zur Sicherstellung von Datenschutz und Datensicherheit unter Berücksichtigung der einschlägigen Standards und Empfehlungen des Bundesamtes für Sicherheit in der Informationstechnik zu treffen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EEG 2014 § 79 Herkunftsnachweise: Text vorhanden, Beginn: (1) Das Umweltbundesamt
1. stellt Anlagenbetreibern auf Antrag Herkunftsnachweise für Strom aus erneuerbaren Energien aus, für den keine Zahlung nach § 19 oder § 50 in Anspruch genommen wird,
2. überträgt auf Antrag Herkunftsnachweise und
3. entwertet Herkunftsnachweise.
(2) Ausstellung, Übertragung und Entwertung erfo […] Absatz 4: (4) Das Umweltbundesamt betreibt eine elektronische Datenbank, in der die Ausstellung, Anerkennung, Übertragung und Entwertung von Herkunftsnachweisen registriert werden (Herkunftsnachweisregister).

### Fall 51: BSV 2001 § 3
Verweis, um den es geht: „Anlage 1 des Gesetzes über die Alterssicherung der Landwirte“

Text der Vorschrift:
Beitragssatzverordnung 2001
§ 3 Beitragszuschuss in der Alterssicherung der Landwirte
(1) In Anlage 1 des Gesetzes über die Alterssicherung der Landwirte wird der monatliche Zuschussbetrag für das Kalenderjahr 2001 wie folgt festgesetzt:
Einkommensklasse | monatlicher Zuschussbetrag
bis 16.000 DM | 208 DM
16.001 - 17.000 DM | 194 DM
17.001 - 18.000 DM | 180 DM
18.001 - 19.000 DM | 166 DM
19.001 - 20.000 DM | 152 DM
20.001 - 21.000 DM | 138 DM
21.001 - 22.000 DM | 125 DM
22.001 - 23.000 DM | 111 DM
23.001 - 24.000 DM | 97 DM
24.001 - 25.000 DM | 83 DM
25.001 - 26.000 DM | 69 DM
26.001 - 27.000 DM | 55 DM
27.001 - 28.000 DM | 42 DM
28.001 - 29.000 DM | 28 DM
29.001 - 30.000 DM | 14 DM.
(2) In Anlage 1 des Gesetzes über die Alterssicherung der Landwirte wird der monatliche Zuschussbetrag für das Beitrittsgebiet für das Kalenderjahr 2001 wie folgt festgesetzt:
Einkommensklasse | monatlicher Zuschussbetrag (Ost)
bis 16.000 DM | 174 DM
16.001 - 17.000 DM | 162 DM
17.001 - 18.000 DM | 151 DM
18.001 - 19.000 DM | 139 DM
19.001 - 20.000 DM | 128 DM
20.001 - 21.000 DM | 116 DM
21.001 - 22.000 DM | 104 DM
22.001 - 23.000 DM | 93 DM
23.001 - 24.000 DM | 81 DM
24.001 - 25.000 DM | 70 DM
25.001 - 26.000 DM | 58 DM
26.001 - 27.000 DM | 46 DM
27.001 - 28.000 DM | 35 DM
28.001 - 29.000 DM | 23 DM
29.001 - 30.000 DM | 12 DM.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ALG Anlage 1: als weggefallen geführt. Text: (weggefallen)

### Fall 52: BSV 2001 § 3
Verweis, um den es geht: „Anlage 1 des Gesetzes über die Alterssicherung der Landwirte“

Text der Vorschrift:
Beitragssatzverordnung 2001
§ 3 Beitragszuschuss in der Alterssicherung der Landwirte
(1) In Anlage 1 des Gesetzes über die Alterssicherung der Landwirte wird der monatliche Zuschussbetrag für das Kalenderjahr 2001 wie folgt festgesetzt:
Einkommensklasse | monatlicher Zuschussbetrag
bis 16.000 DM | 208 DM
16.001 - 17.000 DM | 194 DM
17.001 - 18.000 DM | 180 DM
18.001 - 19.000 DM | 166 DM
19.001 - 20.000 DM | 152 DM
20.001 - 21.000 DM | 138 DM
21.001 - 22.000 DM | 125 DM
22.001 - 23.000 DM | 111 DM
23.001 - 24.000 DM | 97 DM
24.001 - 25.000 DM | 83 DM
25.001 - 26.000 DM | 69 DM
26.001 - 27.000 DM | 55 DM
27.001 - 28.000 DM | 42 DM
28.001 - 29.000 DM | 28 DM
29.001 - 30.000 DM | 14 DM.
(2) In Anlage 1 des Gesetzes über die Alterssicherung der Landwirte wird der monatliche Zuschussbetrag für das Beitrittsgebiet für das Kalenderjahr 2001 wie folgt festgesetzt:
Einkommensklasse | monatlicher Zuschussbetrag (Ost)
bis 16.000 DM | 174 DM
16.001 - 17.000 DM | 162 DM
17.001 - 18.000 DM | 151 DM
18.001 - 19.000 DM | 139 DM
19.001 - 20.000 DM | 128 DM
20.001 - 21.000 DM | 116 DM
21.001 - 22.000 DM | 104 DM
22.001 - 23.000 DM | 93 DM
23.001 - 24.000 DM | 81 DM
24.001 - 25.000 DM | 70 DM
25.001 - 26.000 DM | 58 DM
26.001 - 27.000 DM | 46 DM
27.001 - 28.000 DM | 35 DM
28.001 - 29.000 DM | 23 DM
29.001 - 30.000 DM | 12 DM.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ALG Anlage 1: als weggefallen geführt. Text: (weggefallen)

### Fall 53: GtDBWVAPrV § 37
Verweis, um den es geht: „§ 48 Absatz 1 der Bundeslaufbahnverordnung“

Text der Vorschrift:
Verordnung über den Vorbereitungsdienst für den gehobenen technischen Verwaltungsdienst in der Bundeswehrverwaltung im Verwendungsbereich Wehrtechnik
§ 37 Aufstiegsverfahren
(1) Die Einstellungsbehörde gibt in einer Ausschreibung die Auswahlverfahren für den Aufstieg bekannt. Es können Auswahlverfahren für die Teilnahme am Vorbereitungsdienst nach § 2 Nummer 2, für die Teilnahme an einer fachspezifischen Qualifizierung nach § 46 der Bundeslaufbahnverordnung und für die Teilnahme an Hochschulausbildungen nach § 47 der Bundeslaufbahnverordnung durchgeführt werden. Auf die Durchführung des an einem zentralen Lehrinstitut stattfindenden Auswahlverfahrens ist sind die §§ 7 bis 9g entsprechend anzuwenden. Über die Zulassung zum Aufstieg entscheidet die personalbearbeitende Dienststelle. Dabei ist das Ergebnis des Auswahlverfahrens zu berücksichtigen.
(2) Die Einstellungsbehörde gestaltet die berufspraktische Einführung nach § 48 Absatz 1 der Bundeslaufbahnverordnung.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BLV 2026 § 48 Verleihung eines Amtes der neuen Laufbahn: Text vorhanden, Beginn: Nach Erwerb der Befähigung für die höhere Laufbahn wird den Beamtinnen und Beamten im Rahmen der besetzbaren Planstellen ein Amt der neuen Laufbahn verliehen. Das erste Beförderungsamt darf frühestens nach Ablauf einer Dienstzeit von einem Jahr seit der ersten Verleihung eines Amtes der höheren Laufbahngruppe verliehen […] Einen nummerierten Absatz 1 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 54: SGB 14 § 48
Verweis, um den es geht: „§ 18 Absatz 1 des Vierten Buches“

Text der Vorschrift:
Vierzehntes Buch Sozialgesetzbuch
§ 48 Beihilfe bei erheblicher Beeinträchtigung der Erwerbsgrundlage
(1) Führt eine notwendige ambulante oder stationäre Behandlung einer anerkannten Schädigungsfolge zu einer erheblichen Beeinträchtigung der Erwerbsgrundlage der oder des Geschädigten, so kann ihr oder ihm eine Beihilfe gezahlt werden.
(2) Eine Beihilfe kann einer oder einem Geschädigten auch gezahlt werden, wenn infolge bestehender, unabwendbarer finanzieller Verpflichtungen die Einkünfte einschließlich des Krankengeldes der Sozialen Entschädigung nicht ausreichen, den notwendigen Lebensunterhalt zu bestreiten. Sie ist ausgeschlossen, wenn die finanziellen Belastungen auf einer Verpflichtung beruhen, durch die die Grundsätze wirtschaftlicher Lebensführung verletzt worden sind.
(3) Die Beihilfe ist in angemessener Höhe zu zahlen. Sie soll pro Tag den 720. Teil der jährlichen Bezugsgröße nach § 18 Absatz 1 des Vierten Buches nicht übersteigen.
(4) Die Beihilfe endet spätestens mit dem Wegfall des Krankengeldes der Sozialen Entschädigung. Wird kein Krankengeld der Sozialen Entschädigung geleistet, weil Geschädigte kein Einkommen erzielt haben, so endet die Beihilfe spätestens mit dem Zeitpunkt, zu dem, sofern Einkommen erzielt worden wäre, das Krankengeld der Sozialen Entschädigung weggefallen wäre.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 4 § 18 Bezugsgröße: Text vorhanden, Beginn: Bezugsgröße im Sinne der Vorschriften für die Sozialversicherung ist, soweit in den besonderen Vorschriften für die einzelnen Versicherungszweige nichts Abweichendes bestimmt ist, das Durchschnittsentgelt der gesetzlichen Rentenversicherung im vorvergangenen Kalenderjahr, aufgerundet auf den nächsthöheren, durch 420 te […] Einen nummerierten Absatz 1 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 55: KfzAbkGBRG Art 4
Verweis, um den es geht: „§ 14 des Dritten Überleitungsgesetzes“

Text der Vorschrift:
Gesetz zu dem Abkommen vom 5. November 1971 zwischen der Regierung der Bundesrepublik Deutschland und der Regierung des Vereinigten Königreichs Großbritannien und Nordirland über die steuerliche Behandlung von Straßenfahrzeugen im internationalen Verkehr
Art 4 
Dieses Gesetz gilt auch im Land Berlin, sofern das Land Berlin die Anwendung dieses Gesetzes feststellt. Rechtsverordnungen, die auf Grund dieses Gesetzes erlassen werden, gelten im Land Berlin nach § 14 des Dritten Überleitungsgesetzes vom 4. Januar 1952 (Bundesgesetzbl. I S. 1).

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ÜblG 3: Eine Einheit „14“ ist nicht vorhanden. Benachbarte Einheiten: § 16, §§ 17 bis 20.

### Fall 56: EBO § 40
Verweis, um den es geht: „§ 15 Absatz 3, § 28 Absatz 1 Nummer 5“

Text der Vorschrift:
Eisenbahn-Bau- und Betriebsordnung
§ 40 Fahrgeschwindigkeit
(1) Die Geschwindigkeit, mit der ein Zug höchstens fahren darf (zulässige Geschwindigkeit), ist abhängig von
1. der Bauart der einzelnen Fahrzeuge,
2. der Art und Länge der Züge (§ 34),
3. den Bremsverhältnissen (§ 35),
4. den Streckenverhältnissen,
5. den betrieblichen Verhältnissen
und von den Vorschriften der folgenden Absätze.
(2) Die zulässige Geschwindigkeit beträgt
1. für Reisezüge mit durchgehender Bremse
250 km/h,wenn Strecke und führende Fahrzeuge mit Zugbeeinflussung (§ 15 Absatz 3, § 28 Absatz 1 Nummer 5) ausgerüstet sind und diese wirksam ist, oder 160 km/h, wenn Strecke und führende Fahrzeuge mit Zugbeeinflussung (§ 15 Absatz 2 Satz 1, § 28 Absatz 1 Nummer 4) ausgerüstet sind und diese wirksam ist, sonst 50 km/h; | 100 km/h,wenn die in den §§ 5, 6, 11, 15 Absatz 1, § 16 Absatz 1 und § 35 Absatz 4 genannten, für Hauptbahnen geltenden Vorschriften eingehalten sind, sonst 80 km/h; abweichend davon beträgt die zulässige Geschwindigkeit 50 km/h, wenn die Zugbeeinflussung der Strecke oder des führenden Fahrzeuges vorübergehend nicht wirksam ist oder bei Zugleitbetrieb die Sicherheit durch technische Einrichtungen vorübergehend nicht gewährleistet ist;
2. für Güterzüge mit durchgehender Bremse
120 km/h,wenn Strecke und führende Fahrzeuge mit Zugbeeinflussung (§ 15 Absatz 2 Satz 1, § 28 Absatz 1 Nummer 4) ausgerüstet sind und diese wirksam ist, sonst 50 km/h; | 80 km/h;abweichend davon beträgt die zulässige Geschwindigkeit 50 km/h, wenn die Zugbeeinflussung der Strecke oder des führenden Fahrzeuges vorübergehend nicht wirksam ist oder bei Zugleitbetrieb die Sicherheit durch technische Einrichtungen vorübergehend nicht gewährleistet ist;
3. für Züge ohne durchgehende Bremse 50 km/h.
(3) Die zulässige Geschwindigkeit beträgt 50 km/h, wenn
1. führende Lokomotiven mit dem Tender voran fahren; Ausnahmen sind zulässig (§ 3 Abs. 1 Nr. 2);
2. andere führende Triebfahrzeuge sowie Steuerwagen ausnahmsweise vom hinteren Führerstand aus bedient werden müssen und der vordere Führerstand mit einem Betriebsbeamten besetzt ist, der den Zug zum Halten bringen kann;
3. bei einmännig besetzten führenden Fahrzeugen die Sicherheitsfahrschaltung gestört ist.
(4) Geschobene Züge dürfen höchstens 30 km/h fahren,
| über Bahnübergänge ohne technische Sicherung (vgl. § 11 Abs. 3) höchstens 20 km/h.
(5) Nachgeschobene Züge dürfen höchstens 60 km/h fahren. Ist das nachschiebende Triebfahrzeug an die durchgehende Bremse angeschlossen, darf der Zug höchstens 80 km/h fahren.
(6) Hilfszüge (z. B. Gerätewagen, Hilfslokomotiven) dürfen auch bei Dienstruhe verkehren, wenn ihre Geschw […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
EBO § 15 Streckenblock, Zugbeeinflussung: Text vorhanden, Beginn: (1) Auf Bahnen mit besonders dichter Zugfolge muß das Signal für die Fahrt in eine Blockstrecke unter Verschluß der nächsten Blockstelle liegen. |
(2) Strecken | mit Signalen, die nach § 14 vorgeschrieben sind und auf denen mehr als 80 km/h zugelassen sind,
müssen mit Zugbeeinflussung ausgerüstet sein, durch die ein Zu […] Absatz 3: (3) Strecken, auf denen mehr als 160 km/h zugelassen sind, müssen mit Zugbeeinflussung ausgerüstet sein, durch die ein Zug selbsttätig zum Halten gebracht und außerdem geführt werden kann. |
