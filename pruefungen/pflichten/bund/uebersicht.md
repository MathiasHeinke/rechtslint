# Pflichteninventar Bundesrecht: Übersicht

Erzeugt von `bund.py auswerten` aus dem Lauf vom 10. auf den 11.12.2026. 196.807 Zeilen aus 6.153 Gesetzen und Verordnungen (2.154 davon ohne Zeile), 22.803.398 Wörter gelesen, 3.561 weitere Zeilen ohne auffindbares Zitat verworfen. Eine Lesung durch ein Sprachmodell (Haiku 5.5, geschärfter Auftrag `auftrag-2.md`), Zitat maschinell geprüft. Die Zeilen sind Kandidaten: Nach der fremden Stichprobe (README) ist ein Teil keine Pflicht. Kein Rechtsrat.

## Adressaten

| Adressat | Zeilen | Anteil | mit Frist |
| --- | ---: | ---: | ---: |
| behoerde | 76.075 | 38,7 % | 19.663 |
| unternehmen | 50.719 | 25,8 % | 17.211 |
| jeder | 35.670 | 18,1 % | 10.690 |
| buerger | 16.872 | 8,6 % | 5.031 |
| dritte | 16.312 | 8,3 % | 4.694 |
| gemeinde | 1.159 | 0,6 % | 335 |
| **Summe** | 196.807 | | 57.624 |

Private zusammen: 103.261. Behörden und Gemeinden: 77.234. Dritte: 16.312. Dichte: 8,6 Zeilen je 1.000 Wörter.

## Nach Art und Adressat

| Art | alle | Bürger | Unternehmen | jeder | Behörde | Gemeinde | Dritte |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| handlung | 86.157 | 6.164 | 28.536 | 14.721 | 28.256 | 532 | 7.948 |
| entscheidung | 21.584 | 9 | 132 | 35 | 19.953 | 123 | 1.332 |
| nachweis | 16.226 | 4.375 | 4.525 | 6.138 | 320 | 20 | 848 |
| beteiligung | 13.625 | 14 | 379 | 84 | 11.906 | 173 | 1.069 |
| anzeige | 11.016 | 1.212 | 5.209 | 3.341 | 525 | 15 | 714 |
| bericht | 9.315 | 19 | 1.321 | 224 | 5.747 | 64 | 1.940 |
| antrag | 9.180 | 2.906 | 1.351 | 4.487 | 214 | 15 | 207 |
| aufzeichnung | 6.352 | 519 | 2.403 | 845 | 1.861 | 34 | 690 |
| bekanntmachung | 5.895 | 12 | 511 | 61 | 4.734 | 102 | 475 |
| zahlung | 5.159 | 413 | 1.911 | 1.621 | 865 | 27 | 322 |
| auskunft | 4.492 | 588 | 1.667 | 1.490 | 445 | 18 | 284 |
| genehmigung | 3.640 | 344 | 932 | 1.425 | 638 | 23 | 278 |
| erklaerung | 2.291 | 250 | 1.103 | 850 | 27 | 5 | 56 |
| aufbewahrung | 1.875 | 47 | 739 | 348 | 584 | 8 | 149 |

## Formvorgaben

Eine Zeile kann mehrere Formen tragen.

| Form | Zeilen | davon Private |
| --- | ---: | ---: |
| schriftlich | 5.748 | 3.806 |
| oeffentlich | 4.040 | 584 |
| elektronisch | 3.930 | 2.248 |
| vordruck | 2.083 | 1.641 |
| unterschrift | 1.158 | 705 |
| textform | 703 | 573 |
| beglaubigt | 621 | 469 |
| niederschrift | 291 | 203 |
| persoenlich | 115 | 89 |

Pflichten Privater mit Papier- oder Präsenzform und ohne genannten elektronischen Weg: 4.173. Ob die Schriftform nach § 3a VwVfG, § 126a BGB oder § 87a AO elektronisch ersetzt werden darf, ist damit nicht gesagt.

## Fristen

Von 20.076 Entscheidungspflichten der Behörden und Gemeinden nennen 3.991 eine Frist, 1.683 davon eine bezifferte. Von 103.261 Zeilen für Private nennen 32.932 eine Frist.

## Gruppen, die die Zählung aufblähen können

- 5.891 Zeilen nennen den Prüfling oder die zu prüfende Person; ein Teil davon beschreibt den Inhalt einer Prüfung und keine Pflicht.
- 11.483 Zeilen stammen aus Ausbildungs-, Prüfungs-, Meister- und Fortbildungsverordnungen.
- 17.712 Zeilen stammen aus Anlagen und Anhängen; darunter technische Vorgaben und Messverfahren.

## Pflichten mit längst abgelaufener Frist

626 Zeilen nennen eine datierte Frist, deren spätestes Jahr 2015 oder früher ist (405 für Private, 177 für Behörden und Gemeinden). Liste in `abgelaufene-fristen.tsv`. Das sind Kandidaten für die Rechtsbereinigung, keine Streichliste: Eine abgelaufene Frist kann weiter Rechtsfolgen tragen (Ausschlussfristen, Stichtage für Altfälle).

