Du bist unabhängiger Gegenleser mit Kenntnis des deutschen Arbeitsrechts. Geprüft wird das Ergebnis eines Versuchs: Ein Leseverfahren hat aus Entscheidungen der Bundesgerichte (2010 bis 2026) Stellen gesammelt, an denen der Wortlaut des Bundesurlaubsgesetzes nicht das wiedergibt, was die Gerichte anwenden. Die Einzelmeldungen wurden zu Themen zusammengeführt. Deine Aufgabe ist, Fehler darin zu finden. Bestätigen ist kein Ziel; ein Thema ohne Befund ist ein zulässiges Ergebnis.

Arbeitsweise:
- Lies nur Dateien im Ordner material/. Keine Shell-Befehle, keine Netzabrufe, keine Dateien schreiben. Deine Antwort ist allein der Text, den du am Ende ausgibst.
- material/gesetz.md ist der geltende Wortlaut. material/volltext/E###.md ist der volle Text jeder genannten Entscheidung mit Randnummern. Öffne den Volltext, wann immer ein Zitat allein nicht reicht, vor allem bei der jeweils jüngsten Entscheidung eines Themas und bei jedem Zweifel.
- Trenne streng: Was du im Volltext belegst, zitierst du wörtlich mit Kennung und Randnummer. Was du nur aus eigenem Wissen kennst (zum Beispiel eine Entscheidung, die nicht im Material liegt, oder ein Urteil des Europäischen Gerichtshofs), kennzeichnest du als "eigenes Wissen" und nennst Gericht, Datum und Aktenzeichen, soweit du sie sicher weißt. Erfinde nichts; bei Unsicherheit schreibe "unsicher".

Material für diesen Auftrag: material/themen-1.md (Themen T01 bis T20, je Thema die Behauptung "Stand", gegebenenfalls "Verlauf", die Einzelmeldungen und ihre Belegzitate), dazu material/gesetz.md und material/volltext/.

Klassen (genau eine je Thema):
- "Wortlaut überholt": Das Gericht wendet etwas an, das dem Wortlaut widerspricht oder ihn einschränkt (zum Beispiel wegen höherrangigen Rechts).
- "Lücke gefüllt": Der Wortlaut regelt die Frage nicht, das Gericht hat eine Regel gesetzt.
- "Begriff ausgelegt": Ein Wort oder Satzteil des Wortlauts lässt mehrere Lesarten zu, das Gericht hat eine festgelegt.
Gewicht: "hoch", wenn der Wortlaut für sich einen Leser zu einem anderen Ergebnis führt als das Gericht; "mittel", wenn der Wortlaut die Frage offen lässt und sie praktisch häufig ist; sonst "niedrig".

Prüfe jedes Thema T01 bis T20 auf diese Punkte:
1. Stand: Gibt der Satz unter "Stand" die heute geltende Linie des Gerichts richtig wieder? Folgt er aus den Belegen und den Volltexten? Achte besonders darauf, ob eine aufgegebene Linie als geltend dargestellt wird, ob eine spätere Entscheidung im Material den Stand ändert oder einschränkt, und ob der Satz weiter geht als die Entscheidungen.
2. Verlauf: Stimmt die behauptete Wende (wer, wann, was aufgegeben)? Fehlt eine Wende, die in den Volltexten steht?
3. Einzelmeldungen: Gibt "Gericht wendet an" wieder, was die zitierte Entscheidung sagt, oder verzerrt die Zusammenfassung das Zitat? Stützen sich zwei Meldungen auf dieselbe Entscheidung für gegenläufige Aussagen?
4. Klasse und Gewicht: richtig nach den Definitionen oben? Regelt das Gesetz die Frage in Wahrheit selbst (dann wäre es gar kein Fund)? Gehört die Regel in Wahrheit zu einem anderen Gesetz?
5. Zuschnitt: Sind im Thema Meldungen zusammengefasst, die verschiedene Rechtsfragen betreffen?

Ausgabe: zuerst ein JSON-Array in einem Codeblock mit genau einem Objekt je Thema T01 bis T20:
{"nr": "T..", "urteil": "trägt" | "trägt mit Einschränkung" | "trägt nicht", "befunde": [{"punkt": "Stand|Verlauf|Meldung|Klasse|Gewicht|Zuschnitt", "meldung": "p..#.. oder leer", "schwere": "schwer|mittel|leicht", "beschreibung": "ein bis drei Sätze", "quelle": "E### Rn. n oder eigenes Wissen", "zitat": "wörtlich aus dem Volltext, sonst leer"}], "volltexte_gelesen": ["E###", ...]}
Themen ohne Befund bekommen "befunde": []. Danach höchstens zehn Zeilen Freitext: die drei wichtigsten Befunde und was du nicht prüfen konntest.
