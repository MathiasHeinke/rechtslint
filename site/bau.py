"""rechtslint — statischer Seitengenerator für das Lesearchiv.

Liest den Datenvertrag (PLAN.md): daten/<ebene>/<gesetz>.json, befunde/*.jsonl, optional md/.
Fehlt daten/ (Strang A), nimmt er site/fixtures/. Schreibt site/out/: HTML je Seite, .md-Zwilling
je Seite, index.json je Ebene, llms.txt, vercel.json. Baut nur Gesetze neu, deren Eingaben sich
geändert haben (Prüfsumme je Gesetz in out/.bau.json).

  python3 -I site/bau.py            # inkrementell
  python3 -I site/bau.py --alles    # alles neu
  python3 -I site/bau.py --nur bgb,stgb,gg   # nur diese Gesetze (schneller Probebau)
"""
import argparse, collections, hashlib, html, json, os, re, shutil, sys, time, urllib.parse

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
OUT = os.path.join(HIER, 'out')
VERSION = '2026-12-11.1'  # erhöhen, wenn sich Vorlagen ändern: dann wird alles neu gebaut

ap = argparse.ArgumentParser()
ap.add_argument('--alles', action='store_true')
ap.add_argument('--nur', default='')
ap.add_argument('--daten', default='')
ap.add_argument('--befunde', default='')
ap.add_argument('--ohne-nachbar', action='store_true', help='ohne Inhalte aus nachbar/lean4germanlaw bauen')
ap.add_argument('--aus', default='', help='anderer Ausgabeordner statt site/out')
ap.add_argument('--rueckkanal', action='store_true', help='Rückkanal (Mitmachen, Repo-Link, Meldeknöpfe) bauen, auch wenn der Schalter in konfig.json aus ist')
ap.add_argument('--start-vorschau', default='', help='neue Startseite als eigene kleine Seite in diesen Ordner bauen (Vercel-Vorschau)')
args = ap.parse_args()
if args.aus:
    OUT = os.path.abspath(args.aus)
T0 = time.time()


def quelle(name, fixture):
    p = os.path.join(WURZEL, name)
    return p if os.path.isdir(p) and os.listdir(p) else os.path.join(HIER, 'fixtures', fixture)


DATEN = args.daten or quelle('daten', 'daten')
BEFUNDE_ORDNER = [args.befunde] if args.befunde else [os.path.join(WURZEL, 'befunde'), os.path.join(HIER, 'fixtures', 'befunde')]
MD_A = os.path.join(WURZEL, 'md')  # Strang A: fertige Markdown-Zwillinge, falls vorhanden
BEITRAEGE = os.path.join(HIER, 'beitraege')
NACHBAR = os.path.join(WURZEL, 'nachbar', 'lean4germanlaw')
KONFIG = json.load(open(os.path.join(HIER, 'konfig.json'), encoding='utf-8'))
NAME = KONFIG['name']  # der einzige Ort für den Namen der Seite
BASIS = KONFIG.get('basis', 'https://offenesrecht.de')  # Adresse für canonical und die Vorschaukarten (og:url, og:image)
REPO = KONFIG.get('repo', '')  # öffentliches Repository: Quelltext und Sammelstelle für Einreichungen (Issues)
KONTAKT = KONFIG.get('kontakt', '')
RUECKKANAL = bool(REPO) and (bool(KONFIG.get('rueckkanal')) or args.rueckkanal)  # Mitmachen-Seite, Repo-Link und Meldeknöpfe; aus, bis Mathias ihn freigibt
if RUECKKANAL:
    VERSION += '+r'  # der Schalter ändert jede Seite
MCP_URL = KONFIG.get('mcp_url')  # öffentlicher MCP-Server über HTTP (site/mcp/http), falls betrieben
sys.path.insert(0, HIER)
import kawerau  # noqa: E402
KARTE = json.load(open(os.path.join(HIER, 'vorlagen', 'karte.json')))

E = html.escape
# Suchmaschinen: mit "index": true in konfig.json offen (Sitemap, index/follow). Aus: jede Seite noindex, robots.txt sperrt.
INDEX = bool(KONFIG.get('index'))
if INDEX:
    VERSION += '+i'
NICHT_INDEX = set()  # Adressen, die auch bei offener Seite noindex tragen und in keiner Sitemap stehen


def zeile(text, n=155):
    """Fließtext auf eine Beschreibungszeile gekürzt, am Wortende."""
    t = re.sub(r'\s+', ' ', re.sub(r'[\x00-\x1f\ue000-\uf8ff]', ' ', text)).strip()
    return t if len(t) <= n else t[:n].rsplit(' ', 1)[0].rstrip(',;:(–-') + ' …'


def norm_leer(n):
    """Weggefallene Vorschrift ohne Wortlaut: bleibt lesbar, steht aber nicht im Suchindex."""
    return n.get('status') == 'weggefallen' and not ''.join(a['text'] for a in n['absaetze']).strip('()weggefalen -')


def krumen_ld(teile):
    """[(name, pfad)] -> BreadcrumbList"""
    return {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': nm, 'item': BASIS + pf} for i, (nm, pf) in enumerate(teile)]}


def ld_html(ld):
    return '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/') + '</script>\n' if ld else ''
EBENEN = {'bund': 'Bund', 'st': 'Sachsen-Anhalt'}
LAENDER = {'bw': 'Baden-Württemberg', 'by': 'Bayern', 'be': 'Berlin', 'bb': 'Brandenburg', 'hb': 'Bremen', 'hh': 'Hamburg',
           'he': 'Hessen', 'mv': 'Mecklenburg-Vorpommern', 'ni': 'Niedersachsen', 'nw': 'Nordrhein-Westfalen',
           'rp': 'Rheinland-Pfalz', 'sl': 'Saarland', 'sn': 'Sachsen', 'st': 'Sachsen-Anhalt', 'sh': 'Schleswig-Holstein', 'th': 'Thüringen'}
CODES = collections.OrderedDict([
    ('V01', ('Verweis auf weggefallene Norm', 'Die Vorschrift verweist auf eine Norm, die im Zielgesetz als weggefallen oder aufgehoben steht.')),
    ('V02', ('Verweis auf nicht vorhandene Norm', 'Die Vorschrift verweist auf eine Norm, die es im Zielgesetz nicht gibt.')),
    ('V03', ('Verweis auf aufgehobenes Gesetz', 'Die Vorschrift nennt ein Gesetz, das nicht mehr gilt.')),
    ('V04', ('Verweis auf aufgehobenes EU-Recht', 'Die Vorschrift verweist auf einen EU-Rechtsakt, der aufgehoben oder ersetzt ist.')),
    ('V05', ('Verweis trifft Neufassung gleichen Namens', 'Der Verweis zielt auf ein Gesetz, das unter gleichem Namen neu gefasst wurde und anderen Inhalt hat.')),
    ('V06', ('Ermächtigungsgrundlage fehlt', 'Die Verordnung nennt eine Ermächtigungsgrundlage, die heute fehlt oder weggefallen ist. Ein loses Ende im Text, keine Aussage über die Wirksamkeit der Verordnung.')),
    ('T01', ('Unmögliches Datum', 'Der Text nennt einen Kalendertag, den es nicht gibt.')),
    ('T02', ('Doppeltes Wort, Tippfehler', 'Ein Wort steht doppelt oder ist offensichtlich verschrieben.')),
    ('T03', ('Doppelte oder lückenhafte Zählung', 'Nummern, Absätze oder Paragrafen sind doppelt vergeben oder übersprungen.')),
    ('T04', ('Inhaltsübersicht passt nicht', 'Die Inhaltsübersicht nennt Vorschriften anders, als sie im Gesetz stehen, oder fehlt für vorhandene.')),
    ('T05', ('Amtlicher Vermerk zur Konsolidierung', 'Ein amtlicher Vermerk sagt, dass ein Änderungsbefehl nicht ausführbar oder die Konsolidierung nicht abgeschlossen ist.')),
    ('A01', ('Abgelaufene Frist, erledigte Übergangsvorschrift', 'Eine Frist oder Übergangsregel ist abgelaufen und hat keinen Anwendungsfall mehr.')),
    ('A02', ('Alte Währung', 'Der Text nennt Beträge in Deutscher Mark oder Reichsmark.')),
    ('A03', ('Alte Behörde, alter Staat', 'Der Text nennt eine Behörde oder einen Staat, den es nicht mehr gibt.')),
    ('A04', ('Alte Rechtschreibung', 'Der geltende Text folgt der Schreibung vor 1996.')),
    ('K01', ('Verweiskette über Schwellwert', 'Wer die Norm verstehen will, muss mehr Verweisen folgen, als der Schwellwert zulässt.')),
    ('K02', ('Verweiszyklus', 'Normen verweisen im Kreis aufeinander.')),
    ('K03', ('Riesennorm', 'Die Norm ist so lang, dass sie wie ein Gottobjekt im Code wirkt.')),
    ('Q01', ('Leeres Intervall, unerfüllbare Grenzen', 'Eine Datums-, Betrags- oder Fristgrenze kann nie erfüllt werden.')),
    ('Q02', ('Wechselndes Vergleichszeichen', 'Derselbe Schwellenwert steht im selben Gesetz einmal mit „mehr als“, einmal mit „mindestens“.')),
    ('O01', ('Unbestimmter Rechtsbegriff', 'Messgröße, kein Fehler: Die Norm überlässt die Bedeutung eines Begriffs der Auslegung.')),
    ('O02', ('Ermessen', 'Messgröße, kein Fehler: Die Norm räumt mit „kann“, „soll“ oder „in der Regel“ Ermessen ein.')),
    ('F01', ('Schriftform', 'Messgröße, kein Fehler: Die Norm verlangt Schriftform ohne elektronischen Weg.')),
    ('F02', ('Persönliches Erscheinen', 'Messgröße, kein Fehler: Die Norm verlangt persönliches Erscheinen oder eine Erklärung zur Niederschrift.')),
    ('F03', ('Beglaubigung, Urschrift', 'Messgröße, kein Fehler: Die Norm verlangt Beurkundung, Beglaubigung, das Original oder mehrere Ausfertigungen.')),
    ('F04', ('Eigenhändige Unterschrift', 'Messgröße, kein Fehler: Die Norm verlangt eine Unterschrift.')),
    ('F05', ('Amtlicher Vordruck', 'Messgröße, kein Fehler: Die Norm verlangt einen Vordruck oder ein Formblatt.')),
])
MESSGROESSE = {'O01', 'O02', 'F01', 'F02', 'F03', 'F04', 'F05'}
INLINE = ('V', 'T', 'A', 'Q')
HERKUNFT = {'ungeprueft': 'ungeprüft', 'gesetzblatt': 'steht so im verkündeten Text (Bundesgesetzblatt)', 'konsolidierung': 'nur in der nichtamtlichen Konsolidierung'}
LEAN_STATUS = {'modeled': 'modelliert', 'premise': 'Prämisse', 'open': 'offen'}
ART_NAME = {'aenderung': 'Änderung', 'streichung': 'Streichung', 'kommentar': 'Kommentar'}
ZWEITFUND = {'lean-german-law': ('Kevin Gruetters, lean-german-law', 'https://github.com/0hEve/lean-german-law')}


def zweitfund_html(b):
    z = ZWEITFUND.get(b.get('zweitfund'))
    return f'Unabhängig ebenso gefunden von <a href="{z[1]}" rel="noopener">{E(z[0])}</a>' if z else ''


HERKUNFT_K = ('Quelle: <a href="https://github.com/lukaskawerau/lean4germanlaw" rel="noopener">Lukas Kawerau, lean4germanlaw</a>'
              ' · <a href="/lean">Law as Code</a>')


def lean_status_html(a):
    return '' if a['status'] == 'modeled' else f' <span class="leise">({E(LEAN_STATUS.get(a["status"], a["status"] or ""))})</span>'


LSTUFEN = collections.OrderedDict([
    ('L0', 'Quelltext und Herkunft'), ('L1', 'Gliederung und Verweise'), ('L2', 'Beträge, Daten, Grenzen, Definitionen'),
    ('L3', 'ausführbare Regeln'), ('L4', 'Tatsachen und Wertung')])
CODE_L = {'V': 'L1', 'K': 'L1', 'T01': 'L2', 'T02': 'L0', 'T03': 'L1', 'A': 'L2', 'Q': 'L2', 'O': 'L4', 'F': 'L2'}


def pruefstufe(b):
    e = str(b.get('pruefstufe') or '')
    return e if re.fullmatch(r'L[0-4]', e) else CODE_L.get(b['code']) or CODE_L.get(b['code'][:1], 'L1')


def anz(b):
    a = b.get('anzahl')
    return a if isinstance(a, int) and a > 0 else 1


def burl(b):
    return ('/auslegung/' if b['code'] in MESSGROESSE else '/fehler/') + b['id']


def curl(c):
    return ('/auslegung/' if c in MESSGROESSE else '/fehler/') + c


KRAFT = re.compile(r'mWv (\d{1,2}\.\d{1,2}\.\d{4}) in Kraft')


def kuenftig_ab(n):
    m = KRAFT.search(n.get('fussnote') or '')
    return m.group(1) if m else ''


STUFEN = ['kandidat', 'gelesen', 'bestaetigt', 'verworfen']
STUFE_NAME = {'kandidat': 'ungeprüfter Kandidat', 'gelesen': 'gelesen', 'bestaetigt': 'bestätigt', 'verworfen': 'verworfen'}
STUFE_LANG = {'kandidat': 'maschinell gefunden, noch nicht gelesen', 'gelesen': 'einmal am amtlichen Text gelesen',
              'bestaetigt': 'zweimal gelesen, zweite Lesung aus anderer Modellfamilie', 'verworfen': 'gelesen und verworfen'}
GROSSE = ['bgb', 'stgb', 'gg', 'zpo', 'stpo', 'hgb', 'ao-1977', 'estg', 'baugb', 'vwvfg', 'famfg', 'gvg', 'aktg', 'gmbhg',
          'inso', 'ustg', 'bimschg', 'sgb-1', 'sgb-2', 'sgb-3', 'sgb-5', 'sgb-6', 'sgb-8', 'sgb-10', 'sgb-12', 'owig']


def zahl(n):
    return f'{n:,}'.replace(',', '.')


def mio(n):
    return f'{n / 1e6:.1f}'.replace('.', ',') + ' Mio.'


INHALTE_P = os.path.join(OUT, '.inhalte.json')
INHALTE = {} if args.alles or not os.path.exists(INHALTE_P) else json.load(open(INHALTE_P))
GESCHRIEBEN = [0, 0]
AKTUELL = set()


def schreibe(rel, text):
    """Schreibt nur, wenn sich der Inhalt geändert hat (Prüfsumme in out/.inhalte.json)."""
    AKTUELL.add(rel)
    b = text.encode('utf-8')
    h = hashlib.sha1(b).hexdigest()[:16]
    p = os.path.join(OUT, rel)
    if INHALTE.get(rel) == h and os.path.exists(p):
        GESCHRIEBEN[1] += 1
        return
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, 'wb') as f:
        f.write(b)
    INHALTE[rel] = h
    GESCHRIEBEN[0] += 1


def relpfad(von_id, zu_id):
    """relativer Link zwischen .md-Dateien zweier Kennungen"""
    return os.path.relpath(zu_id + '.md', os.path.dirname(von_id + '.md'))



ICON_SUCHE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>'
ICON_THEMA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 0 0 16z" fill="currentColor"/></svg>'
ICON_MD = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 15V9l2.5 3L12 9v6M16 9v6m-2-2 2 2 2-2"/></svg>'
ICON_EXT = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 4h6v6M20 4l-9 9M18 14v5a1 1 0 0 1-1 1H5a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h5"/></svg>'


OG_BILD = {'bund': 'gesetz', 'st': 'gesetz', 'fehler': 'befund', 'auslegung': 'befund', 'beitraege': 'beitrag'}  # ein Bild je Seitentyp


def issue_url(vorlage, titel='', **felder):
    """Adresse eines Issue-Formulars im Repo; Felder werden über ihre id vorbefüllt (dieselbe Regel steht in statisch/app.js)."""
    return f'{REPO}/issues/new?' + urllib.parse.urlencode({'template': vorlage + '.yml', **({'title': titel} if titel else {}), **felder})


