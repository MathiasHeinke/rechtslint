# X-Artikel: Wir lesen das deutsche Recht wie alten Programmcode

Entwurf, nicht veröffentlicht. Stand 10.12.2026. Format: X-Artikel (Langform) mit Titelbild 5:2 und vier
Grafiken im Text. Sprache Deutsch, Leser: Verwaltung, Politik, Juristen, Entwickler, Unternehmer.

**Titelbild:** `bilder/0-hauptbild.png`
Alttext: Schriftgrafik auf Anthrazit: „Wir prüfen Gesetze wie alte Software: tote Verweise, Tippfehler,
Altlasten.“ Darunter vier Zahlen: 6.153 Gesetze und Verordnungen, 108.832 Einzelnormen, 375.535 erkannte
Verweise, 21 Millionen Wörter.

---

## Titel

Wir lesen das deutsche Recht wie alten Programmcode. Das haben wir bisher gefunden.

## Text

Am 31. Juni 2025 sollte nach dem LNG-Beschleunigungsgesetz eine Frist enden. Der Tag existiert nicht. Er
steht trotzdem so im Bundesgesetzblatt, in § 13 Absatz 3, und gilt bis heute.

Gefunden hat ihn kein Mensch beim Lesen. Gefunden hat ihn ein Programm, das wir in den letzten Tagen über
das gesamte Bundesrecht laufen lassen. Die Frage dahinter ist einfach: Was passiert, wenn man Gesetze so
prüft, wie Entwickler eine alte Codebasis prüfen?

### Recht ist Code, nur ohne Compiler

Ein Gesetz verweist auf andere Gesetze wie ein Programm auf Bibliotheken. Wird eine Vorschrift aufgehoben,
bleiben die Verweise darauf oft stehen. In der Software heißt so etwas ein hängender Zeiger. Im Recht
merkt es niemand, bis jemand im Einzelfall nachschlägt und ins Leere greift.

Wir haben das komplette geltende Bundesrecht eingelesen: 6.153 Gesetze und Verordnungen, 108.832
Einzelvorschriften, 21 Millionen Wörter. Das Programm erkennt darin 375.535 Verweise und prüft bei jedem,
ob das Ziel existiert und noch gilt. Ein Lauf über alles dauert wenige Minuten.

### Was die Maschine findet und was davon stimmt

Rohtreffer sind billig. Die meisten sind Lesefehler, gewollt historische Verweise oder Übergangsrecht, das
absichtlich auf altes Recht zeigt. Bei den Verweisen auf weggefallene Vorschriften fand das Programm 2.717
Rohtreffer. Nach unseren Filtern bleiben 710. In einer frisch gezogenen Stichprobe von 50 gelesenen Fällen
waren 72 Prozent echt.

[Bild: `bilder/2-kandidaten.png`]
Alttext: Balkendiagramm „Wo das Bundesrecht auf Totes zeigt“. Stellen nach Filtern je Fehlerklasse mit
Anteil echter Treffer in einer Stichprobe von 50: Verweis auf aufgehobenes EU-Recht 6.480 (90 %), Behörde
oder Staat, den es nicht mehr gibt 6.322 (69 %), abgelaufene Frist 4.418 (offen), Verweis auf
aufgehobenes Bundesgesetz 2.245 (78 %), Beträge in D-Mark oder Reichsmark 1.138 (62 %), Verweis auf
weggefallene Vorschrift 710 (72 %), Verweis auf nicht vorhandenen Absatz 580 (57 %).

Ein paar Beispiele, einmal gelesen und noch nicht in ihrer Herkunft geprüft:

- Das SGB VIII verweist in § 60 auf § 790 der Zivilprozessordnung. Den gibt es nicht mehr.
- Das KI-Marktüberwachungs- und Innovationsförderungsgesetz vom Juli 2026 verweist in § 2 auf eine
  Stelle im Kreditwesengesetz, die bereits weggefallen ist. Ein Gesetz, fünf Monate alt, mit totem Verweis.
