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
