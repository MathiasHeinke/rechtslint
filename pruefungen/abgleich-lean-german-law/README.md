# Abgleich mit lean-german-law

Hier liegen unsere Verweisbefunde neben den Fehlerlisten des Nachbarprojekts
[lean-german-law](https://github.com/0hEve/lean-german-law) von Kevin Gruetters
(MIT-Lizenz, Stand Commit `0bdc8a4`). Beide Projekte lesen denselben Korpus
von gesetze-im-internet.de mit 6.153 Vorschriften. Die Listen dort stammen aus
einem eigenen Zitatparser, und der Lean-Kern hat sie bewiesen. Für uns sind
sie eine zweite, unabhängige Lesung.

Kopiert ist aus dem Nachbarprojekt nichts. Diese Dateien leiten sich aus
seinen Listen ab: Jede Zeile dort bekommt unsere Kennung, dazu unser Ergebnis
und, wo wir abweichen, den Grund.

## Dateien

| Datei | Inhalt |
| --- | --- |
| `zuordnung.tsv` | jede ihrer Zeilen mit unserer Quell- und Zielkennung; ihr Urteil, wo ihre eigenen Stichproben (`verify2`, `verify3`) die Zeile gelesen haben |
| `repealed-target.tsv` | Ziel weggefallen, bei uns V01 |
| `unit-missing.tsv` | Zielnorm gibt es nicht, bei uns V02 auf Ebene `norm` |
| `path-missing.tsv` | Zielabsatz gibt es nicht, bei uns V02 auf Ebene `absatz`; Nummern und Buchstaben prüfen wir nicht |
| `duplicate-designation.tsv` | Bezeichnung doppelt, bei uns T03 |
| `zusammenfassung.json` | Zählung je Klasse und Grund |

Jede Zeile trägt `seite` (`gemeinsam`, `nur_sie`, `nur_wir`) und bei
Abweichung einen `grund`. Gezählt wird nach dem Schlüssel aus Quellnorm,
Zielnorm und Zielabsatz. Ihre Zeilen sind feiner, eine Zeile je Zitatstelle.

Gemeinsame Funde tragen in `befunde/*.jsonl` das Feld
`zweitfund: "lean-german-law"`. Der Befehl `python3 -m rechtslint bauen`
erzeugt Zuordnung und Abgleich neu, wenn das Nachbarprojekt unter
`nachbar/lean-german-law/` liegt. Fehlt es dort, liest `bauen` die
`zuordnung.tsv` aus diesem Ordner.

## Gründe

Für „nur sie“:

- `unser-filter: …`: Unser Filter sortiert den Fall aus, etwa als
  erledigtes Gesetz, Berlin-Klausel, Übergangsvorschrift oder
  Fassungsangabe. Das Nachbarprojekt führt solche Fälle als
  `stale-historical` und zählt sie als echt. Wir zählen sie nicht als
  Fehler, weil der Verweis absichtlich auf altes Recht zeigt.
- `nummer-oder-buchstabe`: Es fehlt eine Nummer oder ein Buchstabe. Das
  prüfen wir nicht.
- `absatz-1-einer-norm-ohne-zaehlung`: „Absatz 1“ einer Norm, die keine
  Absatzzählung hat. Nach ihren eigenen Lesregeln (`absatzOmitted`) ist
  das kein Fehler.
- `absatz-steht-im-zieltext`: Der Absatz steht im amtlichen Text, hier
  irrt ihr Parser.
- `lueckenhafter-bestand`: Im Zielgesetz fehlen viele Nummern, weil sie
  nicht abgedruckt sind (AktG §§ 339 bis 393). Solche Verweise führen wir
  bewusst als nicht prüfbar.
- `andere-klasse-bei-uns`: Meist V05, die Neufassung gleichen Namens.
- `unser-parser: …` und `unser-parser-sieht-verweis-nicht`: Hier weicht
  unsere Verweiserkennung ab. Dazu gehört auch, dass wir Anlagen als Ziel
  nicht prüfen.

Für „nur wir“:

- `andere-klasse-bei-ihnen`: Sie führen den Fall in einer anderen Liste.
- `datierte-fassung-im-zitat`: Liegt bei ihnen außerhalb des
  Prüfbereichs.
- `blosser-absatzverweis`: Ein relativer Verweis wie „Absatz 3“.
- `nicht-in-ihren-listen`: In keiner ihrer Listen. Diese Fälle sind für
  eine Lesung offen.

## Drei weitere Klassen: V06, T04, T05

Diese drei Klassen haben wir zuerst aus unseren eigenen Daten gebaut
(`rechtslint/struktur.py`). Erst danach haben wir sie mit den Listen des
Nachbarprojekts verglichen. Alle Befunde haben die Stufe `kandidat`.

| Datei | Klasse | ihre Listen |
| --- | --- | --- |
| `V06.tsv` | Die Eingangsformel nennt eine Ermächtigungsgrundlage, die heute weggefallen ist oder fehlt | `enabling-lean.csv`, nur Zeilen mit `lean` ungleich `ok` |
| `T04.tsv` | Inhaltsübersicht und Gesetz passen nicht zusammen | `structure-toc-*.csv` |
| `T05.tsv` | Ein Vermerk nennt einen Änderungsbefehl, der nicht ausführbar war, oder eine Konsolidierung, die noch nicht abgeschlossen ist | `structure-amendment-not-executable.csv`, `structure-consolidation-incomplete.csv` |
| `neue-klassen.json` | Zählung je Seite und Grund | |

Die Schlüssel des Abgleichs:

- V06: Verordnung und Zielnorm.
- T04: Gesetz und Norm.
- T05: Gesetz und Wortlaut des Vermerks.

Ein V06-Befund ist ein loses Ende, keine Unwirksamkeit. Eine Verordnung
bleibt gültig, wenn ihre Grundlage später entfällt.

Die Gründe für „nur sie“:

- V06, `unser-parser-sieht-verweis-nicht`: Unsere Verweiserkennung löst
  diese Nennung in der Eingangsformel nicht auf.
- V06, `unser-parser: ok`: Bei uns gibt es das Ziel, meist mit Absatz.
  Bei ihnen fehlt der Absatz (`pathMissing`).
- T04, `nicht-abgedruckt`: Der Artikel ist im Text nicht abgedruckt, etwa
  der Artikel eines Änderungsgesetzes. Das werten wir nicht als
  Widerspruch.
- T04, `weggefallene norm, ohne eintrag`: Eine weggefallene Norm fehlt in
  der Übersicht. Das ist bei uns kein Befund.
- T04, `wir vergleichen keine praefixe`: Der eine Titel ist der Anfang des
  anderen. Diesen Fall werten wir nicht.
- T05, `vermerk-an-der-norm`: Der Vermerk steht an einer einzelnen Norm.
  Wir lesen bisher nur die Vermerke im Kopf eines Gesetzes.

Zwei Einschränkungen gelten für T04:

- Eine Übersicht werten wir nur aus, wenn mindestens die Hälfte ihrer
  Einträge eine Norm im Text trifft.
- Steht in einer Zeile auch eine Gliederungsangabe, vergleichen wir den
  Titel nicht.
