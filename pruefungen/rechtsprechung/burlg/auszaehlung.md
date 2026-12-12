# Auszählung: Bundesurlaubsgesetz, Lauf 1 (12.12.2026)

Frage des Versuchs: Findet ein Leseverfahren, das nur den Wortlaut und Auszüge aus
Entscheidungen bekommt, die Stellen, an denen der Wortlaut nicht das geltende Recht
wiedergibt? Verglichen wird mit einer getrennt erstellten Liste bekannter Stellen
(`vorab.md`, SHA-256 `b20d5f42248bc36a1de2638d28d5d03506434b82b12c0a678f00fa8e113c8042`).

Kurz: Das Verfahren findet die Stellen. Die Sätze, mit denen es den Stand der
Rechtsprechung zusammenfasst, halten dem Gegenlesen durch zwei andere Modellfamilien
überwiegend nicht ohne Einschränkung stand.

Nachtrag: Lauf 2 hat den Stand je Thema am Volltext neu bestimmt; von den 142
Befunden sind 70 behoben, 40 teilweise, 23 offen (`lauf-2/auszaehlung.md`).

## Zahlen

| Größe | Wert |
|---|---|
| Entscheidungen mit dem Gesetz im Text (Bundesgerichte, 2010 bis 2026) | 411, davon 384 Bundesarbeitsgericht |
| davon mit Leitsatz | 142 |
| Lesepakete, je ein Leser (Sonnet) | 21 |
| Meldungen | 177 (28 hoch, 109 mittel, 40 niedrig) |
| Zitate aus dem Gesetz, wörtlich bestätigt | 177 von 177 |
| Zitate aus Entscheidungen, wörtlich in der genannten Entscheidung | 442 von 442 |
| Themen nach Zusammenführung (Opus) | 61 (10 hoch, 42 mittel, 9 niedrig) |
| Themen mit geänderter Linie im Verlauf | 15, bei 6 liegen beide Stände im Bestand |
| Punkte der Vorab-Liste | 20, davon 9 Kern |
| davon gefunden, erste Lesung (Hauptsitzung) | 19 ganz, 1 zur Hälfte |
| davon gefunden, zweite Lesung (Gemini 4 Neon) | 16 ganz, 4 teilweise, keiner verfehlt |
| Themen nach dem Gegenlesen | 4 tragen, 47 tragen mit Einschränkung, 10 tragen nicht |
| Befunde der Gegenleser | 142 (25 schwer, 79 mittel, 38 leicht), 21 Themen mit schwerem Befund |

## Abgleich mit der Vorab-Liste

Erste Lesung durch die Hauptsitzung, zweite Lesung durch Gemini 4 Neon ohne Kenntnis
der ersten. Wo beide abweichen, stehen beide Urteile da.

| Vorab | Inhalt | Gefunden in | Erste Lesung | Zweite Lesung |
|---|---|---|---|---|
| V01 | Verfall nur nach Aufforderung und Hinweis | T28 | ja | ganz |
| V02 | 15 Monate bei Krankheit | T32 | ja | ganz |
| V03 | 15 Monate nur bei durchgehender Krankheit oder erfüllter Mitwirkung | T32 | ja | ganz |
| V04 | Verjährung des Urlaubs erst nach Hinweis | T27 | ja | ganz |
| V05 | Verjährung der Abgeltung | T39 | ja | ganz; die Zeile der Liste ist selbst zu pauschal |
| V06 | Abgeltung als reiner Geldanspruch | T33, T53 | ja | ganz |
| V07 | Abgeltung an die Erben | T35 | ja | ganz |
| V08 | Umrechnung der Werktage in Arbeitstage | T09 | ja | ganz |
| V09 | Wechsel von Vollzeit in Teilzeit | T09 nur die Rechnung nach Zeitabschnitten | zur Hälfte | teilweise |
| V10 | Kurzarbeit Null mindert den Urlaub | T01 | ja | ganz |
| V11 | Unbezahlter Sonderurlaub | T01 | ja | ganz, die ausdrückliche Aufgabe der Linie von 2014 fehlt |
| V12 | Freistellungsphase der Altersteilzeit | T01, T09 | ja | ganz |
| V13 | Urlaub entsteht auch bei Ruhen und Krankheit | T01 | ja | teilweise: der Verlauf stellt fortgeltendes Recht als Stand von 2014 dar |
| V14 | Quarantäne ist keine Erkrankung | T42 | ja | ganz; Zeile und Thema seit 17.09.2022 durch § 59 IfSG überholt |
| V15 | Beweislast bei Vorurlaub | T20 | ja | ganz |
| V16 | Beginn am 1. Juli, Ende am 30. Juni | T15, T17 | ja | ganz |
| V17 | Urlaubsgewährung durch Freistellung, Entgelt vorab | T22, T50 | ja | teilweise: die Unwiderruflichkeit der Freistellung fehlt |
| V18 | Übertragung von selbst | T31 | ja | ganz; T31 gibt aber den Stand vor 2019 wieder |
| V19 | Grenzen der Tarifparteien beim Urlaubsentgelt | T55, T03 | ja | teilweise: das Kürzungsverbot bei Kurzarbeit fehlt |
| V20 | Verzicht und Vergleich | T59 | ja | ganz |

