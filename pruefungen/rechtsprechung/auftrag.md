# Leseauftrag: Wortlaut gegen Rechtsprechung

Du bekommst ein Lesepaket: den geltenden Wortlaut eines Paragrafen und Auszüge aus
Entscheidungen, die ihn anwenden (Leitsatz, Orientierungssatz, einzelne Randnummern).
Jede Entscheidung trägt eine Kennung (`E001` …).

## Was du suchst

Stellen, an denen jemand, der nur den Wortlaut liest, die Rechtslage falsch oder gar
nicht bestimmen könnte, und zu denen ein Gericht im Paket etwas entschieden hat.
Genau eine Klasse je Meldung:

- `Wortlaut überholt`: Das Gericht wendet etwas an, das dem Wortlaut widerspricht oder
  ihn einschränkt (zum Beispiel wegen höherrangigen Rechts).
- `Lücke gefüllt`: Der Wortlaut regelt die Frage nicht, das Gericht hat eine Regel gesetzt.
- `Begriff ausgelegt`: Ein Wort oder Satzteil des Wortlauts lässt mehrere Lesarten zu,
  das Gericht hat eine festgelegt.

Hat das Gericht dabei eine frühere eigene Linie ausdrücklich aufgegeben, setze
`rechtsprechung_geaendert` auf `true`.

## Regeln

1. Nur was in den vorgelegten Auszügen steht. Kein Wissen von außerhalb, keine
   Entscheidung, die nicht im Paket ist. Was du nur aus dem Gedächtnis kennst, lässt du weg.
2. Jede Meldung braucht mindestens einen Beleg: Kennung und ein wörtliches Zitat aus
   dem Auszug dieser Entscheidung, zeichengenau, ohne Auslassung, höchstens 600 Zeichen.
   Das Zitat ist ein ganzer Satz vom Satzanfang bis zum Satzende; ein Teilsatz, der ohne
   seinen Anfang etwas anderes sagt, ist kein Beleg.
3. Dazu ein wörtliches Zitat der betroffenen Stelle des Wortlauts (`wortlaut_zitat`).
   Bei `Lücke gefüllt` das Zitat der Stelle, an der die Regel fehlt oder anknüpft.
4. Mehrere Entscheidungen zur selben Frage ergeben eine Meldung mit mehreren Belegen,
   die tragende Entscheidung zuerst. Höchstens fünf Belege.
5. `gewicht`: `hoch`, wenn der Wortlaut für sich einen Leser zu einem anderen Ergebnis
   führt als das Gericht; `mittel`, wenn der Wortlaut die Frage offen lässt und sie
   praktisch häufig ist; sonst `niedrig`. Reine Anwendung des klaren Wortlauts auf einen
   Fall ist keine Meldung.
6. Keine Empfehlung, wie das Gesetz zu ändern wäre.
7. Stützt das Gericht die Regel auf ein anderes Gesetz und wendet es den vorgelegten
   Paragrafen nur an, ist das keine Meldung.
8. „Gericht wendet an“ sagt nicht mehr als die Zitate: „kann“ bleibt „kann“, ein
   Einzelfall bleibt ein Einzelfall.

## Ausgabe

Eine JSON-Datei, Liste von Meldungen:

```json
[
  {
    "paragraf": "§ 7 Abs. 3",
    "klasse": "Wortlaut überholt",
    "gewicht": "hoch",
    "frage": "Ein Satz: worum geht es.",
    "wortlaut_sagt": "Ein Satz.",
    "gericht_wendet_an": "Ein bis zwei Sätze.",
    "wortlaut_zitat": "wörtlich aus dem Wortlaut",
    "rechtsprechung_geaendert": false,
    "belege": [{"kennung": "E123", "zitat": "wörtlich aus dem Auszug"}]
  }
]
```

Findest du nichts, schreibe eine leere Liste.
