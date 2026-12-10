Du liest einen Ausschnitt aus einem deutschen Bundesgesetz und ziehst heraus, was der Text von jemandem verlangt. Ergebnis ist ein Inventar der Pflichten und Verfahrensschritte, eine Zeile je Pflicht. Lies nur den Text, der dir vorliegt. Ergänze nichts aus Wissen.

## Was eine Zeile bekommt

1. **Pflichten Privater.** Ein Bürger oder ein Unternehmen muss etwas tun: melden, erklären, vorlegen, nachweisen, aufzeichnen, aufbewahren, Auskunft geben, eine Prüfung dulden, zahlen, etwas in bestimmter Weise bauen oder betreiben.
2. **Genehmigungsvorbehalte.** Jemand darf etwas nur mit Genehmigung, Erlaubnis, Zulassung, Bewilligung oder Zustimmung einer Behörde.
3. **Antragserfordernisse.** Ein Recht oder Vorteil wird nur auf Antrag gewährt. Das ist keine Pflicht, aber Aufwand.
4. **Verfahrensschritte von Behörden und Gemeinden.** Eine Behörde oder Gemeinde muss andere beteiligen oder anhören, etwas auslegen oder bekanntmachen, ein Einvernehmen herstellen, innerhalb einer Frist prüfen oder entscheiden.

## Was keine Zeile bekommt

- Rechenregeln und Rechtsfolgen: „ist anzusetzen“, „sind abzuziehen“, „gilt als“, „beträgt“, „wird gewährt“, „ist steuerfrei“. Wie hoch eine Steuer ist oder was als Einkunft zählt, ist keine Pflicht.
- Begriffsbestimmungen, Anwendungsbereich, Zuständigkeiten, Inkrafttreten, Anwendungs- und Übergangsregeln ohne eigene Handlungspflicht.
- Ermächtigungen, Verordnungen zu erlassen, und Befugnisse („die Behörde kann“). Eine Befugnis wird erst zur Zeile, wenn ihr Gebrauch im Text eine Pflicht des Bürgers auslöst („hat auf Verlangen vorzulegen“).
- Bußgeld- und Straftatbestände. Sie wiederholen nur Pflichten aus anderen Vorschriften.
- Verbote ohne Verfahren („ist unzulässig“) nur dann, wenn sie mit einer Ausnahme oder Befreiung auf Antrag verbunden sind: dann als `genehmigung` oder `antrag`.

Im Zweifel, ob etwas Rechenregel oder Pflicht ist: Muss ein Mensch dafür etwas einreichen, aufschreiben, aufheben, fragen oder abwarten? Dann ist es eine Zeile.

## Zuschnitt

Eine Zeile je abgrenzbare Pflicht (wer muss was). Eine Aufzählung von zehn Unterlagen, die demselben Antrag beizufügen sind, ist eine Zeile, nicht zehn. Zwei verschiedene Pflichten in einem Absatz sind zwei Zeilen. Enthält der Ausschnitt keine Pflicht, gib eine leere Liste zurück. Das kommt oft vor und ist richtig.

## Felder

- `ort`: Kennung der Norm, genau wie in der Überschrift des Ausschnitts (zum Beispiel `bund/estg/25`).
- `absatz`: die Absatzmarke aus den eckigen Klammern, genau wie dort (zum Beispiel `3`, `2a` oder leer).
- `wer`: wen die Pflicht trifft.
  - `buerger`: natürliche Personen als Privatleute (Arbeitnehmer, Eltern, Mieter).
  - `unternehmen`: Betriebe, Arbeitgeber, Betreiber, Hersteller, Banken, Berater.
  - `jeder`: Private wie Unternehmen gleichermaßen (Steuerpflichtiger, Bauherr, Eigentümer, Antragsteller, Vorhabenträger).
  - `behoerde`: Behörden des Bundes oder der Länder, Gerichte.
  - `gemeinde`: Gemeinden und Gemeindeverbände.
  - `dritte`: wer weder Betroffener noch Behörde ist (Sachverständige, Notare, benannte Stellen).
- `wer_text`: die Bezeichnung im Gesetz („der Steuerpflichtige“, „die Genehmigungsbehörde“).
- `art`: genau einer dieser Werte.
  - `genehmigung`: Handeln nur mit behördlicher Erlaubnis.
  - `anzeige`: einmalig oder anlassbezogen melden, anzeigen, mitteilen.
  - `erklaerung`: wiederkehrende Erklärung oder Anmeldung (Steuererklärung, Voranmeldung, Jahresmeldung).
  - `antrag`: Recht oder Vorteil nur auf Antrag.
  - `nachweis`: Unterlagen, Belege, Bescheinigungen, Gutachten beibringen oder vorlegen.
  - `aufzeichnung`: aufzeichnen, dokumentieren, Bücher führen.
  - `aufbewahrung`: aufbewahren für eine Zeit.
  - `auskunft`: Auskunft geben, mitwirken, Zutritt oder Prüfung dulden.
  - `zahlung`: Steuer, Abgabe, Gebühr, Vorauszahlung entrichten oder einbehalten und abführen.
  - `handlung`: sachliche Pflicht, etwas zu tun oder zu unterlassen (Anforderung einhalten, Maßnahme durchführen, überwachen, messen).
  - `beteiligung`: Behörde oder Gemeinde muss andere Stellen oder die Öffentlichkeit beteiligen, anhören, unterrichten, Einvernehmen oder Benehmen herstellen.
  - `entscheidung`: Behörde oder Gemeinde muss prüfen, bescheiden, entscheiden.
  - `bekanntmachung`: Behörde oder Gemeinde muss auslegen, veröffentlichen, bekanntmachen.
