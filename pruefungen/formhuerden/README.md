# Formhürden (F01–F05)

Stufe L2. Hier wird gezählt, wo das Bundesrecht eine Form verlangt, die einer durchgehend digitalen Abwicklung im
Weg steht: Schriftform, persönliches Erscheinen, Beurkundung und Beglaubigung, Unterschrift, Vordruck. Das ist eine
Messgröße für das spätere Pflichteninventar und für Vorschläge zur Digitalisierung. **Kein Treffer ist ein Fehler.**

## Lauf

`python3 pruefungen/formhuerden/zaehlen.py` aus der Projektwurzel (gut eine Minute, nur Standardbibliothek).
Quelle: `daten/bund/*.json` von Strang A, nur Normen mit Status „geltend“, ohne Absätze mit „weggefallen“, ohne
Eingangsformel, Schlussformel und Inhaltsübersicht. Eingebaute Satznummern („2Der Antrag …“) werden entfernt, dann
wird in Sätze geteilt. Tests: `cd pruefungen/formhuerden && python3 -m unittest`.

## Dateien

| Datei | Inhalt | Art |
|---|---|---|
| `zaehlen.py` | Muster, Klassen, Lauf | Handarbeit |
| `lesungen.tsv` | Urteil je gelesener Stichprobe mit Grund und Runde | Handarbeit |
| `tests/test_zaehlen.py` | 40 typische Treffer und Fehltreffer | Handarbeit |
| `zaehlung.tsv` | je Gesetz: Wörter, Hürden, Hürden je 10.000 Wörter, Hürden je Code, Treffer je Code und Klasse | erzeugt |
| `../../befunde/F01.jsonl` … `F05.jsonl` | ein Treffer je Zeile, alle Klassen, Feld `klasse` | erzeugt |
| `../../befunde/stichproben/F01.tsv` … `F05.tsv` | je 50 Hürden mit Kontext und Urteil | erzeugt, Urteil aus `lesungen.tsv` |
| `../../befunde/stichproben/F02-runde1.tsv` … `F04-runde1.tsv` | erste Runde vor dem Nachschärfen | aufgehoben, Urteil nachgetragen |

Felder der Befunde wie `befunde/Q01.jsonl`, dazu `pruefstufe` „L2“, `herkunft` „ungeprueft“, `klasse`, `wort` und
`schluessel` (Norm, Absatz, Position, Code). `stufe` ist immer „kandidat“, `vorschlag` leer. In `notiz` steht der
Verdachtsgrund und, falls gelesen, das Urteil der Stichprobe.

## Was gezählt wird

Jeder Treffer bekommt genau eine Klasse. Hürde heißt: Die Klasse geht in die Summe, die Dichte und die Rangliste
ein. Die übrigen Klassen werden gezählt, aber nicht addiert.

| Code | Wörter | Hürde | gezählt, nicht addiert |
|---|---|---|---|
| F01 | schriftlich, schriftliche …, Schriftform | `nur_schriftlich`, `elektronisch_ausgeschlossen` | `schriftlich_oder_elektronisch`, `neben_muendlich`, `dokumentation`, `stimmabgabe` |
| F02 | persönliches Erscheinen, persönliche Anwesenheit, Vorsprache, persönlich + Verb des Erscheinens, persönliche Anhörung, zur Niederschrift, zu Protokoll | `erscheinen`, `anhoerung`, `niederschrift` | `mit_elektronischer_alternative`, `stimmabgabe`, `erwaehnt` |
| F03 | Beurkundung, notariell beurkundet, notarielle Form, Beglaubigung, (öffentlich/amtlich) beglaubigt, Urschrift, im Original, Originalbeleg …, Original mit Schriftstück im Satz, in doppelter/dreifacher Ausfertigung, in zwei Exemplaren | `beurkundung`, `beglaubigung`, `original`, `mehrfach` | `mit_elektronischer_alternative`, `original_oder_kopie`, `erwaehnt` |
| F04 | eigenhändig, handschriftlich, Namensunterschrift, Unterschrift, unterschreiben, unterzeichnen, Gegenzeichnung | `eigenhaendig`, `unterschrift` | `mit_elektronischer_alternative`, `formularfeld`, `erwaehnt` |
| F05 | amtlich vorgeschriebener Vordruck/Muster/Formblatt, Vordruck, Formblatt, Formular (auch in Zusammensetzungen) | `vordruck_amtlich`, `vordruck` | `vordruck_erwaehnt`, `vordruck_oder_elektronisch`, `datensatz_dfue` |

