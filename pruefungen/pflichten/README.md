# Strang H: Pflichteninventar

Probe vom 10.12.2026. Frage: Was verlangt das Recht von wem? Die Stränge A bis E prüfen die Form der Gesetze
(Verweise, Altlasten, Verschachtelung, Grenzwerte). Hier wird zum ersten Mal der Inhalt gelesen, aber nur unter einem
Gesichtspunkt: Pflichten und Verfahrensschritte. Das ist die Brücke zu den Vorschlägen. Wer streichen will, muss
erst wissen, was verlangt wird.

Das Inventar ist keine Fehlerliste. Keine Zeile ist ein Befund. Kein Rechtsrat.

## Aufruf

```bash
python3 lesen.py bund/estg bund/bbaug …      # liest portionsweise, legt jede Antwort in cache/ ab
python3 auswerten.py                         # uebersicht.md, zaehlung.tsv, lebenslage-bau.md
python3 gegenlesen.py --portionen 14 bund/…  # zweite Lesung durch Gemini, Vergleich
```

Gelesen wird über `claude -p` (Sonnet 5.5, Abo), ohne Werkzeuge und ohne Nutzer-Einstellungen, mit festem
JSON-Schema. Nur Standardbibliothek. `cache/` ist nicht im Git; ein zweiter Lauf liest nur, was fehlt.

## Dateien

| Datei | Inhalt | Art |
| --- | --- | --- |
| `auftrag.md` | Leseauftrag: was eine Zeile bekommt, was nicht, Felder, Beispiele | Handarbeit |
| `lesen.py` | Portionen aus ganzen Absätzen (rund 1.800 Wörter), Aufruf, Zitatprüfung | Skript |
| `inventar/<gesetz>.jsonl` | eine Zeile je Pflicht, Kennung `P-<gesetz>-<nr>` | erzeugt |
| `inventar/<gesetz>.abgelehnt.jsonl` | Zeilen, deren Zitat nicht im Normtext steht | erzeugt |
| `inventar/laeufe.tsv` | Verbrauch je Portion | erzeugt |
| `uebersicht.md`, `zaehlung.tsv` | Zählung je Gesetz, Art, Adressat, Form | erzeugt |
| `lebenslage-bau.md` | Pflichten je Schritt der Fallstudie Bauvorhaben (Strang C) | erzeugt |
| `stichprobe-hauptsitzung.tsv` | 40 Zufallszeilen, von der Hauptsitzung gegen den Normtext gelesen | Handarbeit |
| `gegenlesen/` | zweite Lesung durch eine andere Modellfamilie, Vergleich Zeile für Zeile | erzeugt |

## Felder

`ort`, `absatz`, `wer` (buerger, unternehmen, jeder, behoerde, gemeinde, dritte), `wer_text` (Bezeichnung im
Gesetz), `art` (13 Werte von genehmigung bis bekanntmachung), `was` (ein schlichter Satz), `gegenueber`, `frist`
(in den Worten des Gesetzes), `form` (Liste) und `zitat`. Das Zitat ist die Stelle, die die Pflicht anordnet, Wort
für Wort. `lesen.py` prüft es gegen den Text der Norm (ohne Leerraum und Satznummern) und verwirft jede Zeile, deren
Zitat dort nicht steht. Das schützt vor erfundenen Stellen, nicht vor falscher Einordnung.

Gezählt werden vier Dinge: Pflichten Privater, Genehmigungsvorbehalte, Antragserfordernisse und Verfahrensschritte
von Behörden und Gemeinden. Nicht gezählt werden Rechenregeln, Begriffsbestimmungen, Ermächtigungen, bloße
Befugnisse und Bußgeldtatbestände.

## Umfang und Verbrauch der Probe

17 Gesetze der beiden Fallstudien: EStG, EStDV, AO, SolZG; BauGB, BauNVO, BImSchG, 4. und 9. BImSchV, UVPG, BNatSchG,
WHG, GEG, VwVfG, ROG, EEG, WindBG. 358 Portionen, rund 638.000 Wörter, kein Aufruf fehlgeschlagen. Laufzeit knapp
zehn Minuten bei acht Aufrufen nebeneinander.