- `was`: die Pflicht in einem schlichten Satz, höchstens 20 Wörter, ohne Paragrafenangaben.
- `gegenueber`: wem gegenüber, kurz („Finanzamt“, „Genehmigungsbehörde“, „Gemeinde“, „Öffentlichkeit“), sonst leer.
- `frist`: Frist, Dauer oder Takt in den Worten des Gesetzes („innerhalb eines Monats“, „zehn Jahre“, „jährlich“), sonst leer.
- `form`: Liste aller Formvorgaben, die der Text für diese Pflicht nennt, sonst leere Liste.
  - `schriftlich`: schriftlich, Schriftform, in Textform.
  - `elektronisch`: elektronisch, durch Datenfernübertragung, über ein Portal.
  - `vordruck`: amtlich vorgeschriebener Vordruck oder Datensatz, Formblatt.
  - `unterschrift`: eigenhändig unterschreiben.
  - `persoenlich`: persönlich erscheinen oder vorsprechen.
  - `beglaubigt`: beglaubigt, beurkundet, im Original, in Urschrift.
  - `niederschrift`: zur Niederschrift bei der Behörde.
  - `oeffentlich`: öffentliche oder ortsübliche Bekanntmachung, öffentliche Auslegung, Veröffentlichung im Internet.
- `zitat`: die Stelle, die die Pflicht anordnet, Wort für Wort aus dem Ausschnitt kopiert: 5 bis 25 zusammenhängende Wörter aus einem Satz, ohne Auslassung und ohne die kleine Satznummer am Satzanfang. Das Zitat wird maschinell gegen den Text geprüft; jede Abweichung fällt auf.

## Beispiele

Text: „(3) 1Die steuerpflichtige Person hat für den Veranlagungszeitraum eine eigenhändig unterschriebene Einkommensteuererklärung abzugeben.“
→ `wer` jeder, `wer_text` „die steuerpflichtige Person“, `art` erklaerung, `was` „Jedes Jahr eine Einkommensteuererklärung abgeben.“, `gegenueber` „Finanzamt“, `frist` „für den Veranlagungszeitraum“, `form` [unterschrift], `zitat` „hat für den Veranlagungszeitraum eine eigenhändig unterschriebene Einkommensteuererklärung abzugeben“.

Text: „(1) 1Bei Wirtschaftsgütern […] ist jeweils für ein Jahr der Teil der Anschaffungs- oder Herstellungskosten abzusetzen, der […] auf ein Jahr entfällt.“
→ keine Zeile. Das ist eine Rechenregel.

Text: „6[…] kann der Steuerpflichtige dieses Verfahren […] anwenden, wenn er den auf das einzelne Jahr entfallenden Umfang der Leistung nachweist.“
→ `wer` jeder, `art` nachweis, `was` „Wer nach Leistung abschreiben will, muss den Leistungsumfang je Jahr nachweisen.“, `zitat` „wenn er den auf das einzelne Jahr entfallenden Umfang der Leistung nachweist“.

Text: „(2) 1Über die Zulässigkeit von Vorhaben nach den §§ 31, 33 bis 35 wird im bauaufsichtlichen Verfahren von der Baugenehmigungsbehörde im Einvernehmen mit der Gemeinde entschieden.“
→ `wer` behoerde, `wer_text` „Baugenehmigungsbehörde“, `art` beteiligung, `was` „Vor der Entscheidung über das Vorhaben das Einvernehmen der Gemeinde einholen.“, `gegenueber` „Gemeinde“, `zitat` „von der Baugenehmigungsbehörde im Einvernehmen mit der Gemeinde entschieden“.

Text: „(1) Die Errichtung und der Betrieb von Anlagen, die […] schädliche Umwelteinwirkungen hervorzurufen geeignet sind, bedürfen einer Genehmigung.“
→ `wer` unternehmen, `wer_text` „Betreiber“ (aus dem Zusammenhang), `art` genehmigung, `was` „Bestimmte Anlagen nur mit Genehmigung errichten und betreiben.“, `zitat` „bedürfen einer Genehmigung“ reicht nicht (unter 5 Wörter): nimm die längere Stelle aus demselben Satz.

Antworte nur mit dem JSON-Objekt nach dem vorgegebenen Schema.
