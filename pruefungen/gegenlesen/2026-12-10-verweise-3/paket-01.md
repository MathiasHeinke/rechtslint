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

### Fall 1: ARegV § 11
Verweis, um den es geht: „§ 17 Absatz 1, den §§ 17a und 17b, des § 12b Absatz 1 Satz 3 Nummer 7“

Text der Vorschrift:
Anreizregulierungsverordnung
§ 11 Beeinflussbare und nicht beeinflussbare Kostenanteile
(1) Als nicht beeinflussbare Kostenanteile gelten dauerhaft nicht beeinflussbare Kostenanteile und vorübergehend nicht beeinflussbare Kostenanteile.
(2) Als dauerhaft nicht beeinflussbare Kostenanteile gelten Kosten oder Erlöse aus
1. gesetzlichen Abnahme- und Vergütungspflichten,
2. Konzessionsabgaben,
3. Betriebssteuern,
4. erforderlicher Inanspruchnahme vorgelagerter Netzebenen,
5. der Nachrüstung von Wechselrichtern nach § 10 Absatz 1 der Systemstabilitätsverordnung und der Nachrüstung von Anlagen zur Erzeugung von Strom aus erneuerbaren Energien und aus Kraft-Wärme-Kopplung gemäß § 22 der Systemstabilitätsverordnung,
6. genehmigten Investitionsmaßnahmen nach § 23, soweit sie nicht zu den Kosten nach § 17 Absatz 1, den §§ 17a und 17b, des § 12b Absatz 1 Satz 3 Nummer 7 oder des Flächenentwicklungsplans nach § 5 des Windenergie-auf-See-Gesetzes gehören und soweit sie dem Inhalt der Genehmigung nach durchgeführt wurden sowie in der Regulierungsperiode kostenwirksam sind und die Genehmigung nicht aufgehoben worden ist,
6a. der Auflösung des Abzugsbetrags nach § 23 Absatz 2a,
7. Mehrkosten für die Errichtung, den Betrieb und die Änderung von Erdkabeln nach § 43 Absatz 1 Satz 1 Nummer 2 und Absatz 2 Satz 1 Nummer 2 des Energiewirtschaftsgesetzes, soweit diese nicht nach Nummer 6 berücksichtigt werden und soweit die Kosten bei effizientem Netzbetrieb entstehen,
8. vermiedenen Netzentgelten im Sinne von § 18 der Stromnetzentgeltverordnung, § 13 Absatz 2 des Energiefinanzierungsgesetzes und § 6 Absatz 4 und § 13 Absatz 5 des Kraft-Wärme-Kopplungsgesetzes,
8a. (weggefallen)
8b. Zahlungen an Städte oder Gemeinden nach Maßgabe von § 5 Absatz 4 der Stromnetzentgeltverordnung,
9. betrieblichen und tarifvertraglichen Vereinbarungen zu Lohnzusatz- und Versorgungsleistungen, soweit diese in der Zeit vor dem 31. Dezember 2016 abgeschlossen worden sind,
10. der im gesetzlichen Rahmen ausgeübten Betriebs- und Personalratstätigkeit,
11. der Berufsausbildung und Weiterbildung im Unternehmen und von Betriebskindertagesstätten für Kinder der im Netzbereich beschäftigten Betriebsangehörigen,
12. Entscheidungen über die grenzüberschreitende Kostenaufteilung nach Artikel 12 der Verordnung (EU) Nr. 347/2013 des Europäischen Parlaments und des Rates vom 17. April 2013 zu Leitlinien für die transeuropäische Energieinfrastruktur und zur Aufhebung der Entscheidung Nr. 1364/2006/EG und zur Änderung der Verordnungen (EG) Nr. 713/2009, (EG) Nr. 714/2009 und (EG) Nr. 715/2009 (ABl. L 115 vom 25.4.2013, S. 39), die zuletzt durch die Delegierte Verordnung (EU) 2020/389 (ABl. L 74 vom 11 […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ARegV: Eine Einheit „17b“ ist nicht vorhanden. Benachbarte Einheiten: § 14, § 15, § 16, § 17, § 18, § 19, § 20.

### Fall 2: StPO § 100b
Verweis, um den es geht: „§ 4 Absatz 3“

Text der Vorschrift:
Strafprozeßordnung
§ 100b Online-Durchsuchung
[…] - und bandenmäßige Verleitung zur missbräuchlichen Asylantragstellung nach § 84a Absatz 1,
3. aus dem Aufenthaltsgesetz:
a) Einschleusen von Ausländern nach § 96 Absatz 2,
b) Einschleusen mit Todesfolge oder gewerbs- und bandenmäßiges Einschleusen nach § 97,
4. aus dem Außenwirtschaftsgesetz:
a) Straftaten nach § 17 Absatz 1, 2 und 3, jeweils auch in Verbindung mit Absatz 6 oder 7,
b) Straftaten nach § 18 Absatz 7 und 8, jeweils auch in Verbindung mit Absatz 10,
5. aus dem Betäubungsmittelgesetz:
a) besonders schwerer Fall einer Straftat nach § 29 Absatz 1 Satz 1 Nummer 1, 5, 6, 10, 11 oder 13, Absatz 3 unter der in § 29 Absatz 3 Satz 2 Nummer 1 genannten Voraussetzung,
b) eine Straftat nach den §§ 29a, 30 Absatz 1 Nummer 1, 2, 4, § 30a,
5a. aus dem Konsumcannabisgesetz:Straftaten nach § 34 Absatz 4 Nummer 1, 3 oder Nummer 4,
5b. aus dem Medizinal-Cannabisgesetz:Straftaten nach § 25 Absatz 5 Nummer 1, 3 oder Nummer 4,
6. aus dem Gesetz über die Kontrolle von Kriegswaffen:
a) eine Straftat nach § 19 Absatz 2 oder § 20 Absatz 1, jeweils auch in Verbindung mit § 21,
b) besonders schwerer Fall einer Straftat nach § 22a Absatz 1 in Verbindung mit Absatz 2,
7. aus dem Grundstoffüberwachungsgesetz:Straftaten nach § 19 Absatz 3,
8. aus dem Neue-psychoaktive-Stoffe-Gesetz:Straftaten nach § 4 Absatz 3 Nummer 1,
9. aus dem Völkerstrafgesetzbuch:
a) Völkermord nach § 6,
b) Verbrechen gegen die Menschlichkeit nach § 7,
c) Kriegsverbrechen nach den §§ 8 bis 12,
d) Verbrechen der Aggression nach § 13,
10. aus dem Waffengesetz:
a) besonders schwerer Fall einer Straftat nach § 51 Absatz 1 in Verbindung mit Absatz 2,
b) besonders schwerer Fall einer Straftat nach § 52 Absatz 1 Nummer 1 in Verbindung mit Absatz 5.
(3) Die Maßnahme darf sich nur gegen den Beschuldigten richten. Ein Eingriff in informationstechnische Systeme anderer Personen ist nur zulässig, wenn auf Grund bestimmter Tatsachen anzunehmen ist, dass
1. der in der Anordnung nach § 100e Absatz 3 bezeichnete Beschuldigte informationstechnische Systeme der anderen Person benutzt, und
2. die Durchführung des Eingriffs in informationstechnische Systeme des Beschuldigten allein nicht zur Erforschung des Sachverhalts oder zur Ermittlung des Aufenthaltsortes eines Mitbeschuldigten führen wird.
Die Maßnahme darf auch durchgeführt werden, wenn andere Personen unvermeidbar betroffen werden.
(4) § 100a Absatz 5 und 6 gilt mit Ausnahme von Absatz 5 Satz 1 Nummer 1 entsprechend. […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
KrWaffKontrG § 4 Beförderung außerhalb des Bundesgebietes: Text vorhanden, Beginn: (1) Wer Kriegswaffen, die außerhalb des Bundesgebietes ein- und ausgeladen und durch das Bundesgebiet nicht durchgeführt werden, mit Seeschiffen, die die Bundesflagge führen, oder mit Luftfahrzeugen, die in die Luftfahrzeugrolle der Bundesrepublik eingetragen sind, befördern will, bedarf der Genehmigung.
(2) Für die Be […] Einen nummerierten Absatz 3 führt die Quelle dort nicht; nummerierte Absätze: 1, 2.

### Fall 3: FinPlG Art 18
Verweis, um den es geht: „Artikel 1 und 2, 5 bis 7 und 9 bis 12“

Text der Vorschrift:
Finanzplanungsgesetz
Art 18 
Die Bestimmungen der Artikel 1 und 2, 5 bis 7 und 9 bis 12 treten am 1. Januar 1967 in Kraft. Im übrigen tritt dieses Gesetz am Tage nach seiner Verkündung in Kraft.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
FinPlG Art 5: als weggefallen geführt. Text: -

### Fall 4: ApoBetrO 1987 § 23
Verweis, um den es geht: „Absätze 1 bis 4“

Text der Vorschrift:
Apothekenbetriebsordnung
§ 23 Dienstbereitschaft
(1) Apotheken sind zur ständigen Dienstbereitschaft verpflichtet. Die zuständige Behörde befreit einen Teil der Apotheken ganz oder teilweise zu folgenden Zeiten von der Pflicht zur Dienstbereitschaft:
1. montags bis sonnabends von 0:00 Uhr bis 8:00 Uhr,
2. montags bis freitags von 18:30 Uhr bis 24:00 Uhr,
3. sonnabends von 14:00 Uhr bis 24:00 Uhr,
4. am 24. und 31. Dezember von 14:00 Uhr bis 24:00 Uhr,
5. sonntags und an gesetzlichen Feiertagen.
(2) Von der Verpflichtung zur Dienstbereitschaft kann die zuständige Behörde für die Dauer der ortsüblichen Schließzeiten, der Mittwochnachmittage, Sonnabende oder der Betriebsferien und, sofern ein berechtigter Grund vorliegt, auch außerhalb dieser Zeiten befreien, wenn die Arzneimittelversorgung in dieser Zeit durch eine andere Apotheke, die sich auch in einer anderen Gemeinde befinden kann, sichergestellt ist.
(3) Während der Zeiten nach Absatz 1 Satz 2 genügt es zur Gewährleistung der Dienstbereitschaft, wenn sich der Apothekenleiter oder eine vertretungsberechtigte Person in unmittelbarer Nachbarschaft zu den Apothekenbetriebsräumen aufhält und jederzeit erreichbar ist. Die zuständige Behörde kann in begründeten Einzelfällen einen Apothekenleiter auf Antrag von der Verpflichtung nach Satz 1 befreien, wenn der Apothekenleiter oder eine vertretungsberechtigte Person jederzeit erreichbar und die Arzneimittelversorgung in einer für den Kunden zumutbaren Weise sichergestellt ist.
(5) An nicht dienstbereiten Apotheken ist für Patienten oder andere Kunden an deutlich sichtbarer Stelle ein gut lesbarer Hinweis auf die nächstgelegenen dienstbereiten Apotheken anzubringen.
(6) Apotheken, die Krankenhäuser mit Arzneimitteln und apothekenpflichtigen Medizinprodukten versorgen, haben unbeschadet der Vorschriften der Absätze 1 bis 4 mit dem Träger des Krankenhauses eine Dienstbereitschaftsregelung zu treffen, die die ordnungsgemäße Arzneimittelversorgung des Krankenhauses und Beratung durch einen Apotheker der Apotheke gewährleistet.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ApoBetrO 1987 § 23 Dienstbereitschaft: Text vorhanden, Beginn: (1) Apotheken sind zur ständigen Dienstbereitschaft verpflichtet. Die zuständige Behörde befreit einen Teil der Apotheken ganz oder teilweise zu folgenden Zeiten von der Pflicht zur Dienstbereitschaft:
1. montags bis sonnabends von 0:00 Uhr bis 8:00 Uhr,
2. montags bis freitags von 18:30 Uhr bis 24:00 Uhr,
3. sonnabend […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 5, 6.

### Fall 5: GAPKondV Inhaltsübersicht
Verweis, um den es geht: „§ 14“

Text der Vorschrift:
GAP-Konditionalitäten-Verordnung
Inhaltsübersicht 
Kapitel 1
Allgemeine Vorschriften
§ 1 | Anwendungsbereich
Kapitel 2
GLÖZ-Standards
Abschnitt 1
Erhaltung von Dauergrünland
§ 2 | Fälle, in denen keine Genehmigung nach § 5 des GAP-Konditionalitäten-Gesetzes erforderlich ist
§ 3 | Antrag auf Genehmigung der Umwandlung von Dauergrünland
§ 4 | Anlage von Ersatzflächen bei genehmigter Umwandlung
§ 5 | Frist für die Anlage von Ersatzflächen
§ 6 | Geltungsdauer der Genehmigungen nach § 5 des GAP-Konditionalitäten-Gesetzes
§ 7 | Rückumwandlung bei einer Umwandlung entgegen § 5 des GAP-Konditionalitäten-Gesetzes
§ 8 | Nichtanwendbarkeit von § 6 des GAP-Konditionalitäten-Gesetzes in bestimmten Fällen
§ 9 | Anzeige der Umwandlung von Dauergrünland nach § 6 des GAP-Konditionalitäten-Gesetzes
§ 10 | Umwandlung von Dauergrünland nach § 7 des GAP-Konditionalitäten-Gesetzes
Abschnitt 2
Mindestschutz von Feuchtgebieten und Mooren
§ 11 | Gebietskulisse
§ 12 | Anbau in Paludikulturverfahren
§ 12a | Neuansaat, Neuanpflanzung und Rodung von Dauerkulturen
§ 13 | Überprüfung der Genehmigung zur erstmaligen oder vertieften Entwässerung landwirtschaftlicher Flächen
Abschnitt 3
Weitere GLÖZ-Standards
§ 14 | Verbot des Abbrennens von Stoppelfeldern
§ 15 | Schaffung von Pufferstreifen entlang von Gewässern
§ 16 | Bodenbearbeitung zur Begrenzung von Erosion
§ 17 | Mindestanforderungen an die Bodenbedeckung in den sensibelsten Zeiten
§ 18 | Fruchtwechsel auf Ackerland
Abschnitt 4
Landschaftselemente
§ 19 | Keine Beseitigung von Landschaftselementen
Abschnitt 5
Umweltsensibles Dauergrünland
§ 20 | Anzeigepflicht für Maßnahmen zur Grasnarbenerneuerung bei umweltsensiblem Dauergrünland
§ 21 | Rückumwandlung von umweltsensiblen Dauergrünlandflächen
Kapitel 3
Vorschriften der sozialen Konditionalität
§ 22 | Vorschriften der sozialen Konditionalität
Kapitel 4
Kontrollen, Mitteilungen und Sanktionen
Abschnitt 1
Allgemeine Vorschriften
§ 23 | Anzuwendende Vorschriften und Zuständigkeiten
Abschnitt 2
Kontrollen
§ 24 | Systematische Vor-Ort-Kontrollen
§ 25 | Mindestkontrollsatz
§ 26 | Auswahl der Kontrollstichprobe
§ 27 | Verwaltungskontrollen
§ 28 | Anlassbezogene Vor-Ort-Kontrollen
§ 29 | Kontrollbericht
Abschnitt 3
Mitteilungen über Verstöße gegen Vorschriften der sozialen Konditionalität
§ 30 | Inhalt und Zeitpunkt der Mitteilung
Abschnitt 4
Sanktionen
§ 31 | Sanktionierung bei Übertragung
§ 32 | Ausnahmen von Verwaltungssanktionen
§ 33 | Frühwarnsystem bei geringfügigen Verstößen
§ 34 | Abweichungen vom Regelsatz für Verwaltungssanktionen
§ 34a | Kumulation von Verstößen
Kapitel 5
Schlussbestimmungen
§ 35 | Inkrafttreten
Anlage 1 | Klass […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
GAPAusnV: Eine Einheit „14“ ist nicht vorhanden. Benachbarte Einheiten: keine.

### Fall 6: SGB 6 § 174
Verweis, um den es geht: „§§ 28d bis 28n und 28r“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Sechstes Buch (VI) - Gesetzliche Rentenversicherung - (Artikel 1 des Gesetzes v. 18. Dezember 1989, BGBl. I S. 2261, 1990 I S. 1337)
§ 174 Beitragszahlung aus dem Arbeitsentgelt und Arbeitseinkommen
(1) Für die Zahlung der Beiträge von Versicherungspflichtigen aus Arbeitsentgelt und von Hausgewerbetreibenden gelten die Vorschriften über den Gesamtsozialversicherungsbeitrag (§§ 28d bis 28n und 28r Viertes Buch).
(2) Für die Beitragszahlung
1. aus dem Arbeitseinkommen von Seelotsen,
2. aus Vorruhestandsgeld,
3. aus der maßgebenden beitragspflichtigen Einnahme für Entwicklungshelfer, für Personen, die für eine begrenzte Zeit im Ausland beschäftigt sind, für sekundierte Personen oder für die sonstigen im Ausland beschäftigten Personen
gilt Absatz 1 entsprechend.
(3) Für die Beitragszahlung nach Absatz 2 gelten als Arbeitgeber
1. die Lotsenbrüderschaften,
2. die zur Zahlung des Vorruhestandsgeldes Verpflichteten,
3. die antragstellenden Stellen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 6: Eine Einheit „28d“ ist nicht vorhanden. Benachbarte Einheiten: § 28, § 29, § 30, § 31.

### Fall 7: SGB 6 § 174
Verweis, um den es geht: „§§ 28d bis 28n und 28r“

Text der Vorschrift:
Sozialgesetzbuch (SGB) Sechstes Buch (VI) - Gesetzliche Rentenversicherung - (Artikel 1 des Gesetzes v. 18. Dezember 1989, BGBl. I S. 2261, 1990 I S. 1337)
§ 174 Beitragszahlung aus dem Arbeitsentgelt und Arbeitseinkommen
(1) Für die Zahlung der Beiträge von Versicherungspflichtigen aus Arbeitsentgelt und von Hausgewerbetreibenden gelten die Vorschriften über den Gesamtsozialversicherungsbeitrag (§§ 28d bis 28n und 28r Viertes Buch).
(2) Für die Beitragszahlung
1. aus dem Arbeitseinkommen von Seelotsen,
2. aus Vorruhestandsgeld,
3. aus der maßgebenden beitragspflichtigen Einnahme für Entwicklungshelfer, für Personen, die für eine begrenzte Zeit im Ausland beschäftigt sind, für sekundierte Personen oder für die sonstigen im Ausland beschäftigten Personen
gilt Absatz 1 entsprechend.
(3) Für die Beitragszahlung nach Absatz 2 gelten als Arbeitgeber
1. die Lotsenbrüderschaften,
2. die zur Zahlung des Vorruhestandsgeldes Verpflichteten,
3. die antragstellenden Stellen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
SGB 6: Eine Einheit „28r“ ist nicht vorhanden. Benachbarte Einheiten: § 28, § 29, § 30, § 31.

### Fall 8: GGVSEB § 13
Verweis, um den es geht: „Absatzes 9“

Text der Vorschrift:
Gefahrgutverordnung Straße, Eisenbahn und Binnenschifffahrt
§ 13 Ergänzende Zuständigkeiten der Benannten Stellen für Druckgefäße
(1) Die nach § 16 Absatz 1 der Ortsbewegliche-Druckgeräte-Verordnung anerkannten Benannten Stellen sind zuständig für
1. die Bescheinigung über die Zulassung einer Änderung nach Absatz 1.8.7.2.2.3 ADR/RID;
2. die Aufgaben nach Unterabschnitt 4.1.4.1 Verpackungsanweisung P 200 mit Ausnahme des Absatzes 9 ADR/RID im Einvernehmen mit dem Bundesministerium für Digitales und Verkehr;
3. die Festlegung der Prüffristen nach Unterabschnitt 4.1.4.1 Verpackungsanweisung P 200 Absatz 9 ADR/RID im Einvernehmen mit der Bundesanstalt für Materialforschung und -prüfung;
4. die Prüfung und Zulassung der Druckgefäße nach Absatz 6.2.1.4.1 ADR/RID;
5. die Anerkennung des Qualitätssicherungsprogramms nach Absatz 6.2.1.4.2 ADR/RID;
6. die wiederkehrenden Prüfungen nach den Absätzen 6.2.1.6.1 und 6.2.1.6.2 ADR/RID und
7. die Bewertung der Eignung des Herstellers nach Absatz 6.2.1.7.2 ADR/RID.
(2) Die Benannten Stellen müssen dabei die in den Abschnitten 1.8.7 und 1.8.8 ADR/RID festgelegten Verfahren für die Konformitätsbewertung und für die wiederkehrenden Prüfungen anwenden.
(3) Absatz 1 Nummer 1 und Nummer 4 bis 7 sowie Absatz 2 gelten nicht, sofern diese Aufgaben in den Geltungsbereich der Ortsbewegliche-Druckgeräte-Verordnung fallen.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
GGVSEB § 13 Ergänzende Zuständigkeiten der Benannten Stellen für Druckgefäße: Text vorhanden, Beginn: (1) Die nach § 16 Absatz 1 der Ortsbewegliche-Druckgeräte-Verordnung anerkannten Benannten Stellen sind zuständig für
1. die Bescheinigung über die Zulassung einer Änderung nach Absatz 1.8.7.2.2.3 ADR/RID;
2. die Aufgaben nach Unterabschnitt 4.1.4.1 Verpackungsanweisung P 200 mit Ausnahme des Absatzes 9 ADR/RID im Einv […] Einen nummerierten Absatz 9 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3.
