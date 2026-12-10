# Fallstudie Bauvorhaben: Mehrfamilienhaus und Windenergieanlage in Sachsen-Anhalt

Stand 10.12.2026, Bundesrecht nach gesetze-im-internet.de (Abzug vom 09.12.2026), Verweise aus Strang A.
Landesrecht ist nur benannt; die Texte holt Strang D. Kein Rechtsrat.

**Dateien.** `schritte.json` (Handarbeit: Schritte, Fristen mit wörtlichem Beleg, Mehrfachprüfungen),
`daten.json` (erzeugt: Gesetze, Kanten, Fragen, Andockstellen, Zitatprüfung), `abhaengigkeit.mmd` (Gesetze und
Verweise), `verfahren.mmd` (Ablauf beider Vorhaben), `frage-mehrfamilienhaus.mmd`, `frage-windenergieanlage.mmd`
(Stufenbild der Verweise), `auslegung.json` und `auslegung.mmd` (erzeugt: offene Begriffe je Schritt, Abschnitt 6). Alle 88 wörtlichen Zitate in `schritte.json` sind gegen den Normtext geprüft
(`daten.json` → `zitatpruefung`).

Kennzeichnung: **Befund** steht so im Normtext. **Lesart** geht über den Normtext hinaus (Einordnung, typischer
Ablauf) und ist als solche markiert, in `schritte.json` mit `"lesart": true`.

## 1. Wie dicht das Bundesrecht hier verwoben ist

Dreizehn Bundesgesetze und -verordnungen bilden den Kern: BauGB, BauNVO, BImSchG, 4. und 9. BImSchV, UVPG,
BNatSchG, WHG, GEG, VwVfG, ROG, EEG, WindBG. Befunde (`daten.json`):

- Untereinander bilden sie 67 gerichtete Verweisbeziehungen (`kanten_gesetze`). 24 der 78 möglichen Paare verweisen in
  beide Richtungen, BauGB etwa mit BauNVO, BImSchG, BNatSchG, EEG, ROG, UVPG, WHG und WindBG. Am dichtesten:
  9. BImSchV → BImSchG (29 Normverweise), BauGB → BNatSchG (22), BauGB → WHG (14), BNatSchG → BauGB (14),
  EEG → BNatSchG (14), UVPG → BauGB und UVPG → BNatSchG (je 13).
- Nach außen zeigen sie auf 98 weitere Bundesgesetze (`verweise_ins_uebrige_bundesrecht`).
- **Mehrfamilienhaus.** Von fünf Ausgangsnormen (§§ 30, 34, 36 BauGB, § 4 BauNVO, § 10 GEG) führen Verweise
  direkt auf 23 Normen, über drei Schritte auf 172 Normen in 20 Gesetzen.
- **Windenergieanlage.** Von sieben Ausgangsnormen (§§ 4, 6, 10 BImSchG, § 35 BauGB, § 7 UVPG, § 45b BNatSchG,
  § 6 WindBG) führen Verweise direkt auf 32 Normen, über drei Schritte auf 243 Normen in 33 Gesetzen.
- Wer jedem Verweis bis zum Ende folgt, kommt in beiden Fällen nach 28 Schritten auf rund 17.500 Normen in 773
  Gesetzen, weil der Weg in die Riesenkomponente des Bundesrechts führt (`befunde/K01.md`). Diese Zahl beschreibt
  das Netz, nicht den Prüfaufwand.

## 2. Wo Landesrecht und Satzungen andocken

Bundesnormen, die Land, Landesrecht, Satzung oder Gemeinde nennen (`andockstellen`, Zählung je Gesetz):
BauGB 187, BNatSchG 40, WHG 36, GEG 20, UVPG 13, EEG 12, BauNVO 11, BImSchG 11, ROG 10, VwVfG 6, 9. BImSchV 3,
WindBG 3. Das BauGB ist im Kern ein Rahmen für die Gemeinde.

Im Ablauf docken an (Strang D bestätigt Namen und Paragrafen):

