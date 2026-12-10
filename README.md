# rechtslint

Deutsches Recht wie eine alte Codebasis prüfen: tote Verweise, unmögliche Daten,
Altlasten, Verschachtelung. Arbeitstitel, Experiment, kein Rechtsrat.

- Plan, Datenlage, Stränge: [PLAN.md](PLAN.md)
- Probelauf: `python3 -I pilot/pilot.py korpus/gii-daten/data/items pilot/out`
- Vorbild: `vorbild/dvns-law` (italienisches Projekt, nicht im Repo)
- Korpus: `korpus/` (nicht im Repo), Quelle
  `git clone --depth 1 --branch data https://github.com/QuantLaw/gesetze-im-internet.git korpus/gii-daten`

Im Repo stehen nur Code, Zählungen und kurze Zitate mit Link, keine Volltexte.

## Stand und Lizenz

Öffentlich seit dem 10.12.2026. Die Befunde sind maschinell erzeugte
Kandidaten; welche Klassen gegengelesen sind und mit welcher Trefferquote,
steht je Prüfung in `pruefungen/*/README.md`. Kein Rechtsrat.

Code und Befunde stehen unter der [Apache License 2.0](LICENSE), Vermerke in
[NOTICE](NOTICE). Gesetzestexte sind amtliche Werke und liegen nicht im Repo.
Das Nachbarprojekt [lean4germanlaw](https://github.com/lukaskawerau/lean4germanlaw)
von Lukas Kawerau formalisiert deutsches Recht in Lean; es ist nicht Teil
dieses Repos.
