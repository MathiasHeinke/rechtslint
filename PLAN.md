# rechtslint — deutsches Recht wie Code prüfen

Arbeitstitel. Stand 10.12.2026, 13 Uhr. Dieses Blatt ist die Quelle der Wahrheit für alle
Unterstränge: Ziel, Datenlage, Prüfklassen, Aufteilung, Grenzen.

## Ziel

Das geltende deutsche Recht maschinell und lesend so prüfen, wie man eine alte
Codebasis prüft: tote Verweise, unmögliche Werte, Altlasten, Verschachtelung.
Ergebnis in zwei streng getrennten Teilen:

1. **Befunde**: nachprüfbar, jeder mit Fundstelle, Link zum amtlichen Text und
   maschinellem Beweis. Keine Meinung.
2. **Vorschläge**: was man streichen, zusammenlegen oder entflechten könnte, aus
   Programmierersicht. Als Vorschlag gekennzeichnet, mit den Befunden als Beleg.

Die Trennung ist der Kern. Ein toter Verweis ist beweisbar, „unnötig“ ist ein Urteil.

## Stufen: wo wir stehen

Maßstab nach Bommarito, „What it would mean to compile the law“
(michaelbommarito.com/blog/compiling-the-law, 07.12.2026). Jede Aussage des
Projekts, jede Seite und jeder Befund trägt ihre Stufe. Wir sagen „Linker und
Lint“, nie „formalisiert“ oder „kompiliert“.

| Stufe | Was geprüft wird | Bei uns |
| --- | --- | --- |
| L0 | amtlicher Quelltext und Herkunft | Konsolidierung von gesetze-im-internet.de; je bestätigtem Fund Abgleich mit dem Bundesgesetzblatt |
| L1 | Gliederung und Verweise: Ziel existiert und gilt | Stränge A und B, Graph in C |
| L2 | typisierte Beträge, Daten, Vergleichszeichen, Definitionen | Strang E |
| L3 | ausführbare Regeln, Solver | nicht in V1; höchstens einzelne Rechenvorschriften als Schaustück |
| L4 | Tatsachen, Wertung, rechtliches Gewicht | nie Maschine; wir vermessen nur, wo das Recht dorthin delegiert (Auslegungskarte) |

Lehren aus dem Artikel, die hier Regel sind: Grenzwerttests schlagen grüne
Beweise (ein Faktor-100-Fehler passierte dort jede formale Prüfung). Zurück-
gezogene Funde werden von Anfang an öffentlich geführt (`befunde/zurueckgezogen.jsonl`).
„Offen“ ist eine eigene Antwort mit drei getrennten Gründen: nicht modelliert,
Tatsache fehlt, Begriff ist rechtlich offen.

Nachbarprojekt: github.com/lukaskawerau/lean4germanlaw formalisiert ausgewählte
BGB-Vorschriften auf L3. Das ergänzt uns; BGB-L3 bauen wir nicht nach.
Angesprochen am 10.12.2026 auf Mathias' Wort:
github.com/lukaskawerau/lean4germanlaw/issues/11 (Angebot: Verweisgraph als
JSON, Kandidatenlisten zum Gegenprüfen; Frage: Herkunftsprüfung, gemeinsame
Kennungen). Antworten dort beantwortet nur die Hauptsitzung nach Rücksprache.

Stand 10.12.2026, abends: Die Zusammenarbeit ist im Gespräch. Sein Repo ist
ein eigenes Projekt und nicht Teil dieses Repos. Inhalte daraus erscheinen
hier nur nach seiner Lizenz und mit seinem Namen (`FINDER` in
`rechtslint/befunde.py`). Das Repo ist gewachsen: BGB vollständig mit Lean-Regeln verbunden (2.484
Paragraphen laut README), HGB 219 von 663, StGB-Pilot, Steuerrecht, dazu
`docs/rechtsbefunde.md` mit 13 Auffälligkeiten samt Folgen im Alltag und
`docs/verkuendungsnachweise.md` als Muster für die Herkunftsprüfung. Grober
Abgleich: Von den 13 Auffälligkeiten kennt unser Linter nur § 1517 BGB; die
übrigen findet nur die Formalisierung. Die beiden Ansätze ergänzen sich.

Naheliegende nächste Felder für die Formalisierung sind StGB und Baurecht,
auf Bundes- und Länderebene, samt Verordnungen. Was wir dafür beitragen
können:
- alle 6.153 Bundesvorschriften samt Verordnungen im Datenvertrag
  (`daten/bund/`), mit festen Kennungen je Norm und Absatz;
- den Verweisgraphen (Strang C) und die Befundlisten als Kandidaten, etwa
  beim StGB 42 Linter-Treffer, beim BauGB 74;
- für das Baurecht die Pflichtenlisten aus Strang H (BauGB, BauNVO, ROG,
  BImSchG, UVPG, WHG, GEG und weitere) und die Formhürden F01 bis F05;
