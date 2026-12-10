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

### Fall 57: GewO § 146
Verweis, um den es geht: „§ 133 Abs. 2 Satz 1“

Text der Vorschrift:
Gewerbeordnung
§ 146 Verletzung sonstiger Vorschriften über die Ausübung eines Gewerbes
[…]  Halbsatz, zuwiderhandelt,
8. einer vollziehbaren Anordnung nach § 70a Abs. 1, auch in Verbindung mit § 60b Abs. 2, zuwiderhandelt, durch die die Teilnahme an einer dort genannten Veranstaltung
a) zum Zwecke der Ausübung einer Tätigkeit nach § 34f Absatz 1 Satz 1 oder § 34h Absatz 1 Satz 1 oder
b) zum Zwecke der Ausübung einer sonstigen gewerbsmäßigen Tätigkeit untersagt wird,
9. entgegen § 70a Abs. 3 das Versteigerergewerbe auf einer Veranstaltung im Sinne der §§ 64 bis 68 ausübt,
10. (weggefallen)
11. einer Rechtsverordnung nach § 71b Abs. 2 Satz 1 in Verbindung mit § 34a Abs. 2, § 34b Abs. 8, § 34e Absatz 1 Satz 1 Nummer 2, 4 oder 7, Absatz 2 oder 3 oder einer vollziehbaren Anordnung auf Grund einer solchen Rechtsverordnung zuwiderhandelt, soweit die Rechtsverordnung für einen bestimmten Tatbestand auf diese Bußgeldvorschrift verweist,
11a. einer Rechtsverordnung nach § 71b Abs. 2 Satz 1 in Verbindung mit § 34c Abs. 3, § 34g Absatz 1 Satz 1 oder Absatz 2 Satz 1 Nummer 1, 2 oder Nummer 4 oder Satz 2, § 34j oder § 34l Absatz 1 Nummer 1, 2 oder 4 Buchstabe b oder Absatz 2 oder einer vollziehbaren Anordnung auf Grund dieser Rechtsverordnung zuwiderhandelt, soweit die Rechtsverordnung für einen bestimmten Tatbestand auf diese Bußgeldvorschrift verweist oder
12. entgegen einer nach § 133 Abs. 2 Satz 1 ergangenen Rechtsverordnung die Berufsbezeichnung "Baumeister" oder eine Berufsbezeichnung führt, die das Wort "Baumeister" enthält und auf eine Tätigkeit im Baugewerbe hinweist.
(3) Die Ordnungswidrigkeit kann in den Fällen des Absatzes 2 Nr. 8 Buchstabe a mit einer Geldbuße bis zu fünfzigtausend Euro, in den Fällen der Absätze 1 und 2 Nummer 1a und 11a mit einer Geldbuße bis zu fünftausend Euro, in den Fällen des Absatzes 2 Nr. 4 und 7 mit einer Geldbuße bis zu zweitausendfünfhundert Euro, in den übrigen Fällen des Absatzes 2 mit einer Geldbuße bis zu eintausend Euro geahndet werden. […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
GewO § 133 Befugnis zur Führung des Baumeistertitels: Text vorhanden, Beginn: Die Befugnis zur Führung des Meistertitels in Verbindung mit einer anderen Bezeichnung, die auf eine Tätigkeit im Baugewerbe hinweist, insbesondere des Titels Baumeister und Baugewerksmeister, wird durch Rechtsverordnung der Bundesregierung*) mit Zustimmung des Bundesrates geregelt.
-----
*) Zuständige Stelle gemäß Art […] Einen nummerierten Absatz 2 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 58: GwG 2017 § 55
Verweis, um den es geht: „§ 50c Absatz 2 Nummer 5“

