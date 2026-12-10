# Gegenlesen durch eine andere Modellfamilie (Strang F)

Besitz: Hauptsitzung. Je Lauf ein Ordner mit Datum.

Verfahren: Die Funde gehen als heutiger Wortlaut der Vorschrift an ein Modell
einer anderen Familie, gemischt mit Vergleichsfällen ohne bekannten Mangel, in
zufälliger Reihenfolge und ohne unser Urteil. Das Modell arbeitet ohne
Werkzeuge. Die Herkunft (Bundesgesetzblatt oder Konsolidierung) wird getrennt
an der amtlichen Ausgabe gelesen.

## 2026-12-10

- 24 Fälle: 18 Funde, 6 Vergleichsfälle. Leser: Gemini 4 Neon (high) über `agy`.
- Alle 6 Vergleichsfälle: kein Mangel. 15 von 18 Funden: Mangel bestätigt.
- Verworfen: `bund/aelv-2024/1` und `bund/sachenr-dv/12`. Die Beträge in
  Deutscher Mark sind dort gewollte historische Anknüpfungswerte.
- Fall 11 (`bund/awsv/anlage-1`) war im ersten Paket falsch ausgeschnitten, die
  Stelle fehlte. Mit richtigem Ausschnitt neu vorgelegt: Mangel bestätigt.
- Herkunft der sechs Textfehler: vier stehen im Bundesgesetzblatt (LNGG, AwSV,
  PublG, EUTBV), zwei sind erst in der Konsolidierung entstanden (PAuswGebV,
  BGB § 1517). Gelesen von einem Unteragenten (Opus) an der amtlichen Ausgabe;
  EUTBV und PAuswGebV zusätzlich von der Hauptsitzung am amtlichen PDF.
- Stufe `bestaetigt` haben damit sechs Funde. Die Verweise auf weggefallene
  Vorschriften bleiben `gelesen`, bis ihre Herkunft geprüft ist.
- Zweiter fremder Leser: Grok 4.7 (`xai/grok-4.7`), dasselbe Paket. Alle 6
  Vergleichsfälle ohne Mangel, 16 von 17 gewerteten Funden als Mangel gelesen
  (Fall 11 wegen des falschen Ausschnitts nicht gewertet). Strittig ist nur
  `bund/sachenr-dv/12`: Gemini kein Mangel, Grok überholte Größe mit unklarem
  Gewicht; der Fund steht deshalb auf `gelesen`, nicht auf `verworfen`. Beim
  Gewicht urteilen die Leser oft verschieden, das ist je Fund in
  `urteile.jsonl` vermerkt (`gewicht_einig`).
- GPT-6.2 Sol war als weiterer fremder Leser vorgesehen und antwortete mit 429
  (Kontingent). Kein Ausweichen auf eine bezahlte Lane.

Dateien: `auftrag.md` (Paket mit Auftrag), `schluessel.json` (Fallnummer zu
Vorschrift), `gemini-4-neon-high.json`, `grok-4.7.json`, `herkunft.md`, `urteile.jsonl`.

## 2026-12-10, Verweise im Abgleich mit lean-german-law

Anlass: Das Nachbarprojekt github.com/0hEve/lean-german-law (Kevin Gruetters,
MIT) prüft dieselben Verweise auf demselben Korpus und kommt auf andere
Listen. `verweispaket.py` zieht je Gruppe eine stabile Stichprobe (kleinster
SHA-1 des Schlüssels), mischt zehn aufgelöste Verweise ohne Befund darunter
und legt jeden Fall mit dem Wortlaut der Vorschrift und dem heutigen Stand
des Ziels vor. Der Leser erfährt nicht, wer den Fund hat. Leser: Gemini 4
Neon (high) über `agy`, ohne Werkzeuge, 112 Fälle in 14 Paketen.

| Gruppe | Fälle | toter Verweis | gewollt historisch | in Ordnung | kein solcher Verweis | unklar |
| --- | --- | --- | --- | --- | --- | --- |
| beide Projekte (drei Klassen) | 18 | 14 | 2 | 0 | 0 | 2 |
| nur lean-german-law: Norm weggefallen | 12 | 6 | 4 | 0 | 2 | 0 |
| nur lean-german-law: Norm fehlt | 12 | 8 | 2 | 0 | 2 | 0 |
| nur lean-german-law: Absatz fehlt | 12 | 4 | 4 | 2 | 1 | 1 |
| nur wir: Norm weggefallen | 12 | 4 | 5 | 0 | 1 | 2 |
| nur wir: Norm fehlt | 12 | 4 | 1 | 0 | 7 | 0 |
| nur wir: Absatz fehlt | 12 | 4 | 0 | 0 | 8 | 0 |
| nur wir: Absatz weggefallen | 12 | 7 | 4 | 0 | 1 | 0 |
| Vergleichsfälle | 10 | 1 | 0 | 9 | 0 | 0 |

