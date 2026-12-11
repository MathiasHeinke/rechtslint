"""Neue Startseite: Bühne mit 3D-Szene und Zahlen-Sektionen.

bau.py ruft baue(k) mit den gezählten Werten auf und bekommt (html_inhalt, szene_json) zurück.
Jede Zahl kommt aus den Dateien des Baus; fremde Zahlen stehen in FREMD mit Quelle und Stand.
Die Szene selbst liegt in site/start/ (start.js, start.css, three.min.js, Erdbild, Schrift).
"""
import hashlib, html, json, math, os, re

E = html.escape

# Fremde Zahlen: nur amtliche Statistik, mit Quelle und Stand. Von Hand gepflegt, beim Bau nicht abgerufen.
FREMD = {
    'einwohner': (83467117, 'Statistisches Bundesamt, Bevölkerungsfortschreibung auf Grundlage des Zensus 2022, Stand 31.12.2025',
                  'https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Bevoelkerung/Bevoelkerungsstand/Tabellen/zensus-geschlecht-staatsangehoerigkeit-2025.html'),
    'wohnungen': (251937, 'Statistisches Bundesamt, fertiggestellte Wohnungen im Jahr 2024',
                  'https://www.destatis.de/DE/Themen/Branchen-Unternehmen/Bauen/_inhalt.html'),
}
# Lage der Karte (site/werkzeug/karte.py): x = (lon - LON0) * cos(51,2°) * S, y = (LAT0 - lat) * S
LON0, LAT0, KOS = 5.87, 55.06, math.cos(math.radians(51.2))


def zahl(n):
    return f'{n:,}'.replace(',', '.')


def _ringe(d):
    """SVG-Pfad (nur M, L, Z) in Ringe aus (x, y)."""
    aus = []
    for teil in re.split(r'[Mm]', d):
        pts = [(float(a), float(b)) for a, b in re.findall(r'(-?[\d.]+),(-?[\d.]+)', teil)]
        if len(pts) >= 3:
            aus.append(pts)
    return aus


def _innen(x, y, ring):
    drin = False
    j = len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            drin = not drin
        j = i
    return drin


def _gitter(laender, n, cache):
    """n Punkte eines Sechseckgitters innerhalb der Länder: [(x, y, landindex)], dazu der Gitterabstand."""
    if os.path.exists(cache):
        g = json.load(open(cache))
        if g.get('n') == n:
            return g['punkte'], g['d']
    boxen = [[(min(p[0] for p in r), min(p[1] for p in r), max(p[0] for p in r), max(p[1] for p in r)) for r in L['ringe']] for L in laender]
    w = max(b[2] for bs in boxen for b in bs)
    h = max(b[3] for bs in boxen for b in bs)

    def punkte(d):
        aus, dy, zeile, y = [], d * math.sqrt(3) / 2, 0, d / 2
        while y < h:
            x = d / 2 + (d / 2 if zeile % 2 else 0)
            while x < w:
                for li, L in enumerate(laender):
                    if any(b[0] <= x <= b[2] and b[1] <= y <= b[3] and _innen(x, y, r) for r, b in zip(L['ringe'], boxen[li])):
                        aus.append((round(x, 2), round(y, 2), li))
                        break
                x += d
            y += dy
            zeile += 1
        return aus

    d = 6.6
    pts = punkte(d)
    for _ in range(8):
        if n <= len(pts) <= n * 1.015:
            break
        d *= math.sqrt(len(pts) / (n * 1.007))
        pts = punkte(d)
    while len(pts) < n:
        d *= 0.995
        pts = punkte(d)
    # Überzählige gleichmäßig auslassen
    weg = set(sorted(range(len(pts)), key=lambda i: hashlib.md5(f'{pts[i][0]}|{pts[i][1]}'.encode()).hexdigest())[:len(pts) - n])
    pts = [p for i, p in enumerate(pts) if i not in weg]
    os.makedirs(os.path.dirname(cache), exist_ok=True)
    json.dump({'n': n, 'd': d, 'punkte': pts}, open(cache, 'w'), separators=(',', ':'))
    return pts, d


def _z(n, cls='z'):
    """Zahl, die beim Erscheinen hochzählt; ohne Skript steht der echte Wert da."""
    return f'<span class="{cls}" data-z="{n}">{zahl(n)}</span>'


