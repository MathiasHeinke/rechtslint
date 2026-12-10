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

### Fall 63: BImSchG, 37n
Inhaltsübersicht (Auszug):
[…]
pflichten des Betreibers
Vierter Abschnitt
Sonderregelungen zur
Bewältigung einer Gasmangellage
§ 31a | Abweichungen nach Artikel 30 Absatz 5 der Richtlinie 2010/75/EU
§ 31b | Abweichungen nach Artikel 30 Absatz 6 der Richtlinie 2010/75/EU
§ 31c | Abweichungen nach Artikel 6 Absatz 11 der Richtlinie (EU) 2015/2193
§ 31d | Abweichungen nach Artikel 6 Absatz 12 der Richtlinie (EU) 2015/2193
Dritter Teil
Beschaffenheit von Anlagen,
Stoffen, Erzeugnissen, Brennstoffen,
Treibstoffen und Schmierstoffen;
Treibhausgasminderung bei Kraftstoffen
Erster Abschnitt
Beschaffenheit von Anlagen, Stoffen,
Erzeugnissen, Brennstoffen, Treibstoffen und Schmierstoffen
§ 32 | Beschaffenheit von Anlagen; Verordnungsermächtigung
§ 33 | Bauartzulassung; Verordnungsermächtigung
§ 34 | Beschaffenheit von Brennstoffen, Treibstoffen und Schmierstoffen; Verordnungsermächtigung
§ 35 | Beschaffenheit von Stoffen und Erzeugnissen; Verordnungsermächtigung
§ 36 | Ausfuhr
§ 37 | Erfüllung von zwischenstaatlichen Vereinbarungen und Rechtsakten der Europäischen Gemeinschaften oder der Europäischen Union; Verordnungsermächtigung
Zweiter Abschnitt
Treibhausgasminderung bei Kraftstoffen
§ 37a | Pflichten für Inverkehrbringer von Kraftstoffen
§ 37b | Begriffsbestimmungen und Anrechenbarkeit von erneuerbaren Kraftstoffen
§ 37c | Mitteilungs- und Abgabepflichten
§ 37d | Zuständige Stelle, Rechtsverordnungen
§ 37e | Gebühren und Auslagen; Verordnungsermächtigung
§ 37f | Berichte über Kraftstoffe und Energieerzeugnisse
§ 37g | Bericht der Bundesregierung
§ 37h | Mechanismus zur Anpassung der Treibhausgasminderungs-Quote; Verordnungsermächtigung
§ 37i | Eintragung in die Unionsdatenbank
§ 37j | Flugkraftstoffanbieter
§ 37k | Überwachung von Flugkraftstoffanbietern
§ 37l | Abgabepflicht bei Flugkraftstoffen; Bericht
§ 37m | Zuständige Stelle; Verordnungsermächtigung
Vierter Teil
Beschaffenheit
und Betrieb von Fahrzeugen, Bau und
Änderung von Straßen und Schienenwegen
§ 38 | Beschaffenheit und Betrieb von Fahrzeugen
§ 39 | Erfüllung von zwischenstaatlichen Vereinbarungen und Rechtsakten der Europäischen Gemeinschaften oder der Europäischen Union
§ 40 | Verkehrsbeschränkungen
§ 41 | Straßen und Schienenwege
§ 42 | Entschädigung für Schallschutzmaßnahmen
§ 43 | Rechtsverordnung der Bundesregierung
Fünfter Teil
Überwachung und Verbesserung
der Luftqualität, Luftreinhalteplanung
§ 44 | Überwachung der Luftqualität
§ 45 | Verbesserung der Luftqualität
§ 46 | Emissionskataster
§ 46a | Unterrichtung der Öffentlichkeit
§ 47 | Luftreinhaltepläne, Pläne für kurzfristig zu ergreifende Maßnahmen, Landesverordnungen
Sechster Teil
Lärmminderungsplanung
§ 47a | Anwendungsbereich des Sechsten Teils
§ 47b | Begriffsbestimmungen
§ 47c | Lärmkarten
§ 47d | Lärmaktionspläne
§ 47e | Zuständige Behörden
§ 47f | Rechtsverordnungen
Siebter Teil
Gemeinsame Vorschriften
§ 48 | Verwaltungsvorschriften
§ 48a | Rechtsverordnungen über Emissionswerte und Immissionswerte
§ 48b | Beteiligung des Bundestages beim Erlass von Rechtsverordnungen
§ 49 | Schutz bestimmter Gebiete
§ 50 | Planung
§ 51 | Anhörung beteiligter Kreise
§ 51a | Kommission für Anlagensicherheit
§ 51b | Sicherstellung der Zustellungsmöglichkeit
§ 52 | Überwachung, Einschränkung von Grundrechten
§ 52a | Überwachungspläne, Überwachungsprogramme für Anlagen nach der Industrieemissions-Richtlinie
§ 52b | Mitteilungspflichten zur Betriebsorganisation
§ 53 | Bestellung eines Betriebsbeauftragten für Immissionsschutz
§ 54 | Aufgaben
§ 55 | Pflichten des Betreibers
§ 56 | Stellungnahme zu Entscheidungen des Betreibers
§ 57 | Vortragsrecht
§ 58 | Benachte
[…]