- für die Länder bisher nur Sachsen-Anhalt (`daten/st/`, darunter die
  Bauordnung). Weitere Landesportale erst nach geklärter Lizenz.
Von ihm brauchen wir: seine Lean-Regeln und Befunde zum Anzeigen, die
Methode der Verkündungsnachweise und gemeinsame Kennungen.

## Was das Vorbild wirklich ist

Quelle: `vorbild/dvns-law` (Klon von github.com/dg996/dvns-law, Stand 10.12.2026).

- FACT(vorbild/dvns-law/README.md): 245.190 Akte gelesen, 1.658 veröffentlichte
  Fehler, davon 1.424 Verweise auf aufgehobene Normen, 180 doppelte Wörter,
  24 unmögliche Daten, 17 schon bei Verkündung abgelaufene Fristen.
- FACT(vorbild/dvns-law/DvnsLean/Model.lean, Storico.lean, Testo.lean): Der
  Lean-Teil sind 243 Zeilen. Er beweist je Fund eine Aussage über vorher per
  Python herausgezogene Fakten („dieser Artikel ist als aufgehoben markiert“).
  Das Recht selbst ist nicht formalisiert, nur Existenz und Geltung von Zielen.
- FACT(vorbild/dvns-law/scripts/resolve.py): Normattiva liefert Verweise bereits
  als maschinenlesbare Links im XML. Die Italiener mussten Verweise nicht aus
  Fließtext erkennen. Wir müssen das.
- FACT(vorbild/dvns-law/docs/primo-giro-statale.md): Trichter 7.261 von Lean
  bewiesene Treffer → 662 veröffentlicht. Rund 9 von 10 Rohtreffern waren
  Lesefehler, Zitate oder gewollt historische Verweise.
- FACT(vorbild/dvns-law/METODO.md): Die zwei „unabhängigen“ Lesungen stammen vom
  selben KI-Agenten. Die Hochrechnung (9.000 bis 32.900) beruht auf 400 Absätzen.
- FACT(vorbild/dvns-law/RIPRODURRE.md): Korpus, Ladecode und Prüfprotokolle
  fehlen im Repo; reproduzierbar sind nur die Lean-Beweise.

Folgerung: Die Schlagzeile „Recht in Lean formalisiert“ trägt weniger, als sie
klingt. Die echte Leistung ist Fleiß an Parsern und Filtern. Das können wir
sauberer machen: zweite Quelle, Gegenlesen durch eine andere Modellfamilie,
vollständig reproduzierbar.

Zwei weitere Nachbarn, gelesen am 10.12.2026:
- github.com/0hEve/lean-german-law (MIT, seit 9.12.): derselbe Korpus, alle
  6.153 Vorschriften; Verweise per Zitatparser, die Fehlerlisten vom
  Lean-Kern bewiesen, Trefferquote je Liste an gelesenen Stichproben mit
  Intervall. Dazu Strukturprüfung (Inhaltsübersicht gegen Text, Zählung),
  Ermächtigungsgrundlagen der Verordnungen nach Art. 80 GG, Legaldefinitionen
  und ein Abgleich mit NeuRIS. Abgleich der Listen über Quelle und Ziel,
  nach Ebenen getrennt (untere Grenze, die Kennungen passen nicht überall):

  | Klasse | ihre Liste | auch bei uns offen | bei uns ausgefiltert | nur sie | nur wir |
  | --- | --- | --- | --- | --- | --- |
  | Verweis auf weggefallene Norm | 2.082 | 243 | 435 | 1.404 | 80 |
  | Zielnorm fehlt | 425 | 44 | 40 | 341 | 127 |
  | Zielabsatz fehlt | 974 | 120 | 33 | 821 | 267 |
  | Zielabsatz weggefallen | führen sie nicht | | | | 353 |

  Folgerung: ihre Listen als zweite Lesung für V01 und V02 nehmen, klären,
  warum uns so viele ihrer Funde fehlen, und die drei Klassen prüfen, die wir
  nicht haben (Art. 80, Inhaltsübersicht, nicht ausführbare Änderungsbefehle).
  Strittige Gruppen liest Gemini 4 Neon blind gegen
  (`pruefungen/gegenlesen/2026-12-10-verweise/`).

  Ergebnis am 11.12.2026: Der genaue Abgleich steht in
  `pruefungen/abgleich-lean-german-law/`, die Klassen V06, T04 und T05 sind
  gebaut, und Neon hat sieben Pakete gelesen (`pruefungen/gegenlesen/`).
  Gemeinsame Funde und „Norm weggefallen“ tragen. Bei „Norm fehlt“ und
  „Absatz fehlt“, die nur wir melden, blieb nach zwei Runden Musterkorrektur
  rund ein Drittel Fehlauflösung; deshalb sind diese Alleinfunde vollständig
  gelesen, und die Stufe im Befund folgt dem Urteil (`gelesen`, `verworfen`,
  gefiltert als gewollt historisch). Lehre: Nach einer Korrektur nur an
  frischen Fällen nachlesen, und wenn der Fehleranteil nicht sinkt, den Rest
  lesen statt weiter Muster zu jagen.
  Preis der Vorsicht: 15 als echt gelesene Funde sind aus dem Bestand
  gefallen (Verweise aus Anlagen, die wir nicht prüfen; `bgsg/53` jetzt
  mehrdeutig; `amg-1976/97` und `fmstbg/2` als bloße Absatzverweise).
  Unentdeckbar ohne Fassungsgeschichte: `mschnausbv-2004/3` (BBiG 1969) und
  inhaltliche Verschiebungen innerhalb eines Gesetzes (`ausbberaufhv-4`,
  § 104 BBiG).