def baue(k):
    """k: dict mit bund, st, stellen, verweise, stufen (Counter), gesetze (Liste), pflichten, karte, laender_namen,
    beitraege, stand, beispiel (Befund oder None), cache, einstiege (HTML)."""
    bund, pf = k['bund'], k['pflichten']
    gs = sorted(k['gesetze'], key=lambda g: hashlib.md5(g['id'].encode()).hexdigest())
    laender = [{'kz': L['kz'], 'name': L['name'], 'ringe': _ringe(L['d']), 'mitte': json.loads(L['mitte']) if isinstance(L['mitte'], str) else L['mitte']} for L in k['karte']['laender']]
    pts, abstand = _gitter(laender, len(gs), k['cache'])
    szene = {
        'karte': {'w': k['karte']['w'], 'h': k['karte']['h'], 'lon0': LON0, 'lat0': LAT0, 'kos': round(KOS, 5),
                  's': round(k['karte']['w'] / ((15.04 - LON0) * KOS), 3), 'abstand': round(abstand, 3)},
        'laender': [{'kz': L['kz'], 'name': L['name'], 'ringe': [[c for p in r for c in p] for r in L['ringe']]} for L in laender],
        'st': k['st'],
        'g': {'id': [g['id'].split('/', 1)[1] for g in gs], 'abk': [g['abk'] for g in gs],
              'titel': [g['titel'] if len(g['titel']) <= 96 else g['titel'][:93].rstrip() + ' …' for g in gs],
              'n': [g['normen'] for g in gs], 'v': [g['verweise'] for g in gs],
              'k': [g['kandidat'] for g in gs], 'l': [g['gelesen'] for g in gs], 'b': [g['bestaetigt'] for g in gs],
              'p': [g['pflichten'] for g in gs],
              'x': [p[0] for p in pts], 'y': [p[1] for p in pts], 'land': [p[2] for p in pts]},
    }
    stand = k['stand']
    ein, ein_q, ein_u = FREMD['einwohner']
    wo, wo_q, wo_u = FREMD['wohnungen']
    st = k['stufen']

    # Ersatzbild: Deutschland als Punktraster, steht sofort und bleibt ohne WebGL
    kw, kh = k['karte']['w'], k['karte']['h']
    pfade = ''.join(f'<path id="l-{L["kz"]}" d="{L["d"]}"/>' for L in k['karte']['laender'])
    linien = ''.join(f'<use href="#l-{L["kz"]}"/>' for L in k['karte']['laender'])
    ersatz = (f'<svg class="ersatz" viewBox="-10 -10 {kw + 20} {kh + 20}" aria-hidden="true"><defs>'
              f'<pattern id="raster" width="6.6" height="5.72" patternUnits="userSpaceOnUse"><circle cx="1.65" cy="1.43" r="1.15"/><circle cx="4.95" cy="4.29" r="1.15"/></pattern>'
              f'<clipPath id="land">{pfade}</clipPath></defs>'
              f'<rect width="{kw}" height="{kh}" fill="url(#raster)" clip-path="url(#land)" class="ersatz-raster"/><g class="ersatz-linie">{linien}</g></svg>')

    werte = ''.join(f'<div><dt>{E(n)}</dt><dd>{_z(v)}</dd></div>' for n, v in (
        ('Einwohner', ein), ('Regelwerke des Bundes', bund['gesetze']), ('Vorschriften', bund['normen']),
        ('Verweise', bund['verweise']), ('Pflichten, Kandidaten', pf['zeilen']), ('Befunde, gelesen', st['gelesen'] + st['bestaetigt'])))

    b = k['beispiel']
    beispiel = ''
    if b and b['stufe'] == 'bestaetigt':
        beispiel = (f'<a class="fund" href="{E(b["url"])}"><span class="fund-kopf"><span class="marke-b">bestätigt</span>{E(b["ort"])}</span>'
                    f'<span class="fund-zitat">„… die mit Ablauf des <mark>{E(b["treffer"])}</mark> noch nicht abgeschlossen sind …“</span>'
                    f'<span class="fund-was">Den 31. Juni gibt es nicht. Der Satz steht so im geltenden Gesetz.</span></a>')

    bau = k.get('bau')
    bau_sek = ''
    if bau:
        bau_sek = f'''<section class="sek" id="bauen">
<p class="sek-nr"><span>04</span> Ein Beispiel</p>
<h2>{_z(wo, "z-kopf")} neue Wohnungen. Ein Baugesetzbuch. 16 Bauordnungen.</h2>
<p class="sek-text">So viele Wohnungen wurden 2024 in Deutschland fertig. Der Bund regelt mit dem Baugesetzbuch, wo gebaut werden darf. Wie gebaut werden muss, steht in 16 Bauordnungen der Länder. Das Baugesetzbuch liest dieses Archiv schon, die Bauordnungen noch nicht.</p>
<div class="zahlen">
<a class="kachel" href="/{E(bau["id"])}"><b>{_z(bau["normen"])}</b><span>Vorschriften im Baugesetzbuch</span></a>
<a class="kachel" href="/{E(bau["id"])}"><b>{_z(bau["verweise"])}</b><span>Verweise aus dem Baugesetzbuch</span></a>
<div class="kachel"><b>{_z(bau["pflichten"])}</b><span>Zeilen im Pflichteninventar, ungeprüfte Kandidaten</span></div>
<div class="kachel leer"><b>0 <small>von 16</small></b><span>Landesbauordnungen erfasst</span></div>
</div>
<p class="quelle">Wohnungen: <a href="{E(wo_u)}" rel="noopener">{E(wo_q)}</a>. Übrige Zahlen: eigene Auswertung, Stand {E(stand)}.</p>
</section>'''

    st_name = 'Sachsen-Anhalt'
    chips = ''.join(
        (f'<a class="chip da" href="/st"><b>{E(n)}</b><span>Prototyp · {zahl(k["st"]["normen"])} Vorschriften</span></a>' if kz == 'st'
         else f'<span class="chip"><b>{E(n)}</b><span>noch nicht erfasst</span></span>')
        for kz, n in sorted(k['laender_namen'].items(), key=lambda x: x[1]))

    inhalt = f'''<section class="buehne" id="buehne">
<div class="buehne-bild">{ersatz}</div>
<canvas id="welt" aria-hidden="true"></canvas>
<div class="buehne-text">
<p class="kennung">Bundesrecht <i></i> Stand {E(stand)}</p>
<h1>Deutschland, gebaut aus <em>{zahl(bund["gesetze"])}</em> Gesetzen und Verordnungen.</h1>
<p class="lead">Jede Säule ist ein Regelwerk des Bundes, so hoch wie die Zahl seiner Vorschriften. Wir lesen das geltende Recht wie Quellcode: jede Stelle mit Adresse, jeder Verweis geprüft, jeder Fund mit Beleg.</p>
<p class="knoepfe"><a class="k-gold" href="/bund">Bundesrecht öffnen</a><a class="k-linie" href="#bestand">Die Zahlen</a></p>
</div>
<div class="pult">
<div class="schalter" role="group" aria-label="Ansicht der Karte"><button type="button" data-modus="bund" aria-pressed="true">Bund</button><button type="button" data-modus="laender" aria-pressed="false">Länder</button><span class="zoom"><button type="button" data-zoom="1" aria-label="Näher">+</button><button type="button" data-zoom="-1" aria-label="Weiter weg">−</button></span></div>
<dl class="werte">{werte}</dl>
<p class="legende"><span class="punkt gold"></span>Regelwerk <span class="punkt rot"></span>mit gelesenem oder bestätigtem Befund <span class="leg-rest">· Die Lage der Säulen hat keine Bedeutung.</span></p>
</div>
<aside class="info" id="info" hidden aria-live="polite"></aside>
<div class="tipp" id="tipp" hidden></div>
<button class="skip" id="skip" type="button" hidden>Flug überspringen</button>
<p class="buehne-quelle">Einwohner: <a href="{E(ein_u)}" rel="noopener">Statistisches Bundesamt, 31.12.2025</a></p>
</section>

<div class="farben" aria-hidden="true"><i></i><i></i><i></i></div>

<section class="sek" id="bestand">
<p class="sek-nr"><span>01</span> Der Bestand</p>
<h2>Das ganze Bundesrecht. Stelle für Stelle.</h2>
<p class="sek-text">Die Maschine holt den geltenden Text des Bundes und zerlegt ihn. Jeder Absatz bekommt eine feste Adresse, jeder Verweis wird aufgelöst und zum Link. So lässt sich Recht lesen wie ein Programm: von Stelle zu Stelle.</p>
<div class="zahlen">
<a class="kachel" href="/bund"><b>{_z(bund["gesetze"])}</b><span>Gesetze und Verordnungen</span></a>
<a class="kachel" href="/bund"><b>{_z(bund["normen"])}</b><span>Vorschriften</span></a>
<a class="kachel" href="/methode#stellen"><b>{_z(k["stellen"])}</b><span>Stellen mit fester Adresse</span></a>
<a class="kachel" href="/verflechtung"><b>{_z(bund["verweise"])}</b><span>erkannte Verweise</span></a>
</div>
<p class="adresse"><span>bund</span>/<span>bgb</span>/<span>823</span>/<span>abs1</span><a href="/bund/bgb/823#abs1">So sieht eine Adresse aus: § 823 Absatz 1 BGB →</a></p>
<p class="quelle">Quelle: eigene Auswertung der Konsolidierung von gesetze-im-internet.de, {zahl(bund["woerter"])} Wörter. Stand {E(stand)}.</p>
</section>

<section class="sek" id="pruefung">
<p class="sek-nr"><span>02</span> Die Prüfung</p>
<h2>Ein Linker und Lint für Gesetze.</h2>
<p class="sek-text">Wie ein Compiler prüft das Archiv, ob Verweise ins Leere gehen, ob es ein Datum gibt und ob die Zählung stimmt. Was die Maschine findet, ist ein Kandidat. Als Fehler gilt erst, was zwei Lesungen übersteht, die zweite von einem fremden Modell.</p>
<div class="trichter">
<a href="/fehler" style="--b:100%"><b>{_z(st["kandidat"])}</b><span>Kandidaten: maschinell gefunden, noch nicht gelesen</span></a>
<a href="/fehler" style="--b:62%"><b>{_z(st["gelesen"])}</b><span>gelesen: eine Lesung am amtlichen Text hat den Fund gehalten</span></a>
<a href="/fehler" style="--b:34%"><b>{_z(st["bestaetigt"])}</b><span>bestätigt: zwei Lesungen, zwei Modellfamilien</span></a>
</div>
{beispiel}
<p class="quelle">Quelle: eigene Prüfung, <a href="/methode">Methode und Grenzen</a>. Zurückgezogene Funde stehen <a href="/fehler/zurueckgezogen">öffentlich mit Grund</a>. Stand {E(stand)}.</p>
</section>

<section class="sek" id="pflichten">
<p class="sek-nr"><span>03</span> Die Pflichten</p>
<h2>Wer muss was? {_z(pf["zeilen"], "z-kopf")} Zeilen.</h2>
<p class="sek-text">Ein Sprachmodell hat das Bundesrecht einmal ganz gelesen und jede Pflicht und jeden Verfahrensschritt notiert. In einer fremden Stichprobe hielten zwei von drei Zeilen als klare Pflicht stand, jede siebte nicht. Es ist eine Zählung von Kandidaten, keine Liste geprüfter Pflichten.</p>
<div class="zahlen">
<div class="kachel"><b>{_z(pf["privat"])}</b><span>richten sich an Bürger und Unternehmen</span></div>
<div class="kachel"><b>{_z(pf["staat"])}</b><span>richten sich an Behörden und Gemeinden</span></div>
<div class="kachel rot"><b>{_z(pf["abgelaufen"])}</b><span>nennen eine Frist, die seit 2015 oder länger abgelaufen ist</span></div>
<div class="kachel"><b>{_z(pf["papier"])}</b><span>verlangen von Privaten Papier oder Erscheinen, ohne elektronischen Weg zu nennen</span></div>
</div>
<p class="weiter"><a href="/beitraege">Die ersten Streichvorschläge daraus →</a></p>
<p class="quelle">Quelle: eigenes Pflichteninventar, eine Lesung, <a href="/methode#pflichten">Verfahren und Gegenprobe</a>. Stand {E(stand)}.</p>
</section>

{bau_sek}

<section class="sek" id="laender">
<p class="sek-nr"><span>05</span> Die Karte</p>
<h2>Der Bund ist erfasst. 15 Länder stehen aus.</h2>
<p class="sek-text">Landesrecht liegt in den Portalen der Länder, jedes mit eigenen Regeln für die Nutzung. Ein Land kommt dazu, sobald seine Texte frei verwendbar sind. Sachsen-Anhalt ist der Prototyp.</p>
<div class="chips"><a class="chip da bund" href="/bund"><b>Bund</b><span>{zahl(bund["normen"])} Vorschriften</span></a>{chips}</div>
<p class="quelle">Stand {E(stand)}.</p>
</section>

<section class="sek mission" id="mission">
<p class="sek-nr"><span>06</span> Der Auftrag</p>
<h2>Recht ist der Quellcode des Staates. Jeder soll ihn lesen, prüfen und verbessern können.</h2>
<div class="saetze">
<div><h3>Offen</h3><p>Text, Befunde und Werkzeug stehen frei im Netz: als Seite, als JSON und als MCP-Server für KI-Agenten.</p></div>
<div><h3>Prüfbar</h3><p>Jeder Fund nennt Stelle, Beleg und Stufe. Was nicht hält, wird öffentlich zurückgezogen.</p></div>
<div><h3>Verbesserbar</h3><p>Zu einer Stelle gehört der Vorschlag: mit Wortvergleich und fertigem Änderungsbefehl. Bisher {zahl(k["beitraege"])} Beiträge.</p></div>
</div>
<p class="knoepfe"><a class="k-gold" href="/bund">Bundesrecht öffnen</a><a class="k-linie" href="/fehler">Befunde ansehen</a><a class="k-linie" href="/methode">Methode und Grenzen</a></p>
</section>

<section class="sek wege">
{k["einstiege"]}
</section>
<script type="module" src="/start/start.js"></script>'''
    return inhalt, json.dumps(szene, ensure_ascii=False, separators=(',', ':'))
