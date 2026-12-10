# Größen und Grenzen (Strang E, L2)

Diese Prüfung liest aus jedem geltenden Absatz des Bundesrechts die Zahlen mit Einheit
heraus und sucht zwei Fehlerarten:

- **Q01**: Ein Bereich ist leer oder eine Staffel hat ein Loch oder eine Doppelbelegung.
  Beispiel: „unterhalb von zwei Stunden“ und „oberhalb von zwei Stunden“. Für genau zwei
  Stunden gilt dann keine Stufe.
- **Q02**: Im selben Gesetz steht dieselbe Schwelle für dieselbe Bezugsgröße einmal streng
  („weniger als 200 Euro“) und einmal nicht streng („nicht mehr als 200 Euro“).

Alle Befunde sind Kandidaten (`stufe: kandidat`, `herkunft: ungeprueft`). Die Urteile in den
Stichproben sind eine erste eigene Lesung. Das ist keine Bestätigung.

## Aufruf

```bash
python3 pruefungen/groessen/pruefen.py                 # aus der Projektwurzel, etwa 2 Minuten
cd pruefungen/groessen && python3 -m unittest          # 29 Grenzwerttests
python3 pruefungen/groessen/stichprobe.py lesen Q01    # Lesebogen der 50er-Stichprobe
python3 pruefungen/groessen/stichprobe.py schreiben Q01 runde5   # Urteile aus urteile/ → befunde/stichproben/
```

Ein Lauf schreibt `tabelle/<gesetz>.jsonl` (alle Größen je Gesetz, 54 MB, nicht im Git),
`uebersicht.md` (Zählungen) sowie `befunde/Q01.jsonl` und `befunde/Q02.jsonl`.

## Vorgehen