- github.com/KhalilouKarl/normvm (Code EUPL 1.2, Daten CC BY 4.0, seit
  10.12.): Lean 4 und Rust für Rechenregeln in 32 Gesetzen (Steuer,
  Kindergeld, Insolvenz), Suche nach Sprungstellen an Betragsgrenzen. Das
  berührt Strang E (Größen und Grenzen). Die README ist sehr dicht an
  Behauptungen; nichts davon ist von uns nachgerechnet.

## Zielbild: deutsches Gegenstück zu offenesrecht.at

Mathias' Wort vom 10.12.2026, abends: Wir bauen ein Gegenstück zu
offenesrecht.at. Gelesen am selben Abend; die Seite nennt sich Prototyp.

| Baustein dort | Stand dort | Stand bei uns |
| --- | --- | --- |
| Geltendes Recht, jede Stelle mit fester Adresse | 10.683 Vorschriften, täglich aus dem RIS | 6.153 Bundesvorschriften, Kennung je Norm und Absatz, Lesearchiv in der Vorschau; Tagesabgleich fehlt |
| Kommentieren, Ändern, Streichen je Stelle | Konten, Begründungspflicht, Wortvergleich | fehlt |
| Bewerten | eine Frage, Wilson-Untergrenze, Paarvergleich | fehlt |
| Reformpakete und fertiger Änderungsentwurf | Novellierungsanordnung nach den Legistischen Richtlinien | fehlt; deutsches Muster wäre der Änderungsbefehl nach dem Handbuch der Rechtsförmlichkeit |
| Begutachtung (Entwürfe und Stellungnahmen) | Ministerialentwürfe mit Argumenten | fehlt; Quellenlage in Deutschland noch nicht geprüft |
| Law as Code in Lean, Fehlerregister | 343 Paragraphen, 10 Befunde | Kaweraus Repo (BGB vollständig verbunden, 13 Auffälligkeiten) plus unsere Linter-Befunde in rund 24.000 Normen |
| API und MCP-Server, zugelassene Bots | lesend offen, schreibend nach Zulassung | Markdown je Seite; API und MCP fehlen |

Was wir mehr haben: Fehlercodes mit Reparaturhinweis, Formhürden,
Pflichteninventar, ein erstes Land. Was dort mehr ist: alles, was Menschen
mitmachen lässt. Das ist der schwere Teil (Konten, Moderation, Anbieter,
Datenschutz) und hängt an Name, Domain und Impressum.

Vorgeschlagene Reihenfolge, noch nicht entschieden:
1. Lesend: jede Stelle mit Adresse, Befunden, Kaweraus Regeln; maschinell
   erzeugte Streich- und Vereinfachungsvorschläge aus Säule B als erste
   Beiträge; Lese-API und MCP-Server.
2. Mitmachen: Konten, Vorschlagen, Bewerten, Reformpakete, Änderungsbefehl.
3. Entwürfe im Verfahren: Referentenentwürfe und Stellungnahmen.

## Datenlage Deutschland

| Bereich | Quelle | Stand | Befund |
| --- | --- | --- | --- |
| Bundesrecht, geltend | gesetze-im-internet.de, XML je Gesetz | FACT(korpus/gii-toc.xml): 6.153 Gesetze und Verordnungen | frei nutzbar, robots.txt erlaubt alles; keine Verweisauszeichnung |
| Bundesrecht, Verlauf ab 2019 | QuantLaw/gesetze-im-internet, Zweig `data`, täglich | FACT(korpus/gii-daten): geklont, BSD-3 | Git-Verlauf seit 10.06.2019 zeigt, wann ein Verweis brach |
| Bundesrecht, zweite Quelle | testphase.rechtsinformationen.bund.de (NeuRIS), ELI, LegalDocML | 5.498 Einträge am 10.12.2026 | Testphase, zum Gegenprüfen geeignet |
| Aufgehobenes Bundesrecht | keine offene strukturierte Quelle | HYPOTHESIS: Fundstellennachweis A und BGBl-Archiv reichen für eine Liste aufgehobener Gesetze | der italienische Block „aufgehobenes Recht“ ist so nicht nachbaubar |
| EU-Recht | EUR-Lex/CELLAR | offen | Geltungsstand alter Richtlinien abfragbar, die Italiener haben das ausgelassen |
| Landesrecht | 16 Portale, überwiegend von juris betrieben | INFERENCE: Datenbankrechte, Massenabruf heikel | je Land Quelle und Lizenz prüfen, bevor geladen wird |