## Die 40 Gesetze und Verordnungen mit den meisten Zeilen

| Gesetz | Wörter | Zeilen | je 1.000 Wörter | Private | Behörden und Gemeinden | Dritte | mit Frist |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| SGB 5 | 343.648 | 4.547 | 13,2 | 1.040 | 1.538 | 1.969 | 1.562 |
| SokaSiG 2 | 230.722 | 2.291 | 9,9 | 1.826 | 1 | 464 | 919 |
| SokaSiG | 205.664 | 1.874 | 9,1 | 1.506 | 73 | 295 | 931 |
| BGB | 234.983 | 1.638 | 7,0 | 1.379 | 222 | 37 | 434 |
| EnWG 2005 | 138.716 | 1.605 | 11,6 | 1.016 | 539 | 50 | 633 |
| KAGB | 150.389 | 1.506 | 10,0 | 1.134 | 311 | 61 | 524 |
| StVZO 2012 | 151.870 | 1.467 | 9,7 | 1.150 | 133 | 184 | 215 |
| ZPO | 118.721 | 1.403 | 11,8 | 456 | 861 | 86 | 289 |
| SGB 11 | 101.105 | 1.314 | 13,0 | 365 | 329 | 620 | 479 |
| StPO | 97.505 | 1.311 | 13,4 | 154 | 1.112 | 45 | 305 |
| KredWG | 129.689 | 1.291 | 10,0 | 676 | 551 | 64 | 457 |
| VAG 2016 | 98.497 | 1.186 | 12,0 | 771 | 360 | 55 | 361 |
| BinSchStrO 2012 | 99.854 | 1.125 | 11,3 | 1.077 | 47 | 1 | 224 |
| TKG 2021 | 77.107 | 1.031 | 13,4 | 533 | 495 | 3 | 356 |
| HGB | 113.896 | 1.002 | 8,8 | 839 | 91 | 72 | 234 |
| AktG | 71.538 | 875 | 12,2 | 732 | 100 | 43 | 227 |
| AO 1977 | 97.796 | 837 | 8,6 | 330 | 473 | 34 | 194 |
| EStG | 157.185 | 829 | 5,3 | 628 | 179 | 22 | 262 |
| AMG 1976 | 73.106 | 822 | 11,2 | 461 | 326 | 35 | 232 |
| FamFG | 56.888 | 790 | 13,9 | 155 | 583 | 52 | 151 |
| EnergieStV | 49.327 | 741 | 15,0 | 618 | 89 | 34 | 322 |
| EuWO 1988 | 66.608 | 728 | 10,9 | 194 | 518 | 16 | 193 |
| BBauG | 71.815 | 714 | 9,9 | 190 | 520 | 4 | 153 |
| StrlSchV 2018 | 90.807 | 708 | 7,8 | 531 | 102 | 75 | 290 |
| AufenthG 2004 | 87.247 | 691 | 7,9 | 212 | 458 | 21 | 217 |
| EinigVtr | 137.910 | 688 | 5,0 | 321 | 316 | 51 | 223 |
| WpHG | 79.997 | 662 | 8,3 | 469 | 171 | 22 | 266 |
| BinSchPersV | 71.732 | 656 | 9,1 | 493 | 139 | 24 | 125 |
| SGB 4 | 53.739 | 651 | 12,1 | 166 | 430 | 55 | 226 |
| FZV 2023 | 50.833 | 645 | 12,7 | 348 | 270 | 27 | 150 |
| BWO 1985 | 36.700 | 629 | 17,1 | 164 | 447 | 18 | 164 |
| SAG | 68.215 | 603 | 8,8 | 187 | 396 | 20 | 167 |
| StrlSchG | 61.828 | 593 | 9,6 | 345 | 217 | 31 | 215 |
| InsO | 45.941 | 581 | 12,6 | 195 | 241 | 145 | 192 |
| FeV 2010 | 62.819 | 572 | 9,1 | 304 | 175 | 93 | 104 |
| GenTSV 2021 | 29.205 | 571 | 19,6 | 563 | 7 | 1 | 80 |
| SGB 9 2018 | 51.612 | 552 | 10,7 | 177 | 329 | 46 | 129 |
| SGB 3 | 70.121 | 535 | 7,6 | 217 | 252 | 66 | 172 |
| SGB 6 | 128.593 | 530 | 4,1 | 184 | 322 | 24 | 152 |
| RheinSchPV 1994 | 39.781 | 526 | 13,2 | 513 | 12 | 1 | 131 |

## Verbrauch des Laufs

15.335 Portionen, kein Aufruf fehlgeschlagen. 225,1 Mio. Token Eingabe (davon 110,8 Mio. aus dem Zwischenspeicher des Anbieters), 141,3 Mio. Token Ausgabe, 139,7 Stunden Rechenzeit in Summe bei rund neun Stunden Laufzeit.