Jeder Code hat dazu `fehltreffer_verdacht` mit Grund. Für alle Codes: Wort in Anführungszeichen (`zitat`,
`aenderungsbefehl`), Kostenrecht (`kostenrecht`: GNotKG, GKG, FamGKG, JVEG, RVG und alle Kosten- und
Gebührenordnungen, 76 Gesetze, dazu Gebührensätze in Anlagen), Verordnungsermächtigung (`ermaechtigung`).

**Geöffnet** heißt: Derselbe Satz nennt einen elektronischen Weg (elektronisch, Textform, E-Mail, De-Mail,
Datenfernübertragung, Datensatz, online, digital, qualifizierte elektronische Signatur; bei F02 und F03 auch
Bild- und Tonübertragung, bei F04 auch Namenswiedergabe). **Ausgeschlossen** heißt: Dieser oder der nächste Satz
schließt die elektronische Form aus; „Dies gilt auch dann, wenn die Ersetzung … ausgeschlossen ist“ (§ 130e ZPO,
§ 46h ArbGG) öffnet dagegen den elektronischen Weg und zählt als geöffnet. **Erwähnt** heißt: Der Satz, bei Aufzählungen samt Einleitungssatz, ordnet
nichts an und erlaubt nichts (kein Modalverb, kein zu-Infinitiv, kein „bedarf“, „erforderlich“, „genügt“). Das sind
Bedingungen, Rechtsfolgen, Rechtsbehelfe gegen eine Anordnung, Begriffsbestimmungen. F05 trennt genauso: Ein
Vordruck ist Hürde, wenn der Satz seine Benutzung verlangt.

Weitere Verdachtsgründe je Code:

- **F01:** `pruefungsform` („schriftliche Prüfung“, „schriftlich zu bearbeiten“, Sätze mit dem Wortschatz der
  Prüfungsordnungen ohne den einer Eingabe), `verfahrensart` („im schriftlichen Verfahren“), `verneint` („bedarf
  nicht der Schriftform“), `tabelle`. „ohne schriftliche Zustimmung“ ist eine Anforderung und bleibt.
- **F02:** `gerichtsprotokoll` („zu Protokoll zu vermerken“), `hinweisinhalt`, `verneint`, `tabelle`.
- **F03:** `personenstand` („Beurkundung der Geburt“ ist ein Registereintrag), `befugnis` („ist befugt, … zu
  beglaubigen“), `ersetzt_oder_gleichgestellt` („statt einer beglaubigten Abschrift genügt“, „gilt als
  beglaubigte Abschrift“), `kein_schriftstueck` (Original eines Kunstwerks), `hinweisinhalt`, `verneint`,
  `tabelle`, Gebührenregeln außerhalb des Kostenrechts.
- **F04:** `vertragszitat` („das am … in Wien unterzeichnete Übereinkommen“), `unterdeckung` („drohende
  Unterzeichnung“ im EEG und KVBG ist eine unterzeichnete Ausschreibung), `befugnis`, `hinweisinhalt` (Inhalt
  eines Wahlausschreibens), `verneint`. `formularfeld`: „(Unterschrift)“, „| Unterschrift |“ und kurze Zeilen ohne
  Verb in Anlagen und Mustern.
- **F05:** `gliederungsschema` (Formblatt als Gliederung von Bilanz, Gewinn- und Verlustrechnung oder Meldebogen,
  RechKredV, RechVersV, BerVersV). `datensatz_dfue` ist das digitale Gegenstück („nach amtlich vorgeschriebenem
  Datensatz“, „Datenfernübertragung“, „elektronisches Formular“) und wird eigens gezählt.