- Bauordnung Sachsen-Anhalt: Verfahrensart, Bauantrag, Bauvorlagen, Abstandsflächen, Stellplätze, Fristen und eine
  etwaige Genehmigungsfiktion (Schritt M5; § 42a VwVfG gilt nur, wenn eine Rechtsvorschrift die Fiktion anordnet).
- GEG: Die Erfüllungserklärung geht an die „nach Landesrecht zuständige Behörde“, und das Landesrecht bestimmt Zeitpunkt
  und Aussteller (§ 92 Abs. 1 GEG).
- Zuständigkeiten: Immissionsschutz-, Naturschutz-, Wasser- und Bauaufsichtsbehörden bestimmt das Land.
- Raumordnung: Landesentwicklungsplan und Regionalpläne; landesrechtliche Umsetzung der Flächenbeitragswerte (§ 3 WindBG).
- Satzungen der Gemeinde: Bebauungsplan (§ 10 Abs. 1 BauGB: „als Satzung“), Veränderungssperre (§ 14), örtliche
  Bauvorschriften und Stellplatzsatzung nach Landesrecht, Abwassersatzung (Lesart).

## 3. Die Schritte (Kurzfassung von `schritte.json`)

**Mehrfamilienhaus.** M1 planungsrechtliche Lage (§§ 29 bis 35 BauGB) → ggf. M2 Bebauungsplan aufstellen
(Veröffentlichung „für die Dauer eines Monats, mindestens jedoch für die Dauer von 30 Tagen“, § 3 Abs. 2;
Behörden „innerhalb eines Monats“, § 4 Abs. 2) → ggf. M3 Sicherung (Zurückstellung bis zwölf Monate, § 15;
Veränderungssperre zwei Jahre plus zweimal ein Jahr, § 17) → M4 Art und Maß (§ 4 BauNVO, § 31 BauGB, befristete
Sonderregel § 246e bis 31.12.2030) → M5 Bauantrag nach Landesrecht → nebeneinander M6 Einvernehmen der Gemeinde
(gilt nach zwei Monaten als erteilt, § 36 Abs. 2) und M7 Naturschutz (Eingriffsregelung entfällt nach § 18 Abs. 2
BNatSchG, Artenschutz § 44 bleibt) → M8 Energiestandard (§§ 10, 80, 92 GEG) und M9 Niederschlagswasser (§ 55 Abs. 2 WHG).

**Windenergieanlage.** W1 Flächenausweisung (Flächenbeitragswerte bis 31.12.2027 und 31.12.2032, § 3 WindBG) →
ggf. W2 Raumverträglichkeitsprüfung (Einleitung binnen vier Wochen, Vollständigkeit binnen eines Monats, Abschluss
binnen sechs Monaten, beschleunigt drei, §§ 15, 16 ROG) → W3 Genehmigung nach § 4 BImSchG, 4. BImSchV Anhang 1
Nr. 1.6: „Windenergieanlagen mit einer Gesamthöhe von mehr als 50 Metern“, Verfahrensart V → W4 UVP-Pflicht (ab drei
Anlagen Vorprüfung, Feststellung binnen sechs Wochen, § 7 Abs. 6 UVPG; im Windenergiegebiet entfällt sie, § 6 WindBG)
→ W5 Antrag und Vollständigkeitsprüfung (ein Monat plus zwei Wochen, § 7 Abs. 1 der 9. BImSchV) → nebeneinander
W6 Fachbehörden (ein Monat, § 10 Abs. 5 BImSchG; Einvernehmen der Gemeinde auch hier, § 36 Abs. 1 Satz 2 BauGB) und
W7 wasserrechtliche Erlaubnis außerhalb der Konzentrationswirkung (§ 13 BImSchG) → W8 Entscheidung (sieben Monate,
vereinfacht drei, einmal plus drei Monate, § 10 Abs. 6a BImSchG).

Die Fristen stehen im Gesetz. Wie lange Verfahren tatsächlich dauern, steht nicht in diesen Daten. Dauern nennen wir
erst mit Quelle.

## 4. Nacheinander statt nebeneinander (Befunde mit Zitat, `schritte.json` → `nacheinander`)

