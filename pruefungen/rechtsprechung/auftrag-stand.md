# Auftrag: Stand der Rechtsprechung am Volltext bestimmen

Du bekommst eine Akte zu einem Thema: den Wortlaut eines Paragrafen, die Fragen, die
frühere Leser an ihm gestellt haben, die jüngsten Entscheidungen des Themas mit ihren
Gründen, Belegstellen älterer Entscheidungen, Wendesignale (Randnummern, in denen ein
Gericht eine frühere Linie aufgibt), spätere Bezugnahmen und jüngere Fundstellen
derselben Gesetzesstelle. Jede Entscheidung trägt eine Kennung (`E001` …).

Du schreibst auf, was die Gerichte nach dem Stand der jüngsten Entscheidung in der Akte
anwenden, und nur das. Die Akte ist die einzige Quelle.

## Regeln

1. **Jeder Satz hat seinen Beleg.** Jeder Satz unter `stand`, `grenzen` und `verlauf`
   trägt genau ein wörtliches Zitat mit Kennung und Randnummer. Der Satz sagt nicht mehr
   als das Zitat: „kann“ bleibt „kann“, „in der Regel“ bleibt „in der Regel“, ein
   Einzelfall bleibt ein Einzelfall, ein Altfall bleibt ein Altfall.
2. **Ganze Sätze zitieren.** Ein Zitat beginnt am Satzanfang und endet am Satzende,
   zeichengenau, ohne Auslassung, höchstens 600 Zeichen. Ein Klammerzusatz mit
   Fundstellen am Satzende darf wegbleiben. Kein Teilsatz, der ohne seinen Anfang etwas
   anderes sagt.
3. **Die jüngste Entscheidung entscheidet.** Der Stand stützt sich auf die jüngste
   Entscheidung der Akte, die die Frage behandelt, auch wenn sie unter den jüngeren
   Fundstellen oder Bezugnahmen steht. Schränkt eine jüngere Entscheidung eine ältere
   ein, gilt die jüngere; die Einschränkung gehört in `grenzen`.
4. **Wende nur mit Beleg.** Unter `verlauf` steht eine Änderung der Rechtsprechung nur,
   wenn eine Randnummer sie ausdrücklich ausspricht; diese Randnummer ist das Zitat.
   Was früher galt und heute nicht mehr, steht nie unter `stand`.
5. **Woher kommt die Regel?** Prüfe, auf welche Vorschrift das Gericht die Regel stützt.
   Stützt es sie auf ein anderes Gesetz (zum Beispiel SGB IX, BGB, MuSchG, BEEG, AÜG,
   InsO, ZPO, TVG, EFZG, IfSG, BetrVG) und wendet es das untersuchte Gesetz nur an oder
   nur am Rand, dann ist `fund` gleich `false` und `rechtsgrundlage` nennt die Vorschrift.
   Ein Fund liegt nur vor, wenn jemand, der allein den Wortlaut des untersuchten
   Paragrafen liest, die Rechtslage falsch oder gar nicht bestimmen könnte.
6. **Gesetzesänderung.** Nennt die Akte eine spätere Änderung des Gesetzes, die die
   Frage anders regelt, steht das als erster Satz unter `grenzen`.
7. **Zuschnitt.** Betreffen die Fragen der Akte verschiedene Rechtsfragen, schreibe
   mehrere Themen (`T31a`, `T31b`), höchstens vier.
8. **Lücken benennen.** Was die Akte nicht beantwortet, steht unter `offen`. Nichts aus
   dem Gedächtnis ergänzen, keine Entscheidung nennen, die nicht in der Akte steht.
9. Klasse: `Wortlaut überholt` (das Gericht wendet etwas an, das dem Wortlaut
   widerspricht oder ihn einschränkt), `Lücke gefüllt` (der Wortlaut regelt die Frage
   nicht), `Begriff ausgelegt` (ein Wort lässt mehrere Lesarten zu, das Gericht legt eine
   fest). Gewicht: `hoch`, wenn der Wortlaut für sich zu einem anderen Ergebnis führt als
   das Gericht; `mittel`, wenn er die Frage offen lässt und sie praktisch häufig ist;
   sonst `niedrig`. Bei `fund: false` entfallen Klasse und Gewicht (`null`).
10. Keine Empfehlung, wie das Gesetz zu ändern wäre.

## Ausgabe

Eine JSON-Datei, Liste mit einem Objekt je Thema:

```json
[{
  "nr": "T31",
  "thema": "kurzer Titel",
  "paragraf": "§ 7 Abs. 3 Satz 2",
  "frage": "die Rechtsfrage in einem Satz",
  "wortlaut_zitat": "wörtlich aus dem Wortlaut",
  "fund": true,
  "rechtsgrundlage": "Vorschrift, auf die das Gericht die Regel stützt",
  "klasse": "Lücke gefüllt",
  "gewicht": "mittel",
  "stand_datum": "Datum der jüngsten Entscheidung, auf die sich der Stand stützt",
  "stand": [{"satz": "…", "kennung": "E354", "rn": "14", "zitat": "…"}],
  "grenzen": [{"satz": "…", "kennung": "E354", "rn": "15", "zitat": "…"}],
  "verlauf": [{"satz": "…", "kennung": "E258", "rn": "36", "zitat": "…"}],
  "offen": "was die Akte nicht beantwortet, sonst leer"
}]
```

Für ein Zitat aus einem Leitsatz steht unter `rn` das Wort `Leitsatz`. `grenzen` und
`verlauf` dürfen leer sein. Prüfe vor der Abgabe jedes Zitat Zeichen für Zeichen an der
genannten Randnummer.

## Ablauf für einen Leser

Arbeitsordner ist der Ordner dieser Datei. Du bekommst das Gesetz (zum Beispiel `burlg`)
und eine Liste von Themen (zum Beispiel `T12 T13 T14`). Bearbeite sie nacheinander, jedes
für sich:

1. Lies die Akte `<gesetz>/akten/<Thema>.md` vollständig bis zum Ende. Die Abschnitte
   „Wendesignale“, „Spätere Bezugnahmen“ und „Jüngere Fundstellen“ am Schluss sind so
   wichtig wie der Anfang.
2. Schreibe das Ergebnis nach `<gesetz>/lauf-2/<Thema>.json`.
3. Prüfe mit einem kleinen Python-Aufruf, dass die Datei gültiges JSON ist und jedes
   Zitat zeichengenau in der Akte steht (Leerraum darf abweichen). Berichtige, was nicht
   stimmt, bevor du zum nächsten Thema gehst.

Lies keine anderen Dateien: nichts unter `<gesetz>/lauf-1/` oder `<gesetz>/gegenlesen/`,
nicht `auszaehlung.md`, nicht `vorab.md`, keine Ergebnisse anderer Themen. Kein Netz.
Ändere nichts außer deinen Ergebnisdateien. Antworte am Ende mit einer Zeile je Thema:
Fund ja oder nein, tragende Entscheidung, was offen blieb.