Vorschrift im Text:
§ 37n Zahlungen und Konformitätsnachweise nach der Verordnung (EU) 2023/1805; Zuständigkeit des Umweltbundesamtes
Stand: geltend
Textbeginn: (1) Das Umweltbundesamt setzt die in Artikel 23 Absatz 2 der Verordnung (EU) 2023/1805 vorgesehenen Zahlungen gegen das jeweilige Schifffahrtsunternehmen fest.
(2) Widerspruch und Anfechtungsklage gegen die Festsetzung der Zahlungspflicht nach Absatz 1 und geg […]

### Fall 64: KSG, 1
Inhaltsübersicht (Auszug):
Abschnitt 1
Allgemeine Vorschriften
§ 1 | Zweck des Gesetzes
§ 2 | Begriffsbestimmungen
Abschnitt 2
Klimaschutzziele und Jahresemissionsmengen
§ 3 | Nationale Klimaschutzziele
§ 3a | Beitrag des Sektors Landnutzung, Landnutzungsänderung und Forstwirtschaft
§ 3b | Beitrag technischer Senken, Verordnungsermächtigung
§ 4 | Jahresemissionsgesamtmengen, Verordnungsermächtigungen
§ 5 | Monitoring, Jahresemissionsmengen, Verordnungsermächtigungen
§ 5a | Projektionsdaten
§ 6 | Bußgeldvorschriften
§ 7 | Durchführungsvorschriften zur Europäischen Klimaschutzverordnung
§ 8 | Vorgehen bei Überschreitung der Jahresemissionsgesamtmengen
Abschnitt 3
Klimaschutzplanung
§ 9 | Klimaschutzprogramme
§ 10 | Berichterstattung
Abschnitt 4
Expertenrat für Klimafragen
§ 11 | Unabhängiger Expertenrat für Klimafragen, Verordnungsermächtigung
§ 12 | Aufgaben des Expertenrats für Klimafragen
Abschnitt 5
Vorbildfunktion der öffentlichen Hand
§ 13 | Berücksichtigungsgebot
§ 14 | Bund-Länder-Zusammenarbeit
§ 15 | Klimaneutrale Bundesverwaltung
§ 16 | Übergangsvorschriften
Anlage 1 (zu § 5) | Sektoren
Anlage 2(zu § 4 Absatz 1 Satz 2 und 3) | Jahresemissionsgesamtmengen für die Jahre 2020 bis 2030
Anlage 2a (zu § 5 Absatz 1 Satz 2) | Jahresemissionsmengen für die Jahre 2020 bis 2030
Anlage 3(zu § 4 Absatz 1 Satz 4) |

Vorschrift im Text:
§ 1 Zweck des Gesetzes
Stand: geltend
Textbeginn: Zweck dieses Gesetzes ist es, zum Schutz vor den Auswirkungen des weltweiten Klimawandels die Erfüllung der nationalen Klimaschutzziele sowie die Einhaltung der europäischen Zielvorgaben zu gewährleisten. Die ökologischen, sozialen und ökonomischen Folgen werd […]

