Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen 8 Fälle. Jeder Fall zeigt einen Auszug aus der Inhaltsübersicht eines Bundesgesetzes oder einer Bundesverordnung (nichtamtliche Konsolidierung, gesetze-im-internet.de) und eine Vorschrift aus dem Text desselben Regelwerks.

Aufgabe je Fall: Vergleiche, wie die Inhaltsübersicht die Vorschrift führt, mit der Vorschrift im Text.
- "widerspruch": Übersicht und Text widersprechen sich in der Sache: Die Überschrift nennt einen anderen Gegenstand, die Übersicht betitelt eine weggefallene Vorschrift noch, führt eine geltende als weggefallen, oder die Vorschrift fehlt in der Übersicht, obwohl die Nachbarn dort stehen.
- "nur_schreibweise": Die Überschriften unterscheiden sich nur in Schreibweise, Abkürzung, Zeichensetzung, Wortstellung oder einem Zusatz ohne eigenen Gehalt.
- "passt": Übersicht und Text stimmen überein.
- "unklar": aus dem gezeigten Auszug nicht zu entscheiden, etwa weil die Übersicht nur Abschnitte nennt.

Sei streng in beide Richtungen. Stütze dich nur auf den gezeigten Text, benutze keine Werkzeuge. Manche Fälle sind Vergleichsfälle ohne Mangel.

Antworte ausschließlich mit einem JSON-Array mit genau 8 Objekten, eines je Fall, in der Reihenfolge der Fälle:
- "fall": Nummer
- "urteil": einer der vier Werte
- "stelle": wörtliches Zitat der betroffenen Zeile der Übersicht, höchstens 160 Zeichen, sonst ""
- "begruendung": ein bis zwei Sätze

