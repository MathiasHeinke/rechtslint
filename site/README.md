# site — Website und Archiv

Statische Website aus `daten/`, `befunde/`, `site/beitraege/` und, falls vorhanden, `nachbar/lean4germanlaw/`. Begründung und Messwerte:
`ARCHITEKTUR.md`. Alle Befehle aus dem Projektordner `rechtslint/`.

## Bauen

```bash
python3 -I site/bau.py
```

Baut nur Gesetze, deren Eingaben sich geändert haben, und schreibt nur Dateien mit neuem Inhalt.
Ergebnis in `site/out/`. Optionen:

- `--alles` rendert alles neu (rund 140 s für den Bund).
- `--nur bgb,stgb,gg` rendert nur diese Gesetze (zum Ausprobieren).
- `--daten <ordner>`, `--befunde <ordner>` lesen andere Quellen.
- `--ohne-nachbar` baut ohne Law as Code (ohne alles aus lean4germanlaw von Lukas Kawerau).

Der Name der Seite steht an genau einer Stelle: `site/konfig.json` (`name`).

Ohne Daten von Strang A (leeres `daten/`) erzeugt erst dieses Skript Testdaten aus dem
XML-Korpus:

```bash
python3 -I site/fixtures/erzeuge.py
```

Liegt `md/` von Strang A vor, kopiert der Bau diese Dateien statt der eigenen Markdown-Fassungen.
Dateien, die kein Lauf mehr erzeugt, verschiebt der Bau nach `site/.cache/veraltet/`.

## Lokal ansehen

```bash
python3 -I site/dienen.py 4321
```

Dann `http://localhost:4321`. Der Server bildet `cleanUrls` von Vercel nach.

## Vorschau auf Vercel

Die Produktionsfassung läuft unter offenesrecht.de (`--prod`); Vorschauen ohne `--prod`. `site/out/` ist mit dem Vercel-Projekt verknüpft (`site/out/.vercel/`,
nicht im Repo).

```bash
cd site/out && npx -y vercel@latest deploy --archive=tgz --yes
```

`--archive=tgz` ist nötig, weil die CLI sonst höchstens 15.000 Dateien annimmt. `.vercelignore`
hält Bauzustand und `.env.local` aus dem Upload heraus.

## Neue Startseite (Vorschau)

`startseite.py` baut die Startseite mit der 3D-Szene: Flug aus dem Sonnensystem zur Erde, Deutschland
aus einer Säule je Regelwerk des Bundes, darunter die Zahlen-Sektionen. Alle Zahlen kommen beim Bau aus
den Dateien (`daten/bund-index.json`, `befunde/`, `pruefungen/pflichten/bund/`), fremde Zahlen stehen mit
Quelle in `FREMD` in `startseite.py`. Die Dateien der Szene liegen in `start/`.

    python3 site/bau.py --start-vorschau site/.cache/start-vorschau   # eigener kleiner Ordner
    python3 site/dienen.py 4322 site/.cache/start-vorschau            # lokal ansehen

Der Vorschau-Ordner enthält nur die Startseite; seine `vercel.json` leitet alles andere auf
offenesrecht.de. Live ist die Seite über `"startseite": "neu"` in `konfig.json` (gesetzt seit 11.12.2026);
ohne den Schalter baut `bau.py` wieder die frühere Startseite. Die Vorschau hat keine Sicherheitsrichtlinie,
die Produktion schon (`style-src 'self'`): keine `style`-Attribute im HTML der Startseite, Werte gehören in
`start.css`. Ohne WebGL, bei reduzierter Bewegung und auf schwachen Geräten bleibt das Standbild.

Fremdes Material in `start/`: Erdbild NASA Blue Marble Next Generation (gemeinfrei), three.js 0.187 (MIT,
mit esbuild zu `three.min.js` gebündelt), Schrift Barlow (SIL OFL 1.1). Ländergrenzen wie in der Karte.

### Viertel nach Sachgebiet

Die Säulen stehen nach den neun Hauptsachgebieten des Fundstellennachweises A (FNA) in Vierteln. Die Zuordnung liegt in
`vorlagen/sachgebiete.json` und entsteht mit `werkzeug/sachgebiete.py` aus dem amtlichen PDF von recht.bund.de
(braucht `pymupdf`): Abgleich über Ausfertigungsdatum und Titel, dann über das Abkürzungsregister, zuletzt eine Näherung
über Regelwerke derselben Abkürzungsfamilie (in der Datei getrennt als `naeherung`). Was offen bleibt, steht auf der
Karte als eigenes graues Viertel „Ohne Zuordnung“. Die Zahlen dazu nennt die Quellenzeile der Sektion 01. Bei einem
neuen Jahrgang des FNA das Skript neu laufen lassen und `stand` in der Vorlage nachziehen.

Fremdes Material (three.js, Schrift, Erdbild) trägt seine Lizenztexte in der Auslieferung: Kopf in `start/three.min.js`,
`start/schrift/OFL.txt`, Sammeldatei `start/LIZENZEN.txt`, verlinkt im Seitenfuß.

