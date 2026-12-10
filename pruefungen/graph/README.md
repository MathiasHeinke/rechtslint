# Strang C: Verschachtelung

Verweisgraph des Bundesrechts, Kennzahlen je Norm und je Gesetz, Befunde K01 bis K03, Ranglisten
und die Daten der zwei Fallstudien. Alles Maschinelle entsteht mit einem Lauf:

```
python3 pruefungen/graph/bauen.py        # rund vier Minuten mit Auslegungskarte; --ohne-auslegung spart gut zwei
python3 pruefungen/graph/verlauf_holen.py  # nur für den Änderungsverlauf, braucht Netz und gh
```

## Dateien

| Datei | Inhalt |
|---|---|
| `lesen.py` | `lade_korpus()`: Struktur je Norm aus dem XML, Verweise aus `daten/bund/` (Strang A), sonst aus eigener Erkennung nach Pilotlogik |
| `graph.py` | Graph über Normen, Schritte 1 bis 3, Exzentrizität, starke Komponenten (Tarjan), Hülle über Bitfelder |
| `bauen.py` | Hauptlauf: Kennzahlen, Schwellwerte, Befunde, Ranglisten, Köpfe `befunde/K0*.md`, Fallstudien, danach `pruefungen/auslegung/zaehlen.py` (O01, O02) |
| `fallstudien.py` | Daten und Mermaid-Bilder der Fallstudien, prüft jedes wörtliche Zitat der Handarbeit |
| `verlauf_holen.py` | Änderungsverlauf einzelner Gesetze über die GitHub-API, ohne Vollklon; Cache in `cache/` (nicht im Git) |
| `lesungen.json` | Handlesungen zu Befunden (überleben jeden Neubau) |
| `kennzahlen-normen.tsv` | eine Zeile je Norm (107.926) |
| `kennzahlen-gesetze.tsv` | eine Zeile je Gesetz (6.153) |
| `verteilung.json` | Verteilungen, Schwellwerte, Kopfzahlen |
| `ranglisten/` | 50 verflochtenste Gesetze, 100 schwerste Normen, 100 Kernbibliotheken, 50 Ermächtigungsgrundlagen, verwaiste Gesetze |

## Begriffe

- **Kante**: Norm A verweist auf Norm B, und B ist auflösbar (`ergebnis` ok). Selbstverweise zählen nicht.
  Verweise aus Eingangsformeln („Auf Grund des § 4 des …“) nennen die Ermächtigungsgrundlage. Wer eine Verordnung
  anwendet, muss diese nicht öffnen, deshalb stehen sie getrennt (`ranglisten/ermaechtigungsgrundlagen-50.tsv`).
- **n1, n2, n3**: Zahl der verschiedenen Normen, die man über einen, zwei oder drei Verweisschritte erreicht. **g1 bis g3**:
  dieselbe Zählung für fremde Gesetze.
- **Hülle**: alle Normen, die man über beliebig viele Schritte erreicht.
- **Riesenkomponente**: die größte Menge von Normen, in der jede Norm jede andere über Verweise erreicht.
- **Adresstiefe**: Gliederungsebenen unter der Norm: Absatz (nummeriert), Satz (nummeriert), dazu je eine Ebene für
  Nummer, Buchstabe und Doppelbuchstabe (DL-Ebenen im XML). „§ 22 Nummer 1 Satz 3 Buchstabe a Doppelbuchstabe bb“ hat Tiefe 4.
- **Satzlänge**: Wörter zwischen zwei amtlichen Satznummern. Ein Satz mit Aufzählung zählt als ein Satz, wie im Gesetz.
- **Ausnahmeformeln**: „es sei denn“, „soweit nicht“, „sofern nicht“, „abweichend von“, „unbeschadet“,
  „vorbehaltlich“, „gilt nicht“, „ist/sind nicht anzuwenden“, „findet keine Anwendung“, „ausgenommen“.
  **Rückausnahme**: ein Satz mit mindestens zwei solchen Formeln. Das ist ein Zählmaß, kein gelesenes Urteil.

## Schwellwerte

Hergeleitet aus der Verteilung, begründet im Kopf jeder Befunddatei (`befunde/K01.md`, `K02.md`, `K03.md`).
Grundregel: Tukey-Zaun (Q3 + 1,5·IQR) auf log10-Skala, weil alle Größen stark rechtsschief sind. Wo der Zaun
nichts trennt (Drei-Schritt-Last), gilt das 99. Perzentil. Beides steht mit Zahl in `verteilung.json`.

## Grenzen der Daten

- Der Graph kennt nur Verweise, die Strang A auflöst (Stand dieses Laufs: rund 300.000 von 386.000). Unaufgelöste
  Verweise (rund 74.000), Verweise auf EU- und Landesrecht und ungenannte Bezüge („die Vorschriften über …“) fehlen.
  Alle Zahlen sind deshalb **Untergrenzen**. Beispiel: In § 21 EStG erkennt Strang A „§§ 15a und 15b sind sinngemäß
  anzuwenden“ derzeit nicht als Verweis (gemeldet).
- Die Daten von Strang A ändern sich noch. Zwischen zwei Läufen am 10.12. wuchs die Kantenzahl von 166.227 auf
  168.403. Feste Zahlen gibt es erst mit eingefrorenem Datenstand.
- Die Hülle misst Struktur, nicht Lesepflicht. Ein Verweis auf eine Zuständigkeitsnorm verlangt nicht, das ganze Ziel
  zu verstehen.
- „Verwaist“ heißt: Im Graphen hat das Gesetz weder ein- noch ausgehende Kanten zu anderen Gesetzen, auch keine
  Ermächtigungskante. 960 der 1.351 verwaisten Gesetze haben unaufgelöste Verweise; die Liste ist also eine Obergrenze.
- Kernbibliotheken: Die Spitze besteht aus Schablonen. Hunderte Ausbildungsordnungen zitieren § 1 BBiG,
  Münzbekanntmachungen §§ 2, 4, 5 MünzG, Bußgeldvorschriften § 36 OWiG. Das ist Wiederverwendung, kein Spaghetti.