Lesart, mit Vorsicht wegen der kleinen Stichproben:
- Was beide Projekte finden, hält der Leser in 14 von 18 Fällen für einen
  toten Verweis.
- In den Gruppen „nur lean-german-law“ ist die Hälfte ein toter Verweis
  (18 von 36). Uns entgehen dort echte Funde, etwa die Berlin-Klauseln auf
  §§ 13 und 14 des Dritten Überleitungsgesetzes und Verweise auf §§ 81a bis
  81e SVG, § 104a und § 110d VAG, § 160b BBG.
- In „nur wir: Norm fehlt“ und „nur wir: Absatz fehlt“ liest der Leser 15 von
  24 Fällen als „kein solcher Verweis“: Unser Parser ordnet den Verweis dem
  falschen Gesetz zu. Muster: „dieses Gesetzes“ meint ein zuvor genanntes
  anderes Gesetz, ein Verweis ohne Gesetzesnamen gehört zu einem vorher
  genannten Gesetz, Abkommen oder EU-Anhang, „Kostenordnung“ wird auf eine
  fremde Kostenordnung aufgelöst, und „Artikel 134 Abs. 4 und 135 Abs. 5“
  wird als Absatz 135 gelesen.
- Der eine Vergleichsfall mit Mangel (`bund/mschnausbv-2004/3`) ist kein
  Lesefehler: Der Verweis meint § 1 Abs. 2 des Berufsbildungsgesetzes von
  1969 und trifft heute das Gesetz von 2005 mit anderem Inhalt (Klasse V05).

Dateien in `2026-12-10-verweise/`: `paket-NN.md`, `schluessel.json`
(Fallnummer zu Gruppe und Schlüssel), `gemini-4-neon-high-NN.json`,
`urteile.jsonl`.

## 2026-12-10, zweites Paket: strittige Gruppen aus dem Abgleich

Quelle der Fälle: die Tabellen in `pruefungen/abgleich-lean-german-law/`
(Seite `nur_sie`, nach Grund), gezogen mit
`verweispaket.py bauen-aus-abgleich`. 86 Fälle in 11 Paketen, derselbe Leser,
dasselbe Verfahren.

| Gruppe (alle „nur lean-german-law“) | Fälle | toter Verweis | gewollt historisch | in Ordnung | kein solcher Verweis | unklar |
| --- | --- | --- | --- | --- | --- | --- |
| Absatz fehlt, Grund: unser Parser | 12 | 9 | 0 | 0 | 2 | 1 |
| Norm weggefallen, Grund: unser Parser | 12 | 7 | 3 | 0 | 2 | 0 |
| Norm fehlt, Grund: unser Parser | 12 | 2 | 3 | 0 | 7 | 0 |
| Absatz fehlt, laut Abgleich steht er im Zieltext | 12 | 0 | 0 | 12 | 0 | 0 |
| „Absatz 1“ einer Norm ohne Zählung | 8 | 4 | 1 | 1 | 1 | 1 |
| unser Filter: Berlin-Klausel | 6 | 4 | 2 | 0 | 0 | 0 |
| unser Filter: erledigtes Gesetz | 8 | 3 | 5 | 0 | 0 | 0 |
| unser Filter: Übergangsvorschrift | 8 | 0 | 6 | 0 | 1 | 1 |
| Vergleichsfälle | 8 | 1 | 0 | 7 | 0 | 0 |

Lesart:
- Wo der Abgleich sagt, der Absatz stehe im Zieltext, gibt der Leser uns in
  12 von 12 Fällen recht: Dort irrt der Parser des Nachbarprojekts.
- Wo der Abgleich unseren Parser als Ursache nennt, sind bei fehlenden
  Absätzen 9 von 12 und bei weggefallenen Normen 7 von 12 echte tote
  Verweise, die uns entgehen (etwa `bund/wehrpflg/11` auf § 5 Abs. 1a,
  `bund/windseev-1/4` auf § 57 Abs. 5 WindSeeG, `bund/indmechaausbv/3` auf
  § 1 Abs. 3). Bei fehlenden Normen liegt der Fehler dagegen meist beim
  Nachbarprojekt (7 von 12 „kein solcher Verweis“).
- „Absatz 1“ einer Norm ohne Zählung ist nicht durchweg ein Artefakt: In vier
  von acht Fällen regelt die Zielnorm heute etwas anderes (§ 29 BBiG,
  § 48 BLV, § 122 BBG). Das sind Verweise auf eine Neufassung gleichen
  Namens, also Klasse V05.