### Fall 39: WpI-AnzV, anlage-23
Inhaltsübersicht (Auszug):
Abschnitt 1
Einreichungsverfahren, Rechtsträgerkennung, Kreditanzeige
§ 1 | Einreichungsverfahren
§ 2 | Rechtsträgerkennung
§ 3 | Anzeigen nach § 64 Absatz 1 Nummer 12 und Absatz 2 des Wertpapierinstitutsgesetzes
Abschnitt 2
Anzeige von Personen
§ 4 | Anzeigen nach § 64 Absatz 1 Nummer 1, 2 oder 3, § 65 Absatz 1 Nummer 1 oder § 67 Absatz 2 Satz 1 Nummer 1, 2, 4 oder 5 des Wertpapierinstitutsgesetzes
§ 5 | Lebenslauf als Anlage zu den Anzeigen nach § 64 Absatz 1 Nummer 1, § 65 Absatz 1 Nummer 1 oder § 67 Absatz 2 Satz 1 Nummer 1 oder Nummer 4 des Wertpapierinstitutsgesetzes
§ 6 | Erklärungen nach Artikel 4 Buchstabe a der Delegierten Verordnung (EU) 2017/1943, Artikel 5 der Durchführungsverordnung (EU) 2017/1945, § 64 Absatz 1 Nummer 1, § 65 Absatz 1 Nummer 1, § 67 Absatz 2 Satz 1 Nummer 1 oder Nummer 4 des Wertpapierinstitutsgesetzes
§ 7 | Bestätigung durch das anzeigende Wertpapierinstitut
§ 8 | Führungszeugnis der nach Artikel 4 Buchstabe a der Delegierten Verordnung (EU) 2017/1943, Artikel 5 der Durchführungsverordnung (EU) 2017/1945, § 64 Absatz 1 Nummer 1, § 65 Absatz 1 Nummer 1, § 67 Absatz 2 Satz 1 Nummer 1 oder Nummer 4 des Wertpapierinstitutsgesetzes anzuzeigenden Personen
§ 9 | Auszug aus dem Gewerbezentralregister der nach Artikel 4 Buchstabe a der Delegierten Verordnung (EU) 2017/1943, Artikel 5 der Durchführungsverordnung (EU) 2017/1945, § 64 Absatz 1 Nummer 1, § 65 Absatz 1 Nummer 1, § 67 Absatz 2 Satz 1 Nummer 1 oder Nummer 4 des Wertpapierinstitutsgesetzes anzuzeigenden Personen
§ 9a | Anzeigen nach § 66 Absatz 3 und 4 des Wertpapierinstitutsgesetzes
§ 10 | Ersatzperson im Verhinderungsfall
§ 11 | Anzeigen nach § 67 Absatz 1 des Wertpapierinstitutsgesetzes
Abschnitt 3
Tätigkeit im Drittstaat und Auslagerungen
§ 12 | Anzeigen nach § 64 Absatz 1 Nummer 6 des Wertpapierinstitutsgesetzes
§ 13 | Anzeigen nach § 64 Absatz 1 Nummer 13 des Wertpapierinstitutsgesetzes (wesentliche Auslagerungen)
Abschnitt 4
Beteiligungsanzeigen, Vereinigungsanzeige
§ 14 | Anzeigen nach § 64 Absatz 1 Nummer 11, § 65 Absatz 2 Nummer 1 oder nach § 67 Absatz 3 des Wertpapierinstitutsgesetzes
§ 15 | Anzeigen nach § 64 Absatz 1 Nummer 9 oder Absatz 4 Nummer 2 des Wertpapierinstitutsgesetzes
§ 16 | Anzeigen nach § 64 Absatz 1 Nummer 14 des Wertpapierinstitutsgesetzes
§ 17 | Mitteilung über Unterlagen nach § 76 Absatz 1 Satz 1 des Wertpapierinstitutsgesetzes durch Kleine und Mittlere Wertpapierinstitute
Abschnitt 5
Erlaubnisverfahren
§ 18 | Anzeigen und Vorlage von Unterlagen nach Artikel 2 der Durchführungsverordnung (EU) 2017/1945 in Verbindung mit der Delegierten Verordnung (EU) 2017/1943 bei Anträgen auf Erlaubnis nach § 15 des Wertpapierinstitutsgesetzes
Abschnitt 6
Finanzinformationen und Meldungen nach der Verordnung (EU) 2019/2033
§ 19 | Einreichung von Finanzinformationen nach § 66 Absatz 2 des Wertpapierinstitutsgesetzes bei der Deutschen Bundesbank
§ 20 | Einreichung von Millionenkreditanzeigen nach § 66 Absatz 1 des Wertpapierinstitutsgesetzes
§ 21 | Meldungen nach Artikel 54 oder Artikel 55 der Verordnung (EU) 2019/2033
§ 22 | Inkrafttreten
Anlage 1 | Formular WpI-PV
Anlage 2 | Formular WpI-NT
Anlage 3 | Formular WpI-BG
Anlage 4 | Formular WpI-ZM
Anlage 5 | Formular WpI-ZD
Anlage 6 | Formular WpI-AB
Anlage 7 | Formular WpI-KB
Anlage 8 | Formular WpI-PB
Anlage 9 | Formular WpI-GVWI
Anlage 10 | Formular WpI-STWI

Vorschrift im Text:
Anlage 23 (ohne Überschrift)
Stand: geltend
Textbeginn: (Fundstelle: BGBl. 2026 I Nr. 81, S. 121)