Text der Vorschrift:
Geldwäschegesetz
§ 55 Zusammenarbeit mit anderen Behörden
[…] ichtsbehörden nach § 51 erforderlich ist. Die zuständige Aufsichtsbehörde übermittelt im Einzelfall von Amts wegen sämtliche Informationen an die zuständige Verwaltungsbehörde, soweit diese für die Erfüllung der Aufgaben der Verwaltungsbehörde erforderlich sind. Bei Anhaltspunkten für strafrechtliche Verstöße informieren die Aufsichtsbehörden unverzüglich die zuständigen Strafverfolgungsbehörden.
(2) Die nach § 155 Absatz 2 der Gewerbeordnung in Verbindung mit dem jeweiligen Landesrecht nach § 14 Absatz 1 der Gewerbeordnung zuständigen Behörden übermitteln auf Ersuchen den nach § 50 Nummer 9 zuständigen Aufsichtsbehörden kostenfrei die Daten aus der Gewerbeanzeige gemäß den Anlagen 1 bis 3 der Gewerbeanzeigenverordnung über Verpflichtete nach § 2 Absatz 1, soweit die Kenntnis dieser Daten zur Wahrnehmung der Aufgaben der Aufsichtsbehörden nach § 51 erforderlich ist.
(3) Die Registerbehörde nach § 11a Absatz 1 der Gewerbeordnung übermittelt auf Ersuchen den nach § 50 Nummer 9 zuständigen Aufsichtsbehörden kostenfrei die in § 6 der Finanzanlagenvermittlungsverordnung und die in § 8 der Versicherungsvermittlungsverordnung genannten Daten, soweit die Kenntnis dieser Daten zur Wahrnehmung der Aufgaben der Aufsichtsbehörden nach § 51 erforderlich ist.
(3b) Zur Aufgabenwahrnehmung nach § 50c Absatz 2 Nummer 5 sind die Koordinierenden Stellen der Länder befugt, bei den zuständigen Finanzbehörden die Mitteilung von Name und Anschrift zu den durch die Aufsichtsbehörden des Landes nach § 50 Nummer 9 zu beaufsichtigenden Verpflichteten im Sinne des § 2 Absatz 1 Nummer 13, 14 oder 16, geordnet nach Wirtschaftszweigen und Betriebsgrößenklassen, zu verlangen. Sammelersuchen sind zulässig.
(4) Weitergehende Befugnisse der Aufsichtsbehörden zur Verarbeitung von personenbezogenen Daten nach anderen Rechtsvorschriften bleiben unberührt.
(5) In grenzüberschreitenden Fällen koordinieren die zusammenarbeitenden Aufsichtsbehörden und die in § 54 Absatz 3 genannten Stellen ihre Maßnahmen. Unterhält ein Verpflichteter, der seinen Sitz in einem anderen Mitgliedstaat der Europäischen Union hat, eine oder mehrere Zweigstellen oder Zweigniederlassungen in Deutschland, so arbeiten die in Satz 1 genannten Aufsichtsbehörden und Stellen mit den zuständigen Behörden des Mitgliedstaats zusammen, in dem der Verpflichtete seinen Hauptsitz hat.
(6) Soweit die Aufsichtsbehörden die Aufsicht über die Verpflichteten nach § 2 Absatz 1 Nummer 1 bis 3 und 6 bis 9 ausüben, stellen sie der Europäischen Bankenaufsichtsbehörde auf deren Verlangen alle Informationen zur Verfügung, die erforderlich sind […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
GwG 2017: Eine Einheit „50c“ ist nicht vorhanden. Benachbarte Einheiten: § 47, § 48, § 49, § 50, § 51, § 51a, § 52, § 53.

### Fall 59: KWKG 2016 § 33a
Verweis, um den es geht: „§ 8d“

Text der Vorschrift:
Kraft-Wärme-Kopplungsgesetz
§ 33a Verordnungsermächtigungen zur Ausschreibung der Zuschlagzahlungen für KWK-Anlagen
[…] halb einer bestimmten Frist aufzunehmen oder wieder aufzunehmen ist, wobei nach neuen oder modernisierten KWK-Anlagen differenziert werden kann,
b) für den Fall, dass die KWK-Anlage nicht, nicht rechtzeitig oder nicht in ausreichendem Umfang in Dauerbetrieb genommen wird oder die tatsächliche elektrische KWK-Leistung der KWK-Anlage nicht dem Gebot entspricht, eine Pflicht zu einer Geldzahlung vorzusehen und deren Höhe und die Voraussetzungen für die Zahlungspflicht oder die Kürzung oder den Wegfall des Anspruchs auf finanzielle Förderung zu regeln, wobei nach neuen oder modernisierten KWK-Anlagen differenziert werden kann,
c) Kriterien für einen Ausschluss von Bietern zu regeln,
d) die Möglichkeit vorzusehen, die im Rahmen der Ausschreibungen vergebenen Ausschreibungszuschläge oder Förderberechtigungen nach Ablauf einer angemessenen Frist zu entziehen oder zu ändern und danach erneut zu vergeben, oder die Dauer oder Höhe des Anspruchs nach § 8a nach Ablauf einer bestimmten Frist zu ändern,
7. zur laufenden Überprüfung des Vorliegens der Voraussetzungen nach § 8a Absatz 2 Nummer 2 und 3 und § 33a Absatz 1 Nummer 2 Buchstabe a und zu einer Verringerung oder einem Wegfall des Anspruchs auf Zuschlagzahlung oder der Pflicht zu einer Geldzahlung oder einer entsprechenden Anwendung des § 8d für den Fall, dass diese Voraussetzungen nicht vorliegen oder während des Betriebs der KWK-Anlage wegfallen, wobei nach neuen oder modernisierten KWK-Anlagen unterschieden werden kann,
8. zu der Art, der Form und dem Inhalt der Veröffentlichung der Bekanntmachung von Ausschreibungen, der Ausschreibungsergebnisse und der erforderlichen Mitteilungen an die Netzbetreiber, das Bundesamt für Wirtschaft und Ausfuhrkontrolle und das Umweltbundesamt,
9. zu Auskunftsrechten der Bundesnetzagentur gegenüber anderen Behörden, soweit dies für die Ausschreibungen erforderlich ist,
10. zu Mitteilungs- und Vorlagepflichten des Betreibers der KWK-Anlage und des zuständigen Netzbetreibers, insbesondere dazu, ob eine Steuerbefreiung im Sinn des § 8a Absatz 5 vorliegt, sowie zu den Pflichten nach § 15 sowie zu einer Verringerung oder einem Wegfall des Anspruchs auf Zuschlagszahlung oder der Pflicht zu einer Geldzahlung für den Fall der Verletzung dieser Pflichten,
11. zur Übertragbarkeit von Ausschreibungszuschlägen oder Förderberechtigungen vor der Inbetriebnahme der KWK-Anlage und ihrer verbindlichen Zuordnung zu einer KWK-Anlage, insbesondere zu
a) den zu beachtenden Frist- und Formerfordernissen und Mitteilungspflichten,
b) dem Kreis der berechtigten Personen und zu den an diese Personen zu […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
KWKG 2016: Eine Einheit „8d“ ist nicht vorhanden. Benachbarte Einheiten: § 5, § 6, § 7, § 7a, § 7b, § 7c, § 7d, § 7e, § 8, § 8a, § 8b, § 8c.

### Fall 60: VZOG § 4
Verweis, um den es geht: „§ 1 Abs. 6, § 2 Abs. 1 und 2 bis 6, § 3 Abs. 1 Satz 2 und Abs. 2 bis 4“

Text der Vorschrift:
Vermögenszuordnungsgesetz
§ 4 Grundvermögen von Kapitalgesellschaften
(1) Der Präsident der Treuhandanstalt oder eine von ihm zu ermächtigende Person kann durch Bescheid feststellen, welcher Kapitalgesellschaft, deren sämtliche Anteile sich unmittelbar oder mittelbar in der Hand der Treuhandanstalt befinden oder befunden haben, ein Grundstück oder Gebäude nach § 11 Abs. 2, § 23 des Treuhandgesetzes oder nach § 2 der Fünften Durchführungsverordnung zum Treuhandgesetz vom 12. September 1990 (GBl. I Nr. 60 S. 1466), die nach Anlage II Kapitel IV Abschnitt I Nr. 11 des Einigungsvertrages vom 31. August 1990 und der Vereinbarung vom 18. September 1990 in Verbindung mit Artikel 1 des Gesetzes vom 23. September 1990 (BGBl. 1990 II S. 885, 1241) fortgilt, in welchem Umfang übertragen ist. In den Fällen des § 2 der Fünften Durchführungsverordnung zum Treuhandgesetz muß der Bescheid die in deren § 4 Abs. 1 Satz 2 aufgeführten Angaben enthalten.
(2) Wenn der Bescheid unanfechtbar geworden ist, ersucht der Präsident der Treuhandanstalt die grundbuchführende Stelle nach Maßgabe von § 38 der Grundbuchordnung um Eintragung.
(3) § 1 Abs. 6, § 2 Abs. 1 und 2 bis 6, § 3 Abs. 1 Satz 2 und Abs. 2 bis 4 gelten sinngemäß.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
VZOG § 3 Grundbuchvollzug: Text vorhanden, Beginn: (1) Ist Gegenstand des Bescheides ein Grundstück oder Gebäude oder ein Recht an einem Grundstück oder Gebäude, so ersucht die zuständige Stelle das Grundbuchamt um Eintragung der insoweit in dem Bescheid getroffenen Feststellungen, sobald der Bescheid bestandskräftig geworden ist. Sind einer Person, die als Eigentümer  […] Einen nummerierten Absatz 4 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3.

### Fall 61: ODV § 31
Verweis, um den es geht: „Absatz 7“

Text der Vorschrift:
Ortsbewegliche-Druckgeräte-Verordnung
§ 31 Ordnungswidrigkeiten
[…]  b des Gefahrgutbeförderungsgesetzes handelt, wer vorsätzlich oder fahrlässig
1. als Hersteller entgegen § 3
a) Absatz 5 eine Aufzeichnung nicht, nicht richtig, nicht vollständig, nicht in der vorgeschriebenen Weise oder nicht rechtzeitig fertigt oder nicht oder nicht mindestens zehn Jahre aufbewahrt oder
b) Absatz 6 Satz 1 eine dort genannte Unterlage nicht oder nicht rechtzeitig vorlegt oder nicht oder nicht rechtzeitig beigibt,
2. als Bevollmächtigter entgegen § 4
a) Absatz 3 in Verbindung mit § 3 Absatz 5 eine Aufzeichnung nicht, nicht richtig, nicht vollständig, nicht in der vorgeschriebenen Weise oder nicht rechtzeitig fertigt oder nicht oder nicht mindestens zehn Jahre aufbewahrt,
b) Absatz 3 in Verbindung mit § 3 Absatz 6 Satz 1 eine dort genannte Unterlage nicht oder nicht rechtzeitig vorlegt oder nicht oder nicht rechtzeitig beigibt oder
c) Absatz 4 eine Eintragung nicht, nicht richtig, nicht vollständig oder nicht rechtzeitig macht,
3. als Einführer entgegen § 5
a) Absatz 4 Satz 3 eine Bescheinigung über die erstmalige Prüfung einem ortsbeweglichen Druckgerät beigibt,
b) Absatz 6 Satz 4 eine Aufzeichnung nicht, nicht richtig, nicht vollständig, nicht in der vorgeschriebenen Weise oder nicht rechtzeitig fertigt oder nicht oder nicht mindestens zehn Jahre aufbewahrt,
c) Absatz 7 eine Abschrift nicht bereithält oder eine technische Unterlage nicht oder nicht rechtzeitig vorlegt oder
d) Absatz 8 Satz 1 eine dort genannte Unterlage nicht oder nicht rechtzeitig aushändigt oder nicht oder rechtzeitig beigibt,
4. als Vertreiber entgegen § 6
a) Absatz 4 Satz 4 eine Aufzeichnung nicht, nicht richtig, nicht vollständig, nicht in der vorgeschriebenen Weise oder nicht rechtzeitig fertigt oder nicht oder nicht mindestens zehn Jahre aufbewahrt,
b) Absatz 5 Satz 1 eine dort genannte Unterlage nicht oder nicht rechtzeitig aushändigt oder nicht oder nicht rechtzeitig beifügt oder
c) Absatz 7 einen Hinweis nicht, nicht richtig oder nicht rechtzeitig gibt,
5. als Einführer oder Vertreiber entgegen § 9 Satz 2 in Verbindung mit
a) § 3 Absatz 5 eine Aufzeichnung nicht, nicht richtig, nicht vollständig, nicht in der vorgeschriebenen Weise oder nicht rechtzeitig fertigt oder nicht oder nicht mindestens zehn Jahre aufbewahrt oder
b) § 3 Absatz 6 Satz 1 eine dort genannte Unterlage nicht oder nicht rechtzeitig vorlegt oder nicht oder nicht rechtzeitig beigibt,
6. als Wirtschaftsakteur entgegen § 10
a) Absatz 1 einen dort genannten Wirtschaftsakteur nicht, nicht richtig oder nicht rechtzeitig benennt oder
b) Absatz 2 Satz 1 oder Satz 2 eine Maßnahme nicht duldet oder ein […]

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
ODV § 31 Ordnungswidrigkeiten: Text vorhanden, Beginn: (1) Ordnungswidrig im Sinne des § 10 Absatz 1 Nummer 1 Buchstabe a des Gefahrgutbeförderungsgesetzes handelt, wer vorsätzlich oder fahrlässig
1. als Hersteller entgegen § 3
a) Absatz 1 Satz 1 ein ortsbewegliches Druckgerät in Verkehr bringt,
b) Absatz 2 Satz 1 die Pi-Kennzeichnung nicht oder nicht rechtzeitig anbringt, […] Einen nummerierten Absatz 7 führt die Quelle dort nicht; nummerierte Absätze: 1, 2.