### Abweichungen vom Auftrag und warum

- **Eigene Klassen statt Hürde:** `stimmabgabe` (Briefwahl gegen Urnenwahl ist eine Wahlart, keine Form einer
  Erklärung), `neben_muendlich` („mündlich oder schriftlich“ schreibt keine Form vor), `dokumentation` (schriftlich
  festzulegen, Arbeitsanweisungen: Unterlagen im eigenen Haus, keine Erklärung an jemanden), `formularfeld` (das Feld
  im Muster wiederholt die Pflicht der Norm), `vordruck_erwaehnt` und `erwaehnt` (siehe oben).
- **Kostenrecht ganz heraus:** Gebührentatbestände beschreiben Leistungen („beglaubigte Abschrift: 15 Euro“) und
  verlangen keine Form. Bekannter Verlust: § 4 KartKostV, „auf Antrag schriftlich zu bestätigen“.
- **Inhaltsübersichten heraus:** Sie wiederholen Überschriften.
- **„persönlich zu unterschreiben“** zählt bei F04, nicht als Erscheinen. „Stimme persönlich abgeben“ ist bei F02
  `stimmabgabe`.

## Ergebnis

Lauf vom 10.12.2026: 6.153 Gesetze, 18.025.156 Wörter, 24.069 Treffer, davon **9.291 Hürden in 1.378 Gesetzen**.

| Code | Treffer | Hürden | Gesetze mit Hürde | Hürden nach Klasse | übrige Klassen | Quote Stichprobe | Hürden × Quote |
|---|---|---|---|---|---|---|---|
| F01 | 13.247 | 4.547 | 1.095 | nur_schriftlich 4.528, elektronisch_ausgeschlossen 19 | schriftlich_oder_elektronisch 1.918, neben_muendlich 123, dokumentation 536, stimmabgabe 235, fehltreffer_verdacht 5.888 | 42/50 (84 %, 71–92 %) | 3.819 |
| F02 | 617 | 451 | 152 | erscheinen 95, anhoerung 60, niederschrift 296 | mit_elektronischer_alternative 32, stimmabgabe 21, erwaehnt 55, fehltreffer_verdacht 58 | 38/50 (76 %, 63–86 %) | 343 |
| F03 | 2.824 | 1.464 | 380 | beurkundung 260, beglaubigung 766, original 271, mehrfach 167 | mit_elektronischer_alternative 229, original_oder_kopie 60, erwaehnt 372, fehltreffer_verdacht 699 | 35/50 (70 %, 56–81 %) | 1.025 |
| F04 | 3.805 | 1.604 | 423 | eigenhaendig 145, unterschrift 1.459 | mit_elektronischer_alternative 264, formularfeld 728, erwaehnt 713, fehltreffer_verdacht 496 | 39/50 (78 %, 65–87 %) | 1.251 |
| F05 | 3.576 | 1.225 | 290 | vordruck_amtlich 358, vordruck 867 | vordruck_erwaehnt 1.102, vordruck_oder_elektronisch 269, datensatz_dfue 513, fehltreffer_verdacht 467 | 44/50 (88 %, 76–94 %) | 1.078 |

Quote: echte Hürden unter 50 zufällig gezogenen Hürden, in Klammern das Wilson-Intervall (95 %). „Hürden × Quote“
ist eine grobe Schätzung der echten Hürden, zusammen etwa 7.500 (Spanne der Intervalle 6.300 bis 8.300).

Häufigste Verdachtsgründe: F01 pruefungsform 5.457 (vier von zehn „schriftlich“ stehen in Prüfungsordnungen),
F03 kostenrecht 194, personenstand 174, befugnis 102, F04 vertragszitat 267, verneint 106, F05 gliederungsschema 419.

Auf eine Vordruckhürde (1.225) kommen 0,4 digitale Gegenstücke (513 Stellen mit amtlichem Datensatz oder
Datenfernübertragung).