def seite(titel, inhalt, *, url, md=None, beschreibung='', aktiv='', breit=True, html_klasse='', head='', rahmen=True, fuss='', og_titel='', bild='', index=True, ld=None):
    if not index:
        NICHT_INDEX.add(url)
    robots = 'index, follow, max-image-preview:large' if INDEX and index else ('noindex, follow' if INDEX else 'noindex, nofollow')
    if url == '/':  # Inhabernachweis für Search Console und Bing Webmaster, nur auf der Startseite
        head = ''.join(f'<meta name="{E(k)}" content="{E(v)}">\n' for k, v in (KONFIG.get('bestaetigung') or {}).items()) + head
    bild = bild or ('start' if url == '/' else OG_BILD.get(aktiv, 'seite'))
    karte = (f'<link rel="canonical" href="{BASIS}{E(url)}">\n<meta property="og:type" content="{"website" if url == "/" else "article"}">\n'
             f'<meta property="og:site_name" content="{E(NAME)}">\n<meta property="og:locale" content="de_DE">\n'
             f'<meta property="og:title" content="{E(og_titel or titel)}">\n<meta property="og:description" content="{E(beschreibung or titel)}">\n'
             f'<meta property="og:url" content="{BASIS}{E(url)}">\n<meta property="og:image" content="{BASIS}/statisch/og-{bild}.jpg">\n'
             f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta name="twitter:card" content="summary_large_image">\n')
    nav = [('/bund', 'Bund', 'bund')] + ([('/lean', 'Law as Code', 'lean')] if K else []) + [
        ('/fehler', 'Fehler', 'fehler'), ('/auslegung', 'Auslegung', 'auslegung'), ('/beitraege', 'Beiträge', 'beitraege'),
        ('/api', 'API', 'api'), ('/methode', 'Methode', 'methode')] + ([('/mitmachen', 'Mitmachen', 'mitmachen')] if RUECKKANAL else [])
    navh = ''.join(f'<a href="{h}"{" aria-current=page" if aktiv == k else ""}>{n}</a>' for h, n, k in nav)
    alt = f'<link rel="alternate" type="text/markdown" href="{E(md)}">' if md else ''
    return f'''<!doctype html>
<html lang="de"{f' class="{html_klasse}"' if html_klasse else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="{robots}">
<title>{E(titel)} · {E(NAME)}</title>
<meta name="description" content="{E(beschreibung or titel)}">
{karte}<link rel="stylesheet" href="/statisch/app.css">
{head}{alt}
{ld_html(ld)}<link rel="icon" href="/statisch/favicon.svg">
<script>try{{var t=localStorage.getItem('thema');if(t)document.documentElement.setAttribute('data-thema',t)}}catch(e){{}}</script>
</head>
<body>
<a class="sprung" href="#inhalt">Zum Inhalt</a>
<header class="kopf"><div class="kopf-innen">
<a class="marke" href="/"><span class="marke-zeichen">§</span>{E(NAME)}</a>
<nav class="nav" aria-label="Hauptbereiche">{navh}</nav>
<div class="kopf-rechts">
<button class="suchknopf" type="button" data-suche aria-label="Suchen">{ICON_SUCHE}<span class="lbl">Gesetz oder Paragraf</span><kbd>/</kbd></button>
<button class="knopf-icon" type="button" id="thema" aria-label="Ansicht wechseln">{ICON_THEMA}</button>
</div></div></header>
<main id="inhalt"{(' class="rahmen' + ('' if breit else ' schmal') + '"') if rahmen else ''}>
{inhalt}
</main>
<footer class="fuss"{f' data-repo="{E(REPO)}" data-mail="{E(KONTAKT)}"' if RUECKKANAL else ''}><div class="fuss-innen">
<p>Text: nichtamtliche Konsolidierung von gesetze-im-internet.de; amtlich ist das Bundesgesetzblatt. Kein Rechtsrat.</p>
<p>{f'<a href="/mitmachen">Mitmachen</a> · <a href="{E(REPO)}" rel="noopener">Quelltext auf GitHub</a> · ' if RUECKKANAL else ''}<a href="/methode">Methode und Grenzen</a> · <a href="/llms.txt">Für Agenten</a> · <a href="/impressum">Impressum</a></p>
{fuss}</div></footer>
<script src="/statisch/app.js" defer></script>
</body>
</html>
'''


def pfad_html(teile):
    """[(href|None, text)] -> Brotkrumen in Pfadform"""
    out = []
    for i, (h, t) in enumerate(teile):
        if i:
            out.append('<span class="trenner">/</span>')
        out.append(f'<a href="{h}">{E(t)}</a>' if h else f'<span>{E(t)}</span>')
    return f'<nav class="pfad" aria-label="Pfad">{"".join(out)}</nav>'


# ============================================================ Daten laden
print('lade', DATEN, file=sys.stderr)
gesetze = {}  # id -> json
for ebene in sorted(os.listdir(DATEN)):
    d = os.path.join(DATEN, ebene)
    if not os.path.isdir(d):
        continue
    for fn in sorted(os.listdir(d)):
        if fn.endswith('.json'):
            raw = open(os.path.join(d, fn), 'rb').read()
            L = json.loads(raw)
            L['_hash'] = hashlib.sha1(raw).hexdigest()
            L['_ebene'] = ebene
            gesetze[L['id']] = L
print('geladen', len(gesetze), round(time.time() - T0, 1), 's', file=sys.stderr)

normen = {}  # id -> (gesetz_id, norm)
for gid, L in gesetze.items():
    for i, n in enumerate(L['normen']):
        n['_i'] = i
        normen[n['id']] = (gid, n)

befunde, zurueckgezogen, bef_quelle, aussortiert = [], [], {}, {}
for ordner in BEFUNDE_ORDNER:  # je Code gewinnt die erste Quelle (Wurzel vor Fixtures)
    if not os.path.isdir(ordner):
        continue
    for fn in sorted(os.listdir(ordner)):
        m = re.fullmatch(r'([A-Z]\d{2}|zurueckgezogen)(-gefiltert)?\.jsonl', fn)
        if not m:
            continue
        code = m.group(1)
        if m.group(2):  # aussortierte Kandidaten: nur zählen
            if ordner == BEFUNDE_ORDNER[0] or code not in bef_quelle:
                aussortiert[code] = collections.Counter(json.loads(z).get('filter') or 'sonstiges' for z in open(os.path.join(ordner, fn), encoding='utf-8') if z.strip())
            continue
        if code in bef_quelle:
            continue
        bef_quelle[code] = ordner
        for line in open(os.path.join(ordner, fn), encoding='utf-8'):
            if line.strip():
                (zurueckgezogen if code == 'zurueckgezogen' else befunde).append(json.loads(line))
for b in befunde:
    b['absatz'] = b.get('absatz') or ''
print('Befunde', len(befunde), {c: os.path.relpath(o, WURZEL) for c, o in sorted(bef_quelle.items())}, file=sys.stderr)
befund_by_id = {b['id']: b for b in befunde}
FILTERGRUND = {  # Filtergründe aus rechtslint/befunde.py, für Leser benannt
    'erledigtes-gesetz': 'Gesetz verweist überwiegend auf erloschenes Recht', 'berlin-klausel': 'Berlin-Klausel',
    'fassung': 'Verweis nennt eine bestimmte Fassung', 'eingangsformel': 'steht in der Eingangsformel',
    'uebergangsvorschrift': 'steht in einer Übergangsvorschrift', 'abgeloeste-jahresfassung': 'abgelöste Jahresfassung',
    'tarifvertrag': 'Tarifvertrag', 'zitat': 'Zitat', 'aenderung': 'Änderungsvorschrift',
    'gewollt-historisch-gelesen': 'gelesen: meint bewusst altes Recht', 'nur-schreibweise': 'weicht nur in der Schreibweise ab',
    'neufassung-gleichen-namens': 'Neufassung gleichen Namens', 'partizipialattribut': 'Partizipialattribut',
}


def aussortiert_text(c):
    z = aussortiert.get(c)
    if not z:
        return ''
    teile = ', '.join(f'{zahl(n)} {FILTERGRUND.get(g, g)}' for g, n in z.most_common())
    return f' · {zahl(sum(z.values()))} weitere Treffer aussortiert ({teile})'

befunde_ort = collections.defaultdict(list)  # an der Norm nur, was nicht verworfen ist
for b in befunde:
    if b['stufe'] != 'verworfen':
        befunde_ort[b['ort']].append(b)

patches = []  # Beiträge (Kommentar, Änderung, Streichung), Format in site/README.md
if os.path.isdir(BEITRAEGE):
    for fn in sorted(os.listdir(BEITRAEGE)):
        if fn.endswith('.json'):
            p = json.load(open(os.path.join(BEITRAEGE, fn), encoding='utf-8'))
            p['ort'], _, p['schluessel'] = p['stelle'].rpartition('/') if re.search(r'/(abs|t)\d[\w-]*$', p['stelle']) else (p['stelle'], '', '')
            p['absatz'] = p['schluessel'][3:] if p['schluessel'].startswith('abs') else ''
            patches.append(p)
patch_by_befund = {}
for p in patches:
    for bid in p.get('befunde', []):
        patch_by_befund[bid] = p
beitraege_ort = collections.defaultdict(list)
for p in patches:
    beitraege_ort[p['ort']].append(p)
for p in patches:  # Befunde gleichen Codes an derselben Norm
    for b in befunde_ort.get(p['ort'], []):
        if b['code'] in p.get('codes', []):
            patch_by_befund.setdefault(b['id'], p)

# Lukas Kawerau, lean4germanlaw: Abdeckung je Norm und Auffälligkeiten (nicht mit --ohne-nachbar)
K = None if args.ohne_nachbar else kawerau.lade(NACHBAR, {L['gii']: gid for gid, L in gesetze.items() if L.get('gii')})
LEAN = K['normen'] if K else {}
LK_ORT = collections.defaultdict(list)
for lk in (K['befunde'] if K else []):
    for nid in lk['normen']:
        LK_ORT[nid].append(lk)
lean_zahlen = {'normen': 0, 'aussagen': 0, 'modelliert': 0, 'vollstaendig': 0}
if K:
    lean_zahlen['normen'] = sum(1 for nid, v in LEAN.items() if v['stand'] != 'ohne' and nid in normen)
    lean_zahlen['aussagen'] = sum(len(v['aussagen']) for v in LEAN.values())
    lean_zahlen['modelliert'] = sum(1 for v in LEAN.values() for a in v['aussagen'] if a['status'] == 'modeled')
    lean_zahlen['vollstaendig'] = sum(1 for v in LEAN.values() if v['stand'] == 'vollstaendig')
print('Nachbar', 'aus' if not K else f'{len(LEAN)} Normen, {len(K["befunde"])} Auffälligkeiten, Commit {K["commit"][:7]}', file=sys.stderr)

from stellen import verweis_absaetze, absatz_schluessel, nummern_schluessel, stellen_von, stelle_fuer_absatz, MARKE_L  # noqa: E402


# Rückverweise: Ziel-Norm -> [Quell-Norm]; je Stelle: (Ziel, Zielstelle) -> [(Quelle, Quellstelle)]
zitiert = collections.defaultdict(set)
ein_stelle = collections.defaultdict(list)
verweise_gesamt = 0
stellen_gesamt = collections.Counter()
woerter_gesamt = collections.Counter()
for gid, L in gesetze.items():
    w = 0
    for n in L['normen']:
        st = stellen_von(n)
        stellen_gesamt['absatz'] += len(st)
        for ai, a in enumerate(n['absaetze']):
            w += len(a['text'].split())
            stellen_gesamt['nummer'] += len(nummern_schluessel(st[ai], a['text']))
        zuo = None
        for vi, v in enumerate(n.get('verweise', [])):
            verweise_gesamt += 1
            z = v.get('ziel')
            if z and z in normen and z != n['id']:
                zitiert[z].add(n['id'])
                if zuo is None:
                    zuo = verweis_absaetze(n)
                ai = zuo.get(vi)
                ein_stelle[z].append((n['id'], st[ai] if ai is not None else None, stelle_fuer_absatz(normen[z][1], v.get('ziel_absatz')) if v.get('ziel_absatz') else None))
    L['_woerter'] = w
    woerter_gesamt[L['_ebene']] += w
print('indiziert', round(time.time() - T0, 1), 's', file=sys.stderr)


def gesetz_von(nid):
    return nid.rsplit('/', 1)[0]


def norm_label(nid, mit_gesetz=True):
    if nid not in normen:
        if nid.startswith('eu/'):
            return 'EU ' + nid[3:]
        return nid.rsplit('/', 1)[-1]
    gid, n = normen[nid]
    return (gesetze[gid]['abk'] + ' ' if mit_gesetz else '') + n['bez']


# ============================================================ Norm-Text rendern
DATUM = re.compile(r'\b\d{1,2}\.\s*(?:Januar|Februar|März|April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)\s+\d{4}\b')


def spannen_fuer(n, ai, ab, bef_zu_verweis, zuordnung):
    """Liste (von, bis, art, daten) für einen Absatz."""
    sp = []
    for vi, v in enumerate(n.get('verweise', [])):
        if zuordnung.get(vi) == ai:
            sp.append((v['von'], v['bis'], 'v', (v, bef_zu_verweis.get(vi))))
    return sp


def text_befund_spannen(n, ai, ab, befs):
    sp = []
    t = ab['text']
    for b in befs:
        if b.get('_verweis') or not b['code'].startswith(INLINE):
            continue
        if b.get('absatz') not in ('', None, ab['nr']):
            continue
        kern = b.get('zitat', '').strip('…').strip()
        if not kern:
            continue
        kern = kern.replace('»', '').replace('«', '')
        pos = t.replace('\n', ' ').find(kern)
        if pos < 0:
            continue
        a, e = pos, pos + len(kern)
        if b['code'] == 'T01':
            m = DATUM.search(t, a, e)
            if m:
                a, e = m.start(), m.end()
        sp.append((a, e, 'b', b))
        b['_platziert'] = True
    return sp


MARKE = re.compile(r'^\((\d+[a-z]?)\)\s*')


def absatz_html(n, ai, ab, spans, marken=()):
    key = stellen_von(n)[ai]
    nkeys = nummern_schluessel(key, ab['text'])
    t = ab['text']
    nr = ab.get('nr') or ''
    m = MARKE.match(t)
    if m:  # Absatzmarke steht im Text (Strang A): in die Randspalte ziehen
        nr = nr or m.group(1)
        k = m.end()
        t = t[k:]
        spans = [(a - k, b - k, art, d) for a, b, art, d in spans if a >= k]
    spans = sorted(spans, key=lambda s: (s[0], -s[1]))
    out, pos = [], 0
    for von, bis, art, d in spans:
        if von < pos or bis > len(t) or von >= bis:
            continue
        out.append(('t', t[pos:von]))
        out.append((art, t[von:bis], d))
        pos = bis
    out.append(('t', t[pos:]))
    # Zeilen: Listenpunkte (Zeile beginnt mit "1." / "a)" / "aa)") und Tabellenzeilen
    buf = []
    for item in out:
        if item[0] == 't':
            buf.append(E(item[1]))
        elif item[0] == 'v':
            v, b = item[2]
            seg = E(item[1])
            z = v.get('ziel')
            erg = v.get('ergebnis')
            if z and z == n['id'] and erg == 'ok':
                za = v.get('ziel_absatz')
                zk = stelle_fuer_absatz(n, za) if za else None
                s = f'<a class="v" href="#{E(zk)}">{seg}</a>' if zk else seg
            elif z and z in normen and erg in ('ok', 'weggefallen', 'unpruefbar', 'zukuenftig'):
                kue = normen[z][1].get('status') == 'zukuenftig'
                cls = 'v tot' if erg == 'weggefallen' else ('v kuenftig' if kue else 'v')
                tit = norm_label(z) + (' (weggefallen)' if erg == 'weggefallen' else (' (tritt künftig in Kraft)' if kue else '')) + (' – ' + normen[z][1].get('titel', '') if normen[z][1].get('titel') else '')
                s = f'<a class="{cls}" href="/{E(z)}" title="{E(tit)}">{seg}</a>'
            elif z and z.startswith('eu/'):
                s = f'<a class="v" href="https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:{E(z[3:])}" rel="noopener" title="EUR-Lex {E(z[3:])}">{seg}</a>'
            elif erg == 'fehlt':
                s = f'<span class="tot" title="{E((z or "") + " – im Zielgesetz nicht vorhanden")}">{seg}</span>'
            else:
                s = seg
            if b:
                s += f'<a class="code" href="{E(burl(b))}" title="{E(CODES.get(b["code"], ("",))[0])}">{E(b["code"])}</a>'
            buf.append(s)
        else:
            b = item[2]
            buf.append(f'<mark>{E(item[1])}</mark><a class="code" href="{E(burl(b))}" title="{E(CODES.get(b["code"], ("",))[0])}">{E(b["code"])}</a>')
    s = ''.join(buf)
    zeilen = s.split('\n')
    teile = [zeilen[0]]
    for zi, z in enumerate(zeilen[1:], 1):
        tief = (len(z) - len(z.lstrip(' '))) // 2
        z = z.strip()
        if not z:
            continue
        if z.startswith('|') or ' | ' in z:
            zellen = [c.strip() for c in z.strip('|').split('|')]
            if any(zellen):
                teile.append('<span class="tz">' + ''.join(f'<span>{c}</span>' for c in zellen) + '</span>')
        else:
            idh = f' id="{nkeys[zi]}"' if zi in nkeys else ''
            teile.append(f'<span class="z t{min(max(tief, 1), 3)}"{idh}>{z}</span>')
    nrh = f'<span class="nr"><a href="#{key}" aria-label="Absatz {E(nr)}">({E(nr)})</a></span>' if nr else ''
    weg = ' weg' if ab.get('weggefallen') else ''
    mh = ''.join(f'<a class="stelle-marke m-{k}" href="{E(h)}" title="{E(ti)}">{E(tx)}</a>' for k, h, ti, tx in marken)
    leiste = (f'<span class="stelle"><a class="stelle-adr mono" href="#{key}" title="Adresse dieser Stelle">{E(n["id"])}/{key}</a>'
              f'<button class="stelle-kopie" type="button" data-stelle="{E(n["id"])}/{key}" aria-label="Adresse {E(n["id"])}/{key} kopieren">kopieren</button>{mh}</span>')
    return f'<p class="abs{weg}" id="{key}">{nrh}{"".join(teile)}{leiste}</p>'


def norm_md_text(n, ab, von_id, zuordnung):
    t = ab['text']
    vs = [v for vi, v in enumerate(n.get('verweise', [])) if zuordnung.get(vi) == ab['_ai']]
    vs.sort(key=lambda v: v['von'])
    out, pos = [], 0
    for v in vs:
        if v['von'] < pos:
            continue
        z = v.get('ziel')
        out.append(t[pos:v['von']])
        seg = t[v['von']:v['bis']]
        if z and z in normen and z != von_id and v.get('ergebnis') in ('ok', 'weggefallen', 'unpruefbar', 'zukuenftig'):
            seg = f'[{seg}]({relpfad(von_id, z)})'
        out.append(seg)
        pos = v['bis']
    out.append(t[pos:])
    s = ''.join(out)
    s = re.sub(r'\n(\s*)', lambda m: '\n' + m.group(1), s)
    pre = f'({ab["nr"]}) ' if ab.get('nr') and not MARKE.match(t) else ''
    return pre + s.replace('\n', '  \n')


# ============================================================ Gesetzseite und Normseiten
def gliederung_pfad(L, gid_):
    """Kette der Gliederungseinheiten bis gid_"""
    if not gid_:
        return []
    by = {g['id']: g for g in L.get('gliederung', [])}
    kette = []
    for g in L.get('gliederung', []):
        if gid_.startswith(g['id']) and g['id'] in by:
            kette.append(g)
    return kette


def baue_gesetz(gid):
    L = gesetze[gid]
    ebene = L['_ebene']
    slug = gid.split('/', 1)[1]
    gl = L.get('gliederung', [])
    nn = L['normen']
    bef_gesetz = [b for n in nn for b in befunde_ort.get(n['id'], [])]
    codes = collections.Counter(b['code'] for b in bef_gesetz)
    raus = sum(len(n.get('verweise', [])) for n in nn)
    rein = sum(len(zitiert.get(n['id'], ())) for n in nn)
    geltend = sum(1 for n in nn if n.get('status') not in ('weggefallen', 'zukuenftig'))
    kuenftig = sum(1 for n in nn if n.get('status') == 'zukuenftig')
    jahr = (L.get('ausfertigung') or '')[:4]

    # --- Normseiten
    for i, n in enumerate(nn):
        nid = n['id']
        befs = [dict(b) for b in befunde_ort.get(nid, [])]
        # Befunde an Verweise binden (gleiches Ziel und Absatz, der Reihe nach)
        bef_zu_verweis = {}
        rest = {id(b): anz(b) for b in befs}
        for vi, v in enumerate(n.get('verweise', [])):
            for b in befs:
                if rest[id(b)] > 0 and b.get('ziel') and b['ziel'] == v.get('ziel') and (b.get('absatz') or '') == (v.get('absatz') or ''):
                    bef_zu_verweis[vi] = b
                    b['_verweis'] = True
                    rest[id(b)] -= 1
                    break
        text = []
        if n.get('status') == 'weggefallen' and not ''.join(a['text'] for a in n['absaetze']).strip('()weggefalen -'):
            text.append('<p class="weggefallen-hinweis">(weggefallen)</p>')
        if n.get('status') == 'zukuenftig':
            ab_d = kuenftig_ab(n)
            text.append(f'<p class="kuenftig-hinweis">Tritt künftig in Kraft{" am " + E(ab_d) if ab_d else ""}. Der Wortlaut steht noch nicht in der Konsolidierung.</p>')
        zuordnung = verweis_absaetze(n)
        st_keys = stellen_von(n)
        for b in befs:
            b['_stelle'] = stelle_fuer_absatz(n, b.get('absatz'))
        lean = LEAN.get(nid)
        lks = LK_ORT.get(nid, [])
        beis = beitraege_ort.get(nid, [])
        for a in (lean or {}).get('aussagen', []):
            a['_stelle'] = stelle_fuer_absatz(n, a['absatz']) if a['absatz'] else None
        for ai, ab in enumerate(n['absaetze']):
            key = st_keys[ai]
            mk = []
            nb = sum(1 for b in befs if b['_stelle'] == key and b['code'] not in MESSGROESSE)
            if nb:
                mk.append(('b', '#befunde', 'Befunde an dieser Stelle', f'{nb} Befund{"e" if nb > 1 else ""}'))
            nl = sum(1 for a in (lean or {}).get('aussagen', []) if a['_stelle'] == key)
            if nl:
                mk.append(('lean', '#lean', 'Aussagen dieser Stelle in Lean (Lukas Kawerau, lean4germanlaw)', f'Lean · {nl}'))
            for p in beis:
                if p['schluessel'] == key:
                    mk.append(('beitrag', f'/beitraege/{p["id"]}', p['titel'], f'{ART_NAME.get(p.get("art"), "Beitrag")} {p["id"]}'))
            sp = spannen_fuer(n, ai, ab, bef_zu_verweis, zuordnung) + text_befund_spannen(n, ai, ab, befs)
            text.append(absatz_html(n, ai, ab, sp, mk))
        # Randspalte
        rand = []
        mess = [b for b in befs if b['code'] in MESSGROESSE]
        befs_f = [b for b in befs if b['code'] not in MESSGROESSE]
        if befs_f:
            karten = []
            for b in befs_f:
                kurz = CODES.get(b['code'], (b['code'],))[0]
                karten.append(f'<a class="befundkarte" href="{E(burl(b))}"><span class="kopfzeile"><span><span class="code k-{b["code"][0]}">{E(b["code"])}</span> <span class="mono leise" style="font-size:12px">{E(b["id"].split("-")[1])}</span></span><span class="stufe stufe-{E(b["stufe"])}">{STUFE_NAME.get(b["stufe"], b["stufe"])}</span></span><p>{E(kurz)}{(" → " + E(norm_label(b["ziel"]))) if b.get("ziel") else ""}{f' <span class="mono leise">· {E(b["_stelle"])}</span>' if b.get("_stelle") else ""}</p></a>')
            rand.append(f'<section id="befunde"><h2>Befunde</h2>{"".join(karten)}</section>')
        if lks:
            rand.append('<section id="kawerau"><h2>Auffälligkeit · Law as Code</h2>' + ''.join(
                f'<a class="befundkarte lk" href="/lean/{lk["id"]}"><span class="kopfzeile"><span><span class="code k-L">{lk["id"]}</span></span><span class="leise" style="font-size:12px">Kawerau</span></span><p>{E(lk["titel"])}</p></a>' for lk in lks)
                + f'<p class="herkunft">{HERKUNFT_K}</p></section>')
        if beis:
            rand.append('<section id="beitraege"><h2>Beiträge</h2><ul>' + ''.join(
                f'<li><a href="/beitraege/{E(p["id"])}">{E(p["titel"])}</a> <span class="leise">{ART_NAME.get(p.get("art"), "")} · {E(p["schluessel"] or "ganze Norm")}</span></li>' for p in beis) + '</ul></section>')
        if lean:
            aus = lean['aussagen']
            stc = collections.Counter(a['status'] for a in aus)
            li = ''.join(f'<li><a href="{E(a["url"])}" rel="noopener" title="{E(a["regel"])}"><span class="mono">{E(a["stelle"] or "Norm")}</span></a> {E(a["auszug"][:110])}{"…" if len(a["auszug"]) > 110 else ""}'
                         f'{lean_status_html(a)}</li>' for a in aus[:25])
            mehr = f'<p class="leise">und {len(aus) - 25} weitere Aussagen</p>' if len(aus) > 25 else ''
            paket = ' · '.join(f'<a href="{E(pk["url"])}" rel="noopener" class="mono">{E(pk["modul"].rsplit(".", 1)[-1])}</a>' for pk in lean['pakete'][:4])
            zahlen = (f'{len(aus)} Aussagen, ' + ', '.join(f'{k} {LEAN_STATUS.get(s_, s_)}' for s_, k in stc.items())) if aus else (f'{lean.get("regeln")} Regeln' if lean.get('regeln') else '')
            rand.append(f'<section id="lean"><h2>Law as Code · Lean</h2><p style="margin:0 0 6px"><span class="lean-stand ls-{lean["stand"]}">{E(lean["stand_text"])}</span></p>'
                        f'{f"<p class=leise style=margin:0>{E(zahlen)}</p>" if zahlen else ""}{f"<ul>{li}</ul>" if li else ""}{mehr}'
                        f'{f"<p class=leise style=margin:6px 0 0>Lean-Quelle: {paket}</p>" if paket else ""}<p class="herkunft">{HERKUNFT_K}</p></section>')
        if mess:
            mz = collections.Counter(b['code'] for b in mess)
            rand.append('<section><h2>Messgrößen</h2><ul>' + ''.join(f'<li><a href="{curl(c)}">{c}</a> {E(CODES[c][0])} · {k}</li>' for c, k in sorted(mz.items())) + '</ul></section>')
        ziele = collections.OrderedDict()
        for v in n.get('verweise', []):
            z = v.get('ziel')
            if z and z in normen and z != nid:
                ziele.setdefault(z, v.get('ergebnis'))
        if ziele:
            grp = collections.OrderedDict()
            for z, erg in ziele.items():
                grp.setdefault(gesetz_von(z), []).append((z, erg))
            li = []
            for g, zs in grp.items():
                li.append(f'<li class="gruppe">{E(gesetze[g]["abk"])}</li>')
                for z, erg in zs:
                    zn = normen[z][1]
                    cls = ' class="tot-text"' if erg == 'weggefallen' else ''
                    li.append(f'<li><a href="/{E(z)}"{cls}>{E(zn["bez"])}</a> <span class="ziel-titel">{E(zn.get("titel") or "")}</span></li>')
            rand.append(f'<section><h2>Verweist auf · {len(ziele)}</h2><ul>{"".join(li)}</ul></section>')
        ein_nid = collections.defaultdict(list)
        for e in ein_stelle.get(nid, ()):
            ein_nid[e[0]].append(e)
        zz = sorted(zitiert.get(nid, ()), key=lambda x: (gesetz_von(x) != gid, gesetze[gesetz_von(x)]['abk'], normen[x][1]['_i']))
        if zz:
            grp = collections.OrderedDict()
            for z in zz:
                grp.setdefault(gesetz_von(z), []).append(z)
            li = []
            gezeigt = 0
            for g, zs in grp.items():
                if gezeigt >= 120:
                    break
                li.append(f'<li class="gruppe">{E(gesetze[g]["abk"])}{" · " + str(len(zs)) if len(zs) > 3 else ""}</li>')
                for z in zs[:40]:
                    zs_ = sorted({e[2] for e in ein_nid.get(z, ()) if e[2]})
                    li.append(f'<li><a href="/{E(z)}">{E(normen[z][1]["bez"])}</a>{"".join(f" <a class=ziel-stelle href=#{k}>→ {k}</a>" for k in zs_)} <span class="ziel-titel">{E(normen[z][1].get("titel") or "")}</span></li>')
                    gezeigt += 1
                if len(zs) > 40:
                    li.append(f'<li class="leise">und {len(zs) - 40} weitere</li>')
            rand.append(f'<section><h2>Wird zitiert von · {len(zz)}</h2><ul>{"".join(li)}</ul>'
                        f'{"<p class=leise>Gekürzt; vollständig im Markdown.</p>" if len(zz) > gezeigt else ""}</section>')
        kette = gliederung_pfad(L, n.get('gliederung'))
        gpfad = ' › '.join(f'<a href="/{E(gid)}#{E(g["id"])}">{E(g["bez"])}{(" " + E(g["titel"])) if g.get("titel") else ""}</a>' for g in kette)
        vor = nn[i - 1] if i > 0 else None
        nach = nn[i + 1] if i + 1 < len(nn) else None
        blaettern = '<nav class="blaettern" aria-label="Nachbarnormen">' + \
            (f'<a href="/{E(vor["id"])}" rel="prev"><span class="bez">← {E(vor["bez"])}</span>{E(vor.get("titel") or "")}</a>' if vor else '<span></span>') + \
            (f'<a href="/{E(nach["id"])}" rel="next" style="text-align:end"><span class="bez">{E(nach["bez"])} →</span>{E(nach.get("titel") or "")}</a>' if nach else '<span></span>') + '</nav>'
        amtlich = n.get('quelle') or quell_url(L, n)
        loc = nid.rsplit('/', 1)[1]
        inhalt = f'''{pfad_html([("/", "de"), ("/" + ebene, ebene), ("/" + gid, slug), (None, loc)])}
<div class="norm-raster">
<article>
<header class="norm-kopf">
{f'<p class="gliederungspfad">{gpfad}</p>' if gpfad else ''}
<h1><span class="bez">{E(n["bez"])}</span>{E(n.get("titel") or "")}</h1>
<p class="leise" style="margin:0;font-size:14px"><a href="/{E(gid)}">{E(L["abk"])}</a> · {E(L["titel"])}</p>
</header>
<div class="norm-aktionen">
<a class="knopf" href="/{E(nid)}.md" type="text/markdown">{ICON_MD}Als Markdown</a>
<a class="knopf" href="{E(amtlich)}" rel="noopener">{ICON_EXT}Quelle</a>
{f'<a class="knopf" href="/mitmachen?stelle={E(nid)}" data-melden="norm">Fehler melden oder Änderung vorschlagen</a>' if RUECKKANAL else ''}
</div>
<div class="gesetzestext">{"".join(text)}</div>
{f'<details class="fussnote"><summary>Fußnote</summary><pre>{E(n["fussnote"])}</pre></details>' if n.get("fussnote") else ''}
{blaettern}
</article>
<aside class="rand" aria-label="Verweise und Befunde">{"".join(rand) or '<section><h2>Verweise</h2><p class="leise">Diese Vorschrift verweist auf keine andere und wird nicht zitiert.</p></section>'}
<section><h2>Stand</h2><p class="leise" style="margin:0;font-size:13px">{E(L.get("stand") or "")}{" · Abruf " + E(fmt_datum(L.get("abruf", ""))) if L.get("abruf") else ""}</p></section>
</aside>
</div>'''
        schreibe(nid + '.html', seite(f'{n["bez"]} {L["abk"]} {n.get("titel") or ""}'.strip(), inhalt, url='/' + nid, md='/' + nid + '.md',
                                      beschreibung=zeile(f'{n["bez"]} {L["abk"]}{" " + n["titel"] if n.get("titel") else ""}: ' + ' '.join(a['text'] for a in n['absaetze']))
                                      if not norm_leer(n) and any(a['text'].strip() for a in n['absaetze']) else f'{L["abk"]} {n["bez"]} {n.get("titel") or ""} – Text, Verweise und Befunde',
                                      aktiv=ebene, index=not norm_leer(n),
                                      ld=[{'@context': 'https://schema.org', '@type': 'Legislation', 'name': f'{n["bez"]} {L["abk"]} {n.get("titel") or ""}'.strip(),
                                           'legislationIdentifier': f'{L["abk"]} {n["bez"]}', 'legislationJurisdiction': 'DE' if ebene == 'bund' else 'DE-' + ebene.upper(),
                                           'inLanguage': 'de', 'url': f'{BASIS}/{nid}', **({'sameAs': amtlich} if str(amtlich or '').startswith('http') else {}),
                                           'isPartOf': {'@type': 'Legislation', 'name': L['titel'], 'alternateName': L['abk'], 'url': f'{BASIS}/{gid}'}},
                                          krumen_ld([(EBENEN.get(ebene, ebene), '/' + ebene), (L['abk'], '/' + gid), (n['bez'], '/' + nid)])]))
        # Markdown
        if not kopiere_md(nid):
            md = [f'---\nkennung: {nid}\ntitel: "{n["bez"]} {(n.get("titel") or "").replace(chr(34), chr(39))}"\ngesetz: "{L["abk"]} – {L["titel"].replace(chr(34), chr(39))}"\n'
                  f'status: {n.get("status", "geltend")}\nstand: "{(L.get("stand") or "").replace(chr(34), chr(39))}"\nquelle: {amtlich}\nhtml: /{nid}\n---\n',
                  f'# {n["bez"]} {n.get("titel") or ""}\n']
            for ai, ab in enumerate(n['absaetze']):
                ab['_ai'] = ai
                md.append(norm_md_text(n, ab, nid, zuordnung) + '\n')
            if ziele:
                md.append('## Verweist auf\n')
                md += [f'- [{norm_label(z)}]({relpfad(nid, z)}){" (weggefallen)" if e == "weggefallen" else ""}' for z, e in ziele.items()]
                md.append('')
            if zz:
                md.append('## Wird zitiert von\n')
                md += [f'- [{norm_label(z)}]({relpfad(nid, z)})' for z in zz]
                md.append('')
            if befs:
                md.append('## Befunde\n')
                for b in befs:
                    md.append(f'- [{b["id"]}]({relpfad(nid, burl(b)[1:])}) {b["code"]} {CODES.get(b["code"], ("",))[0]} · Stufe: {b["stufe"]}'
                              + (f' · Stelle: {b["_stelle"]}' if b.get('_stelle') else '')
                              + (f' · Ziel: {b["ziel"]}' if b.get("ziel") else '') + f'\n  > {b.get("zitat", "")}')
                md.append('')
            if lks:
                md.append('## Auffälligkeit (Lukas Kawerau, lean4germanlaw)\n')
                md += [f'- [{lk["id"]}]({relpfad(nid, "lean/" + lk["id"])}) {lk["titel"]}' for lk in lks]
                md.append('')
            if lean:
                md.append(f'## Law as Code (Lukas Kawerau, lean4germanlaw, {K["repo"]})\n\nStand: {lean["stand_text"]}\n')
                md += [f'- {a["stelle"] or "Norm"}: {a["auszug"]} ({LEAN_STATUS.get(a["status"], a["status"])}) – [Lean]({a["url"]})' for a in lean['aussagen']]
                md.append('')
            if beis:
                md.append('## Beiträge\n')
                md += [f'- [{p["id"]}]({relpfad(nid, "beitraege/" + p["id"])}) {ART_NAME.get(p.get("art"), "")}: {p["titel"]}' for p in beis]
                md.append('')
            md.append('## Stellen\n')
            md += [f'- `{nid}/{k}`' for k in st_keys]
            schreibe(nid + '.md', '\n'.join(md) + '\n')
        # Lese-API: Norm mit Stellen, Verweisen je Stelle, Befunden, Lean-Stand, Beiträgen
        st_ein = collections.defaultdict(list)
        norm_ein = []
        for q, qs, zst in ein_stelle.get(nid, ()):
            (st_ein[zst] if zst else norm_ein).append({'von': q, 'von_stelle': qs})
        api_st = []
        for ai, ab in enumerate(n['absaetze']):
            key = st_keys[ai]
            api_st.append({
                'schluessel': key, 'adresse': f'{nid}/{key}', 'url': f'/{nid}#{key}', 'nr': ab.get('nr'), 'text': ab['text'],
                'nummern': list(nummern_schluessel(key, ab['text']).values()),
                'verweise_aus': [{'roh': v.get('roh'), 'ziel': v.get('ziel'), 'ziel_stelle': stelle_fuer_absatz(normen[v['ziel']][1], v.get('ziel_absatz')) if v.get('ziel') in normen and v.get('ziel_absatz') else None,
                                  'art': v.get('art'), 'ergebnis': v.get('ergebnis')} for vi, v in enumerate(n.get('verweise', [])) if zuordnung.get(vi) == ai],
                'verweise_ein': st_ein.get(key, []),
                'befunde': [b['id'] for b in befs if b['_stelle'] == key],
                'lean': [a['id'] for a in (lean or {}).get('aussagen', []) if a['_stelle'] == key],
                'beitraege': [p['id'] for p in beis if p['schluessel'] == key]})
        api = {'id': nid, 'gesetz': gid, 'bez': n['bez'], 'titel': n.get('titel'), 'status': n.get('status', 'geltend'), 'url': '/' + nid, 'md': '/' + nid + '.md',
               'quelle': amtlich, 'stellen': api_st, 'verweise_ohne_absatz': [{'roh': v.get('roh'), 'ziel': v.get('ziel'), 'art': v.get('art'), 'ergebnis': v.get('ergebnis')}
                                                                             for vi, v in enumerate(n.get('verweise', [])) if zuordnung.get(vi) is None],
               'verweise_ein_norm': norm_ein,
               'befunde': [{k: b.get(k) for k in ('id', 'code', 'stufe', 'absatz', 'zitat', 'ziel', 'herkunft', 'zweitfund')} | {'stelle': b['_stelle'], 'pruefstufe': pruefstufe(b), 'url': burl(b)} for b in befs],
               'beitraege': [p['id'] for p in beis]}
        if lean:
            api['lean'] = {'quelle': {'name': K['name'], 'projekt': K['projekt'], 'repo': K['repo'], 'commit': K['commit']}, 'stand': lean['stand'], 'stand_text': lean['stand_text'],
                           'pakete': lean['pakete'], 'aussagen': [{k: v for k, v in a.items() if not k.startswith('_')} | {'stelle_schluessel': a['_stelle']} for a in lean['aussagen']],
                           **({'regeln': lean['regeln'], 'regeln_je_absatz': lean.get('absaetze')} if lean.get('regeln') else {})}
        if lks:
            api['kawerau_befunde'] = [{'id': lk['id'], 'titel': lk['titel'], 'url': '/lean/' + lk['id'], 'quelle': lk['url']} for lk in lks]
        schreibe(f'api/v1/{nid}.json', json.dumps(api, ensure_ascii=False, separators=(',', ':')))

    # --- Gesetzseite
    kinder = collections.defaultdict(list)  # gliederung-id -> normen
    for n in nn:
        kinder[n.get('gliederung')].append(n)
    bef_n = collections.Counter(b['ort'] for b in bef_gesetz)

    def norm_li(n):
        c = bef_n.get(n['id'])
        weg = ' weg' if n.get('status') == 'weggefallen' else (' kuenftig' if n.get('status') == 'zukuenftig' else '')
        return (f'<li><a class="n{weg}" href="/{E(n["id"])}"><span class="bez">{E(n["bez"])}</span><span>{E(n.get("titel") or "")}</span>'
                + (f'<span class="code">{c}</span>' if c else '') + '</a></li>')

    gross = len(nn) > 250
    teile = ['<ol class="toc">']
    teile += [norm_li(n) for n in kinder.get(None, [])]
    stapel = []
    for g in gl:
        eb = g.get('ebene') or 1
        while stapel and stapel[-1] >= eb:
            teile.append('</ol></details></li>')
            stapel.pop()
        offen = '' if (gross and eb >= 1) else ' open'
        if not gross and eb > 2:
            offen = ' open'
        teile.append(f'<li><details{offen} id="{E(g["id"])}"><summary><span class="gbez">{E(g["bez"])}</span><span>{E(g.get("titel") or "")}</span></summary><ol>')
        stapel.append(eb)
        teile += [norm_li(n) for n in kinder.get(g['id'], [])]
    while stapel:
        teile.append('</ol></details></li>')
        stapel.pop()
    teile.append('</ol>')
    bef_box = ''
    if bef_gesetz:
        zeilen = ''.join(f'<tr><td><a href="{E(burl(b))}" class="mono">{E(b["id"])}</a></td><td><a href="/{E(b["ort"])}">{E(normen[b["ort"]][1]["bez"]) if b["ort"] in normen else E(b["ort"])}</a></td>'
                         f'<td class="opt">{E(CODES.get(b["code"], ("",))[0])}</td><td><span class="stufe stufe-{E(b["stufe"])}">{STUFE_NAME.get(b["stufe"], b["stufe"])}</span></td></tr>'
                         for b in sorted(bef_gesetz, key=lambda b: (STUFEN.index(b['stufe']) if b['stufe'] in STUFEN else 9, b['id']))[:300])
        bef_box = f'<h2 id="befunde">Befunde · {len(bef_gesetz)}</h2><div class="tab-huelle"><table class="tabelle"><thead><tr><th>Befund</th><th>Ort</th><th class="opt">Art</th><th>Stufe</th></tr></thead><tbody>{zeilen}</tbody></table></div>'
    codes_h = ' '.join(f'<a class="code k-{c[0]}" href="#befunde">{c} {k}</a>' for c, k in sorted(codes.items()))
    inhalt = f'''{pfad_html([("/", "de"), ("/" + ebene, ebene), (None, slug)])}
<div class="gesetz-kopf">
<div>
<h1>{E(L["titel"])}</h1>
{f'<p class="untertitel">{E(L["langtitel"])}</p>' if L.get("langtitel") and L["langtitel"] != L["titel"] else ''}
<dl class="meta">
<dt>Abkürzung</dt><dd class="mono">{E(L["abk"])}</dd>
{f'<dt>Ausfertigung</dt><dd>{E(fmt_datum(L["ausfertigung"]))}</dd>' if L.get("ausfertigung") else ''}
{f'<dt>Neufassung</dt><dd>{E(L["neufassung"])}</dd>' if L.get("neufassung") else ''}
{f'<dt>Stand</dt><dd>{E(L["stand"])}</dd>' if L.get("stand") else ''}
<dt>Quelle</dt><dd><a href="{E(L["quelle"])}" rel="noopener">{E(L["quelle"])}</a>{" · Abruf " + E(fmt_datum(L.get("abruf", ""))) if L.get("abruf") else ""}</dd>
<dt>Umfang</dt><dd class="zahl">{zahl(geltend)} Normen geltend{f", {zahl(len(nn) - geltend - kuenftig)} weggefallen" if len(nn) - geltend - kuenftig else ""}{f", {zahl(kuenftig)} künftig" if kuenftig else ""} · {zahl(L["_woerter"])} Wörter</dd>
<dt>Verweise</dt><dd class="zahl">{zahl(raus)} ausgehend · {zahl(rein)} eingehend</dd>
{f'<dt>Befunde</dt><dd>{codes_h}</dd>' if codes else ''}
</dl>
</div>
<div class="norm-aktionen"><a class="knopf" href="/{E(gid)}.md">{ICON_MD}Als Markdown</a><a class="knopf" href="/{E(gid)}/index.json">JSON</a></div>
</div>
<h2>Gliederung</h2>
{"".join(teile)}
{bef_box}'''
    schreibe(gid + '/index.html', seite(f'{L["abk"]} – {L["titel"]}', inhalt, url='/' + gid, md='/' + gid + '.md',
                                         beschreibung=zeile(f'{L["titel"]} ({L["abk"]}): {zahl(len(L["normen"]))} Vorschriften im Wortlaut, jede Stelle mit Adresse, Verweise geprüft, Befunde mit Beleg.', 200), aktiv=ebene,
                                         ld=[{'@context': 'https://schema.org', '@type': 'Legislation', 'name': L['titel'], 'alternateName': L['abk'], 'legislationIdentifier': L['abk'],
                                              'legislationJurisdiction': 'DE' if ebene == 'bund' else 'DE-' + ebene.upper(), 'inLanguage': 'de', 'url': f'{BASIS}/{gid}'},
                                             krumen_ld([(EBENEN.get(ebene, ebene), '/' + ebene), (L['abk'], '/' + gid)])]))
    # Markdown und JSON des Gesetzes
    if not kopiere_md(gid):
        md = [f'---\nkennung: {gid}\nabk: "{L["abk"]}"\ntitel: "{L["titel"].replace(chr(34), chr(39))}"\nausfertigung: {L.get("ausfertigung") or ""}\n'
              f'stand: "{(L.get("stand") or "").replace(chr(34), chr(39))}"\nquelle: {L["quelle"]}\nhtml: /{gid}\n---\n', f'# {L["titel"]} ({L["abk"]})\n']
        if L.get('langtitel') and L['langtitel'] != L['titel']:
            md.append(L['langtitel'] + '\n')
        md.append(f'{geltend} Normen geltend, {L["_woerter"]} Wörter, {raus} Verweise ausgehend, {rein} eingehend, {len(bef_gesetz)} Befunde.\n')
        md.append('## Gliederung\n')
        for n in kinder.get(None, []):
            md.append(f'- [{n["bez"]} {n.get("titel") or ""}]({relpfad(gid, n["id"])})')
        for g in gl:
            eb = g.get('ebene') or 1
            md.append(f'\n{"#" * min(eb + 2, 6)} {g["bez"]} {g.get("titel") or ""}\n')
            for n in kinder.get(g['id'], []):
                md.append(f'- [{n["bez"]} {n.get("titel") or ""}]({relpfad(gid, n["id"])}){" (weggefallen)" if n.get("status") == "weggefallen" else (" (tritt künftig in Kraft)" if n.get("status") == "zukuenftig" else "")}')
        schreibe(gid + '.md', '\n'.join(md) + '\n')
    schreibe(f'api/v1/{gid}.json', json.dumps({
        'id': gid, 'abk': L['abk'], 'titel': L['titel'], 'langtitel': L.get('langtitel'), 'ausfertigung': L.get('ausfertigung'), 'stand': L.get('stand'), 'quelle': L['quelle'],
        'url': '/' + gid, 'gliederung': [{'id': g['id'], 'bez': g['bez'], 'titel': g.get('titel'), 'ebene': g.get('ebene')} for g in gl],
        'normen': [{'id': n['id'], 'bez': n['bez'], 'titel': n.get('titel'), 'status': n.get('status'), 'gliederung': n.get('gliederung'), 'api': f'/api/v1/{n["id"]}.json',
                    'stellen': stellen_von(n), 'befunde': len(befunde_ort.get(n['id'], [])), 'lean': (LEAN.get(n['id']) or {}).get('stand')} for n in nn]},
        ensure_ascii=False, separators=(',', ':')))
    schreibe(gid + '/index.json', json.dumps({'id': gid, 'abk': L['abk'], 'titel': L['titel'], 'ausfertigung': L.get('ausfertigung'), 'stand': L.get('stand'),
                                              'quelle': L['quelle'], 'normen': [{'id': n['id'], 'bez': n['bez'], 'titel': n.get('titel'), 'status': n.get('status'),
                                                                                  'md': '/' + n['id'] + '.md'} for n in nn]}, ensure_ascii=False))


def quell_url(L, n):
    b = n['bez']
    m = re.fullmatch(r'§\s*(\d+[a-z]*)', b)
    if m and L['quelle'].startswith('https://www.gesetze-im-internet.de/'):
        return f"{L['quelle']}__{m.group(1)}.html"
    m = re.fullmatch(r'Art\.?\s*(\d+[a-z]*)', b)
    if m and L['quelle'].startswith('https://www.gesetze-im-internet.de/'):
        return f"{L['quelle']}art_{m.group(1)}.html"
    return L['quelle']


def fmt_datum(s):
    s = (s or '').replace('-', '')
    if re.fullmatch(r'\d{8}', s):
        return f'{int(s[6:8])}.{int(s[4:6])}.{s[:4]}'
    return s


def kopiere_md(kennung):
    """Liefert Strang A fertige md/<kennung>.md, wird diese ausgeliefert."""
    p = os.path.join(MD_A, kennung + '.md')
    if os.path.isfile(p):  # über schreibe(), sonst hält das Aufräumen die Kopie für veraltet
        with open(p, encoding='utf-8') as f:
            schreibe(kennung + '.md', f.read())
        return True
    return False


# ============================================================ inkrementeller Lauf über Gesetze
os.makedirs(OUT, exist_ok=True)
manifest_p = os.path.join(OUT, '.bau.json')
manifest = {} if args.alles or not os.path.exists(manifest_p) else json.load(open(manifest_p))
if manifest.get('_version') != VERSION:
    manifest = {'_version': VERSION}
nur = set(x for x in args.nur.split(',') if x)


def eingabe_hash(gid):
    L = gesetze[gid]
    h = hashlib.sha1(L['_hash'].encode())
    for n in L['normen']:
        h.update(n['id'].encode())
        for z in sorted(zitiert.get(n['id'], ())):
            h.update(z.encode())
        for b in befunde_ort.get(n['id'], []):
            h.update(json.dumps(b, sort_keys=True).encode())
        for v in n.get('verweise', []):
            z = v.get('ziel')
            if z in normen:
                zn = normen[z][1]
                h.update((zn['bez'] + (zn.get('titel') or '') + str(zn.get('status'))).encode())
        for e in ein_stelle.get(n['id'], ()):
            h.update(repr(e).encode())
        if n['id'] in LEAN:
            h.update(json.dumps(LEAN[n['id']], sort_keys=True).encode())
        for lk in LK_ORT.get(n['id'], ()):
            h.update(lk['id'].encode() + lk['titel'].encode())
        for p in beitraege_ort.get(n['id'], ()):
            h.update(json.dumps(p, sort_keys=True).encode())
    if os.path.isdir(MD_A):
        h.update(str(os.path.getmtime(MD_A)).encode())
    h.update(f'{NAME}|{bool(K)}|{K["commit"] if K else ""}'.encode())
    return h.hexdigest()


gebaut = 0
unveraendert = set()
for gid in sorted(gesetze):
    if nur and gid.split('/', 1)[1] not in nur:
        continue
    hsh = eingabe_hash(gid)
    if manifest.get(gid) == hsh and os.path.exists(os.path.join(OUT, gid, 'index.html')):
        unveraendert.add(gid)
        continue
    baue_gesetz(gid)
    manifest[gid] = hsh
    gebaut += 1
    if gebaut % 500 == 0:
        print('  gebaut', gebaut, round(time.time() - T0, 1), 's', file=sys.stderr)
        json.dump(manifest, open(manifest_p, 'w'))
json.dump(manifest, open(manifest_p, 'w'))
print('Gesetze neu gebaut:', gebaut, round(time.time() - T0, 1), 's', file=sys.stderr)

# ============================================================ Übersichtsseiten (immer)
import difflib

ebenen_da = sorted({L['_ebene'] for L in gesetze.values()})
code_stufe = collections.defaultdict(collections.Counter)
for b in befunde:
    code_stufe[b['code']][b['stufe']] += 1
bef_gesetz_n = collections.Counter(gesetz_von(b['ort']) for b in befunde if b['stufe'] != 'verworfen')


def ebene_stats(eb):
    gs = [L for L in gesetze.values() if L['_ebene'] == eb]
    return {'gesetze': len(gs), 'normen': sum(len(L['normen']) for L in gs), 'woerter': woerter_gesamt[eb],
            'verweise': sum(len(n.get('verweise', [])) for L in gs for n in L['normen'])}


# ------------------------------------------------------------ Suche und Ebenen-Index
such = []
for gid, L in sorted(gesetze.items(), key=lambda x: x[1]['abk'].lower()):
    art = 'art' if any(n['bez'].startswith('Art') for n in L['normen'][:20]) and not any(n['bez'].startswith('§') for n in L['normen'][:20]) else 'par'
    such.append([gid, L['abk'], L['titel'], EBENEN.get(L['_ebene'], L['_ebene']), len(L['normen']), art])
schreibe('suche.json', json.dumps({'gesetze': such}, ensure_ascii=False, separators=(',', ':')))

for eb in ebenen_da:
    gs = sorted((L for L in gesetze.values() if L['_ebene'] == eb), key=lambda L: L['abk'].lower())
    st = ebene_stats(eb)
    liste = [{'id': L['id'], 'abk': L['abk'], 'titel': L['titel'], 'jahr': int(L['ausfertigung'][:4]) if (L.get('ausfertigung') or '')[:4].isdigit() else None,
              'normen': len(L['normen']), 'woerter': L['_woerter'], 'befunde': bef_gesetz_n.get(L['id'], 0), 'md': '/' + L['id'] + '.md'} for L in gs]
    schreibe(f'{eb}/index.json', json.dumps({'ebene': eb, 'name': EBENEN.get(eb, eb), **st, 'gesetze': liste}, ensure_ascii=False, separators=(',', ':')))
    karten = []
    for s in GROSSE:
        L = gesetze.get(f'{eb}/{s}')
        if L:
            b = bef_gesetz_n.get(L['id'], 0)
            karten.append(f'<a class="gkarte" href="/{E(L["id"])}"><b>{E(L["abk"])}</b><span>{E(L["titel"])}</span>'
                          f'<small>{zahl(len(L["normen"]))} Normen{f" · {b} Befunde" if b else ""}</small></a>')
    inhalt = f'''{pfad_html([("/", "de"), (None, eb)])}
<h1>{E(EBENEN.get(eb, eb))}</h1>
<p class="untertitel">{zahl(st["gesetze"])} Gesetze und Verordnungen · {zahl(st["normen"])} Normen · {mio(st["woerter"])} Wörter · {zahl(st["verweise"])} erkannte Verweise</p>
{f'<h2>Große Gesetzbücher</h2><div class="karten">{"".join(karten)}</div>' if karten else ''}
<h2>Alle Gesetze</h2>
<div class="werkzeugleiste">
<input class="feld" id="filter" type="search" placeholder="Abkürzung, Titel oder Jahr filtern" aria-label="Gesetze filtern" autocomplete="off">
<select class="feld" id="sortierung" aria-label="Sortierung"><option value="abk">Abkürzung</option><option value="jahr">Jahr</option><option value="befunde">Befunde</option><option value="umfang">Umfang</option></select>
<label class="haken"><input type="checkbox" id="nurbefunde"> nur mit Befunden</label>
<span class="leise zahl" id="zaehler" aria-live="polite"></span>
</div>
<div class="tab-huelle"><table class="tabelle" id="gesetze" data-quelle="/{eb}/index.json"><thead><tr><th>Abk.</th><th>Titel</th><th class="r opt">Jahr</th><th class="r opt">Normen</th><th class="r">Befunde</th></tr></thead><tbody></tbody></table></div>
<div class="mehr"><button class="knopf" id="mehr" type="button" hidden>Mehr zeigen</button></div>
<noscript><p>Die vollständige Liste steht ohne Skript unter <a href="/{eb}.md">/{eb}.md</a>.</p></noscript>'''
    schreibe(f'{eb}/index.html', seite(EBENEN.get(eb, eb), inhalt, url='/' + eb, md=f'/{eb}.md', aktiv=eb,
                                        beschreibung=f'Alle {st["gesetze"]} Gesetze und Verordnungen: {EBENEN.get(eb, eb)}'))
    md = [f'---\nkennung: {eb}\nname: {EBENEN.get(eb, eb)}\ngesetze: {st["gesetze"]}\nnormen: {st["normen"]}\nhtml: /{eb}\njson: /{eb}/index.json\n---\n',
          f'# {EBENEN.get(eb, eb)}\n', f'{st["gesetze"]} Gesetze und Verordnungen, {st["normen"]} Normen.\n']
    md += [f'- [{L["abk"]}]({L["id"].split("/", 1)[1]}.md) {L["titel"]}' for L in gs]
    schreibe(f'{eb}.md', '\n'.join(md) + '\n')

# Sachsen-Anhalt ohne Daten: Ebenen-Seite mit Sachstand
if 'st' not in ebenen_da:
    inhalt = f'''{pfad_html([("/", "de"), (None, "st")])}
<h1>Sachsen-Anhalt</h1>
<p class="untertitel">Das erste Land im Archiv. Die Texte kommen aus dem Landesrecht-Portal, sobald Quelle und Nutzungsrechte geklärt sind.</p>
<div class="prosa"><p>Das Landesrecht wird wie das Bundesrecht gelesen: jede Vorschrift unter <code>/st/&lt;gesetz&gt;/&lt;norm&gt;</code>, jeder Verweis ins Bundesrecht als Link nach <a href="/bund">/bund</a>, Befunde mit denselben Fehlercodes.</p></div>'''
    schreibe('st/index.html', seite('Sachsen-Anhalt', inhalt, url='/st', md='/st.md', aktiv='st', breit=False))
    schreibe('st.md', '# Sachsen-Anhalt\n\nNoch keine Texte geladen. Quelle und Nutzungsrechte werden geprüft.\n')

# ------------------------------------------------------------ Start
bund = ebene_stats('bund') if 'bund' in ebenen_da else {'gesetze': 0, 'normen': 0, 'woerter': 0, 'verweise': 0}
bund_pfade, st_pfad = [], ''
for l in KARTE['laender']:
    kz, d = l['kz'], l['d']
    if kz == 'st':
        x, y = l['mitte']
        st_pfad = f'<a class="land" href="/st" aria-label="Sachsen-Anhalt"><path d="{d}"/><text x="{x}" y="{y + 4}" text-anchor="middle">Sachsen-Anhalt</text></a>'
    else:
        bund_pfade.append(f'<path d="{d}"><title>{E(l["name"])} · Landesrecht folgt · Klick: Bundesrecht</title></path>')
karte = (f'<svg class="karte" viewBox="-6 -6 {KARTE["w"] + 12} {KARTE["h"] + 12}" role="group" aria-label="Deutschlandkarte">'
         f'<a class="bund" href="/bund" aria-label="Bund: alle Gesetze des Bundes">{"".join(bund_pfade)}<text class="bund-text" x="{KARTE["w"] * 0.36:.0f}" y="{KARTE["h"] * 0.53:.0f}" text-anchor="middle">Bund</text></a>'
         f'{st_pfad}</svg>')
n_bef = sum(1 for b in befunde if b['code'] not in MESSGROESSE and b['stufe'] != 'verworfen')
n_mess = len(befunde) - n_bef
n_ausl = sum(1 for b in befunde if b['code'].startswith('O'))
st_bef = collections.Counter(b['stufe'] for b in befunde if b['code'] not in MESSGROESSE)
weitere = ' · '.join(E(LAENDER[k]) for k in sorted(LAENDER, key=lambda k: LAENDER[k]) if k != 'st')
code_zeilen = ''.join(
    f'<tr><td><a class="code k-{c[0]}" href="{curl(c)}">{c}</a></td><td><a href="{curl(c)}">{E(CODES[c][0])}</a></td>'
    f'<td class="r">{zahl(code_stufe[c]["kandidat"]) if code_stufe[c]["kandidat"] else "–"}</td><td class="r">{zahl(code_stufe[c]["gelesen"]) if code_stufe[c]["gelesen"] else "–"}</td>'
    f'<td class="r">{zahl(code_stufe[c]["bestaetigt"]) if code_stufe[c]["bestaetigt"] else "–"}</td></tr>'
    for c in CODES if code_stufe.get(c) and c not in MESSGROESSE)
einstiege_html = '''<div class="einstiege">
<a class="einstieg" href="/beitraege"><span class="mono">/beitraege</span><h3>Beiträge</h3><p>Kommentare, Änderungen und Streichungen je Stelle, mit Wortvergleich und Änderungsbefehl.</p></a>
<a class="einstieg" href="/verflechtung"><span class="mono">/verflechtung</span><h3>Verflechtung</h3><p>Welche Normen am meisten zitiert werden und wo das Recht sich selbst verknotet.</p></a>
<a class="einstieg" href="/auslegung"><span class="mono">/auslegung</span><h3>Auslegung</h3><p>Wo das Gesetz die Entscheidung an Behörden und Gerichte weitergibt.</p></a>
<a class="einstieg" href="/api"><span class="mono">/api</span><h3>API und MCP</h3><p>Jedes Gesetz, jede Norm und jede Stelle als JSON; ein MCP-Server für Agenten.</p></a>
</div>'''
inhalt = f'''<div class="start">
<div>
<h1>Das geltende Recht, gelesen wie Quellcode.</h1>
<p class="lead">Jedes Gesetz im Wortlaut, jede Stelle mit fester Adresse, jeder Verweis ein Link, jede Fehlerstelle mit Code. Daneben die Normen, die schon als ausführbare Regeln vorliegen, und Vorschläge, wie der Text besser würde.</p>
<ul class="ebenen">
<li><a href="/bund"><span class="ebene-name">Bund</span><span class="ebene-info zahl">{zahl(bund["gesetze"])} Gesetze · {zahl(bund["normen"])} Normen</span><span class="ebene-pfeil" aria-hidden="true">→</span></a></li>
<li><a href="/st"><span class="ebene-name">Sachsen-Anhalt</span><span class="ebene-info">erstes Land</span><span class="ebene-pfeil" aria-hidden="true">→</span></a></li>
</ul>
<p class="weitere"><span>Folgen:</span> {weitere}</p>
</div>
<div class="karte-feld">
<a class="knopf karte-bund" href="/bund">Bund · alle Gesetze</a>
{karte}
</div>
</div>
<div class="bereiche">
<a class="bereich" href="/bund"><span class="bereich-kopf">Geltendes Recht</span>
<span class="bereich-zahl">{zahl(bund["normen"])}</span><span class="bereich-was">Normen in {zahl(bund["gesetze"])} Gesetzen und Verordnungen</span>
<span class="bereich-zeile"><b>{zahl(stellen_gesamt["absatz"] + stellen_gesamt["nummer"])}</b> Stellen mit fester Adresse</span>
<span class="bereich-zeile"><b>{zahl(verweise_gesamt)}</b> erkannte Verweise · {mio(bund["woerter"])} Wörter</span></a>
{f"""<a class="bereich" href="/lean"><span class="bereich-kopf">Law as Code</span>
<span class="bereich-zahl">{zahl(lean_zahlen["normen"])}</span><span class="bereich-was">Normen mit ausführbaren Regeln in Lean</span>
<span class="bereich-zeile"><b>{zahl(lean_zahlen["aussagen"])}</b> Aussagen, {zahl(lean_zahlen["modelliert"])} modelliert</span>
<span class="bereich-zeile"><b>{len(K["befunde"])}</b> Auffälligkeiten · Lukas Kawerau, lean4germanlaw</span></a>""" if K else ""}
<a class="bereich" href="/fehler"><span class="bereich-kopf">Befunde und Vorschläge</span>
<span class="bereich-zahl">{zahl(n_bef)}</span><span class="bereich-was">Befunde nach Fehlercode, {zahl(st_bef["bestaetigt"])} bestätigt, {zahl(st_bef["gelesen"])} gelesen</span>
<span class="bereich-zeile"><b>{zahl(len(patches))}</b> Beiträge: Kommentar, Änderung, Streichung</span>
<span class="bereich-zeile"><b>{zahl(n_ausl)}</b> Stellen mit Ermessen oder unbestimmtem Begriff · <b>{zahl(n_mess - n_ausl)}</b> Formhürden</span></a>
</div>
<h2>Befunde nach Code</h2>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Code</th><th>Befund</th><th class="r">Kandidat</th><th class="r">gelesen</th><th class="r">bestätigt</th></tr></thead><tbody>{code_zeilen}</tbody></table></div>
{einstiege_html}'''
# Neue Startseite (site/startseite.py, Szene in site/start/): live mit "startseite": "neu" in konfig.json
import startseite  # noqa: E402
_stufe_g = collections.defaultdict(collections.Counter)
for b in befunde:
    if b['code'] not in MESSGROESSE:
        _stufe_g[gesetz_von(b['ort'])][b['stufe']] += 1
_wurzel = os.path.dirname(HIER)
_pfl, _pfl_g = {'zeilen': 0, 'privat': 0, 'staat': 0, 'abgelaufen': 0, 'papier': 0}, {}
_tsv = os.path.join(_wurzel, 'pruefungen', 'pflichten', 'bund', 'zaehlung.tsv')
if os.path.exists(_tsv):
    _zeilen = [z.split('\t') for z in open(_tsv, encoding='utf-8').read().splitlines()]
    _sp = {n: i for i, n in enumerate(_zeilen[0])}
    for z in _zeilen[1:]:
        _pfl_g[z[_sp['gesetz']]] = int(z[_sp['zeilen']])
        for f in ('zeilen', 'privat', 'staat'):
            _pfl[f] += int(z[_sp[f]])
    _ueb = open(os.path.join(_wurzel, 'pruefungen', 'pflichten', 'bund', 'uebersicht.md'), encoding='utf-8').read()
    for f, muster in (('abgelaufen', r'([\d.]+) Zeilen nennen eine datierte Frist'), ('papier', r'ohne genannten elektronischen Weg: ([\d.]+)')):
        m = re.search(muster, _ueb)
        _pfl[f] = int(m.group(1).replace('.', '')) if m else 0
_bund_g = [{'id': L['id'], 'abk': L['abk'], 'titel': L['titel'], 'normen': len(L['normen']), 'verweise': sum(len(n.get('verweise', [])) for n in L['normen']),
            'kandidat': _stufe_g[L['id']]['kandidat'], 'gelesen': _stufe_g[L['id']]['gelesen'], 'bestaetigt': _stufe_g[L['id']]['bestaetigt'],
            'pflichten': _pfl_g.get(L['id'], 0)} for L in gesetze.values() if L['_ebene'] == 'bund']
_bsp = next((b for b in befunde if b['code'] == 'T01' and b.get('treffer') == '31. Juni 2025'), None)
_bau = next((g for g in _bund_g if g['id'] == 'bund/bbaug'), None)
_idx = os.path.join(DATEN, 'bund-index.json')
start_inhalt, szene_json = startseite.baue({
    'bund': bund, 'st': ebene_stats('st') if 'st' in ebenen_da else {'gesetze': 0, 'normen': 0}, 'stellen': stellen_gesamt['absatz'] + stellen_gesamt['nummer'],
    'verweise': verweise_gesamt, 'stufen': st_bef, 'gesetze': _bund_g, 'pflichten': _pfl, 'karte': KARTE, 'laender_namen': LAENDER, 'beitraege': len(patches),
    'stand': time.strftime('%d.%m.%Y', time.localtime(os.path.getmtime(_idx))) if os.path.exists(_idx) else time.strftime('%d.%m.%Y'),
    'beispiel': ({'stufe': _bsp['stufe'], 'url': burl(_bsp), 'treffer': _bsp['treffer'], 'ort': norm_label(_bsp['ort']) + (' Absatz ' + _bsp['absatz'] if _bsp.get('absatz') else '')} if _bsp else None),
    'bau': _bau, 'cache': os.path.join(HIER, '.cache', 'startgitter.json'), 'einstiege': einstiege_html,
    'mess': sum(1 for b in befunde if b['code'] in MESSGROESSE and b['stufe'] == 'kandidat'),
    'sachgebiete': json.load(open(os.path.join(HIER, 'vorlagen', 'sachgebiete.json'), encoding='utf-8')),
    'repo': REPO if RUECKKANAL else '', 'issue': issue_url,
    # bestätigte Funde je Regelwerk: die Infotafel der Säule zeigt sie, /#<gesetz> führt direkt dorthin
    'funde': [{'g': b['ort'].split('/')[1], 'url': burl(b), 'treffer': b.get('treffer') or '', 'was': CODES.get(b['code'], (b['code'],))[0],
               'ort': norm_label(b['ort']) + (' Absatz ' + b['absatz'] if b.get('absatz') else '')}
              for b in befunde if b['stufe'] == 'bestaetigt' and b['ort'].startswith('bund/') and b['code'] not in MESSGROESSE]}) if _bund_g else ('', '{}')
START_KOPF = ('<link rel="stylesheet" href="/start/start.css">\n<link rel="preload" href="/start/schrift/barlow-condensed-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>\n'
              '<meta name="theme-color" content="#060607">\n')
START_FUSS = ('<p>Erdbild: NASA Blue Marble Next Generation (gemeinfrei). Ländergrenzen: Natural Earth (gemeinfrei). 3D: three.js (MIT-Lizenz). '
              'Schrift: Barlow (SIL Open Font License 1.1). <a href="/start/LIZENZEN.txt">Lizenztexte</a></p>\n')
start_seite = seite('Das geltende Recht, gelesen wie Quellcode', start_inhalt, url='/', md='/index.md', html_klasse='startneu', head=START_KOPF, rahmen=False, fuss=START_FUSS,
                    og_titel=f'Deutschland, gebaut aus {zahl(bund["gesetze"])} Gesetzen und Verordnungen',
                    beschreibung=f'Jede Säule ist ein Regelwerk des Bundes. {zahl(bund["normen"])} Vorschriften, gelesen wie Quellcode: jede Stelle mit Adresse, jeder Verweis geprüft, jeder Fund mit Beleg.',
                    ld=[{'@context': 'https://schema.org', '@type': 'WebSite', 'name': NAME, 'url': BASIS + '/', 'inLanguage': 'de',
                         'description': f'Lesearchiv des geltenden Bundesrechts: {zahl(bund["gesetze"])} Gesetze und Verordnungen mit {zahl(bund["normen"])} Vorschriften, jede Stelle mit Adresse, Verweise geprüft, Befunde mit Beleg.',
                         'publisher': {'@type': 'Organization', 'name': 'FYN Labs LLC', 'url': BASIS + '/impressum'}}])
START_NEU = KONFIG.get('startseite') == 'neu' and bool(_bund_g)


def start_dateien(ziel):
    """Szene, Stil, Schrift und Erdbild der neuen Startseite nach ziel/start kopieren."""
    for d, _, fs in os.walk(os.path.join(HIER, 'start')):
        for fn in fs:
            if not fn.startswith('.'):
                z = os.path.join(ziel, 'start', os.path.relpath(os.path.join(d, fn), os.path.join(HIER, 'start')))
                os.makedirs(os.path.dirname(z), exist_ok=True)
                shutil.copyfile(os.path.join(d, fn), z)
    open(os.path.join(ziel, 'start', 'szene.json'), 'w', encoding='utf-8').write(szene_json)


if START_NEU:
    schreibe('index.html', start_seite)
    start_dateien(OUT)
else:
    schreibe('index.html', seite('Das geltende Recht, gelesen wie Quellcode', inhalt, url='/', md='/index.md',
                                 beschreibung='Lesearchiv des deutschen Rechts mit verlinkten Verweisen und Befunden nach Fehlercode.'))
if args.start_vorschau and _bund_g:  # eigene kleine Seite: alles andere holt Vercel von der Live-Seite
    _v = os.path.abspath(args.start_vorschau)
    os.makedirs(os.path.join(_v, 'statisch'), exist_ok=True)
    open(os.path.join(_v, 'index.html'), 'w', encoding='utf-8').write(start_seite)
    start_dateien(_v)
    for n in os.listdir(os.path.join(HIER, 'statisch')):
        shutil.copyfile(os.path.join(HIER, 'statisch', n), os.path.join(_v, 'statisch', n))
schreibe('index.md', f'''# {NAME}

Lesearchiv des geltenden deutschen Rechts. Jede Seite gibt es als Markdown unter derselben Adresse mit `.md`.

- [Bund](bund.md): {bund["gesetze"]} Gesetze, {bund["normen"]} Normen, {bund["woerter"]} Wörter, {verweise_gesamt} erkannte Verweise
- [Sachsen-Anhalt](st.md)
- Stellen mit fester Adresse: {stellen_gesamt["absatz"] + stellen_gesamt["nummer"]} ({stellen_gesamt["absatz"]} Absätze, {stellen_gesamt["nummer"]} Nummern und Buchstaben)
{f'- [Law as Code](lean.md): {lean_zahlen["normen"]} Normen mit Lean-Regeln, {len(K["befunde"])} Auffälligkeiten (Lukas Kawerau, lean4germanlaw)' + chr(10) if K else ''}- [Fehler](fehler.md): {n_bef} Befunde
- [Beiträge](beitraege.md): {len(patches)}
- [Verflechtung](verflechtung.md)
- [API](api.md)
- [Methode und Grenzen](methode.md)
''')

# ------------------------------------------------------------ Befunde
def zitat_html(b):
    z = E(b.get('zitat', ''))
    if b.get('ziel') and b['ziel'] in normen:
        bez = normen[b['ziel']][1]['bez']
        z = z.replace(E(bez), f'<mark>{E(bez)}</mark>', 1)
    elif b['code'] == 'T01':
        z = DATUM.sub(lambda m: f'<mark>{m.group(0)}</mark>', z, count=1)
    return z


def befund_zeile(b):
    ort = normen[b['ort']] if b['ort'] in normen else None
    ortl = f'{gesetze[ort[0]]["abk"]} {ort[1]["bez"]}' if ort else b['ort']
    return (f'<tr><td><a class="mono" href="{E(burl(b))}">{E(b["id"])}</a></td><td><a href="/{E(b["ort"])}">{E(ortl)}</a></td>'
            f'<td class="opt leise" style="font-size:13.5px">{E((b.get("zitat") or "")[:140])}</td><td><span class="stufe stufe-{E(b["stufe"])}">{STUFE_NAME.get(b["stufe"], b["stufe"])}</span></td></tr>')


zeilen = ''.join(
    f'<tr><td><a class="code k-{c[0]}" href="/fehler/{c}">{c}</a></td><td><a href="/fehler/{c}">{E(t)}</a><div class="leise" style="font-size:13.5px">{E(s)}</div></td>'
    f'<td class="r">{zahl(sum(code_stufe[c].values()))}</td><td class="r opt">{zahl(code_stufe[c]["bestaetigt"])}</td></tr>'
    for c, (t, s) in CODES.items() if c not in MESSGROESSE)
inhalt = f'''{pfad_html([("/", "de"), (None, "fehler")])}
<h1>Fehler</h1>
<p class="untertitel">Befunde nach Fehlercode. Ein Befund durchläuft vier Stufen: <span class="stufe stufe-kandidat">ungeprüfter Kandidat</span> <span class="stufe stufe-gelesen">gelesen</span> <span class="stufe stufe-bestaetigt">bestätigt</span> <span class="stufe stufe-verworfen">verworfen</span>. Als Fehler gilt nur, was bestätigt ist.</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Code</th><th>Bedeutung</th><th class="r">Befunde</th><th class="r opt">bestätigt</th></tr></thead><tbody>{zeilen}</tbody></table></div>
<p class="leise" style="margin-top:14px">Widerlegte Funde bleiben mit Grund und Datum sichtbar: <a href="/fehler/zurueckgezogen">Zurückgezogen · {zahl(len(zurueckgezogen))}</a>. Unbestimmte Rechtsbegriffe und Ermessen sind keine Fehler und stehen unter <a href="/auslegung">Auslegung</a>.</p>'''
schreibe('fehler/index.html', seite('Fehler', inhalt, url='/fehler', md='/fehler.md', aktiv='fehler',
                                   beschreibung='Befunde im geltenden Recht nach Fehlercode, vom Verweis auf eine weggefallene Norm bis zum unmöglichen Datum. Als Fehler gilt nur, was zwei Lesungen bestanden hat.'))
schreibe('fehler.md', '# Fehler\n\nStufen: kandidat (Maschine), gelesen (eine Lesung), bestaetigt (zwei Lesungen, zweite aus anderer Modellfamilie), verworfen.\n\n'
         + '\n'.join(f'- [{c}](fehler/{c}.md) {t}: {s} ({sum(code_stufe[c].values())} Befunde)' for c, (t, s) in CODES.items() if c not in MESSGROESSE)
         + f'\n- [Zurückgezogen](fehler/zurueckgezogen.md): {len(zurueckgezogen)}\n')

z_zeilen = ''.join(f'<tr><td class="mono">{E(z.get("id", ""))}</td><td><a href="/{E(z.get("ort", ""))}">{E(z.get("ort", ""))}</a></td><td>{E(z.get("grund", ""))}</td><td class="opt">{E(z.get("datum", ""))}</td></tr>' for z in zurueckgezogen)
inhalt = f'''{pfad_html([("/", "de"), ("/fehler", "fehler"), (None, "zurueckgezogen")])}
<h1>Zurückgezogen</h1>
<p class="untertitel">Befunde, die sich beim Lesen als falsch herausgestellt haben. Sie bleiben mit Grund und Datum stehen, damit nachvollziehbar ist, was die Prüfung übersehen oder falsch gemeldet hat.</p>
{f'<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Befund</th><th>Ort</th><th>Grund</th><th class="opt">Datum</th></tr></thead><tbody>{z_zeilen}</tbody></table></div>' if zurueckgezogen else '<p class="leise">Bisher wurde kein Befund zurückgezogen.</p>'}'''
schreibe('fehler/zurueckgezogen.html', seite('Zurückgezogene Befunde', inhalt, url='/fehler/zurueckgezogen', md='/fehler/zurueckgezogen.md', aktiv='fehler'))
schreibe('fehler/zurueckgezogen.md', '# Zurückgezogene Befunde\n\n' + ('\n'.join(f'- {z.get("id", "")} {z.get("ort", "")}: {z.get("grund", "")} ({z.get("datum", "")})' for z in zurueckgezogen) or 'Bisher keine.') + '\n')

# /auslegung: Übersicht der Messgrößen
mess_ges = collections.Counter()
for b in befunde:
    if b['code'] in MESSGROESSE and b['ort'] in normen:
        mess_ges[normen[b['ort']][0]] += anz(b)
a_zeilen = ''.join(
    f'<tr><td><a class="code k-O" href="/auslegung/{c}">{c}</a></td><td><a href="/auslegung/{c}">{E(CODES[c][0])}</a><div class="leise" style="font-size:13.5px">{E(CODES[c][1])}</div></td><td class="r">{zahl(sum(code_stufe[c].values()))}</td></tr>'
    for c in sorted(MESSGROESSE))
g_zeilen = ''.join(f'<tr><td><a href="/{E(g)}">{E(gesetze[g]["abk"])}</a></td><td class="opt">{E(gesetze[g]["titel"][:90])}</td><td class="r">{zahl(k)}</td></tr>' for g, k in mess_ges.most_common(25))
inhalt = f'''{pfad_html([("/", "de"), (None, "auslegung")])}
<h1>Auslegung</h1>
<p class="untertitel">Wo das Gesetz die Entscheidung nicht selbst trifft, sondern sie an Behörden und Gerichte weitergibt: unbestimmte Rechtsbegriffe und Ermessen (Stufe L4). Dazu die Formhürden F01 bis F05: wo das Recht Papier, Unterschrift oder Erscheinen verlangt. Das sind Messgrößen, keine Fehler.</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Code</th><th>Bedeutung</th><th class="r">Normen</th></tr></thead><tbody>{a_zeilen}</tbody></table></div>
<h2>Gesetze mit den meisten Stellen</h2>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Gesetz</th><th class="opt">Titel</th><th class="r">Stellen</th></tr></thead><tbody>{g_zeilen}</tbody></table></div>'''
schreibe('auslegung/index.html', seite('Auslegung', inhalt, url='/auslegung', md='/auslegung.md', aktiv='auslegung',
                                      beschreibung='Messgrößen, keine Fehler: Stellen, an denen das Gesetz die Entscheidung an Behörden und Gerichte weitergibt.'))
schreibe('auslegung.md', '# Auslegung\n\nMessgrößen, keine Fehler: wo das Gesetz die Entscheidung an Behörden und Gerichte weitergibt (Stufe L4).\n\n'
         + '\n'.join(f'- [{c}](auslegung/{c}.md) {CODES[c][0]}: {CODES[c][1]}' for c in sorted(MESSGROESSE))
         + '\n\n## Gesetze mit den meisten Stellen\n\n' + '\n'.join(f'- [{gesetze[g]["abk"]}]({g}.md): {k}' for g, k in mess_ges.most_common(25)) + '\n')



for c, (t, s) in CODES.items():
    bs = sorted((b for b in befunde if b['code'] == c), key=lambda b: (STUFEN.index(b['stufe']) if b['stufe'] in STUFEN else 9, b['id']))
    vorne = [b for b in bs if b['stufe'] != 'kandidat']
    n_verw = sum(1 for b in bs if b['stufe'] == 'verworfen')
    leer = '<p class="leise">Noch keine Befunde mit diesem Code.</p>'
    ber = 'auslegung' if c in MESSGROESSE else 'fehler'
    inhalt = f'''{pfad_html([("/", "de"), ("/" + ber, ber), (None, c)])}
<h1><span class="code k-{c[0]}" style="font-size:.55em;vertical-align:.3em">{c}</span> {E(t)}</h1>
<p class="untertitel">{E(s)}</p>
<p class="leise zahl">{zahl(len(bs) - n_verw)} {"Normen" if c in MESSGROESSE else "Befunde"} · {zahl(len(vorne) - n_verw)} davon gelesen oder bestätigt{f" · {zahl(n_verw)} gelesen und verworfen" if n_verw else ""}{E(aussortiert_text(c))}</p>
{f'<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Befund</th><th>Ort</th><th class="opt">Zitat</th><th>Stufe</th></tr></thead><tbody>{"".join(befund_zeile(b) for b in bs)}</tbody></table></div>' if bs else leer}'''
    schreibe(f'{ber}/{c}.html', seite(f'{c} {t}', inhalt, url=f'/{ber}/{c}', md=f'/{ber}/{c}.md', aktiv=ber, beschreibung=zeile(f'{c} {t}: {CODES.get(c, (t, t))[1]}', 200)))
    schreibe(f'{ber}/{c}.md', f'# {c} {t}\n\n{s}\n\n' + '\n'.join(f'- [{b["id"]}]({b["id"]}.md) {b["ort"]} · {b["stufe"]} · {b.get("zitat", "")}' for b in bs) + '\n')

for b in befunde:
    c = b['code']
    ort = normen.get(b['ort'])
    ortl = f'{gesetze[ort[0]]["abk"]} {ort[1]["bez"]}{" " + ort[1]["titel"] if ort[1].get("titel") else ""}' if ort else b['ort']
    ziel = ''
    if b.get('ziel'):
        if b['ziel'] in normen:
            zn = normen[b['ziel']][1]
            ziel = f'<a href="/{E(b["ziel"])}">{E(norm_label(b["ziel"]))}</a>{" · " + E(zn["titel"]) if zn.get("titel") else ""} · <span class="{"tot-text" if zn.get("status") == "weggefallen" else ""}">{E({"zukuenftig": "tritt künftig in Kraft"}.get(zn.get("status"), zn.get("status", "")))}</span>'
        elif b['ziel'].startswith('eu/'):
            ziel = f'<a href="https://eur-lex.europa.eu/legal-content/DE/TXT/?uri=CELEX:{E(b["ziel"][3:])}" rel="noopener">EUR-Lex {E(b["ziel"][3:])}</a>'
        else:
            ziel = f'<span class="mono">{E(b["ziel"])}</span> · im Zielgesetz nicht vorhanden'
    akt = b['stufe']
    bst = stelle_fuer_absatz(ort[1], b.get('absatz')) if ort else None
    stufen = ''.join(f'<li class="{"aktuell" if s == akt else ("erreicht" if s in STUFEN[:STUFEN.index(akt) + 1] and akt != "verworfen" else "")}{" verworfen" if s == "verworfen" else ""}">{STUFE_NAME[s]}</li>' for s in STUFEN) if akt in STUFEN else ''
    p = patch_by_befund.get(b['id'])
    pl = f'<p><a class="knopf" href="/beitraege/{E(p["id"])}">Beitrag {E(p["id"])} ansehen →</a></p>' if p else ''
    vorschlag = f'<section class="vorschlag"><span class="etikett">Vorschlag · kein Befund</span><p>{E(b["vorschlag"])}</p>{pl}</section>' if b.get('vorschlag') or p else ''
    ber = 'auslegung' if c in MESSGROESSE else 'fehler'
    lst = pruefstufe(b)
    herk = b.get('herkunft') or 'ungeprueft'
    inhalt = f'''{pfad_html([("/", "de"), ("/" + ber, ber), (f"/{ber}/" + c, c), (None, b["id"].split("-", 1)[1] if "-" in b["id"] else b["id"])])}
<div class="befund-raster"><div>
<h1><span class="code k-{c[0]}" style="font-size:.55em;vertical-align:.3em">{c}</span> {E(CODES.get(c, (c,))[0])}</h1>
<p class="untertitel"><a href="/{E(b["ort"])}">{E(ortl)}</a>{(" · Absatz " + E(b["absatz"])) if b.get("absatz") else ""}</p>
<ol class="stufen" aria-label="Stufe: {STUFE_NAME.get(akt, akt)}">{stufen}</ol>
<p class="leise" style="font-size:13.5px;margin-top:0">{E(STUFE_LANG.get(akt, ""))}</p>
<h2>Befund</h2>
<blockquote class="zitat">{zitat_html(b)}</blockquote>
<dl class="feldliste">
<dt>Stelle</dt><dd><a class="mono" href="/{E(b["ort"])}{"#" + E(bst) if bst else ""}">{E(b["ort"])}{"/" + E(bst) if bst else ""}</a></dd>
{f"<dt>Ziel</dt><dd>{ziel}</dd>" if ziel else ""}
<dt>Beleg</dt><dd><a href="{E(b.get("beleg", ""))}" rel="noopener">{E(b.get("beleg", ""))}</a></dd>
{f'<dt>Notiz</dt><dd>{E(b["notiz"])}</dd>' if b.get("notiz") else ""}
<dt>Prüfstufe</dt><dd><a href="/methode#stufen"><span class="mono">{E(lst)}</span></a> {E(LSTUFEN.get(lst, ""))}</dd>
<dt>Herkunft</dt><dd>{E(HERKUNFT.get(herk, herk))}</dd>
{f'<dt>Zweitfund</dt><dd>{zweitfund_html(b)}</dd>' if zweitfund_html(b) else ""}
{f'<dt>Stellen</dt><dd>{anz(b)} in dieser Norm</dd>' if anz(b) > 1 else ""}
{f'<dt>Zusammenhang</dt><dd>steht in einer Übergangsvorschrift</dd>' if b.get("uebergang") else ""}
{f'<dt>Werte</dt><dd class="mono" style="font-size:13px">{E(", ".join(f"{k}: {v}" for k, v in b["werte"].items()))}</dd>' if isinstance(b.get("werte"), dict) else ""}
</dl>
{vorschlag}
</div>
<aside class="rand"><section><h2>Was der Code bedeutet</h2><p class="mitte" style="margin:0">{E(CODES.get(c, ("", ""))[1])}</p></section>
<section><h2>Grenzen</h2><p class="leise" style="margin:0;font-size:13.5px">{"Eine Messgröße, kein Fehler: Sie zeigt, wo das Gesetz die Entscheidung an Behörden und Gerichte weitergibt. Der Text stammt aus der nichtamtlichen Konsolidierung; amtlich ist das Bundesgesetzblatt." if c in MESSGROESSE else "Ein toter Verweis ist nicht automatisch ein Rechtsfehler: Übergangsrecht verweist absichtlich auf altes Recht. Der Text stammt aus der nichtamtlichen Konsolidierung; amtlich ist das Bundesgesetzblatt."}</p></section>
<section><a class="knopf" href="{E(burl(b))}.md">{ICON_MD}Als Markdown</a></section>
{f'<section class="melden"><h2>Stimmt nicht?</h2><p class="leise">Die Maschine irrt. Ein begründeter Einwand führt zu einer neuen Lesung; hält der Befund nicht, wird er öffentlich zurückgezogen.</p><a class="knopf" href="/mitmachen?befund={E(b["id"])}&amp;stelle={E(b["ort"])}" data-melden="befund">Einwand melden</a></section>' if RUECKKANAL else ''}</aside>
</div>'''
    # Vorschaukarte: was gefunden wurde und auf welcher Stufe es steht; ein verworfener Fund nennt nur seine Stufe
    _was = '' if akt == 'verworfen' else f'{CODES.get(c, (c,))[0]}' + (f': „{b["treffer"]}“' if b.get('treffer') else '') + '. '
    schreibe(f'{ber}/{b["id"]}.html', seite(f'{b["id"]} {ortl}', inhalt, url=f'/{ber}/{b["id"]}', md=f'/{ber}/{b["id"]}.md', aktiv=ber, index=akt in ('bestaetigt', 'gelesen'),
                                            beschreibung=f'{_was}{"Messgröße, kein Fehler" if c in MESSGROESSE else "Stufe"}: {STUFE_NAME.get(akt, akt)} ({STUFE_LANG.get(akt, "")}).'))
    schreibe(f'{ber}/{b["id"]}.md', f'---\nid: {b["id"]}\ncode: {c}\nort: {b["ort"]}\nabsatz: "{b.get("absatz", "")}"\nstelle: {b["ort"] + "/" + bst if bst else b["ort"]}\nziel: {b.get("ziel") or ""}\nstufe: {akt}\npruefstufe: {lst}\nherkunft: {herk}\n{'zweitfund: ' + b['zweitfund'] + chr(10) if b.get('zweitfund') else ''}beleg: {b.get("beleg", "")}\n---\n\n'
             f'# {b["id"]} {CODES.get(c, (c,))[0]}\n\nOrt: [{ortl}]({relpfad(f"{ber}/" + b["id"], b["ort"])})\n\n> {b.get("zitat", "")}\n\n'
             + (f'Notiz: {b["notiz"]}\n\n' if b.get('notiz') else '') + (f'## Vorschlag (kein Befund)\n\n{b["vorschlag"]}\n' if b.get('vorschlag') else ''))

# ------------------------------------------------------------ Beiträge (Kommentar, Änderung, Streichung)
def wortdiff(alt, neu):
    ta, tn = re.findall(r'\S+|\s+', alt), re.findall(r'\S+|\s+', neu)
    sm = difflib.SequenceMatcher(a=ta, b=tn, autojunk=False)
    a_out, n_out = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        A, N = E(''.join(ta[i1:i2])), E(''.join(tn[j1:j2]))
        if op == 'equal':
            a_out.append(A); n_out.append(N)
        else:
            if A: a_out.append(f'<del>{A}</del>')
            if N: n_out.append(f'<ins>{N}</ins>')
    return ''.join(a_out), ''.join(n_out)


def diff_html(p):
    zeilen = []
    za, zn = p['alt'].split('\n'), (p.get('neu') or '').split('\n')
    if p.get('art') == 'streichung':
        zeilen = [f'<div class="diff-zeile weg"><span>−</span><span><del>{E(a)}</del></span></div>' for a in za]
    elif p.get('art') == 'kommentar':
        zeilen = [f'<div class="diff-zeile"><span> </span><span>{E(a)}</span></div>' for a in za]
    else:
        for a, n in zip(za, zn):
            if a == n:
                zeilen.append(f'<div class="diff-zeile"><span> </span><span>{E(a)}</span></div>')
            else:
                da, dn = wortdiff(a, n)
                zeilen.append(f'<div class="diff-zeile weg"><span>−</span><span>{da}</span></div><div class="diff-zeile neu"><span>+</span><span>{dn}</span></div>')
    ort = normen.get(p['ort'])
    kopf = f'{gesetze[ort[0]]["abk"]} {ort[1]["bez"]}' if ort else p['ort']
    return f'<div class="diff"><div class="diff-kopf"><a class="mono" href="/{E(p["ort"])}{"#" + E(p["schluessel"]) if p["schluessel"] else ""}">{E(p["stelle"])}</a><span>{E(kopf)}</span></div>{"".join(zeilen)}</div>'


# Änderungsbefehl nach dem Muster des Handbuchs der Rechtsförmlichkeit (Entwurf, maschinell erzeugt)
MONATE = {'Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August', 'September', 'Oktober', 'November', 'Dezember'}
VOR_ZAHL = {'§', '§§', 'Absatz', 'Absätze', 'Abs.', 'Nummer', 'Nr.', 'Satz', 'Sätze', 'Artikel', 'Art.', 'Buchstabe'}
SATZZEICHEN = '.,;:)'


def _angabe(toks):
    return all(re.fullmatch(r'[\d.,§/a-z]*\d[\d.,§/a-z]*|§§?|' + '|'.join(re.escape(m) for m in MONATE | VOR_ZAHL), t.strip(SATZZEICHEN)) for t in toks)


def _bereiche(alt, neu):
    """Je Zeile ein geänderter Bereich: gemeinsamer Anfang und gemeinsames Ende auf Wortebene abgeschnitten."""
    aus = []
    za, zn = alt.split('\n'), neu.split('\n')
    if len(za) != len(zn):
        za, zn = [' '.join(za)], [' '.join(zn)]
    for la, ln in zip(za, zn):
        a, n = la.split(), ln.split()
        if a == n:
            continue
        i1 = 0
        while i1 < min(len(a), len(n)) and a[i1] == n[i1]:
            i1 += 1
        e = 0
        while e < min(len(a), len(n)) - i1 and a[-1 - e] == n[-1 - e]:
            e += 1
        i2, j1, j2 = len(a) - e, i1, len(n) - e
        # Einheiten nicht zerschneiden: „§ 790“, „31. Juni 2025“
        while i1 > 0 and a[i1 - 1] in VOR_ZAHL:
            i1 -= 1; j1 -= 1
        while i2 < len(a) and (a[i2].strip(SATZZEICHEN) in MONATE or re.fullmatch(r'\d{4}[.,;:]?', a[i2]) and a[i2 - 1].strip(SATZZEICHEN) in MONATE):
            i2 += 1; j2 += 1
        x, y = ' '.join(a[i1:i2]), ' '.join(n[j1:j2])
        while x and y and x[-1] == y[-1] and x[-1] in SATZZEICHEN:
            x, y = x[:-1], y[:-1]
        vor = a[i1 - 1].strip(SATZZEICHEN) if i1 > 0 else None
        aus.append((x, y, vor, a[i1:i2] or n[j1:j2]))
    return aus


def _obj(x, toks, akk=True):
    if _angabe(toks):
        return f'die Angabe „{x}“'
    return f'das Wort „{x}“' if len(x.split()) == 1 else f'die Wörter „{x}“'


def _satz(x, y, vor, jeweils, liste=False):
    """Satzteil nach „In § 13 Absatz 3“ oder, in einer Liste, ganzer Satz."""
    j = ' jeweils' if jeweils else ''
    o = _obj(x or y, (x or y).split())
    verb = 'werden' if o.startswith('die Wörter') else 'wird'
    if x and y:
        o2 = _obj(y, y.split())
        return f'{o[0].upper() + o[1:]} {verb}{j} durch {o2} ersetzt' if liste else f'{verb} {o}{j} durch {o2} ersetzt'
    if x:
        return f'{o[0].upper() + o[1:]} {verb}{j} gestrichen' if liste else f'{verb} {o}{j} gestrichen'
    if vor:
        return f'Nach dem Wort „{vor}“ {verb}{j} {o} eingefügt' if liste else f'{verb}{j} nach dem Wort „{vor}“ {o} eingefügt'
    return f'{o[0].upper() + o[1:]} {verb} vorangestellt' if liste else f'{verb} {o} vorangestellt'


def aenderungsbefehl(p):
    """Gibt den Befehl als Text zurück oder '' (Kommentar, unklare Lage)."""
    if p.get('art') == 'kommentar' or p['ort'] not in normen:
        return ''
    n = normen[p['ort']][1]
    bez = re.sub(r'^Art\.?\s*', 'Artikel ', n['bez'])
    ort = [bez]
    if p['schluessel'].startswith('abs'):
        ort.append(f'Absatz {p["schluessel"][3:]}')
    if p.get('art') == 'streichung':
        if p.get('satz'):
            return f'In {" ".join(ort)} wird Satz {p["satz"]} aufgehoben.'
        return f'{" ".join(ort)} wird aufgehoben.'
    if p.get('satz'):
        ort.append(f'Satz {p["satz"]}')
    if p.get('nummer'):
        ort.append(f'Nummer {p["nummer"]}')
    br = _bereiche(p['alt'], p.get('neu') or '')
    if not br:
        return ''
    zusammen = collections.OrderedDict()
    for x, y, vor, toks in br:
        zusammen.setdefault((x, y, vor), [toks, 0])[1] += 1
    st_text = ' '.join(ab['text'] for ai, ab in enumerate(n['absaetze']) if not p['schluessel'] or stellen_von(n)[ai] == p['schluessel'])
    mehrdeutig = any(st_text.count(x or vor or '') > k for (x, y, vor), (toks, k) in zusammen.items() if (x or vor))
    zusatz = '\n[Prüfen: Das Bezugswort steht in der Stelle öfter als geändert; Satz oder Nummer genauer angeben.]' if mehrdeutig else ''
    if not p.get('satz') and not p.get('nummer') and p['schluessel'].startswith('abs') and any(re.search(r'[a-zäöüß)][.;:] [A-ZÄÖÜ]', x or '') for x, *_ in br):
        # Änderung über eine Satzgrenze: Neufassung der Stelle statt Wortersetzung
        return f'{" ".join(ort)} wird wie folgt gefasst:\n„({p["schluessel"][3:]}) {p["neu"]}“'
    if len(zusammen) == 1:
        (x, y, vor), (toks, k) = next(iter(zusammen.items()))
        return f'In {" ".join(ort)} {_satz(x, y, vor, k > 1)}.' + zusatz
    return f'{" ".join(ort)} wird wie folgt geändert:\n' + '\n'.join(
        f'{"abcdefghijklmnopqrstuvwxyz"[i]}) {_satz(x, y, vor, k > 1, liste=True)}.' for i, ((x, y, vor), (toks, k)) in enumerate(zusammen.items())) + zusatz


def urheber_html(u):
    if not u:
        return ''
    if u.get('art') == 'maschine':
        return ('maschinell erstellt' + (f' · Auftraggeber: {E(u["auftraggeber"])}' if u.get('auftraggeber') else '')
                + (f' · Betreiber: {E(u["betreiber"])}' if u.get('betreiber') else '') + (f' · Modell: <span class="mono">{E(u["modell"])}</span>' if u.get('modell') else ''))
    name = E(u.get('name') or '')
    if u.get('url'):
        name = f'<a href="{E(u["url"])}" rel="noopener">{name}</a>'
    eingang = f' · <a href="{E(REPO)}/issues/{int(u["issue"])}" rel="noopener">Eingang #{int(u["issue"])}</a>' if u.get('issue') and REPO else ''
    return ('eingereicht von ' if u.get('art') == 'einreichung' else '') + name + eingang


def patch_befunde(p):
    return [b for b in befunde_ort.get(p['ort'], []) if b['code'] in p.get('codes', [])] + [befund_by_id[i] for i in p.get('befunde', []) if i in befund_by_id]


ART_ETIKETT = {'aenderung': 'Änderung', 'streichung': 'Streichung', 'kommentar': 'Kommentar'}
karten = []
for p in patches:
    bs = patch_befunde(p)
    karten.append(f'<section style="margin-bottom:36px"><h2 style="margin-top:0"><a href="/beitraege/{E(p["id"])}" style="color:inherit;text-decoration:none">{E(p["titel"])}</a></h2>'
                  f'<p class="leise" style="margin:-4px 0 8px;font-size:13.5px"><span class="art art-{E(p.get("art", ""))}">{ART_ETIKETT.get(p.get("art"), "Beitrag")}</span> <span class="mono">{E(p["id"])}</span> · {urheber_html(p.get("urheber"))}'
                  f'{" · stützt sich auf " + ", ".join(f'<a href="{E(burl(b))}">{E(b["id"])}</a>' for b in bs) if bs else ""}</p>'
                  f'{diff_html(p)}</section>')
inhalt = f'''{pfad_html([("/", "de"), (None, "beitraege")])}
<h1>Beiträge</h1>
<p class="untertitel">Kommentare, Änderungen und Streichungen, jeweils an einer Stelle mit fester Adresse: Ausgangswortlaut, neuer Wortlaut, Begründung und Urheber. Ein Beitrag ist ein Urteil, kein Befund. Maschinelle Beiträge nennen Auftraggeber, Betreiber und Modell.</p>
{"".join(karten)}'''
schreibe('beitraege/index.html', seite('Beiträge', inhalt, url='/beitraege', md='/beitraege.md', aktiv='beitraege',
                                      beschreibung='Änderungsvorschläge, Streichungen und Kommentare zu einzelnen Stellen, mit Wortvergleich und Änderungsbefehl. Vorschläge, keine amtliche Fassung.'))
schreibe('beitraege.md', '# Beiträge\n\nKommentare, Änderungen und Streichungen je Stelle. Ein Beitrag ist ein Urteil, kein Befund.\n\n'
         + '\n'.join(f'- [{p["id"]}](beitraege/{p["id"]}.md) {ART_ETIKETT.get(p.get("art"), "")}: {p["titel"]} (`{p["stelle"]}`)' for p in patches) + '\n')
for p in patches:
    bs = patch_befunde(p)
    bl = ''.join(f'<li><a href="{E(burl(b))}" class="mono">{E(b["id"])}</a> <span class="stufe stufe-{E(b["stufe"])}">{STUFE_NAME.get(b["stufe"], b["stufe"])}</span></li>' for b in bs)
    befehl = aenderungsbefehl(p)
    p['_befehl'] = befehl
    ort = normen.get(p['ort'])
    gtitel = f'{gesetze[ort[0]]["titel"]} ({gesetze[ort[0]]["abk"]})' if ort else ''
    inhalt = f'''{pfad_html([("/", "de"), ("/beitraege", "beitraege"), (None, p["id"])])}
<div class="band"><span class="etikett" style="color:inherit">{ART_ETIKETT.get(p.get("art"), "Beitrag")}</span> Ein Vorschlag, kein Befund und keine amtliche Fassung.</div>
<h1>{E(p["titel"])}</h1>
<p class="untertitel"><a href="/{E(p["ort"])}{"#" + E(p["schluessel"]) if p["schluessel"] else ""}">{E(norm_label(p["ort"]))}{(" · " + E(p["schluessel"])) if p["schluessel"] else ""}</a>{f' · Satz {E(str(p["satz"]))}' if p.get("satz") else ""} · Stand: {E(p.get("stufe", "entwurf"))}{" · " + E(fmt_datum(p["datum"])) if p.get("datum") else ""}</p>
{diff_html(p)}
{f'<section class="befehl"><h2>Änderungsbefehl</h2><p class="leise" style="margin:0 0 8px;font-size:13.5px">Entwurf, maschinell aus dem Wortvergleich erzeugt. Gesetz: {E(gtitel)}</p><pre>{E(befehl)}</pre></section>' if befehl else ''}
<div class="befund-raster" style="margin-top:24px"><div class="prosa">
<h2>Begründung</h2><p>{E(p.get("begruendung", ""))}</p>
{f'<h2>Offen</h2><p>{E(p["offen"])}</p>' if p.get("offen") else ""}
</div><aside class="rand" style="position:static"><section><h2>Urheber</h2><p style="margin:0;font-size:14px">{urheber_html(p.get("urheber"))}</p></section>
{f"<section><h2>Gestützt auf</h2><ul>{bl}</ul></section>" if bl else ""}
<section><h2>Stelle</h2><p class="mono" style="margin:0;font-size:13px">{E(p["stelle"])}</p></section>
<section><a class="knopf" href="/beitraege/{E(p["id"])}.md">{ICON_MD}Als Markdown</a></section>
{f'<section class="melden"><h2>Mitreden</h2><p class="leise">Ein Beitrag ist ein Vorschlag. Einwände und Gegenvorschläge sind erwünscht.</p><a class="knopf" href="/mitmachen?beitrag={E(p["id"])}&amp;stelle={E(p["stelle"])}" data-melden="beitrag">Einwand oder Gegenvorschlag</a></section>' if RUECKKANAL else ''}</aside></div>'''
    schreibe(f'beitraege/{p["id"]}.html', seite(p['titel'], inhalt, url=f'/beitraege/{p["id"]}', md=f'/beitraege/{p["id"]}.md', aktiv='beitraege',
                                              beschreibung=f'{ART_ETIKETT.get(p.get("art"), "Beitrag")} zu {norm_label(p["ort"])}: ein Vorschlag mit Wortvergleich und Begründung, keine amtliche Fassung.',
                                              bild=p['id'] if os.path.exists(os.path.join(HIER, 'statisch', f'og-{p["id"]}.jpg')) else ''))
    if p.get('art') == 'aenderung':
        dl = '\n'.join(f'- {a}\n+ {n}' if a != n else f'  {a}' for a, n in zip(p['alt'].split('\n'), p['neu'].split('\n')))
    elif p.get('art') == 'streichung':
        dl = '\n'.join(f'- {a}' for a in p['alt'].split('\n'))
    else:
        dl = '\n'.join(f'  {a}' for a in p['alt'].split('\n'))
    u = p.get('urheber') or {}
    schreibe(f'beitraege/{p["id"]}.md', f'---\nid: {p["id"]}\nart: {p.get("art", "")}\nstelle: {p["stelle"]}\nsatz: {p.get("satz") or ""}\nstufe: {p.get("stufe", "")}\ndatum: {p.get("datum", "")}\n'
             f'urheber: {json.dumps(u, ensure_ascii=False)}\nbefunde: [{", ".join(b["id"] for b in bs)}]\n---\n\n# {p["titel"]}\n\nVorschlag, kein Befund.\n\n```diff\n{dl}\n```\n\n'
             + (f'## Änderungsbefehl (Entwurf)\n\n{befehl}\n\n' if befehl else '') + f'## Begründung\n\n{p.get("begruendung", "")}\n\n## Offen\n\n{p.get("offen", "")}\n')

# ------------------------------------------------------------ Law as Code (Lukas Kawerau, lean4germanlaw)
GII_LINK = {L['gii']: gid for gid, L in gesetze.items() if L.get('gii')}


def k_link(url):
    """Link aus Kaweraus Markdown: gesetze-im-internet -> eigene Norm, relative Pfade -> GitHub am Commit"""
    nid = kawerau.gii_norm(url, GII_LINK)
    if nid and nid in normen:
        return '/' + nid, False
    if url.startswith('../'):
        return K['blob'] + url[3:], True
    return url, url.startswith('http')


def k_md_html(md):
    def inline(t):
        t = E(t, quote=False)
        t = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', lambda m: (lambda u, ext: f'<a href="{E(u)}"{" rel=noopener" if ext else ""}>{m.group(1)}</a>')(*k_link(html.unescape(m.group(2)))), t)
        t = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', t)
        return re.sub(r'(?<![*\w])\*([^*]+)\*(?![*\w])', r'<em>\1</em>', t)
    out = []
    for blk in re.split(r'\n\s*\n', md.strip()):
        blk = blk.strip()
        if blk.startswith('### '):
            out.append(f'<h3>{inline(blk[4:])}</h3>')
        else:
            out.append(f'<p>{inline(blk)}</p>')
    return '\n'.join(out)


def k_md_text(md):
    return re.sub(r'\]\((https?://www\.gesetze-im-internet\.de/[^)]+|\.\./[^)]+)\)', lambda m: f']({k_link(m.group(1))[0]})', md)


if K:
    quelle_h = (f'<p class="herkunft-band">Alles auf dieser Seite stammt aus <a href="{E(K["repo"])}" rel="noopener">Lukas Kawerau, lean4germanlaw</a>, '
                f'Stand Commit <a class="mono" href="{E(K["repo"])}/tree/{E(K["commit"])}" rel="noopener">{E(K["commit"][:7])}</a>. Die Lean-Quellen liegen dort; hier stehen nur Abdeckung, Aussagen und Links.</p>')
    zeilen = []
    for g in K['gesetze']:
        L = gesetze.get(g['id'])
        if not L:
            continue
        stand = g['stand']
        zeilen.append(f'<tr><td><a href="/{E(g["id"])}">{E(L["abk"])}</a></td><td class="r">{zahl(g["mit_text"])}</td><td class="r">{zahl(g["mit_regeln"])}</td>'
                      f'<td class="r">{zahl(g["vollstaendig"]) if g["vollstaendig"] is not None else "–"}</td>'
                      f'<td class="r opt">{zahl(sum(v for k_, v in g["aussagen"].items()))}</td>'
                      f'<td class="opt"><a href="{E(g["bericht"])}" rel="noopener">Bericht</a> · <a href="{E(g["inventur"])}" rel="noopener">Inventur</a></td></tr>')
    lk_zeilen = ''.join(f'<tr><td><a class="code k-L" href="/lean/{lk["id"]}">{lk["id"]}</a></td><td><a href="/lean/{lk["id"]}">{E(lk["titel"])}</a></td>'
                        f'<td>{", ".join(f"<a href=/{E(x)}>{E(norm_label(x))}</a>" for x in lk["normen"] if x in normen)}</td></tr>' for lk in K['befunde'])
    beispiele = [x for x in ('bund/stgb/242', 'bund/bgb/823', 'bund/bgb/1517', 'bund/hgb/1', 'bund/estg/1') if x in LEAN and x in normen]
    inhalt = f'''{pfad_html([("/", "de"), (None, "lean")])}
<h1>Law as Code</h1>
<p class="untertitel">Gesetze als ausführbare Regeln in Lean: Jede erfasste Aussage einer Norm hat eine Regel, die an Fällen geprüft wird. Das ist Stufe L3, die das Archiv selbst nicht baut. Hier zeigt es den Stand des Nachbarprojekts an jeder Norm.</p>
{quelle_h}
<div class="kennzahlen">
<div class="kennzahl"><b>{zahl(lean_zahlen["normen"])}</b><span>Normen mit Lean-Regeln</span></div>
<div class="kennzahl"><b>{zahl(lean_zahlen["vollstaendig"])}</b><span>davon vollständig erfasst</span></div>
<div class="kennzahl"><b>{zahl(lean_zahlen["aussagen"])}</b><span>Aussagen, {zahl(lean_zahlen["modelliert"])} modelliert</span></div>
<div class="kennzahl"><b>{len(K["befunde"])}</b><span>Auffälligkeiten</span></div>
</div>
<h2>Abdeckung je Gesetz</h2>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Gesetz</th><th class="r">mit Text</th><th class="r">mit Regeln</th><th class="r">vollständig</th><th class="r opt">Aussagen</th><th class="opt">bei Kawerau</th></tr></thead><tbody>{"".join(zeilen)}</tbody></table></div>
<p class="leise" style="font-size:13.5px">„Vollständig“ heißt: Jede Aussage der Norm ist inventarisiert und modelliert. Beim Steuerrecht zählt Kawerau Regeln je Absatz, nicht Aussagen.</p>
<h2 id="auffaelligkeiten">Auffälligkeiten</h2>
<p class="untertitel" style="margin-top:-6px">Stellen, an denen die Formalisierung auf Widersprüche, falsche Verweise oder Lücken gestoßen ist. Eine eigene Befundart neben den Fehlercodes des Archivs.</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Nr.</th><th>Auffälligkeit</th><th>Norm</th></tr></thead><tbody>{lk_zeilen}</tbody></table></div>
<h2>Beispiele</h2>
<p>{" · ".join(f'<a href="/{E(x)}#lean">{E(norm_label(x))}</a>' for x in beispiele)}</p>'''
    schreibe('lean/index.html', seite('Law as Code', inhalt, url='/lean', md='/lean.md', aktiv='lean', beschreibung='Gesetze als ausführbare Regeln in Lean: Abdeckung je Norm und Auffälligkeiten aus lean4germanlaw von Lukas Kawerau'))
    schreibe('lean.md', f'''# Law as Code

Quelle: Lukas Kawerau, lean4germanlaw ({K["repo"]}), Commit {K["commit"]}. Lean-Quellen liegen dort, hier nur Abdeckung, Aussagen und Links.

{lean_zahlen["normen"]} Normen mit Lean-Regeln, davon {lean_zahlen["vollstaendig"]} vollständig erfasst; {lean_zahlen["aussagen"]} Aussagen, {lean_zahlen["modelliert"]} modelliert.

## Abdeckung je Gesetz

''' + '\n'.join(f'- [{gesetze[g["id"]]["abk"]}]({g["id"]}.md): {g["mit_text"]} mit Text, {g["mit_regeln"]} mit Regeln, vollständig {g["vollstaendig"] if g["vollstaendig"] is not None else "–"} ({g["bericht"]})' for g in K['gesetze'] if g['id'] in gesetze)
        + '\n\n## Auffälligkeiten\n\n' + '\n'.join(f'- [{lk["id"]}](lean/{lk["id"]}.md) {lk["titel"]} ({", ".join(lk["normen"])})' for lk in K['befunde']) + '\n')
    for lk in K['befunde']:
        nl = ''.join(f'<li><a href="/{E(x)}">{E(norm_label(x))}</a> <span class="ziel-titel">{E(normen[x][1].get("titel") or "")}</span></li>' for x in lk['normen'] if x in normen)
        el = ''.join(f'<li><a href="/{E(x)}">{E(norm_label(x))}</a></li>' for x in lk['erwaehnt'] if x in normen and x not in lk['normen'])
        inhalt = f'''{pfad_html([("/", "de"), ("/lean", "lean"), (None, lk["id"])])}
<div class="befund-raster"><div>
<h1><span class="code k-L" style="font-size:.55em;vertical-align:.3em">{lk["id"]}</span> {E(lk["titel"])}</h1>
<p class="untertitel">Auffälligkeit aus der Formalisierung · <a href="{E(lk["url"])}" rel="noopener">Lukas Kawerau, lean4germanlaw</a></p>
<div class="prosa kawerau-text">{k_md_html(lk["markdown"])}</div>
</div>
<aside class="rand"><section><h2>Betroffene Norm</h2><ul>{nl}</ul></section>
{f"<section><h2>Ebenfalls genannt</h2><ul>{el}</ul></section>" if el else ""}
<section><h2>Herkunft</h2><p class="leise" style="margin:0;font-size:13.5px">Text von Lukas Kawerau aus <a href="{E(lk["url"])}" rel="noopener">docs/rechtsbefunde.md</a>, Commit <span class="mono">{E(K["commit"][:7])}</span>. Links auf gesetze-im-internet.de führen hier auf die Normseiten des Archivs, Links auf Quellen und Lean-Dateien in sein Repo.</p></section>
<section><a class="knopf" href="/lean/{lk["id"]}.md">{ICON_MD}Als Markdown</a></section></aside>
</div>'''
        schreibe(f'lean/{lk["id"]}.html', seite(f'{lk["id"]} {lk["titel"]}', inhalt, url=f'/lean/{lk["id"]}', md=f'/lean/{lk["id"]}.md', aktiv='lean'))
        schreibe(f'lean/{lk["id"]}.md', f'---\nid: {lk["id"]}\nart: auffaelligkeit\nnormen: [{", ".join(lk["normen"])}]\nquelle: {lk["url"]}\nurheber: Lukas Kawerau, lean4germanlaw\n---\n\n# {lk["titel"]}\n\n{k_md_text(lk["markdown"])}\n')

# ------------------------------------------------------------ Verflechtung
top_zit = sorted(zitiert.items(), key=lambda x: -len(x[1]))[:25]
top_raus = sorted(((n['id'], len({v.get('ziel') for v in n.get('verweise', []) if v.get('ziel') in normen})) for L in gesetze.values() for n in L['normen']), key=lambda x: -x[1])[:25]
g_kanten = collections.defaultdict(set)
for L in gesetze.values():
    for n in L['normen']:
        for v in n.get('verweise', []):
            z = v.get('ziel')
            if z in normen and gesetz_von(z) != L['id']:
                g_kanten[L['id']].add(gesetz_von(z))
gegenseitig = sum(1 for a, zs in g_kanten.items() for b in zs if a < b and a in g_kanten.get(b, ()))
top_abh = sorted(g_kanten.items(), key=lambda x: -len(x[1]))[:15]
lang = sorted(((n['id'], sum(len(a['text'].split()) for a in n['absaetze'])) for L in gesetze.values() for n in L['normen']), key=lambda x: -x[1])[:15]


def tz(rows, kopf):
    return f'<div class="tab-huelle"><table class="tabelle"><thead><tr><th>{kopf[0]}</th><th class="opt">Titel</th><th class="r">{kopf[1]}</th></tr></thead><tbody>{"".join(rows)}</tbody></table></div>'


r1 = [f'<tr><td><a href="/{E(i)}">{E(norm_label(i))}</a></td><td class="opt leise">{E(normen[i][1].get("titel") or "")}</td><td class="r">{zahl(len(s))}</td></tr>' for i, s in top_zit]
r2 = [f'<tr><td><a href="/{E(i)}">{E(norm_label(i))}</a></td><td class="opt leise">{E(normen[i][1].get("titel") or "")}</td><td class="r">{zahl(k)}</td></tr>' for i, k in top_raus]
r3 = [f'<tr><td><a href="/{E(g)}">{E(gesetze[g]["abk"])}</a></td><td class="opt leise">{E(gesetze[g]["titel"])}</td><td class="r">{zahl(len(s))}</td></tr>' for g, s in top_abh]
r4 = [f'<tr><td><a href="/{E(i)}">{E(norm_label(i))}</a></td><td class="opt leise">{E(normen[i][1].get("titel") or "")}</td><td class="r">{zahl(k)}</td></tr>' for i, k in lang]
inhalt = f'''{pfad_html([("/", "de"), (None, "verflechtung")])}
<h1>Verflechtung</h1>
<p class="untertitel">Das Recht als Abhängigkeitsgraph: {zahl(verweise_gesamt)} erkannte Verweise, {zahl(sum(len(s) for s in g_kanten.values()))} Abhängigkeiten zwischen Gesetzen, {zahl(gegenseitig)} Gesetzespaare verweisen gegenseitig aufeinander.</p>
<div class="einstiege" style="grid-template-columns:repeat(2,minmax(0,1fr));align-items:start">
<section><h2>Am meisten zitiert</h2>{tz(r1, ("Norm", "zitiert von"))}</section>
<section><h2>Die meisten Abhängigkeiten</h2>{tz(r2, ("Norm", "verweist auf"))}</section>
<section><h2>Gesetze mit den meisten Abhängigkeiten</h2>{tz(r3, ("Gesetz", "Gesetze"))}</section>
<section><h2>Längste Normen</h2>{tz(r4, ("Norm", "Wörter"))}</section>
</div>'''
schreibe('verflechtung.html', seite('Verflechtung', inhalt, url='/verflechtung', md='/verflechtung.md', aktiv='verflechtung',
                                   beschreibung='Wie die Gesetze und Verordnungen des Bundes aufeinander verweisen.'))
schreibe('verflechtung.md', '# Verflechtung\n\n## Am meisten zitiert\n\n' + '\n'.join(f'- [{norm_label(i)}]({i}.md): {len(s)}' for i, s in top_zit)
         + '\n\n## Die meisten Abhängigkeiten\n\n' + '\n'.join(f'- [{norm_label(i)}]({i}.md): {k}' for i, k in top_raus)
         + '\n\n## Längste Normen\n\n' + '\n'.join(f'- [{norm_label(i)}]({i}.md): {k} Wörter' for i, k in lang) + '\n')

# ------------------------------------------------------------ Methode, Impressum
methode = f'''<h1>Methode und Grenzen</h1>
<p class="untertitel">Wie das Archiv entsteht, was geprüft wird und was nicht.</p>
<div class="prosa">
<h2>Quelle</h2>
<p>Der Bundestext ist die nichtamtliche Konsolidierung von <a href="https://www.gesetze-im-internet.de/">gesetze-im-internet.de</a> (Bundesministerium der Justiz und juris), täglich als XML abgerufen. Amtlich ist allein die Verkündung im Bundesgesetzblatt. Fehler können auch in der Konsolidierung liegen; das wird je Befund vermerkt. Jede Seite verlinkt die Fundstelle.</p>
<h2>Was geprüft wird</h2>
<ul>
<li>Verweise: Jede Paragrafen- und Artikelangabe wird erkannt, dem Zielgesetz zugeordnet und gegen dessen Bestand geprüft (weggefallen, nicht vorhanden, Gesetz nicht im Bestand).</li>
<li>Text: unmögliche Kalendertage, doppelte Wörter, doppelte Zählung.</li>
<li>Altlasten: alte Währung, alte Behörden und Staaten, abgelaufene Fristen, alte Rechtschreibung.</li>
<li>Verflechtung: Verweisketten, Zyklen, Riesennormen.</li>
<li>Größen und Grenzen: leere Intervalle, wechselnde Vergleichszeichen beim selben Schwellenwert.</li>
</ul>
<h2 id="stufen">Prüfstufen L0 bis L4</h2>
<p>Das Archiv ist ein Linker und Lint für Gesetze: Es löst Verweise auf und prüft den Text auf maschinell erkennbare Fehler. Es formalisiert das Recht nicht selbst. Jeder Befund nennt seine Stufe.</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Stufe</th><th>Was geprüft wird</th><th>Hier</th></tr></thead><tbody>
<tr><td class="mono">L0</td><td>Quelltext und Herkunft</td><td>Konsolidierung von gesetze-im-internet.de; bei bestätigten Funden Abgleich mit dem Bundesgesetzblatt</td></tr>
<tr><td class="mono">L1</td><td>Gliederung und Verweise: Das Ziel existiert und gilt</td><td>ja</td></tr>
<tr><td class="mono">L2</td><td>Beträge, Daten, Vergleichszeichen, Definitionen</td><td>ja</td></tr>
<tr><td class="mono">L3</td><td>ausführbare Regeln</td><td>{'nicht hier; angezeigt werden die Lean-Regeln von Lukas Kawerau (<a href="/lean">Law as Code</a>)' if K else 'nicht in dieser Fassung'}</td></tr>
<tr><td class="mono">L4</td><td>Tatsachen, Wertung, rechtliches Gewicht</td><td>nie Maschine; vermessen wird nur, wo das Recht dorthin delegiert (<a href="/auslegung">Auslegung</a>)</td></tr>
</tbody></table></div>
<p>Gearbeitet wird auf L0 bis L2. Jeder Befund nennt außerdem seine Herkunft: ungeprüft, steht so im Bundesgesetzblatt, oder nur in der Konsolidierung.</p>
<h2 id="stellen">Stellen</h2>
<p>Jeder Absatz hat einen festen Schlüssel und damit eine eigene Adresse: <code>bund/bgb/823/abs1</code> für Absatz 1, <code>t1</code> für einen Absatz ohne Nummer, <code>abs1-nr2</code> und <code>abs1-nr2-a</code> für Nummern und Buchstaben einer Aufzählung. Befunde, Verweise, Lean-Aussagen und Beiträge hängen an der Stelle. Sätze werden noch nicht adressiert, weil die Quelle sie nicht auszeichnet. Der Schlüssel folgt der amtlichen Zählung; ändert ein Gesetz die Zählung, ändert sich die Adresse mit.</p>
<h2>Stufen eines Befunds</h2>
<ul>
<li><span class="stufe stufe-kandidat">Kandidat</span> maschinell gefunden, nicht gelesen. Viele Kandidaten sind Lesefehler des Parsers oder gewollt historische Verweise.</li>
<li><span class="stufe stufe-gelesen">gelesen</span> einmal am amtlichen Text gelesen.</li>
<li><span class="stufe stufe-bestaetigt">bestätigt</span> zweimal gelesen, die zweite Lesung von einer anderen Modellfamilie. Nur das gilt öffentlich als Fehler.</li>
<li><span class="stufe stufe-verworfen">verworfen</span> gelesen und kein Fehler. Zurückgezogene Funde stehen <a href="/fehler/zurueckgezogen">öffentlich mit Grund</a>.</li>
</ul>
<h2 id="pflichten">Pflichteninventar</h2>
<p>Eine Lesung durch ein Sprachmodell hat im Bundesrecht 196.807 Zeilen mit Pflichten und Verfahrensschritten gefunden. In einer fremden Stichprobe (120 Zufallszeilen, Gemini 4 Neon) hielten zwei von drei als klare Pflicht stand, jede siebte nicht. 626 Zeilen nennen eine Frist, die seit 2015 oder länger abgelaufen ist. Das sind Kandidaten für die Rechtsbereinigung, keine Streichliste: Eine abgelaufene Frist kann weiter Rechtsfolgen tragen. Die Einzelzeilen stehen nicht auf dieser Seite; erste Vorschläge daraus stehen unter <a href="/beitraege">Beiträge</a> (<a href="/beitraege/P0005">P0005</a>, <a href="/beitraege/P0006">P0006</a>). Zählung und Verfahren: <a href="https://github.com/MathiasHeinke/rechtslint/blob/main/pruefungen/pflichten/bund/uebersicht.md" rel="noopener">Übersicht im Repository</a>.</p>
<h2>Was nicht geprüft wird</h2>
<ul>
<li>Ob eine Norm nötig, gerecht oder zeitgemäß ist. Solche Urteile stehen nur unter <a href="/beitraege">Beiträge</a>, getrennt von den Befunden.</li>
<li>Widersprüche zwischen Normen. Sie lassen sich nicht maschinell beweisen.</li>
<li>Wie ein unbestimmter Rechtsbegriff auszulegen oder ein Ermessen auszuüben ist. Das bleibt Behörden und Gerichten; das Archiv zählt nur, wo es vorkommt.</li>
<li>Ob ein toter Verweis ein Rechtsfehler ist. Übergangsrecht verweist oft absichtlich auf altes Recht, Überleitungsklauseln retten viele Verweise.</li>
</ul>
<h2>Kein Rechtsrat</h2>
<p>Das Archiv ist keine amtliche Liste und ersetzt keine rechtliche Beratung.</p>
<h2>Für Agenten</h2>
<p>Jede Seite gibt es als Markdown unter derselben Adresse mit <code>.md</code>, etwa <a href="/bund/bgb/823.md"><code>/bund/bgb/823.md</code></a>. Je Ebene liegt ein Verzeichnis als JSON (<a href="/bund/index.json"><code>/bund/index.json</code></a>), je Gesetz eines unter <code>/bund/&lt;gesetz&gt;/index.json</code>. Aufbau und Adressschema: <a href="/llms.txt"><code>/llms.txt</code></a>.</p>
<h2>Karte</h2>
<p>Ländergrenzen nach Natural Earth (gemeinfrei), vereinfacht.</p>
</div>'''
schreibe('methode.html', seite('Methode und Grenzen', pfad_html([("/", "de"), (None, "methode")]) + methode, url='/methode', md='/methode.md', aktiv='methode', breit=False,
                                beschreibung='Wie das Archiv entsteht, was Linker und Lint prüfen, was die Stufen Kandidat, gelesen, bestätigt und verworfen bedeuten und wo die Grenzen liegen.'))
schreibe('methode.md', re.sub(r'<[^>]+>', '', methode.replace('<h1>', '# ').replace('<h2>', '\n## ').replace('<li>', '- ').replace('</p>', '\n').replace('&lt;', '<').replace('&gt;', '>')))
# ============================================================ Mitmachen: der Rückkanal
# Sammelstelle sind die Issues des öffentlichen Repos; jeder Weg führt dorthin. Die Formulare liegen in .github/ISSUE_TEMPLATE,
# ihre Feld-ids sind die Namen in den Adressen (issue_url hier, melde() in statisch/app.js).
# Der Abschnitt #ohne-konto ist der Platz für ein Formular ohne Konto: Es tritt an die Stelle des E-Mail-Wegs, sobald es einen Endpunkt gibt.
WEGE = [
    ('befund-melden', 'Fehler im Recht gefunden', 'Ein Verweis ins Leere, ein Datum, das es nicht gibt, eine Zählung mit Lücke. Stelle nennen, Beleg dazu.', 'Fehler melden'),
    ('befund-falsch', 'Ein Befund stimmt nicht', 'Die Maschine irrt. Wer einen Falschtreffer zeigt, hilft am meisten: Hält der Einwand, wird der Befund öffentlich zurückgezogen.', 'Einwand melden'),
    ('aenderungsvorschlag', 'Eine Stelle besser fassen', 'Streichen, ändern, kommentieren, mit altem und neuem Wortlaut. Daraus wird ein Beitrag mit Wortvergleich und Änderungsbefehl, auf Wunsch mit Namen.', 'Änderung vorschlagen'),
    ('idee', 'Seite, Regel oder Werkzeug verbessern', 'Eine Prüfregel, die fehlt. Eine Ansicht, die man braucht. Ein Land, dessen Texte frei verwendbar sind.', 'Idee einreichen'),
]
mit = f"""{pfad_html([("/", "de"), (None, "mitmachen")])}
<h1>Mitmachen</h1>
<p class="untertitel">Recht ist der Quellcode des Staates, und Quellcode wird besser, wenn viele hinsehen. Wer etwas findet, sagt es hier. Jede Einreichung landet öffentlich im Repository und bekommt eine Antwort.</p>
<p class="band" id="vorbefuellt" hidden></p>
<div class="einstiege zwei">
{"".join(f'<a class="einstieg" href="{E(issue_url(v))}" data-vorlage="{v}" rel="noopener"><h3>{E(t)}</h3><p>{E(x)}</p><span class="knopf">{E(k)} →</span></a>' for v, t, x, k in WEGE)}
</div>
<div class="prosa">
<h2>Was dann passiert</h2>
<ol>
<li><strong>Eingang.</strong> Die Einreichung steht als Issue im Repository, für alle lesbar.</li>
<li><strong>Gesichtet.</strong> Jemand liest sie am Text. Ein gemeldeter Fehler durchläuft dieselben Stufen wie jeder Befund: Als Fehler gilt erst, was zwei Lesungen übersteht.</li>
<li><strong>Übernommen oder abgelehnt.</strong> Ein übernommener Vorschlag erscheint unter <a href="/beitraege">Beiträge</a>, auf Wunsch mit Namen. Eine Ablehnung nennt ihren Grund.</li>
</ol>
<section id="ohne-konto">
<h2>Ohne GitHub-Konto</h2>
<p>Eine E-Mail genügt: <a href="mailto:{E(KONTAKT)}?subject={urllib.parse.quote("Einreichung offenes Recht")}" data-mail>{E(KONTAKT)}</a>. Stelle und Beleg nennen. Veröffentlicht wird daraus nur, was die Absenderin oder der Absender freigibt.</p>
</section>
<h2>Für Agenten</h2>
<p>{f'Der MCP-Server <span class="mono">{E(MCP_URL)}</span> liest das Archiv, er schreibt nicht. ' if MCP_URL else ''}Wer mit einem Agenten arbeitet, reicht dessen Fund über dieselben Formulare ein und nennt Modell und Auftraggeber. Alle Daten gibt es auch als <a href="/api">JSON</a> und <a href="/llms.txt">Markdown</a>.</p>
<h2>Quelltext</h2>
<p>Werkzeug, Regeln und diese Seite stehen unter der Apache-Lizenz 2.0 im Repository <a href="{E(REPO)}" rel="noopener">{E(REPO.removeprefix("https://"))}</a>. Einreichungen stehen unter derselben Lizenz. Das Archiv gibt keinen Rechtsrat; es beantwortet keine Fragen zum Einzelfall.</p>
</div>"""
if RUECKKANAL:
    schreibe('mitmachen.html', seite('Mitmachen', mit, url='/mitmachen', aktiv='mitmachen', breit=False,
                                     beschreibung='Fehler im Recht melden, einem Befund widersprechen, eine Stelle besser fassen: vier Wege, alle öffentlich im Repository.'))

imp = '''<h1>Impressum</h1>
<div class="prosa">
<h2>Angaben nach § 5 DDG</h2>
<p>FYN Labs LLC<br>1209 Mountain Road Pl NE, Ste N<br>Albuquerque, NM 87110<br>Vereinigte Staaten von Amerika</p>
<h2>Vertreten durch</h2>
<p>Mathias Heinke, Managing Member</p>
<h2>Kontakt</h2>
<p>E-Mail: <a href="mailto:kontakt@offenesrecht.de">kontakt@offenesrecht.de</a></p>
<h2>Registereintrag</h2>
<p>Eingetragen als Domestic Limited Liability Company im Bundesstaat New Mexico, USA.<br>New Mexico Entity ID: 0008081975<br>Register: New Mexico Secretary of State</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>Mathias Heinke, Anschrift wie oben.</p>
<h2>Gesetzestexte</h2>
<p>Die Gesetzestexte stammen aus der nichtamtlichen Konsolidierung von gesetze-im-internet.de. Amtlich ist allein die Verkündung im Bundesgesetzblatt. Befunde und Beiträge sind maschinell erzeugt oder geprüft und ersetzen keine rechtliche Beratung. Law as Code stammt aus <a href="https://github.com/lukaskawerau/lean4germanlaw">lean4germanlaw</a> von Lukas Kawerau.</p>
<h2 id="datenschutz">Datenschutz</h2>
<p>Verantwortlich ist die FYN Labs LLC (Anschrift oben, <a href="mailto:kontakt@offenesrecht.de">kontakt@offenesrecht.de</a>).</p>
<p>Diese Seite setzt keine Cookies, nutzt keine Analyse- oder Trackingdienste und lädt keine Schriften oder Skripte von fremden Servern. Es gibt keine Konten und keine Formulare.</p>
<p>Die Seite liegt bei Vercel Inc., 440 N Barranca Ave #4133, Covina, CA 91723, USA. Beim Aufruf verarbeitet Vercel technisch nötige Daten wie IP-Adresse, Zeitpunkt, aufgerufene Adresse und Browserkennung, um die Seite auszuliefern und vor Missbrauch zu schützen. Rechtsgrundlage ist Art. 6 Abs. 1 lit. f DSGVO; das berechtigte Interesse liegt im sicheren Betrieb der Seite. Die Übermittlung in die USA stützt sich auf das EU-US Data Privacy Framework, dem Vercel beigetreten ist, und auf Standardvertragsklauseln.</p>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht auf Beschwerde bei einer Datenschutzaufsichtsbehörde.</p>
</div>'''
if RUECKKANAL:
    imp = imp.replace('Es gibt keine Konten und keine Formulare.', 'Es gibt keine Konten und keine eigenen Formulare. Einreichungen laufen über GitHub, dort gelten die Bedingungen von GitHub, oder per E-Mail; E-Mails verarbeiten wir nur, um die Einreichung zu bearbeiten und zu beantworten.')
schreibe('impressum.html', seite('Impressum', pfad_html([("/", "de"), (None, "impressum")]) + imp, url='/impressum', breit=False))

# ------------------------------------------------------------ Lese-API /api/v1 (statische JSON-Dateien)
API = '/api/v1'
api_gesetze = [{'id': gid, 'ebene': L['_ebene'], 'abk': L['abk'], 'titel': L['titel'], 'normen': len(L['normen']), 'befunde': bef_gesetz_n.get(gid, 0),
                'lean': sum(1 for n in L['normen'] if (LEAN.get(n['id']) or {}).get('stand') not in (None, 'ohne')), 'api': f'{API}/{gid}.json'}
               for gid, L in sorted(gesetze.items())]
schreibe('api/v1/gesetze.json', json.dumps({'gesetze': api_gesetze}, ensure_ascii=False, separators=(',', ':')))
for c in sorted({b['code'] for b in befunde}):
    schreibe(f'api/v1/befunde/{c}.json', json.dumps({'code': c, 'titel': CODES.get(c, (c,))[0], 'messgroesse': c in MESSGROESSE or c.startswith('F'), 'befunde': [
        {k: b.get(k) for k in ('id', 'ort', 'absatz', 'stufe', 'zitat', 'ziel', 'herkunft', 'zweitfund') if b.get(k) is not None or k != 'zweitfund'} | {'stelle': (b['ort'] + '/' + st) if (st := stelle_fuer_absatz(normen[b['ort']][1], b.get('absatz')) if b['ort'] in normen else None) else b['ort'], 'pruefstufe': pruefstufe(b)}
        for b in befunde if b['code'] == c]}, ensure_ascii=False, separators=(',', ':')))
code_liste = {c: {'titel': CODES.get(c, (c,))[0], 'anzahl': sum(code_stufe[c].values()), 'stufen': dict(code_stufe[c]), 'api': f'{API}/befunde/{c}.json'} for c in sorted(code_stufe)}
schreibe('api/v1/befunde/index.json', json.dumps({'codes': code_liste, 'zurueckgezogen': zurueckgezogen}, ensure_ascii=False, separators=(',', ':')))
if K:
    schreibe('api/v1/lean.json', json.dumps({
        'quelle': {'name': K['name'], 'projekt': K['projekt'], 'repo': K['repo'], 'commit': K['commit']},
        'gesetze': K['gesetze'], 'zahlen': lean_zahlen,
        'normen': {nid: {'stand': v['stand'], 'aussagen': len(v['aussagen']), 'regeln': v.get('regeln'), 'api': f'{API}/{nid}.json'} for nid, v in sorted(LEAN.items()) if nid in normen},
        'befunde': [{'id': lk['id'], 'titel': lk['titel'], 'normen': lk['normen'], 'erwaehnt': lk['erwaehnt'], 'url': f'/lean/{lk["id"]}', 'quelle': lk['url'], 'markdown': k_md_text(lk['markdown'])} for lk in K['befunde']]},
        ensure_ascii=False, separators=(',', ':')))
schreibe('api/v1/beitraege.json', json.dumps({'beitraege': [{k: v for k, v in p.items() if not k.startswith('_') and k not in ('ort', 'schluessel')}
                                                            | {'norm': p['ort'], 'schluessel': p['schluessel'] or None, 'aenderungsbefehl': p.get('_befehl') or None, 'url': f'/beitraege/{p["id"]}'} for p in patches]},
                                              ensure_ascii=False, indent=1))
api_index = {
    'name': NAME, 'version': 'v1', 'stand': time.strftime('%Y-%m-%d'),
    'hinweis': 'Text: nichtamtliche Konsolidierung von gesetze-im-internet.de; amtlich ist das Bundesgesetzblatt. Kein Rechtsrat.',
    'endpunkte': {
        'gesetze': f'{API}/gesetze.json', 'gesetz': f'{API}/<ebene>/<gesetz>.json', 'norm': f'{API}/<ebene>/<gesetz>/<norm>.json',
        'befunde': f'{API}/befunde/index.json', 'befunde_je_code': f'{API}/befunde/<code>.json', 'beitraege': f'{API}/beitraege.json',
        **({'lean': f'{API}/lean.json'} if K else {})},
    'beispiele': [f'{API}/bund/bgb.json', f'{API}/bund/bgb/823.json', f'{API}/bund/stgb/242.json', f'{API}/befunde/T01.json'],
    'stellen': 'Jeder Absatz hat einen festen Schlüssel: abs<nr> bei nummerierten Absätzen, t<n> sonst; Aufzählungen darin <absatz>-nr<n>, Buchstaben <absatz>-nr<n>-<b>. Adresse: <norm>/<schluessel>, im Browser /<norm>#<schluessel>.',
    'mcp': {'http': MCP_URL, 'lokal': 'python3 -I site/mcp/server.py (stdio)', 'werkzeuge': ['search_laws', 'get_law', 'get_norm', 'list_findings', 'find_references', 'lean_get', 'lean_coverage']},
}
schreibe('api/v1/index.json', json.dumps(api_index, ensure_ascii=False, indent=1))

api_html = f'''<h1>API</h1>
<p class="untertitel">Alles, was die Seiten zeigen, gibt es als statische JSON-Dateien. Nur lesend, ohne Schlüssel und ohne Anmeldung. Dazu ein MCP-Server für Agenten.</p>
<div class="prosa">
<h2>Einstieg</h2>
<p><a href="{API}/index.json"><code>{API}/index.json</code></a> listet alle Endpunkte. Jede Datei ist eine einfache Datei; es gibt keine Abfrageparameter.</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Datei</th><th>Inhalt</th></tr></thead><tbody>
<tr><td class="mono"><a href="{API}/gesetze.json">{API}/gesetze.json</a></td><td>alle Gesetze und Verordnungen mit Normenzahl, Befunden und Lean-Stand</td></tr>
<tr><td class="mono"><a href="{API}/bund/bgb.json">{API}/bund/bgb.json</a></td><td>ein Gesetz: Gliederung und alle Normen mit ihren Stellenschlüsseln</td></tr>
<tr><td class="mono"><a href="{API}/bund/bgb/823.json">{API}/bund/bgb/823.json</a></td><td>eine Norm: Stellen mit Text, aus- und eingehenden Verweisen je Stelle, Befunden, Lean-Aussagen und Beiträgen</td></tr>
<tr><td class="mono"><a href="{API}/befunde/index.json">{API}/befunde/index.json</a></td><td>Befunde nach Code und Stufe; je Code <code>{API}/befunde/&lt;code&gt;.json</code></td></tr>
<tr><td class="mono"><a href="{API}/beitraege.json">{API}/beitraege.json</a></td><td>Beiträge mit Stelle, Wortlaut alt und neu, Begründung, Urheber und Änderungsbefehl</td></tr>
{f'<tr><td class="mono"><a href="{API}/lean.json">{API}/lean.json</a></td><td>Law as Code: Abdeckung je Gesetz und Norm, Auffälligkeiten (Lukas Kawerau, lean4germanlaw)</td></tr>' if K else ''}
</tbody></table></div>
<h2 id="stellen">Stellen</h2>
<p>Jeder Absatz hat einen festen Schlüssel: <code>abs1</code>, <code>abs2a</code> bei nummerierten Absätzen, <code>t1</code> bei Absätzen ohne Nummer. Aufzählungen darin heißen <code>abs1-nr2</code>, Buchstaben <code>abs1-nr2-a</code>. Die Adresse einer Stelle ist Norm und Schlüssel, etwa <code>bund/bgb/823/abs1</code>; im Browser führt <a href="/bund/bgb/823#abs1"><code>/bund/bgb/823#abs1</code></a> dorthin. Sätze trägt der Datenvertrag noch nicht.</p>
<p>In der Normdatei steht je Stelle: <code>text</code>, <code>nummern</code>, <code>verweise_aus</code> (mit Ziel und Zielstelle, wo der Verweis einen Absatz nennt), <code>verweise_ein</code> (Verweise, die genau diese Stelle treffen), <code>befunde</code>, <code>lean</code> und <code>beitraege</code>. Verweise auf die Norm ohne Absatzangabe stehen in <code>verweise_ein_norm</code>.</p>
<h2>Beispiel</h2>
<pre>curl -s https://&lt;adresse&gt;{API}/bund/stgb/242.json | python3 -m json.tool</pre>
<h2 id="mcp">MCP-Server</h2>
{f'''<p>Öffentlich über HTTP, ohne Anmeldung, nur lesend (Streamable HTTP):</p>
<pre>{E(MCP_URL)}</pre>
<p>In Claude Code etwa: <code>claude mcp add --transport http offenes-recht {E(MCP_URL)}</code>. Er liest nur die Dateien unter <code>/api/v1/</code>.</p>''' if MCP_URL else ''}
<p>Ein lokaler MCP-Server für Agenten liest dieselben Daten direkt aus dem Projekt (stdio, nur Python-Standardbibliothek, nur lesend):</p>
<pre>python3 -I site/mcp/server.py</pre>
<p>Werkzeuge: <code>search_laws</code>, <code>get_law</code>, <code>get_norm</code>, <code>list_findings</code>, <code>find_references</code>, <code>lean_get</code>, <code>lean_coverage</code>.</p>
<h2>Grenzen</h2>
<p>Die API liest nur. Kommentieren, Ändern und Bewerten mit Konto kommen in der nächsten Stufe. Der Text ist die nichtamtliche Konsolidierung; amtlich ist das Bundesgesetzblatt.</p>
</div>'''
schreibe('api.html', seite('API', pfad_html([("/", "de"), (None, "api")]) + api_html, url='/api', md='/api.md', aktiv='api', breit=False,
                            beschreibung='Jede Seite als Markdown und JSON unter derselben Adresse, dazu ein MCP-Server für Agenten: Adressschema und Beispiele.'))
schreibe('api.md', html.unescape(re.sub(r'<[^>]+>', '', api_html.replace('<h1>', '# ').replace('<h2', '\n## <h2').replace('<tr>', '\n- ').replace('</td><td>', ': ').replace('</p>', '\n').replace('<pre>', '\n```\n').replace('</pre>', '\n```\n'))))

# ------------------------------------------------------------ Agenten, Auslieferung
schreibe('llms.txt', f'''# {NAME}

> Lesearchiv des geltenden deutschen Rechts. Jede Norm mit Text, verlinkten Verweisen und Befunden nach Fehlercode. Text: nichtamtliche Konsolidierung von gesetze-im-internet.de; amtlich ist das Bundesgesetzblatt. Kein Rechtsrat.

## Adressschema

- Kennungen sind Pfade: `<ebene>/<gesetz>/<norm>`, z. B. `bund/bgb/823`, `bund/gg/art-20`, `bund/sgb-8/60`.
- HTML: `/<kennung>`, Markdown: `/<kennung>.md`. Gilt für Ebene (`/bund.md`), Gesetz (`/bund/bgb.md`) und Norm (`/bund/bgb/823.md`).
- Verzeichnis je Ebene: `/bund/index.json` (alle Gesetze mit Kennzahlen); je Gesetz: `/bund/<gesetz>/index.json` (alle Normen).
- Befunde: `/fehler/<code>` (Liste), `/fehler/<id>` (einzeln), jeweils auch `.md`. Codes: {", ".join(c for c in CODES if c not in MESSGROESSE)}. Zurückgezogene Befunde: `/fehler/zurueckgezogen`.
- Messgrößen (keine Fehler): `/auslegung/<code>`, `/auslegung/<id>`. Codes: {", ".join(sorted(MESSGROESSE))}.
- Jeder Befund nennt Prüfstufe (L0 Quelltext, L1 Verweise, L2 Beträge und Daten, L4 Wertung) und Herkunft (ungeprueft, gesetzblatt, konsolidierung).
- Stufen: kandidat (maschinell), gelesen, bestaetigt (zwei Lesungen, zweite aus anderer Modellfamilie), verworfen. Als Fehler gilt nur bestaetigt.
- Stellen: jeder Absatz hat einen Schlüssel (`abs1`, `abs2a`, `t1` ohne Nummer; Aufzählung `abs1-nr2`, `abs1-nr2-a`). Adresse `<kennung>/<schluessel>`, im Browser `/<kennung>#<schluessel>`.
- Beiträge (Kommentar, Änderung, Streichung; Urteile, keine Befunde): `/beitraege`, `/beitraege/<id>`, mit Wortvergleich und Änderungsbefehl.
{'- Law as Code: `/lean` (Abdeckung in Lean je Norm und Auffälligkeiten aus lean4germanlaw von Lukas Kawerau), `/lean/LK01` … `/lean/LK13`.' + chr(10) if K else ''}{f'- MCP-Server über HTTP (nur lesend): `{MCP_URL}`, Werkzeuge search_laws, get_law, get_norm, list_findings, find_references, lean_get, lean_coverage.' + chr(10) if MCP_URL else ''}- Lese-API als statisches JSON: `/api/v1/index.json`, Norm: `/api/v1/<kennung>.json` mit Stellen, Verweisen je Stelle, Befunden, Lean-Stand. Beschreibung: `/api`.

## Einstiege

- [Start](/index.md)
- [Bund](/bund.md): {bund["gesetze"]} Gesetze, {bund["normen"]} Normen
- [Fehler](/fehler.md)
- [Verflechtung](/verflechtung.md)
- [Auslegung](/auslegung.md)
- [Beiträge](/beitraege.md)
{'- [Law as Code](/lean.md)' + chr(10) if K else ''}- [API](/api.md)
- [Methode und Grenzen](/methode.md)
{'- [Mitmachen](/mitmachen): Fehler melden, einem Befund widersprechen, eine Stelle besser fassen; Sammelstelle sind die Issues unter ' + REPO + chr(10) if RUECKKANAL else ''}{'- [Sitemap](/sitemap.xml): alle Seiten im Suchindex' + chr(10) if INDEX else ''}
## Zitieren

- Eine Vorschrift mit ihrer Adresse nennen, etwa `{BASIS}/bund/bgb/823`; eine Stelle mit `#abs1`.
- Stand der Texte: {fmt_datum(bund.get("stand", "")) if bund.get("stand") else "siehe Angabe an jeder Vorschrift"}. Maßgeblich bleibt das Bundesgesetzblatt.
- Bei Befunden immer die Stufe mitnennen. Ein Kandidat ist ungeprüft und kein Fehler; als Fehler gilt nur `bestaetigt`.
''')
schreibe('.vercelignore', '.bau.json\n.inhalte.json\n.env*\n.gitignore\n')
# Suchmaschinen bleiben gesperrt. Mit "vorschau_abrufer": true in konfig.json dürfen nur die Abrufer herein, die beim Teilen
# eines Links die Vorschaukarte holen; ohne den Schalter gibt es bei X, LinkedIn und anderen keine Karte.
ABRUFER = ['Twitterbot', 'facebookexternalhit', 'Facebot', 'LinkedInBot', 'WhatsApp', 'Slackbot-LinkExpanding', 'Slackbot', 'TelegramBot', 'Discordbot']
schreibe('robots.txt', f'User-agent: *\nAllow: /\n\nSitemap: {BASIS}/sitemap.xml\n' if INDEX else
         (''.join(f'User-agent: {a}\n' for a in ABRUFER) + 'Allow: /\n\n' if KONFIG.get('vorschau_abrufer') else '') + 'User-agent: *\nDisallow: /\n')
# Markdown, JSON und die API bleiben abrufbar (Agenten), stehen aber nicht im Suchindex: dort zählt die HTML-Seite.
_ROH = [{'key': 'X-Robots-Tag', 'value': 'noindex'}]
VERCEL_KOPF = [
        {'source': '/(.*)', 'headers': ([] if INDEX else [{'key': 'X-Robots-Tag', 'value': 'noindex, nofollow'}]) + [{'key': 'X-Content-Type-Options', 'value': 'nosniff'},
                                        {'key': 'Referrer-Policy', 'value': 'no-referrer'}, {'key': 'Permissions-Policy', 'value': 'interest-cohort=(), browsing-topics=()'},
                                        {'key': 'Content-Security-Policy', 'value': "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self' 'unsafe-inline'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"}]},
        {'source': '/(.*)\\.md', 'headers': [{'key': 'Content-Type', 'value': 'text/markdown; charset=utf-8'}] + (_ROH if INDEX else [])},
        *([{'source': '/(.*)\\.json', 'headers': _ROH}, {'source': '/api/(.*)', 'headers': _ROH}] if INDEX else []),
        {'source': '/llms.txt', 'headers': [{'key': 'Content-Type', 'value': 'text/plain; charset=utf-8'}]},
        {'source': '/statisch/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=600, stale-while-revalidate=86400'}]},
        {'source': '/api/(.*)', 'headers': [{'key': 'Access-Control-Allow-Origin', 'value': '*'}]},
]
schreibe('vercel.json', json.dumps({
    'cleanUrls': True, 'trailingSlash': False, 'headers': VERCEL_KOPF,
    'redirects': [
        {'source': '/(.*)', 'has': [{'type': 'host', 'value': 'www.offenesrecht.de'}], 'destination': 'https://offenesrecht.de/$1', 'permanent': True},
        {'source': '/patches', 'destination': '/beitraege', 'permanent': False},
        {'source': '/patches/:id', 'destination': '/beitraege/:id', 'permanent': False},
        {'source': '/:e/:g/:n/:s(abs[0-9][0-9a-z-]*|t[0-9][0-9a-z-]*)', 'destination': '/:e/:g/:n#:s', 'permanent': False},
    ]}, indent=1))