### Fall 62: NPBefVMVK § 10
Verweis, um den es geht: „§ 6 Abs. 1 Nr. 18, Abs. 2, § 7 Abs. 1 Nr. 3, § 8“

Text der Vorschrift:
Befahrensregelungsverordnung Küstenbereich Mecklenburg-Vorpommern
§ 10 
Diese Verordnung tritt am 10. Juli 1997 in Kraft. Gleichzeitig treten für den Bereich der Bundeswasserstraßen § 6 Abs. 1 Nr. 18, Abs. 2, § 7 Abs. 1 Nr. 3, § 8 der in § 1 Abs. 1 Nr. 1 genannten Verordnung, § 6 Abs. 1 Nr. 14, § 8 der in § 1 Abs. 1 Nr. 2 genannten Verordnung und § 6 Abs. 4 Nr. 12, § 8 der in § 1 Abs. 1 Nr. 3 genannten Verordnung außer Kraft.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
NPBefVMVK § 6 Biosphärenreservat "Südost-Rügen": Text vorhanden, Beginn: Es ist untersagt, die Bundeswasserstraßen in den Schutzzonen I und II des Biosphärenreservats "Südost-Rügen" außerhalb der Fahrwasser im Sinne des § 2 Abs. 1 Nr. 1 der Seeschiffahrtsstraßen-Ordnung oder der sonst von der Wasserstraßen- und Schifffahrtsverwaltung des Bundes für die durchgehende Schiffahrt aus Gründen de […] Einen nummerierten Absatz 2 führt die Quelle dort nicht; nummerierte Absätze: keine.

