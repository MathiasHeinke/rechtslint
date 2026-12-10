# Sachsen-Anhalt: Quellen, Lizenz, Abrufweg

Strang D, Stand 10.12.2026, 13:35 Uhr. Ziel: das gesamte geltende Landesrecht Sachsen-Anhalts
sauber und rechtlich einwandfrei beziehen, um es später vollständig online zu stellen.
Markierung: FACT mit Quelle oder eigener Prüfung, INFERENCE (Schluss), HYPOTHESIS (unbelegt).

## Ergebnis in drei Sätzen

1. Das einzige vollständige, konsolidierte Landesrecht ist das juris-Portal des Justizministeriums,
   und dieses sperrt Programme ausdrücklich (robots.txt, TDM-Vorbehalt). Es erlaubt nur privaten
   und nicht-kommerziellen Gebrauch. Eine offene Kopie gibt es nirgends, auch nicht bei Dritten.
2. Der saubere Weg ist ein amtlicher Datenabzug mit offener Lizenz auf Anfrage beim
   Justizministerium. Er sollte über die Staatskanzlei und die laufenden Vorhaben zum
   Bürokratieabbau gestellt werden, als Anfrage beim Land.
3. Bis dahin geht nur, was wir jetzt tun: einzelne Normen von Hand lesen, kurz zitieren, auf das
   Portal verlinken und keinen Volltext wiederveröffentlichen. Der Prototyp zeigt, dass unser
   Datenvertrag für Landesrecht trägt.

## 1. Landesrecht Sachsen-Anhalt (landesrecht.sachsen-anhalt.de)