- Unser Filter „Übergangsvorschrift“ hält: kein toter Verweis in acht Fällen.
  Bei „Berlin-Klausel“ und „erledigtes Gesetz“ liest ein Leser ohne Vorwissen
  die Hälfte als toten Verweis, weil der Text im Präsens steht. Ob wir diese
  Fälle weiter aussortieren oder als eigene Klasse zeigen, ist eine
  Entscheidung über die Darstellung, keine über den Parser.
- Der Vergleichsfall mit Mangel ist wieder `bund/mschnausbv-2004/3`.

Dateien in `2026-12-10-verweise-2/`: wie oben.

## 2026-12-10, drittes Paket: neue Klassen V06 und T04

Quelle: die Stichproben `befunde/stichproben/V06.tsv` und `T04.tsv` (je 30
Fälle, kleinster SHA-1), dazu 8 und 10 Vergleichsfälle ohne Befund. Gebaut
mit `klassenpaket.py`, gelesen von Gemini 4 Neon (high), 78 Fälle in 10
Paketen. T05 ist nicht dabei: Die Klasse gibt amtliche Vermerke wörtlich
wieder, da gibt es nichts zu beurteilen.

| Gruppe | Fälle | bestätigt | anders gelesen |
| --- | --- | --- | --- |
| V06 Grundlage weggefallen | 21 | 20 | 1 kein solcher Verweis |
| V06 Grundlage fehlt | 9 | 9 | |
| V06 Vergleichsfälle | 8 | 7 ohne Mangel | 1 anderer Inhalt |
| T04 Norm fehlt in der Übersicht | 5 | 5 | |
| T04 weggefallen, noch betitelt | 7 | 7 | |
| T04 Titel weicht ab | 10 | 5 | 3 nur Schreibweise, 1 passt, 1 unklar |
| T04 Titel weicht leicht ab | 6 | 1 | 5 nur Schreibweise |
| T04 Eintrag ohne Norm | 2 | 1 | 1 unklar |
| T04 Vergleichsfälle | 10 | 10 ohne Mangel | |

Lesart:
- V06 trägt: 29 von 30. Der eine Fehlgriff (`bund/luftr-ndv/eingangsformel`)
  nimmt den Artikel des Änderungsgesetzes, der die Ermächtigung eingefügt
  hat, selbst als Ermächtigung.
- Der V06-Vergleichsfall mit Mangel (`bund/ausbberaufhv-4/eingangsformel`
  auf § 104 BBiG) ist kein Fall 1969 gegen 2005: Die Eingangsformel von 2010
  nennt das Berufsbildungsgesetz vom 23. März 2005. Der Inhalt von § 104 hat
  sich innerhalb desselben Gesetzes verschoben; das erkennen wir ohne
  Fassungsgeschichte nicht.
- T04 trägt bei „Norm fehlt“ und „weggefallen, noch betitelt“ (12 von 12).
  „Titel weicht leicht ab“ ist fast nur Schreibweise (5 von 6) und taugt
  nicht als Fehlerklasse; „Titel weicht ab“ ist zur Hälfte ein Widerspruch
  in der Sache.

## 2026-12-10, viertes Paket: Nachlesung nach der Parserkorrektur

Nach der Korrektur der Verweisauflösung (Commit `e942b50`) neu gezogen: was
jetzt noch nur wir melden, aus den Tabellen des Abgleichs
(`verweispaket.py bauen-aus-abgleich <ordner> nur-wir`). 68 Fälle in 9
Paketen, derselbe Leser.

| Gruppe (alle „nur wir“) | Fälle | toter Verweis | gewollt historisch | in Ordnung | kein solcher Verweis | unklar |
| --- | --- | --- | --- | --- | --- | --- |
| Norm weggefallen | 12 | 9 | 2 | 0 | 1 | 0 |
| Norm fehlt | 16 | 7 | 1 | 1 | 7 | 0 |
| Absatz fehlt | 20 | 9 | 2 | 0 | 8 | 1 |
| Absatz fehlt, bloßer Absatzverweis | 12 | 2 | 0 | 0 | 10 | 0 |
| Vergleichsfälle | 8 | 1 | 0 | 7 | 0 | 0 |

Lesart:
- „Norm weggefallen“ trägt (11 von 12 tot oder gewollt historisch).
- Bei „Norm fehlt“ und „Absatz fehlt“ ist weiterhin knapp die Hälfte eine
  Fehlauflösung. Verbliebene Muster: nachgestellter Gesetzesname („§§ 28d bis
  28n und 28r des Vierten Buches“, „§ 2 Abs. 2 Neuntes Buch“, „… des
  Hochschulrahmengesetzes“ am Satzende); Zeilen der Inhaltsübersicht werden
  als Verweis in ein fremdes Gesetz gelesen; „dieser Verordnung“ und „dieses
  Gesetzes“ nach einem zuvor genannten anderen Regelwerk; Artikel eines
  Abkommens im Zustimmungsgesetz; „§§ 12 Abs. 2 bis 4 und 13“ als Absatz 13.
