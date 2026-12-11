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

Der Vorschau-Ordner enthält die Startseite und je Seitentyp eine Musterseite (`/mitmachen`, eine Norm, ein
Befund, Beiträge); seine `vercel.json` leitet alles andere auf offenesrecht.de und trägt dieselben Kopfzeilen
wie die Produktion, auch die Sicherheitsrichtlinie (`style-src 'self'`): keine `style`-Attribute im HTML der
Startseite, Werte gehören in `start.css`. Live ist die Seite über `"startseite": "neu"` in `konfig.json`
(gesetzt seit 11.12.2026); ohne den Schalter baut `bau.py` wieder die frühere Startseite. Ohne WebGL, bei
reduzierter Bewegung und auf schwachen Geräten bleibt das Standbild.

Einstieg: Nach dem Flug steht zuerst die Länder-Ansicht (16 Länder mit Grenzen und Schildern, Sachsen-Anhalt
als Prototyp in Gold), nach 2,6 Sekunden schaltet die Karte einmal selbst auf den Bund um und die Säulen
wachsen. Wer vorher selbst schaltet oder ein Land anklickt, behält seine Wahl. Beim Bund liegen keine
Ländergrenzen unter den Säulen: Die Viertel sind Sachgebiete, keine Regionen. Ein tiefer Link beginnt beim Bund.

Tiefe Links: `/#bgb` wählt die Säule des Regelwerks, `/#viertel-4` ein Viertel. Die Infotafel steht dann
sofort, der Flug ist kurz und endet auf der Säule; bestätigte Funde des Regelwerks stehen oben in der Tafel
(`/#lngg` zeigt den „31. Juni 2025“). Die Tafel schreibt ihre Adresse in die Zeile des Browsers und hat einen
Knopf „Link kopieren“. Ohne Szene führt ein tiefer Link zum Regelwerk selbst (`/bund/lngg`).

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

## Teilen

Jede Seite trägt `canonical`, die `og:`-Angaben und `twitter:card` (in `seite()` in `bau.py`); die Adresse
davor steht in `konfig.json` (`basis`). Die Bilder liegen in `statisch/og-*.jpg`, 1200 × 630: eines für die
Startseite, eines je Seitentyp (`gesetz`, `befund`, `beitrag`, `seite`) und eines je Beitrag. Sie entstehen
aus der echten Szene:

    python3 site/dienen.py 4399 &                  # Server auf site/out
    PLAYWRIGHT=<pfad>/playwright/index.mjs node site/werkzeug/ogbild.mjs http://127.0.0.1:4399

Neu laufen lassen, wenn sich die Zahl der Regelwerke ändert oder ein Beitrag dazukommt.

`robots.txt` sperrt alles. Die Abrufer von X, LinkedIn, Facebook, WhatsApp, Slack, Telegram und Discord
holen dann keine Vorschaukarte. `"vorschau_abrufer": true` in `konfig.json` lässt genau diese Abrufer zu;
Suchmaschinen bleiben gesperrt (`robots.txt`, `X-Robots-Tag`, `meta robots`). Eingeschaltet seit 11.12.2026.
Achtung: Wen `robots.txt` aussperrt, der liest das `noindex` nicht. Eine gesperrte Adresse, auf die andere
verlinken, kann eine Suchmaschine deshalb ohne Inhalt als bloße Adresse führen.

## Mitmachen (Rückkanal)

Schalter: `"rueckkanal": true` in `konfig.json`, eingeschaltet seit 11.12.2026 (Mathias). Für eine Vorschau baut
`bau.py --rueckkanal` ihn auch bei ausgeschaltetem Schalter. Ohne ihn gibt es weder `/mitmachen` noch
Repo-Link oder Meldeknöpfe.

Sammelstelle sind die Issues des Repos (`repo` in `konfig.json`). Die Formulare liegen in
`.github/ISSUE_TEMPLATE/`; ihre Feld-ids sind die Namen in den Adressen, mit denen die Seite sie vorbefüllt.
Wer eine id ändert, ändert sie an zwei Stellen: `issue_url` in `bau.py` und `VORLAGEN` in `statisch/app.js`.

- `/mitmachen`: die vier Wege. Mit `?stelle=…`, `?befund=…` oder `?beitrag=…` sind die Knöpfe vorbefüllt.
- Norm, Befund und Beitrag tragen im HTML einen Link nach `/mitmachen?…` (`data-melden`); `app.js` macht
  daraus die direkten Knöpfe ins Formular und einen vorbefüllten `mailto:`-Link.
- Die Infotafel einer Säule auf der Startseite hat „Vorschlag zu diesem Regelwerk“.
- Der Abschnitt `#ohne-konto` auf `/mitmachen` ist der Platz für ein Formular ohne Konto; bis es einen
  Endpunkt gibt, steht dort die E-Mail-Adresse (`kontakt` in `konfig.json`).

## Beiträge

Eine JSON-Datei je Beitrag in `site/beitraege/`. Drei Arten: `kommentar`, `aenderung`, `streichung`.

| Feld | Inhalt |
| --- | --- |
| `id` | `P0001` … |
| `art` | `kommentar`, `aenderung` oder `streichung` |
| `stelle` | Stellenadresse, etwa `bund/ao-1977/93/abs2` (oder nur die Norm) |
| `satz`, `nummer` | optional, genauer als die Stelle |
| `titel`, `datum`, `stufe` | Kurztitel, Datum, `entwurf` oder `geprueft` |
| `urheber` | Mensch: `{art: mensch, name}`; Einreichung über den Rückkanal: `{art: einreichung, name, url?, issue}` (zeigt „eingereicht von …“ und den Eingang); Maschine: `{art: maschine, auftraggeber, betreiber, modell}` |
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

## Suchmaschinen

Schalter `"index"` in `konfig.json`, eingeschaltet seit 11.12.2026 (Mathias). Aus: jede Seite trägt
`noindex`, `X-Robots-Tag` steht in `vercel.json`, `robots.txt` sperrt alles außer den Vorschau-Abrufern.

Ein:

- `robots.txt` lässt alle zu und nennt `/sitemap.xml` (Verzeichnis über `sitemaps/<n>.xml`, je 40.000 Adressen).
- Im Index stehen Start, Übersichten, Gesetze, Vorschriften, Beiträge und Befunde der Stufen gelesen und
  bestätigt. Ungeprüfte Kandidaten, verworfene Befunde und weggefallene Vorschriften ohne Wortlaut tragen
  `noindex, follow` und fehlen in der Sitemap: Eine Suchmaschine soll keinen ungeprüften Treffer als Fehler zeigen.
- Markdown, JSON und `/api/` bleiben abrufbar, tragen aber `X-Robots-Tag: noindex`; im Index zählt die HTML-Seite.
- Gesetze und Vorschriften tragen strukturierte Daten (`Legislation`, `BreadcrumbList`), die Startseite `WebSite`.
- Die Beschreibung einer Vorschrift ist der Anfang ihres Wortlauts.
- `bestaetigung` in `konfig.json`: Meta-Tags der Startseite für den Inhabernachweis bei Google Search Console
  und Bing Webmaster. Nicht entfernen, sonst verfällt die Bestätigung.
