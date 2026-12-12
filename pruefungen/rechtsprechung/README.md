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

## Schritt 8: Stand am Volltext (Lauf 2)

Die Sätze aus Schritt 5 halten dem Gegenlesen überwiegend nicht ohne Einschränkung
stand. Lauf 2 setzt deshalb beim Stand neu an: `akten.py` baut je Thema eine Akte
(jüngste Entscheidungen mit Gründen, Wendesignale, spätere Bezugnahmen, jüngere
Fundstellen derselben Gesetzesstelle), ein Leser schreibt nach `auftrag-stand.md` jeden
Satz mit eigenem Beleg, `standpruefen.py` prüft Zitat, Randnummer und Satzgrenze.
Am Bundesurlaubsgesetz: 74 Themen, 585 von 585 Belegen bestätigt, von 142 Befunden
an Lauf 1 sind 70 behoben, 40 teilweise, 23 offen, 9 entfallen
(`burlg/lauf-2/auszaehlung.md`). Die Akten selbst liegen nicht im Repo (Volltexte).

## Schritt 9: Fremdes Gegenlesen von Lauf 2

`gegenlesematerial.py` baut Gesetz, Bestandsliste, alle Volltexte und je Thema die
Fassung des Laufs; der Auftrag steht in `burlg/lauf-2/gegenlesen/auftrag.md`. GPT-6.3
Astra hat 36 von 74 Themen gelesen (dann war das Kontingent leer): 1 trägt, 29 tragen
mit Einschränkung, 6 nicht, 171 Befunde, 49 schwer
(`burlg/lauf-2/gegenlesen/auszaehlung.md`). Die alten Fehler sind seltener, der
fremde Leser findet neue: fehlende Grenzen im Stand, behauptete Lücken unter „Offen“,
Sätze, die weiter gehen als ihr Beleg. Die Belegprüfung sichert die Fundstelle, nicht
die Aussage.

## Offen

- Kein Jurist hat die Themen oder die Befunde der Gegenleser gelesen.
- Lauf 2 ist zur Hälfte fremd gegengelesen: 38 Themen (T01a bis T08, T33 bis T39,
  T47a bis T61b) stehen aus; die 171 Befunde sind nicht eingearbeitet.
- Zweiter Durchgang je Thema am Bestand („Was fehlt diesem Stand?“), mit den
  Entscheidungen derselben Gesetzesstelle aus Nachbarthemen.
- `lauf-1/themen.json` ist der Stand vor dem Gegenlesen und nicht berichtigt; der
  bessere Stand steht in `lauf-2/themen.json`.
- Wenden: jede Entscheidung des Bestands, die eine Aufgabe-Formel und die genaue
  Gesetzesstelle enthält, gehört in die Akte, auch wenn jüngere sie verdrängen.
- `offen` auf Aussagen über die Akte beschränken; vor der Abgabe gegen den Bestand
  prüfen, ob es jüngere Entscheidungen zur Stelle gibt.
- Themen eines Paragrafen nebeneinanderlegen (Widersprüche, doppelte Einordnung).
- Zweiter Lauf an einem Gesetz, dessen Rechtsprechung weniger bekannt ist.
- Urteile des Europäischen Gerichtshofs fehlen im Bestand.
- Vollständigkeit des Bestands gegen rechtsprechung-im-internet.de prüfen.
