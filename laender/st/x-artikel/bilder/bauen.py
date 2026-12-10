"""Erzeugt die Grafiken des X-Artikels als HTML und PNG (Chrome headless). Zahlen aus dem Repo, Stand 10.12.2026."""
import subprocess, pathlib, tempfile
H = pathlib.Path(__file__).parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
body{background:#25272b;color:#f3f1ec;font-family:"Helvetica Neue",Arial,sans-serif;-webkit-font-smoothing:antialiased}
.w{padding:64px 80px;height:100%}
.k{font-size:22px;letter-spacing:.14em;text-transform:uppercase;color:#f0b44c;font-weight:600}
h1{font-size:58px;line-height:1.08;font-weight:700;letter-spacing:-.01em;margin:14px 0 0}
.sub{font-size:26px;color:#b9b6ae;margin-top:14px;line-height:1.35}
.fuss{position:absolute;left:80px;right:80px;bottom:34px;font-size:18px;color:#8d8a83;display:flex;justify-content:space-between}
.mono{font-family:"SF Mono",Menlo,monospace}
"""
def seite(name, w, h, body):
    p = H / f"{name}.html"
    p.write_text(f'<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><style>{CSS}html,body{{width:{w}px;height:{h}px;position:relative;overflow:hidden}}</style></head><body>{body}</body></html>')
    subprocess.run([CHROME, "--headless=new", "--hide-scrollbars", f"--window-size={w},{h}",
                    f"--user-data-dir={tempfile.mkdtemp()}",
                    f"--screenshot={H / (name + '.png')}", f"file://{p}"], capture_output=True)

FUSS = '<div class="fuss"><span>Fyn Labs · rechtslint</span><span>Stand 10.12.2026 · Quelle: gesetze-im-internet.de, eigene Auswertung</span></div>'

# 0 Hauptbild 1500x600 (5:2)
zahlen = [("6.153","Gesetze und Verordnungen"),("108.832","Einzelnormen"),("375.535","Verweise erkannt"),("21 Mio.","Wörter")]
kacheln = "".join(f'<div style="flex:1"><div style="font-size:56px;font-weight:700;color:#f0b44c" class="mono">{a}</div><div style="font-size:21px;color:#b9b6ae;margin-top:6px">{b}</div></div>' for a,b in zahlen)
seite("0-hauptbild", 1500, 600, f'''<div class="w" style="padding:58px 76px">
<div class="k">Das deutsche Bundesrecht, gelesen wie Programmcode</div>
<h1 style="font-size:66px;max-width:1300px">Wir prüfen Gesetze wie alte Software:<br>tote Verweise, Tippfehler, Altlasten.</h1>
<div style="display:flex;gap:40px;margin-top:52px;border-top:2px solid #3d4046;padding-top:30px">{kacheln}</div>
</div><div class="fuss" style="left:76px;right:76px;bottom:26px"><span>Fyn Labs · rechtslint</span><span>Stand 10.12.2026</span></div>''')

# 1 Sechs bestätigte Fehler 1600x900
fehler = [
 ("31. Juni 2025","LNG-Beschleunigungsgesetz § 13 Abs. 3","Datum, das es nicht gibt","Gesetzblatt"),
 ("31.2.2008","AwSV, Anlage 1 (Zitat ABl. L 353)","Datum, das es nicht gibt","Gesetzblatt"),
 ("befreiende Wirkung nach nach","Publizitätsgesetz § 14 Abs. 2","doppeltes Wort","Gesetzblatt"),
 ("sowie durch durch Einsparungen","EUTBV § 6 Abs. 2","doppeltes Wort","Gesetzblatt"),
 ("27,60 Euro Euro","Personalausweisgebührenverordnung § 1","doppeltes Wort","Konsolidierung"),
 ("§ 1516 Abs. 2 Absatz 2","BGB § 1517 Abs. 1","doppelte Absatzangabe","Konsolidierung"),
]
def karte(z,o,a,h):
    farbe = "#f0b44c" if h=="Gesetzblatt" else "#7fb6d8"
    return f'''<div style="background:#2f3237;border-radius:14px;padding:20px 26px;border-left:6px solid {farbe}">
<div class="mono" style="font-size:31px;font-weight:600;color:#fff">„{z}“</div>
<div style="font-size:21px;color:#d8d5cd;margin-top:12px">{o}</div>
<div style="font-size:18px;color:#8d8a83;margin-top:8px">{a} · <span style="color:{farbe}">steht so im {"Bundesgesetzblatt" if h=="Gesetzblatt" else "Text von gesetze-im-internet.de"}</span></div></div>'''
seite("1-bestaetigte-fehler", 1600, 900, f'''<div class="w" style="padding-top:52px">
<div class="k">Bestätigt</div>
<h1>Sechs Fehler im geltenden Bundesrecht,<br>doppelt gegengelesen</h1>
<div class="sub">Gefunden von der Maschine, gelesen von zwei KI-Modellen anderer Hersteller (Gemini, Grok), am amtlichen Text nachgeschlagen.</div>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:26px">{"".join(karte(*f) for f in fehler)}</div>
</div>{FUSS}''')

# 2 Kandidaten je Klasse 1600x900
klassen = [
 ("Verweis auf aufgehobenes EU-Recht",6480,90),
 ("Behörde oder Staat, den es nicht mehr gibt",6322,69),
 ("abgelaufene Frist, erledigte Übergangsregel",4418,None),
 ("Verweis auf aufgehobenes Bundesgesetz",2245,78),
 ("Beträge in D-Mark oder Reichsmark",1138,62),
 ("Verweis auf weggefallene Vorschrift",710,72),
 ("Verweis auf Absatz, den es nicht gibt",580,57),
]
mx = 6480
zeilen = ""
for name,n,q in klassen:
    breite = n/mx*780
    qt = f'{q} %' if q else '<span style="color:#8d8a83">offen</span>'
    zeilen += f'''<div style="display:flex;align-items:center;margin-top:20px">
<div style="width:470px;font-size:23px;color:#e6e3dc">{name}</div>
<div style="width:800px;display:flex;align-items:center"><div style="height:38px;width:{breite:.0f}px;background:#f0b44c;border-radius:4px"></div>
<div class="mono" style="font-size:24px;margin-left:14px;font-weight:600">{f"{n:,}".replace(",",".")}</div></div>
<div class="mono" style="width:150px;text-align:right;font-size:24px;color:#9fd39b">{qt}</div></div>'''
seite("2-kandidaten", 1600, 900, f'''<div class="w">
<div class="k">Kandidaten nach Filtern</div>
<h1>Wo das Bundesrecht auf Totes zeigt</h1>
<div class="sub">Stellen je Fehlerklasse nach allen Filtern. Rechts: Anteil echter Treffer in einer Stichprobe von 50 gelesenen Fällen.</div>
<div style="display:flex;margin-top:30px;font-size:18px;color:#8d8a83"><div style="width:470px"></div><div style="width:800px">Stellen</div><div style="width:150px;text-align:right">echt</div></div>
{zeilen}
<div style="font-size:19px;color:#8d8a83;margin-top:34px;max-width:1400px">Kandidaten sind keine bestätigten Fehler. Vor den Filtern waren es ein Vielfaches: bei den weggefallenen Vorschriften 2.717 Rohtreffer, 710 blieben übrig.</div>
</div>{FUSS}''')

# 3 Verschachtelung 1600x900
stufen = [("direkt",2,18),("2 Schritte",6,102),("3 Schritte",12,422)]
blocks = ""
for lab,med,p99 in stufen:
    blocks += f'''<div style="flex:1;background:#2f3237;border-radius:14px;padding:26px 30px">
<div style="font-size:21px;color:#b9b6ae">{lab}</div>
<div class="mono" style="font-size:64px;font-weight:700;color:#f0b44c;margin-top:6px">{med}</div>
<div style="font-size:19px;color:#b9b6ae">Normen bei der Hälfte</div>
<div class="mono" style="font-size:34px;font-weight:600;margin-top:16px">{p99}+</div>
<div style="font-size:19px;color:#b9b6ae">bei jeder hundertsten</div></div>'''
seite("3-verschachtelung", 1600, 900, f'''<div class="w">
<div class="k">Verschachtelung</div>
<h1>Wer einem Verweis folgt,<br>landet schnell im ganzen Bundesrecht</h1>
<div class="sub">Wie viele andere Vorschriften man von einer Norm aus über Verweise erreicht.</div>
<div style="display:flex;gap:22px;margin-top:38px">{blocks}</div>
<div style="display:flex;gap:22px;margin-top:22px">
<div style="flex:1;border:2px solid #3d4046;border-radius:14px;padding:22px 30px"><span class="mono" style="font-size:40px;font-weight:700;color:#fff">17.474</span><span style="font-size:22px;color:#b9b6ae"> Normen aus 772 Gesetzen erreicht die Hälfte aller Normen mit Verweis, wenn man jeder Kette bis zum Ende folgt.</span></div>
<div style="flex:1;border:2px solid #3d4046;border-radius:14px;padding:22px 30px"><span class="mono" style="font-size:40px;font-weight:700;color:#fff">10.150</span><span style="font-size:22px;color:#b9b6ae"> Normen in 558 Gesetzen bilden einen Knoten, in dem jede jede andere erreicht. Größter Anteil: SGB V mit 422.</span></div>
</div></div>{FUSS}''')

# 4 Säule B: Lebenslage Bau 1600x900
schritte = [("Planungsrechtliche Lage klären",3,5),("Bebauungsplan aufstellen",2,23),("Planung sichern",0,5),("Art und Maß der Nutzung",0,3),("Bauantrag",None,None),("Einvernehmen der Gemeinde",0,2),("Naturschutz, Artenschutz",1,2),("Energiestandard nachweisen",15,0),("Abwasser",0,0)]
sk = 18
zz = ""
for i,(n,p,b) in enumerate(schritte,1):
    if p is None:
        balken = '<div style="font-size:20px;color:#f0b44c">steht in der Landesbauordnung, hier noch nicht gelesen</div>'
    else:
        balken = f'<div style="display:flex;align-items:center;gap:6px"><div style="width:330px;display:flex;align-items:center;gap:6px"><div style="height:26px;width:{p*sk}px;background:#7fb6d8;border-radius:3px"></div><div class="mono" style="font-size:20px">{p}</div></div><div style="height:26px;width:{b*sk}px;background:#f0b44c;border-radius:3px"></div><div class="mono" style="font-size:20px">{b}</div></div>'
    zz += f'<div style="display:flex;align-items:center;height:50px;border-bottom:1px solid #34373c"><div class="mono" style="width:44px;color:#8d8a83;font-size:20px">{i}</div><div style="width:430px;font-size:22px">{n}</div>{balken}</div>'
seite("4-lebenslage-bau", 1600, 900, f'''<div class="w" style="padding-top:56px">
<div class="k">Säule B · Lebenslage statt Gesetz</div>
<h1 style="font-size:52px">Ein Mehrfamilienhaus in Sachsen-Anhalt:<br>was allein das Bundesrecht je Schritt verlangt</h1>
<div style="display:flex;gap:34px;margin-top:22px;font-size:21px;color:#b9b6ae">
<span><span style="display:inline-block;width:18px;height:18px;background:#7fb6d8;border-radius:3px;vertical-align:-2px"></span> Pflichten für Bauherren (20)</span>
<span><span style="display:inline-block;width:18px;height:18px;background:#f0b44c;border-radius:3px;vertical-align:-2px"></span> Schritte von Behörden und Gemeinde (38)</span></div>
<div style="margin-top:14px">{zz}</div>
<div style="font-size:19px;color:#8d8a83;margin-top:18px">Gelesen aus 17 Bundesgesetzen, jede Zeile mit wörtlichem Zitat geprüft. Eine zweite KI fand mehr: Die Zahlen sind Untergrenzen.</div>
</div>{FUSS}''')
print("fertig")