### Fall 40: AMWHV, 44
Inhaltsübersicht (Auszug):
Abschnitt 1
Anwendungsbereich und Begriffsbestimmungen
§ 1 | Anwendungsbereich
§ 2 | Begriffsbestimmungen
Abschnitt 2
Allgemeine Anforderungen
§ 3 | Qualitätsmanagementsystem, Gute Herstellungspraxis und Gute fachliche Praxis
§ 4 | Personal
§ 5 | Betriebsräume und Ausrüstungen
§ 6 | Hygienemaßnahmen
§ 7 | Lagerung und Transport
§ 8 | Tierhaltung
§ 9 | Tätigkeiten im Auftrag
§ 10 | Allgemeine Dokumentation
§ 11 | Selbstinspektionen und Lieferantenqualifizierung
Abschnitt 3
Arzneimittel, Blutprodukte und andere Blutbestandteile sowie Produkte menschlicher Herkunft
§ 12 | Personal in leitender und in verantwortlicher Stellung
§ 13 | Herstellung
§ 14 | Prüfung
§ 15 | Kennzeichnung
§ 16 | Freigabe zum Inverkehrbringen
§ 17 | Inverkehrbringen und Einfuhr
§ 18 | Rückstellmuster
§ 19 | Beanstandungen und Rückruf
§ 20 | Aufbewahrung der Dokumentation
Abschnitt 4
Wirkstoffe nicht menschlicher Herkunft
§ 21 | Organisationsstruktur
§ 22 | Herstellung
§ 23 | Prüfung
§ 24 | Kennzeichnung
§ 25 | Freigabe zum Inverkehrbringen
§ 26 | Inverkehrbringen und Einfuhr
§ 27 | Rückstellmuster
§ 28 | Beanstandungen und Rückruf
§ 29 | Aufbewahrung der Dokumentation
Abschnitt 5
Sondervorschriften
§ 30 | Ergänzende Regelungen für Fütterungsarzneimittel
§ 31 | Ergänzende Regelungen für Blutspendeeinrichtungen
Abschnitt 5a
Sondervorschriften für Entnahme- und Gewebeeinrichtungen sowie für Gewebespenderlabore
§ 32 | Ergänzende allgemeine Anforderungen
§ 33 | Feststellung der Spendereignung und für die Gewinnung erforderliche Laboruntersuchungen
§ 34 | Gewinnung von Gewebe durch die Entnahmeeinrichtung
§ 35 | Transport zur Be- oder Verarbeitung und Entgegennahme in der Gewebeeinrichtung
§ 36 | Be- oder Verarbeitung und Lagerung durch die Gewebeeinrichtung
§ 37 | Prüfung von Gewebe und Gewebezubereitungen
§ 38 | Freigabe durch die Gewebeeinrichtung
§ 39 | Inverkehrbringen, Einfuhr und Transport durch die Gewebeeinrichtung
§ 40 | Meldung schwerwiegender unerwünschter Reaktionen und schwerwiegender Zwischenfälle und Rückruf
§ 41 | Aufbewahrung der Dokumentation
Abschnitt 5b
Ergänzende Vorschriften für die Kodierung von Gewebe und Gewebezubereitungen
§ 41a | Europäisches Kodierungssystem für Gewebe und Gewebezubereitungen
§ 41b | Bestimmungen für die Verwendung des Einheitlichen Europäischen Codes; Meldepflichten
§ 41c | Kodierung in anderen Fällen und sonstige Pflichten der Gewebeeinrichtungen
§ 41d | Format des Einheitlichen Europäischen Codes
Abschnitt 5c
Sondervorschriften für Einrichtungen mit einer Erlaubnis nach § 13 des Arzneimittelgesetzes oder § 72 des Arzneimittelgesetzes
§ 41e | Ergänzende Anforderungen an die Gewebevigilanz
§ 41f | Ergänzende Anforderungen zur Kennzeichnung
§ 41g | Ergänzende Anforderungen zur Einfuhr
Abschnitt 6
Ordnungswidrigkeiten
§ 42 | Ordnungswidrigkeiten
Abschnitt 7
Schlussvorschriften
§ 43 | Übergangsvorschrift aus Anlass des Gesetzes zur Umsetzung der Richtlinien (EU) 2015/566 und (EU) 2015/565 zur Einfuhr und zur Kodierung menschlicher Gewebe und Gewebezubereitungen

Vorschrift im Text:
§ 44 Übergangsregelung aus Anlass des Vierten Gesetzes zur Änderung arzneimittelrechtlicher und anderer Vorschriften
Stand: geltend
Textbeginn: (1) Für klinische Prüfungen bei Menschen mit Arzneimitteln, die dem Anwendungsbereich der Verordnung (EU) Nr. 536/2014 unterliegen, ist diese Verordnung in der bis zum Tag vor dem Inkrafttreten dieser Vorschrift nach Artikel 13 Absatz 2 und 3 des Vierten Geset […]