### Fall 63: PostBATZV § 2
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

### Fall 64: OSZEVorRV 2016 Art 2
Verweis, um den es geht: „Absatz 13“

Text der Vorschrift:
Verordnung über Vorrechte und Immunitäten der Organisation für Sicherheit und Zusammenarbeit in Europa (OSZE)
Art 2 
(1) OSZE-Institutionen im Sinne der Bestimmungen sind
a) das OSZE-Sekretariat,
b) das Büro für demokratische Institutionen und Menschenrechte,
c) der Hohe Kommissar für nationale Minderheiten,
d) der Beauftragte für Medienfreiheit.
(2) Absatz 12 der Bestimmungen findet, soweit dies zur Erfüllung ihres Auftrags erforderlich ist, auch Anwendung auf
a) die Mitglieder der Parlamentarischen Versammlung der OSZE,
b) die Mitarbeiter des Sekretariats der Parlamentarischen Versammlung der OSZE,
c) im Auftrag der OSZE tätige Sachverständige und
d) weitere Personalangehörige der OSZE-Institutionen und der OSZE-Missionen, soweit sie nicht bereits unmittelbar nach anderweitigen Vorschriften über Vorrechte und Immunitäten verfügen.
(3) Absatz 12 Buchstabe a und Absatz 13 Buchstabe a der Bestimmungen finden keine Anwendung auf Schadensfälle, die von einem Fahrzeug verursacht wurden, das einer Person gehört oder von einer solchen gesteuert wurde, die Vorrechte und Immunitäten nach den Bestimmungen genießt.
(4) Absatz 16 der Bestimmungen findet Anwendung auf Missionen der Parlamentarischen Versammlung der OSZE, die in Abstimmung zwischen dem Präsidenten der Parlamentarischen Versammlung der OSZE und dem amtierenden Vorsitzenden der OSZE eingerichtet werden, einschließlich Missionen zur Überwachung und Beobachtung von Wahlen.
(5) Für die Umsatzsteuer ist Absatz 9 der Bestimmungen mit der Maßgabe anzuwenden, dass das Bundeszentralamt für Steuern aus dem Aufkommen der Umsatzsteuer auf Antrag die den OSZE-Institutionen von Unternehmern gesondert in Rechnung gestellte Umsatzsteuer für deren Lieferungen und sonstige Leistungen an die OSZE-Institutionen erstattet, wenn diese Umsätze ausschließlich für die amtliche Tätigkeit der OSZE-Institutionen bestimmt sind. Voraussetzung ist, dass der für diese Umsätze geschuldete Steuerbetrag im Einzelfall 25 Euro übersteigt und von den OSZE-Institutionen an die Unternehmer bezahlt worden ist.
(6) Die unter Absatz 13 Buchstabe b bis f der Bestimmungen aufgeführten Vorrechte und Immunitäten gelten nicht für Deutsche im Sinne des Grundgesetzes und nicht für Personen, die keine Deutschen im Sinne des Grundgesetzes sind, jedoch ihren ständigen Aufenthalt im Gebiet der Bundesrepublik Deutschland haben.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
OSZEVorRV 2016 Art 2 : Text vorhanden, Beginn: (1) OSZE-Institutionen im Sinne der Bestimmungen sind
a) das OSZE-Sekretariat,
b) das Büro für demokratische Institutionen und Menschenrechte,
c) der Hohe Kommissar für nationale Minderheiten,
d) der Beauftragte für Medienfreiheit.
(2) Absatz 12 der Bestimmungen findet, soweit dies zur Erfüllung ihres Auftrags erforder […] Einen nummerierten Absatz 13 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4, 5, 6.
