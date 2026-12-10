## Titel

Wir haben das deutsche Recht wie alten Programmcode geprüft

## Text

Nach dem LNG-Beschleunigungsgesetz, § 13 Absatz 3, sollte eine Frist am 31. Juni 2025 enden. Diesen Tag gibt es im Kalender nicht. Im Bundesgesetzblatt steht er trotzdem, und die Vorschrift gilt bis heute.

Beim normalen Lesen fällt so etwas kaum auf. Entdeckt hat die Stelle ein Programm, das wir in den letzten Tagen über das gesamte Bundesrecht laufen ließen. Ich wollte wissen, was passiert, wenn man Gesetze so abklopft wie eine alte Codebasis.

### Recht wie Code ohne Compiler

Gesetze verweisen ständig auf andere Gesetze, ähnlich wie Programme auf Bibliotheken. Streicht der Gesetzgeber eine Vorschrift, bleiben alte Verweise darauf oft einfach stehen. In der Softwareentwicklung nennt man das einen hängenden Zeiger. Im Recht bemerkt das erst jemand, wenn er im Einzelfall nachschlägt und ins Leere läuft.

Für unseren Test haben wir das komplette geltende Bundesrecht eingelesen. Das sind 6.153 Gesetze und Verordnungen, 108.832 Einzelvorschriften und 21 Millionen Wörter. Unser Programm findet darin 375.535 Verweise und prüft für jeden einzelnen, ob das Ziel noch existiert und gilt. Ein Durchlauf über den ganzen Bestand dauert wenige Minuten.

### Was das Programm meldet und was davon trägt

Die ersten Rohdaten darf man nicht ungeprüft übernehmen. Ein großer Teil davon sind schlicht Lesefehler, gewollt historische Verweise oder Übergangsrecht, das absichtlich auf alte Normen zeigt. Bei Verweisen auf weggefallene Vorschriften spuckte das Programm zunächst 2.717 Rohtreffer aus. Nach unseren Filtern blieben 710 übrig. In einer frisch gezogenen Stichprobe von 50 gelesenen Fällen waren 72 Prozent echt.

[Bild: `bilder/2-kandidaten.png`]
Alttext: Balkendiagramm „Wo das Bundesrecht auf Totes zeigt“. Stellen nach Filtern je Fehlerklasse mit
Anteil echter Treffer in einer Stichprobe von 50: Verweis auf aufgehobenes EU-Recht 6.480 (90 %), Behörde
oder Staat, den es nicht mehr gibt 6.322 (69 %), abgelaufene Frist 4.418 (offen), Verweis auf
aufgehobenes Bundesgesetz 2.245 (78 %), Beträge in D-Mark oder Reichsmark 1.138 (62 %), Verweis auf
weggefallene Vorschrift 710 (72 %), Verweis auf nicht vorhandenen Absatz 580 (57 %).

Hier ein paar Beispiele, die wir bisher nur einmal gelesen und noch nicht in ihrer Herkunft geprüft haben.

- Im SGB VIII verweist § 60 auf § 790 der Zivilprozessordnung, obwohl es diese Vorschrift nicht mehr gibt.
- Das KI-Marktüberwachungs- und Innovationsförderungsgesetz vom Juli 2026 zeigt in § 2 auf eine Stelle im Kreditwesengesetz, die bereits weggefallen ist. Das Gesetz ist fünf Monate alt und enthält schon einen toten Verweis.
- Bei den Altlasten nennen 157 Stellen in 16 Gesetzen noch immer eine EU-Verordnung zu Direktzahlungen, die seit Jahren durch eine neue ersetzt ist.

Öffentlich als bestätigte Fehler bezeichnen wir nur Funde, die zwei Prüfungen bestanden haben. Die zweite Lesung erledigt ein KI-Modell eines anderen Herstellers, bei uns waren das Gemini und Grok. Das Modell kennt unser erstes Urteil nicht und bekommt die Fälle gemischt mit Stellen ohne Mangel vorgelegt. Danach schlagen wir jeden einzelnen Fund im amtlichen Bundesgesetzblatt nach. Erst dann steht fest, ob der Fehler im Gesetz selbst steht oder erst in der Internetfassung entstanden ist.

Sechs Funde haben diese Prüfung bisher bestanden und sind damit bestätigt. Vier davon stehen so im Bundesgesetzblatt, zwei nur in der Fassung von gesetze-im-internet.de.

[Bild: `bilder/1-bestaetigte-fehler.png`]
Alttext: Sechs Karten mit bestätigten Fehlern: „31. Juni 2025“ im LNG-Beschleunigungsgesetz § 13 Abs. 3,
„31.2.2008“ in der AwSV Anlage 1, „befreiende Wirkung nach nach“ im Publizitätsgesetz § 14, „sowie durch
durch Einsparungen“ in der EUTBV § 6, „27,60 Euro Euro“ in der Personalausweisgebührenverordnung § 1,
„§ 1516 Abs. 2 Absatz 2“ in BGB § 1517. Die ersten vier stehen so im Bundesgesetzblatt, die letzten zwei
nur bei gesetze-im-internet.de.

Auf den ersten Blick wirken diese Fehler klein. Sie belegen aber, dass den Gesamtbestand bisher niemand systematisch prüft. Mit derselben Methode stoßen wir auch auf die größeren Brocken.

### Wie stark alles miteinander verflochten ist

Tote Verweise kann man flicken. Schwieriger wird es bei der Verschachtelung der Texte. Von einer typischen Vorschrift aus erreicht man über drei Verweisschritte 12 andere. Bei jeder hundertsten sind es mehr als 422. Folgt man jeder Kette bis zum Ende, landet die Hälfte aller Vorschriften mit Verweis bei rund 17.500 Normen aus 772 Gesetzen.