| Punkt | Befund |
| --- | --- |
| Anbieter | FACT (Impressum, eigene Prüfung): „Land Sachsen-Anhalt, vertreten durch das Ministerium für Justiz und Verbraucherschutz“, Domplatz 2–4, 39104 Magdeburg, MJ.Poststelle@sachsen-anhalt.de. Verantwortlich für den Inhalt ist ebenfalls das Ministerium. |
| Betreiber | FACT (Impressum): „Technische Umsetzung … juris GmbH“, Saarbrücken, service@juris.de. Software `bsst - V08_38_00` (Meta-Tag `juris-version`). |
| Amtlichkeit | FACT (Startseite): „Bei den abrufbaren Texten handelt es sich nicht um amtliche Fassungen der Rechtsvorschriften. Rechtlich maßgeblich sind die amtlichen Texte in den Amtsblättern des Landes Sachsen-Anhalt.“ |
| Nutzungsbedingungen | FACT (Startseite, Wortlaut): „Die Daten können für den privaten und für den sonstigen nicht-kommerziellen Gebrauch ausgedruckt und heruntergeladen werden. Jegliche Nutzung für kommerzielle Zwecke bedarf der vorherigen Zustimmung durch die juris GmbH.“ Eigene AGB oder eine Lizenz für Wiederveröffentlichung sind nicht verlinkt. |
| robots.txt | FACT (abgerufen 10.12.2026): Erlaubt sind nur 15 benannte Crawler (Googlebot, Bingbot, CCBot, AhrefsBot usw.), danach folgt `User-agent: *` / `Disallow: /`. Programme wie unseres sind damit ausgeschlossen. |
| TDM-Vorbehalt | FACT: Jede Antwort trägt den HTTP-Header `tdm-reservation: 1`, die Seite das Meta-Tag `<meta name='tdm-reservation' content='1'>` und `<meta name='robots' content='nofollow'>`. Das ist der maschinenlesbare Nutzungsvorbehalt nach § 44b Abs. 3 UrhG (TDM Reservation Protocol). `/.well-known/tdmrep.json` fehlt (404). |
| Technische Sperre | FACT (lexifina/germany-law, REPRODUCE.md, Stand 19.11.2026): Seit 17.11.2026 beantworten alle von juris betriebenen Hosts automatisierte Abrufe mit einer interaktiven Prüfung oder einer Sperre. Das habe ich nicht selbst getestet: Wir rufen nicht automatisiert ab. |
| Aufbau | FACT: React-Anwendung, Inhalte werden per JavaScript nachgeladen, ohne JavaScript erscheint keine Seite. Dokumente haben feste Adressen `/bsst/document/<docid>`. `jlr-NNLST<8 Hex>` ist ein Gesetz, `jlr-NNLST<8 Hex>NN<11 Ziffern>` eine Einzelnorm, `VVST-VVST<Nr>` eine Verwaltungsvorschrift, `NJRE<Nr>` ein Urteil. Die Kennungen sind undurchsichtig und folgen nicht der Abkürzung. |
| Zitatsuche | FACT: Die Schnellsuche erkennt Zitate wie „§ 1 AllgZustVO-Kom“ und springt direkt auf die Norm. juris bildet eigene Abkürzungen mit „ST“ („DSchG ST“, „VwVfG ST“), das Land nutzt „LSA“. Mit „§ 1 VwVfG LSA“ landet man in der Urteilssuche. |
| Exportformate | FACT: Je Dokument gibt es die HTML-Ansicht (`/jportal/recherche3doc/…html?json={"format":"save"…}`), eine PDF-Ansicht und eine Druckansicht. Je Gesetz gibt es eine „Aktuelle Gesamtausgabe“ auf einer Seite (BauO LSA: rund 220.000 Zeichen, mit nichtamtlichem Inhaltsverzeichnis und dem Datum „Gültig ab“ je Paragraf) und eine Änderungshistorie. XML, API und Massendownload gibt es nicht. |
| Verweise im Text | FACT (BauO LSA, Gesamtausgabe, eigene Prüfung im DOM): Verweise im Normtext sind nicht verlinkt, verlinkt ist nur das Inhaltsverzeichnis. Anders als bei Normattiva in Italien müssen wir Verweise also aus dem Fließtext erkennen, wie beim Bund. |
| Sitemap | FACT: `sitemapindex.xml` → `sitemap1.xml` mit 36.045 Adressen ohne Änderungsdatum: 1.067 Gesetze und Verordnungen, 18.609 Einzelnormen, 2.507 Verwaltungsvorschriften (2.489 + 18), 13.852 Urteile, 9 Sonderseiten. Eine Gesamtliste aller Kennungen liegt also offen vor. Die Sitemap ist für die zugelassenen Suchmaschinen gedacht; ich habe sie einmal von Hand im Browser geöffnet. |
| Umfang laut Portal | FACT (Startseite, Kategoriezähler): 36.044 Dokumente, davon „Gesetze/Verordnungen“ 19.685, Verwaltungsvorschriften 2.507, Rechtsprechung 13.852. Die 19.685 zählen Einzelnormen samt Gesetzesköpfen. Ein Abgeordneter nannte im Landtag „mehr als 18 000 Einzelvorschriften … Dazu kommen noch ca. 2 300 Verwaltungsvorschriften“ (Drs. 8/1265, Transkript). |
| Inhalt | FACT (Startseite): „konsolidierte Fassungen aller geltenden Gesetze und Rechtsverordnungen“, „aller geltenden Verwaltungsvorschriften … soweit sie in den Amtsblättern veröffentlicht worden sind“ und Entscheidungen der Landesgerichte ab 1.1.2010. |
| Historische Fassungen | FACT: teilweise. Einzelnormen tragen „Gültig ab“ und „Gültig bis“ (§ 65 BauO LSA: 24.01.2026 bis 19.01.2027). Die Gesamtausgabe nennt ihren Gültigkeitszeitraum („Gesamtausgabe in der Gültigkeit vom 01.08.2026 bis 19.01.2027“) und es gibt eine Änderungshistorie. Ein vollständiges Archiv aller früheren Fassungen habe ich nicht gesehen. INFERENCE: Ältere Fassungen liegen bei juris vor, sind hier aber nicht systematisch abrufbar. |
| Änderungsgesetze | FACT: Mantel- und Änderungsgesetze stehen als eigene Dokumente im Bestand, zum Beispiel das Dritte Rechtsbereinigungsgesetz vom 7.12.2001 zur Euro-Umstellung mit seinen Artikeln. Für den Lint folgt daraus: Ersetzungsbefehle („werden die Worte … ersetzt“) sind keine Altlasten. |

