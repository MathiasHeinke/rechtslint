# Auslegungskarte (O01, O02)

Stufe L4. Hier wird gemessen, wo das Bundesrecht nicht rechnet, sondern an eine Wertung delegiert: an unbestimmte
Rechtsbegriffe (O01) und an Ermessen (O02). Beides ist gewollt und oft richtig. **Kein Treffer ist ein Fehler.**
Die Karte zeigt, wo und wie dicht das passiert.

## Lauf

`python3 pruefungen/graph/bauen.py` erzeugt alles mit, nur die Auslegungskarte: `python3 pruefungen/auslegung/zaehlen.py`
(gut zwei Minuten, nur Standardbibliothek). Quelle: `daten/bund/*.json` von Strang A, nur geltende Normen, Text aus
`absaetze`.

## Dateien

| Datei | Inhalt | Art |
|---|---|---|
| `begriffe.tsv` | Begriffe, Muster, Klasse, Begründung je Begriff | Handarbeit |
| `lesungen.tsv` | Urteil je gelesener Stichprobe mit Grund | Handarbeit |
| `kennzahlen-normen.tsv` | je Norm: Wörter, Treffer je Klasse und je Begriff, Dichte je 1.000 Wörter | erzeugt |
| `kennzahlen-gesetze.tsv` | je Gesetz dasselbe, dazu Zahl der Normen mit Treffern | erzeugt |
| `begriffe-zaehlung.tsv` | je Begriff: Treffer, Normen, Gesetze | erzeugt |
| `ranglisten/` | dichteste und dünnste Gesetze ab 5.000 Wörtern | erzeugt |
| `stichproben/O01.tsv`, `O02.tsv` | je 50 Fundstellen mit Kontext und Urteil | erzeugt, Urteil aus `lesungen.tsv` |
| `verteilung.json` | Summen, Verteilung, Quoten, Hochrechnung, Ketten der Fallstudie Bau | erzeugt |
| `../../befunde/O01.jsonl`, `O02.jsonl`, `.md` | Normen über dem 99. Perzentil | erzeugt |
| `../../fallstudien/bauvorhaben/auslegung.json`, `auslegung.mmd` | offene Stellen je Verfahrensschritt | erzeugt |

## Was gezählt wird

**O01, Klasse kern:** klassische Wertungsbegriffe, darunter angemessen, unverzüglich, wichtiger Grund, zumutbar,
öffentliches Interesse, öffentliche Belange, Treu und Glauben, gute Sitten, Billigkeit, Wohl der Allgemeinheit, Stand
der Technik, Zuverlässigkeit, berechtigtes Interesse, Härte, verhältnismäßig, öffentliche Sicherheit und Ordnung,
erheblich, ordnungsgemäß, rechtzeitig, grob fahrlässig, sachgerecht. **Klasse weit:** erforderlich, notwendig,
wesentlich, geeignet, ausreichend, zweckmäßig, vertretbar, im Einzelfall. Diese Wörter verlangen oft, aber nicht
immer eine Wertung.

**O02:** „Ermessen“ und „in der Regel“ (kern), „soll/sollen“, „kann/können“. Für „kann“ zählt eine Teilmenge
*kann-stelle* gesondert: Im selben Satz steht eine Stelle (Behörde, Amt, Gericht, Ministerium, Kasse, Kammer …)
und kein „nicht“ direkt danach. *O02 eng* ist kern + soll + kann-stelle.

Muster beginnen und enden an Wortgrenzen; eingebaute Satznummern der Absatztexte („1Werbungskosten“) stören nicht.
Zwei bekannte Fehltreffer sind ausgeschlossen: „nicht rechtzeitig“ in Bußgeldformeln und die Note „ausreichend“ in
Anführungszeichen.

## Wie genau

Je Code 50 Stichproben, nach Treffern gewichtet: O01 25 kern und 25 weit, O02 10 kern, 15 soll und 25 kann. Je
Klasse werden die Treffer mit dem kleinsten SHA-1 ihres Schlüssels gezogen. So bleibt die Stichprobe stabil, wenn
sich ein Muster ändert, und nur Nachrücker brauchen eine neue Lesung. Gelesen hat Claude Opus 5.5. Es gibt eine
Lesung und keine Gegenlesung, weil es um Messgrößen geht und nicht um Fehlerbefunde.

Kriterien der Lesung:

- O01 ist ein Treffer, wenn das Wort an dieser Stelle eine Wertung verlangt, die das Gesetz nicht selbst festlegt.
  Ein Fehltreffer ist eine Bedeutung, die anderswo festgelegt ist oder bloß „benötigt“ heißt („das erforderliche
  Zertifikat“), dazu Notenstufen, Legaldefinitionen, Tabellen und rechnerisch Anteiliges.
- O02 ist ein Treffer, wenn eine Behörde, ein Gericht, ein Prüfer, ein Normgeber oder eine Körperschaft des
  öffentlichen Rechts einen Entscheidungsspielraum bekommt. Ein Fehltreffer ist Möglichkeit im Tatsachensinn, ein
  Recht oder eine Wahl Privater, ein Prüfungsziel, eine Zweckangabe oder eine Beschreibung.

Ein erster Durchgang mit zufälliger Stichprobe und den alten Mustern ist ebenfalls in `lesungen.tsv` (100 Zeilen).
Er hat die beiden ausgeschlossenen Fehltreffer gefunden.

**Hochrechnung:** Treffer je Klasse mal Quote der Klasse. Die Grenzen sind die Wilson-Intervalle (95 %) je Klasse,
aufsummiert. Das ist grob und eher zu weit.

## Grenzen

- Ein Wort ist kein Begriff im Kontext. „erheblich“ ist bei „rechtserheblich“ schon ausgeschlossen, „unerheblich“
  zählt mit.
- Definiert ein Gesetz seinen offenen Begriff selbst (etwa „Stand der Technik“ in § 3 Abs. 6 BImSchG), zählt er
  trotzdem: Auch die Definition verweist auf außerrechtliches Wissen.
- Die Ermessensstellen von „kann“ sind wegen der vielen Privatrechte unsicher (Quote um die Hälfte). Für Aussagen
  taugt *O02 eng* besser als die Rohzahl.
- Anlagen und Anhänge sind oft Tabellen und verdünnen die Dichte. Für Vergleiche gibt `verteilung.json` die Dichte
  auch ohne Anlagen an.
- Landesrecht ist nicht gezählt.
