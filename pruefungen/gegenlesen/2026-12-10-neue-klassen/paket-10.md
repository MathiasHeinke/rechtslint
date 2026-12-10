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

### Fall 71: KredWG, 44b
Inhaltsübersicht (Auszug):
[…]
| Vorlage von Jahresabschluss, Lagebericht und Prüfungsberichten
| 5c.Offenlegung
§ 26a | Offenlegung durch die Institute
|
| 5d.Besondere Pflichten bei qualifizierter Kryptoverwahrung
|
§ 26b | Vermögenstrennung
| 5e.Besondere Pflichten in Bezug auf Umwelt-, Sozial- und Unternehmensführungsrisiken
|
§ 26c | ESG-Risiken im Risikomanagement
§ 26d | ESG-Risikoplan
|
| 6.Prüfung und Prüferbestellung
§ 27 | (aufgehoben)
§ 28 | Bestellung des Prüfers in besonderen Fällen
§ 29 | Besondere Pflichten des Prüfers
§ 30 | Bestimmung von Prüfungsinhalten
| 7.Befreiungen
§ 31 | Befreiungen; Verordnungsermächtigung
Dritter Abschnitt
| Vorschriften über die Beaufsichtigung der Institute
| 1.Zulassung zum Geschäftsbetrieb
§ 32 | Erlaubnis
§ 33 | Versagung der Erlaubnis
§ 33a | Aussetzung oder Beschränkung der Erlaubnis bei Unternehmen mit Sitz außerhalb der Europäischen Union
§ 33b | Anhörung der zuständigen Stellen eines anderen Staates des Europäischen Wirtschaftsraums
§ 34 | Stellvertretung und Fortführung bei Todesfall
§ 35 | Erlöschen und Aufhebung der Erlaubnis
§ 36 | Maßnahmen gegen Geschäftsleiter und Mitglieder des Verwaltungs- oder Aufsichtsorgans
§ 36a | Tätigkeitsverbot für natürliche Personen
§ 37 | Einschreiten gegen unerlaubte oder verbotene Geschäfte
§ 38 | Folgen der Aufhebung und des Erlöschens der Erlaubnis, Maßnahmen bei der Abwicklung
| 2.Bezeichnungsschutz
§ 39 | Bezeichnungen "Bank" und "Bankier"
§ 40 | Bezeichnung "Sparkasse"
§ 41 | Ausnahmen
§ 42 | Entscheidung der Bundesanstalt
§ 43 | Registervorschriften
| 3.Auskünfte und Prüfungen
§ 44 | Auskünfte und Prüfungen von Instituten, Anbietern von Nebendienstleistungen, Finanzholding-Gesellschaften, gemischten Finanzholding-Gesellschaften und anderen Unternehmen
§ 44a | Grenzüberschreitende Auskünfte und Prüfungen
§ 44b | Prüfung der Inhaber bedeutender Beteiligungen
§ 44c | Verfolgung unerlaubter Bankgeschäfte und Finanzdienstleistungen
| 4.Maßnahmen in besonderen Fällen
§ 45 | Maßnahmen zur Sicherstellung einer dauerhaften Erfüllung der regulatorischen Anforderungen
§ 45a | Maßnahmen gegenüber Finanzholding-Gesellschaften und gemischten Finanzholding-Gesellschaften
§ 45b | Maßnahmen bei organisatorischen Mängeln
§ 45c | Sonderbeauftragter
§ 46 | Maßnahmen bei Gefahr
§ 46a | Untersagungs- und Anordnungsbefugnis bei Verwenden externer Ratings
§ 46b | Insolvenzantrag
§ 46c | Insolvenzrechtliche Fristen und Haftungsfragen
§ 46d | Unterrichtung der anderen Staaten des Europäischen Wirtschaftsraums über Sanierungsmaßnahmen
§ 46e | Insolvenzverfahren in den Staaten des Europäischen Wirtschaftsraums
§ 46f | Unterrichtung der Gläubiger im Insolvenzverfahren und Insolvenzrangfolge
§ 46g | Moratorium, Einstellung des Bank- und Börsenverkehrs
§ 46h | Wiederaufnahme des Bank- und Börsenverkehrs
§ 46i | Zuordnung verwahrter kryptografischer Instrumente, Kosten der Aussonderung
§ 47 | Anordnungsbefugnis nach der Verordnung (EU) Nr. 1286/2014
§ 47a | Besondere Befugnisse nach der Verordnung (EU) 2022/2554
§ 48 | Maßnahmen bei Verstößen gegen die Verordnung (EU) 2017/2402
§ 48a | Maßnahmen bei Risiko einer übermäßigen Konzentration von Risikopositionen gegenüber einer zentralen Gegenpartei
| 4a.Maßnahmen gegenüber Kreditinstituten bei Gefahren für die Stabilität des Finanzsystems
§ 48b | (weggefallen)
§ 48c | (weggefallen)
§ 48d | (weggefallen)
§ 48e | (weggefallen)
§ 48f | (weggefallen)
§ 48g | (weggefallen)
§ 48h | (weggefallen)
§ 48i | (weggefallen)
§ 48j | (weggefallen)
§ 48k | (weggefallen)
§ 48l | (weggefallen)
§ 48m | (weggefallen)
§ 48n | (weggefallen)
§ 48o | (weggefallen)
§ 48p | (weg
[…]

Vorschrift im Text:
§ 44b Auskünfte und Prüfungen bei Inhabern bedeutender Beteiligungen
Stand: geltend
Textbeginn: (1) Die Verpflichtungen nach § 44 Absatz 1 Satz 1 gegenüber der Bundesanstalt und der Deutschen Bundesbank zur Auskunft und Vorlegung von Unterlagen gelten auch für
1. Personen und Unternehmen, die eine Beteiligungsabsicht nach § 2c anzeigen oder die im Rahmen […]

### Fall 72: BBesG, 69
Inhaltsübersicht (Auszug):
[…]
0 | Stufen des Familienzuschlages
§ 41 | Änderung des Familienzuschlages
Abschnitt 4
Zulagen, Prämien, Zuschläge, Vergütungen
§ 42 | Amtszulagen und Stellenzulagen
§ 42a | Prämien und Zulagen für besondere Leistungen
§ 42b | Prämie für besondere Einsatzbereitschaft
§ 43 | Personalgewinnungs- und Personalbindungsprämie
§ 43a | Prämien für Angehörige der Spezialkräfte der Bundeswehr
§ 44 | Verpflichtungsprämie für Soldaten auf Zeit
§ 45 | Zulage für die Wahrnehmung befristeter Funktionen
§ 46 | Zulage für die Wahrnehmung eines höherwertigen Amtes
§ 47 | Zulagen für besondere Erschwernisse
§ 48 | Mehrarbeitsvergütung
§ 49 | Vergütung für Vollziehungsbeamte in der Bundesfinanzverwaltung; Verordnungsermächtigung
§ 50 | Mehrarbeitsvergütung für Soldaten
§ 50a | Vergütung für Soldaten mit besonderer zeitlicher Belastung
§ 50b | Vergütung für Bereitschaftsdienst und Rufbereitschaft von Sanitätsoffizieren in Bundeswehrkrankenhäusern
§ 50c | Vergütung für Beamte im Einsatzdienst der Bundeswehrfeuerwehren
§ 50d | Vergütung für Soldaten mit besonderen Alarmierungsverpflichtungen
§ 51 | Andere Zulagen und Vergütungen
Abschnitt 5
Auslandsbesoldung
§ 52 | Auslandsdienstbezüge
§ 53 | Auslandszuschlag
§ 54 | Mietzuschuss
§ 55 | Kaufkraftausgleich
§ 56 | Auslandsverwendungszuschlag
§ 57 | Auslandsverpflichtungsprämie
§ 58 | Zulage für Kanzler an großen Botschaften
Abschnitt 6
Anwärterbezüge
§ 59 | Anwärterbezüge
§ 60 | Anwärterbezüge nach Ablegung der Zwischenprüfung oder der Laufbahnprüfung
§ 61 | Anwärtergrundbetrag
§ 62 | Anwärtererhöhungsbetrag
§ 63 | Anwärtersonderzuschläge
§ 64 | (weggefallen)
§ 65 | Anrechnung anderer Einkünfte
§ 66 | Kürzung der Anwärterbezüge
Abschnitt 7
(weggefallen)
§ 67 | (weggefallen)
§ 68 | (weggefallen)
Abschnitt 8
Dienstkleidung, Heilfürsorge, Unterkunft
§ 69 | Dienstkleidung, Heilfürsorge, Unterkunft für Soldaten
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
Anlage III |
[…]

Vorschrift im Text:
§ 69 Dienstkleidung und Unterkunft für Soldaten
Stand: geltend
Textbeginn: (1) Soldaten werden die Dienstkleidung und die Ausrüstung unentgeltlich bereitgestellt.
(2) Das Bundesministerium der Verteidigung kann bestimmen, dass Offiziere, deren Restdienstzeit am Tage ihrer Ernennung zum Offizier mehr als zwölf Monate beträgt, Teile de […]

### Fall 73: GewO, 1
Inhaltsübersicht (Auszug):
Titel I
Allgemeine Bestimmungen
§ 1 | Grundsatz der Gewerbefreiheit
§ 2 | (weggefallen)
§ 3 | Betrieb verschiedener Gewerbe
§ 4 | Grenzüberschreitende Dienstleistungserbringung, Niederlassung
§ 5 | Zulassungsbeschränkungen
§ 6 | Anwendungsbereich
§ 6a | Entscheidungsfrist, Genehmigungsfiktion
§ 6b | Verfahren über eine einheitliche Stelle, Europäischer Berufsausweis, Verordnungsermächtigung
§ 6c | Informationspflichten für Dienstleistungserbringer
§ 7 | Mitteilungspflicht bei Gewerben mit Zuverlässigkeitsüberprüfung
§§ 8 bis 10 | (weggefallen)
§ 11 | Verarbeitung personenbezogener Daten; Verordnungsermächtigung
§ 11a | Vermittlerregister
§ 11b | Bewacherregister; Verordnungsermächtigung
§ 11c | Übermittlung personenbezogener Daten innerhalb der Europäischen Union und des Europäischen Wirtschaftsraums bei reglementierten Berufen
§ 11d | Zusammenarbeit der Behörden
§ 12 | Insolvenzverfahren und Restrukturierungssachen
§ 13 | Erprobungsklausel
§ 13a | Anzeige der grenzüberschreitenden Erbringung von Dienstleistungen in reglementierten Berufen
§ 13b | Anerkennung ausländischer Unterlagen und Bescheinigungen
§ 13c | Anerkennung von ausländischen Befähigungsnachweisen
Titel II
Stehendes Gewerbe
I. Allgemeine Erfordernisse
§ 14 | Anzeigepflicht; Verordnungsermächtigung
§ 15 | Empfangsbescheinigung, Betrieb ohne Zulassung
§§ 15a und 15b | (weggefallen)
II. Erfordernis besonderer Überwachung oder Genehmigung
| A. Anlagen, die einer besonderen Überwachung bedürfen
§§ 16 bis 28 | (weggefallen)
| B. Gewerbetreibende, die einer besonderen Genehmigung bedürfen
§ 29 | Auskunft und Nachschau
§ 30 | Privatkrankenanstalten
§§ 30a bis 30c | (weggefallen)
§ 31 | Bewachungsgewerbe auf Seeschiffen; Verordnungsermächtigung
§ 32 | Regelung der Sachkundeprüfung, Aufgabenauswahlausschüsse
§ 33 | (weggefallen)
§ 33a | Schaustellungen von Personen
§ 33b | (weggefallen)
§ 33c | Spielgeräte mit Gewinnmöglichkeit
§ 33d | Andere Spiele mit Gewinnmöglichkeit
§ 33e | Bauartzulassung und Unbedenklichkeitsbescheinigung
§ 33f | Ermächtigung zum Erlaß von Durchführungsvorschriften
§ 33g | Einschränkung und Ausdehnung der Erlaubnispflicht
§ 33h | Spielbanken, Lotterien, Glücksspiele
§ 33i | Spielhallen und ähnliche Unternehmen
§ 34 | Pfandleihgewerbe
§ 34a | Bewachungsgewerbe; Verordnungsermächtigung
§ 34b | Versteigerergewerbe
§ 34c | Immobilienmakler, Bauträger, Baubetreuer, Wohnimmobilienverwalter, Verordnungsermächtigung
§ 34d | Versicherungsvermittler, Versicherungsberater
§ 34e | Verordnungsermächtigung
§ 34f | Finanzanlagenvermittler
§ 34g | Verordnungsermächtigung
§ 34h | Honorar-Finanzanlagenberater
§ 34i | Immobiliardarlehensvermittler
§ 34j | Verordnungsermächtigung
§ 34k | Darlehensvermittler
§ 34l | Verordnungsermächtigung
§ 35 | Gewerbeuntersagung wegen Unzuverlässigkeit
§§ 35a und 35b | (weggefallen)
§ 36 | Öffentliche Bestellung von Sachverständigen
§ 36a | Öffentliche Bestellung von Sachverständigen mit Qualifikationen aus einem anderen Mitgliedstaat der Europäischen Union oder einem anderen Vertragsstaat des Abkommens über den Europäischen Wirtschaftsraum
§ 37 | (weggefallen)
§ 38 | Überwachungsbedürftige Gewerbe
§§ 39 bis 40 | (weggefallen)
III. Umfang, Ausübung und Verlust der Gewerbebefugnisse
§ 41 | (weggefallen)
§§ 41a bis 44a | (weggefallen)
§ 45 | Stellvertreter
§ 46 | Fortführung des Gewerbes
§ 47 | Stellvertretung in besonderen Fällen
§ 48 | (weggefallen)
§ 49 | Erlöschen von Erlaubnissen
§ 50 | (weggefallen)
§ 51 | Untersagung wegen überwiegender Nachteile und Gefahren
§§ 52 bis 54 | (weggefallen)
Titel III
Reisegewerbe
§ 55 | Reisegewerbekarte

[…]

Vorschrift im Text:
§ 1 Grundsatz der Gewerbefreiheit
Stand: geltend
Textbeginn: (1) Der Betrieb eines Gewerbes ist jedermann gestattet, soweit nicht durch dieses Gesetz Ausnahmen oder Beschränkungen vorgeschrieben oder zugelassen sind.
(2) Wer gegenwärtig zum Betrieb eines Gewerbes berechtigt ist, kann von demselben nicht deshalb ausgesch […]

### Fall 74: FIAusbV, 1
Inhaltsübersicht (Auszug):
Abschnitt 1
Gegenstand, Dauer
und Gliederung der Berufsausbildung
§ 1 | Staatliche Anerkennung des Ausbildungsberufes
§ 2 | Dauer der Berufsausbildung
§ 3 | Gegenstand der Berufsausbildung und Ausbildungsrahmenplan
§ 4 | Struktur der Berufsausbildung, Ausbildungsberufsbild
§ 5 | Einsatzgebiet
§ 6 | Ausbildungsplan
Abschnitt 2
Abschlussprüfung
Unterabschnitt 1
Allgemeines
§ 7 | Aufteilung in zwei Teile und Zeitpunkt
Unterabschnitt 2
Teil 1 der Abschlussprüfung
§ 8 | Inhalt von Teil 1
§ 9 | Prüfungsbereich von Teil 1
Unterabschnitt 3
Teil 2 der Abschlussprüfung
in der Fachrichtung Anwendungsentwicklung
§ 10 | Inhalt von Teil 2
§ 11 | Prüfungsbereiche von Teil 2
§ 12 | Prüfungsbereich Planen und Umsetzen eines Softwareprojektes
§ 13 | Prüfungsbereich Planen eines Softwareproduktes
§ 14 | Prüfungsbereich Entwicklung und Umsetzung von Algorithmen
§ 15 | Prüfungsbereich Wirtschafts- und Sozialkunde
§ 16 | Gewichtung der Prüfungsbereiche und Anforderungen für das Bestehen der Abschlussprüfung
§ 17 | Mündliche Ergänzungsprüfung
Unterabschnitt 4
Teil 2 der Abschlussprüfung
in der Fachrichtung Systemintegration
§ 18 | Inhalt von Teil 2
§ 19 | Prüfungsbereiche von Teil 2
§ 20 | Prüfungsbereich Planen und Umsetzen eines Projektes der Systemintegration
§ 21 | Prüfungsbereich Konzeption und Administration von IT-Systemen
§ 22 | Prüfungsbereich Analyse und Entwicklung von Netzwerken
§ 23 | Prüfungsbereich Wirtschafts- und Sozialkunde
§ 24 | Gewichtung der Prüfungsbereiche und Anforderungen für das Bestehen der Abschlussprüfung
§ 25 | Mündliche Ergänzungsprüfung
Unterabschnitt 5
Teil 2 der Abschlussprüfung
in der Fachrichtung Daten- und Prozessanalyse
§ 26 | Inhalt von Teil 2
§ 27 | Prüfungsbereiche von Teil 2
§ 28 | Prüfungsbereich Planen und Durchführen eines Projektes der Datenanalyse
§ 29 | Prüfungsbereich Durchführen einer Prozessanalyse
§ 30 | Prüfungsbereich Sicherstellen der Datenqualität
§ 31 | Prüfungsbereich Wirtschafts- und Sozialkunde
§ 32 | Gewichtung der Prüfungsbereiche und Anforderungen für das Bestehen der Abschlussprüfung
§ 33 | Mündliche Ergänzungsprüfung
Unterabschnitt 6
Teil 2 der Abschlussprüfung
in der Fachrichtung Digitale Vernetzung
§ 34 | Inhalt von Teil 2
§ 35 | Prüfungsbereiche von Teil 2
§ 36 | Prüfungsbereich Planen und Umsetzen eines Projektes der digitalen Vernetzung
§ 37 | Prüfungsbereich Diagnose und Störungsbeseitigung in vernetzten Systemen
§ 38 | Prüfungsbereich Betrieb und Erweiterung von vernetzten Systemen
§ 39 | Prüfungsbereich Wirtschafts- und Sozialkunde
§ 40 | Gewichtung der Prüfungsbereiche und Anforderungen für das Bestehen der Abschlussprüfung
§ 41 | Mündliche Ergänzungsprüfung
Abschnitt 3
Schlussvorschriften
§ 42 | Bestehende Berufsausbildungsverhältnisse
§ 43 | Inkrafttreten, Außerkrafttreten
Anlage: | Ausbildungsrahmenplan für die Berufsausbildung zum Fachinformatiker und zur Fachinformatikerin

Vorschrift im Text:
§ 1 Staatliche Anerkennung des Ausbildungsberufes
Stand: geltend
Textbeginn: Der Ausbildungsberuf des Fachinformatikers und der Fachinformatikerin wird nach § 4 Absatz 1 des Berufsbildungsgesetzes staatlich anerkannt.

### Fall 75: BNDG, 9g
Inhaltsübersicht (Auszug):
Abschnitt 1
Organisation, Aufgaben und allgemeine Befugnisse
§ 1 | Organisation und Aufgaben
§ 2 | Befugnisse
§ 3 | Besondere Auskunftsverlangen
§ 4 | Besondere Auskunftsverlangen zu Bestandsdaten
§ 5 | Besondere Formen der Datenerhebung
Abschnitt 2
Weiterverarbeitung von Daten
§ 6 | Speicherung, Veränderung und Nutzung personenbezogener Daten
§ 7 | Berichtigung, Löschung und Verarbeitungsbeschränkung personenbezogener Daten
§ 8 | Dateianordnungen
§ 9 | Auskunft an den Betroffenen
Abschnitt 3
Übermittlung von Daten und gemeinsame Dateien
Unterabschnitt 1
Allgemeine Vorschriften bei der Übermittlung von personenbezogenen Daten
durch den Bundesnachrichtendienst
§ 9a | Zweckbindung der Übermittlung personenbezogener Daten
§ 9b | Protokollierung der Übermittlung
§ 9c | Verbundene personenbezogene Daten
§ 9d | Pflicht zur Übermittlung vervollständigter oder berichtigter Daten
§ 9e | Verbot der Übermittlung
§ 9f | Schutz von minderjährigen Personen bei Übermittlungen an inländische Stellen
§ 9g | Schutz von minderjährigen Personen bei Übermittlungen an ausländische Stellen oder an über- oder zwischenstaatliche Stellen
§ 9h | Übermittlung zum Schutz der betroffenen Person
Unterabschnitt 2
Datenübermittlung an den Bundesnachrichtendienst und Übermittlung von personenbezogenen Daten
aus allgemein zugänglichen Quellen durch den Bundesnachrichtendienst
§ 10 | Übermittlung von personenbezogenen Daten an den Bundesnachrichtendienst
§ 10a | Übermittlung von personenbezogenen Daten aus allgemein zugänglichen Quellen
Unterabschnitt 3
Übermittlung von personenbezogenen Daten aus nicht allgemein zugänglichen Quellen an
inländische Stellen
§ 11 | Übermittlung an inländische Nachrichtendienste
§ 11a | Übermittlung an inländische Strafverfolgungsbehörden
§ 11b | Übermittlung an inländische öffentliche Stellen
§ 11c | Übermittlung an nicht öffentliche inländische Stellen
§ 11d | Übermittlung von personenbezogenen Daten aus einer Vertraulichkeitsbeziehung an inländische Stellen
Unterabschnitt 4
Übermittlung von personenbezogenen Daten aus nicht allgemein zugänglichen Quellen an
ausländische Stellen sowie an über- oder zwischenstaatliche Stellen
§ 11e | Übermittlung an ausländische öffentliche Stellen sowie an über- oder zwischenstaatliche Stellen
§ 11f | Übermittlung an nicht öffentliche ausländische Stellen
§ 11g | Übermittlung von personenbezogenen Daten aus einer Vertraulichkeitsbeziehung an ausländische Stellen sowie über- oder zwischenstaatliche Stellen
Unterabschnitt 5
Gemeinsame Dateien
§ 12 | Projektbezogene gemeinsame Dateien mit inländischen öffentlichen Stellen
§ 13 | Gemeinsame Dateien mit ausländischen öffentlichen Stellen
§ 14 | Führung gemeinsamer Dateien durch den Bundesnachrichtendienst mit ausländischen öffentlichen Stellen
§ 15 | Dateianordnung bei gemeinsamen Dateien mit ausländischen öffentlichen Stellen
§ 16 | Eingabe in und Zugriff auf die vom Bundesnachrichtendienst geführten gemeinsamen Dateien mit ausländischen öffentlichen Stellen
§ 17 | Beteiligung an gemeinsamen Dateien mit ausländischen öffentlichen Stellen
§ 18 | (weggefallen)
Abschnitt 4
Technische Aufklärung
Unterabschnitt 1
Verarbeitung von personenbezogenen Daten im Rahmen der strategischen Ausland-Fernmeldeaufklärung
§ 19 | Strategische Ausland-Fernmeldeaufklärung
§ 20 | Besondere Formen der strategischen Ausland-Fernmeldeaufklärung
§ 21 | Schutz von Vertraulichkeitsbeziehungen
§ 22 | Kernbereichsschutz
§ 23 | Anordnung
§ 24 | Eignungsprüfung
§ 25 | Pflichten der Anbieter von Telekommunikationsdiensten, Entschädigung
§ 26 | Verarbeitung von personenbezogenen Verkehrsdaten
[…]

Vorschrift im Text:
§ 9g Schutz von minderjährigen Personen bei Übermittlungen an ausländische Stellen und an über- oder zwischenstaatliche Stellen
Stand: geltend
Textbeginn: (1) Personenbezogene Daten einer minderjährigen Person darf der Bundesnachrichtendienst vorbehaltlich der Absätze 2 bis 4 und vorbehaltlich des § 9h weder an eine ausländische Stelle noch an eine über- oder zwischenstaatliche Stelle übermitteln.
(2) Personenbe […]

### Fall 76: WeinG 1994, 9a
Inhaltsübersicht (Auszug):
1.AbschnittAllgemeine Bestimmungen
§ 1 | Zweck
§ 1a | Geltungsbestimmung
§ 2 | Begriffsbestimmungen
§ 3 | Weinanbaugebiet
§ 3a | Elektronische Kommunikation
§ 3b | Durchführung des GAP-Strategieplans; Ermächtigungen
2.AbschnittGenehmigungssystem für Rebpflanzungen, Anbauregelungen
§ 4 | Rebanlagen
§ 5 | Anerkennung der für Qualitätswein, Prädikatswein, Qualitätslikörwein b.A., Qualitätsperlwein b.A. und Sekt b.A. geeigneten Rebflächen
§ 6 | Wiederbepflanzungen
§ 6a | Umwandlung bestehender Pflanzrechte
§ 7 | Festsetzung eines Prozentsatzes für Neuanpflanzungen
§ 7a | Genehmigungsfähigkeit
§ 7b | Festlegung von Prioritätskriterien
§ 7c | Zuständigkeit und Verfahren
§ 7d | Inanspruchnahme der Genehmigung
§ 7e | Vom Genehmigungssystem ausgenommene Flächen; Verordnungsermächtigung
§ 7f | Anpflanzung zu Forschungs- und Versuchszwecken; Verordnungsermächtigung
§ 8 | Klassifizierung von Rebsorten
§ 8a | Bewirtschaftung des Produktionspotenzials
§ 8b | (weggefallen)
§ 8c | (weggefallen)
§ 9 | Hektarertrag
§ 9a | Abgabe, Verwendung oder Verwertung von Wein oder Traubenmost aus nicht selbst erzeugten Weintrauben oder nicht selbst erzeugtem Traubenmost
§ 10 | Übermenge
§ 11 | Destillation
§ 12 | Ermächtigungen
3.AbschnittVerarbeitung
§ 13 | Behandlungsverfahren und Behandlungsstoffe
§ 14 | Beschaffenheit von Behältnissen und Räumen
§ 15 | Erhöhung des Alkoholgehaltes, Süßung
§ 16 | Inverkehrbringen und Verarbeiten
4.AbschnittQualitätswein, Prädikatswein, Qualitätslikörwein b.A., Qualitätsperlwein b.A., Sekt b.A. und Landwein
§ 16a | Produktspezifikationen
§ 17 | Qualitätswein, Prädikatswein, Qualitätslikörwein b.A., Qualitätsperlwein b.A. und Sekt b.A.
§ 18 | (weggefallen)
§ 19 | Qualitätsprüfung der Qualitätsweine, Prädikatsweine, Qualitätslikörweine b.A., Qualitätsperlweine b.A., Sekte b.A. und bestimmter Qualitätsschaumweine
§ 20 | Qualitätsprüfung der Prädikatsweine
§ 21 | Ermächtigungen
§ 22 | Landwein
§ 22a | Jährliche Kontrollen der Produktspezifikationen
5.AbschnittGeografische Bezeichnungen und Kennzeichnung
§ 22b | Schutz geografischer Bezeichnungen
§ 22c | Finanzielle Beiträge an anerkannte Erzeugervereinigungen; Verordnungsermächtigung
§ 22d | Merkmale von Weinen mit geschützter Ursprungsbezeichnung oder geschützter geografischer Angabe
§ 23 | Angabe kleinerer und größerer geografischer Einheiten
§ 24 | Bezeichnungen und sonstige Angaben
§ 24a | Besondere Bezeichnungen für Qualitätsschaumwein
§ 25 | Verbote zum Schutz vor Täuschung
§ 26 | Bezeichnungsschutz, Schutz vor Verwechslung
§ 26a | Regelungen zum Schutz vor ionisierender Strahlung
6.AbschnittÜberwachung
§ 27 | Vorschriftswidrige Erzeugnisse
§ 28 | Besondere Verkehrsverbote
§ 29 | Weinbuchführung
§ 30 | Begleitpapiere
§ 31 | Allgemeine Überwachung
§ 32 | Rückstandsbeobachtung bei geernteten Weintrauben
§ 33 | Meldungen, Übermittlung von Informationen
§ 34 | Verarbeitung von Einzelangaben; Übermittlung von Daten aus der Weinbaukartei
7.AbschnittEinfuhr
§ 35 | Einfuhr
§ 36 | Überwachung bei der Einfuhr
8.AbschnittAbsatzförderung
§ 37 | Deutscher Weinfonds
§ 38 | Vorstand
§ 39 | Aufsichtsrat
§ 40 | Verwaltungsrat
§ 41 | Satzung
§ 42 | Aufsicht
§ 43 | Abgabe für den Deutschen Weinfonds
§ 44 | Erhebung der Abgabe
§ 45 | Wirtschaftsplan
§ 46 | Abgabe für die gebietliche Absatzförderung
§ 47 | Unterrichtung und Abstimmung
9.AbschnittStraf- und Bußgeldvorschriften
§ 48 | Strafvorschriften
§ 49 | Strafvorschriften
§ 50 | Bußgeldvorschriften
§ 51 | Ermächtigungen
§ 52 | Einziehung
10.AbschnittVerbraucherinformation und Destillation in Krisenfällen
§ 52a | Verbraucherinformation
§ 52b | 
[…]

Vorschrift im Text:
§ 9a Abgabe, Verwendung oder Verwertung von Wein, Jungwein oder Traubenmost aus nicht selbst erzeugten Weintrauben, nicht selbst erzeugtem Jungwein oder nicht selbst erzeugtem Traubenmost
Stand: geltend
Textbeginn: (1) Übernimmt ein Betrieb von einem Weinbaubetrieb oder einem anderen Betrieb Weintrauben, Traubenmost, teilweise gegorenen Traubenmost oder Jungwein, darf der übernehmende Betrieb den hieraus von ihm erzeugten Traubenmost, teilweise gegorenen Traubenmost, Jun […]

### Fall 77: SprengV 1, anlage-9
Inhaltsübersicht (Auszug):
Abschnitt I | -Anwendungsbereich des Gesetzes
Abschnitt II | Anforderungen an Explosivstoffe und pyrotechnische Gegenstände sowie sonstige explosionsgefährliche Stoffe und Sprengzubehör
Abschnitt III | Verfahren bei der Zulassung von sonstigen explosionsgefährlichen Stoffen oder von Sprengzubehör; Führen von Listen durch die Bundesanstalt für Materialforschung und -prüfung
Abschnitt IV | -Allgemeine Vorschriften über die Kennzeichnung, die Verpackung, und das Überlassen an andere
Abschnitt V | -Vertrieb, Überlassen und Verwenden pyrotechnischer Gegenstände
Abschnitt VI | -Sonstige Vorschriften über explosionsgefährliche Stoffe
Abschnitt VII | -Fachkunde und Prüfungsverfahren
Abschnitt VIII | -Staatlich anerkannte Lehrgänge
Abschnitt IX | Beseitigung von Zugangsbeschränkungen, Nachweis der Fachkunde
Abschnitt X | -Führung, Inhalt, Aufbewahrung und Vorlage des Verzeichnisses nach § 16 des Gesetzes
Abschnitt XI | -Sachverständigenausschuß
Abschnitt XII | -Ordnungswidrigkeiten
Abschnitt XIII | -Übergangs- und Schlußvorschriften
Anlage 1 | Anforderungen an die Zusammensetzung und die Beschaffenheit von sonstigen explosionsgefährlichen Stoffen und von Sprengzubehör
Anlage 2 | Anforderungen an die Zusammensetzung und Beschaffenheit von elektrischen Brückenzündern der Typen A, U und HU, an die Kategorisierung pyrotechnischer Sätze sowie an die Klassifizierung von Wettersprengstoffen und Wettersprengschnüren
Anlage 3 | (weggefallen)
Anlage 4 | Zeichen für Sprengzubehör nach § 6 Absatz 4 Satz 2
Anlage 5 | Markierung von Explosivstoffen nach § 6a Absatz 2
Anlage 6 | Schutzabstände für das Verwenden von pyrotechnischen Gegenständen der Kategorien F4 (Feuerwerkskörper) und T2 (pyrotechnische Gegenstände für Bühne und Theater)
Anlage 7 | -Verfahren der EG-Baumusterprüfung nach § 12a Abs. 1
Anlage 8 | -Qualitätssicherungsverfahren nach § 12b Abs. 1
Anlage 9 | -Anforderungen an die benannten Stellen nach § 12a Abs. 4 und § 12c Abs. 2
Anlage 10 | -Erforderliche Angaben im Antrag auf Genehmigung des Verbringens von Explosivstoffen nach § 25a Abs. 2 und Angaben in der Genehmigung nach § 25a Abs. 4
Anlage 11 | -Anforderungen an das Qualitätssicherungsverfahren nach § 20 Abs. 4

Vorschrift im Text:
Eine Vorschrift mit der Bezeichnung „anlage-9“ gibt es im Text nicht.

### Fall 78: AFRG, art-11
Inhaltsübersicht (Auszug):
Erster Teil
Ergänzung und Änderung des Sozialgesetzbuches
|
Artikel 1 | Sozialgesetzbuch (SGB) Drittes Buch (III)- Arbeitsförderung -
Artikel 2 | Änderung des Ersten Buches Sozialgesetzbuch
Artikel 3 | Änderung des Sozialgesetzbuches - Allgemeiner Teil
Artikel 4 | Änderung des Vierten Buches Sozialgesetzbuch
Artikel 5 | Änderung des Fünften Buches Sozialgesetzbuch
Artikel 6 | Änderung des Sechsten Buches Sozialgesetzbuch
Artikel 7 | Änderung des Siebten Buches Sozialgesetzbuch
Artikel 8 | Änderung des Zehnten Buches Sozialgesetzbuch- Verwaltungsverfahren -
Artikel 9 | Änderung des Zehnten Buches Sozialgesetzbuch- Zusammenarbeit der Leistungsträger und ihre Beziehungen zu Dritten -
Artikel 10 | Änderung des Elften Buches Sozialgesetzbuch
|
Zweiter Teil
Änderung des Arbeitsförderungsgesetzes
|
Artikel 11 | Änderung des Arbeitsförderungsgesetzes
|
Dritter Teil
Änderung anderer Vorschriften
|
Artikel 12 | Zweite Verordnung über die Gewährung von Vorrechten und Befreiungen an die Europäische Organisation zur Sicherung der Luftfahrt Eurocontrol
Artikel 13 | Verordnung zu dem Protokoll vom 13. August 1974 über die Vorrechte und Immunitäten der Europäischen Organisation für Astronomische Forschung in der Südlichen Hemisphäre
Artikel 14 | Verordnung über die Gewährung diplomatischer Vorrechte und Immunitäten im Bereich der Sozialen Sicherheit an durch zwischenstaatliche Vereinbarungen geschaffene Organisationen
Artikel 15 | Verordnung über die berufs- und arbeitspädagogische Eignung für die Berufsausbildung durch Ausbilder in einem Beamtenverhältnis zum Bund
Artikel 16 | Arbeitnehmer-Entsendegesetz
Artikel 17 | Bundes-Seuchengesetz
Artikel 18 | Gesetz zur Förderung eines freiwilligen sozialen Jahres
Artikel 19 | Gesetz zur Förderung eines freiwilligen ökologischen Jahres
Artikel 20 | Bundessozialhilfegesetz
Artikel 21 | Eingliederungshilfe-Verordnung
Artikel 22 | Gesetz über die Errichtung einer Stiftung Hilfswerk für behinderte Kinder
Artikel 23 | Auswandererschutzgesetz
Artikel 24 | Bundesausbildungsförderungsgesetz
Artikel 25 | Verordnung über Zusatzleistungen in Härtefällen nach dem Bundesausbildungsförderungsgesetz
Artikel 26 | Verordnung zur Bezeichnung der als Einkommen geltenden sonstigen Einnahmen nach § 21 Abs. 3 Nr. 4 des Bundesausbildungsförderungsgesetzes
Artikel 27 | Aufstiegsfortbildungsförderungsgesetz
Artikel 28 | Zweites Wohnungsbaugesetz
Artikel 29 | Gesetz über den Abbau der Fehlsubventionierung im Wohnungswesen
Artikel 30 | Bundesvertriebenengesetz
Artikel 31 | Gesetz über die Festlegung eines vorläufigen Wohnortes für Spätaussiedler
Artikel 32 | Berufliches Rehabilitierungsgesetz
Artikel 33 | Verordnung zur Durchführung des Ausländergesetzes
Artikel 34 | Ausländerdatenübermittlungsverordnung
Artikel 35 | Arbeitsaufenthalteverordnung
Artikel 36 | Ausländergesetz
Artikel 37 | Ausführungsgesetz zum deutsch-österreichischem Konkursvertrag
Artikel 38 | Insolvenzordnung
Artikel 39 | Einführungsgesetz zur Insolvenzordnung
Artikel 40 | Strafvollzugsgesetz
Artikel 41 | Wohngeldgesetz
Artikel 42 | Einführungsgesetz zum Strafgesetzbuch
Artikel 43 | Gesetz zur Bekämpfung der Schwarzarbeit
Artikel 44 | Soldatenversorgungsgesetz
Artikel 45 | Eignungsübungsgesetz
Artikel 46 | Versicherungsteuergesetz
Artikel 47 | Dritte Verordnung über Ausgleichsleistungen nach dem Lastenausgleichsgesetz
Artikel 48 | Entwicklungshelfergesetz
Artikel 49 | Gewerbeordnung
Artikel 50 | Kündigungsschutzgesetz
Artikel 51 | Fünftes Vermögensbildungsgesetz
Artikel 52 | Betriebsverfassungsgesetz
Artikel 53 | Arbeitsschutzgesetz
Artikel 54 | Verordnung über die B
[…]

Vorschrift im Text:
Art 11 (ohne Überschrift)
Stand: weggefallen
Textbeginn: -
