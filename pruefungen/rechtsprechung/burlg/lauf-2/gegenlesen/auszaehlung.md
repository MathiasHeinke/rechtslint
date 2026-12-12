# Lauf 2, fremdes Gegenlesen durch GPT-6.3 Astra (12.12.2026)

Stand: 36 von 74 Themen gelesen (T09 bis T32 und T40a bis T46), 38 stehen aus
(T01a bis T08, T33 bis T39, T47a bis T61b). Der Lauf hat nach vier von acht Blöcken
das Fünf-Stunden-Kontingent des OpenAI-Kontos aufgebraucht; die übrigen vier Blöcke
kamen nicht mehr durch.

## Kurzfazit

Lauf 2 hält dem fremden Leser nicht besser stand als Lauf 1, gemessen am Urteil je
Thema: 1 Thema trägt, 29 tragen mit Einschränkung, 6 tragen nicht. Der interne
Abgleich („70 von 142 Befunden behoben“) hat gestimmt, soweit er reicht, aber er hat
nur die alten Fehler nachgezählt. Der fremde Leser findet neue, vor allem an drei
Stellen: Sätze unter „Stand“, denen eine wesentliche Einschränkung fehlt; das Feld
„Offen“, das Lücken behauptet, die der Bestand füllt; Sätze, die weiter gehen als ihr
Beleg. Die Belegprüfung (585 von 585) sichert die Fundstelle, nicht die Aussage.

## Aufbau

- Material: `gegenlesematerial.py` (Gesetz, Bestandsliste, 411 Volltexte mit
  Randnummern, je Thema die Fassung aus `themen.json`). Auftrag: `auftrag.md`, sechs
  Prüfpunkte, eigene Schlüsse des Verfahrens nicht mitgegeben.
- Leser: GPT-6.3 Astra, Denkstufe hoch, über `codex exec`, nur lesend. Acht Blöcke
  nach Paragrafen, damit Themen derselben Gesetzesstelle nebeneinanderliegen; vier
  Blöcke gelesen (`astra-T09-T15.md`, `astra-T16-T24.md`, `astra-T25-T32.md`,
  `astra-T40-T46.md`), je rund fünf Minuten und 180.000 bis 190.000 Tokens.
- Zitate der Befunde maschinell am Volltext geprüft (`befunde.tsv`, Spalte
  `zitatpruefung`).

## Zahlen (36 Themen)

| | Themen | trägt | mit Einschränkung | trägt nicht | Befunde | davon schwer |
| --- | --- | --- | --- | --- | --- | --- |
| Lauf 2, Astra | 36 | 1 | 29 | 6 | 171 | 49 |
| Lauf 1, dieselben 31 Ausgangsthemen (Gemini 4 Neon, GPT-6.2 Sol) | 31 | 2 | 24 | 5 | 74 | 12 |

Die Zeilen sind nicht gleich gemessen: anderer Leser, anderer Auftrag (Lauf 2 hat
einzeln belegte Sätze und das neue Feld „Offen“, beides eigene Prüfpunkte), mehr
prüfbare Aussagen je Thema. Die Befundzahlen lassen sich deshalb nicht gegeneinander
aufrechnen; vergleichbar ist am ehesten das Urteil je Thema.

Nach Prüfpunkt:

| Punkt | Befunde | schwer | mittel | leicht |
| --- | --- | --- | --- | --- |
| Stand (unvollständig, veraltet, Grenze fehlt) | 50 | 15 | 32 | 3 |
| Offen (behauptete Lücke besteht nicht) | 48 | 14 | 25 | 9 |
| Satz (sagt mehr als der Beleg) | 31 | 12 | 17 | 2 |
| Verlauf (Wende fehlt oder falsch) | 16 | 4 | 10 | 2 |
| Zuschnitt | 15 | 1 | 8 | 6 |
| Fund, Klasse, Gewicht | 11 | 3 | 6 | 2 |

- Trägt: T14. Trägt nicht: T15, T22b, T27, T30, T43a, T45.
- 15 Themen ohne schweren Befund; ohne das Feld „Offen“ gerechnet 18.
- Von den 8 Ausgangsthemen, die der interne Abgleich ohne Rest sah (T14, T18, T21,
  T22, T23, T25, T41, T45), bestätigt Astra nur T14 ganz; T22b und T45 tragen nicht.
- Fund ja oder nein macht im Urteil kaum einen Unterschied: 19 Funde (1 trägt, 15 mit
  Einschränkung, 3 nicht), 17 Themen ohne Fund (14 mit Einschränkung, 3 nicht).

## Zitate der Befunde

168 Befunde nennen ein Zitat: 159 stehen wörtlich in der genannten Randnummer, 9
weichen ab (Zitat über zwei Randnummern, ein ausgelassener Zwischensatz oder ein
fehlendes Wort; keines in der Stichprobe sinnverändernd). 3 Befunde stützen sich
gekennzeichnet auf eigenes Wissen (Inkrafttreten § 59 IfSG, AÜG-Reform 2017, ein
Urteil des Europäischen Gerichtshofs zur Leiharbeit); sie sind nicht nachgeprüft.

## Stichprobe (von der Hauptsitzung gelesen)

Sieben zufällig gezogene schwere Befunde, je betroffener Satz gegen das Zitat
gelesen: alle sieben sind in der Sache berechtigt. Bei etwa drei von sieben ist
„schwer“ hoch gegriffen (T17 Aufrundung, T45 fehlende Voraussetzung in einem Thema
ohne Fund, T43a „Offen“). Zwei bestätigen bekannte Schwächen: T22b fehlt die Wende
aus E386 Rn. 31 („hält der Senat daran nicht fest“), T43a stützt die
Leistungsfreiheit weiter auf E142, dessen Begründung der Senat 2022 aufgegeben hat.
Die Stichprobe ist klein und ersetzt keinen Juristen.

## Was daraus für das Verfahren folgt

1. „Offen“ darf nur sagen, was in der Akte fehlt, nie was „der Bestand“ nicht
   entscheidet; oder das Feld wird gegen den ganzen Bestand geprüft. Es ist der
   zweitgrößte Fehlerort und kostet nichts, wenn man es streicht.
2. Der Leser sieht die jüngsten drei Entscheidungen des Themas, aber nicht die
   Entscheidungen derselben Gesetzesstelle aus Nachbarthemen. Daher fehlende Grenzen
   (zum Beispiel T31 ohne die Krankheitsausnahme, die T32 hat).
3. Wendesignale greifen nur, wenn die aufgebende Randnummer ein Aktenzeichen des
   Themas nennt. E386 Rn. 31 nennt ältere Entscheidungen außerhalb des Themas.
4. Ein zweiter Durchgang je Thema mit dem Auftrag „Was fehlt diesem Stand?“ am
   Bestand wäre der direkte Weg; er kostet etwa so viel wie das Gegenlesen selbst.

## Grenzen

- 38 Themen sind nicht gegengelesen.
- Ein einziger Leser je Thema; kein zweiter fremder Leser, kein Jurist.
- Die Befunde sind bis auf die Stichprobe nicht nachgeprüft; ihre Zitate stehen an
  der Stelle, ob der Schluss daraus trägt, hat niemand geprüft.
- `lauf-2/themen.json` ist nicht berichtigt.