- Bei den Altlasten: 157 Stellen in 16 Gesetzen nennen noch eine EU-Verordnung zu Direktzahlungen, die
  seit Jahren durch eine neue ersetzt ist.

Als Fehler bezeichnen wir öffentlich nur, was zwei Prüfungen bestanden hat. Die zweite Lesung macht ein
KI-Modell eines anderen Herstellers, ohne unser Urteil zu kennen und gemischt mit Fällen ohne Mangel. Wir
haben dafür Gemini und Grok genommen. Danach schlagen wir jede Stelle im amtlichen Bundesgesetzblatt nach.
Erst dann wissen wir, ob der Fehler im Gesetz selbst steht oder erst in der Internetfassung entstanden
ist.

Sechs Funde haben das bisher geschafft. Vier stehen so im Bundesgesetzblatt, zwei nur in der Fassung von
gesetze-im-internet.de.

[Bild: `bilder/1-bestaetigte-fehler.png`]
Alttext: Sechs Karten mit bestätigten Fehlern: „31. Juni 2025“ im LNG-Beschleunigungsgesetz § 13 Abs. 3,
„31.2.2008“ in der AwSV Anlage 1, „befreiende Wirkung nach nach“ im Publizitätsgesetz § 14, „sowie durch
durch Einsparungen“ in der EUTBV § 6, „27,60 Euro Euro“ in der Personalausweisgebührenverordnung § 1,
„§ 1516 Abs. 2 Absatz 2“ in BGB § 1517. Die ersten vier stehen so im Bundesgesetzblatt, die letzten zwei
nur bei gesetze-im-internet.de.

Das sind kleine Fehler. Gerade deshalb sind sie nützlich. Sie zeigen, dass niemand den Gesamtbestand
systematisch prüft. Die gleiche Maschine findet auch die größeren Brocken.

### Verschachtelung: das eigentliche Problem

Tote Verweise lassen sich reparieren. Schwieriger ist, wie eng alles verflochten ist. Von einer typischen
Vorschrift aus erreicht man über drei Verweisschritte 12 andere. Bei jeder hundertsten sind es mehr als
422. Folgt man jeder Kette bis zum Ende, landet die Hälfte aller Vorschriften mit Verweis bei rund 17.500
Normen aus 772 Gesetzen.

[Bild: `bilder/3-verschachtelung.png`]
Alttext: Grafik „Wer einem Verweis folgt, landet schnell im ganzen Bundesrecht“. Erreichte Vorschriften
bei der Hälfte aller Normen: direkt 2, über zwei Schritte 6, über drei Schritte 12. Bei jeder hundertsten:
18, 102 und 422. Dazu: 17.474 Normen aus 772 Gesetzen in der vollständigen Kette, und ein Knoten von
10.150 Normen in 558 Gesetzen, in dem jede jede andere erreicht, größter Anteil SGB V mit 422.

Wer sich fragt, warum ein Bauantrag Monate dauert oder eine Steuererklärung einen Berater braucht: Hier
sieht man es in Zahlen.

### Zwei Säulen

Das Projekt hat zwei Teile, und wir halten sie streng auseinander.

**Säule A** ist das geltende Recht mit Fehlerliste. Jeder Befund trägt Fundstelle, Link zum amtlichen Text
und Prüfstufe. Das ist nachprüfbar und keine Meinung.

**Säule B** ist der Vorschlag. Ein schlankeres Gegenstück, das dieselben Schutzziele erreicht, aber
schneller zu befolgen und zu vollziehen ist: mit weniger Personal, mit KI und mit ordentlicher
Digitalisierung. Säule B bauen wir je Lebenslage. Wer ein Haus baut,
fragt, was er tun muss. Die Antwort steht heute verteilt über Gesetze von Bund und Land.

