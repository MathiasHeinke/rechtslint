# Vorschläge zur Fallstudie Einkommensteuer

Vorschläge aus Programmierersicht, keine Befunde. Sie stützen sich auf `README.md` dieses Ordners, `daten.json`
und `befunde/K01` bis `K03`. Vor einer Veröffentlichung muss jemand mit juristischem Blick gegenlesen.

## V-EST-1 Übergangsrecht aus § 52 auslagern

**Befund:** § 52 EStG ist mit 14.553 Wörtern die längste Inhaltsnorm des Bundesrechts (K03-000001). Er enthält
9,5 % des EStG und änderte sich in 47 von 79 Textfassungen seit Mai 2020. 169-mal steht dort „erstmals“, genannt
werden Jahre ab 1991.

**Vorschlag:** Anwendungsregeln zu der Vorschrift stellen, die sie betreffen, als letzten Absatz („Absatz x gilt
erstmals für …“), oder in ein eigenes Einführungsgesetz zum EStG (Vorbild EGBGB, EGAO). Erledigte Regeln, deren
letzter Veranlagungszeitraum seit der Festsetzungsverjährung abgeschlossen ist, kommen in ein Archiv. Code-Bild:
Migrationsskripte gehören nicht in die Hauptklasse, und angewendete Migrationen werden eingefroren statt gepflegt.
Grenze: Ob eine Übergangsregel erledigt ist, entscheidet eine Lesung (Strang B, Fehlercode A01), nicht die Jahreszahl.

## V-EST-2 § 3 EStG aufteilen

**Befund:** § 3 „Steuerfreie Einnahmen“ hat 7.256 Wörter, 121 verwiesene Normen und 17 Ausnahmeformeln, die meisten
im EStG (K01, K03; `ranglisten/schwerste-normen-100.tsv` Rang 2). Seit Mai 2020 änderte er sich in 30 Fassungen.

**Vorschlag:** Die Nummern nach Lebensbereich gruppieren (Arbeit, Soziales, Familie, Ehrenamt, Kapital) und als
eigene Paragrafen führen, ähnlich wie die Sonderausgaben. Code-Bild: eine Datei mit 80 Fällen in Module aufteilen;
die Nummern bleiben als Alias erreichbar, damit keine Verweise brechen.

## V-EST-3 Ein Einstieg für Arbeitnehmer mit Nebeneinkünften

**Befund:** Für die Frage, ob eine Erklärung abzugeben ist, führen §§ 25, 46 EStG und § 149 AO direkt auf 40 Normen,
über drei Schritte auf 851 Normen in 118 Gesetzen.

**Vorschlag:** Eine Vorschrift, die die Erklärungspflicht für Arbeitnehmer abschließend aufzählt, ohne
Weiterverweisung für den Regelfall. Die Lohnsteuer-Feinheiten bleiben, wo sie sind. Code-Bild: eine öffentliche
Funktion mit klarer Signatur vor der internen Logik. Lesart, nicht gemessen: Der Regelfall braucht wenige der
40 direkten Ziele.

## V-EST-4 Änderungsfrequenz sichtbar machen

**Befund:** EStG 79, AO 57 Textfassungen seit Mai 2020. Die Standangaben nennen 47 bzw. 41 verschiedene ändernde
Rechtsakte.

**Vorschlag:** Je Norm eine öffentliche Änderungshistorie mit Datum und Änderungsgesetz, so wie `git log` je Datei.
Die Daten dafür gibt es schon (QuantLaw-Verlauf, Standangaben); die Website (Strang W) kann sie je Norm zeigen. Das ist
keine Rechtsänderung, sondern Dokumentation.