### Fall 65: TabakerzV, 16a
Inhaltsübersicht (Auszug):
Abschnitt 1
Tabakerzeugnisse
Unterabschnitt 1
Messverfahren, Prüflaboratorien
§ 1 | Messverfahren
§ 2 | Prüflaboratorien
§ 3 | Zulassungsverfahren
Unterabschnitt 2
Zusatzstoffe, Mitteilungspflichten,
Zulassung neuartiger Tabakerzeugnisse
§ 4 | Zusatzstoffe
§ 5 | Pflanzenschutzmittel
§ 5a | Bestimmung von Tabakerzeugnissen mit einem charakteristischen Aroma
§ 6 | Mitteilungspflichten
§ 7 | Studien und Informationspflichten
§ 8 | Besondere Mitteilungspflichten für bestimmte Zusatzstoffe
§ 9 | Zulassung neuartiger Tabakerzeugnisse
Unterabschnitt 3
Verpackung und Warnhinweise
§ 10 | Aufmachung der Packungen von Zigaretten und Tabak zum Selbstdrehen
§ 11 | Allgemeine Vorschriften zur Kennzeichnung von Tabakerzeugnissen
§ 12 | Kennzeichnung von Zigaretten, Tabak zum Selbstdrehen und Wasserpfeifentabak
§ 13 | Allgemeiner Warnhinweis und Informationsbotschaft bei Zigaretten, Tabak zum Selbstdrehen und Wasserpfeifentabak
§ 14 | Kombinierte Text-Bild-Warnhinweise bei Zigaretten, Tabak zum Selbstdrehen und Wasserpfeifentabak
§ 15 | Kennzeichnung von anderen Rauchtabakerzeugnissen als Zigaretten, Tabak zum Selbstdrehen und Wasserpfeifentabak
§ 16 | Allgemeiner Warnhinweis und Text-Warnhinweis bei anderen Rauchtabakerzeugnissen als Zigaretten, Tabak zum Selbstdrehen und Wasserpfeifentabak
§ 17 | Kennzeichnung rauchloser Tabakerzeugnisse
§ 18 | Verbote zum Schutz vor Täuschung
Unterabschnitt 4
Rückverfolgbarkeit und Sicherheitsmerkmal
§ 19 | Ausgabestelle
§ 19a | Allgemeines Verfahren bei der Ausgabestelle
§ 19b | Antragsverfahren
§ 19c | Deaktivierung von Identifikationscodes
§ 19d | Antimanipulationsvorrichtung
§ 19e | Unabhängiger Anbieter
§ 20 | Rückverfolgbarkeit
§ 21 | Datenspeicherung durch Dritte
§ 22 | Externer Prüfer
§ 23 | Sicherheitsmerkmal
Abschnitt 2
Elektronische
Zigaretten und Nachfüllbehälter
§ 24 | Mitteilungspflichten
§ 25 | Informationspflichten
§ 26 | Beipackzettel
§ 27 | Warnhinweis und Verpackung
§ 28 | Inhaltsstoffe
§ 28a | Nachfüllmechanismus
Abschnitt 3
Pflanzliche Raucherzeugnisse
§ 29 | Mitteilungspflichten
§ 30 | Warnhinweis
Abschnitt 4
Allgemeine Vorschriften
§ 31 | Grenzüberschreitender Fernabsatz an Verbraucher
§ 32 | Veröffentlichung von Informationen
Abschnitt 5
Ordnungswidrigkeiten,
Schlussbestimmungen
§ 33 | Ordnungswidrigkeiten
§ 34 | Übergangsregelungen
Anlage 1 | Verbotene Zusatzstoffe in Tabakerzeugnissen
Anlage 2 | Verbotene Inhaltsstoffe in elektronischen Zigaretten und Nachfüllbehältern
Anlage 3 | Rückstandshöchstgehalte für Pflanzenschutzmittel

