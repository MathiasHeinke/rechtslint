# site — Website und Archiv

Statische Website aus `daten/`, `befunde/` und `site/patches/`. Begründung und Messwerte:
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

Nur Vorschau, nie `--prod`. `site/out/` ist mit dem Projekt `rechtslint` im Team
`fyn-labs-projects` verknüpft (`site/out/.vercel/`).

```bash
cd site/out && npx -y vercel@latest deploy --archive=tgz --scope fyn-labs-projects --yes
```

`--archive=tgz` ist nötig, weil die CLI sonst höchstens 15.000 Dateien annimmt. `.vercelignore`
hält Bauzustand und `.env.local` aus dem Upload heraus.

## Karte

`site/vorlagen/karte.json` stammt aus Natural Earth (gemeinfrei, admin-1, 1:10m). Neu erzeugen:

```bash
python3 -I site/werkzeug/karte.py <de.json>
```

`de.json` enthält nur die deutschen Features aus `ne_10m_admin_1_states_provinces.geojson`.

## Vorschläge (Patches)

Eine JSON-Datei je Vorschlag in `site/patches/` (`id`, `titel`, `ort`, `absatz`, `codes`, `stufe`, `alt`, `neu`,
`begruendung`, `offen`). Die Seite verknüpft den Vorschlag mit den Befunden am selben Ort.

## Vor einer Veröffentlichung

Alle Seiten tragen `noindex`, der Header `X-Robots-Tag` steht in `vercel.json`. `/impressum` hat
Lücken für Anbieter und Kontakt. Beides ändert sich erst nach Mathias' Freigabe.