- **Erst Fläche, dann Vorhaben.** Die Erleichterungen des § 6 WindBG und die Sonderregeln des § 249 BauGB setzen
  ausgewiesene Windenergiegebiete und festgestellte Flächenbeitragswerte voraus. Die Genehmigung hängt damit am
  Abschluss der Planung (Lesart der Kopplung).
- **Zurückstellung.** Die Baugenehmigungsbehörde kann Außenbereichsvorhaben bis zu einem Jahr zurückstellen und
  „um höchstens ein weiteres Jahr aussetzen“ (§ 15 Abs. 3 BauGB), solange die Gemeinde ihren Flächennutzungsplan ändert.
- **Raumverträglichkeit vor Zulassung.** Ihr Ergebnis kann „nur im Rahmen des Rechtsbehelfsverfahrens gegen die
  nachfolgende Zulassungsentscheidung überprüft werden“ (§ 15 Abs. 6 ROG).
- **Wasserrecht neben der Konzentration.** Die BImSchG-Genehmigung schließt „wasserrechtlichen Erlaubnissen und
  Bewilligungen nach § 8 in Verbindung mit § 10 des Wasserhaushaltsgesetzes“ ausdrücklich aus (§ 13 BImSchG).

## 5. Dieselbe Frage mehrfach (`schritte.json` → `mehrfachpruefungen`)

| Frage | Stellen | Befund oder Lesart |
|---|---|---|
| Umweltauswirkungen | § 15 Abs. 1 und 5 ROG | Befund: überschlägig in der Raumverträglichkeitsprüfung, „jedoch bleibt die Prüfung der Umweltauswirkungen im Rahmen der Umweltverträglichkeitsprüfung“ im Zulassungsverfahren |
| Umweltprüfung Plan und Vorhaben | § 2 Abs. 4 BauGB, § 50 Abs. 1 UVPG, § 6 WindBG | Befund: doppelt angelegt; das Bundesrecht entdoppelt nur für zwei Paare (Bebauungsplan → Vorprüfung entfällt; Windenergiegebiet → UVP entfällt) |
| Artenschutz | § 6 WindBG, § 45b BNatSchG | Lesart: wandert von der Genehmigung in die Planung, bleibt aber als Anordnung von Minderungsmaßnahmen in der Genehmigung |
| Wille der Gemeinde | § 2 Abs. 1, § 36 Abs. 1 BauGB | Lesart: einmal im Plan, dann erneut als Einvernehmen im Einzelverfahren |
| Vollständigkeit der Unterlagen | § 15 Abs. 2 ROG, § 7 Abs. 1 9. BImSchV | Lesart: zwei Vollständigkeitsprüfungen bei zwei Behörden, je ein Monat |

Kein Widerspruch zwischen Normtexten ist hier behauptet. Alle Stellen sind Kandidaten für juristisches Gegenlesen.

## 6. Wo sich offene Begriffe stapeln (Auslegungskarte, `auslegung.json`)

Messgröße, kein Fehler. Gezählt sind je Schritt die Kernbegriffe O01 (öffentliche Belange, angemessen, erheblich …)
und das enge Ermessen O02 (Ermessen, in der Regel, soll, kann mit einer Stelle im Satz) in den Normen, die
`schritte.json` nennt. Methode und Trefferquoten stehen in `pruefungen/auslegung/README.md`. Gelesen ergab sich:
O01 kern 23 von 25 echte Treffer, soll 10 von 15, kann mit Stelle 9 von 12. Die Rohzahlen enthalten also Fehltreffer.

| Schritt | O01 kern | O02 eng | Wörter |
|---|---|---|---|
| M1 planungsrechtliche Lage | 9 | 10 | 2.374 |
| M2 Bebauungsplan aufstellen | 13 | 13 | 1.473 |
| M3 Planung sichern | 2 | 6 | 607 |
| M4 Art und Maß | 6 | 3 | 473 |
| M5 Bauantrag | 0 | 0 | 41 |
| M6 Einvernehmen | 1 | 3 | 207 |
| M7 Naturschutz | 2 | 2 | 1.012 |
| M8 Energiestandard | 4 | 1 | 929 |
| M9 Wasser | 2 | 1 | 90 |
| W1 Flächen ausweisen | 5 | 7 | 2.114 |
| W2 Raumverträglichkeit | 6 | 14 | 1.208 |
| W3 Genehmigungsbedürftigkeit | 8 | 3 | 7.614 |
| W4 UVP-Pflicht | 10 | 5 | 7.950 |
| W5 Antrag, Vollständigkeit | 6 | 15 | 2.046 |
| W6 Fachbehörden, Gemeinde | 14 | 31 | 4.279 |
| W7 Wasserrecht | 2 | 0 | 275 |
| W8 Entscheidung | 12 | 20 | 3.693 |

