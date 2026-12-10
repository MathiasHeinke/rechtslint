# Strang B: Altlasten und EU

Prüft das Bundesrecht (`daten/bund/`, Stand der Quelle 2026-12-10) auf Altlasten: abgelaufene Fristen (A01),
alte Währung (A02), alte Behörden und Staaten (A03), alte Rechtschreibung (A04), Verweise auf aufgehobene
Gesetze (V03) und auf nicht mehr geltendes EU-Recht (V04).

**Überholt ist nicht falsch.** Eine Altlast ist ein Text, der nicht mehr zum heutigen Rechtsstand passt. Ob sie
rechtlich schadet, ist eine zweite Frage: DM-Beträge gelten kraft Art. 14 VO (EG) Nr. 974/98 als Euro-Beträge,
alte Ressortnamen werden nach § 1 ZustAnpG gelesen, aufhebende EU-Akte erklären Verweise auf den alten Akt meist
zu Verweisen auf den neuen (Entsprechungstabelle). Das steht je Befund in `notiz`. Vorschläge stehen nur in
`vorschlag`. Alle Befunde haben `stufe` `kandidat` oder `gelesen` (in einer Stichprobe als echt gelesen), nie
`bestaetigt`, `herkunft` `ungeprueft` und `pruefstufe` nach PLAN.md.

## Aufruf

```bash
python3 eu.py          # V04, rund 1 min mit Cache; fragt CELLAR nur für neue CELEX-Nummern
python3 altlasten.py   # A01 bis A04, rund 2 min
python3 v03.py         # V03, rund 6 min; braucht befunde/A01.jsonl (erledigte Gesetze)
python3 stufen.py      # setzt stufe=gelesen nach den Stichproben, ergänzt pruefstufe und herkunft
python3 stichprobe.py ziehen <code> <klasse>   # 50 Kandidaten, Seed 20261210
python3 stichprobe.py woerter                  # A04 auf Wortebene
python3 stichprobe.py quote
python3 quelle.py <gesetz> [<bez>]             # Norm zum Nachlesen
```

`quelle.py` ist die einzige Stelle, die `daten/bund/` liest. `cache/` wird nicht eingecheckt (CELLAR-Antworten,
Teilklon des Verlaufs von QuantLaw/gesetze-im-internet, Zwischenstände).

## Ergebnis (Lauf 2026-12-10)

| Code | Kandidaten | Gesetze | Klassen | Trefferquote (letzte Runde, 50 gelesen) |
| --- | --- | --- | --- | --- |
| V03 | 2.245 | 522 | regel 451, historisch 1.794 | regel: 78 % (39/50); Runde 1 vor Filter 18 % |
| V04 | 6.480 | 824 | regel 2.871, titel 3.130, umsetzungshinweis 191, aenderungsangabe 193, historisch 95 | regel: 90 % (45/50); Runde 1 vor Titelfilter 44 % |
| A01 | 4.418 | 1.934 | gesetz_ganz 472, norm_ganz 735, norm_teilweise 3.211 | norm_ganz: 80 % (40/50); Runden davor 46 %, 52 %. gesetz_ganz: 55 % (26/47) vor dem Filter für Euro-Gedenkmünzen; danach in derselben Probe 26/26, nicht frisch gemessen |
| A02 | 1.138 Normen | 443 | regelbetrag 83, bezug 85, historisch 970 | regelbetrag: 62 % (18 echt, 11 falsch, 21 unklar); Runde 1 30 % |
| A03 | 6.322 | 1.013 | bezeichnung_in_regel 3.356, historisch 2.966 | bezeichnung_in_regel: 69 % (34/49) |
| A04 | 1.661 Gesetze | 1.661 | 23.008 Wörter, 356 Gesetze gemischt | Wortebene: 98 % (46/47; 3 Ziehungen entfielen, siehe Datei) |

Zählung je Gesetz: `zaehlung/<code>.tsv`. Stichproben mit Urteil und Begründung: `befunde/stichproben/`
(`A0*`, `V03*`, `V04*`; `-runde1`/`-runde2` sind die Runden vor dem Nachschärfen).

## Tabellen

- `aufgehobene-gesetze.tsv`: 1.111 Gesetzesnamen, die im Korpus genannt werden, aber keinem geltenden Gesetz
  gehören, mit Status, Datum, Aufhebungsakt, Nachfolger, Quelle. Quelle ist der Standvermerk der letzten Fassung im
  Verlauf von QuantLaw/gesetze-im-internet oder die Handtabelle.