Verbrauch laut `inventar/laeufe.tsv`: 4,9 Mio. Token Eingabe (davon 2,2 Mio. aus dem Zwischenspeicher des
Anbieters) und 0,66 Mio. Token Ausgabe. Je Aufruf kommen rund 8.000 Token Auftrag und Schema auf rund 4.000 Token
Gesetzestext. Größere Portionen würden den Anteil senken; ob die Genauigkeit dann hält, ist nicht gemessen.

Hochgerechnet auf das ganze Bundesrecht (21 Mio. Wörter, Faktor 33): rund 160 Mio. Token Eingabe und 22 Mio. Token
Ausgabe, bei gleichem Zuschnitt gut fünf Stunden Laufzeit. Wie viel Wochenkontingent das ist, ist nicht gemessen:
Vor dem Lauf wurde der Zählerstand nicht abgelesen.

## Ergebnis

Zahlen in `uebersicht.md`. Eine Lesung, Zitat geprüft.

- 2.847 Zeilen in 16 Gesetzen (die BauNVO enthält keine), 10 weitere wegen nicht auffindbaren Zitats verworfen.
- 1.533 treffen Private, 1.247 Behörden und Gemeinden, 67 Dritte.
- Steuerrecht (EStG, EStDV, AO, SolZG): 1.105 Zeilen, 738 davon Private. Bau- und Umweltrecht: 1.742 Zeilen, 795
  davon Private.
- Dichte: 4,7 Zeilen je 1.000 Wörter. Am dichtesten 9. BImSchV (7,1), VwVfG (7,0), WindBG (6,9), BImSchG (6,1).
- Fristen: 914 Zeilen nennen eine. Von 344 Entscheidungspflichten der Behörden und Gemeinden nennen 118 eine Frist,
  75 davon eine bezifferte. Von 1.533 Pflichten Privater nennen 529 eine.
- Form: 252 Zeilen nennen einen elektronischen Weg, 146 Schriftform, 95 einen amtlichen Vordruck oder Datensatz.
  79 Pflichten Privater verlangen Papier oder Anwesenheit und nennen keinen elektronischen Weg.

Vergleichsmaßstab fehlt: Das Statistische Bundesamt führt Informationspflichten in einer eigenen Datenbank. Der
Abgleich ist nicht gemacht.

## Wie genau

**Eigene Lesung.** 40 Zufallszeilen (Seed 20261210), von der Hauptsitzung (Fable 5.2) gelesen, fünf Zweifelsfälle
am Normtext nachgeschlagen: 34 echt, 5 Grenzfälle, 1 mit falschem Adressaten (`stichprobe-hauptsitzung.tsv`). Die
Grenzfälle sind Zeilen, die eher Rechen- oder Verfahrensregel sind als eigene Pflicht, und eine Zeile, deren Zitat
nur ein Verweis ist („§ 31a Absatz 2 ist entsprechend anzuwenden“). Leser und Prüfer stammen aus derselben
Modellfamilie; das ist eine Plausibilitätsprobe, kein Gegenlesen.

**Zweite Lesung.** Siehe `gegenlesen/zusammenfassung.json` und den Abschnitt am Ende dieser Datei.

**Bekannte Schwächen.**

- Vollständigkeit ist nicht gemessen. Die Stichprobe prüft nur, ob vorhandene Zeilen stimmen, nicht, was fehlt. Das
  misst erst die zweite Lesung.
- Der Zuschnitt schwankt: Eine Pflicht mit vier Sätzen wird einmal eine Zeile, einmal vier.
- `jeder` ist weit. Der Steuerpflichtige, der Bauherr und der Antragsteller können Bürger oder Unternehmen sein. Eine
  Aussage „so viele Pflichten treffen Unternehmen“ trägt das Inventar noch nicht.
- Textform stand im Auftrag unter `schriftlich`. Textform genügt eine E-Mail. `lesen.py` trennt das nachträglich,
  wenn das Zitat nur „Textform“ nennt (6 Zeilen).
- Wer das EEG, das BauGB und die AO in der Tabelle sucht: Die Abkürzungen stammen aus der Quelle („EEG 2014“,
  „BBauG“, „AO 1977“) und meinen die geltenden Fassungen.
- Landesrecht, Verwaltungsvorschriften, technische Regeln und Satzungen fehlen. In der Lebenslage Bau steht der
  Schritt „Bauantrag“ deshalb mit null Pflichten da: Er liegt in der Landesbauordnung.
