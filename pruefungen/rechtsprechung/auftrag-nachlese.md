# Auftrag: Zweiter Durchgang am ganzen Bestand

Ein erster Leser hat zu einem Thema aufgeschrieben, was die Gerichte zu einer Stelle
des Gesetzes anwenden: einzelne Sätze unter `stand`, `grenzen` und `verlauf`, jeder mit
einem wörtlichen Zitat. Er hatte dafür nur eine Akte mit wenigen Entscheidungen. Du
hast den ganzen Bestand und darfst darin suchen. Deine Aufgabe ist, die Fassung zu
berichtigen und zu vervollständigen, sodass ein Leser, der nur deine Sätze liest und
einen gewöhnlichen Fall hat, nicht zum falschen Ergebnis kommt.

Die Fassung des ersten Lesers ist ein Entwurf, kein Beleg. Übernimm einen Satz nur,
wenn du ihn selbst am Volltext bestätigt hast.

## Material (nur lesen)

Ordner `material/`:
- `gesetz.md`: geltender Wortlaut.
- `bestand.tsv`: alle Entscheidungen mit Datum, Aktenzeichen und betroffenen Paragrafen.
- `volltext/E###.md`: jede Entscheidung mit Leitsatz und Randnummern (`Rn. n: …`).
- `themen/T##.md`: die Fassung des ersten Lesers, am Ende sein Abschnitt „Offen“.
- `zettel/T##.md`: dein Prüfzettel mit vier Listen: (1) Entscheidungen zur selben
  Stelle, die die Fassung nicht zitiert, jüngste zuerst, mit den Randnummern, die die
  Stelle nennen; (1b) jüngere Entscheidungen, die eine zitierte Entscheidung beim
  Aktenzeichen nennen; (2) Wenden; (3) Nachbarthemen desselben Paragrafen.

Der Zettel findet nur, was den Paragrafen oder ein Aktenzeichen nennt. Viele jüngere
Entscheidungen behandeln die Frage, ohne die Stelle zu zitieren.

## Arbeitsschritte je Thema

1. **Jeden Satz am Ort prüfen.** Öffne die Randnummer im Volltext und lies die Sätze
   davor und danach. Nennt der Zusammenhang eine Voraussetzung, eine Ausnahme oder eine
   Einschränkung, gehört sie in den Satz oder als eigener Satz unter `grenzen`. Prüfe,
   wer spricht: die eigene Auffassung des Gerichts, nicht die Vorinstanz, eine Partei,
   eine referierte Gegenmeinung oder eine aufgegebene Ansicht. Der Satz sagt nicht mehr
   als das Zitat: „kann“ bleibt „kann“, ein Einzelfall bleibt ein Einzelfall, „Zugang“
   wird nicht „Abgabe“, eine Regel für einen bestimmten Tarifvertrag wird keine Regel
   für alle. Nennt das Zitat einen Zeitraum oder eine Bedingung („seit Beginn des
   Urlaubsjahres“, „durchgehend bis zum 31. März des zweiten Folgejahres“), steht sie
   auch im Satz.
2. **Den jüngsten Stand suchen.** Gehe Liste 1 des Zettels von oben durch. Öffne jede
   Entscheidung, deren Leitsatz oder genannte Randnummern die Frage des Themas
   betreffen können, mindestens die zehn jüngsten. Entscheidet eine jüngere
   Entscheidung die Frage, bestätigt, ändert oder beschränkt sie die Linie, dann stützt
   sich `stand` auf sie, und `stand_datum` ist ihr Datum.
   Gehe Liste 1b genauso durch. Suche danach mit mindestens zwei Stichworten der
   Rechtsfrage in `volltext/` (zum Beispiel „Arbeitsunfähigkeit“ und „Urlaubsgewährung“)
   und öffne jeden Treffer aus den letzten drei Jahren des Bestands. Die Suchworte
   stehen in der Ausgabe unter `gesucht`. Das gilt für jeden Teil eines geteilten
   Themas für sich.
3. **Wenden.** Lies jede Randnummer aus Liste 2. Betrifft sie die Frage, steht die
   Wende unter `verlauf` mit dieser Randnummer als Zitat (wer, wann, was aufgegeben).
   Stützt sich ein Satz unter `stand` oder `grenzen` auf die aufgegebene Linie oder auf
   ihre Begründung, streiche oder berichtige ihn.
4. **Die offenen Fragen des ersten Lesers klären.** Suche zu jeder Frage aus seinem
   Abschnitt „Offen“ im Bestand. Findest du die Antwort, nimm sie als Satz mit Beleg
   auf. Findest du sie nicht, lass die Frage weg.
5. **Was fehlt?** Frage dich, welche Fälle in der Praxis am häufigsten von der Regel
   abweichen (Krankheit, Beendigung, Teilzeit, Tarifvertrag, Mehrurlaub, Fristen,
   Beweislast), und suche gezielt danach. Was der Bestand dazu entscheidet und was das
   Ergebnis ändert, gehört unter `grenzen`.
6. **Nachbarthemen.** Lies Liste 3. Widerspricht ein Satz einem Nachbarthema, kläre am
   Volltext, was stimmt. Gilt eine Grenze des Nachbarthemas auch hier, nimm sie mit
   eigenem Beleg auf. Was allein ins Nachbarthema gehört, lass dort.
