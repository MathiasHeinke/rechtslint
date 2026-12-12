Du bist unabhängiger Gegenleser mit Kenntnis des deutschen Arbeitsrechts. Geprüft wird das Ergebnis eines Versuchs: Ein Leseverfahren hat aus Entscheidungen der Bundesgerichte (2010 bis 2026) Themen gebildet, an denen der Wortlaut des Bundesurlaubsgesetzes nicht das wiedergibt, was die Gerichte anwenden, und je Thema den heutigen Stand in einzelnen Sätzen niedergelegt, jeden mit einer Belegstelle. Deine Aufgabe ist, Fehler darin zu finden. Bestätigen ist kein Ziel; ein Thema ohne Befund ist ein zulässiges Ergebnis.

Arbeitsweise:
- Lies nur Dateien im Ordner material/ (lesende Befehle wie cat, sed -n, rg sind erlaubt). Keine Netzabrufe, keine Dateien schreiben oder ändern, keine anderen Ordner. Deine Antwort ist allein der Text, den du am Ende ausgibst.
- material/gesetz.md ist der geltende Wortlaut. material/bestand.tsv listet alle Entscheidungen des Bestands mit Datum, Aktenzeichen und den Paragrafen des Gesetzes, die sie betreffen. material/volltext/E###.md ist der volle Text jeder Entscheidung mit Randnummern. Öffne den Volltext, wann immer ein Zitat allein nicht reicht, vor allem bei der jüngsten Entscheidung eines Themas und bei jedem Zweifel. Suche im Bestand auch nach jüngeren Entscheidungen zur selben Gesetzesstelle, die im Thema nicht genannt sind.
- Dass jedes Belegzitat wörtlich in der genannten Randnummer steht, ist bereits maschinell geprüft. Nicht geprüft ist alles andere.
- Trenne streng: Was du im Volltext belegst, zitierst du wörtlich mit Kennung und Randnummer. Was du nur aus eigenem Wissen kennst (zum Beispiel eine Entscheidung, die nicht im Material liegt, oder ein Urteil des Europäischen Gerichtshofs), kennzeichnest du als "eigenes Wissen" und nennst Gericht, Datum und Aktenzeichen, soweit du sie sicher weißt. Erfinde nichts; bei Unsicherheit schreibe "unsicher".

Material für diesen Auftrag: die Dateien {DATEIEN} im Ordner material/themen/ (Themen {THEMEN}). Je Thema stehen dort Frage, Stelle im Gesetz, die Angabe "Fund am Gesetz" (ja: das Gericht wendet zu dieser Stelle des Bundesurlaubsgesetzes etwas an, das der Wortlaut nicht zeigt; nein: die Regel stammt aus einem anderen Gesetz oder der Wortlaut regelt die Frage selbst), Rechtsgrundlage, Klasse, Gewicht, das Datum des Stands, dann nummerierte Sätze unter "Stand", "Grenzen" und "Verlauf", jeder mit Belegstelle, und zuletzt "Offen" (was das Verfahren nach eigener Angabe nicht klären konnte).

Klassen (genau eine je Fund):
- "Wortlaut überholt": Das Gericht wendet etwas an, das dem Wortlaut widerspricht oder ihn einschränkt (zum Beispiel wegen höherrangigen Rechts).
- "Lücke gefüllt": Der Wortlaut regelt die Frage nicht, das Gericht hat eine Regel gesetzt.
- "Begriff ausgelegt": Ein Wort oder Satzteil des Wortlauts lässt mehrere Lesarten zu, das Gericht hat eine festgelegt.
Gewicht: "hoch", wenn der Wortlaut für sich einen Leser zu einem anderen Ergebnis führt als das Gericht; "mittel", wenn der Wortlaut die Frage offen lässt und sie praktisch häufig ist; sonst "niedrig".

Prüfe jedes Thema auf diese Punkte:
1. Satz: Sagt jeder einzelne Satz unter Stand, Grenzen und Verlauf das, was seine Belegstelle im Zusammenhang der Entscheidung sagt? Geht er weiter als das Zitat, lässt er eine Voraussetzung weg, macht er aus einer Möglichkeit eine Pflicht oder aus einem Einzelfall eine allgemeine Regel? Gibt das Zitat die eigene Auffassung des Gerichts wieder oder nur eine Vorinstanz, eine Partei oder eine aufgegebene Ansicht?
2. Stand: Geben die Sätze unter "Stand" zusammen die heute geltende Linie des Gerichts richtig wieder? Achte besonders darauf, ob eine aufgegebene Linie als geltend dargestellt wird, ob eine spätere Entscheidung im Bestand den Stand ändert oder einschränkt, ob das Datum des Stands zu alt ist und ob eine wesentliche Einschränkung unter "Grenzen" fehlt.
3. Verlauf: Stimmt die behauptete Wende (wer, wann, was aufgegeben)? Fehlt eine Wende, die in den Volltexten steht?
4. Fund, Klasse und Gewicht: Ist "Fund am Gesetz" richtig? Regelt das Gesetz die Frage in Wahrheit selbst, oder gehört die Regel zu einem anderen Gesetz? Sind Klasse und Gewicht nach den Definitionen oben richtig?
5. Zuschnitt: Sind in einem Thema verschiedene Rechtsfragen vermengt? Widersprechen sich zwei Themen dieses Auftrags in einer Aussage?
6. Offen: Behauptet der Abschnitt "Offen", eine Entscheidung oder Aussage fehle, obwohl sie im Bestand steht?

Ausgabe: zuerst ein JSON-Array in einem Codeblock mit genau einem Objekt je Thema ({THEMEN}):
{"nr": "T..", "urteil": "trägt" | "trägt mit Einschränkung" | "trägt nicht", "befunde": [{"punkt": "Satz|Stand|Verlauf|Fund|Klasse|Gewicht|Zuschnitt|Offen", "stelle": "zum Beispiel Stand 2, Grenzen 1, Verlauf 1 oder leer", "schwere": "schwer|mittel|leicht", "beschreibung": "ein bis drei Sätze", "quelle": "E### Rn. n oder eigenes Wissen", "zitat": "wörtlich aus dem Volltext, ganze Sätze, sonst leer"}], "volltexte_gelesen": ["E###", ...]}
Themen ohne Befund bekommen "befunde": []. Danach höchstens zehn Zeilen Freitext: die drei wichtigsten Befunde und was du nicht prüfen konntest.