- Das Inventar sagt nichts über Aufwand in Stunden oder Euro und nichts darüber, ob eine Pflicht sinnvoll ist.

## Zweite Lesung durch eine andere Modellfamilie

`gegenlesen.py` zog 14 Portionen zufällig (Seed 20261210, 34.073 Wörter) und ließ sie mit demselben Auftrag von
Gemini 4 Neon (high) lesen, ohne die erste Lesung zu zeigen. Zwei Portionen (Inhaltsübersicht BauGB, Anlage 1 UVPG)
ergaben bei beiden Lesern keine Zeile. Zwei Zeilen gelten als dieselbe, wenn sie dieselbe Norm nennen und ihre
Zitate ein Stück von mindestens 25 Zeichen teilen. Zahlen aus `gegenlesen/zusammenfassung.json`, Zeilen in
`gegenlesen/vergleich.tsv`.

| | Zeilen |
| --- | ---: |
| von beiden gefunden | 90 |
| nur erste Lesung (Sonnet 5.5) | 6 |
| nur zweite Lesung (Gemini 4 Neon) | 53 |
| Zitate der zweiten Lesung, die nicht im Text stehen | 0 |

Bei den 90 gemeinsamen Zeilen stimmen überein: die Art in 70 Fällen (78 %), der Adressat in 75 (83 %), die Form in
84 (93 %). Beim Adressaten wechseln die Leser vor allem zwischen `jeder` und `unternehmen`.

**Was das heißt.** Die erste Lesung ist treffsicher, aber unvollständig. Sie fand 96 der 149 Zeilen, die mindestens
ein Leser fand (64 %), die zweite 143 (96 %). Die Hauptsitzung hat die 53 Zeilen gelesen, die nur Gemini fand:

- 35 betreffen Behörden und Gemeinden, vor allem Vollstreckung und Arrest (§§ 318 bis 332 AO), den Inhalt des
  Bebauungsplans (§ 9 BauGB) und Berichte an den Bundestag. Ein Teil davon liegt am Rand dessen, was der Auftrag
  zählen will (Planinhalt, Berichtspflichten der Regierung).
- 18 betreffen Private. Mindestens sechs sind klare Pflichten, die der ersten Lesung fehlen: Aufzeichnungen so
  führen, dass ihr Zweck erreicht wird (§ 145 Abs. 2 AO); monatliche Meldung der Wasserstoffmengen an das
  Hauptzollamt (§ 37j Abs. 4 BImSchG); Steuerabzug auch bei anderen Einkunftsarten (§ 43 Abs. 4 EStG);
  Verlustübertrag durch die auszahlende Stelle (§ 43a Abs. 3 EStG); Sanierung eines Gewässerschadens (§ 90 Abs. 2
  WHG); Anforderungen an das Gebäude (§ 10 Abs. 2 GEG, anderer Satz derselben Pflicht). Zwei weitere sind dieselbe
  Stelle wie eine Zeile der ersten Lesung mit anderem Zitat (§ 100 Abs. 18 EEG, § 43a Abs. 4 EStG). Der Rest sind
  Rechte anderer („kann verlangen“) und Tatbestandsmerkmale („nachweislich“).

Die Zahlen in „Ergebnis“ sind deshalb **Untergrenzen**, bei Behörden und Gemeinden deutlicher als bei Privaten. Für
den Lauf durch das ganze Bundesrecht folgt: nicht mit einer Lesung von Sonnet allein. Zur Wahl stehen Gemini als
Leser, zwei Leser mit Vereinigung der Zeilen, oder ein geschärfter Auftrag mit erneutem Vergleich. Welche Lösung
trägt, ist nicht gemessen.

## Vergleich der Leser vor dem vollen Lauf

`vergleich.py` liest dieselben 14 Zufallsportionen (34.073 Wörter) in sieben Varianten. Verglichen wird je
anordnendem Satz (Norm, Absatz, Satz), nicht je Zeile: Zwei Leser, die denselben Satz mit verschiedenem Zitat
belegen, zählen als einig. Alle 201 Sätze, die irgendein Leser nennt, gingen ohne Leserangabe und gemischt an
Grok 4.7 (xAI), das je Satz nach `auftrag-2.md` urteilte: 154 ja, 47 nein, kein Grenzfall
(`vergleich/urteile-grok.json`). 22 dieser Urteile hat die Hauptsitzung gelesen und teilt alle.