os.makedirs(os.path.join(OUT, 'statisch'), exist_ok=True)
for n in os.listdir(os.path.join(HIER, 'statisch')):
    shutil.copyfile(os.path.join(HIER, 'statisch', n), os.path.join(OUT, 'statisch', n))

# Veraltete Dateien (z. B. umbenannte Befunde) nicht löschen, sondern aus out/ nach .cache/veraltet/ verschieben.
if not nur:
    for rel in list(INHALTE):
        teile = rel.split('/')
        kand = '/'.join(teile[2:4]).removesuffix('.json') if teile[:2] == ['api', 'v1'] else '/'.join(teile[:2]).removesuffix('.md')
        if len(teile) >= 2 and kand in unveraendert:
            AKTUELL.add(rel)
    if INDEX:  # Sitemap: jede HTML-Seite, die index trägt; je Datei höchstens 40.000 Adressen
        NICHT_INDEX.update('/' + nid for nid, v in normen.items() if norm_leer(v[1]))
        adressen = []
        for rel in AKTUELL:
            if not rel.endswith('.html') or rel.startswith(('statisch/', 'start/')):
                continue
            u = '/' + rel.removesuffix('.html').removesuffix('index').rstrip('/')
            if u not in NICHT_INDEX:
                adressen.append((u.count('/') if u != '/' else 0, u, time.strftime('%Y-%m-%d', time.localtime(os.path.getmtime(os.path.join(OUT, rel))))))
        adressen.sort()
        teile_s = [adressen[i:i + 40000] for i in range(0, len(adressen), 40000)]
        for i, teil in enumerate(teile_s, 1):
            schreibe(f'sitemaps/{i}.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
                f'<url><loc>{BASIS}{E(urllib.parse.quote(u, safe="/"))}</loc><lastmod>{d}</lastmod></url>\n' for _, u, d in teil) + '</urlset>\n')
        schreibe('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(
            f'<sitemap><loc>{BASIS}/sitemaps/{i}.xml</loc><lastmod>{time.strftime("%Y-%m-%d")}</lastmod></sitemap>\n' for i in range(1, len(teile_s) + 1)) + '</sitemapindex>\n')
        print(f'Sitemap: {len(adressen)} Adressen in {len(teile_s)} Dateien, {len(NICHT_INDEX)} ohne Index')
    fest = {'vercel.json', '.bau.json', '.inhalte.json', '.vercelignore', '.env.local', '.gitignore'}
    veraltet = 0
    ziel_v = os.path.join(HIER, '.cache', 'veraltet', time.strftime('%Y%m%d-%H%M%S'))
    for d, _, fs in os.walk(OUT):
        for fn in fs:
            rel = os.path.relpath(os.path.join(d, fn), OUT)
            if rel in AKTUELL or rel in fest or rel.startswith('statisch/') or rel.startswith('.vercel/') or (START_NEU and rel.startswith('start/')):
                continue
            os.makedirs(os.path.dirname(os.path.join(ziel_v, rel)), exist_ok=True)
            os.replace(os.path.join(d, fn), os.path.join(ziel_v, rel))
            INHALTE.pop(rel, None)
            veraltet += 1
    if veraltet:
        print(f'veraltet verschoben: {veraltet} nach {os.path.relpath(ziel_v, HIER)}', file=sys.stderr)