Vorschrift im Text:
§ 16a Erhitzte Tabakerzeugnisse
Stand: geltend
Textbeginn: Für erhitzte Tabakerzeugnisse, die als Rauchtabakerzeugnisse eingestuft sind,
1. gelten die §§ 12 bis 14 entsprechend,
2. sind die §§ 15 und 16 nicht anzuwenden.

### Fall 66: BMG, 1
Inhaltsübersicht (Auszug):
Abschnitt 1
Allgemeine Bestimmungen
§ 1 | Meldebehörden
§ 2 | Aufgaben und Befugnisse der Meldebehörden
§ 3 | Speicherung von Daten
§ 4 | Ordnungsmerkmale
§ 5 | Zweckbindung der Daten
§ 6 | Richtigkeit und Vollständigkeit des Melderegisters
§ 7 | Meldegeheimnis
Abschnitt 2
Schutzrechte
§ 8 | Schutzwürdige Interessen der betroffenen Person
§ 9 | (weggefallen)
§ 10 | Auskunftsrecht der betroffenen Person
§ 11 | Auskunftsbeschränkungen
§ 12 | Recht auf Berichtigung
§ 13 | Aufbewahrung von Daten
§ 14 | Löschung von Daten
§ 15 | Aufbewahrung und Löschung von Hinweisen
§ 16 | Anbieten von Daten an Archive
Abschnitt 3
Allgemeine Meldepflichten
§ 17 | Anmeldung, Abmeldung
§ 18 | Meldebescheinigung
§ 18a | Meldedatensatz zum Abruf
§ 19 | Mitwirkung des Wohnungsgebers
§ 20 | Begriff der Wohnung
§ 21 | Mehrere Wohnungen
§ 22 | Bestimmung der Hauptwohnung
§ 23 | Erfüllung der allgemeinen Meldepflicht
§ 23a | Elektronische Anmeldung
§ 24 | Datenerhebung, Meldebestätigung
§ 25 | Mitwirkungspflichten der meldepflichtigen Person
§ 26 | Befreiung von der Meldepflicht
§ 27 | Ausnahmen von der Meldepflicht
Abschnitt 4
Besondere Meldepflichten
§ 28 | Besondere Meldepflicht für Binnenschiffer
§ 29 | Besondere Meldepflicht in Beherbergungsstätten
§ 30 | Besondere Meldescheine für Beherbergungsstätten
§ 31 | Verarbeitungsbeschränkungen
§ 32 | Besondere Meldepflicht in Krankenhäusern, Heimen und ähnlichen Einrichtungen
Abschnitt 5
Datenübermittlungen
Unterabschnitt 1
Datenübermittlungen zwischen öffentlichen Stellen
§ 33 | Datenübermittlungen zwischen den Meldebehörden
§ 34 | Datenübermittlungen an andere öffentliche Stellen
§ 34a | Personensuche und freie Suche im automatisierten Abruf
§ 35 | Datenübermittlungen an ausländische Stellen
§ 36 | Regelmäßige Datenübermittlungen
§ 37 | Datenweitergabe
§ 38 | Auswahldaten für automatisierte Abrufe und für Datenübermittlungen über Personengruppen
§ 39 | Verfahren des automatisierten Abrufs
§ 40 | Protokollierungspflicht bei automatisiertem Abruf und bei Datenbestätigung
§ 41 | Zweckbindung übermittelter Daten und Hinweise
§ 42 | Datenübermittlungen an öffentlich-rechtliche Religionsgesellschaften
§ 43 | (weggefallen)
Unterabschnitt 2
Melderegisterauskunft
§ 44 | Einfache Melderegisterauskunft
§ 45 | Erweiterte Melderegisterauskunft
§ 46 | Gruppenauskunft
§ 47 | Zweckbindung der Melderegisterauskunft
§ 48 | Melderegisterauskunft für öffentlich-rechtliche Rundfunkanstalten
§ 49 | Automatisierte Melderegisterauskunft
§ 50 | Melderegisterauskünfte in besonderen Fällen
§ 51 | Auskunftssperren
§ 52 | Bedingter Sperrvermerk
Unterabschnitt 3
Zeugenschutz
§ 53 | Zeugenschutz
Abschnitt 6
Ordnungswidrigkeiten
§ 54 | Bußgeldvorschriften
Abschnitt 7
Sonstige Vorschriften, Schlussvorschriften
§ 55 | Regelungsbefugnisse der Länder
§ 56 | Verordnungsermächtigungen
§ 57 | Verwaltungsvorschriften
§ 58 | (weggefallen)