Befunde:

- **Mehrfamilienhaus.** Am dichtesten ist die Kette M1 → M2 → M3 (Lage, Bebauungsplan, Sicherung): 24 Kernbegriffe
  und 29 Ermessensstellen in 13 Normen, also 5,4 und 6,5 je 1.000 Wörter. Der Schnitt des Bundesrechts ohne Anlagen
  liegt bei 2,3 und 3,5. Die Kette ist damit gut doppelt so dicht bei offenen Begriffen und knapp doppelt so dicht
  beim Ermessen. Am häufigsten kommen soll (14), kann (14) und öffentliche Belange (12) vor. Der Weg über den
  vorhandenen Plan (M1 → M4 → M5 → …) liegt mit 4,4 bis 5,8 Kernbegriffen je 1.000 Wörter ebenfalls über dem Schnitt.
- **Bauantrag (M5) zählt null.** Das liegt nicht an Klarheit, sondern daran, dass Verfahren, Fristen und Prüfumfang in
  der Bauordnung des Landes stehen, die hier nicht gezählt ist. Die Bundeszählung endet dort, wo das Land übernimmt.
- **Windenergieanlage.** Die meisten offenen Stellen hat W6, die Beteiligung von Fachbehörden und Gemeinde (14 und 31).
  Danach kommen W8, die Entscheidung (12 und 20), und W2, die Raumverträglichkeit (6 und 14). Die längste Kette W1 → W3
  → W4 → W5 → W6 → W8 hat 49 Kernbegriffe und 55 Ermessensstellen in 23 Normen. Ohne Anlagen sind das 4,5 und 5,2 je
  1.000 Wörter. Mit Anlagen liegt die Kette beim Schnitt, weil die Anlagenlisten der 4. BImSchV und des UVPG lang
  und fast ohne Wertung sind. Am häufigsten kommen kann (28), soll (22), erheblich (18) und angemessen (11) vor.

**Hypothese, unbelegt.** Verfahren hängen dort, wo sich offene Begriffe hintereinander stapeln: bei der Planung (M2,
W1, W2) und bei Beteiligung und Entscheidung (W6, W8). Die Zählung zeigt nur, wo die Stapel liegen, nicht, dass dort
Zeit verloren geht. Belegen ließe sich die Vermutung erst mit einer Quelle zu Verfahrensdauern je Schritt
(Landesstatistik, Studien zu Genehmigungsverfahren). Eine solche Quelle liegt diesem Projekt nicht vor.

Grenzen: Gezählt werden ganze Normen. Aus § 35 BauGB zählen also alle Absätze, auch wenn ein Schritt nur einen
braucht. Eine Norm zählt auf einer Kette nur einmal. Landesrecht, Verwaltungsvorschriften und technische Regeln
(TA Lärm, Abstandserlasse) sind nicht gezählt, obwohl sie viele dieser Begriffe erst ausfüllen.

## 7. Was die Daten nicht hergeben

- Dauer, Kosten oder Zahl der Verfahren in Sachsen-Anhalt. Dafür braucht es Statistiken des Landes oder Studien mit Quelle.
- Landesrecht: Verfahrensarten, Fristen und Fiktionen der BauO LSA sind hier nur benannt.
- Verwaltungsvorschriften (TA Lärm, Abstandserlasse), Normen und technische Regeln, auf die Genehmigungen tatsächlich
  gestützt werden. Sie stehen nicht im Korpus.
- Ob in der Praxis parallel gearbeitet wird. Das Gesetz erlaubt bei W6 und W7 Parallelität; ob sie genutzt wird,
  zeigt der Normtext nicht.