### Fall 41: GenTSV 2021, anlage-2
Inhaltsübersicht (Auszug):
Abschnitt 1
Allgemeine Vorschriften
§ 1 | Anwendungsbereich
§ 2 | Sicherheitsstufen und Sicherheitsmaßnahmen
§ 3 | Begriffsbestimmungen
Abschnitt 2
Grundlagen und Durchführung der Sicherheitseinstufung
§ 4 | Grundlagen der Risikobewertung und der Sicherheitseinstufung gentechnischer Arbeiten
§ 5 | Risikobewertung von Organismen
§ 6 | Veröffentlichung der Liste risikobewerteter Spender- und Empfängerorganismen
§ 7 | Biologische Sicherheitsmaßnahmen
§ 8 | Empfängerorganismen und Vektoren als Teil einer biologischen Sicherheitsmaßnahme
§ 9 | Grundsatz der Sicherheitseinstufung
§ 10 | Sicherheitseinstufung von gentechnischen Arbeiten mit Mikroorganismen
§ 11 | Sicherheitseinstufung von gentechnischen Arbeiten mit Tieren und Pflanzen
§ 12 | Gentechnische Arbeiten zur Herstellung von hochwirksamen Toxinen
Abschnitt 3
Sicherheitsmaßnahmen
§ 13 | Allgemeine Schutzpflicht, Arbeitsschutz
§ 14 | Sicherheitsmaßnahmen für Labor- und für Produktionsbereiche
§ 15 | Sicherheitsmaßnahmen für Gewächshäuser
§ 16 | Sicherheitsmaßnahmen für Tierräume
§ 17 | Allgemeine Arbeitssicherheitsmaßnahmen
§ 18 | Arbeitssicherheit bei Prüfung, Wartung und Veränderung von Anlagen, Apparaturen und Einrichtungen
§ 19 | Anpassung von Maßnahmen der Arbeitssicherheit und Überwachung des Arbeitsbereiches
§ 20 | Arbeitsmedizinische Präventionsmaßnahmen
§ 21 | Unterrichtung der Beschäftigten
§ 22 | Allgemeine Anforderungen an die Abwasser- und Abfallbehandlung
§ 23 | Abwasser- und Abfallbehandlung bei gentechnischen Arbeiten der Sicherheitsstufen 1 und 2
§ 24 | Entsorgung von Abwässern und Abfällen ohne Vorbehandlung bei gentechnischen Arbeiten der Sicherheitsstufen 1 und 2
§ 25 | Inaktivierung von gentechnisch veränderten Organismen vor der Abwasser- oder Abfallentsorgung
§ 26 | Abwasser- und Abfallbehandlung bei gentechnischen Arbeiten der Sicherheitsstufen 3 und 4
Abschnitt 4
Projektleiter
§ 27 | Verantwortlichkeiten des Projektleiters
§ 28 | Sachkunde des Projektleiters
Abschnitt 5
Beauftragter für die Biologische Sicherheit
§ 29 | Bestellung eines Beauftragten für die Biologische Sicherheit
§ 30 | Sachkunde des Beauftragten für die Biologische Sicherheit
§ 31 | Aufgaben des Beauftragten für die Biologische Sicherheit
§ 32 | Pflichten des Betreibers gegenüber dem Beauftragten für die Biologische Sicherheit
Abschnitt 6
Ordnungswidrigkeiten
§ 33 | Ordnungswidrigkeiten
|
Anlage 1 | Allgemeine Kriterien für die Risikobewertung
Anlage 2 | Sicherheitsmaßnahmen für Labor- und Produktionsbereiche
Anlage 3 | Sicherheitsmaßnahmen für Gewächshäuser
Anlage 4 | Sicherheitsmaßnahmen für Tierräume

Vorschrift im Text:
Anlage 2 (zu § 14) Sicherheitsmaßnahmen für Labor- und für Produktionsbereiche
Stand: geltend
Textbeginn: (Fundstelle: BGBl. I 2019, 1251 - 1268)
A. Sicherheitsmaßnahmen für den Laborbereich
Nach § 14 Absatz 4 sind, sofern in Laborbereichen mit gentechnisch veränderten Pflanzen oder Tieren gearbeitet wird, zusätzlich zu den Anforderungen dieser Anlage entsprechend […]