### Die zehn Gesetze mit den meisten echten Hürden

Geschätzt als Hürden je Code mal Quote des Codes, absteigend. Dichte: Hürden je 10.000 Wörter.

| Gesetz | Wörter | Hürden | geschätzt echt | Dichte | F01 | F02 | F03 | F04 | F05 |
|---|---|---|---|---|---|---|---|---|---|
| SokaSiG 2 | 202.528 | 221 | 185 | 10,9 | 107 | 0 | 13 | 29 | 72 |
| SokaSiG | 180.515 | 215 | 181 | 11,9 | 79 | 0 | 0 | 50 | 86 |
| ZPO | 92.670 | 185 | 145 | 20,0 | 60 | 36 | 39 | 38 | 12 |
| BGB | 194.964 | 182 | 138 | 9,3 | 55 | 13 | 84 | 29 | 1 |
| EnergieStV | 39.948 | 138 | 117 | 34,5 | 50 | 0 | 13 | 0 | 75 |
| FamFG | 46.530 | 112 | 86 | 24,1 | 18 | 65 | 21 | 4 | 4 |
| EuWO 1988 | 42.972 | 101 | 81 | 23,5 | 27 | 4 | 3 | 54 | 13 |
| BeurkG | 8.357 | 105 | 77 | 125,6 | 6 | 0 | 69 | 30 | 0 |
| BWO 1985 | 28.709 | 84 | 68 | 29,3 | 26 | 5 | 1 | 46 | 6 |
| StPO | 81.548 | 78 | 63 | 9,6 | 51 | 16 | 3 | 7 | 1 |

Die beiden Sozialkassenverfahrenssicherungsgesetze stehen oben, weil sie die Tarifverträge des Baugewerbes als
Anlagen enthalten: Monatsmeldungen auf Vordrucken der Kasse, mit Unterschrift und Firmenstempel. Die
Verbrauchsteuerverordnungen des Zolls (EnergieStV, AlkStV, KaffeeStV, SchaumwZwStV, BierStV, TabStV) gehören zu
den dichtesten: amtlich vorgeschriebener Vordruck, oft in doppelter Ausfertigung.
Ab 5.000 Wörtern ist das BeurkG mit 125,6 Hürden je 10.000 Wörtern am dichtesten, danach KaffeeStV 2010 (59,0),
NotAktVV (55,1) und WG (53,8). Die vollständige Liste steht in `zaehlung.tsv`.

## Wie genau

Je Code 50 Treffer aus den Hürdenklassen, gezogen mit `random.Random(20261210).sample` aus dem nach Schlüssel
sortierten Pool; bei F01 nur aus `nur_schriftlich`. Gelesen hat Claude Opus 5.5, eine Lesung, keine Gegenlesung.

Kriterium: Echt ist ein Treffer, wenn der Satz die Form für eine Erklärung, einen Antrag, einen Bescheid oder ein
Schriftstück anordnet oder als einen von wenigen zugelassenen Wegen festlegt („schriftlich oder zu Protokoll“).
Formen auf Seiten von Behörden und Gerichten (Bescheid, Urteil, Ausfertigung) zählen mit. Ein Fehltreffer ist eine
Beschreibung, der Inhalt eines Hinweises, eine Prüfungsform, eine Zuständigkeit, eine Erleichterung oder
Gleichstellung, eine Bedingung oder Rechtsfolge, deren Anordnung in einem anderen Satz steht, oder ein anderes Wort
(„persönlich haftend“, „unterdeckte Ausschreibung“). Unklar sind Grenzfälle, etwa „Die Schriftform gilt auch durch
Telefax als gewahrt“.