- `aufgehoben_hand.tsv`: 54 Namen, die der Verlauf nicht abdeckt (vor 2019 aufgehoben). 38 davon hat eine zweite
  Instanz (Sonnet 5.5) am BGBl-Scan gegengeprüft: 25 bestätigt, 12 korrigiert, 1 offen (Bedarfsgegenständegesetz,
  vermutlich Namensrest des LMBG). Bundesbaugesetz, Bundesergänzungsgesetz und LMBG sind umbenannt, nicht
  aufgehoben. Die übrigen Zeilen tragen „Kenntnis, BGBl-Stelle nicht nachgeprüft“.
- `eu-akte.tsv`: 3.074 zitierte EU-Akte mit CELEX, Geltung laut CELLAR, Aufhebungsakt, letztem Nachfolger.
- `eu-zitatfehler.tsv`: 19 Zitate, deren CELEX es nicht gibt, aber eine andere Aktart mit gleicher Nummer
  (z. B. „Richtlinie (EU) 2019/2115“, es gibt nur die Verordnung). Das sind Kandidaten für T02 bei Strang A.

## Methode und Lehren

- **V04:** CELEX aus dem Zitat bilden (Richtlinie Jahr/Nr., Verordnung Nr./Jahr, ab 2015 Jahr/Nr. auch mit
  „Nr.“), dann CELLAR-SPARQL in VALUES-Blöcken zu 150 mit festen Prädikaten (`resource_legal_in-force`,
  `date_end-of-validity`, `repeals_resource_legal`). Ein FILTER über alle Prädikate hängt. Die Hälfte aller
  Treffer steht im **Titel eines anderen Akts** („DSGVO … zur Aufhebung der Richtlinie 95/46/EG“): alle 175
  Nennungen von 95/46/EG sind von dieser Art, keine ist ein Verweis. Klasse `titel`.
- **V03:** Gesetzesnamen nur aus den eigenen Titeln, Abkürzungen und Klammernamen eines Gesetzes. Ein Index aus
  fremden Titeln („Bekanntmachung zu § 4 des Warenzeichengesetzes“) erzeugt Scheinbestand. Nennungen in selbst
  erledigten Gesetzen (Rentenanpassungsgesetze, Änderungsgesetze, Einigungsvertrag), Inhaltsübersichten und bei
  „… der Deutschen Demokratischen Republik“ sind historisch.
- **Verschwinden ist keine Aufhebung:** Das Portal hat am 8., 12. und 13.05.2026 rund 760 Vertragstexte ohne
  Aufhebungsvermerk entfernt.
- **A01:** Datumsrollen (Frist, Stichtag, Zitatdatum). „In der bis … geltenden Fassung“ und Altfall-Stichtage
  sind keine Fristen. Eine Norm ist nur „ganz erledigt“, wenn die Absätze mit vergangener Frist mindestens 60 % des
  Texts tragen. Euro-Gedenkmünzen bleiben Zahlungsmittel, ihre Bekanntmachung ist nicht erledigt.
- **A02:** Je Norm statt je Betrag zählen. Erledigte Jahresakte, Umstellungs- und Entschädigungsrecht vorab als
  historisch ausschließen.
- **A03:** Eingangs- und Schlussformeln sowie Organisationserlasse nennen das damalige Ressort zu Recht.
- **A04:** `eß` nur ohne vorangehendes `i` (sonst zählt „schließlich“).

## Offen

- A01 gesetz_ganz nach dem Münzfilter neu ziehen. A02 regelbetrag hat 21 von 50 „unklar“ (Betrag in erledigtem
  Teil oder Altfall), braucht eine zweite Lesung.
- V03: 739 genannte Namen ohne geklärten Status (z. B. Besoldungs-Übergangsverordnung, Freizügigkeitsgesetz,
  Altsparergesetz, Bundesdisziplinarordnung, Währungsgesetz, Reichsabgabenordnung). „Berggesetz“ trifft vor allem
  Landes- und DDR-Berggesetze (§ 176 BBergG zählt sie auf); der Name ist mehrdeutig.
- 238 nicht geltende EU-Akte haben in CELLAR keinen Aufhebungsakt (Ablauf oder Befristung); dort fehlt der Nachfolger.
- Keine Herkunftsprüfung am Gesetzblatt: alle Befunde `herkunft=ungeprueft`.
