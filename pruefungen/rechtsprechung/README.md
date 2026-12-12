# Wortlaut gegen Rechtsprechung (Versuch)

Besitz: Hauptsitzung. Stand 12.12.2026: ein Versuch an einem Gesetz, kein Teil der
Befunde und nicht auf der Website.

Der Linter prüft die Form. Dieses Verfahren fragt, wo der Wortlaut eines Gesetzes
nicht das wiedergibt, was Gerichte anwenden, oder wo Gerichte eine offene Stelle
füllen mussten. Die Wertung bleibt bei den Gerichten (Stufe L4 im Plan): Das
Verfahren vermisst, wo sie nötig war, und belegt jede Meldung mit wörtlichen Zitaten.

## Ablauf

1. `holen.py <gesetz> <Suchbegriffe>` lädt die Entscheidungen der Bundesgerichte aus
   dem Rechtsinformationsportal des Bundes (testphase.rechtsinformationen.bund.de)
   nach `daten/cache/rechtsprechung/` (außerhalb von Git).
2. `zuordnen.py <gesetz> <Abkürzung>` ordnet sie den Paragrafen zu (vermerkte Normen
   und Fundstellen im Text) und baut Lesepakete: Wortlaut, je Entscheidung Leitsatz
   und die Randnummern, auf die er zeigt oder die den Paragrafen nennen. Auswahl rein
   mechanisch. Ergebnis: `entscheidungen.tsv`, `kennzahlen.tsv`, `pakete/`.
3. Je Paket liest ein Modell nach `auftrag.md` und schreibt Meldungen als JSON nach
   `<gesetz>/<lauf>/`. Ohne Netz, nur Auftrag und Paket.
4. `pruefen.py <gesetz> <Abkürzung> <lauf>` prüft jedes Zitat zeichengenau: das
   Wortlautzitat am Gesetz, jedes Belegzitat am vollen Text der genannten Entscheidung.
5. Ein weiteres Modell führt die Meldungen zu Themen zusammen und ordnet die
   Entscheidungen nach Datum (`themen.json`). Erst das trennt geltende von
   aufgegebenen Linien.
6. Abgleich mit einer getrennt erstellten Liste bekannter Stellen (`vorab.md`),
   Ergebnis in `auszaehlung.md`.

Die Lesepakete (`pakete/p*.md`) liegen nicht in Git, sie entstehen aus Schritt 1 und 2.

## Ergebnis Bundesurlaubsgesetz

411 Entscheidungen, 177 Meldungen, 61 Themen. Alle 619 Zitate wörtlich bestätigt.
Von 20 vorab bekannten Stellen 19 gefunden, eine zur Hälfte. Fehler lagen in
Zusammenfassung und Einordnung, nicht in den Zitaten. Einzelheiten und Grenzen:
`burlg/auszaehlung.md`.

## Offen

- Kein Jurist hat die Themen gelesen, auch nicht die 42 jenseits der Vorab-Liste.
- Zweiter Lauf an einem Gesetz, dessen Rechtsprechung weniger bekannt ist.
- Leser einer anderen Modellfamilie.
- Vollständigkeit des Bestands gegen rechtsprechung-im-internet.de prüfen.