Runde 1 lag bei F02 34/50 (68 %), F03 26/50 (52 %) und F04 28/50 (56 %). Danach kamen hinzu: die Klasse `erwaehnt`,
die Gründe `befugnis`, `hinweisinhalt`, `ersetzt_oder_gleichgestellt`, `gerichtsprotokoll`, `unterdeckung`, die
Klassen `stimmabgabe` (F02) und `original_oder_kopie`, Verneinung für F02 und F03, Bild- und Tonübertragung als
geöffneter Weg, längere Vertragszitate und Formularfelder in Klammern und Tabellen. Auf die Runde 1 angewandt,
sortieren die neuen Regeln 45 von 58 Fehltreffern aus und verlieren 5 von 88 echten Treffern (sechs Prozent), etwa
„Der Antragsteller unterzeichnet eine Verpflichtungserklärung“ (§ 3 Abs. 5 GPV), weil ein Indikativ keine Anordnung
erkennen lässt. Runde 2 ist eine neue Ziehung. F01 und F05 lagen über 70 % und wurden nicht neu gezogen; ihre Pools
sind seit Runde 1 unverändert.

Verbleibende Fehltreffer der Runde 2, die sich wiederholen: Zuständigkeiten ohne „befugt“ („übertragen“, „können
von den Standesbeamten beglaubigt werden“), Gegenstände eines Vermerks („auf der beglaubigten Abschrift ist zu
vermerken“), gespeicherte Unterschriften als Datum (§ 27a PaßG, § 61a AufenthV), Faksimileklauseln in eigenen
Sätzen, Folgeregeln mit Modalverb („so kann das Gericht seine Vorführung anordnen“).

## Grenzen

- **„schriftlich“ ist nicht immer Papier.** § 3a VwVfG, § 126 Abs. 3 und § 126a BGB, § 36a SGB I und § 87a AO
  erlauben, eine gesetzliche Schriftform elektronisch zu ersetzen, für Gerichte § 130a ZPO und die Parallelnormen.
  Die Lesung beurteilt nur, ob der Text die Form anordnet, nicht, ob sie ersetzbar ist. Wo der Text die Ersetzung
  ausdrücklich ausschließt, steht `elektronisch_ausgeschlossen` (19 Stellen, darunter § 623 BGB, §§ 761, 766, 780,
  781 BGB, §§ 224a, 244, 309 AO, § 22 BBiG, § 22 PflBG, §§ 28, 65, 82 SeeArbG, §§ 6, 8 WBVG, § 17 AtG, § 17 IntV).
- Auch „Formular“ ist nicht immer Papier. 239 der 1.225 Vordruckhürden stehen in 39 Gesetzen, die in einer anderen
  Norm einen elektronischen Weg vorschreiben, etwa AnzV, ZAGAnzV und WpI-AnzV („ist für Anzeigen und Unterlagen ein
  elektronischer Einreichungsweg zu nutzen“), FinaV, GroMiKV, EStG, NachwV, MarkenV, SGB V. Gezählt wird der Satz;
  der Gesetzesvergleich ist nur ein grober Hinweis und nicht gelesen.
- Gezählt werden Wörter in Sätzen, kein Verständnis. Ein elektronischer Weg im Nachbarsatz oder in einer anderen
  Norm öffnet die Hürde nicht. Eine Anordnung im Indikativ („Der Antragsteller unterzeichnet …“) wird als `erwaehnt`
  verloren.
- Aufzählungsglieder werden mit ihrem Einleitungssatz gelesen, bei F01 aber nicht: Dort bleibt „2. die schriftliche
  Abschlussarbeit“ ohne den Prüfungssatz davor eine Hürde (§ 12 GFABPrV).
- Bei F01 sind Hinweistexte in Wahlordnungen („dass Wahlvorschläge schriftlich eingereicht werden können“) nicht
  ausgeschlossen; in der Stichprobe 3 von 50.
- Nicht gezählt sind die vollstreckbare Ausfertigung, die Zustellung von Schriftstücken, Siegel und Stempel.
- Die Stichproben sind klein; die Intervalle in der Tabelle zeigen, wie weit die Quoten streuen.
- Landesrecht ist nicht gezählt.
- Satzgrenzen: Die Abkürzungsliste ist aus `pruefungen/groessen/groessen.py` übernommen, hier mit Wortgrenze davor.
  Ohne sie endet „sind.“ nie einen Satz, weil „d.“ als Abkürzung gilt.
