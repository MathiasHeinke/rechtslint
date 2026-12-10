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

### Fall 33: JAktAV Anlage
Verweis, um den es geht: „§ 1836e BGB“

Text der Vorschrift:
Justizaktenaufbewahrungsverordnung
Anlage (zu § 3 Absatz 1 Satz 1) Aufbewahrungs- und Speicherungsfristen
[…] 114.37 | F | a) | Akten über Kindschaftssachen gemäß § 640 Abs. 2 ZPO in der bis zum 31. August 2009 geltenden Fassung | 30 Jahre | Entscheidungen, Protokolle, die Beurkundungen in Kindschaftssachen enthalten (siehe Nr. 1114.37 Buchstabe b) | Kindschaftssachen im Sinne dieser Bestimmung sind die in § 640 Abs. 2 ZPO in der bis zum 31. August 2009 geltenden Fassung bezeichneten Verfahren. Ab dem 1. September 2009 werden sie als Abstammungssachen bezeichnet (siehe § 111 Nr. 3, § 169 FamFG). Soweit es sich um Abstammungssachen handelt (bis 31. August 2009: § 640 Abs. 2 Nr. 1 bis 4 ZPO) gilt Nr. 1114.40; soweit es sich um Kindschaftssachen nach § 151 Nr. 1 FamFG handelt (bis 31. August 2009: § 640 Abs. 2 Nr. 5 ZPO) gilt Nr. 1114.21.
| | b) | aus den Akten zu Buchstabe a: Entscheidungen sowie Protokolle, die Beurkundungen in Kindschaftssachen enthalten | 70 Jahre | | wie zu Nr. 1114.37 Buchstabe a
1114.38 | F | Akten über Anträge auf Befreiung vom Erfordernis der Volljährigkeit (§ 1303 Abs. 2 BGB a. F.) | 5 Jahre | |
1114.39 | F | a) | Akten über sonstige familienrechtliche Angelegenheiten, soweit sie Vorgänge über die Genehmigung freiheitsentziehender Unterbringungen/Maßnahmen (§ 1631b BGB) enthalten | 30 Jahre | |
| | b) | Akten über die Anordnung von Ergänzungspflegschaften, soweit § 1836e BGB Anwendung findet, sowie Akten mit Vermögensverzeichnissen nach § 1640 BGB | 10 Jahre | die in Nr. 1114.43 bezeichneten Titel |
1114.40 | F | a) | Akten über Abstammungssachen | 30 Jahre | Entscheidungen und Protokolle, die Beurkundungen in Abstammungssachen enthalten gemäß § 180 FamFG (siehe Nr. 1114.40 Buchstabe b) Ehelicherklärungen, Feststellungen der Legitimation durch nachfolgende Ehe, Anfechtungen der Ehelichkeit, Feststellungen der Vaterschaft, Anfechtungen der Vaterschaft (siehe Nr. 1114.40 Buchstabe c) | bis zum 30. Juni 1998: siehe Nr. 1112.1 Buchstabe b; bis zum 31. August 2009: siehe Nr. 1114.37.
| | b) | aus den Akten zu Buchstabe a: Entscheidungen und Protokolle gemäß § 180 FamFG | 70 Jahre | | bis zum 30. Juni 1998: siehe Nr. 1112.1 Buchstabe c und d
| | c) | Ehelicherklärungen, Feststellungen der Legitimation durch nachfolgende Ehe, Anfechtungen der Ehelichkeit, Feststellungen der Vaterschaft, Anfechtungen der Vaterschaft | 130 Jahre | | bis zum 31. August 2009: siehe Nr. 1114.24 Buchstabe c
1114.41 | F | a) | Akten über Wohnungszuweisungs- und Hausratssachen | 5 Jahre | Entscheidungen und Vergleiche sowie Urkunden, auf die darin Bezug genommen ist (siehe Nr. 1114.41 Buchstabe c) | bis zum 31. August 2009: siehe Nr. 1112.1 Buchstabe f
| | b) | Akten üb […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
BGB: Eine Einheit „1836e“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 34: AusglMechV 2015 § 7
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

### Fall 35: PKDBSa § 29c
Verweis, um den es geht: „Absatz 6 oder 7, 60“

Text der Vorschrift:
Satzung der Pensionskasse Deutscher Eisenbahnen und Straßenbahnen VVaG Köln (Anlage zur Verordnung über die Feststellung der Satzung der Pensionskasse Deutscher Eisenbahnen und Straßenbahnen VVaG)
§ 29c Hinterbliebenenrente
[…] ser Versicherungsschutz mindestens 36 Monate bestanden hat und für wenigstens drei Kalenderjahre mit diesem Versicherungsschutz der Mindestbeitrag (§ 30 Abs. 1) gezahlt worden ist.
(2) Stirbt der Arbeitnehmer, so haben Anspruch auf eine Hinterbliebenenrente
a) die Witwe bzw. der Witwer, wenn die Ehe vor Vollendung des 60. Lebensjahres geschlossen war,
b) die leiblichen und die an Kindes statt angenommenen Kinder des Arbeitnehmers.
(3) Ein Anspruch auf Hinterbliebenenrente besteht nicht für diejenigen Hinterbliebenen, die den Tod des Arbeitnehmers vorsätzlich herbeigeführt haben.
(4) Ein Anspruch auf Waisenrente besteht nicht,
1. wenn die Waise bereits das 18. Lebensjahr vollendet hat; es sei denn, dass sie
a) über diesen Zeitpunkt hinaus sich in Schul- oder Berufsausbildung befindet und das 25. Lebensjahr noch nicht vollendet hat oder
b) infolge körperlicher oder geistiger Gebrechen außer Stande ist, sich selbst zu unterhalten, dieser Zustand bereits bei Vollendung des 18. Lebensjahres bestanden hat und die Waise das 25. Lebensjahr noch nicht vollendet hat,
2. wenn sie erst für ehelich erklärt oder an Kindes statt angenommen worden ist, nachdem der Arbeitnehmer das 60. Lebensjahr vollendet hatte.
(5) Die Höhe der Witwen- oder Witwerrente beträgt, vorbehaltlich einer Kürzung nach Absatz 6 oder 7, 60 v. H., die Höhe der Waisenrente einer Vollwaise 20 v. H., die Höhe der Waisenrente einer Halbwaise 12 v. H. der Rente, die der Arbeitnehmer im Zeitpunkt des Todes erhalten hat oder hätte (§ 29b Abs. 2 und 3). Für die Rentenhöhe werden die für den Arbeitnehmer entrichteten Beiträge nur insoweit berücksichtigt, als ihre Zahlung unter Einschluss der Hinterbliebenenrenten erfolgt ist (§ 29a Abs. 2 und 4).
(6) Die Hinterbliebenenrenten dürfen insgesamt nicht höher sein als die Rente des Arbeitnehmers, gegebenenfalls sind sie anteilig zu kürzen.
(7) War die Witwe bei Eintritt des Rentenfalls mehr als drei Jahre jünger als der Arbeitnehmer oder war der Witwer bei Eintritt des Rentenfalls weniger als vier Jahre älter als die Arbeitnehmerin, so verringert sich der Regelversorgungsprozentsatz von 60 v. H. auf
a) 58 v. H.,
wenndie Witwe höchstens vier Jahre jünger war bzw. der Witwer mindestens drei Jahre älter war,
b) 57 v. H.,
wenndie Witwe höchstens fünf Jahre jünger war bzw. der Witwer mindestens zwei Jahre älter war,
c) 55 v. H.,
wenndie Witwe höchstens sechs Jahre jünger war bzw. der Witwer mindestens ein Jahr älter war,
d) 54 v. H.,
wenndie Witwe mehr als sechs Jahre jünger war bzw. der Witwer weniger als ein Jahr älter, gleichaltrig oder jünger war.
Maßgeblich is […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
PKDBSa § 29c Hinterbliebenenrente: Text vorhanden, Beginn: (1) Die in Absatz 2 aufgezählten Hinterbliebenen der Arbeitnehmer der Abteilung Z 2002 haben Anspruch auf Hinterbliebenenrente nach Maßgabe dieses Paragrafen, soweit der Arbeitnehmer einen entsprechenden Umfang des Versicherungsschutzes gewählt hat (§ 29a Abs. 2 und 4), dieser Versicherungsschutz mindestens 36 Monate b […] Einen nummerierten Absatz 60 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11.

### Fall 36: FinDAG § 15
Verweis, um den es geht: „§ 14 Absatz 3“

Text der Vorschrift:
Finanzdienstleistungsaufsichtsgesetz
§ 15 Gesonderte Erstattung; Verordnungsermächtigung
[…] ine aufgrund des § 306 Absatz 1 Nummer 1, 2 oder 3 auch in Verbindung mit § 306 Absatz 2 oder des § 306a Absatz 2 auch in Verbindung mit Maßnahmen nach § 306a Absatz 4 jeweils auch in Verbindung mit § 1 Absatz 3 und 4 Satz 1, § 65 Absatz 2 und 3, § 67 Absatz 2, § 225 Satz 3 oder § 237 Absatz 1 des Versicherungsaufsichtsgesetzes vorgenommene Prüfung,
c) eine Durchsuchung nach § 306 Absatz 5 auch in Verbindung mit Maßnahmen nach § 306 Absatz 6 oder § 306a Absatz 3 auch in Verbindung mit Maßnahmen nach § 306a Absatz 4 des Versicherungsaufsichtsgesetzes,
5. (weggefallen)
6. durch die Beantragung der Bestellung oder Abberufung eines Sachwalters nach § 22l oder § 22o des Kreditwesengesetzes,
7. durch
a) die Bestellung eines Abwicklers nach § 39 Absatz 4 des Kapitalanlagegesetzbuchs in Verbindung mit § 38 Absatz 2 Satz 2 oder 3 des Kreditwesengesetzes,
b) eine Bekanntmachung nach § 21 Absatz 4 oder § 22 Absatz 5 oder § 39 Absatz 4 des Kapitalanlagegesetzbuchs in Verbindung mit § 38 Absatz 3 des Kreditwesengesetzes,
c) die Bestellung eines Abwicklers nach § 15 des Kapitalanlagegesetzbuchs,
d) eine Prüfung, die aufgrund des § 14 Absatz 2 Satz 2 bis 4 auch in Verbindung mit Maßnahmen nach § 14 Absatz 4 des Kapitalanlagengesetzbuches vorgenommen wird,
e) eine Durchsuchung, die aufgrund des § 14 Absatz 3 auch in Verbindung mit Maßnahmen nach § 14 Absatz 4 des Kapitalanlagengesetzbuches vorgenommen wird,
8. durch eine auf Grund des § 50 des Einlagensicherungsgesetzes oder des § 7 Absatz 3 Satz 4 des Anlegerentschädigungsgesetzes in Verbindung mit § 44 Absatz 1 des Kreditwesengesetzes, auch in Verbindung mit § 6 Absatz 3 Satz 3 des Anlegerentschädigungsgesetzes vorgenommene Prüfung,
9. (weggefallen)
10. durch
a) die Bestellung eines Abwicklers nach § 7 Absatz 1 Satz 2 des Zahlungsdiensteaufsichtsgesetzes, nach § 13 Absatz 3 Satz 1 des Zahlungsdiensteaufsichtsgesetzes in Verbindung mit § 38 Abs. 2 Satz 2 oder 4 des Kreditwesengesetzes, nach § 26 Abs. 3 oder 4, jeweils in Verbindung mit § 7 Absatz 1 Satz 2 des Zahlungsdiensteaufsichtsgesetzes, oder einer Aufsichtsperson nach § 21 Absatz 2 Satz 2 Nummer 3 des Zahlungsdiensteaufsichtsgesetzes,
b) eine Bekanntmachung nach § 7 Absatz 1 Satz 3, nach § 39 Absatz 3 oder 4, jeweils in Verbindung mit § 7 Absatz 1 Satz 3 oder eine Bekanntmachung nach § 13 Absatz 4 des Zahlungsdiensteaufsichtsgesetzes,
c) eine Prüfung, die vorgenommen wurde aufgrund
aa) des § 39 Absatz 3 oder Absatz 4, jeweils in Verbindung mit § 8 Absatz 2, 3 oder 4 oder § 19 Absatz 1 Satz 3 auch in Verbindung mit Maßnahmen nach § 19 Absatz 6 des Zahlungsdienstea […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
FinDAG § 14: als weggefallen geführt. Text: (leer)

### Fall 37: AnzV 2006 § 1
Verweis, um den es geht: „§ 24 Absatz 3c und § 24a Absatz 4a des Kreditwesengesetzes“

Text der Vorschrift:
Anzeigenverordnung
§ 1 Einreichungsverfahren
(1) Die Anzeigen und die Unterlagen, die nach dem Kreditwesengesetz zu erstatten oder vorzulegen sind und durch diese Verordnung näher bestimmt werden, sind vorbehaltlich abweichender Bestimmungen in dieser Verordnung jeweils in einfacher Ausfertigung der Aufsichtsbehörde im Sinne des § 1 Absatz 5 des Kreditwesengesetzes (Aufsichtsbehörde) und der für das Institut zuständigen Hauptverwaltung der Deutschen Bundesbank einzureichen. Anzeigen und Vorlagen von Unterlagen von Finanzholding-Gesellschaften und gemischten Finanzholding-Gesellschaften nach § 12a Absatz 1 Satz 3 und § 24 Absatz 3a des Kreditwesengesetzes sind der Hauptverwaltung, in deren Bereich das übergeordnete Unternehmen nach § 10a Absatz 2 Satz 1 des Kreditwesengesetzes oder das konglomeratsangehörige Unternehmen aus der Banken- und Wertpapierdienstleistungsbranche mit der höchsten Bilanzsumme seinen Sitz hat, einzureichen.
(2) Sofern die Bundesanstalt für Finanzdienstleistungsaufsicht (Bundesanstalt) Aufsichtsbehörde ist und der Bundesanstalt eine entsprechende Einverständniserklärung des Verbandes vorliegt, haben Kreditinstitute, die einem genossenschaftlichen Prüfungsverband angeschlossen sind oder durch die Prüfungsstelle eines Sparkassen- und Giroverbandes geprüft werden, die nach dieser Verordnung zu erstattenden Anzeigen und vorzulegenden Unterlagen, mit Ausnahme der Anzeige nach § 24 Absatz 1a Nummer 4 bis 6, Absatz 1c und 1d des Kreditwesengesetzes, über ihren Verband mit je einer weiteren, für diesen bestimmten Ausfertigung einzureichen. Der Verband hat die Anzeigen und Unterlagen an die Bundesanstalt und die für das betroffene Institut zuständige Hauptverwaltung der Deutschen Bundesbank in der in dieser Verordnung jeweils bestimmten Anzahl von Ausfertigungen mit seiner Stellungnahme, bei Sparkassen zusammen mit der Stellungnahme der Prüfungsstelle, unverzüglich weiterzuleiten. Die Bundesanstalt kann auf die gesonderte Stellungnahme der Prüfungsstelle verzichten.
(3) Soweit die Europäische Zentralbank Aufsichtsbehörde im Sinne des § 1 Absatz 5 Nummer 1 des Kreditwesengesetzes ist, sind § 24 Absatz 3c und § 24a Absatz 4a des Kreditwesengesetzes zu beachten.
(4) Auf Verlangen der Bundesanstalt oder der Deutschen Bundesbank ist für Anzeigen und Unterlagen ein elektronischer Einreichungsweg zu nutzen. Nähere Bestimmungen zum jeweiligen elektronischen Einreichungsweg treffen die Bundesanstalt und die Deutsche Bundesbank auf ihrer jeweiligen Internetseite.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
KredWG § 24a Errichtung einer Zweigniederlassung und Erbringung grenzüberschreitender Dienstleistungen in anderen Staaten des Europäischen Wirtschaftsraums: Text vorhanden, Beginn: (1) Ein CRR-Kreditinstitut hat der Bundesanstalt und der Deutschen Bundesbank unverzüglich nach Maßgabe des Satzes 2 die Absicht anzuzeigen, in einem anderen Staat des Europäischen Wirtschaftsraums
1. eine Zweigniederlassung zu errichten oder
2. ohne dort eine Zweigniederlassung zu errichten, vertraglich gebundene Verm […] Absatz 4a: (4a) (weggefallen)

### Fall 38: DEÜV § 36
Verweis, um den es geht: „§§ 26 Absatz 4, 28a, 28f Absatz 3 Satz 1, 28p Absatz 6a, §§ 106 bis 106c und 108 des Vierten Buches Sozialgesetzbuch“

Text der Vorschrift:
Datenerfassungs- und -übermittlungsverordnung
§ 36 Aufgaben der Datenstelle der Rentenversicherung
(1) Die Datenstelle der Rentenversicherung führt eine maschinelle Stammsatzdatei.
(2) Die Datenstelle der Rentenversicherung kann unvollständige und fehlerhafte Daten zurückweisen. Sie hat die für die Durchführung der Rentenversicherung erforderlichen Daten aus den an sie erstatteten oder weitergeleiteten Meldungen unverzüglich an den zuständigen Träger der Rentenversicherung weiterzuleiten. Werden bei der Übernahme von Daten in das Versicherungskonto Unstimmigkeiten festgestellt, hat der zuständige Träger der Rentenversicherung diese mit den beteiligten Stellen aufzuklären.
(3) Die Datenstelle der Rentenversicherung hat die für die Aufgabenerfüllung der Bundesagentur für Arbeit erforderlichen Daten unverzüglich weiterzuleiten.
(4) Die Datenstelle der Rentenversicherung erstellt für alle in den Meldeverfahren beteiligten Sozialversicherungsträger zur Sicherung der Qualität der Meldungen nach den §§ 26 Absatz 4, 28a, 28f Absatz 3 Satz 1, 28p Absatz 6a, §§ 106 bis 106c und 108 des Vierten Buches Sozialgesetzbuch Kernprüfprogramme; § 28b Absatz 4 des Vierten Buches Sozialgesetzbuch gilt. Die Datenstelle der Rentenversicherung kann mit den beteiligten Sozialversicherungsträgern durch Verwaltungsvereinbarung eine von Satz 1 abweichende Zuständigkeit für die Erstellung eines Kernprüfprogramms festlegen. Für alle weiteren in Satz 1 nicht genannten Meldeverfahren ist der Spitzenverband Bund der Krankenkassen zuständig. Soweit Meldungen an berufsständische Versorgungseinrichtungen betroffen sind, ist die Arbeitsgemeinschaft berufsständischer Versorgungseinrichtungen e. V. an der Erstellung der Gemeinsamen Grundsätze zu beteiligen. Nutzen Arbeitgeber oder andere Meldepflichtige ein systemgeprüftes Entgeltabrechnungsprogramm, so sind von diesen Programmen die Anforderungen der Kernprüfprogramme zu erfüllen. Die berufsständischen Versorgungseinrichtungen sollen die Kernprüfprogramme nutzen; das Nähere über das Verfahren und die Kostenbeteiligung regeln die Arbeitsgemeinschaft berufsständischer Versorgungseinrichtungen e. V. und die Datenstelle der Rentenversicherung in einer Vereinbarung.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 4 § 28f Aufzeichnungspflicht, Nachweise der Beitragsabrechnung und der Beitragszahlung: Text vorhanden, Beginn: (1) Der Arbeitgeber hat für jeden Beschäftigten, getrennt nach Kalenderjahren, Entgeltunterlagen im Geltungsbereich dieses Gesetzes in deutscher Sprache zu führen und bis zum Ablauf des auf die letzte Prüfung (§ 28p) folgenden Kalenderjahres geordnet aufzubewahren. Satz 1 gilt nicht hinsichtlich der Beschäftigten in pr […] Einen nummerierten Absatz 6a führt die Quelle dort nicht; nummerierte Absätze: 1, 1a, 1b, 2, 3, 4.

### Fall 39: SprengV 1 § 1
Verweis, um den es geht: „§ 6 Absatz 6 Buchstabe c), die“

