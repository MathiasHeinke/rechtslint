Du bist unabhängiger Gegenleser für deutsche Gesetzestexte. Unten stehen 4 Fälle. Jeder Fall zeigt eine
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

### Fall 169: KälteanlMstrV § 6 Situationsaufgabe
Zeile: Adressat buerger („Prüfling“), Art aufzeichnung. Die Arbeiten an der Situationsaufgabe dokumentieren.
Zitat der Zeile: „Fehler und Störungen sind zu beheben und die Arbeiten zu dokumentieren“

Text der Vorschrift, Absatz 2:
(2) Als Situationsaufgabe ist eine Fehler- und Störungssuche an einer Kälteanlage oder an einem Klimagerät unter Berücksichtigung von Qualität, Zeit, Materialeinsatz und Arbeitsorganisation durchzuführen. Fehler und Störungen sind zu beheben und die Arbeiten zu dokumentieren.

### Fall 170: BMWKBGebKAIV § 2 Höhe der Gebühren; Befreiung von Gebühren
Zeile: Adressat jeder, Art handlung. (3) Wert eines Gutes im Sinne dieser Verordnung ist das dem Empfänger in Rechnung gestellte Entgelt oder, in E
Zitat der Zeile: „(3) Wert eines Gutes im Sinne dieser Verordnung ist das dem Empfänger in Rechnung gestellte Entgelt oder, in Ermangelung eines Empfängers oder eines feststellbaren Entgelts, der statistische Wert im Sinne der Vorschriften über die Statistik des grenzüberschreitenden Warenverkehrs“

Text der Vorschrift, Absatz 3:
(3) Wert eines Gutes im Sinne dieser Verordnung ist das dem Empfänger in Rechnung gestellte Entgelt oder, in Ermangelung eines Empfängers oder eines feststellbaren Entgelts, der statistische Wert im Sinne der Vorschriften über die Statistik des grenzüberschreitenden Warenverkehrs. Stellt sich ein Rechtsgeschäft oder eine Handlung als Teil eines einheitlichen wirtschaftlichen Gesamtvorgangs dar, so ist bei der Anwendung der Wertgrenzen dieser Verordnung der Wert des Gesamtvorgangs zugrunde zu legen.

### Fall 171: BioAbfV Anhang 2 (zu § 2 Nummer 2, § 3 Absatz 2 bis 7) Anforderungen an die hygienisierende Behandlung von Bioabfällen zur Gewährleistung der seuchen- und phytohygienischen Unbedenklichkeit
Zeile: Adressat unternehmen („Betreiber (aus dem Zusammenhang)“), Art handlung. Vegetationsspitze und untere ältere Blätter der Nachweispflanzen entfernen.
Zitat der Zeile: „werden die Vegetationsspitze und die unteren älteren Blätter entfernt“

Text der Vorschrift:
…  untersucht.ProbenaufarbeitungNach Beendigung des hygienisierenden Verfahrensschritts (z. B. Entnahme nach Beendigung der Prozessprüfung auf einer thermophilen Kompostierungsanlage) wird die TMV-Erregerprobe von eventuell vorhandenen nicht verrotteten groben Bestandteilen befreit. Unter Zusatz von 30 ml Phosphatpuffer nach Sörensen oder entsprechend (0,05 mol/l; pH-Wert 7) wird die Probe in einem Mörser zerkleinert. Die Probensuspension wird auf die Filtriergaze gegeben und ausgepresst. Der Probenextrakt wird in ein verschließbares Glas- oder Kunststoffgefäß überführt.Mit den mitgeführten Positiv-Kontrollproben wird in gleicher Weise verfahren.BiotestAls Nachweis für die Infektion werden die Extrakte aus den Proben und aus den Kontrollen auf Blätter der Testpflanze (Nicotiana glutinosa L.) aufgetragen. Der Biotest wird an Nachweispflanzen durchgeführt, die sich im 6 – 8-Blattstadium befinden.Für die Inokulation der 12 reisolierten TMV-Erregerproben werden insgesamt 12 Nachweispflanzen benötigt, wobei je Prüfbereich vier Proben an vier Pflanzen getestet werden.An den Nachweispflanzen werden die Vegetationsspitze und die unteren älteren Blätter entfernt, so dass jeweils vier voll ausgebildete Blätter für die Inokulation an den Pflanzen verbleiben. Für die bessere Vergleichbarkeit bei Lokalläsionen an Pflanzen mit Blättern unterschiedlicher Größe und unterschiedlichen Alters ist das lateinische Quadrat als Versuchsanordnung zu wählen. Voraussetzung hierfür ist die gleiche Anzahl an TMV-Proben, Testpflanzen und Blättern. Bei der Prozessprüfung werden die drei charakteristischen Prüfbereiche des Rottekörpers in jeweils vierfacher Wiederholung überprüft. Das folgende Schema verdeutlicht die Versuchsanordnung der Halbblattmethode unter Einbeziehung der Positiv-Kontrollprobe (P) für die vier zu prüfenden TMV-Proben (A, B, C, D) eines Prüfbereichs:
| Pflanze 1 | Pflanze 2 | Pflanze 3 | Pflanze 4
Blatt-position | Blatthälfte(aus RichtungBlattspitze) | Blatthälfte(aus RichtungBlattspitze) | Blatthälfte(aus RichtungBlattspitze) | Blatthälfte(aus RichtungBlattspitze)
links | rechts | links | rechts | links | rechts | links | rechts
1. Blatt | A | P | P | D | C | P | P | B
2. …

### Fall 172: VUDat-DV § 4 Datenübermittlung an das Bundesamt zum Zwecke der Führung der Verkehrsunternehmensdatei, Datenlöschung
Zeile: Adressat behoerde („Das Bundesamt als speichernde Stelle“), Art aufzeichnung. Jede Übermittlung mit übermittelten Daten, Stelle, Verantwortlichem und Zeitpunkt protokollieren.
Zitat der Zeile: „hat als speichernde Stelle zu jeder Übermittlung nach Absatz 1 Satz 1 zum Zwecke der Datenschutzkontrolle und Datensicherung zu protokollieren“

Text der Vorschrift, Absatz 2:
(2) Das Bundesamt hat als speichernde Stelle zu jeder Übermittlung nach Absatz 1 Satz 1 zum Zwecke der Datenschutzkontrolle und Datensicherung zu protokollieren:
1. die übermittelten Daten,
2. die übermittelnde öffentliche Stelle,
3. die für die Übermittlung verantwortliche Person und
4. den Übermittlungszeitpunkt.
Die Protokolldaten sind durch geeignete Vorkehrungen gegen zweckfremde Verwendung sowie gegen sonstigen Missbrauch zu schützen und sechs Monate nach ihrer Erstellung automatisiert zu löschen. Ergibt sich innerhalb dieser Frist der Bedarf für eine längere Speicherung zum Zwecke der Datenschutzkontrolle oder der Datensicherheit, so sind die Protokolldaten unverzüglich nach Fortfall dieses Bedarfs zu löschen.