- Der bloße Absatzverweis ohne Paragraf ist als Klasse nicht haltbar (10 von
  12 falsch): „Absatz 3“ in Bußgeldkatalogen gehört zum vorangehenden
  „entgegen § 26“, in anderen Fällen zu einer Richtlinie, einem Abkommen oder
  einem EU-Anhang; „Absatz 2 und 50 Prozent“ wird als Absatz 50 gelesen.
- Der Vergleichsfall mit Mangel ist erneut `bund/mschnausbv-2004/3`.

## 2026-12-11, fünftes Paket: frische Fälle nach der zweiten Korrektur

Nach Commit `2831319` (sieben Muster behoben) neu gezogen, diesmal nur Fälle,
die in keinem früheren Lauf vorkamen (`verweispaket.py` schließt die
Schlüssel der Nachbarordner aus). 63 Fälle in 8 Paketen, derselbe Leser.

| Gruppe (alle „nur wir“) | Fälle | toter Verweis | gewollt historisch | in Ordnung | kein solcher Verweis | unklar |
| --- | --- | --- | --- | --- | --- | --- |
| Norm weggefallen | 12 | 7 | 4 | 0 | 1 | 0 |
| Norm fehlt | 16 | 7 | 2 | 1 | 6 | 0 |
| Absatz fehlt | 20 | 7 | 4 | 1 | 7 | 1 |
| Absatz fehlt, bloßer Absatzverweis | 7 | 2 | 0 | 2 | 3 | 0 |
| Vergleichsfälle | 8 | 1 | 0 | 7 | 0 | 0 |

Lesart:
- An frischen Fällen ist der Anteil der Fehlauflösungen bei „Norm fehlt“ und
  „Absatz fehlt“ nicht gesunken (13 von 36, mit „in Ordnung“ 15 von 36). Die
  Korrekturen haben die gelesenen Muster entfernt, der Rest ist ein langer
  Schwanz einzelner Formen: Zahlen als Absatz („1,25 v. H.“, „15 000 Euro“,
  „7 Cent“, „60 v. H.“), „Abschnitt 7“ als Absatz 7, Aufzählungen wie
  „§§ 802g bis 802i, 802j Abs. 1 und 2, 793“, verkürzte Verweise auf ein im
  Absatz davor genanntes Gesetz, Abkommen im Zustimmungsgesetz, „§§ 338ff“.
- Folgerung: Was in V02 nur wir melden, wird nicht durch weitere Muster
  belastbar, sondern durch Lesen. Diese Fälle bekommt der fremde Leser
  vollständig; die Stufe im Befund folgt seinem Urteil.
- „Norm weggefallen“ trägt weiter (11 von 12).

## 2026-12-11, sechstes Paket: der ungelesene Rest

Alle Funde „Norm fehlt“ und „Absatz fehlt“, die nach den Korrekturen nur wir
melden und die noch in keinem Lauf vorkamen
(`verweispaket.py bauen-aus-abgleich <ordner> rest`): 48 Fälle und 8
Vergleichsfälle, derselbe Leser. Damit hat jeder dieser Alleinfunde ein
fremdes Urteil.

| Gruppe (alle „nur wir“) | Fälle | toter Verweis | gewollt historisch | in Ordnung | kein solcher Verweis | unklar |
| --- | --- | --- | --- | --- | --- | --- |
| Norm fehlt | 5 | 1 | 2 | 0 | 2 | 0 |
| Absatz fehlt | 43 | 17 | 16 | 0 | 10 | 0 |
| Vergleichsfälle | 8 | 1 | 0 | 7 | 0 | 0 |

Lesart:
- Ein Viertel ist weiter Fehlauflösung (12 von 48), ein gutes Drittel ein
  toter Verweis, ein gutes Drittel gewollt historisch (Verweise auf einen
  früheren Stand, den das Gesetz selbst benennt).
- Die Stufe im Befund folgt dem Urteil: toter Verweis wird `gelesen`,
  Fehlauflösung `verworfen`, gewollt historisch wandert zu den gefilterten
  Funden. `bestaetigt` ist nichts davon; es bleibt eine fremde Lesung.
- Die acht Vergleichsfälle sind in allen Läufen dieselben (kleinster SHA-1);
  der eine mit Mangel ist jedes Mal `bund/mschnausbv-2004/3`.