### Fall 42: UrhDaG, 1
Inhaltsübersicht (Auszug):
Teil 1
Allgemeine Vorschriften
§ 1 | Öffentliche Wiedergabe; Verantwortlichkeit des Diensteanbieters
§ 2 | Diensteanbieter
§ 3 | Nicht erfasste Dienste
Teil 2
Erlaubte Nutzungen
§ 4 | Pflicht zum Erwerb vertraglicher Nutzungsrechte; Direktvergütungsanspruch des Urhebers
§ 5 | Gesetzlich erlaubte Nutzungen; Vergütung des Urhebers
§ 6 | Erstreckung von Erlaubnissen
Teil 3
Unerlaubte Nutzungen
§ 7 | Qualifizierte Blockierung
§ 8 | Einfache Blockierung
Teil 4
Mutmaßlich erlaubte Nutzungen
§ 9 | Öffentliche Wiedergabe mutmaßlich erlaubter Nutzungen
§ 10 | Geringfügige Nutzungen
§ 11 | Kennzeichnung als erlaubte Nutzung
§ 12 | Vergütung durch Diensteanbieter; Verantwortlichkeit
Teil 5
Rechtsbehelfe
§ 13 | Rechtsbehelfe; Schutz vor Entstellung; Zugang zu den Gerichten
§ 14 | Internes Beschwerdeverfahren
§ 15 | Externe Beschwerdestelle
§ 16 | Außergerichtliche Streitbeilegung durch private Schlichtungsstellen
§ 17 | Außergerichtliche Streitbeilegung durch die behördliche Schlichtungsstelle
Teil 6
Schlussbestimmungen
§ 18 | Maßnahmen gegen Missbrauch
§ 19 | Auskunftsrechte
§ 20 | Inländischer Zustellungsbevollmächtigter
§ 21 | Anwendung auf verwandte Schutzrechte
§ 22 | Zwingendes Recht

Vorschrift im Text:
§ 1 Öffentliche Wiedergabe; Verantwortlichkeit des Diensteanbieters
Stand: geltend
Textbeginn: (1) Ein Diensteanbieter (§ 2) gibt Werke öffentlich wieder, wenn er der Öffentlichkeit Zugang zu urheberrechtlich geschützten Werken verschafft, die von Nutzern des Dienstes hochgeladen worden sind.
(2) Erfüllt der Diensteanbieter seine Pflichten nach § 4 und  […]

### Fall 43: SeeLAuFV 2023, anlage-4
Inhaltsübersicht (Auszug):
Abschnitt 1
Ausbildung
§ 1 | Ziel und Inhalte der Ausbildung
§ 1a | Begriffsbestimmungen
§ 2 | Aufbau und Dauer der Ausbildung
§ 3 | Zulassung zur Ausbildung
§ 4 | Durchführung der Ausbildung
§ 5 | Theoretische Ausbildung
§ 6 | Praktische Ausbildung
§ 7 | Ausbildungsnachweise
§ 8 | Abweichungen vom Ausbildungsgang
§ 9 | Qualifikation der anleitenden und ausbildenden Seelotsinnen und Seelotsen
§ 10 | Prüfungsverfahren für den Lotsenausbildungsabschnitt 1
§ 11 | Prüfungsverfahren für den Lotsenausbildungsabschnitt 2
§ 12 | Prüfungsverfahren für den Lotsenausbildungsabschnitt 3
§ 13 | Prüfungsinhalte
§ 14 | Prüfungsentscheidung
§ 15 | Wiederholung der Prüfung
§ 16 | Rücktritt von der Prüfung
§ 17 | Ordnungsverstöße und Täuschungsversuche
§ 18 | Kostenerstattung bei Verzicht auf die Bestallung und bei Widerruf der Bestallung
§ 18a | Finanzierung der Ausbildung
§ 18b | Verfahren zur Finanzierung
§ 19 | Ausweis für Seelotsinnen und Seelotsen sowie Seelotsenanwärterinnen und Seelotsenanwärter
§ 20 | Aufbewahrungsfrist
Abschnitt 2
Fortbildung
§ 21 | Fortbildungsverpflichtung
§ 22 | Fortbildungsplan
§ 23 | Nachweis über die Teilnahme an Fortbildungsveranstaltungen
§ 24 | Kosten für die Fortbildung der anleitenden Seelotsinnen und Seelotsen
Anlage 1 | Ausbildungsrahmenplan
Anlage 2 | Vorlage zur Erstellung einer Bewertungsmatrix für das Auswahlverfahren
Anlage 3 | Bewertung der Leistungen in der Ausbildung
Anlage 4 | Inhalte der Schulung anleitender Seelotsinnen und Seelotsen, Basis-Schulung
Anlage 5 | Prüfungszeugnis über die Lotsenausbildungsabschnitte 1 und 2
Anlage 6 | Prüfungszeugnis über die Befähigung zur Seelotsin oder zum Seelotsen
Anlage 7 | Ausbildungsabgabe
Anlage 8 | Muster des Ausweises für Seelotsinnen und Seelotsen sowie für Seelotsenanwärterinnen und Seelotsenanwärter
Anlage 9 | Fortbildungsrahmenplan
Anlage 10 | Muster Lehrgangsbeschreibung