Zu V09: Die Entscheidung (9 AZR 53/14 (F), E165) lag in fünf Paketen. Sie entscheidet
nach Randnummer 13 allein über tariflichen Mehrurlaub am Maßstab des Teilzeit- und
Befristungsgesetzes, nicht über das Urlaubsgesetz. Kein Leser hat sie gemeldet; nach
dem Leseauftrag war das richtig, die Zeile der Liste ist insoweit ungenau eingeordnet.

Die Vorab-Liste enthält selbst zwei Fehler: V05 erstreckt den späteren Verjährungsbeginn
auf alle Altfälle (dagegen E359 Rn. 64), V14 nennt die Regel im Präsens, obwohl seit dem
17.09.2022 § 59 Abs. 1 IfSG das Gegenteil anordnet (E379 Rn. 28).

## Gegenlesen durch zwei andere Modellfamilien

Am 12.12.2026 zwischen 11:15 und 11:30 Uhr. Auftrag: Fehler finden, jeden Befund mit
wörtlichem Zitat und Randnummer aus dem Volltext belegen (`gegenlesen/auftrag-themen.md`).
Die Gegenleser bekamen Themen, Meldungen, Belege, den Gesetzestext und die Volltexte
aller 188 genannten Entscheidungen, nicht aber diese Auszählung.

| Themen | Leser | Trägt | Mit Einschränkung | Trägt nicht | Befunde |
|---|---|---|---|---|---|
| T01 bis T20 | Gemini 4 Neon (hoch) | 1 | 15 | 4 | 57 |
| T21 bis T40 | Gemini 4 Neon (hoch) | 3 | 13 | 4 | 40 |
| T41 bis T61 | GPT-6.2 Sol (hoch) | 0 | 19 | 2 | 45 |

Den dritten Block hat GPT-6.2 Sol gelesen, weil das Kontingent von Neon nach drei
Läufen erschöpft war. Abgleich und Einzelfragen stammen von Neon.

Maschinell nachgeprüft: Alle 140 Zitate der Gegenleser zu den Themen und alle 20 zu den
Einzelfragen stehen wörtlich im Volltext der genannten Entscheidung; bei Neon stimmen
90 von 91 geprüften Randnummern. Sechs der 25 schweren Befunde hat die Hauptsitzung
selbst im Volltext nachgelesen (T05, T08, T25, T29, T31, T39), alle sechs treffen zu.
Die übrigen sind nur über das Zitat geprüft.

Alle Befunde: `gegenlesen/befunde.tsv`, je Thema: `gegenlesen/urteile.tsv`.

### Die vier Fehlerarten

1. **Stand zu weit oder veraltet (50 Befunde).** T31 gibt die Übertragung nach § 7
   Abs. 3 Satz 2 so wieder, wie sie bis 2017 galt; seit 2019 greift sie nur noch, wenn
   der Arbeitgeber seine Mitwirkung erfüllt hat (E258 Rn. 36). T29 führt den Ersatzurlaub
   als geltende Regel, obwohl seit 2019 schon der Verfall entfällt (E258 Rn. 42). T25
   behauptet das Gegenteil von E297 Rn. 32. T08 macht aus „kann Arbeitnehmer sein“
   (Leitsatz E368) einen unbedingten Anspruch. T47 schließt Überstundenvergütung pauschal
   aus, E411 Rn. 24 unterscheidet.
2. **Regel aus einem anderen Gesetz (mindestens 12 Themen).** Als Fund am Urlaubsgesetz
   geführt, obwohl die Regel im Sozialgesetzbuch IX (T04), Betriebsverfassungsgesetz
   (T05), Bürgerlichen Gesetzbuch (T07, T27, T37, T39), Mutterschutz- und Elternzeitrecht
   (T11, T26), Arbeitnehmerüberlassungsgesetz (T45), in der Insolvenzordnung (T38),
   Zivilprozessordnung (T23) oder im Tarifvertragsgesetz (T58) steht.
3. **Einzelmeldung verzerrt das Zitat (28 Befunde).** Die Zusammenfassung geht weiter
   als die Entscheidung, oder das Zitat ist echt, aber sinnentstellend gekürzt: p1-1#6
   zitiert aus E077 Rn. 30 „dient die Arbeitsbefreiung … dem Erholungszweck“; der Satz
   beginnt mit „Ebenso wenig wie“. Die Zitatprüfung bestätigt solche Zitate, weil sie
   zeichengenau im Text stehen.