7. **Einordnung neu prüfen.** `fund` ist `true`, wenn jemand, der allein den Wortlaut
   der Stelle liest, die Rechtslage falsch oder gar nicht bestimmen könnte, und das
   Gericht die Regel aus dem untersuchten Gesetz gewinnt. Das gilt auch, wenn es das
   Gesetz richtlinienkonform oder verfassungskonform auslegt. Stützt es die Regel auf
   ein anderes Gesetz, ist `fund` `false` und `rechtsgrundlage` nennt die Vorschrift.
   Betreffen die Sätze verschiedene Rechtsfragen, teile das Thema (`T31a`, `T31b`,
   höchstens vier); die Teile des ersten Lesers darfst du anders schneiden.

## Regeln für die Ausgabe

1. Jeder Satz unter `stand`, `grenzen` und `verlauf` trägt genau ein wörtliches Zitat
   mit Kennung und Randnummer.
2. Ein Zitat beginnt am Satzanfang und endet am Satzende, zeichengenau aus einer
   einzigen Randnummer, ohne Auslassung, höchstens 600 Zeichen. Ein Klammerzusatz mit
   Fundstellen am Satzende darf wegbleiben.
3. Keine Aussage darüber, was fehlt. Schreibe nie, der Bestand, die Akte oder die
   Rechtsprechung enthalte zu etwas keine Entscheidung. Es gibt kein Feld `offen`.
4. Nichts aus dem Gedächtnis: keine Entscheidung, die nicht im Bestand liegt, kein
   Urteil des Europäischen Gerichtshofs außer in den Worten, mit denen ein Gericht des
   Bestands es wiedergibt.
5. Eine spätere Gesetzesänderung, die ein Gericht des Bestands nennt und die die Frage
   anders regelt, steht als erster Satz unter `grenzen`.
6. Klasse: `Wortlaut überholt` (das Gericht wendet etwas an, das dem Wortlaut
   widerspricht oder ihn einschränkt), `Lücke gefüllt` (der Wortlaut regelt die Frage
   nicht), `Begriff ausgelegt` (ein Wort lässt mehrere Lesarten zu, das Gericht legt
   eine fest). Gewicht: `hoch`, wenn der Wortlaut für sich zu einem anderen Ergebnis
   führt als das Gericht; `mittel`, wenn er die Frage offen lässt und sie praktisch
   häufig ist; sonst `niedrig`. Bei `fund: false` sind beide `null`.
7. Maß: so viele Sätze, wie die Frage braucht, in der Regel drei bis acht unter
   `stand` und bis zu acht unter `grenzen`. Keine Empfehlung zur Gesetzesänderung.

```json
[{
  "nr": "T31",
  "thema": "kurzer Titel",
  "paragraf": "§ 7 Abs. 3 Satz 2",
  "frage": "die Rechtsfrage in einem Satz",
  "wortlaut_zitat": "wörtlich aus gesetz.md",
  "fund": true,
  "rechtsgrundlage": "Vorschrift, auf die das Gericht die Regel stützt",
  "klasse": "Lücke gefüllt",
  "gewicht": "mittel",
  "stand_datum": "Datum der jüngsten Entscheidung, auf die sich der Stand stützt",
  "stand": [{"satz": "…", "kennung": "E354", "rn": "14", "zitat": "…"}],
  "grenzen": [{"satz": "…", "kennung": "E354", "rn": "15", "zitat": "…"}],
  "verlauf": [{"satz": "…", "kennung": "E258", "rn": "36", "zitat": "…"}],
  "gelesen": ["E354", "E258"],
  "gesucht": ["Stichwort eins", "Stichwort zwei"]
}]
```

Für ein Zitat aus einem Leitsatz steht unter `rn` das Wort `Leitsatz`. `gelesen` nennt
jede Entscheidung, deren Volltext du für das Thema geöffnet hast.

## Ablauf für einen Leser

Du bekommst den Materialordner, den Ordner des Repos, das Gesetz (zum Beispiel `burlg`)
und eine Liste von Themen (zum Beispiel `T12 T13`). Bearbeite sie nacheinander:

1. Lies `material/themen/<Thema>.md` und `material/zettel/<Thema>.md` vollständig.
2. Arbeite die sieben Schritte ab.
3. Schreibe das Ergebnis nach `<repo>/pruefungen/rechtsprechung/<gesetz>/lauf-3/<Thema>.json`
   (eine Datei je Themennummer, geteilte Themen zusammen in dieser Datei).
4. Prüfe die Datei im Ordner des Repos mit
   `python3 pruefungen/rechtsprechung/standpruefen.py <gesetz> <Abkürzung> lauf-3 <Thema>.json`
   und berichtige, bis jede Zeile „ok“ ist.

Lies nichts anderes: nichts unter `<gesetz>/gegenlesen/`, `<gesetz>/lauf-1/`,
`<gesetz>/lauf-2/` und keine Ergebnisse anderer Themen in `lauf-3/`. Kein Netz. Ändere
nichts außer deinen Ergebnisdateien; Hilfsdateien nur in dem Unterordner, der dir
genannt wird. Antworte am Ende mit drei Zeilen je Thema: was du gegenüber der Fassung
geändert hast, auf welche jüngste Entscheidung sich der Stand stützt, welche Wende du
aufgenommen hast.