## Karte

`site/vorlagen/karte.json` stammt aus Natural Earth (gemeinfrei, admin-1, 1:10m). Neu erzeugen:

```bash
python3 -I site/werkzeug/karte.py <de.json>
```

`de.json` enthält nur die deutschen Features aus `ne_10m_admin_1_states_provinces.geojson`.

## Stellen

Jeder Absatz einer Norm hat einen festen Schlüssel: `abs1`, `abs2a` für nummerierte Absätze, `t1`, `t2`
für Absätze ohne Nummer, `abs1-nr2` und `abs1-nr2-a` für Nummern und Buchstaben einer Aufzählung. Die
Adresse ist `<kennung>/<schluessel>` (`bund/bgb/823/abs1`), im Browser `/bund/bgb/823#abs1`; der Pfad
`/bund/bgb/823/abs1` leitet dorthin um. Sätze trägt der Datenvertrag nicht, sie haben noch keinen
Schlüssel. Regeln in `site/stellen.py`, genutzt von Bau und MCP-Server.

## Beiträge

Eine JSON-Datei je Beitrag in `site/beitraege/`. Drei Arten: `kommentar`, `aenderung`, `streichung`.

| Feld | Inhalt |
| --- | --- |
| `id` | `P0001` … |
| `art` | `kommentar`, `aenderung` oder `streichung` |
| `stelle` | Stellenadresse, etwa `bund/ao-1977/93/abs2` (oder nur die Norm) |
| `satz`, `nummer` | optional, genauer als die Stelle |
| `titel`, `datum`, `stufe` | Kurztitel, Datum, `entwurf` oder `geprueft` |
| `urheber` | Mensch: `{art: mensch, name}`; Maschine: `{art: maschine, auftraggeber, betreiber, modell}` |
| `alt`, `neu` | Ausgangswortlaut und neuer Wortlaut (bei Streichung kein `neu`, bei Kommentar keines von beiden) |
| `begruendung`, `offen` | Begründung; offene Fragen |
| `befunde`, `codes` | gestützt auf diese Befund-IDs; oder auf alle Befunde dieser Codes an der Norm |

Die Seite zeigt den Wortvergleich und erzeugt den Änderungsbefehl nach dem Muster des Handbuchs der
Rechtsförmlichkeit („In § 13 Absatz 3 wird die Angabe „31. Juni 2025“ durch die Angabe „30. Juni
2025“ ersetzt.“). Kommt das Bezugswort in der Stelle öfter vor, als geändert wird, steht ein
Prüfhinweis darunter.

## Law as Code

Aus `nachbar/lean4germanlaw/` (Lukas Kawerau, nicht im Repo, Lade-Code `site/kawerau.py`): Abdeckung
je Norm aus `reports/*-pakete.json` und `reports/steuerrecht-inventar.json`, Links auf die Lean-Quelle
am festen Commit, die Auffälligkeiten aus `docs/rechtsbefunde.md` als Befundart `LK`. Alles davon
trägt Namen und Link. Lean-Quelltext wird nicht kopiert, nur verlinkt.

## Lese-API

Statisches JSON unter `/api/v1/`, beschrieben auf `/api`: `index.json`, `gesetze.json`, je Gesetz
`<kennung>.json`, je Norm `<kennung>.json` mit Stellen, Verweisen aus und ein je Stelle, Befunden,
Lean-Stand und Beiträgen; dazu `befunde/<code>.json`, `lean.json`, `beitraege.json`.

## MCP-Server

Nur lesend, stdio, nur Standardbibliothek, liest direkt aus `daten/`, `befunde/`, `site/beitraege/`
und `nachbar/`. Werkzeuge: `search_laws`, `get_law`, `get_norm`, `list_findings`, `find_references`,
`lean_get`, `lean_coverage`.

```bash
claude mcp add recht -- python3 -I /pfad/zu/rechtslint/site/mcp/server.py
```

```bash
python3 -I site/mcp/test_server.py
```

Öffentlich gibt es denselben Server über HTTP: `site/mcp/http/` ist ein eigenes Vercel-Projekt, das nur
die Lese-API der Seite abfragt. Adresse in `site/konfig.json` (`mcp_url`). Hochladen aus dem Ordner:

```bash
cd site/mcp/http && npx -y vercel@latest deploy --prod --yes
```

Der Test ruft jedes Werkzeug über echtes JSON-RPC auf. Die eingehenden Verweise rechnet der Server
beim ersten Aufruf einmal aus (rund 4 s) und legt sie in `site/.cache/` ab.

## Vor einer Veröffentlichung

Alle Seiten tragen `noindex`, der Header `X-Robots-Tag` steht in `vercel.json`. `/impressum` hat
Lücken für Anbieter und Kontakt. Beides bleibt, bis die Seite unter eigener Adresse freigegeben ist.