4. **Wende fehlt oder ist falsch beschrieben (20 Befunde).** T01 nennt die ausdrückliche
   Aufgabe der Linie von 2014 nicht (E268 Rn. 20) und lässt tarifliche Kürzungen bei
   krankheitsbedingtem Ruhen als heute zulässig erscheinen (dagegen E268 Rn. 37).

### Die offenen Einzelfragen

- **E360 in T53 und T56:** kein Widerspruch. Der Abgeltungsanspruch kann tariflichen
  Ausschlussfristen unterliegen (Rn. 67); die Unabdingbarkeit begrenzt nur, wann die
  Frist zu laufen beginnt (Rn. 68 bis 75). T56 reißt Rn. 72 aus dem Zusammenhang.
- **Sonderurlaub:** Das Gericht hat die Linie von 2014 im Jahr 2019 ausdrücklich
  aufgegeben (E268 Rn. 20 und 34, gleichlautend E267). Der Anspruch entsteht weiter dem
  Grunde nach (Rn. 21), berechnet sich aber mit null Arbeitstagen.
- **T45 Leiharbeit:** kein überholter Wortlaut, die Regel folgt aus dem
  Gleichstellungsgebot des Arbeitnehmerüberlassungsgesetzes.
- **T13 Feiertage:** Der Stand stimmt im Kern. Das Gericht begründet ihn als ständige
  Auslegung, nicht gegen den Wortlaut; „Wortlaut überholt, hoch“ ist überzogen.

### Was im Bestand fehlt

Nach eigenem Wissen von Neon, nicht an der Quelle geprüft: mehrere Urteile des
Europäischen Gerichtshofs, die das Urlaubsrecht prägen und in den Entscheidungen der
Bundesgerichte nur mittelbar auftauchen (C-385/17 Hein, C-539/12 Lock, C-219/14
Greenfield, C-214/16 King, C-218/22 Comune di Copertino, C-762/18 und C-37/19,
C-178/15 Sobczyszyn).

## Was über die Liste hinausgeht

42 der 61 Themen stehen nicht auf der Vorab-Liste. Von den vier Themen ohne jeden
Befund gehören drei dazu (T18 Bruchteile von Urlaubstagen, T24 zusammenhängender
Urlaub, T34 Höhe der Abgeltung). Von den Themen mit Gewicht `hoch` bleibt:

- T08: Fremdgeschäftsführer können unter das Gesetz fallen (2023), abhängig vom Einzelfall.
- T14: Zwei Arbeitsverhältnisse mit kurzer Unterbrechung gelten als Einheit (nur leichte Befunde).
- T56: Unabdingbarkeit nicht genannter Vorschriften, richtig nur zusammen mit T53.
- T13 und T45 sind zu hoch eingestuft, siehe oben.

Niemand mit juristischer Ausbildung hat die Themen gelesen.

## Folgerungen für das Verfahren

- Die Zitatprüfung sichert die Fundstelle, nicht die Aussage, und sie erkennt keine
  Kürzung, die den Sinn umkehrt. Ein Zitat sollte den ganzen Satz umfassen.
- Pakete, die nach Zeit geschnitten sind, liefern überholte Stände. Die Ordnung nach
  Datum hat das beim Tod des Arbeitnehmers (T35) berichtigt, bei T29 und T31 nicht.
- Der Satz zum Stand muss an der jüngsten Entscheidung im Volltext geprüft werden,
  nicht aus den Auszügen zusammengesetzt.
- Vor der Meldung ist zu prüfen, ob die Regel überhaupt aus dem untersuchten Gesetz
  stammt.
- Was das Verfahren heute liefert, ist eine Fundstellenkarte: Paragraf, Frage,
  Entscheidungen. Ein Satz zum geltenden Recht ist es erst nach dem Gegenlesen.

## Grenzen dieses Versuchs

- Das Urlaubsgesetz ist der leichte Fall: Seine Rechtsprechung steht in jedem
  Lehrbuch, die Modelle kennen sie aus dem Training.
- Vorab-Liste und Leser stammen aus derselben Modellfamilie. Die Liste entstand
  gleichzeitig mit dem Lauf (fertig 01:15 Uhr), ohne Einblick in dessen Dateien,
  nicht davor.
- Die Gegenleser sollten Fehler finden und lasen streng; „trägt mit Einschränkung“
  reicht von einer fehlenden Nuance bis zu einem falschen Halbsatz. Zwei Modelle,
  je Thema nur eines, kein Jurist. Ihre Urteile sind Befunde, keine Entscheidung.
- Bestand: nur veröffentlichte Entscheidungen der Bundesgerichte ab 2010 aus dem
  Portal des Bundes (Testphase). Europäischer Gerichtshof und Landesarbeitsgerichte
  fehlen. Die Vollständigkeit gegenüber rechtsprechung-im-internet.de ist nicht geprüft.
- Je Entscheidung lagen den Lesern nur Leitsatz und zwei bis drei Randnummern vor.