Der erste Schritt dorthin ist ein Pflichteninventar: Wer muss was tun, gegenüber wem, bis wann und in
welcher Form? Eine KI hat dafür 17 Gesetze aus Bau- und Steuerrecht gelesen, jede Zeile mit wörtlichem
Zitat, das maschinell gegen den Gesetzestext geprüft wird. Ergebnis: 2.847 Pflichten und
Verfahrensschritte. 1.533 treffen Private. Von 344 Entscheidungen, die Behörden treffen müssen, nennen nur
118 eine Frist. 79 Pflichten verlangen Papier oder persönliches Erscheinen und nennen keinen
elektronischen Weg.

[Bild: `bilder/4-lebenslage-bau.png`]
Alttext: Grafik „Ein Mehrfamilienhaus in Sachsen-Anhalt: was allein das Bundesrecht je Schritt verlangt“.
Neun Schritte von der planungsrechtlichen Lage bis zum Abwasser, je Schritt Pflichten für Bauherren und
Schritte von Behörden und Gemeinde. Zusammen 20 und 38. Der Schritt Bauantrag steht in der
Landesbauordnung und ist noch nicht gelesen.

Eine zweite KI eines anderen Herstellers hat dieselben Texte gelesen und deutlich mehr gefunden. Diese
Zahlen sind also Untergrenzen. Auch das gehört zur Methode: messen, wie gut die Maschine liest, statt es
zu behaupten.

### Warum Sachsen-Anhalt

Im Bild fehlt ein Schritt: der Bauantrag selbst. Er steht im Landesrecht. Wer eine Lebenslage vollständig
abbilden will, braucht Bund und Land zusammen.

Sachsen-Anhalt soll das erste Land sein. Ein Probelauf an einer Handvoll Landesvorschriften ergab schon
Kandidaten, darunter Bezüge auf die 2004 aufgelösten Regierungspräsidien. Für den ganzen Bestand von rund
18.000 Einzelvorschriften fehlt uns der Zugang: Das Landesportal wird von juris betrieben und schließt
automatisierten Abruf aus. Daran halten wir uns. Deshalb haben wir heute die Landesregierung angeschrieben
und um einen Datenabzug gebeten, nur zur Prüfung. Die Ergebnisse gehen an das Land.

Wir wollen diese Arbeit von Sachsen-Anhalt aus machen. Die neue Landesregierung hat Unternehmen eingeladen,
sich dort anzusiedeln. Wir nehmen die Einladung an.

### Wo wir ehrlich sind

- Ein toter Verweis ist nicht automatisch ein Rechtsfehler. Übergangsrecht zeigt oft absichtlich auf
  altes Recht.
- Die Internetfassung des Bundesrechts ist nicht amtlich. Darum prüfen wir die Herkunft jedes Fehlers.
- Wir geben keinen Rechtsrat und erstellen keine amtliche Liste.
- Eine Fundstelle ist Fakt. Ob eine Vorschrift nötig ist, ist ein Urteil. Das eine steht in Säule A, das
  andere als Vorschlag in Säule B.

### Was als Nächstes kommt

1. Die rund 700 Verweise auf weggefallene Vorschriften vollständig gegenlesen und ihre Herkunft am
   Bundesgesetzblatt prüfen.
2. Das Pflichteninventar mit zwei Lesern durch das ganze Bundesrecht ziehen.
3. Die erste Lebenslage vollständig bauen: das Mehrfamilienhaus, mit Landesbauordnung.
4. Das Landesrecht Sachsen-Anhalt prüfen, sobald wir die Daten haben.
5. Alles öffentlich machen: jede Vorschrift lesbar und verlinkt, jede Fehlerliste mit Beleg, auch die
   zurückgezogenen Funde.

Wer in einer Verwaltung, einem Ministerium oder einer Kanzlei sitzt und das für seinen Bereich sehen will:
Schreiben Sie mir.