Amtliche Texte sind gemeinfrei (§ 5 UrhG). Datenbanken der Portale können
geschützt sein: im Repo nur kurze Zitate mit Link, nie Volltexte.

## Probelauf vom 10.12.2026

`pilot/pilot.py`, nur Standardbibliothek, 33 Sekunden für das ganze Bundesrecht.
Ergebnisse in `pilot/out/`. Es sind Rohzahlen eines groben Parsers, keine Funde.

- 6.153 Gesetze, 108.832 Einzelnormen, 21,0 Mio. Wörter, 306.894 Paragrafenverweise.
- Kandidaten: 413 Verweise in andere Gesetze auf weggefallene Paragrafen (plus 196
  in erkennbar historischem Zusammenhang), 720 interne (plus 283), 233 auf
  Paragrafen, die es im Zielgesetz nicht gibt, 62 auf weggefallene Absätze.
- 3.942 Verweise nennen ein Gesetz, das nicht im geltenden Bestand steht
  (Warenzeichengesetz 169, Reichsknappschaftsgesetz 139,
  Angestelltenversicherungsgesetz 86, Investmentgesetz 55,
  Arbeitsförderungsgesetz 34, Bundessozialhilfegesetz 20). Ein Teil ist
  Parserschwäche (alte Schreibweise „Zivilprozeßordnung“).
- 9.774 „interne Paragrafen fehlen“ sind fast alle Lesefehler bei Aufzählungen
  („§ 64 oder § 65 des Einkommensteuergesetzes“). Das ist die Hauptbaustelle.
- Am amtlichen Text gegengeprüft: LNG-Beschleunigungsgesetz § 13 Abs. 3 nennt den
  „31. Juni 2025“. SGB VIII § 60 verweist zweimal auf § 790 ZPO, der weggefallen ist.
- Altlasten, reine Mustertreffer: DM-Beträge 4.648 in 427 Gesetzen, Reichsmark 238
  in 38, Reichsbehörden und Reichsgesetzblatt 1.185 in 306, DDR 1.523 in 210,
  Bundespost, Bundesbahn, Bundesgrenzschutz 557 in 136, „daß“ 7.838 in 1.106,
  Richtlinien mit EG- oder EWG-Nummer 5.170 in 700.
- 7.143 Datumsfristen, 6.436 davon vor 2026, 1.722 vor 2000.
- Alter: rund 200 Vorschriften stammen aus der Zeit vor 1949 (Kaiserreich 45,
  Weimar 48, 1933 bis 1945 66, 1946 bis 1949 40, dazu die Gewerbeordnung von 1869).
- Takt: 603 Vorschriften wurden 2026 zuletzt geändert, 285 zuletzt 2025.
- Verschachtelung: Eine Norm mit Verweis zeigt im Mittel auf 2 andere, über zwei
  Schritte auf 4; jede zehnte auf 19 und mehr, jede hundertste auf 68 und mehr.
  § 52 EStG allein enthält 116 aufgelöste Verweise. 567 Gesetzespaare verweisen
  gegenseitig aufeinander.

## Versuch vom 12.12.2026: Wortlaut gegen Rechtsprechung

Auf Mathias' Wort am Bundesurlaubsgesetz durchgespielt, Verfahren und Ergebnis in
`pruefungen/rechtsprechung/`. 411 Entscheidungen der Bundesgerichte, 21 Leser,
177 Meldungen, 61 Themen, alle 619 Zitate maschinell bestätigt; von 20 vorab
bekannten Stellen keine verfehlt. Gegengelesen von Gemini 4 Neon und GPT-6.2 Sol am
Volltext: 4 Themen tragen, 47 mit Einschränkung, 10 nicht. Das Verfahren findet die
Stellen, der Satz zum geltenden Stand ist nicht verlässlich. Lauf 2 am selben Tag
(Stand je Thema am Volltext, jeder Satz mit ganzem Satz als Beleg, 585 von 585
bestätigt): von 142 Befunden 70 behoben, 40 teilweise, 23 offen. Fremd
gegengelesen von GPT-6.3 Astra sind 36 der 74 Themen: 1 trägt, 29 mit Einschränkung,
6 nicht; der Stand ist weiter nicht verlässlich (fehlende Grenzen, behauptete Lücken,
Sätze weiter als ihr Beleg). Kein Jurist hat gelesen.
Das bleibt ein Versuch: nichts davon steht in `befunde/` oder auf der Website.

## Prüfklassen

