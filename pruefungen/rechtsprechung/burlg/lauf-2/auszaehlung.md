# Auszählung: Bundesurlaubsgesetz, Lauf 2 (12.12.2026)

Frage: Werden die Sätze zum Stand der Rechtsprechung verlässlicher, wenn ein Leser
je Thema die jüngsten Entscheidungen im Volltext bekommt und jeden Satz einzeln mit
einem ganzen, wörtlichen Satz belegen muss? Gemessen wird an den 142 Befunden, die
zwei andere Modellfamilien an Lauf 1 notiert haben (`../gegenlesen/befunde.tsv`).
Die Leser von Lauf 2 kannten diese Befunde nicht.

Kurz: Ja, deutlich, aber nicht vollständig. 70 Befunde sind behoben, 40 teilweise,
23 stehen weiter, 9 entfallen. Von den 25 schweren Befunden stehen noch 2. Am
schwächsten bleibt die Geschichte der Rechtsprechung (Wenden). Fremd gegengelesen
ist Lauf 2 zur Hälfte (`gegenlesen/auszaehlung.md`): Der fremde Leser findet neue
Fehler, die dieser Abgleich nicht sehen konnte. Kein Jurist hat gelesen.

## Was anders ist

| | Lauf 1 | Lauf 2 |
| --- | --- | --- |
| Vorlage des Lesers | Leitsatz und zwei bis drei Randnummern je Entscheidung, nach Zeit in Pakete geschnitten | Akte je Thema: jüngste drei Entscheidungen mit Gründen, Belegstellen der älteren, Wendesignale, spätere Bezugnahmen, jüngere Fundstellen derselben Gesetzesstelle (`akten.py`) |
| Satz zum Stand | ein Absatz, aus den Meldungen zusammengesetzt | einzelne Sätze, jeder mit Kennung, Randnummer und Zitat (`auftrag-stand.md`) |
| Zitat | bis 300 Zeichen, beliebiger Ausschnitt | ganzer Satz, bis 600 Zeichen |
| Prüfung | Zitat steht irgendwo im Auszug | Zitat steht in der genannten Randnummer, Satzanfang und Satzende geprüft (`standpruefen.py`) |
| Herkunft der Regel | nicht gefragt | `fund` ja oder nein, mit Rechtsgrundlage |

## Zahlen

| | |
| --- | --- |
| Themen | 74 (aus 61; zwölf nach Rechtsfragen geteilt) |
| davon Fund am Gesetz | 44 |
| davon kein Fund (Regel stammt aus einem anderen Gesetz oder folgt schon aus dem Wortlaut) | 30 |
| Sätze | 327 zum Stand, 218 zu Grenzen, 40 zum Verlauf |
| Belege wörtlich in der genannten Randnummer und ganzer Satz | 585 von 585 |
| zum Vergleich Lauf 1: Belegzitate, die ganze Sätze waren | 332 von 442 in einer Randnummer gefundenen |
| Funde nach Klasse | Lücke gefüllt 20, Begriff ausgelegt 13, Wortlaut überholt 11 |
| Funde nach Gewicht | hoch 12, mittel 31, niedrig 1 |

## Abgleich mit den Befunden an Lauf 1

Je Befund geprüft, ob er die neue Fassung noch trifft (`befundabgleich.tsv`, Auftrag
streng: im Zweifel nicht „behoben“).

| | Befunde | behoben | teilweise | offen | entfällt |
| --- | --- | --- | --- | --- | --- |
| alle | 142 | 70 | 40 | 23 | 9 |
| schwer | 25 | 15 | 7 | 2 | 1 |
| mittel | 79 | 40 | 21 | 13 | 5 |
| leicht | 38 | 15 | 12 | 8 | 3 |
| Stand | 50 | 28 | 16 | 6 | 0 |
| Klasse | 30 | 20 | 3 | 7 | 0 |
| Meldung | 28 | 10 | 8 | 2 | 8 |
| Verlauf | 20 | 6 | 8 | 6 | 0 |
| Zuschnitt | 9 | 4 | 3 | 1 | 1 |
| Gewicht | 5 | 2 | 2 | 1 | 0 |

Von 58 Themen mit Befund sind 18 ohne Rest. 19 Themen tragen noch mindestens einen
offenen Befund: T03, T06, T12, T15, T16, T17, T19, T26, T27, T30, T31, T36, T43, T50,
T51, T53, T54, T57, T60. Die zwei schweren offenen: T30 (Vorgriff und vorsorgliche
Freistellung weiter vermengt) und T43 (Leistungsfreiheit bei fehlender Initiative
des Arbeitnehmers weiter nach einer Entscheidung von 2014).

Die drei Fehler, an denen Lauf 1 gezeigt wurde:

- sinnentstellend gekürztes Zitat (T05): behoben, das Thema ist jetzt „kein Fund“.
- aus „kann“ wurde „hat Anspruch“ (T08): behoben.
- Stand von 2017 statt der Regel seit 2019 (T31): Stand behoben, die Wende fehlt weiter.

## Was weiter nicht stimmt

- **Wenden.** Unter `verlauf` steht eine Wende nur, wenn eine Randnummer der Akte sie
  ausspricht. Bei T31 liegt die Entscheidung von 2019 nicht in der Akte, weil sechs
  jüngere zur selben Stelle sie verdrängen; bei T20, T53 und T57 fehlt die Geschichte
  ebenfalls. Der Stand ist dann aktuell, aber der Leser erfährt nicht, dass er neu ist.
- **Die Akte ist nicht der Bestand.** Zwei Themen sagen unter `offen`, es gebe keine
  jüngere Entscheidung, obwohl der Bestand eine hat (T13: E403; T42: E344). `offen`
  darf nur sagen, was die Akte nicht enthält.
- **Der Satz sagt mehr als das Zitat.** Die Prüfung sichert Wortlaut, Ort und
  Satzgrenze, nicht den Schluss vom Zitat auf den Satz. Der Abgleich nennt dafür drei
  neue Fälle (T08, T17, T29).
- **Themen widersprechen einander.** T06 und T27 beschreiben denselben
  Verjährungsbeginn verschieden, T03 und T46 stufen dieselbe Randnummer verschieden
  ein. Neun solcher Hinweise stehen in `neue-fehler.tsv`; keiner ist nachgeprüft.
- **Fund oder kein Fund ist eine Wertung.** Mehrere Leser nennen ihre Einordnung
  selbst einen Grenzfall (T07, T27, T42, T48, T49b, T51, T55a).

## Grenzen

- Den Abgleich hat dieselbe Modellfamilie gelesen, die Lauf 2 geschrieben hat (Leser
  Sonnet, Abgleich Opus), nur anhand von alter Fassung, Befund und neuer Fassung, ohne
  Volltext. Die schweren Befunde zu T05, T08 und T31 sind von Hand nachgelesen, die
  übrigen nicht.
- Fremdes Gegenlesen von Lauf 2: 36 von 74 Themen durch GPT-6.3 Astra, Ergebnis in
  `gegenlesen/auszaehlung.md`; der Rest steht aus (Kontingent).
- Der Abgleich misst, ob alte Fehler weg sind. Neue Fehler findet er nur nebenbei.
- Kein Jurist hat gelesen. Europäischer Gerichtshof und Landesarbeitsgerichte fehlen
  im Bestand wie in Lauf 1.