**Extraktion** (`groessen.py`). Je Absatz werden die angeklebten Satznummern entfernt
(„2Im Fall“ im EStG) und Sätze, Listenpunkte und Tabellenzellen getrennt. Erkannt werden:
Euro (in Cent), DM und RM (nur markiert), Fristen und Dauern, Kalenderdaten (der 31. Juni
wird als ungültig markiert), Altersgrenzen („bis zur Vollendung des 67. Lebensjahres“ ist
`< 67`), Prozent einschließlich „vom Hundert“, Bruchteile und Mengen mit Einheit (kg, m, kW,
km/h …). Dazu kommen Anzahlen mit Zählnomen („50 Beschäftigten“). Zahlen dürfen
Tausenderpunkte, Tausenderleerzeichen („1 000“, auch schmale Leerzeichen), Dezimalkommas,
Millionen oder Milliarden tragen oder ausgeschrieben sein („vierundzwanzig“, „eineinhalb“).
Zahlen nach „§“, „Absatz“ oder „Nummer“ sind Bezeichner und keine Größen. Das
Vergleichszeichen kommt aus den Wörtern davor („höchstens“, „mehr als“, „bis zu“,
„gleich oder mehr als“) oder danach („übersteigt“, „nicht unterschreitet“, „oder mehr“).
Intervalle kommen aus „von X bis Y“, „zwischen X und Y“ und „X bis Y“. Daten in Zitaten
(„Gesetz vom 12. Dezember 2019 (BGBl. …“) gelten als Zitat und nicht als Grenze. Die
Bezugsgröße ist das nächste Nomen vor der Zahl.

**Q01** (`pruefen.py`) hat vier Regeln: umgekehrte Intervalle, Daten „vom D1 bis D2“ mit
D1 > D2, widersprechende Grenzen im selben Satz für dieselbe Bezugsgröße und vor allem
Staffeln. Staffeln sind benachbarte Bedingungen gleicher Art und Einheit im selben Satz, in
Listenpunkten oder in Tabellenzeilen. Verglichen wird jeweils die Obergrenze einer Stufe mit
der Untergrenze der nächsten. Ganzzahlige Bereiche (Cent, Tage, Lebensjahre, Daten) und
stetige Bereiche werden getrennt behandelt. Stichtagspaare („nach dem 13. Juli 2017
erhoben“ / „vor dem 13. Juli 2017 erhoben“) zählen nur, wenn beide dasselbe Ereigniswort
tragen. Nicht als Staffel gelten:

- Cent-Lücken zwischen vollen Euro, wenn eine Rundungsregel greift: im Gesetz selbst, in
  einem Verweisziel der Norm oder in einem Gesetz, dessen Titel im Absatz genannt wird
  (ALG § 32 Abs. 2 rundet auf volle Euro ab, und die BGL-Verordnungen nennen das ALG)
- absteigend geschriebene Intervalle („100 % bis 91 %“)
- Fristen ab einem Ereignis („frühestens … spätestens“)
- Gebührenrahmen am Zeilenende einer Tabelle

**Q02** fasst je Gesetz alle Grenzen nach (Art, Einheit, Wert, Bezugsgröße, Richtung)
zusammen. Gemeldet wird eine Gruppe, die strenge und nicht strenge Varianten hat und sich
auf mindestens zwei Sätze verteilt. Die Minderheit wird als `ort` gemeldet, die Mehrheit als
`gegenstelle`. Fristen und Dauern sind ausgenommen, siehe Schwächen.

## Zahlen (Lauf vom 10.12.2026)

- 6.153 Gesetze gelesen, 5.782 davon mit Größen, zusammen 195.113 Größen (Aufteilung nach
  Art und Zeichen in `uebersicht.md`)
- **Q01: 63 Kandidaten** in 53 Gesetzen: 32 Staffellücken, 26 Überlappungen, 3 umgekehrte
  Intervalle, 2 widersprechende Grenzen
- **Q02: 53 Kandidaten** in 31 Gesetzen

## Stichproben (Seed 20261210, je 50, gelesen)

| Runde | Q01 echt / gewollt / Lesefehler | Q02 echt / gewollt / Lesefehler | Änderung davor |
| --- | --- | --- | --- |
| 1 | 5 / 9 / 36 (aus 1.245) | 18 / 25 / 7 (aus 80) | erster Lauf |
| 2 | 13 / 11 / 26 | **24 / 21 / 5** (aus 53) | Q01: Bündelung je Absatz, gleiche Bezugsgröße, keine Disjunktion; Q02: ohne Dauern, verschiedene Sätze |
| 3 | 23 / 8 / 19 | | Rundung über Verweise, Ereigniswort für Stichtage |
| 4 | 27 / 11 / 12 | | relative Fristen, absteigende Intervalle, „oberhalb von“ |
| 5 | **34 / 5 / 11** (aus 63) | | Rundung über Gesetzestitel, Gebührenrahmen |

Ab Runde 5 (Q01) und Runde 2 (Q02) wurden Fälle, die schon in einer früheren Runde gelesen
waren, mit ihrem Urteil übernommen. Der Abgleich lief bei Q01 über (Ort, Absatz, Regel) und
bei Q02 über den Gruppenschlüssel. Neu gelesen wurden 5 Fälle (Q01) und 17 Fälle (Q02). Die
Urteile mit Begründung stehen in `befunde/stichproben/Q01.tsv` und `Q02.tsv`, alle Runden
unter `-rundeN.tsv`, die Rohurteile unter `urteile/`.

**Q01 erreicht 34/50.** **Q02 bleibt bei 24/50.** Ursache: Die übrigen „gewollt“-Fälle
unterscheiden sich von den echten nur darin, ob beide Stellen dieselbe Rechtsfrage regeln.
Beispiele sind Mindestbesetzung gegen Anwendungsbedingung (AktG § 84/§ 393a: „mindestens
zwei Personen“ / „mehr als zwei Personen“), zwei verschiedene Richtlinien (EG-FGV) oder
verschiedene Anlagenarten. Gleiche Zahl, Einheit und Bezugswort reichen dafür nicht. Weitere
Wortlisten würden echte Fälle mit wegschneiden. Hier braucht es eine Lesung auf L3 oder ein
Sprachmodell, das die Regelungsfrage beider Stellen vergleicht.

## Im Browser gegengelesen (gesetze-im-internet.de, 10.12.2026)

Der Wortlaut auf gii stimmt in allen sechs Fällen mit dem Korpus überein:

1. **VVG § 204 Abs. 1** (Q01): Der Wechsel in den Basistarif setzt voraus, dass die
   Krankheitskostenversicherung „nach dem 1. Januar 2009 abgeschlossen wurde“ (Buchst. a)
   oder „vor dem 1. Januar 2009 abgeschlossen wurde“ (Buchst. c). Dieselbe Lücke steht in
   Nr. 2 a/b. Ein Vertragsschluss am 1. Januar 2009 fällt unter keinen Buchstaben.
2. **EStG § 52 Abs. 25a** (Q01): „erstmals für Veräußerungen … nach dem 31. Juli 2019
   anzuwenden“ / auf Antrag „auch für Veräußerungen … vor dem 31. Juli 2019“. Der 31. Juli
   selbst ist ungeregelt. Dieselbe Bauart hat Abs. 6 mit „nach“ / „vor dem 5. Mai 2006
   angeschafft“.
3. **BBesG § 50d Abs. 2** (Q01): Rückkehrzeiten „unterhalb von zwei Stunden, 500 Euro“ und
   „oberhalb von zwei Stunden bis zwölf Stunden, 300 Euro“. Für genau zwei Stunden gibt es
   keine Vergütungsstufe.
4. **GewO § 150a Abs. 2 Nr. 3** (Q02): „auch wenn die Geldbuße weniger als 200 Euro beträgt“.
   § 149 Abs. 2 Nr. 3 trägt erst bei „mehr als 200 Euro“ ein, § 153 Abs. 7 spricht von „nicht
   mehr als 200 Euro“. Eine Geldbuße von genau 200 Euro fällt aus § 150a heraus.
5. **LuftVZO Anlage 1** (Q01): „einmotorig bis 2 000 Kilogramm“ (E) und „einmotorig von
   2 000 bis 5 700 Kilogramm“ (F). Dieselbe Doppelbelegung gibt es bei 5 700 und 14 000 kg.

**Herabgestuft nach dem Gegenlesen:** KWKAusV § 8 Abs. 3 („mehr als 500 Kilowatt“ / „weniger
als 500 Kilowatt“). Eine Gebotsmenge von genau 500 kW kann bei einem Generator unter 500 kW
nicht vorkommen. Bei größeren Generatoren verlangt Satz 1 wie das KWKG ausdrücklich „mehr
als 500“. Die Lücke hat also keine Folge; das Urteil steht jetzt auf „gewollt“.

## Schwächen

- **Bezugsgröße.** Das nächste Nomen vor der Zahl verfehlt oft die gemeinte Größe. Dann
  werden Tabellenspalten vermischt (BEG § 31, D-V Anlage 9, MilchQuotV § 43), Täter und
  Opfer gepaart (StGB § 182 Abs. 3) oder Kennziffern als Intervall gelesen („44-46 bis
  900 m“). Daher kommen die meisten verbliebenen Lesefehler.
- **Stichtagspaare.** Das Ereigniswort ist nur das erste Inhaltswort nach dem Datum. Fälle
  wie „Abschnitte eines vor dem … begonnenen Vorhabens, wenn sie nach dem … begonnen werden“
  (KHSFV § 11, KHTFV § 4) bleiben Lesefehler. Viele echte Stichtagslücken fallen auf Neujahr
  und sind praktisch folgenarm.
- **Rundung.** Die Rundungserkennung ist grob. Sie unterdrückt alle Cent-Lücken eines
  Gesetzes, das irgendwo „volle Euro“ sagt. Dabei ging LAG § 278a verloren, in Runde 1 als
  echt gelesen.
- **Folgen.** Ob eine Lücke eine Folge hat, zeigt erst das Lesen (KWKAusV). „Echt“ heißt hier
  nur: Der Wortlaut hat die Lücke.
- **Q02.** Dauern sind ausgenommen, weil in Runde 1 elf von dreizehn Dauerfällen gewollt
  oder falsch gelesen waren (Strafrahmen, verschiedene Fristen). Dadurch fehlt jetzt auch
  der echte Fall BAföG § 10 / § 15 („Kind unter 14 Jahren“ / „bis zu 14 Jahren“). Grenzen
  aus verschiedenen Gesetzen werden nicht verglichen, auch nicht bei einer gemeinsamen
  Verordnungsermächtigung.
- **Zahlwörter.** Zusammengesetzte Bruchzahlwörter („dreiunddreißigeindrittel vom Hundert“)
  erkennt der Extraktor nicht.

## Brächte ein dünner Lean-Rest etwas?

Kaum, jedenfalls nicht für diese Befunde. Die Arithmetik ist trivial: Ob „bis 2 000“ und
„von 2 000 bis 5 700“ sich überlappen, entscheidet ein Ganzzahlvergleich. Die Fehler
entstehen beim Herauslesen der Bedingung und beim Urteil, ob zwei Stellen dieselbe Sache
meinen. Beides kann Lean nicht. Lohnen würde sich ein formaler Rest erst dort, wo ein
Gesetz eine ganze Funktion festlegt und Eigenschaften über einen ganzen Bereich gelten
müssen. Beispiele sind lückenlose Abdeckung aller Einkommen, Monotonie oder Stetigkeit an
den Tarifgrenzen (§ 32a EStG, Gebührentabellen nach § 13 RVG und § 34 GKG,
BGL-Zuschusstabellen). Dafür reicht zunächst ein SMT-Löser (z3) über von Hand typisierten
Tabellen. Lean käme erst in Betracht, wenn solche Nachweise dauerhaft und überprüfbar neben
dem Gesetzestext stehen sollen.
