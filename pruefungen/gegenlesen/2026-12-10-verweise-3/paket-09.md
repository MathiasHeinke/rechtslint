Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen 4 Fälle. Jeder Fall zeigt eine Vorschrift des Bundesrechts im heutigen Wortlaut der nichtamtlichen Konsolidierung (gesetze-im-internet.de), einen Verweis, der darin stehen soll, und den heutigen Stand der Vorschrift, auf die er zeigen soll.

Aufgabe je Fall: Lies den Text selbst und entscheide.
- "toter_verweis": Der Verweis steht so im Text und zeigt auf eine Vorschrift oder Gliederungsstelle, die es heute nicht gibt oder die weggefallen ist, und nichts im Text erklärt das.
- "gewollt_historisch": Der Verweis meint erkennbar altes Recht (Übergangsrecht, Altfälle, eine ausdrücklich genannte frühere Fassung, ein Gesetz mit Datum und Fundstelle).
- "verweis_in_ordnung": Die gemeinte Vorschrift gibt es heute, der Verweis trifft sie.
- "kein_solcher_verweis": Der genannte Verweis steht so nicht im Text, oder er meint erkennbar ein anderes Gesetz oder eine andere Stelle als angegeben.
- "unklar": aus dem gezeigten Text nicht zu entscheiden.

Sei streng in beide Richtungen. Stütze dich nur auf den gezeigten Text, benutze keine Werkzeuge und kein Vorwissen über spätere Änderungen. Manche Fälle sind Vergleichsfälle ohne Mangel.

Antworte ausschließlich mit einem JSON-Array mit genau 4 Objekten, eines je Fall, in der Reihenfolge der Fälle:
- "fall": Nummer
- "urteil": einer der fünf Werte
- "stelle": wörtliches Zitat des Verweises aus dem Text, höchstens 160 Zeichen, sonst ""
- "begruendung": ein bis zwei Sätze

### Fall 65: EBeV 2030 Anlage 1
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

### Fall 66: GBVfg § 27a
Verweis, um den es geht: „§ 25 Abs. 1 und 2, § 26 Abs. 3, 4, 6 und 7“

Text der Vorschrift:
Grundbuchverfügung
§ 27a 
(1) Geht die Zuständigkeit für die Führung eines oder mehrerer Grundbuchblätter auf ein anderes Grundbuchamt über und wird bei beiden beteiligten Grundbuchämtern für die in Frage kommenden Bezirke das Grundbuch in Einzelheften mit herausnehmbaren Einlegebogen geführt, so sind die betroffenen Blätter nicht zu schließen, sondern an das nunmehr zuständige Grundbuchamt abzugeben. § 26 Abs. 3, 4, 6 und 7 ist entsprechend anzuwenden. Im Falle des § 27 ist nach Satz 1 und § 26 Abs. 3 zu verfahren.
(2) Wird das Grundbuch in Einzelheften mit herausnehmbaren Einlegebogen nur bei einem der beteiligten Grundbuchämter für den in Frage kommenden Bezirk geführt, so ist nach § 25 Abs. 1 und 2, § 26 Abs. 3, 4, 6 und 7 zu verfahren. Im Falle des § 27 ist nach § 25 Abs. 1 und 2, § 26 Abs. 3 zu verfahren.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
GBVfg § 25 : Text vorhanden, Beginn: (1) Geht die Zuständigkeit für die Führung eines Grundbuchblatts auf ein anderes Grundbuchamt über, so ist das bisherige Blatt zu schließen; dem anderen Grundbuchamt sind die Grundakten sowie eine beglaubigte Abschrift des Grundbuchblatts zu übersenden.
(2a) In der Aufschrift des neuen Blattes ist auf das bisherige Bla […] Einen nummerierten Absatz 2 führt die Quelle dort nicht; nummerierte Absätze: 1, 2a, 2b, 2c, 2d, 3a, 3b, 4.

### Fall 67: WpHG § 3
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

### Fall 68: DSLBSa § 14
Verweis, um den es geht: „§§ 12 Abs. 2 bis 4 und 13“

Text der Vorschrift:
Satzung der DSL Bank AG (Anhang des Gesetzes über die Umwandlung der Deutschen Siedlungs- und Landesrentenbank in eine Aktiengesellschaft)
§ 14 Ausschüsse
(1) Der Aufsichtsrat kann aus seiner Mitte Ausschüsse bilden und deren Aufgaben und Befugnisse festlegen. Soweit gesetzlich zulässig, können den Ausschüssen auch Entscheidungsbefugnisse übertragen werden.
(2) Ein Ausschuss kann aus seiner Mitte einen Vorsitzenden wählen, wenn nicht der Aufsichtsrat einen Vorsitzenden bestimmt. Für das Verfahren der Ausschüsse gelten die Regelungen in den §§ 12 Abs. 2 bis 4 und 13 - mit Ausnahme des Zweitstimmrechts - entsprechend.

Heutiger Stand der Stelle, auf die der Verweis zeigen soll:
DSLBSa § 12 Einberufung: Text vorhanden, Beginn: (1) Der Aufsichtsrat soll einmal im Kalendervierteljahr, er muss einmal im Kalenderhalbjahr einberufen werden.
(2) Die Sitzungen des Aufsichtsrats werden vom Vorsitzenden oder im Fall seiner Verhinderung von seinem Stellvertreter unter Einhaltung einer Frist von zwei Wochen einberufen. Bei der Berechnung der Frist werd […] Einen nummerierten Absatz 13 führt die Quelle dort nicht; nummerierte Absätze: 1, 2, 3, 4.