`auftrag-2.md` ist der geschärfte Auftrag: Satz für Satz lesen, Passiv ohne Adressaten erfassen, Pflichten von
Behörden in jedem Verfahren (auch Vollstreckung, Aufsicht, Planung), Berichtspflichten als eigene Art, Textform als
eigene Form; ausdrücklich keine Zeile für Rechte anderer, Planinhalte und bloße Verweise.

| Variante | Sätze | davon gültig | nicht gültig | Vollständigkeit | Ausgabe-Token | Rechenzeit |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Sonnet, erster Auftrag (Stand der Probe) | 95 | 85 | 10 | 55 % | 21.504 | 123 s |
| Gemini 4 Neon, erster Auftrag | 134 | 107 | 27 | 69 % | | |
| Sonnet, geschärfter Auftrag | 115 | 102 | 13 | 66 % | 24.430 | 141 s |
| Sonnet, geschärft, Denkstufe hoch | 132 | 118 | 13 | 77 % | 45.025 | 252 s |
| Sonnet, geschärft, zwei Durchgänge | 148 | 124 | 24 | 81 % | 34.625 | 216 s |
| Opus, geschärfter Auftrag | 158 | 136 | 22 | 88 % | 49.326 | 359 s |
| Haiku, geschärfter Auftrag, Denkstufe niedrig | 150 | 134 | 14 | 87 % | 116.750 | 431 s |
| **Haiku, geschärfter Auftrag** | 157 | 138 | 19 | **90 %** | 135.373 | 493 s |
| Gemini 4 Neon, geschärfter Auftrag | 159 | 139 | 20 | 90 % | | |
| Haiku und Sonnet vereinigt | 163 | 142 | 21 | 92 % | | |
| Sonnet und Gemini vereinigt | 167 | 142 | 25 | 92 % | | |
| Haiku und Opus vereinigt | 171 | 146 | 25 | 95 % | | |

Vollständigkeit heißt: Anteil an den 154 gültigen Sätzen. Das ist eine Obergrenze, denn ein Satz, den kein Leser
gefunden hat, fehlt im Nenner. Die zwei Zeilen mit Denkstufe sind nachgemessen und nicht in `vergleich.py`; ihre
zwei und ein zusätzlicher Satz haben kein Urteil. Falsche Zitate: Haiku 2 von 170 Zeilen (die Zitatprüfung verwirft
sie), alle anderen 0 oder 1.

Folgerungen:

- Der geschärfte Auftrag hebt jeden Leser (Sonnet von 55 auf 66 %, Gemini von 69 auf 90 %).
- Das kleinste Modell liest am vollständigsten. Sonnet hört bei gleichem Auftrag früher auf; mehr Denken oder ein
  zweiter Durchgang holen es nicht an Haiku heran.
- Rund jeder achte Satz eines Lesers ist nach dem blinden Urteil keine Pflicht (Zuständigkeiten, Planinhalte,
  Befugnisse). Das Inventar braucht deshalb vor jeder Zählung nach außen eine zweite Stufe, die Zeilen aussortiert.
- Gewählt für den vollen Lauf: **Haiku mit geschärftem Auftrag**. Gemini ist gleich gut, aber über das Abo nicht in
  dieser Menge zu fahren (rund 95 s je Portion, Kontingent nach wenigen großen Aufträgen leer).

## Voller Lauf durch das Bundesrecht (10. auf 11.12.2026)

`lesen.py --alle --modell haiku --auftrag auftrag-2.md --ziel inventar-bund` hat alle 6.153 Gesetze und
Verordnungen gelesen: 15.335 Portionen, 22,8 Mio. Wörter, kein Aufruf fehlgeschlagen, rund neun Stunden. Ergebnis
sind 196.807 Zeilen aus 3.999 Regelwerken (2.154 weitere ohne Zeile), 3.561 Zeilen ohne auffindbares Zitat
verworfen. Zahlen in `bund/uebersicht.md`, je Gesetz in `bund/zaehlung.tsv`, erzeugt von `bund.py auswerten`.

