# Fallstudie Einkommensteuer

Stand 10.12.2026. Gesetze: EStG, EStDV, AO, SolZG (Abzug von gesetze-im-internet.de vom 09.12.2026, Verweise aus
Strang A). Änderungsverlauf aus QuantLaw/gesetze-im-internet, Zweig `data`, über die GitHub-API ohne Vollklon
(`pruefungen/graph/verlauf_holen.py`). Kein Rechtsrat.

**Dateien.** `daten.json` (erzeugt: Kanten, Fragen, § 52, Ausnahmen, Änderungen), `abhaengigkeit.mmd`
(die vier Gesetze und ihre Verweise), `frage-erklaerungspflicht.mmd` und `frage-mieteinkuenfte.mmd`
(Stufenbilder). Alles neu mit `python3 pruefungen/graph/bauen.py`.

## 1. § 52 EStG: das Übergangs-Sammelbecken

Befunde aus `daten.json` → `p52_estg` und `befunde/K03.jsonl`:

- § 52 „Anwendungsvorschriften“ hat 14.553 Wörter. Das sind 9,5 % aller Wörter des geltenden EStG in einer von
  221 Paragrafen. Es ist die längste Inhaltsnorm des Bundesrechts (K03-000001).
- 99 Absätze, nummeriert bis (54), mit eingeschobenen Buchstabenabsätzen (4a, 8a bis 8d, 14a, 15a, 15b …).
  Der letzte, Absatz 54, lautet „(weggefallen)“.
- 431 Sätze; 169-mal „erstmals“, 12-mal „letztmals“. Absatz 1 beginnt: „Diese Fassung des Gesetzes ist, soweit in
  den folgenden Absätzen nichts anderes bestimmt ist, erstmals für den Veranlagungszeitraum 2026 anzuwenden.“
- 38 Nennungen eines bestimmten Veranlagungs-, Kalender- oder Wirtschaftsjahres, von 1991 bis 2030.
- Strang A erkennt in § 52 425 Verweise; die auflösbaren zeigen auf 99 verschiedene Normen, rund zwei von fünf
  Normen des EStG.
- Seit dem 02.05.2020 hat sich der Text von § 52 in 47 der 79 Fassungen geändert, in denen sich das EStG textlich
  änderte. Keine andere Norm der vier Gesetze ändert sich so oft (`aenderungen`).

Lesart: § 52 arbeitet wie ein Änderungsprotokoll im Quelltext. Jede Reform hängt hier an, ab wann sie gilt, und
alte Einträge bleiben stehen.

## 2. Verweistiefe für eine einfache Frage

Fall (Lesart): eine Arbeitnehmerin, die eine Wohnung vermietet. Liest man „eine Mietwohnung“ so, dass sie selbst zur
Miete wohnt, ist das für die Einkommensteuer kaum erheblich. Dieser Fall ist nicht gerechnet.

| Frage | Ausgangsnormen | Schritt 1 | Schritt 2 | Schritt 3 | bis Abschluss |
|---|---|---|---|---|---|
| Muss sie eine Erklärung abgeben? | §§ 25, 46 EStG, § 149 AO | 40 Normen | 241 Normen in 32 Gesetzen | 853 Normen in 119 Gesetzen | 23 Schritte, rund 17.500 Normen in 773 Gesetzen |
| Wie werden die Mieteinkünfte ermittelt? | §§ 2, 7, 8, 9, 21 EStG | 34 Normen | 294 Normen in 60 Gesetzen | 1.069 Normen in 138 Gesetzen | 26 Schritte, rund 17.500 Normen in 773 Gesetzen |

Der erste Schritt bleibt überschaubar und meist im EStG und in der AO (Liste in `daten.json` → `fragen` → `direkt`).
Ab Schritt 2 verlässt das Netz das Steuerrecht: Körperschaftsteuer, Sozialgesetzbücher, Aktienrecht,
Zahlungsdiensteaufsicht. Die Auswahl der Ausgangsnormen ist Lesart: § 21 EStG allein verweist nach Strang A nur auf
sich selbst (die Aufzählung „§§ 15a und 15b“ erkennt Strang A noch nicht). Gerechnet ist deshalb mit dem, was § 2
Abs. 2 EStG für Überschusseinkünfte vorgibt: Einnahmen (§ 8), Werbungskosten (§ 9), Absetzung für Abnutzung (§ 7).

## 3. Ausnahmen je Paragraf

Gezählt sind Ausnahmeformeln (Liste in `pruefungen/graph/README.md`), keine gelesenen Ausnahmen.

- EStG: 221 geltende Paragrafen, 117 davon mit mindestens einer Formel, zusammen 291; 11 Sätze mit zwei oder mehr
  Formeln (Rückausnahme-Kandidaten). Spitze: § 3 (17), § 52 (15), § 49 (12), § 10 (10), § 20 (10), § 4k (9),
  § 6 (8), § 50d (8).
- AO: 496 Paragrafen, 140 mit Formel, zusammen 201. Spitze: § 152 (7), § 93 (5), § 284 (5).
- Verteilung und Tabellen: `daten.json` → `ausnahmen_estg`, `ausnahmen_ao`.

## 4. Änderungshäufigkeit seit Mai 2020

Quelle: jeder Commit, der den Ordner des Gesetzes im Zweig `data` berührt (`aenderungen`). Der Zweig beginnt am
02.05.2020. **Der Zeitraum ab 2019 ist so nicht abgedeckt (offen).**

| Gesetz | Fassungen im Verlauf | mit Textänderung | ändernde Rechtsakte in den Standangaben | am häufigsten geändert |
|---|---|---|---|---|
| EStG | 164 | 79 | 47 | § 52 (47), § 3 (30), § 32 und § 39b (je 12), § 46 (11) |
| AO | 133 | 57 | 41 | § 93 und § 139b (je 12), § 379 (9), § 31a (8) |
| EStDV | 27 | 9 | 8 | § 84 (8) |
| SolZG | 23 | 11 | 7 | § 3 (9), § 6 (8) |

Eine Fassung ist ein Abruf der Konsolidierung. Ein Änderungsgesetz mit gestaffeltem Inkrafttreten erzeugt mehrere
Fassungen. „Ändernde Rechtsakte“ zählt die verschiedenen Gesetze und Verordnungen, die in den Standangaben als
„geändert durch“ erscheinen.

## 5. Verflechtung der vier Gesetze

EStG → AO 181 Normverweise, AO → EStG 33, SolZG → EStG 18, EStDV → AO 17, EStG → EStDV 10 (`abhaengigkeit.mmd`).
Ins übrige Bundesrecht: EStG 399, AO 330 Normverweise, zusammen in 128 weitere Gesetze.
In der Riesenkomponente (alle Normen erreichen sich gegenseitig) liegen 165 Normen des EStG und 152 der AO
(`pruefungen/graph/verteilung.json`).

## 6. Was die Daten nicht hergeben

- Wie viel Zeit eine Steuererklärung kostet. Das zeigt der Normtext nicht.
- Verwaltungsanweisungen (Einkommensteuer-Richtlinien, BMF-Schreiben). Sie steuern die Praxis und stehen nicht im Korpus.
- Ob eine Ausnahmeformel die Arbeitnehmerin überhaupt betrifft. Gezählt ist die Struktur, nicht ihre Wirkung im Einzelfall.
- Änderungen vor Mai 2020.
