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
Von 20 vorab bekannten Stellen keine verfehlt (erste Lesung 19 ganz, zweite 16 ganz).

Das Gegenlesen durch Gemini 4 Neon und GPT-6.2 Sol am Volltext ergab: 4 Themen
tragen, 47 tragen mit Einschränkung, 10 tragen nicht. Das Verfahren findet die
Stellen; der Satz zum geltenden Stand ist oft zu weit, veraltet oder stammt aus einem
anderen Gesetz. Einzelheiten und Grenzen: `burlg/auszaehlung.md`, Befunde der
Gegenleser in `burlg/gegenlesen/`.

## Schritt 7: Gegenlesen

Eine andere Modellfamilie bekommt Themen, Belege, Gesetzestext und die Volltexte der
genannten Entscheidungen, mit dem Auftrag, Fehler zu finden und jeden Befund mit
Zitat und Randnummer zu belegen (`burlg/gegenlesen/auftrag-themen.md`). Ihre Zitate
werden wie in Schritt 4 maschinell geprüft, schwere Befunde in Stichprobe nachgelesen.

## Offen

- Kein Jurist hat die Themen oder die Befunde der Gegenleser gelesen.
- Die Themen sind nach dem Gegenlesen nicht berichtigt; `themen.json` ist der Stand
  vor dem Gegenlesen.
- Verfahren nachschärfen: Zitate als ganze Sätze, Stand an der jüngsten Entscheidung
  im Volltext prüfen, Regeln aus anderen Gesetzen aussortieren.
- Zweiter Lauf an einem Gesetz, dessen Rechtsprechung weniger bekannt ist.
- Urteile des Europäischen Gerichtshofs fehlen im Bestand.
- Vollständigkeit des Bestands gegen rechtsprechung-im-internet.de prüfen.