Vorschrift im Text:
§ 1 Meldebehörden
Stand: geltend
Textbeginn: Meldebehörden sind die durch Landesrecht dazu bestimmten Behörden.

### Fall 67: BauPÜAnO, 13
Inhaltsübersicht (Auszug):
Erster Teil
| Bauvorlagen
§ 1 | Allgemeines
§ 2 | Lageplan
§ 3 | Bauzeichnungen
§ 4 | Baubeschreibung
§ 5 | Standsicherheitsnachweis und andere bautechnische Nachweise
§ 6 | Bauvorlagen für den Abbruch baulicher Anlagen
§ 7 | Bauvorlagen beim Vorbescheid
§ 8 | Bauvorlagen für Typengenehmigungen
§ 9 | Bauvorlagen für die Ausführungsgenehmigung Fliegender Bauten
§ 10 | Bauvorlagen für Werbeanlagen und Warenautomaten
§ 11 | Antrag und Unterlagen für die Genehmigung von Grundstücksteilungen
Zweiter Teil
| Bautechnische Prüfung von Bauvorhaben
| | Erster Abschnitt
| | | Prüfämter und Prüfingenieure
§ 12 | Prüfämter und Prüfingenieure
§ 13 | Umfang der Zulassung, Niederlassung
§ 14 | Voraussetzungen der Zulassung
§ 15 | Zulassungsverfahren
§ 16 | Gutachten, Gutachterausschuß
§ 17 | Erlöschen, Rücknahme und Widerruf der Zulassung
| | Zweiter Abschnitt
| | | Bautechnische Prüfungen
§ 18 | Übertragung von Prüfaufgaben
§ 19 | Erteilung von Prüfaufträgen
§ 20 | Ausführung von Prüfaufträgen
§ 21 | Typenprüfung - Prüfung Fliegender Bauten
Dritter Teil
| Überwachung
§ 22 | Überwachungspflicht
§ 23 | Überwachungsverfahren und Überwachungsstellen
§ 24 | Überwachungszeichen
Vierter Teil
| Schlußvorschrift
§ 25 | Inkrafttreten

Vorschrift im Text:
§ 13 Zulassung, Niederlassung
Stand: geltend
Textbeginn: (1) Die Zulassung wird für folgende Fachrichtungen ausgesprochen:
1. Metallbau
2. Massivbau
3. Holzbau.
Die Zulassung kann für eine oder mehrere Fachrichtungen ausgesprochen werden.
(2) Die Zulassung für eine Fachrichtung schließt die Berechtigung zur Prüfung  […]

### Fall 68: StVollzG, 185
Inhaltsübersicht (Auszug):
[…]