## 2. Gesetz- und Verordnungsblatt (GVBl. LSA) und Ministerialblatt

- FACT (Lesefassung der Landesverfassung, Landtag, Stand 1.6.2026): Nach Art. 82 Abs. 1 wird im
  Gesetz- und Verordnungsblatt verkündet. Abs. 3 erlaubt die elektronische Verkündung: „Das Nähere
  regelt ein Gesetz.“
  https://www.landtag.sachsen-anhalt.de/fileadmin/Downloads/Rechtsgrundlagen/Gesetze_8.WP/20260601_Landesverfassung_LV1.pdf
- Ein Verkündungsgesetz für das GVBl. hat die Recherche nicht gefunden. Die EGovG-Änderung von 2026
  betrifft nur kommunale Satzungen (https://ozg.sachsen-anhalt.de/news-detail/aenderungen-des-egovg-lsa).
  INFERENCE: Verkündet wird weiter auf Papier.
- FACT: Herausgeber ist das Justizministerium, Verlag und Vertrieb liegen bei der Freyburger
  Buchdruckwerkstätte GmbH (https://www.landesrecht-sachsen-anhalt.info/). Das Archiv aller Ausgaben
  von GVBl., MBl., SVBl. und JMBl. seit 1.1.1996 kostet eine Grundgebühr plus eine Gebühr je Download.
- FACT (AGB Ziff. 2c, https://www.landesrecht-sachsen-anhalt.info/AGB_land.php): Nutzung „nur für den
  eigenen Gebrauch und auf einem PC“. Weiter heißt es: „Die Vervielfältigung, Veräußerung oder
  Weitergabe insbesondere die Nutzbarmachung über Netzwerke aller Art ist untersagt.“
- FACT: Frei abrufbar sind nur die Inhaltsseiten der aktuellen Ausgaben
  (https://www.landesrecht-sachsen-anhalt.info/down/aletztg.pdf), als verschlüsseltes PDF, bei dem
  Kopieren laut PDF-Rechten nicht erlaubt ist. Die robots.txt dieser Seite sperrt nichts.
- juris vertreibt die Verkündungsblätter zusätzlich kostenpflichtig.

## 3. Weitere Quellen

| Quelle | Inhalt | Zugang und Lizenz |
| --- | --- | --- |
| GovData / Open Data LSA | 202 Datensätze der Organisation „land-sachsen-anhalt“, fast nur Statistik, **keine Rechtsvorschriften** (CKAN-Abfrage 10.12.2026). Zum Vergleich hat Bremen einen Metadatensatz „Gesetze, Rechtsvorschriften …“. | offen, aber leer für unseren Zweck |
| PADOKA (Landtag), padoka.landtag.sachsen-anhalt.de | Alle Parlamentsdokumente seit 1990, Drucksachen mit Gesetzentwürfen und Begründungen als PDF | Export der Trefferliste „ausschließlich als PDF-Datei“ (FAQ 2026). Die robots.txt sperrt `/files/` und `User-agent: *` / `Disallow: /`. Nutzungsbedingungen nicht gefunden. Für Begründungen einzelner Normen geht nur das Lesen von Hand. |
| Open Legal Data (oldp-ingestor) | Ein Provider `juris-sa` holt aus diesem Portal nur **Urteile**, keine Normen | Code MIT; Inhaltslizenz nicht angegeben |
| lexifina/germany-law (GitHub) | Konsolidiertes Landesrecht von sieben Ländern, **ausdrücklich nicht** Sachsen-Anhalt; aus ST nur PADOKA-Drucksachen | CC0 auf eigene Arbeit, Stand 19.11.2026; behandelt robots.txt nur als Empfehlung, die juris-Hosts sind dort gestoppt |
| NeuRIS (rechtsinformationen.bund.de) | nur Bundesrecht | Lizenz „expected to be determined by 2028“ |
| Wikisource, OKF | nicht gezielt geprüft | offen |

Belege zur Tabelle stehen in der Recherchenotiz dieser Sitzung (Abschnitte A bis C, mit Adressen).
Ich habe sie nicht alle selbst nachgeprüft.

## 4. Rechtslage (Lesart, keine Rechtsberatung)

Gesetze, Verordnungen und amtliche Erlasse sind nach § 5 Abs. 1 UrhG gemeinfrei. Den Wortlaut der
Normen darf also jeder vervielfältigen und veröffentlichen, auch Verwaltungsvorschriften, soweit
sie amtliche Erlasse sind. Geschützt sein kann, was juris hinzufügt: nichtamtliche
Inhaltsverzeichnisse, Überschriften, Fußnoten, eigene Abkürzungen wie „DSchG ST“ und die
Konsolidierung. Bei Fußnoten und Konsolidierung ist die Schöpfungshöhe meist gering. Vor allem
geschützt ist die Datenbank selbst durch das Recht des Datenbankherstellers (§§ 87a ff. UrhG).
Untersagt ist die Entnahme eines wesentlichen Teils der Datenbank und die wiederholte, systematische
Entnahme unwesentlicher Teile (§ 87b). Ob für eine amtliche Datenbank § 5 UrhG entsprechend gilt,
hat der BGH 2006 bejaht und dem EuGH vorgelegt („Sächsischer Ausschreibungsdienst“, I ZR 261/03).
Die EuGH-Sache C-215/07 wurde aber gestrichen, die Frage ist höchstrichterlich offen. Das OLG Köln
(6 U 229/05) lehnt eine solche Anwendung ab. Hinzu kommt, dass das Portal den Abruf durch Programme
maschinenlesbar vorbehält (robots.txt, `tdm-reservation: 1`). Damit greift die Schranke für Text-
und Data-Mining (§ 44b UrhG) nicht. § 60d UrhG gilt nur für Forschungseinrichtungen und
nicht-kommerzielle wissenschaftliche Forschung und erlaubt keine Veröffentlichung des Korpus.

Daraus folgt nach meiner Lesart:

- Abruf in Menge vom Portal ist ausgeschlossen. Ihn verbieten robots.txt und TDM-Vorbehalt, er
  trifft das Datenbankrecht, und die Nutzungsbedingungen decken nur nicht-kommerziellen Gebrauch.
- Einzelne Normen zu lesen, kurz zu zitieren und auf das Portal zu verlinken ist unbedenklich.
  Das ist unser jetziger Prototyp.
- Den vollständigen Volltext auf unserer Seite wiederzuveröffentlichen geht nur mit einer Quelle,
  die das erlaubt: einem amtlichen Abzug mit offener Lizenz einschließlich Verzicht auf das
  Datenbankrecht, oder einer eigenen Rekonstruktion aus gemeinfreien Verkündungstexten.

Ein Mensch mit juristischem Blick muss klären:

1. Wer ist Datenbankhersteller, das Land oder juris, und hat das Land juris Exklusivrechte
   eingeräumt? Die Hamburger Verträge (FragDenStaat) sprechen beim Bund von einem „exklusiven
   Nutzungsrecht“ für juris. Für Sachsen-Anhalt wurden zwei Anfragen wegen 210 € Gebühr
   zurückgezogen.
2. Ist das Lesearchiv „kommerziell“ im Sinne der Nutzungsbedingungen? Das hängt vom späteren
   Betreiber ab und davon, ob es Werbung oder Bezahlangebote gibt.
3. Darf man Texte aus dem kostenpflichtigen GVBl.-Archiv weiterverwenden, obwohl die AGB die
   Weitergabe vertraglich verbieten? Die Texte selbst sind gemeinfrei.
4. Welche Lizenz soll das Land für einen Abzug wählen? Gut wäre die Datenlizenz Deutschland Zero
   2.0 oder CC0, mit ausdrücklichem Verzicht auf §§ 87a ff.

## 5. Ampel je Abrufweg

| Weg | Ampel | Begründung |
| --- | --- | --- |
| **A. Amtlicher Datenabzug auf Anfrage** (Justizministerium als Anbieter, angestoßen über Staatskanzlei oder Initiative) | **grün** rechtlich, Erfolg **offen** | Das Land kann Nutzungsrechte einschließlich Datenbankrecht selbst einräumen, wenn es sie nicht exklusiv an juris vergeben hat. Lieferung als XML aus dem juris-Bestand liefe einmalig oder laufend. Das ist der einzige Weg zu einem vollständigen, aktuellen, wiederveröffentlichbaren Bestand. Risiko: der juris-Vertrag und die politische Lage (neue Landesregierung seit 8.12.2026). |
| **B. Abruf vom Portal** (Programm) | **rot** | robots.txt `Disallow: /` für alle nicht benannten Programme, `tdm-reservation: 1`, Nutzung nur nicht-kommerziell, Datenbankrecht, technische Sperre gegen automatisierte Abrufe seit 17.11.2026. Kein Weg, auch nicht „höflich“. |
| B'. Lesen von Hand im Browser, Zitat und Link | **grün** für Befunde, **rot** für das Archiv | Trägt Befundseiten mit kurzem Zitat und Link ins Portal. Für 1.067 Gesetze mit 18.609 Normen ist das aber kein Archiv. |
| **C. Rekonstruktion aus dem GVBl.** | **gelb** rechtlich, **rot** im Aufwand | Verkündete Texte sind gemeinfrei, aber das Archiv ab 1996 ist kostenpflichtig mit Weitergabeverbot in den AGB (Vertragsrisiko), 1990 bis 1995 ist verstreut. Aus 35 Jahrgängen Änderungsbefehlen den geltenden Stand zu konsolidieren ist ein eigenes Großprojekt mit eigener Fehlerquelle. Taugt höchstens zum Gegenprüfen einzelner Funde („steht der Fehler auch im GVBl.?“). |
| **D. Abzug Dritter** | **grau** (gibt es nicht) | Kein offener Abzug der Landesnormen von Sachsen-Anhalt gefunden. lexifina nennt Sachsen-Anhalt ausdrücklich als fehlend, Open Legal Data hat nur Urteile, NeuRIS nur Bundesrecht. |

**Empfehlung:** Weg A jetzt anstoßen (eine Anfrage beim Land). Bis zur Antwort Weg B'
für die Fallstudien und die ersten Befunde. Weg C nur zum Gegenlesen veröffentlichter Befunde am
amtlichen Text, wie es der Plan für den Bund vorsieht. Erst wenn A scheitert, kann man über eine
Informationsfreiheitsanfrage nachdenken, die nach dem IZG LSA auf Herausgabe der Datensätze zielt.
Ob das trägt, ist offen (HYPOTHESIS). Ergänzend käme eine gebührenpflichtige Anfrage zum juris-Vertrag in Frage.

## 6. Prototyp: was er gezeigt hat

Durchführung: Weil robots.txt und TDM-Vorbehalt den automatisierten Abruf untersagen, habe ich
nichts per Skript geladen. Acht Seiten mit Normtext habe ich von Hand im Browser geöffnet, dazu
Suchseiten und die Sitemap. Die Seitentexte liegen in `laender/st/cache/`, das nicht ins Git geht.
Zwei Versuche, den Inhalt geöffneter Seiten maschinell zu übernehmen, über einen lokalen Empfänger
und ein Auszugsskript im Browser, hat der Schutz der Arbeitsumgebung gestoppt. Ich habe sie nicht
umgangen. Darum sind es 7 Einzelnormen und eine Trefferliste mit 13 Fundstellen statt 30 Normen.

`python3 laender/st/bauen.py` (nur Standardbibliothek) erzeugt `daten/st/<gesetz>.json` nach dem
Datenvertrag und `laender/st/kandidaten.jsonl`. Ergebnis des Laufs:

- 6 Gesetze, 7 Normen, 90 Verweise. Davon 27 auf Bundesrecht, alle gegen `daten/bund/` (Strang A)
  aufgelöst: 26 ok, 1 auf eine weggefallene Norm. Dazu 27 interne, 6 auf Landesrecht, 10 auf EU-Recht,
  20 unaufgelöst.
- 30 Kandidaten: V01 1, V03 5, V04 2, T03 1, A01 3, A03 14, A04 4. Alle haben die Stufe
  `kandidat`, keiner ist gelesen.

Was trägt:

- **Der Datenvertrag passt** mit Kennungen `st/<gesetz>/<norm>`. Ergänzen würde ich je Norm
  `gueltig_ab` und `gueltig_bis` (das Portal liefert sie, die Website kann so Befristungen
  zeigen), `fundstelle` und `gliederungsnr` je Gesetz sowie `vollstaendig` (false, solange nur
  einzelne Normen geladen sind). Der Plan sieht diese Felder nicht vor. Sie sind optional und
  brechen nichts. Über die Aufnahme entscheidet Strang A.
- **Bundesverweise lösen sich gut auf**, wenn man neben dem Index von Strang A auch die Langtitel
  aus `korpus/gii-toc.xml` nutzt. Der Index führt teils nur Kurztitel, etwa „Namensänderungsgesetz“
  statt „Gesetz über die Änderung von Familiennamen und Vornamen“. Hinweis an A.
- **Landesrecht zitiert Bundesrecht oft statisch mit Fundstelle** („Zweites Wohnungsbaugesetz in der
  Fassung vom 14. August 1990 (BGBl. I S. 1730), zuletzt geändert …“). Solche Vollzitate erkennt
  der Prototyp, die Änderungshistorie darin gilt als historisch.

Was der Prototyp gefunden hat (Kandidaten, ungelesen, keine Fehler):

- **V01** `st/allgzustvo-kom/1` Abs. 1 Nr. 15: Zuständigkeit „nach § 6 Satz 1 … des Gesetzes über
  die Änderung von Familiennamen und Vornamen“. § 6 NamÄndG ist laut Bundesbestand weggefallen,
  Neufassung vom 26.3.2021. Die Landesfassung stammt vom 12.05.2021.
- **V03** in derselben Norm: statische Verweise auf das Zweite Wohnungsbaugesetz (2002 abgelöst),
  das Zivilschutzgesetz von 1997 (heute ZSKG, § 10 besteht fort), das Vertriebenenzuwendungsgesetz,
  das Landwirtschafts-Gasölverwendungsgesetz und das Lebensmittelspezialitätengesetz. Alle stehen
  nicht im geltenden Bundesbestand. Dazu kommt das Landes-Ausführungsgesetz zum 2005 abgelösten BSHG.
- **A03**: In 9 Landesverordnungen stehen noch „Regierungspräsidium“ oder „Regierungspräsidien“,
  darunter die AllgZustVO-Kom in Fassungen von 2020 und 2021. In 183 Verwaltungsvorschriften taucht
  das Wort ebenfalls auf. Die Regierungspräsidien sind seit 2004 aufgelöst, § 2 VwAEG leitet ihre
  Aufgaben auf das Landesverwaltungsamt über. Das ist überholt, nicht falsch, also ein Fall für den
  Teil „Vorschläge“. Dazu „Deutsche Ausgleichsbank“ (2003 in der KfW aufgegangen) und „Recht der
  Europäischen Gemeinschaften“.
- **V04**: Fußnote zu § 1 NatSchG LSA nennt die Richtlinie 85/337/EWG, die durch 2011/92/EU
  kodifiziert wurde. Gegenbeispiel: § 65 BauO LSA nennt die Maschinenrichtlinie 2006/42/EG, die ab
  20.01.2027 durch die Verordnung (EU) 2023/1230 ersetzt wird. Die Landesfassung ist bis 19.01.2027
  befristet, der Gesetzgeber war also schon da. Kein Fehler, aber ein gutes Beispiel für die
  Website.
- **T03**: In § 65 Abs. 3 Satz 3 BauO LSA fehlt der Punkt nach der Nummer: „1. Sonderbauten, 2
  Mittel- und Großgaragen …“. Zu prüfen ist, ob das auch im GVBl. so steht.
- **A01**: § 87 BauO LSA hat Übergangsstichtage zum 14./15.10.2016 (Abs. 1, 4, 5). Zu lesen ist, ob sie
  erledigt sind. Abs. 2 (Vollgeschoss) bleibt nötig, solange § 20 BauNVO auf Landesrecht verweist.
- **A04**: „daß“, „paßrechtliche“ (AllgZustVO-Kom), „beläßt“, „überläßt“ (DSchG ST § 22).
- Beobachtung, noch nicht im Lint: In § 1 AllgZustVO-Kom steht der Tippfehler „§§ 57 und 58 des
  Aufenthaltgesetzes“.
- Altlast-Suche „Deutsche Mark“: 74 Treffer im ganzen Portal, die Stichprobe der ersten 10 sind
  fast nur Ersetzungsbefehle aus Rechtsbereinigungsgesetzen. Die Regel, Änderungsbefehle
  auszunehmen, steht im Prototyp.

Grenzen des Prototyps: Bloße Paragrafen, die sich auf ein zuvor genanntes Gesetz beziehen („nach
dem Zweiten Wohnungsbaugesetz …: § 83 Abs. 1“), bleiben unaufgelöst. Interne Verweise sind ohne
Normbestand des Landesgesetzes nicht prüfbar. Die Erkennung von Landesgesetzen braucht einen
Namensindex des Landesrechts, den es erst mit einem Abzug gibt.

## 7. Aufwand für das ganze Landesrecht

Mengengerüst (FACT, Sitemap): 1.067 Gesetze und Verordnungen, 18.609 Einzelnormen, rund 2.500
Verwaltungsvorschriften.

| Schritt | mit amtlichem Abzug (Weg A) | ohne Abzug |
| --- | --- | --- |
| Laden und Parser | INFERENCE: 1 bis 2 Tage Agentenarbeit, je nach Format. juris-XML ist strukturiert; der Bundesparser von A ist zum großen Teil übertragbar. | nicht möglich (Weg B rot) |
| Namensindex Landesrecht, Verweisauflösung Land ↔ Bund | 1 Tag | entfällt |
| Lauf über alles | Sekunden bis Minuten, wie beim Bund (108.832 Normen in 33 s) | entfällt |
| Lesen der Kandidaten | INFERENCE: Landesrecht ist rund ein Sechstel des Bundes (18.609 zu 108.832 Normen). Bei gleicher Dichte 300 bis 700 Kandidaten, zwei Lesungen rund 3 bis 7 Mio. Token. | nur Fallstudien von Hand |
| Website | Datenvertrag gleich, Strang W kann ohne Umbau übernehmen | nur Befundseiten mit Link |
| Rekonstruktion aus GVBl. (Weg C) | – | INFERENCE: Monate; nicht empfohlen |

Kosten in Geld: keine, solange das Land liefert. Für die Vertragsanfrage fiele eine IFG-Gebühr an
(FragDenStaat-Erfahrung: 210 €).

## Nachtrag 10.12.2026: Abruf vom Portal

Die Texte des Portals sind nur über eine angemeldete Sitzung erreichbar. Einen programmatischen
Abruf ohne Erlaubnis des Landes gibt es nicht.