Vorschrift im Text:
Anlage 4 (zu § 9) Inhalte für die Schulung anleitender Seelotsinnen und Seelotsen, Basis-Schulung
Stand: geltend
Textbeginn: (Fundstelle: BGBl. 2023 I Nr. 49, S. 27 - 30;
bzgl. der einzelnen Änderungen vgl. Fußnote)
Abschnitt 1 Inhalte für die Schulung der anleitenden Lotsen, Basis-Schulung
Name des Lehrganges | Train the Trainer basic (TtT Basic)
Lehrgangsverantwortliche Institutio […]

### Fall 44: BBesG, anlage-iv
Inhaltsübersicht (Auszug):
[…]
fürsorge, Unterkunft für Soldaten
§ 70 | Dienstkleidung, Heilfürsorge, Unterkunft für Polizeivollzugsbeamte des Bundes
§ 70a | Dienstkleidung für Beamte
Abschnitt 9
Übergangs- und Schlussvorschriften
§ 71 | Rechtsverordnungen, allgemeine Verwaltungsvorschriften
§ 72 | Übergangsregelung zu den §§ 6, 43, 43b, 44 und 63
§ 73 | Übergangsregelung bei Gewährung einer Versorgung durch eine zwischenstaatliche oder überstaatliche Einrichtung
§ 74 | Übergangsregelung zu den Änderungen der Anlage I durch das Besoldungsstrukturenmodernisierungsgesetz
§ 74a | Übergangsregelung aus Anlass der Übertragung ehebezogener Regelungen im öffentlichen Dienstrecht auf Lebenspartnerschaften
§ 75 | Übergangszahlung
§ 76 | Konkurrenzregelung beim Grundgehalt für den vom Besoldungsüberleitungsgesetz erfassten Personenkreis
§ 77 | Übergangsvorschrift aus Anlass des Professorenbesoldungsreformgesetzes
§ 77a | Übergangsregelung aus Anlass des Professorenbesoldungsneuregelungsgesetzes
§ 78 | Übergangsregelung für Beamte bei den Postnachfolgeunternehmen
§ 80 | Übergangsregelung für beihilfeberechtigte Polizeivollzugsbeamte des Bundes
§ 80a | Übergangsregelung für Verpflichtungsprämien für Soldaten auf Zeit aus Anlass des Bundeswehrreform-Begleitgesetzes
§ 80b | Übergangsregelung zum Auslandsverwendungszuschlag
§ 81 | Übergangsregelungen bei Zulagenänderungen aus Anlass des Versorgungsreformgesetzes 1998
§ 82 | (weggefallen)
§ 83 | Übergangsregelung für Ausgleichszulagen
§ 83a | Übergangsregelung für die Besoldung bei Verleihung eines anderen Amtes oder bei Wechsel in den Dienst des Bundes
§ 84 | Anpassung von Bezügen nach fortgeltendem Recht
§ 85 | Anwendungsbereich in den Ländern
Anlage I | Bundesbesoldungsordnungen A und B
Anlage II | Bundesbesoldungsordnung W
Anlage III | Bundesbesoldungsordnung R
Anlage IV | Grundgehalt
Anlage V | Familienzuschlag
Anlage VI | Auslandszuschlag
Anlage VII | (weggefallen)
Anlage VIII | Anwärtergrundbetrag
Anlage IX | Amtszulagen, Stellenzulagen, Zulagen
[…]

Vorschrift im Text:
Anlage IV (zu § 20 Absatz 2 Satz 2, § 32 Satz 2, § 37 Satz 2) Gültig ab 1. März 2024
Stand: geltend
Textbeginn: (Fundstelle: BGBl. 2023 I Nr. 414, S. 14 – 15)
Grundgehalt
1. Bundesbesoldungsordnung A
Besol- dungs- gruppe | Grundgehalt (Monatsbetrag in Euro)
Stufe 1 | Stufe 2 | Stufe 3 | Stufe 4 | Stufe 5 | Stufe 6 | Stufe 7 | Stufe 8
A 3 | 2 706,99 | 2 763,31 | 2 819,66 […]

