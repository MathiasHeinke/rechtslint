# Vorschläge zur Fallstudie Bauvorhaben

Vorschläge aus Programmierersicht, keine Befunde. Jeder Vorschlag nennt die Befunde, auf die er sich stützt
(`README.md` dieses Ordners, `schritte.json`, `befunde/K01` bis `K03`). Vor einer Veröffentlichung muss jemand mit
juristischem Blick gegenlesen. Ob ein Vorschlag Zeit spart, ist hier nicht gemessen.

## V-BAU-1 Eine Umweltprüfung je Fläche, nicht je Verfahren

**Befund:** Umweltauswirkungen werden im Plan (§ 2 Abs. 4 BauGB), in der Raumverträglichkeitsprüfung (§ 15 Abs. 1
ROG) und erneut im Zulassungsverfahren geprüft (§ 15 Abs. 5 ROG). Das Bundesrecht verzichtet auf die zweite Prüfung
nur in zwei Fällen: § 50 Abs. 1 UVPG und § 6 WindBG.

**Vorschlag:** Die Regel des § 6 WindBG verallgemeinern. Hatte eine Fläche eine Umweltprüfung, prüft das spätere
Verfahren nur noch, was der Plan nicht abgedeckt hat, und zwar für alle Vorhabenarten. Code-Bild: Ergebnis cachen
statt neu berechnen, mit klarer Regel, wann der Cache verfällt (§ 6 WindBG nimmt dafür das Datenalter von fünf Jahren).

## V-BAU-2 Eine Vollständigkeitsprüfung, ein Datensatz

**Befund:** Wird eine Raumverträglichkeitsprüfung durchgeführt, prüfen Raumordnungsbehörde (§ 15 Abs. 2 ROG) und
Genehmigungsbehörde (§ 7 Abs. 1 9. BImSchV) je einen Monat lang die Vollständigkeit. Beide verlangen Angaben nach
Anlage 2 UVPG.

**Vorschlag:** Ein gemeinsamer Antragsdatensatz, einmal auf Vollständigkeit geprüft und für beide Behörden bindend.
Code-Bild: eine Validierung am Eingang statt zwei in den Diensten dahinter.

## V-BAU-3 Konzentration ohne Lücke für Wasserrecht

**Befund:** § 13 BImSchG schließt wasserrechtliche Erlaubnisse und Bewilligungen ausdrücklich von der
Konzentrationswirkung aus. Wird eine gebraucht, läuft ein zweites Verfahren.

**Vorschlag:** Prüfen, ob die Ausnahme für typische Fälle eines Windvorhabens (Bauwasserhaltung,
Niederschlagseinleitung) nötig ist, oder ob die Genehmigungsbehörde im Benehmen mit der Wasserbehörde mitentscheiden
kann, so wie beim Naturschutz (§ 17 Abs. 1 BNatSchG). Code-Bild: Sonderfall im Interface schließen.

## V-BAU-4 Einvernehmen der Gemeinde dort, wo der Plan schon spricht, durch Information ersetzen

**Befund:** Bei § 30 Abs. 1 BauGB genügt die Unterrichtung der Gemeinde, bei §§ 31, 33, 34, 35 braucht es ihr
Einvernehmen mit zweimonatiger Fiktion (§ 36 BauGB), auch im immissionsschutzrechtlichen Verfahren.

**Vorschlag:** In ausgewiesenen Windenergiegebieten (§ 2 Nr. 1 WindBG), deren Ausweisung die Gemeinde selbst
beschlossen oder mitgetragen hat, das Einvernehmen wie bei § 30 Abs. 1 durch Unterrichtung ersetzen. Lesart, nicht
gemessen: Die Gemeinde hat ihren Willen dann schon im Plan erklärt.

## V-BAU-5 Fristen als Schnittstelle, Zurückstellung mit festem Ende

**Befund:** Bundesrecht setzt viele Einzelfristen, z. B. sieben oder drei Monate (§ 10 Abs. 6a BImSchG), einen Monat
(§ 10 Abs. 5 BImSchG, § 11 9. BImSchV) und sechs Wochen (§ 7 Abs. 6 UVPG). Die Zurückstellung nach § 15 Abs. 3 BauGB
kann eine Entscheidung um bis zu zwei Jahre anhalten. Für das Mehrfamilienhaus setzt das Bundesrecht keine
Entscheidungsfrist (M5); sie liegt beim Land.

**Vorschlag:** Für jede Vorhabenart eine einzige maschinenlesbare Fristenkette veröffentlichen (Bund und Land), mit
dem Beginn jeder Frist und der Folge eines Fristablaufs (Fiktion, Schweigen gilt als Zustimmung oder nichts). Die
Daten dafür liegen in `schritte.json`. Code-Bild: Zeitlimits gehören in die Schnittstelle, nicht in die Doku einzelner
Dienste.

## V-BAU-6 Verweisnetz des BauGB entflechten

**Befund:** BauGB und BNatSchG, BauGB und WindBG, BImSchG und WindBG verweisen gegenseitig aufeinander (24 Paare mit
Verweisen in beide Richtungen unter 13 Gesetzen; `daten.json` → `kanten_gesetze`). Für die Frage Windenergieanlage
erreichen die Verweise in drei Schritten 243 Normen in 33 Gesetzen.

**Vorschlag:** Für Windenergie an Land ein Leitgesetz mit vollständigem Ablauf. Die Fachgesetze liefern Maßstäbe
(Abstände, Prüfbereiche), aber keine Verfahrensschritte. Code-Bild: ein Einstiegspunkt mit klaren Abhängigkeiten
statt Verfahrenslogik in dreizehn Modulen.
