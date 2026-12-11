Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen 8 Fälle. Jeder Fall zeigt eine
Zeile aus einem Verzeichnis von Pflichten und Verfahrensschritten und den Gesetzestext, aus dem sie stammen soll.
Prüfe jede Zeile nur am gezeigten Text.

Eine Zeile ist berechtigt, wenn der Text an der zitierten Stelle eine der vier Sachen anordnet: eine Pflicht für
Private (etwas tun, lassen, dulden, zahlen, melden, nachweisen, aufbewahren), einen Genehmigungsvorbehalt, ein
Antragserfordernis oder einen Verfahrensschritt, den eine Behörde oder Gemeinde vornehmen muss.
Keine Zeile verdienen: Rechenregeln, Begriffsbestimmungen, Ermächtigungen zum Erlass von Verordnungen, bloße
Befugnisse („kann“), Bußgeld- und Straftatbestände, Rechte anderer, Inhalte von Plänen, bloße Verweise, reine
Zuständigkeitsregeln, Inhalte von Prüfungen und technische Messvorschriften, die niemandem eine Handlung auferlegen.

Antworte nur mit einem JSON-Array, ein Objekt je Fall, in der Reihenfolge der Fälle:
{"fall": <Nummer>, "urteil": "pflicht" | "grenzfall" | "keine_pflicht", "adressat": "stimmt" | "falsch",
"art": "stimmt" | "falsch", "begruendung": "<ein bis zwei Sätze>"}
„adressat“ und „art“ beziehen sich auf die Angaben der Zeile. Adressaten: buerger, unternehmen, jeder (beide),
behoerde, gemeinde, dritte (Kammern, Kassen, Verbände, Gerichte als Beteiligte und Ähnliche).

### Fall 25: BTGO 2025 § 92 Rechtsverordnungen
Zeile: Adressat behoerde („Präsident“), Art entscheidung. Für den Bericht des federführenden Ausschusses eine Frist bestimmen.
Zitat der Zeile: „Dabei hat er eine Frist zu bestimmen, innerhalb der der federführende Ausschuss dem Bundestag einen Bericht vorzulegen hat“

Text der Vorschrift:
Rechtsverordnungen der Bundesregierung, die der Zustimmung des Bundestages bedürfen oder deren Aufhebung der Bundestag innerhalb einer bestimmten Frist verlangen kann, überweist der Präsident im Benehmen mit dem Ältestenrat unmittelbar an die zuständigen Ausschüsse. Dabei hat er eine Frist zu bestimmen, innerhalb der der federführende Ausschuss dem Bundestag einen Bericht vorzulegen hat. Der Bericht des Ausschusses ist auf die Tagesordnung der nächsten Sitzung des Bundestages zu setzen. Legt der Ausschuss diesen Bericht nicht rechtzeitig vor, ist die Vorlage auch ohne Ausschussbericht zur Beschlussfassung auf die Tagesordnung der nächsten Sitzung des Bundestages zu setzen.

### Fall 26: GlashütteV § 3 Uhren
Zeile: Adressat jeder, Art handlung. Uhren im Sinne dieser Verordnung sind Instrumente, deren Hauptfunktion die Zeitmessung ist, und sonstige Instr
Zitat der Zeile: „Uhren im Sinne dieser Verordnung sind Instrumente, deren Hauptfunktion die Zeitmessung ist, und sonstige Instrumente mit Zeitmessfunktion“

Text der Vorschrift:
Uhren im Sinne dieser Verordnung sind Instrumente, deren Hauptfunktion die Zeitmessung ist, und sonstige Instrumente mit Zeitmessfunktion.

### Fall 27: BeschussV Anlage I Technische Anforderungen an und Prüfvorschriften für Feuerwaffen und sonstige Gegenstände, die der Beschussprüfung nach § 5 des Gesetzes unterliegen, und technische Anforderungen an Prüfgegenstände nach den §§ 7 bis 10 des Gesetzes
Zeile: Adressat behoerde („Beschussamt (aus dem Zusammenhang)“), Art handlung. Nach Einfüllen der Pulverladung einen Filzpfropfen von mindestens 20 mm Höhe auf das Pulver setzen.
Zitat der Zeile: „wird ein Filzpfropfen von mindestens 20 mm Höhe auf das Pulver gesetzt“