### Fall 45: EWPBG, 1
Inhaltsübersicht (Auszug):
Teil 1
Allgemeine Vorschriften
§ 1 | Anwendungsbereich
§ 2 | Begriffsbestimmungen
Teil 2
Entlastung der Letztverbraucher und Kunden
Kapitel 1
Entlastung der mit leitungs-
gebundenem Erdgas belieferten Letztverbraucher
§ 3 | Entlastung der mit leitungsgebundenem Erdgas belieferten Letztverbraucher
§ 4 | Vorgaben zur Gestaltung von Erdgaslieferverträgen; Informationspflichten der Erdgaslieferanten
§ 5 | Besondere Regelungen zur Entlastungserstreckung auf die Monate Januar und Februar 2023
§ 6 | Entlastung weiterer, mit leitungsgebundenem Erdgas belieferter Letztverbraucher
§ 7 | Entlastung bei selbstbeschafften Erdgasmengen
§ 8 | Ermittlung des Entlastungsbetrags für leitungsgebundenes Erdgas
§ 9 | Differenzbetrag
§ 10 | Entlastungskontingent
Kapitel 2
Entlastung der Kunden
von Wärmeversorgungsunternehmen
§ 11 | Entlastung mit Wärme belieferter Kunden
§ 12 | Vorgaben zur Gestaltung von Wärmelieferverträgen; Informationspflichten der Wärmeversorgungsunternehmen
§ 13 | Besondere Regelungen zur Entlastungserstreckung auf die Monate Januar und Februar 2023
§ 14 | Entlastung weiterer mit Wärme belieferter Kunden
§ 15 | Ermittlung des Entlastungsbetrags für Wärme
§ 16 | Differenzbetrag
§ 17 | Entlastungskontingent
Kapitel 3
Höchstgrenzen der
Entlastungsbeträge und Selbsterklärung
§ 18 | Höchstgrenzen
§ 19 | Verfahren der Feststellung der anzuwendenden Höchstgrenze, Einzelnotifizierung
§ 20 | Jahresendabrechnung
§ 21 | Grundsatz Mitteilungspflichten
§ 22 | Selbsterklärung von Letztverbrauchern oder Kunden
§ 23 | Mitteilungspflichten des Lieferanten
§ 24 | Lieferantenwechsel
§ 25 | Aufbewahrungs- und Berichtspflichten sowie Aufsicht der Prüfbehörde und Verfahren
Kapitel 4
Sonstige Vorschriften
§ 26 | Weitergabe der Entlastung bei Mietverhältnissen, Pachtverhältnissen und Gemeinschaften der Wohnungseigentümer
§ 27 | Missbrauchsverbot
§ 28 | Unpfändbarkeit
§ 29 | Arbeitsplatzerhaltungspflicht
§ 29a | Boni- und Dividendenverbot
§ 30 | Ausweisung der Entlastung in der Verbrauchsabrechnung und Kontrolle
Teil 3
Erstattung der Entlastungen zugunsten der Lieferanten
§ 31 | Erstattungsanspruch des Lieferanten
§ 32 | Vorauszahlungsanspruch des Lieferanten
§ 33 | Antragsverfahren für den Vorauszahlungsanspruch
§ 34 | Endabrechnung des Erstattungsanspruchs und isolierte Beantragung einer Erstattung
§ 35 | Vorauszahlung und Erstattung für selbstbeschaffte Erdgasmengen
§ 36 | Mitwirkung der Kreditinstitute und der Bundesnetzagentur
§ 37 | Prüfungsrecht des Bundesrechnungshofs
Teil 3a
Entlastung für atypische Minderverbräuche
§ 37a | Zusätzlicher Entlastungsbetrag zum Ausgleich atypischer Minderverbräuche; Verordnungsermächtigungen
Teil 4
Bußgeldvorschriften,
Verordnungsermächtigung, Evaluierung
§ 38 | Bußgeldvorschriften
§ 39 | Verordnungsermächtigung
§ 40 | Evaluierung
Anlage 1 | Krisenbedingte Energiemehrkosten
Anlage 2 | Besonders von hohen Energiepreisen betroffene Sektoren und Teilsektoren

Vorschrift im Text:
§ 1 Anwendungsbereich
Stand: geltend
Textbeginn: (1) Teil 2 Kapitel 1 und 2 dieses Gesetzes ist auf Netzentnahmen von leitungsgebundenem Erdgas und die gewerbliche Lieferung von Wärme anzuwenden, das oder die
1. nach dem 31. Dezember 2022 von mit leitungsgebundenem Erdgas belieferten Letztverbrauchern und Ku […]