Die Einzelzeilen (`inventar-bund/`, 85 MB) liegen nicht im Git: Es ist eine einzelne, nicht aussortierte Lesung.
Im Git stehen die Zählungen, die Liste der abgelaufenen Fristen und die fremde Stichprobe.

Verbrauch: 225 Mio. Token Eingabe (111 Mio. aus dem Zwischenspeicher des Anbieters) und 141 Mio. Token Ausgabe.
Das Wochenkontingent des Abos stand danach bei 82 Prozent. Ein zweiter Durchgang, der Nicht-Pflichten Zeile für
Zeile aussortiert, ist deshalb nicht gelaufen.

### Fremde Stichprobe

`bund.py stichprobe gegenlesen-bund` zog 120 Zufallszeilen (kleinster SHA-1, Saat 20261211), je 20 aus zwei
auffälligen Gruppen und mischte 12 Scheinzeilen darunter (Begriffsbestimmungen, Ermächtigungen und
Bußgeldtatbestände, als Zeile verkleidet). Gemini 4 Neon (high) las jede Zeile blind am Text des Absatzes und
urteilte nach den Regeln aus `auftrag-2.md`. Urteile in `gegenlesen-bund/urteile.jsonl`.

| Gruppe | Fälle | Pflicht | Grenzfall | keine Pflicht | Adressat falsch | Art falsch |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Zufall | 120 | 81 | 22 | 17 | 17 | 12 |
| Zeilen mit „Prüfling“ | 20 | 7 | 1 | 12 | 1 | 0 |
| Zeilen aus Anlagen und Anhängen | 20 | 15 | 1 | 4 | 2 | 1 |
| Scheinzeilen | 12 | 0 | 0 | 12 | 0 | 0 |

Lesart:

- Zwei Drittel der Zeilen sind nach fremder Lesung klare Pflichten oder Verfahrensschritte (81 von 120, bei
  dieser Stichprobengröße grob 59 bis 76 Prozent). Jede siebte ist keine (17 von 120), der Rest sind Grenzfälle:
  Obliegenheiten („wer die Leistung will, muss …“), allgemeine Aufträge an Behörden, Protokollinhalte, Pflichten
  von Gerichten.
- Die Scheinzeilen erkennt der Leser alle. Er nickt also nicht ab.
- Was keine Pflicht ist, fällt in wenige Sorten: Inhalte von Prüfungen („der Prüfling soll nachweisen“),
  technische Mess- und Prüfvorschriften in Anlagen, Zuständigkeitsregeln („ist an das Gericht zu richten“),
  Rechenregeln und Befugnisse der Behörde.
- Die Gruppe „Prüfling“ (6.331 Zeilen) ist zu mehr als der Hälfte keine Pflicht. Sie lässt sich ohne Modell
  abtrennen; das ist noch nicht gemacht.
- Bei den Zeilen, die Pflicht oder Grenzfall sind, hält der Leser den Adressaten in 17 von 103 Fällen und die
  Art in 12 von 103 für falsch.
- 45 der 120 Zufallszeilen hat die Hauptsitzung vorher selbst gelesen und kam bei denselben Zeilen ins Zweifeln.
  Das ist dieselbe Modellfamilie wie der Leser des Inventars und zählt nicht als Gegenlesen.

Folgerung: Die Summen in `bund/uebersicht.md` sind Kandidatenzahlen. Nach außen trägt bisher nur die
Größenordnung und der Satz „etwa zwei von drei Zeilen halten einer fremden Lesung stand“. Vollständigkeit ist am
vollen Lauf nicht gemessen; im Vergleich vor dem Lauf lag derselbe Leser bei 90 Prozent.

### Erste Verwertung: abgelaufene Fristen

626 Zeilen nennen eine datierte Frist, deren spätestes Jahr 2015 oder früher ist (`bund/abgelaufene-fristen.tsv`).
Das sind Kandidaten für die Rechtsbereinigung, keine Streichliste: Eine abgelaufene Frist kann weiter Rechtsfolgen
tragen. Zwei Fälle sind am Normtext ausgearbeitet und liegen im Beitragsformat der Website in `bund/vorschlaege/`
(§ 220 Abs. 3 Satz 2 SGB VI, § 1 Abs. 2 EU-FahrgRBusV).