Text der Vorschrift:
… | in g
Richtwert in bar | Pulver | Schrot bzw. Langgeschoss | Pulver | Schrot bzw. Langgeschoss
a) | 10 | 750 | 6,5 | 36 | 13 | 65
| 12 | 750 | 6,5 | 36 | 13 | 65
| 14 | 750 | 6,5 | 36 | 13 | 65
| 16 | 800 | 5,5 | 32 | 12 | 60
| 20 | 850 | 5 | 25 | 10 | 55
| 24 | 850 | 5 | 25 | 10 | 55
| 28 | 850 | 4 | 22 | 9 | 40
| 32 | 850 | 4 | 22 | 9 | 40
| 36 | 850 | 3,5 | 17 | 8 | 30
| 9 mm | 850 | 3,5 | 17 | 8 | 30
b) | .31 | 1 200 | 2,5 | 6 | 6 | 10
| .36 | 1 200 | 3,5 | 8 | 7 | 12
| .41 | 1 200 | 5 | 12 | 8 | 16
| .44 | 1 400 | 6 | 15 | 9,5 | 19
| .45 | 1 400 | 6 | 16 | 10 | 19
| .50 | 1 400 | 8 | 20 | 13 | 24
| .54 | 1 400 | 9 | 28 | 14,5 | 28
| .58 | 1 400 | 10 | 31 | 16,5 | 31
| .69 | 1 400 | 12 | 40 | 20 | 45
Buchstabe a = Waffen mit glatten LäufenBuchstabe b = Waffen mit gezogenen Läufen
2.1.4 Der Beschuss ist wie folgt durchzuführen:Waffen mit glatten Läufen sind in der Regel mit Schrot, sofern sie jedoch für den Kugelschuss bestimmt sind, mit einem Langgeschoss, Waffen mit gezogenen Läufen grundsätzlich mit einem Langgeschoss zu laden. Nach Einfüllen der vorgeschriebenen Pulverladung wird ein Filzpfropfen von mindestens 20 mm Höhe auf das Pulver gesetzt. Anschließend werden Schrote mit einem Durchmesser zwischen 2,5 mm und 3 mm bzw. das Langgeschoss geladen. Im Falle der Schrotladung wird abschließend zur Fixierung der Schrote im Lauf ein Filzpfropfen von mindestens 10 mm Höhe gesetzt. Das Pulver darf beim Ladevorgang nicht gepresst werden.
2.1.5 Für die Pistolen mit einem oder mehreren Läufen, für die ein Beschuss nach Nummer 2.1.3 in Verbindung mit Nummer 2.1.2 nicht möglich ist, wird die Beschussladung unter Berücksichtigung der Länge des Laufes oder der Läufe nach der für diesen Waffentyp vorgesehenen maximalen Gebrauchsladung festgelegt. Das Pulver darf beim Ladevorgang nicht gepresst werden.
2.1.6 Für Revolver und Waffen, deren Pulverraum oder deren Ladehülse ohne Zündhütchen die Aufnahme der in Nummer 2.1.2 genannten Beschussladung nicht erlaubt, wird das Volumen des Pulverraumes durch die maximal mögliche Menge an Beschusspulver gefüllt. Das Geschoss wird eingeführt und bis zum glatten Abschließen eingedrückt.
2.1.7 Der Beschuss ist mit zwei Schüssen durc …

### Fall 28: HwO § 31
Zeile: Adressat behoerde („Handwerkskammer“), Art beteiligung. Dem Prüfling das Ergebnis der Prüfungsleistung im ersten Teil schriftlich oder elektronisch mitteilen.
Zitat der Zeile: „ist das Ergebnis der Prüfungsleistung im ersten Teil der Gesellenprüfung dem Prüfling schriftlich oder elektronisch mitzuteilen“

Text der Vorschrift, Absatz 2:
(2) Dem Prüfling ist ein Zeugnis auszustellen. Dem Ausbildenden werden auf dessen Verlangen die Ergebnisse der Gesellenprüfung des Lehrlings (Auszubildenden) übermittelt. Sofern die Gesellenprüfung in zwei zeitlich auseinander fallenden Teilen durchgeführt wird, ist das Ergebnis der Prüfungsleistung im ersten Teil der Gesellenprüfung dem Prüfling schriftlich oder elektronisch mitzuteilen.

### Fall 29: AktG § 394 Berichte der Aufsichtsratsmitglieder
Zeile: Adressat buerger („Aufsichtsratsmitglieder, die auf Veranlassung einer Gebietskörperschaft gewählt oder entsandt worden sind“), Art bericht. Der Gebietskörperschaft die ihnen obliegenden Berichte erstatten.
Zitat der Zeile: „die sie der Gebietskörperschaft zu erstatten haben“

Text der Vorschrift:
Aufsichtsratsmitglieder, die auf Veranlassung einer Gebietskörperschaft in den Aufsichtsrat gewählt oder entsandt worden sind, unterliegen hinsichtlich der Berichte, die sie der Gebietskörperschaft zu erstatten haben, keiner Verschwiegenheitspflicht. Für vertrauliche Angaben und Geheimnisse der Gesellschaft, namentlich Betriebs- oder Geschäftsgeheimnisse, gilt dies nicht, wenn ihre Kenntnis für die Zwecke der Berichte nicht von Bedeutung ist. Die Berichtspflicht nach Satz 1 kann auf Gesetz, auf Satzung oder auf dem Aufsichtsrat in Textform mitgeteiltem Rechtsgeschäft beruhen.