if args.start_vorschau and _bund_g:
    # Die Vorschau trägt dieselben Kopfzeilen wie die Produktion (sonst fällt erst live auf, was die Sicherheitsrichtlinie sperrt)
    # und je Seitentyp eine Musterseite; alles andere holt Vercel von der Live-Seite.
    _muster = ['mitmachen.html', 'robots.txt', 'bund/bgb/823.html', 'beitraege/index.html'] + [f'beitraege/{p["id"]}.html' for p in patches[-2:]] \
        + ([burl(_bsp).lstrip('/') + '.html'] if _bsp else [])
    for rel in _muster:
        if os.path.exists(os.path.join(OUT, rel)):
            os.makedirs(os.path.dirname(os.path.join(_v, rel)), exist_ok=True)
            shutil.copyfile(os.path.join(OUT, rel), os.path.join(_v, rel))
        elif os.path.exists(os.path.join(_v, rel)):  # Seite gibt es in diesem Stand nicht mehr (Schalter aus): aus der Vorschau nehmen, nicht löschen
            os.makedirs(os.path.join(HIER, '.cache', 'veraltet'), exist_ok=True)
            os.replace(os.path.join(_v, rel), os.path.join(HIER, '.cache', 'veraltet', time.strftime('%Y%m%d-%H%M%S-') + rel.replace('/', '_')))
    json.dump({'cleanUrls': True, 'trailingSlash': False, 'headers': VERCEL_KOPF,
               'rewrites': [{'source': '/:pfad(.*)', 'destination': 'https://offenesrecht.de/:pfad'}]}, open(os.path.join(_v, 'vercel.json'), 'w'), indent=1)
json.dump(INHALTE, open(INHALTE_P, 'w'), separators=(',', ':'))
print(f'geschrieben {GESCHRIEBEN[0]}, unverändert {GESCHRIEBEN[1]}', file=sys.stderr)
dateien = sum(len(fs) for _, _, fs in os.walk(OUT))
print(f'fertig: {round(time.time() - T0, 1)} s, {dateien} Dateien in out/', file=sys.stderr)