| | § 154 | Zusammenarbeit
| | § 155 | Vollzugsbedienstete
| | § 156 | Anstaltsleitung
| | § 157 | Seelsorge
| | § 158 | Ärztliche Versorgung
| | § 159 | Konferenzen
| | § 160 | Gefangenenmitverantwortung
| | § 161 | Hausordnung
| | Vierter Titel
| | | Anstaltsbeiräte
| | § 162 | Bildung der Beiräte
| | § 163 | Aufgabe der Beiräte
| | § 164 | Befugnisse
| | § 165 | Pflicht zur Verschwiegenheit
| | Fünfter Titel
| | | Kriminologische Forschung im Strafvollzug
| | § 166 |
Fünfter Abschnitt
| Vollzug weiterer freiheitsentziehender Maßnahmen in Justizvollzugsanstalten, Datenschutz beim Vollzug von Ordnungs-, Sicherungs-, Zwangs- und Erzwingungshaft, Sozial- und Arbeitslosenversicherung, Schlußvorschriften
| | Erster Titel
| | | Vollzug des Strafarrestes in Justizvollzugsanstalten
| | § 167 | Grundsatz
| | § 168 | Unterbringung, Besuche und Schriftverkehr
| | § 169 | Kleidung, Wäsche und Bettzeug
| | § 170 | Einkauf
| | Zweiter Titel
| | | Vollzug von Ordnungs-, Sicherungs-, Zwangs- und Erzwingungshaft
| | § 171 | Grundsatz
| | § 171a | Fixierung
| | § 172 | Unterbringung
| | § 173 | Kleidung, Wäsche und Bettzeug
| | § 174 | Einkauf
| | § 175 | Arbeit
| | Dritter Titel
| | | Arbeitsentgelt in Jugendstrafanstalten und im Vollzug der Untersuchungshaft
| | § 176 | Jugendstrafanstalten
| | § 177 | Untersuchungshaft
| | Vierter Titel
| | | Unmittelbarer Zwang in Justizvollzugsanstalten
| | § 178 |
| | Fünfter Titel
| | | Datenschutz beim Vollzug von Ordnungs-, Sicherungs-, Zwangs- und Erzwingungshaft
| | § 179 | Datenerhebung
| | § 180 | Verarbeitung
| | § 181 | Zweckbindung bei Übermittlungen
| | § 182 | Schutz besonderer Kategorien personenbezogener Daten
| | § 183 | Schutz der Daten in Akten und Dateisystemen
| | § 184 | Berichtigung, Löschung, Einschränkung der Verarbeitung
| | § 185 | Auskunft an die betroffene Person, Akteneinsicht
| | § 186 | Auskunft und Akteneinsicht für wissenschaftliche Zwecke und zur Wahrnehmung der Aufgaben des Europäischen Ausschusses zur Verhütung von Folter und unmenschlicher oder erniedrigender Behandlung oder Strafe
| | § 187 | (weggefallen)
| | Sechster Titel
| | | Anpassung des Bundesrechts
| | § 188 | (gestrichen)
| | § 189 | Verordnung über Kosten im Bereich der Justizverwaltung
| | Siebter Titel
| | | Sozial- und Arbeitslosenversicherung
| | § 190 | Reichsversicherungsordnung
| | § 191 | Angestelltenversicherungsgesetz
| | § 192 | Reichsknappschaftsgesetz
| | § 193 | Gesetz über die Krankenversicherung der Landwirte
| | § 194 | (gestrichen)
| | § 195 | Einbehaltung von Beitragsteilen
| | Achter Titel
| | | Einschränkung von Grundrechten, Inkrafttreten
| | § 196 | Einschränkung von Grundrechten
| | § 197 | (gestrichen)
| | § 198 | Inkrafttreten
| | § 199 | Übergangsfassung
| | § 200 | Höhe des Arbeitsentgelts
| | § 201 | Übergangsbestimmungen für bestehende Anstalten
| | § 202 | Freiheitsstrafe und Jugendhaft der Deutschen Demokratischen Republik
[…]

Vorschrift im Text:
§ 185 Auskunft an den die betroffene Person, Akteneinsicht
Stand: geltend
Textbeginn: Das Recht auf Auskunft der betroffenen Person gemäß Artikel 15 der Verordnung (EU) 2016/679 besteht nicht, soweit die Voraussetzungen einer Ausnahme nach § 34 Absatz 1 des Bundesdatenschutzgesetzes vorliegen. Steht der betroffenen Person ein Recht auf Auskunft […]