[Bild: `bilder/3-verschachtelung.png`]
Alttext: Grafik „Wer einem Verweis folgt, landet schnell im ganzen Bundesrecht“. Erreichte Vorschriften
bei der Hälfte aller Normen: direkt 2, über zwei Schritte 6, über drei Schritte 12. Bei jeder hundertsten:
18, 102 und 422. Dazu: 17.474 Normen aus 772 Gesetzen in der vollständigen Kette, und ein Knoten von
10.150 Normen in 558 Gesetzen, in dem jede jede andere erreicht, größter Anteil SGB V mit 422.

Wer sich fragt, warum ein Bauantrag Monate dauert oder eine Steuererklärung einen Berater braucht, findet hier einen Teil der Antwort.

### Zwei getrennte Teile

Wir teilen das Projekt strikt in zwei Bereiche.

**Säule A** bildet das geltende Recht mit Fehlerliste ab. Zu jedem Befund gehören Fundstelle, Link zum amtlichen Text und Prüfstufe. Das ist nachprüfbar und keine Meinung.

**Säule B** ist unser Vorschlag für ein schlankeres Gegenstück. Es soll dieselben Schutzziele erreichen, sich aber schneller befolgen und vollziehen lassen, mit weniger Personal sowie dem Einsatz von KI und ordentlicher Digitalisierung. Säule B bauen wir je Lebenslage. Wer ein Haus baut, will wissen, was er tun muss. Heute stehen die Antworten dafür verstreut über Gesetze von Bund und Land.

Als ersten Schritt erstellen wir ein Pflichteninventar, das festhält, wer gegenüber wem was, bis wann und in welcher Form erledigen muss. Eine KI hat dafür 17 Gesetze aus Bau- und Steuerrecht gelesen. Zu jeder Zeile gehört ein wörtliches Zitat, das maschinell gegen den Gesetzestext geprüft wird. Heraus kamen 2.847 Pflichten und Verfahrensschritte, 1.533 davon betreffen Private. Von 344 Entscheidungen, die Behörden treffen müssen, nennen nur 118 eine Frist. 79 Pflichten verlangen Papier oder persönliches Erscheinen und nennen keinen elektronischen Weg.

[Bild: `bilder/4-lebenslage-bau.png`]
Alttext: Grafik „Ein Mehrfamilienhaus in Sachsen-Anhalt: was allein das Bundesrecht je Schritt verlangt“.
Neun Schritte von der planungsrechtlichen Lage bis zum Abwasser, je Schritt Pflichten für Bauherren und
Schritte von Behörden und Gemeinde. Zusammen 20 und 38. Der Schritt Bauantrag steht in der
Landesbauordnung und ist noch nicht gelesen.

Eine zweite KI eines anderen Herstellers hat dieselben Texte gelesen und deutlich mehr gefunden. Diese Zahlen sind also Untergrenzen. Wir messen lieber, wie gut die Maschine liest, statt es nur zu behaupten.

### Warum wir in Sachsen-Anhalt anfangen

In der Grafik fehlt noch der Bauantrag selbst. Der steht im Landesrecht. Wenn man eine Lebenslage vollständig abbilden will, braucht man Bund und Land zusammen.

Sachsen-Anhalt soll unser erstes Land werden. Schon ein Probelauf an einer Handvoll Landesvorschriften brachte Kandidaten zutage, darunter Bezüge auf die 2004 aufgelösten Regierungspräsidien. Für den ganzen Bestand von rund 18.000 Einzelvorschriften fehlt uns bislang der Zugang. Das Landesportal wird von juris betrieben und schließt automatisierten Abruf aus. Daran halten wir uns. Wir haben deshalb heute die Landesregierung angeschrieben und um einen Datenabzug gebeten, nur zur Prüfung. Die Ergebnisse gehen an das Land.

Ich möchte diese Arbeit von Sachsen-Anhalt aus aufbauen. Die neue Landesregierung hat Unternehmen eingeladen, sich dort anzusiedeln. Wir nehmen die Einladung an.

### Grenzen unserer Methode

- Ein toter Verweis ist nicht automatisch ein Rechtsfehler, weil Übergangsrecht oft absichtlich auf altes Recht zeigt.
- Die Internetfassung des Bundesrechts ist nicht amtlich. Darum prüfen wir bei jedem Fehler die Herkunft.
- Wir geben keinen Rechtsrat und erstellen keine amtliche Liste.
- Eine Fundstelle ist Fakt, ob eine Vorschrift nötig ist, dagegen ein Urteil. Das eine steht in Säule A, das andere als Vorschlag in Säule B.

### Die nächsten Schritte

1. Die rund 700 Verweise auf weggefallene Vorschriften vollständig gegenlesen und ihre Herkunft am Bundesgesetzblatt prüfen.
2. Das Pflichteninventar mit zwei Lesern durch das gesamte Bundesrecht ziehen.
3. Die erste Lebenslage vollständig bauen, also das Mehrfamilienhaus mit Landesbauordnung.
4. Das Landesrecht Sachsen-Anhalt prüfen, sobald wir die Daten haben.
5. Alles öffentlich machen, jede Vorschrift lesbar und verlinkt sowie jede Fehlerliste mit Beleg, auch die zurückgezogenen Funde.

Wenn Sie in einer Verwaltung, einem Ministerium oder einer Kanzlei arbeiten und das für Ihren Bereich sehen wollen, schreiben Sie mir gern.