Text der Vorschrift:
Erste Verordnung zum Sprengstoffgesetz
§ 1 
(1) Die §§ 7 bis 13, 20 und 21, 22 Abs. 1 und 2 und § 23 des Sprengstoffgesetzes sind nicht anzuwenden auf den Erwerb, die Aufbewahrung und bestimmungsgemäße Verwendung von Gegenständen mit Explosivstoff und pyrotechnischen Gegenständen der Kategorie P2 (§ 6 Absatz 6 Buchstabe c), die in der Schiffahrt oder in der Luft- und Raumfahrt zur Rettung von Menschen oder als Signalmittel bestimmt sind, soweit diese Gegenstände vom Reeder, vom Schiffseigner, vom Luftfahrtunternehmer oder von deren Beauftragten erworben sowie von Personen aufbewahrt oder verwendet werden, die ein nautisches Patent, einen Matrosenbrief oder ein Befähigungszeugnis zum Rettungsbootsmann besitzen oder als Flug- oder Flugbegleitpersonal tätig sind und die im Rahmen ihrer Berufsausbildung im Umgang mit den genannten Gegenständen und den dabei zu beachtenden Vorschriften unterwiesen worden sind.
(2) Die §§ 7 bis 14, 20 und 21, 22 Abs. 1 und 2, die §§ 23, 27 sowie § 28 des Gesetzes, soweit er sich auf § 22 Abs. 1 und 2 und § 23, und bei Jugendlichen, die das 16. Lebensjahr vollendet haben, auch auf § 22 Abs. 3 bezieht, sind nicht anzuwenden auf den Erwerb, die Aufbewahrung, die bestimmungsgemäße Verwendung und das Verbringen von pyrotechnischen Gegenständen der Kategorie P2, die beim Wasser- und Luftsport oder beim Bergsteigen zur Rettung von Menschen oder als Signalmittel bestimmt sind, soweit diese Gegenstände von Personen erworben, aufbewahrt, verwendet oder verbracht werden, die
1. ein nautisches Patent, einen Matrosenbrief oder ein Befähigungszeugnis zum Rettungsbootsmann besitzen und im Rahmen ihrer Berufsausbildung im Umgang mit den genannten Gegenständen und den dabei zu beachtenden Vorschriften unterwiesen worden sind,
2. einen amtlichen Berechtigungsschein für das Führen von Motorwasserfahrzeugen des Katastrophenschutzes, ein Sporthochseeschifferzeugnis, einen amtlichen Sportbootführerschein, einen Führerschein des Deutschen Segler-Verbandes oder des Deutschen Motor-Yachtverbandes oder einen Wasser- oder Bergwachtausweis des Roten Kreuzes oder einen Ausweis der Deutschen Lebensrettungsgesellschaft oder der Deutschen Gesellschaft zur Rettung Schiffbrüchiger besitzen oder
3. einen Befähigungsnachweis zum Führen von Hängegleitern, von Gleitflugzeugen und von Ultraleichtflugzeugen des Deutschen Hängegleiterverbandes, des Deutschen Aero-Clubs oder einer anderen vom Bundesministerium für Verkehr und digitale Infrastruktur anerkannten Stelle besitzen.
Im Falle der Nummern 2 und 3 muß aus dem Befähigungsnachweis hervorgehen, daß der Inhaber im Rahmen seiner Ausbildung im Umgang mit den  […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SprengV 1 § 6 : Text vorhanden, Beginn: (1) Sonstige explosionsgefährliche Stoffe nach § 1 Absatz 4 Nummer 1 und 2 des Sprengstoffgesetzes und Sprengzubehör müssen in ihrer Zusammensetzung und Beschaffenheit den in der Anlage 1 bezeichneten Anforderungen entsprechen. Bei Gegenständen und Stoffen, die in anderen Mitgliedstaaten der Europäischen Union hergeste […] Einen nummerierten Absatz 6 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4.

### Fall 40: WaffGBundFreistV § 2
Verweis, um den es geht: „§ 42 Absatz 1, 5 und 6“

Text der Vorschrift:
Waffengesetz-Bund-Freistellungsverordnung
§ 2 Nicht anwendbare Vorschriften des Waffenrechts
Keine Anwendung finden auf die Behörden, Dienststellen und Gerichte nach § 1 sowie deren Bedienstete, soweit diese dienstlich tätig werden:
1. aus dem Waffengesetz:
a) § 2 Absatz 1 bis 4 über die Grundsätze des Umgangs mit Waffen oder Munition und die Waffenliste,
b) § 10 über die Erteilung von Erlaubnissen zum Erwerb, Besitz, Führen und Schießen,
c) § 12 Absatz 4 über Ausnahmen von den Erlaubnispflichten,
d) § 25a über Anordnungen zur Kennzeichnung,
e) § 26 über nichtgewerbsmäßige Waffenherstellung,
f) § 27 Absatz 1 und 3 sowie Absatz 7 Satz 1 über Schießstätten und das Schießen durch Minderjährige auf Schießstätten,
g) § 27a über die sicherheitstechnische Prüfung von Schießstätten,
h) die §§ 29 bis 32 sowie § 33 Absatz 1 und 2 über das Verbringen und die Mitnahme von Waffen oder Munition in den, durch den oder aus dem Geltungsbereich des Waffengesetzes,
i) die §§ 36 bis 39 über Obhutspflichten sowie Anzeige-, Hinweis- und Nachweispflichten,
j) § 40 Absatz 1 über verbotene Waffen,
k) § 42 Absatz 1, 5 und 6 über das Verbot des Führens von Waffen bei öffentlichen Veranstaltungen und Verordnungsermächtigungen für Verbotszonen,
l) § 42a Absatz 1 über das Verbot des Führens von Anscheinswaffen und bestimmten tragbaren Gegenständen und
m) § 58 über Altbesitz und Übergangsvorschriften;
2. aus der Allgemeinen Waffengesetz-Verordnung:
a) die §§ 9 bis 11 über die Benutzung von Schießstätten,
b) § 13 über die Aufbewahrung von Waffen oder Munition und
c) die §§ 22 bis 25 über die Ausbildung in der Verteidigung mit Schusswaffen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
WaffG 2002 § 42 Verbot des Führens von Waffen und Messern bei öffentlichen Veranstaltungen; Verordnungsermächtigungen für Verbotszonen: Text vorhanden, Beginn: (1) Wer an öffentlichen Vergnügungen, Volksfesten, Sportveranstaltungen, Messen, Ausstellungen, Märkten oder ähnlichen öffentlichen Veranstaltungen teilnimmt, darf keine Waffen im Sinne des § 1 Abs. 2 führen. Dies gilt auch, wenn für die Teilnahme ein Eintrittsgeld zu entrichten ist, sowie für Theater-, Kino-, und Disk […] Einen nummerierten Absatz 6 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4, 4a, 5.