| Klasse | Code-Entsprechung | Beweisbar | Deutsche Besonderheit |
| --- | --- | --- | --- |
| Verweis auf weggefallene Norm | hängender Zeiger | ja | statische und gewollt historische Verweise aussortieren |
| Verweis auf nicht vorhandene Norm | Nullzeiger | ja | Neufassung unter gleichem Namen (BBG 1953 und 2009) |
| Verweis auf aufgehobenes Gesetz | Import eines gelöschten Moduls | ja, mit Liste aufgehobener Gesetze | Überleitungsklauseln retten viele |
| Verweis auf aufgehobenes EU-Recht | veraltete Fremdbibliothek | ja, über EUR-Lex | Entsprechungstabellen in den Nachfolgeakten |
| Unmögliches Datum, doppeltes Wort | Tippfehler | ja | Tabellen und Anlagen ausnehmen |
| Abgelaufene Frist, erledigte Übergangsvorschrift | toter Code | Kandidat, Lesung nötig | |
| Alte Währung, alte Behörde, alter Staat | veralteter Bezeichner | zählbar | Zuständigkeitsanpassung leitet vieles über: überholt, nicht falsch |
| Doppelte oder lückenhafte Zählung | Namenskollision | ja | |
| Verweisketten, Zyklen, Riesenparagrafen | Spaghetti, Gottobjekt | messbar | Bund, Land, Satzung als Schichten |
| Widerspruch zwischen Normen | Logikfehler | nein, nur lesend und im Einzelfall | braucht juristisches Gegenlesen |
| Notwendigkeit einer Norm | Produktentscheidung | nein | gehört in den Teil „Vorschläge“ |

## Stränge