### Fall 46: UStDV 1980, 66
Inhaltsübersicht (Auszug):
[…]
n
Zu § 14 des Gesetzes
|
§ 31 | Angaben in der Rechnung
§ 32 | Rechnungen über Umsätze, die verschiedenen Steuersätzen unterliegen
§ 33 | Rechnungen über Kleinbeträge
§ 34 | Fahrausweise als Rechnungen
§ 34a | Rechnungen von Kleinunternehmern
Zu § 15 des Gesetzes
|
§ 35 | Vorsteuerabzug bei Rechnungen über Kleinbeträge und bei Fahrausweisen
§ 36 | (weggefallen)
§ 37 | (weggefallen)
§ 38 | (weggefallen)
§ 39 | (weggefallen)
§ 39a | (weggefallen)
§ 40 | Vorsteuerabzug bei unfreien Versendungen
§ 41 | (weggefallen)
§ 41a | (weggefallen)
§ 42 | (weggefallen)
§ 43 | Erleichterungen bei der Aufteilung der Vorsteuern
Zu § 15a des Gesetzes
|
§ 44 | Vereinfachungen bei der Berichtigung des Vorsteuerabzugs
§ 45 | Maßgebliches Ende des Berichtigungszeitraums
Zu den §§ 16 und 18 des Gesetzes
|
| Dauerfristverlängerung
|
§ 46 | Fristverlängerung
§ 47 | Sondervorauszahlung
§ 48 | Verfahren
|
| Verzicht auf die Steuererhebung
|
§ 49 | Verzicht auf die Steuererhebung im Börsenhandel mit Edelmetallen
§ 50 | (weggefallen)
|
| Besteuerung im Abzugsverfahren
|
§ 51 | (weggefallen)
§ 52 | (weggefallen)
§ 53 | (weggefallen)
§ 54 | (weggefallen)
§ 55 | (weggefallen)
§ 56 | (weggefallen)
§ 57 | (weggefallen)
§ 58 | (weggefallen)
|
| Vergütung der Vorsteuerbeträge in einem besonderen Verfahren
|
§ 59 | Vergütungsberechtigte Unternehmer
§ 60 | Vergütungszeitraum
§ 61 | Vergütungsverfahren für im übrigen Gemeinschaftsgebiet ansässige Unternehmer
§ 61a | Vergütungsverfahren für nicht im Gemeinschaftsgebiet ansässige Unternehmer
|
| Sondervorschriften für die Besteuerung bestimmter Unternehmer
|
§ 62 | Berücksichtigung von Vorsteuerbeträgen, Belegnachweis
Zu § 22 des Gesetzes
|
§ 63 | Aufzeichnungspflichten
§ 64 | Aufzeichnung im Falle der Einfuhr
§ 65 | Aufzeichnungspflichten der Kleinunternehmer
§ 66 | Aufzeichnungspflichten bei der Anwendung allgemeiner Durchschnittssätze
§ 66a | Aufzeichnungspflichten bei der Anwendung des Durchschnittssatzes für Körperschaften, Personenvereinigungen und Vermögensmassen im Sinne des § 5 Abs. 1 Nr. 9 des Körperschaftsteuergesetzes
§ 67 | Aufzeichnungspflichten bei der Anwendung der Durchschnittssätze für land- und forstwirtschaftliche Betriebe
§ 68 | Befreiung von der Führung des Steuerhefts
Zu § 23 des Gesetzes
|
§§ 69 und 70 | (weggefallen)
Zu § 24 Abs. 4 des Gesetzes
|
§ 71 | Verkürzung der zeitlichen Bindungen für land- und forstwirtschaftliche Betriebe
Zu § 25 Abs. 2 des Gesetzes
|
§ 72 | Buchmäßiger Nachweis bei steuerfreien Reiseleistungen
Zu § 26 Abs. 5 des Gesetzes
|
§ 73 | Nachweis der Voraussetzungen der in bestimmten Abkommen enthaltenen Steuerbefreiungen
|
| Übergangs- und Schlussvorschriften
|
§ 74 | (Änderungen der §§ 34, 67 und 68)
§ 74a | Übergangsvorschriften
§ 75 | Berlin-Klausel (weggefallen)
§ 76 | (Inkrafttreten)
[…]

Vorschrift im Text:
§ 66 (weggefallen)
Stand: weggefallen
Textbeginn: (leer)