### Fall 30: FahrschAusbO 2012 Anlage 4 (zu § 5 Absatz 3) Die besonderen Ausbildungsfahrten für die Klassen A1, A2, A, B, BE, C1, C1E, C und CE
Zeile: Adressat unternehmen („Fahrschule (aus dem Zusammenhang)“), Art handlung. Überlandschulung auf Bundes- oder Landstraße durchführen, davon eine Fahrt mit mindestens zwei Stunden zu je 45 Minuten.
Zitat der Zeile: „Schulung auf Bundes- oder Landstraße (Überlandschulung, davon eine Fahrt mit mindestens zwei Stunden zu je 45 Minuten)“

Text der Vorschrift:
(Fundstelle BGBl. I 2014, 375)
| Besondere Ausbildungsfahrten | A1 A2 A B | A1 auf A2A1 auf AA2 auf A | B auf BEB auf C1C1 auf CC1 auf C1E | B auf CC auf CE | C1 und C1E in einem gemeinsamen Ausbildungsgang | C und CE in einem gemeinsamen Ausbildungsgang
Solo | Zug | Gesamt | Solo | Zug | Gesamt
1 | Schulung auf Bundes- oder Landstraße (Überlandschulung, davon eine Fahrt mit mindestens zwei Stunden zu je 45 Minuten) | 5 | 3 | 3 | 5 | 1 | 3 | 4 | 3 | 5 | 8
2 | Schulung auf Autobahnen oder auf Kraftfahrstraßen mit Fahrbahnen für eine Richtung, die durch Mittelstreifen oder sonstige bauliche Einrichtungen getrennt sind und mindestens zwei Fahrstreifen je Richtung haben (davon eine Fahrt mit mindestens zwei Stunden zu je 45 Minuten und, soweit möglich, mindestens eine Stunde zu 45 Minuten auf den oben genannten Straßen ohne Geschwindigkeitsbegrenzung oder mit einer Geschwindigkeitsbegrenzung nicht unter 120 km/h) | 4 | 2 | 1 | 2 | 1 | 1 | 2 | 1 | 2 | 3
3 | Schulung bei Dämmerung oder Dunkelheit (zusätzlich zu den Fahrten nach den Nummern 1 und 2, mindestens zur Hälfte auf Autobahnen, Bundes- oder Landstraßen in Stunden zu je 45 Minuten) | 3 | 1 | 1 | 3 | 0 | 2 | 2 | 0 | 3 | 3

### Fall 31: GntDSVVDV 2024 § 25 Bachelorarbeit
Zeile: Adressat behoerde („Erstprüferin oder Erstprüfer“), Art handlung. Studierende während der Anfertigung der Bachelorarbeit betreuen.
Zitat der Zeile: „Bei der Anfertigung der Bachelorarbeit werden die Studierenden von der Erstprüferin oder dem Erstprüfer betreut“

Text der Vorschrift, Absatz 2:
(2) Die Bachelorarbeit wird trimesterübergreifend im achten und neunten Trimester angefertigt. Die Bearbeitungszeit beträgt insgesamt zwei Monate. In dieser Zeit sind die Studierenden von der Anwesenheitspflicht befreit und von anderen Studienaufgaben mit Ausnahme der Teilnahme an Wiederholungsprüfungen freigestellt. Bei der Anfertigung der Bachelorarbeit werden die Studierenden von der Erstprüferin oder dem Erstprüfer betreut.

### Fall 32: VersFinKflAusbV § 12 Prüfungsbereich „Kommunikation und Handeln im Kundenkontakt“
Zeile: Adressat behoerde („Prüfungsausschuss“), Art handlung. Dem Prüfling zwei praxisbezogene Aufgaben zur Auswahl stellen.
Zitat der Zeile: „stellt der Prüfungsausschuss dem Prüfling zwei praxisbezogene Aufgaben“

Text der Vorschrift, Absatz 4:
(4) Für die Gesprächssimulation stellt der Prüfungsausschuss dem Prüfling zwei praxisbezogene Aufgaben aus dem nach Absatz 2 zugrunde gelegten Gebiet zur Auswahl. Der Prüfling hat eine der Aufgaben auszuwählen. Für die Auswahl der Aufgabe und die Vorbereitung auf die Gesprächssimulation stehen ihm insgesamt 15 Minuten zur Verfügung.