| Strang | Inhalt | Hängt ab von | Fertig, wenn |
| --- | --- | --- | --- |
| A Bund: Korpus und Verweise | Normmodell bis Absatz, Satz, Nummer; Verweiserkennung mit Aufzählungen, Vollzitat, Abkürzung, SGB-Büchern, Artikeln; Auflösung; Filter für Zitate und historische Verweise; NeuRIS als zweite Lesung | nichts | Kandidatenliste je Klasse mit gemessener Trefferquote aus 50 gelesenen Stichproben je Klasse |
| B Altlasten und EU | abgelaufene Fristen, erledigte Übergangsvorschriften, alte Währung, Behörden, Staaten; EU-Verweise gegen EUR-Lex; Liste aufgehobener Bundesgesetze | nichts | je Klasse Zählung, Beispiele, Trefferquote |
| C Verschachtelung und Fallstudien | Verweisgraph, Ketten, Zyklen, Kennzahlen je Gesetz; Auslegungskarte (unbestimmte Rechtsbegriffe und Ermessen je Norm zählen); Fallstudie Bauvorhaben (BauGB, BImSchG, UVPG, BNatSchG, eine Landesbauordnung) und Einkommensteuer | Graph aus A, Start mit Pilotkanten möglich | Kennzahlentabelle und zwei Fallstudien mit Abhängigkeitsbild |
| D Sachsen-Anhalt | erstes Land (Mathias, 10.12.): Quelle, Betreiber, Format, Lizenz, Umfang, Abrufweg; Parser-Prototyp an höchstens 30 Vorschriften; kein Massenabruf und keine Veröffentlichung vor geklärter Lizenz | nichts | Quellenblatt mit Ampel, Prototyp im Datenvertrag, Empfehlung für den Abrufweg |
| W Website und Archiv | Lesearchiv aller Texte mit Deutschlandkarte, Markdown-Zwilling je Seite, interne Verlinkung aller Verweise, Befundseiten nach Fehlercode, Vorschläge als Patch-Ansicht; Vercel-Vorschau | Datenvertrag; startet mit Pilotdaten | Vorschau-URL, BGB, StGB und GG vollständig lesbar und verlinkt |
| E Größen und Grenzen (L2) | Beträge, Fristen, Daten, Schwellen und ihre Vergleichszeichen typisiert aus dem Text ziehen; leere Intervalle, widersprüchliche Grenzen und Grenzwertbrüche finden; jede Regel mit Grenzwerttests. Lean nur als dünner Rest für die L1-Kernregel, wenn es nichts kostet | `daten/bund/` aus A | Größentabelle je Gesetz, Befunde Q01 und Q02 mit Trefferquote |
| F Gegenlesen | jede veröffentlichte Klasse doppelt gelesen, zweite Lesung durch eine andere Modellfamilie, Übereinstimmung gemessen; 400 Zufallsabsätze ganz gelesen für die Dunkelziffer | A, B | Trefferquote und Kappa je Klasse |
| H Pflichteninventar und Formhürden | je Norm herausziehen, wer was tun muss, gegenüber wem, bis wann, in welcher Form (`pruefungen/pflichten/`, Lesung durch Sprachmodell, Zitat maschinell geprüft); dazu Formhürden im ganzen Bundesrecht zählen (F01 bis F05). Brücke von den Befunden zu den Vorschlägen: erst wissen, was verlangt wird, dann streichen. Probe: Baurecht und Einkommensteuer (10.12., auf Mathias' Wort) | `daten/bund/` aus A | Inventar der Probe mit zweiter Lesung durch eine andere Modellfamilie und gemessener Übereinstimmung; Entscheidung über den Lauf durchs ganze Bundesrecht |
| G Bericht | Befunde, Vorschläge, Methode, Grenzen; Seite und öffentliches Repo | alles | Mathias' Freigabe |

A, B, C, D und W laufen ab 10.12. als eigene Untersitzungen nebeneinander.
E beginnt, sobald A die Verweise geliefert hat (braucht nur `daten/bund/`). F und G kommen danach.

## Aufwand und Mittel

- Rechner: reicht. Bundeskorpus 0,9 GB, Parserlauf unter einer Minute. Länder
  geschätzt einige GB. Lean braucht `elan` (rund 1 GB), lxml ist nicht nötig.
- Geld: keines. Alles läuft über die Abo-Lanes und offene Daten.
- Engpass ist Lesearbeit der Agenten, nicht Rechenzeit:
  - INFERENCE(pilot/out/uebersicht.json): 2.000 bis 4.000 Kandidaten nach
    besserem Parser, je zwei Lesungen mit amtlichem Text, zusammen grob
    20 bis 40 Mio. Token.
  - INFERENCE: einmal das ganze Bundesrecht lesen sind bei 21 Mio. Wörtern
    grob 40 Mio. Token Eingabe. Für Dunkelziffer und Vorschläge reichen
    Stichproben und die großen Gesetze (BGB, StGB, GG, EStG, AO, BauGB, SGB).
  - Wie viel Wochenkontingent das ist, wird am ersten Paket gemessen, nicht geraten.
- Reihenfolge: Bund zuerst (A, E, F), weil dort in Tagen belastbare Funde
  stehen. B und C liefern den Stoff für die Programmierersicht. Sachsen-Anhalt
  (D) ist das erste Land; weitere Länder sind der teuerste Teil und kommen danach.
- Menschen: Für die Spitzenbeispiele und jede Aussage „widerspricht sich“ sollte
  vor Veröffentlichung eine Juristin oder ein Jurist gegenlesen.

## Grenzen

- Ein toter Verweis ist nicht automatisch ein Rechtsfehler: Übergangsrecht
  verweist absichtlich auf altes Recht, Überleitungsklauseln retten Verweise.
- gesetze-im-internet.de ist die nichtamtliche Konsolidierung; amtlich ist das
  Bundesgesetzblatt. Fehler können auch in der Konsolidierung liegen. Das wird
  je Fund vermerkt.
- Zahlen zu Bürokratiekosten nur mit Quelle (Normenkontrollrat, Statistisches
  Bundesamt, ifo). Kein Euro-Betrag wird einem Fund zugeschrieben.
- Kein Rechtsrat, keine amtliche Liste.

## Entscheidungen von Mathias (10.12.2026)

- Alles kommt online: sämtliche Texte, die wir holen (Bund, Länder, später
  vielleicht Kommunen), als Lesearchiv mit Deutschlandkarte zum Hineinklicken.
- Jede Seite gibt es auch als Markdown, damit Agenten sie lesen können.
- Alle Querverweise und alle Befunde sind intern verlinkt. Befunde tragen
  Fehlercodes und sagen, was zu reparieren wäre; daraus sollen Gesetzesvorschläge
  entstehen können.
- Leitbild: ein Betriebssystem, dessen Quellcode offengelegt wird, mit
  Dokumentation, Fehlerliste und Patches.
- Reihenfolge: Bund als Probe, dann Sachsen-Anhalt als erstes Land (dort läuft
  eine Erneuerungsinitiative).
- Website gleich mitbauen. Vorläufig eine Vercel-Adresse, eine eigene Domain
  kauft Mathias später.
- V2, nicht jetzt: Gesetze auf Zweck und Zeitgemäßheit lesen (KI, neue
  Wirtschaft, Schulreform) und neu denken.
- Zwei Säulen (10.12., abends): Säule A ist das geltende Recht mit Fehlerliste.
  Säule B ist ein schlankeres Gegenstück, das dasselbe leistet, aber schneller
  zu befolgen und zu vollziehen ist, mit wenigen Leuten, KI und ordentlicher
  Digitalisierung. Säule B wird je Lebenslage gebaut, nicht je Gesetz, und
  braucht die Schutzziele als Testfälle. Erster Schritt dorthin ist Strang H.
- Aufwand: ein bis zwei Wochenkontingente sind freigegeben.
- Öffentlich (10.12., abends, Mathias' Wort): Das Repo steht unter Apache 2.0
  offen, Rechteinhaber im Vermerk ist die FYN Labs LLC. Öffentlich ist ein
  sauberer Stand ohne Vorgeschichte; die Vorgeschichte bleibt im privaten
  Archiv-Repo. Schriftverkehr (Anschreiben, Mails, Direktnachrichten) liegt
  außerhalb von Git, je Strang in einem Ordner `intern/`. Kaweraus Repo
  liegt als Kopie unter `nachbar/` und ist nicht Teil des Repos. Es pusht
  weiter nur die Hauptsitzung.
- Website (10.12.): bleibt hinter der Vercel-Anmeldung, bis ein Anbieter im
  Impressum steht und die gezeigten Funde gegengelesen sind. Die Adresse
  `rechtslint.vercel.app` war kurz offen und ist vom Projekt gelöst.
- Nach Bommaritos Artikel (10.12., nachmittags): Stufen-Etikett L0 bis L4,
  Auslegungskarte, Strang E prüft Größen und Grenzen statt Lean-Beweise für
  Verweise, Herkunftsvermerk Gesetzblatt oder Konsolidierung ist Pflicht.

## Datenvertrag

Eine Form für alle Stränge. Strang A besitzt sie und meldet jede Änderung hier.

**Kennungen** sind Pfade und zugleich Adressen der Website:
`bund/<gesetz>/<norm>`, `st/<gesetz>/<norm>`, `eu/<celex>/<artikel>`.
Beispiele: `bund/bgb/823`, `bund/zpo/790`, `bund/gg/art-20`, `bund/sgb-8/60`.
Die Website zeigt `/<kennung>`, der Markdown-Zwilling liegt unter `/<kennung>.md`.

**`daten/<ebene>/<gesetz>.json`** (nicht im Git, wird erzeugt):

```json
{"id": "bund/sgb-8", "abk": "SGB 8", "titel": "…", "ausfertigung": "1990-06-26",
 "stand": "…", "quelle": "https://www.gesetze-im-internet.de/sgb_8/",
 "gliederung": [{"id": "…", "bez": "Erstes Kapitel", "titel": "…"}],
 "normen": [{"id": "bund/sgb-8/60", "bez": "§ 60", "titel": "…",
   "status": "geltend", "gliederung": "…",
   "absaetze": [{"nr": "1", "text": "…"}],
   "verweise": [{"absatz": "1", "von": 412, "bis": 441,
     "roh": "§ 790 der Zivilprozessordnung", "ziel": "bund/zpo/790",
     "ziel_absatz": null, "art": "extern",
     "ergebnis": "weggefallen", "historisch": false}]}]}
```

Zusätze seit der ersten Lieferung von Strang A (Commit 47e43c5, 10.12.2026):
Gesetzfelder `gii` (Ordnername bei gesetze-im-internet.de), `amtabk`,
`langtitel`, `standangaben`, `hinweis`; Normfelder `fussnote`, `bereich` (bei
Sammeleinträgen wie „§§ 29 und 30 (weggefallen)“), `absaetze[].weggefallen`
und `absaetze[].tabelle`. Der Absatztext enthält die Absatzmarke („(1) …“).
Trägt ein Gesetz dieselbe Bezeichnung zweimal, bekommt die zweite Kennung
`~2` (364 Fälle). `daten/bund-index.json` listet alle Gesetze. Erzeugen:
`python3 -m rechtslint nurtext` (ohne Verweise, 6 Sekunden) oder
`python3 -m rechtslint bauen` (mit Verweisen).

`status`: geltend, weggefallen, zukuenftig (bei gesetze-im-internet.de als
„zukünftig in Kraft“ geführt, 40 Normen). Platzhalter der Quelle („(XXXX)“ mit
leerem Titel, „(nicht abgedruckt)“) gelten nicht als weggefallen; Verweise
dorthin sind `unpruefbar`. `art`: intern, extern, eu, land, unaufgeloest.
`ergebnis`: ok, weggefallen, fehlt, gesetz-nicht-im-bestand, unpruefbar.

**`md/<kennung>.md`** (erzeugt): Kopf mit Kennung, Titel, Stand, Quelle; Text mit
relativen Links auf jedes aufgelöste Ziel; am Ende Befunde der Norm.

**`befunde/<code>.jsonl`** (im Git), eine Zeile je Befund:

```json
{"id": "V01-000123", "code": "V01", "ort": "bund/sgb-8/60", "absatz": "1",
 "zitat": "nach § 790 der Zivilprozessordnung", "ziel": "bund/zpo/790",
 "stufe": "kandidat", "beleg": "https://www.gesetze-im-internet.de/sgb_8/__60.html",
 "notiz": "", "vorschlag": ""}
```

`stufe`: kandidat (Maschine), gelesen (eine Lesung), bestaetigt (zwei Lesungen,
zweite aus anderer Modellfamilie), verworfen. Öffentlich als Fehler gilt nur
`bestaetigt`.

Weitere Felder: `pruefstufe` (L0 bis L4, ergibt sich aus dem Code; nicht
`ebene`, denn so heißt bei Strang A schon die Unterscheidung norm, absatz,
absatz-intern) und `herkunft`:
`ungeprueft` (Vorgabe), `gesetzblatt` (der Fehler steht so im verkündeten
Text) oder `konsolidierung` (nur in der nichtamtlichen Fassung). `bestaetigt`
verlangt eine geprüfte Herkunft. Ein später widerlegter Fund wandert mit Grund
und Datum nach `befunde/zurueckgezogen.jsonl` und bleibt dort sichtbar.

**Fehlercodes**

| Code | Bedeutung | Strang |
| --- | --- | --- |
| V01 | Verweis auf weggefallene Norm | A |
| V02 | Verweis auf nicht vorhandene Norm | A |
| V03 | Verweis auf aufgehobenes Gesetz | B |
| V04 | Verweis auf aufgehobenes EU-Recht | B |
| V05 | Verweis trifft Neufassung gleichen Namens mit anderem Inhalt | A |
| V06 | Verordnung nennt eine Ermächtigungsgrundlage, die heute fehlt oder weggefallen ist (loses Ende, keine Unwirksamkeit) | A |
| T01 | unmögliches Datum | A |
| T02 | doppeltes Wort, Tippfehler | A |
| T03 | doppelte oder lückenhafte Zählung | A |
| T04 | Inhaltsübersicht passt nicht zum Gesetz | A |
| T05 | amtlicher Vermerk: Änderungsbefehl nicht ausführbar oder Konsolidierung nicht abgeschlossen | A |
| A01 | abgelaufene Frist, erledigte Übergangsvorschrift | B |
| A02 | alte Währung | B |
| A03 | alte Behörde, alter Staat | B |
| A04 | alte Rechtschreibung im geltenden Text | B |
| K01 | Verweiskette über Schwellwert | C |
| K02 | Verweiszyklus | C |
| K03 | Riesennorm | C |
| Q01 | leeres Intervall oder unerfüllbare Grenzen (Datum, Betrag, Frist) | E |
| Q02 | derselbe Schwellenwert mit wechselndem Vergleichszeichen in einem Gesetz | E |
| O01 | unbestimmter Rechtsbegriff (Messgröße, kein Fehler) | C |
| O02 | Ermessen: kann, soll, in der Regel (Messgröße, kein Fehler) | C |
| F01 | Schriftform verlangt (Messgröße, kein Fehler) | H |
| F02 | persönliches Erscheinen, zur Niederschrift (Messgröße) | H |
| F03 | Beglaubigung, Urschrift, mehrfache Ausfertigung (Messgröße) | H |
| F04 | eigenhändige Unterschrift (Messgröße) | H |
| F05 | amtlicher Vordruck auf Papier (Messgröße) | H |

Das Pflichteninventar (`pruefungen/pflichten/inventar/<gesetz>.jsonl`, Kennung `P-<gesetz>-<nr>`) ist keine
Befunddatei: Es listet, was das Recht verlangt, nicht, was daran falsch ist. Felder und Leseauftrag stehen in
`pruefungen/pflichten/auftrag.md`.

## Ordner und Besitz

Alle Untersitzungen arbeiten im selben Ordner auf `main`. Jede schreibt nur in
ihre Ordner und committet nur diese (`git add <eigener ordner>`, nie `-A`),
wechselt keinen Zweig und pusht nicht.

| Ordner | Besitzer |
| --- | --- |
| `rechtslint/` (Python-Paket), `daten/`, `md/`, `befunde/V01 V02 V05 V06 T*`, `pruefungen/abgleich-lean-german-law/` | A |
| `pruefungen/altlasten/`, `befunde/V03 V04 A*` | B |
| `pruefungen/graph/`, `pruefungen/auslegung/`, `fallstudien/`, `befunde/K* O*` | C |
| `pruefungen/groessen/`, `befunde/Q*` | E |
| `pruefungen/pflichten/`, `pruefungen/formhuerden/`, `befunde/F*` | Hauptsitzung (Strang H) |
| `laender/st/` | D |
| `site/` | W |
| `PLAN.md`, `README.md`, `pilot/` | Hauptsitzung |

Wünsche an einen fremden Ordner gehen als Nachricht an die Hauptsitzung.

Das Repo ist öffentlich. Jeder Commit ist nach dem nächsten Push für alle
lesbar: keine Schreiben, Kontaktdaten, Zugangsdaten oder Notizen über Dritte
committen. Internes liegt je Strang in einem Ordner `intern/`, die Namenssuche
in `marke/`; beides ist ignoriert.

## Offen bei Mathias

- Name und eigene Domain.
- Lizenz des Nachbarprojekts lean4germanlaw, bevor Inhalte daraus hier oder
  auf der Website erscheinen.
- Gegenstück zu offenesrecht.at: Reihenfolge der drei Stufen, und ob das
  Mitmachen schon vor Name, Domain und Impressum gebaut wird.
- Anbieterangabe und Impressum, sobald die Seite öffentlich auffindbar wird.
- Ob ein Mensch mit juristischem Blick die Spitzenbeispiele gegenliest.
- Ob Berlin-Klauseln (649) und Verweise in erledigten Gesetzen (786), die
  das Nachbarprojekt lean-german-law meldet und wir aussortieren, als eigene
  Klasse sichtbar werden.
- Ob namenlose Zitate eines anderen Gesetzes (FamFG § 152 Abs. 4 zitiert das
  BGB ohne Namen) eine eigene Klasse werden.
- Sachsen-Anhalt: Kann die dortige Initiative einen amtlichen Datenabzug des
  Landesrechts besorgen? Das wäre sauberer als jeder Abruf vom Portal.
