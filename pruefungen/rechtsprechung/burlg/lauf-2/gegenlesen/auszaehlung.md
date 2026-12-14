# Lauf 2, fremdes Gegenlesen durch GPT-6.3 Astra (12. und 14.12.2026)

Alle 74 Themen sind gelesen: 36 am 12.12. (T09 bis T32, T40a bis T46), 38 am 14.12.
(T01a bis T08, T33 bis T39, T47a bis T61b).

## Kurzfazit

Lauf 2 hält dem fremden Leser nicht besser stand als Lauf 1, gemessen am Urteil je
Thema: 4 Themen tragen, 63 tragen mit Einschränkung, 7 tragen nicht. Der interne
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
  nach Paragrafen, damit Themen derselben Gesetzesstelle nebeneinanderliegen
  (`astra-T01-T08.md` bis `astra-T55-T61.md`), je rund fünf Minuten und 180.000 bis
  190.000 Tokens.
- Zitate der Befunde maschinell am Volltext geprüft (`befunde.tsv`, Spalte
  `zitatpruefung`).

## Zahlen

| | Themen | trägt | mit Einschränkung | trägt nicht | Befunde | davon schwer |
| --- | --- | --- | --- | --- | --- | --- |
| Lauf 2, Astra | 74 | 4 | 63 | 7 | 352 | 100 |
| Lauf 1, Gemini 4 Neon und GPT-6.2 Sol | 61 | 4 | 47 | 10 | 142 | 25 |

Die Zeilen sind nicht gleich gemessen: anderer Leser, anderer Auftrag (Lauf 2 hat
einzeln belegte Sätze und das neue Feld „Offen“, beides eigene Prüfpunkte), mehr
prüfbare Aussagen je Thema. Die Befundzahlen lassen sich deshalb nicht gegeneinander
aufrechnen; vergleichbar ist am ehesten das Urteil je Thema.

Nach Prüfpunkt:

| Punkt | Befunde | schwer | mittel | leicht |
| --- | --- | --- | --- | --- |
| Stand (unvollständig, veraltet, Grenze fehlt) | 115 | 32 | 73 | 10 |
| Offen (behauptete Lücke besteht nicht) | 99 | 33 | 49 | 17 |
| Satz (sagt mehr als der Beleg) | 59 | 21 | 33 | 5 |
| Zuschnitt | 28 | 3 | 16 | 9 |
| Verlauf (Wende fehlt oder falsch) | 27 | 6 | 17 | 4 |
| Fund, Klasse, Gewicht | 24 | 5 | 17 | 2 |

- Trägt: T07, T14, T38a, T52a. Trägt nicht: T06, T15, T22b, T27, T30, T43a, T45.
- 29 Themen ohne schweren Befund; ohne das Feld „Offen“ gerechnet 36.
- Fund ja oder nein macht im Urteil kaum einen Unterschied: 44 Funde (2 tragen, 39
  mit Einschränkung, 3 nicht), 30 Themen ohne Fund (2 tragen, 24 mit Einschränkung,
  4 nicht).
- Die 12 Funde mit Gewicht „hoch“ tragen alle nur mit Einschränkung; vier davon ohne
  schweren Befund (T28, T47b, T55a, T56).
- Von den 18 Ausgangsthemen, die der interne Abgleich ohne Rest sah, bestätigt Astra
  zwei ganz; aus ihnen stammen 23 Themen von Lauf 2: 2 tragen, 19 mit Einschränkung,
  2 nicht.

## Zitate der Befunde

349 Befunde nennen ein Zitat: 322 stehen wörtlich in der genannten Randnummer. Bei 17
steht jeder Satz wörtlich im Volltext, aber nicht zusammenhängend (zwei Randnummern,
ausgelassener Zwischensatz). Bei 10 weicht mindestens ein Satz ab (fehlendes Wort,
gekürzte Fundstelle); in der Stichprobe war keines sinnverändernd. 3 Befunde stützen
sich gekennzeichnet auf eigenes Wissen (Inkrafttreten § 59 IfSG, AÜG-Reform 2017, ein
Urteil des Europäischen Gerichtshofs zur Leiharbeit); sie sind nicht nachgeprüft.

## Stichprobe (von der Hauptsitzung gelesen)

Zwölf zufällig gezogene schwere Befunde (sieben am 12.12., fünf am 14.12.), je
betroffener Satz gegen das Zitat gelesen: alle zwölf sind in der Sache berechtigt.
Bei etwa fünf ist „schwer“ hoch gegriffen (zum Beispiel T17 Aufrundung, T45 fehlende
Voraussetzung in einem Thema ohne Fund, T04, wo die Einschränkung im Nachbarsatz
steht, T06 Zuschnitt). Sechs der zwölf betreffen das Feld „Offen“. Zwei bestätigen
bekannte Schwächen: T22b fehlt die Wende aus E386 Rn. 31 („hält der Senat daran nicht
fest“), T43a stützt die Leistungsfreiheit weiter auf E142, dessen Begründung der
Senat 2022 aufgegeben hat. Die Stichprobe ist klein und ersetzt keinen Juristen.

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

- Ein einziger Leser je Thema; kein zweiter fremder Leser, kein Jurist.
- Die Befunde sind bis auf die Stichprobe nicht nachgeprüft; ihre Zitate stehen an
  der Stelle, ob der Schluss daraus trägt, hat niemand geprüft.
- `lauf-2/themen.json` ist nicht berichtigt.