### Fall 69: KartRingfV 2001, 1
Inhaltsübersicht (Auszug):
| Abschnitt 1
Allgemeine Schutzbestimmungen
§ 1 | Anzeigepflichten
§ 2 | Überwachung
§ 3 | Befallsverdacht
§ 4 | Befallsfeststellung
§ 5 | Abgrenzung und Aufhebung der Sicherheitszone
§ 6 | Schutzmaßnahmen in der Sicherheitszone
§ 7 | Züchtungs- und Haltungsverbot
| Abschnitt 2
Besondere Schutzbestimmungen bei Befall
§ 8 | Verwendung und Behandlung bei Befall an Kartoffeln
§ 9 | Verwendung und Behandlung bei Befall an Tomatenpflanzen
§ 10 | Verbote und Beschränkungen bei Befall mit der Bakteriellen Ringfäule
§ 11 | Verbote und Beschränkungen bei Befall mit der Schleimkrankheit an Kartoffeln
§ 12 | Verbote und Beschränkungen bei Befall mit der Schleimkrankheit an Tomatenpflanzen
| Abschnitt 3
Ausnahmen, Ordnungswidrigkeiten
§ 13 | Ausnahmen zu Versuchs- und Züchtungszwecken
§ 14 | Ordnungswidrigkeiten

Vorschrift im Text:
§ 1 Anzeigepflichten
Stand: geltend
Textbeginn: (1) Der Verpflichtete nach Absatz 2 hat das Auftreten und den Verdacht des Auftretens
1. der Bakteriellen Ringfäule der Kartoffel (Bakterielle Ringfäule) (Schadorganismus: Clavibacter michiganensis (Smith) Smith et al. ssp. sepedonicus (Spieck. et Kotth.) Davi […]

### Fall 70: GewStG, 8a
Inhaltsübersicht (Auszug):
Abschnitt I |
| Allgemeines |
| | Steuerberechtigte | § 1
| | Steuergegenstand | § 2
| | Arbeitsgemeinschaften | § 2a
| | Befreiungen | § 3
| | Hebeberechtigte Gemeinde | § 4
| | Steuerschuldner | § 5
| | Besteuerungsgrundlage | § 6
Abschnitt II |
| Bemessung der Gewerbesteuer |
| | Gewerbeertrag | § 7
| | Sonderregelung bei der Ermittlung des Gewerbeertrags einer Organgesellschaft | § 7a
| | Sonderregelung bei der Ermittlung des Gewerbeertrags bei unternehmensbezogener Sanierung | § 7b
| | Hinzurechnungen | § 8
| | Hinzurechnung des Gewerbeertrags bei niedriger Gewerbesteuerbelastung | § 8a
| | Kürzungen | § 9
| | Maßgebender Gewerbeertrag | § 10
| | Gewerbeverlust | § 10a
| | Steuermesszahl und Steuermessbetrag | § 11
Abschnitt III |
| | (weggefallen) | §§ 12 und 13
Abschnitt IV |
| Steuermessbetrag |
| | Festsetzung des Steuermessbetrags | § 14
| | Steuererklärungspflicht | § 14a
| | Verspätungszuschlag | § 14b
| | Pauschfestsetzung | § 15
Abschnitt V |
| Entstehung, Festsetzung und Erhebung der Steuer |
| | Hebesatz | § 16
| | (weggefallen) | § 17
| | Entstehung der Steuer | § 18
| | Vorauszahlungen | § 19
| | Abrechnung über die Vorauszahlungen | § 20
| | Entstehung der Vorauszahlungen | § 21
| | (weggefallen) | §§ 22 bis 27
Abschnitt VI |
| Zerlegung |
| | Allgemeines | § 28
| | Zerlegungsmaßstab | § 29
| | Zerlegung bei mehrgemeindlichen Betriebsstätten | § 30
| | Begriff der Arbeitslöhne für die Zerlegung | § 31
| | (weggefallen) | § 32
| | Zerlegung in besonderen Fällen | § 33
| | Kleinbeträge | § 34
| | (weggefallen) | § 35
Abschnitt VII |
| Gewerbesteuer der Reisegewerbebetriebe |
| | | § 35a
Abschnitt VIII |
| Änderung des Gewerbesteuermessbescheids von Amts wegen |
| | | § 35b
Abschnitt IX |
| Durchführung |
| | Ermächtigung | § 35c
Abschnitt X |
| Schlussvorschriften |
| | Zeitlicher Anwendungsbereich | § 36
| | (weggefallen) | § 37

Vorschrift im Text:
§ 8a (ohne Überschrift)
Stand: weggefallen
Textbeginn: (weggefallen)
