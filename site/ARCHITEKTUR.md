# Architektur der Website

**Entscheidung:** Ein eigener Generator in Python (nur Standardbibliothek, `site/bau.py`)
erzeugt aus `daten/`, `befunde/`, `site/beitraege/` und lean4germanlaw eine vollständig statische Seite in
`site/out/`. Die Seite wird als Ordner auf Vercel hochgeladen. Es gibt keinen Server, keine
Datenbank und kein Framework.

## Warum so

- **Der Inhalt ist schon Daten.** Jede Kennung ist ein Pfad (`bund/bgb/823`). Die Seite ist eine
  Abbildung von JSON auf HTML und Markdown. Dafür braucht es kein Framework, das bei jedem Lauf
  alle 110.000 Seiten durch eine JavaScript-Kette schiebt. FACT(file:site/bau.py)
- **Inkrementell auf zwei Ebenen.** Für jedes Gesetz wird ein Hash über Eingabedaten, Befunde,
  eingehende Verweise und Generatorversion gebildet (`out/.bau.json`). Nur geänderte Gesetze
  werden neu gerendert. Zusätzlich wird jede Datei nur geschrieben, wenn sich ihr Inhalt
  geändert hat (`out/.inhalte.json`). Ein Lauf ohne Änderung dauert rund 11 s.
- **Nichts wird gelöscht.** Dateien, die kein Lauf mehr erzeugt, wandern nach
  `site/.cache/veraltet/<zeit>/`.
- **Kostenlos und ohne Betrieb.** Statische Dateien kosten auf Vercel keine Funktionsaufrufe.
  Keine Cookies, keine Tracker, keine externen Schriften, eine strenge CSP.

## Messung (10.12.2026, Bund mit 6.153 Gesetzen und 109.518 Normen plus 6 Gesetze Sachsen-Anhalt)

| Größe | Wert |
| --- | --- |
| Voller Bau (`--alles`) | rund 140 s, Speicherspitze rund 1 GB |
| Lauf ohne Änderung | rund 11 s |
| Lauf nach geänderten Befunden für 4.489 Gesetze | 86 s, 79.473 Dateien geschrieben |
| Dateien | rund 300.000 (HTML, Markdown, JSON) |
| Größe roh / als tgz | 1,3 GB / 176 MB |
| Normseite / Gesetzesseite BGB | 6,8 KB / 388 KB |
| Suchindex `suche.json` | 837 KB, wird erst beim Öffnen der Suche geladen |

## Grenzen bei Vercel (FACT aus der Vercel-Dokumentation, Stand Dezember 2026)

- Die CLI lädt höchstens 15.000 Einzeldateien hoch; darüber hinaus ist `--archive=tgz` nötig.
- Statische Uploads: 100 MB im Hobby-Tarif, 1 GB im Pro-Tarif. Das Team des Projekts ist Pro.
- Für Ausgabedateien nennt Vercel keine Obergrenze; Bauzeit höchstens 45 min.

## Stufe 1: Stellen, Law as Code, Beiträge, API, MCP

- **Stellen** sind keine eigenen Seiten, sondern Anker in der Normseite (`#abs1`); `vercel.json`
  leitet `/<kennung>/abs1` dorthin um. Das hält die Dateizahl klein. FACT(file:site/bau.py)
- **Lese-API** ist dieselbe Abbildung wie die Seiten, nur nach JSON: je Norm und Gesetz eine Datei
  unter `api/v1/`. Sie wird im selben inkrementellen Lauf geschrieben und vom Aufräumen geschützt,
  wenn das Gesetz unverändert ist. FACT(file:site/bau.py)
- **Law as Code** wird beim Bau aus dem lokalen Klon gelesen und ist mit `--ohne-nachbar` ganz
  abschaltbar. Sein Commit geht in den Hash jedes Gesetzes ein. FACT(file:site/kawerau.py)
- **MCP lokal** liest die Rohdaten selbst statt der API, damit er ohne Bau und ohne Netz läuft.
  FACT(file:site/mcp/server.py)
- **MCP über HTTP** ist nicht gebaut. Eine Vercel-Funktion, die die statische API desselben
  Deployments abfragt, scheitert an der Vorschau-Sperre; der Weg darum herum wäre ein
  Bypass-Geheimnis in den Projekteinstellungen. Die Daten in die Funktion zu bündeln sprengt die
  Grenze von 250 MB. INFERENCE(file:site/ARCHITEKTUR.md) Sobald die Seite öffentlich ist, genügt
  eine Funktion von rund 100 Zeilen, die dieselben Werkzeuge über `fetch` auf `/api/v1/` abbildet.

## Wenn die Länder dazukommen

Bei einem Vielfachen des Bundes wächst das Archiv über 1 GB. Dann bekommt jede Ebene einen eigenen
Vercel-Deploy (`bund`, `st`, …), und ein kleiner Kopf-Deploy leitet die Pfade per `rewrites`
weiter. Die Kennungen bleiben dieselben. INFERENCE(file:site/ARCHITEKTUR.md)

## Verworfen

- **Next.js oder Astro mit Vorrendern:** bei 110.000 Seiten langsam und ohne Gewinn, weil keine
  Interaktion außer Suche und Filter gebraucht wird.
- **Seiten in einer Funktion bei Abruf rendern:** weniger Dateien, aber Daten müssten mit der
  Funktion ausgeliefert werden (250 MB Bündelgrenze), dazu Kaltstarts und Aufrufkosten. Erst
  sinnvoll, wenn die statische Variante an Grenzen stößt.

## Offen

- **Volltextsuche.** Die Suche findet Abkürzung, Titel und Paragraf sofort im Browser. Volltext
  über 280 MB Text bräuchte einen in Stücke geteilten Index (Pagefind-Prinzip, ohne Dienst).
  Machbar, aber nicht gebaut.
