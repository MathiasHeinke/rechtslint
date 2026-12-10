"""rechtslint — statischer Seitengenerator für das Lesearchiv.

Liest den Datenvertrag (PLAN.md): daten/<ebene>/<gesetz>.json, befunde/*.jsonl, optional md/.
Fehlt daten/ (Strang A), nimmt er site/fixtures/. Schreibt site/out/: HTML je Seite, .md-Zwilling
je Seite, index.json je Ebene, llms.txt, vercel.json. Baut nur Gesetze neu, deren Eingaben sich
geändert haben (Prüfsumme je Gesetz in out/.bau.json).

  python3 -I site/bau.py            # inkrementell
  python3 -I site/bau.py --alles    # alles neu
  python3 -I site/bau.py --nur bgb,stgb,gg   # nur diese Gesetze (schneller Probebau)
"""
import argparse, collections, hashlib, html, json, os, re, shutil, sys, time

HIER = os.path.dirname(os.path.abspath(__file__))
WURZEL = os.path.dirname(HIER)
OUT = os.path.join(HIER, 'out')
VERSION = '2026-12-10.1'  # erhöhen, wenn sich Vorlagen ändern: dann wird alles neu gebaut

ap = argparse.ArgumentParser()
ap.add_argument('--alles', action='store_true')
ap.add_argument('--nur', default='')
ap.add_argument('--daten', default='')
ap.add_argument('--befunde', default='')
args = ap.parse_args()
T0 = time.time()


def quelle(name, fixture):
    p = os.path.join(WURZEL, name)
    return p if os.path.isdir(p) and os.listdir(p) else os.path.join(HIER, 'fixtures', fixture)


DATEN = args.daten or quelle('daten', 'daten')
BEFUNDE_ORDNER = [args.befunde] if args.befunde else [os.path.join(WURZEL, 'befunde'), os.path.join(HIER, 'fixtures', 'befunde')]
MD_A = os.path.join(WURZEL, 'md')  # Strang A: fertige Markdown-Zwillinge, falls vorhanden
PATCHES = os.path.join(HIER, 'patches')
KARTE = json.load(open(os.path.join(HIER, 'vorlagen', 'karte.json')))

E = html.escape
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
    ('T01', ('Unmögliches Datum', 'Der Text nennt einen Kalendertag, den es nicht gibt.')),
    ('T02', ('Doppeltes Wort, Tippfehler', 'Ein Wort steht doppelt oder ist offensichtlich verschrieben.')),
    ('T03', ('Doppelte oder lückenhafte Zählung', 'Nummern, Absätze oder Paragrafen sind doppelt vergeben oder übersprungen.')),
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
])
MESSGROESSE = {'O01', 'O02'}
INLINE = ('V', 'T', 'A', 'Q')
HERKUNFT = {'ungeprueft': 'ungeprüft', 'gesetzblatt': 'steht so im verkündeten Text (Bundesgesetzblatt)', 'konsolidierung': 'nur in der nichtamtlichen Konsolidierung'}
LSTUFEN = collections.OrderedDict([
    ('L0', 'Quelltext und Herkunft'), ('L1', 'Gliederung und Verweise'), ('L2', 'Beträge, Daten, Grenzen, Definitionen'),
    ('L3', 'ausführbare Regeln'), ('L4', 'Tatsachen und Wertung')])
CODE_L = {'V': 'L1', 'K': 'L1', 'T01': 'L2', 'T02': 'L0', 'T03': 'L1', 'A': 'L2', 'Q': 'L2', 'O': 'L4'}


def pruefstufe(b):
    e = str(b.get('pruefstufe') or '')
    return e if re.fullmatch(r'L[0-4]', e) else CODE_L.get(b['code']) or CODE_L.get(b['code'][:1], 'L1')


def burl(b):
    return ('/auslegung/' if b['code'] in MESSGROESSE else '/fehler/') + b['id']


def curl(c):
    return ('/auslegung/' if c in MESSGROESSE else '/fehler/') + c


KRAFT = re.compile(r'mWv (\d{1,2}\.\d{1,2}\.\d{4}) in Kraft')


def kuenftig_ab(n):
    m = KRAFT.search(n.get('fussnote') or '')
    return m.group(1) if m else ''


STUFEN = ['kandidat', 'gelesen', 'bestaetigt', 'verworfen']
STUFE_NAME = {'kandidat': 'Kandidat', 'gelesen': 'gelesen', 'bestaetigt': 'bestätigt', 'verworfen': 'verworfen'}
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


def seite(titel, inhalt, *, url, md=None, beschreibung='', aktiv='', breit=True):
    nav = [('/bund', 'Bund', 'bund'), ('/fehler', 'Fehler', 'fehler'), ('/verflechtung', 'Verflechtung', 'verflechtung'), ('/auslegung', 'Auslegung', 'auslegung'),
           ('/patches', 'Vorschläge', 'patches'), ('/methode', 'Methode', 'methode')]
    navh = ''.join(f'<a href="{h}"{" aria-current=page" if aktiv == k else ""}>{n}</a>' for h, n, k in nav)
    alt = f'<link rel="alternate" type="text/markdown" href="{E(md)}">' if md else ''
    return f'''<!doctype html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(titel)} · rechtslint</title>
<meta name="description" content="{E(beschreibung or titel)}">
<link rel="stylesheet" href="/statisch/app.css">
{alt}
<link rel="icon" href="/statisch/favicon.svg">
<script>try{{var t=localStorage.getItem('thema');if(t)document.documentElement.setAttribute('data-thema',t)}}catch(e){{}}</script>
</head>
<body>
<a class="sprung" href="#inhalt">Zum Inhalt</a>
<header class="kopf"><div class="kopf-innen">
<a class="marke" href="/"><span class="marke-zeichen">§</span>rechtslint</a>
<nav class="nav" aria-label="Hauptbereiche">{navh}</nav>
<div class="kopf-rechts">
<button class="suchknopf" type="button" data-suche aria-label="Suchen">{ICON_SUCHE}<span class="lbl">Gesetz oder Paragraf</span><kbd>/</kbd></button>
<button class="knopf-icon" type="button" id="thema" aria-label="Ansicht wechseln">{ICON_THEMA}</button>
</div></div></header>
<main id="inhalt" class="rahmen{'' if breit else ' schmal'}">
{inhalt}
</main>
<footer class="fuss"><div class="fuss-innen">
<p>Text: nichtamtliche Konsolidierung von gesetze-im-internet.de; amtlich ist das Bundesgesetzblatt. Kein Rechtsrat.</p>
<p><a href="/methode">Methode und Grenzen</a> · <a href="/llms.txt">Für Agenten</a> · <a href="/impressum">Impressum</a></p>
</div></footer>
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
                aussortiert[code] = sum(1 for z in open(os.path.join(ordner, fn), encoding='utf-8') if z.strip())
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
befunde_ort = collections.defaultdict(list)
for b in befunde:
    befunde_ort[b['ort']].append(b)

patches = []
if os.path.isdir(PATCHES):
    for fn in sorted(os.listdir(PATCHES)):
        if fn.endswith('.json'):
            patches.append(json.load(open(os.path.join(PATCHES, fn), encoding='utf-8')))
patch_by_befund = {}
for p in patches:
    for bid in p.get('befunde', []):
        patch_by_befund[bid] = p

# Rückverweise: Ziel-Norm -> [Quell-Norm]
zitiert = collections.defaultdict(set)
verweise_gesamt = 0
woerter_gesamt = collections.Counter()
for gid, L in gesetze.items():
    w = 0
    for n in L['normen']:
        for a in n['absaetze']:
            w += len(a['text'].split())
        for v in n.get('verweise', []):
            verweise_gesamt += 1
            z = v.get('ziel')
            if z and z in normen and z != n['id']:
                zitiert[z].add(n['id'])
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


def verweis_absaetze(n):
    """Verweis-Index -> Absatz-Index. Mehrere Absätze ohne Nummer: der, dessen Text an der Stelle zum Rohtext passt."""
    aus = {}
    abs_ = n['absaetze']
    for vi, v in enumerate(n.get('verweise', [])):
        if v.get('i') is not None:
            aus[vi] = v['i']
            continue
        nr = v.get('absatz') or None
        kand = [i for i, a in enumerate(abs_) if (a.get('nr') or None) == nr]
        if len(kand) == 1:
            aus[vi] = kand[0]
            continue
        for i in kand:
            seg = abs_[i]['text'][v['von']:v['bis']]
            if seg and seg.strip() and seg in (v.get('roh') or ''):
                aus[vi] = i
                break
    return aus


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


def absatz_html(n, ai, ab, spans):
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
                s = f'<a class="v" href="#abs-{E(za)}">{seg}</a>' if za else seg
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
    for z in zeilen[1:]:
        tief = (len(z) - len(z.lstrip(' '))) // 2
        z = z.strip()
        if not z:
            continue
        if z.startswith('|') or ' | ' in z:
            zellen = [c.strip() for c in z.strip('|').split('|')]
            if any(zellen):
                teile.append('<span class="tz">' + ''.join(f'<span>{c}</span>' for c in zellen) + '</span>')
        else:
            teile.append(f'<span class="z t{min(max(tief, 1), 3)}">{z}</span>')
    anker = f'abs-{nr}' if nr else f'abs-{ai + 1}'
    nrh = f'<span class="nr"><a href="#{anker}" aria-label="Absatz {E(nr)}">({E(nr)})</a></span>' if nr else ''
    weg = ' weg' if ab.get('weggefallen') else ''
    return f'<p class="abs{weg}" id="{anker}">{nrh}{"".join(teile)}</p>'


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
        rest = {id(b): int(b.get('anzahl') or 1) for b in befs}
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
        for ai, ab in enumerate(n['absaetze']):
            sp = spannen_fuer(n, ai, ab, bef_zu_verweis, zuordnung) + text_befund_spannen(n, ai, ab, befs)
            text.append(absatz_html(n, ai, ab, sp))
        # Randspalte
        rand = []
        mess = [b for b in befs if b['code'] in MESSGROESSE]
        befs_f = [b for b in befs if b['code'] not in MESSGROESSE]
        if befs_f:
            karten = []
            for b in befs_f:
                kurz = CODES.get(b['code'], (b['code'],))[0]
                karten.append(f'<a class="befundkarte" href="{E(burl(b))}"><span class="kopfzeile"><span><span class="code k-{b["code"][0]}">{E(b["code"])}</span> <span class="mono leise" style="font-size:12px">{E(b["id"].split("-")[1])}</span></span><span class="stufe stufe-{E(b["stufe"])}">{STUFE_NAME.get(b["stufe"], b["stufe"])}</span></span><p>{E(kurz)}{(" → " + E(norm_label(b["ziel"]))) if b.get("ziel") else ""}</p></a>')
            rand.append(f'<section id="befunde"><h2>Befunde</h2>{"".join(karten)}</section>')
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
                    li.append(f'<li><a href="/{E(z)}">{E(normen[z][1]["bez"])}</a> <span class="ziel-titel">{E(normen[z][1].get("titel") or "")}</span></li>')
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
                                      beschreibung=f'{L["abk"]} {n["bez"]} {n.get("titel") or ""} – Text, Verweise und Befunde', aktiv=ebene))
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
                              + (f' · Ziel: {b["ziel"]}' if b.get("ziel") else '') + f'\n  > {b.get("zitat", "")}')
                md.append('')
            schreibe(nid + '.md', '\n'.join(md))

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
                                         beschreibung=f'{L["titel"]} ({L["abk"]}): Gliederung, Normen, Verweise, Befunde', aktiv=ebene))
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
    if os.path.isfile(p):
        z = os.path.join(OUT, kennung + '.md')
        os.makedirs(os.path.dirname(z), exist_ok=True)
        shutil.copyfile(p, z)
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
    if os.path.isdir(MD_A):
        h.update(str(os.path.getmtime(MD_A)).encode())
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
bef_gesetz_n = collections.Counter(gesetz_von(b['ort']) for b in befunde)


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
n_bef = sum(1 for b in befunde if b['code'] not in MESSGROESSE)
n_mess = len(befunde) - n_bef
st_bef = collections.Counter(b['stufe'] for b in befunde if b['code'] not in MESSGROESSE)
weitere = ' · '.join(E(LAENDER[k]) for k in sorted(LAENDER, key=lambda k: LAENDER[k]) if k != 'st')
code_zeilen = ''.join(
    f'<tr><td><a class="code k-{c[0]}" href="{curl(c)}">{c}</a></td><td><a href="{curl(c)}">{E(CODES[c][0])}</a></td>'
    f'<td class="r">{zahl(code_stufe[c]["kandidat"]) if code_stufe[c]["kandidat"] else "–"}</td><td class="r">{zahl(code_stufe[c]["gelesen"]) if code_stufe[c]["gelesen"] else "–"}</td>'
    f'<td class="r">{zahl(code_stufe[c]["bestaetigt"]) if code_stufe[c]["bestaetigt"] else "–"}</td></tr>'
    for c in CODES if code_stufe.get(c) and c not in MESSGROESSE)
inhalt = f'''<div class="start">
<div>
<h1>Das geltende Recht, gelesen wie Quellcode.</h1>
<p class="lead">Jedes Gesetz im Wortlaut, jeder Verweis ein Link, jede Fehlerstelle mit Code und Reparaturvorschlag. Bund und Länder, Ebene für Ebene.</p>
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
<h2>Das System in Zahlen</h2>
<div class="kennzahlen">
<div class="kennzahl"><b>{zahl(bund["gesetze"])}</b><span>Gesetze und Verordnungen</span></div>
<div class="kennzahl"><b>{zahl(bund["normen"])}</b><span>Normen</span></div>
<div class="kennzahl"><b>{mio(bund["woerter"])}</b><span>Wörter</span></div>
<div class="kennzahl"><b>{zahl(verweise_gesamt)}</b><span>erkannte Verweise</span></div>
<div class="kennzahl"><b>{zahl(n_bef)}</b><span>Befunde, davon {zahl(st_bef["bestaetigt"])} bestätigt</span></div>
</div>
<div class="tab-huelle" style="margin-top:16px"><table class="tabelle"><thead><tr><th>Code</th><th>Befund</th><th class="r">Kandidat</th><th class="r">gelesen</th><th class="r">bestätigt</th></tr></thead><tbody>{code_zeilen}</tbody></table></div>
<div class="einstiege">
<a class="einstieg" href="/bund"><span class="mono">/bund</span><h3>Lesen</h3><p>Alle Gesetze des Bundes mit Gliederung, Absätzen und verlinkten Verweisen.</p></a>
<a class="einstieg" href="/fehler"><span class="mono">/fehler</span><h3>Fehler</h3><p>Tote Verweise, unmögliche Daten, Altlasten. Jeder Befund mit Fundstelle und Stufe.</p></a>
<a class="einstieg" href="/verflechtung"><span class="mono">/verflechtung</span><h3>Verflechtung</h3><p>Welche Normen am meisten zitiert werden und wo das Recht sich selbst verknotet.</p></a>
<a class="einstieg" href="/auslegung"><span class="mono">/auslegung</span><h3>Auslegung</h3><p>Wo das Gesetz die Entscheidung an Behörden und Gerichte weitergibt: {zahl(n_mess)} Stellen mit Ermessen oder unbestimmtem Begriff.</p></a>
</div>'''
schreibe('index.html', seite('Das geltende Recht, gelesen wie Quellcode', inhalt, url='/', md='/index.md',
                             beschreibung='Lesearchiv des deutschen Rechts mit verlinkten Verweisen und Befunden nach Fehlercode.'))
schreibe('index.md', f'''# rechtslint

Lesearchiv des geltenden deutschen Rechts. Jede Seite gibt es als Markdown unter derselben Adresse mit `.md`.

- [Bund](bund.md): {bund["gesetze"]} Gesetze, {bund["normen"]} Normen, {bund["woerter"]} Wörter, {verweise_gesamt} erkannte Verweise
- [Sachsen-Anhalt](st.md)
- [Fehler](fehler.md): {n_bef} Befunde
- [Verflechtung](verflechtung.md)
- [Vorschläge](patches.md)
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
<p class="untertitel">Befunde nach Fehlercode. Ein Befund durchläuft vier Stufen: <span class="stufe stufe-kandidat">Kandidat</span> <span class="stufe stufe-gelesen">gelesen</span> <span class="stufe stufe-bestaetigt">bestätigt</span> <span class="stufe stufe-verworfen">verworfen</span>. Als Fehler gilt nur, was bestätigt ist.</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Code</th><th>Bedeutung</th><th class="r">Befunde</th><th class="r opt">bestätigt</th></tr></thead><tbody>{zeilen}</tbody></table></div>
<p class="leise" style="margin-top:14px">Widerlegte Funde bleiben mit Grund und Datum sichtbar: <a href="/fehler/zurueckgezogen">Zurückgezogen · {zahl(len(zurueckgezogen))}</a>. Unbestimmte Rechtsbegriffe und Ermessen sind keine Fehler und stehen unter <a href="/auslegung">Auslegung</a>.</p>'''
schreibe('fehler/index.html', seite('Fehler', inhalt, url='/fehler', md='/fehler.md', aktiv='fehler'))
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
        mess_ges[normen[b['ort']][0]] += int(b.get('anzahl') or 1)
a_zeilen = ''.join(
    f'<tr><td><a class="code k-O" href="/auslegung/{c}">{c}</a></td><td><a href="/auslegung/{c}">{E(CODES[c][0])}</a><div class="leise" style="font-size:13.5px">{E(CODES[c][1])}</div></td><td class="r">{zahl(sum(code_stufe[c].values()))}</td></tr>'
    for c in sorted(MESSGROESSE))
g_zeilen = ''.join(f'<tr><td><a href="/{E(g)}">{E(gesetze[g]["abk"])}</a></td><td class="opt">{E(gesetze[g]["titel"][:90])}</td><td class="r">{zahl(k)}</td></tr>' for g, k in mess_ges.most_common(25))
inhalt = f'''{pfad_html([("/", "de"), (None, "auslegung")])}
<h1>Auslegung</h1>
<p class="untertitel">Wo das Gesetz die Entscheidung nicht selbst trifft, sondern sie an Behörden und Gerichte weitergibt: unbestimmte Rechtsbegriffe und Ermessen. Das sind Messgrößen, keine Fehler. Sie zeigen, wo eine Maschine aufhören muss (Stufe L4).</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Code</th><th>Bedeutung</th><th class="r">Normen</th></tr></thead><tbody>{a_zeilen}</tbody></table></div>
<h2>Gesetze mit den meisten Stellen</h2>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Gesetz</th><th class="opt">Titel</th><th class="r">Stellen</th></tr></thead><tbody>{g_zeilen}</tbody></table></div>'''
schreibe('auslegung/index.html', seite('Auslegung', inhalt, url='/auslegung', md='/auslegung.md', aktiv='auslegung'))
schreibe('auslegung.md', '# Auslegung\n\nMessgrößen, keine Fehler: wo das Gesetz die Entscheidung an Behörden und Gerichte weitergibt (Stufe L4).\n\n'
         + '\n'.join(f'- [{c}](auslegung/{c}.md) {CODES[c][0]}: {CODES[c][1]}' for c in sorted(MESSGROESSE))
         + '\n\n## Gesetze mit den meisten Stellen\n\n' + '\n'.join(f'- [{gesetze[g]["abk"]}]({g}.md): {k}' for g, k in mess_ges.most_common(25)) + '\n')



for c, (t, s) in CODES.items():
    bs = sorted((b for b in befunde if b['code'] == c), key=lambda b: (STUFEN.index(b['stufe']) if b['stufe'] in STUFEN else 9, b['id']))
    vorne = [b for b in bs if b['stufe'] != 'kandidat']
    leer = '<p class="leise">Noch keine Befunde mit diesem Code.</p>'
    ber = 'auslegung' if c in MESSGROESSE else 'fehler'
    inhalt = f'''{pfad_html([("/", "de"), ("/" + ber, ber), (None, c)])}
<h1><span class="code k-{c[0]}" style="font-size:.55em;vertical-align:.3em">{c}</span> {E(t)}</h1>
<p class="untertitel">{E(s)}</p>
<p class="leise zahl">{zahl(len(bs))} {"Normen" if c in MESSGROESSE else "Befunde"} · {zahl(len(vorne))} davon gelesen oder bestätigt{f" · {zahl(aussortiert[c])} weitere Treffer maschinell aussortiert (historischer Zusammenhang, Zitat, Übergangsrecht)" if aussortiert.get(c) else ""}</p>
{f'<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Befund</th><th>Ort</th><th class="opt">Zitat</th><th>Stufe</th></tr></thead><tbody>{"".join(befund_zeile(b) for b in bs)}</tbody></table></div>' if bs else leer}'''
    schreibe(f'{ber}/{c}.html', seite(f'{c} {t}', inhalt, url=f'/{ber}/{c}', md=f'/{ber}/{c}.md', aktiv=ber))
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
    stufen = ''.join(f'<li class="{"aktuell" if s == akt else ("erreicht" if s in STUFEN[:STUFEN.index(akt) + 1] and akt != "verworfen" else "")}{" verworfen" if s == "verworfen" else ""}">{STUFE_NAME[s]}</li>' for s in STUFEN) if akt in STUFEN else ''
    p = patch_by_befund.get(b['id'])
    pl = f'<p><a class="knopf" href="/patches/{E(p["id"])}">Änderungsvorschlag {E(p["id"])} ansehen →</a></p>' if p else ''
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
<dt>Ort</dt><dd><a href="/{E(b["ort"])}">{E(b["ort"])}</a></dd>
{f"<dt>Ziel</dt><dd>{ziel}</dd>" if ziel else ""}
<dt>Beleg</dt><dd><a href="{E(b.get("beleg", ""))}" rel="noopener">{E(b.get("beleg", ""))}</a></dd>
{f'<dt>Notiz</dt><dd>{E(b["notiz"])}</dd>' if b.get("notiz") else ""}
<dt>Prüfstufe</dt><dd><a href="/methode#stufen"><span class="mono">{E(lst)}</span></a> {E(LSTUFEN.get(lst, ""))}</dd>
<dt>Herkunft</dt><dd>{E(HERKUNFT.get(herk, herk))}</dd>
{f'<dt>Stellen</dt><dd>{E(str(b["anzahl"]))} in dieser Norm</dd>' if (b.get("anzahl") or 1) > 1 else ""}
{f'<dt>Zusammenhang</dt><dd>steht in einer Übergangsvorschrift</dd>' if b.get("uebergang") else ""}
{f'<dt>Werte</dt><dd class="mono" style="font-size:13px">{E(", ".join(f"{k}: {v}" for k, v in b["werte"].items()))}</dd>' if isinstance(b.get("werte"), dict) else ""}
</dl>
{vorschlag}
</div>
<aside class="rand"><section><h2>Was der Code bedeutet</h2><p class="mitte" style="margin:0">{E(CODES.get(c, ("", ""))[1])}</p></section>
<section><h2>Grenzen</h2><p class="leise" style="margin:0;font-size:13.5px">{"Eine Messgröße, kein Fehler: Sie zeigt, wo das Gesetz die Entscheidung an Behörden und Gerichte weitergibt. Der Text stammt aus der nichtamtlichen Konsolidierung; amtlich ist das Bundesgesetzblatt." if c in MESSGROESSE else "Ein toter Verweis ist nicht automatisch ein Rechtsfehler: Übergangsrecht verweist absichtlich auf altes Recht. Der Text stammt aus der nichtamtlichen Konsolidierung; amtlich ist das Bundesgesetzblatt."}</p></section>
<section><a class="knopf" href="{E(burl(b))}.md">{ICON_MD}Als Markdown</a></section></aside>
</div>'''
    schreibe(f'{ber}/{b["id"]}.html', seite(f'{b["id"]} {ortl}', inhalt, url=f'/{ber}/{b["id"]}', md=f'/{ber}/{b["id"]}.md', aktiv=ber))
    schreibe(f'{ber}/{b["id"]}.md', f'---\nid: {b["id"]}\ncode: {c}\nort: {b["ort"]}\nabsatz: "{b.get("absatz", "")}"\nziel: {b.get("ziel") or ""}\nstufe: {akt}\npruefstufe: {lst}\nherkunft: {herk}\nbeleg: {b.get("beleg", "")}\n---\n\n'
             f'# {b["id"]} {CODES.get(c, (c,))[0]}\n\nOrt: [{ortl}]({relpfad(f"{ber}/" + b["id"], b["ort"])})\n\n> {b.get("zitat", "")}\n\n'
             + (f'Notiz: {b["notiz"]}\n\n' if b.get('notiz') else '') + (f'## Vorschlag (kein Befund)\n\n{b["vorschlag"]}\n' if b.get('vorschlag') else ''))

# ------------------------------------------------------------ Vorschläge (Patches)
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
    za, zn = p['alt'].split('\n'), p['neu'].split('\n')
    for a, n in zip(za, zn):
        if a == n:
            zeilen.append(f'<div class="diff-zeile"><span> </span><span>{E(a)}</span></div>')
        else:
            da, dn = wortdiff(a, n)
            zeilen.append(f'<div class="diff-zeile weg"><span>−</span><span>{da}</span></div><div class="diff-zeile neu"><span>+</span><span>{dn}</span></div>')
    ort = normen.get(p['ort'])
    kopf = f'{gesetze[ort[0]]["abk"]} {ort[1]["bez"]}' if ort else p['ort']
    return f'<div class="diff"><div class="diff-kopf"><span class="mono">{E(p["ort"])}{(" · Abs. " + E(p["absatz"])) if p.get("absatz") else ""}</span><span>{E(kopf)}</span></div>{"".join(zeilen)}</div>'


def patch_befunde(p):
    return [b for b in befunde_ort.get(p['ort'], []) if b['code'] in p.get('codes', [])] + [befund_by_id[i] for i in p.get('befunde', []) if i in befund_by_id]


for p in patches:
    for b in patch_befunde(p):
        patch_by_befund.setdefault(b['id'], p)

karten = []
for p in patches:
    bs = patch_befunde(p)
    karten.append(f'<section style="margin-bottom:36px"><h2 style="margin-top:0"><a href="/patches/{E(p["id"])}" style="color:inherit;text-decoration:none">{E(p["titel"])}</a></h2>'
                  f'<p class="leise" style="margin:-4px 0 8px;font-size:13.5px"><span class="mono">{E(p["id"])}</span> · Vorschlag · stützt sich auf {", ".join(f"<a href={E(burl(b))}>{E(b["id"])}</a>" for b in bs) or "–"}</p>'
                  f'{diff_html(p)}</section>')
inhalt = f'''{pfad_html([("/", "de"), (None, "patches")])}
<h1>Vorschläge</h1>
<p class="untertitel">Änderungsvorschläge als Patch: alter Wortlaut, neuer Wortlaut, und die Befunde, auf die sie sich stützen. Ein Vorschlag ist ein Urteil, kein Befund.</p>
{"".join(karten)}'''
schreibe('patches/index.html', seite('Vorschläge', inhalt, url='/patches', md='/patches.md', aktiv='patches'))
schreibe('patches.md', '# Vorschläge\n\nÄnderungsvorschläge, an Befunde gehängt. Ein Vorschlag ist ein Urteil, kein Befund.\n\n'
         + '\n'.join(f'- [{p["id"]}](patches/{p["id"]}.md) {p["titel"]} ({p["ort"]})' for p in patches) + '\n')
for p in patches:
    bs = patch_befunde(p)
    bl = ''.join(f'<li><a href="{E(burl(b))}" class="mono">{E(b["id"])}</a> <span class="stufe stufe-{E(b["stufe"])}">{STUFE_NAME.get(b["stufe"], b["stufe"])}</span></li>' for b in bs)
    inhalt = f'''{pfad_html([("/", "de"), ("/patches", "patches"), (None, p["id"])])}
<div class="band"><span class="etikett" style="color:inherit">Vorschlag</span> Kein Befund und keine amtliche Fassung. Begründung und offene Fragen stehen darunter.</div>
<h1>{E(p["titel"])}</h1>
<p class="untertitel"><a href="/{E(p["ort"])}">{E(norm_label(p["ort"]))}</a> · Stand: {E(p.get("stufe", "entwurf"))}</p>
{diff_html(p)}
<div class="befund-raster" style="margin-top:24px"><div class="prosa">
<h2>Begründung</h2><p>{E(p.get("begruendung", ""))}</p>
{f'<h2>Offen</h2><p>{E(p["offen"])}</p>' if p.get("offen") else ""}
</div><aside class="rand" style="position:static"><section><h2>Gestützt auf</h2><ul>{bl}</ul></section>
<section><a class="knopf" href="/patches/{E(p["id"])}.md">{ICON_MD}Als Markdown</a></section></aside></div>'''
    schreibe(f'patches/{p["id"]}.html', seite(p['titel'], inhalt, url=f'/patches/{p["id"]}', md=f'/patches/{p["id"]}.md', aktiv='patches'))
    dl = '\n'.join(f'- {a}\n+ {n}' if a != n else f'  {a}' for a, n in zip(p['alt'].split('\n'), p['neu'].split('\n')))
    schreibe(f'patches/{p["id"]}.md', f'---\nid: {p["id"]}\nort: {p["ort"]}\nart: vorschlag\nbefunde: [{", ".join(b["id"] for b in bs)}]\n---\n\n# {p["titel"]}\n\n'
             f'Vorschlag, kein Befund.\n\n```diff\n{dl}\n```\n\n## Begründung\n\n{p.get("begruendung", "")}\n\n## Offen\n\n{p.get("offen", "")}\n')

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
schreibe('verflechtung.html', seite('Verflechtung', inhalt, url='/verflechtung', md='/verflechtung.md', aktiv='verflechtung'))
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
<p>rechtslint ist ein Linker und Lint für Gesetze: Er löst Verweise auf und prüft den Text auf maschinell erkennbare Fehler. Er formalisiert das Recht nicht. Jeder Befund nennt seine Stufe.</p>
<div class="tab-huelle"><table class="tabelle"><thead><tr><th>Stufe</th><th>Was geprüft wird</th><th>Hier</th></tr></thead><tbody>
<tr><td class="mono">L0</td><td>Quelltext und Herkunft</td><td>Konsolidierung von gesetze-im-internet.de; bei bestätigten Funden Abgleich mit dem Bundesgesetzblatt</td></tr>
<tr><td class="mono">L1</td><td>Gliederung und Verweise: Das Ziel existiert und gilt</td><td>ja</td></tr>
<tr><td class="mono">L2</td><td>Beträge, Daten, Vergleichszeichen, Definitionen</td><td>ja</td></tr>
<tr><td class="mono">L3</td><td>ausführbare Regeln</td><td>nicht in dieser Fassung</td></tr>
<tr><td class="mono">L4</td><td>Tatsachen, Wertung, rechtliches Gewicht</td><td>nie Maschine; vermessen wird nur, wo das Recht dorthin delegiert (<a href="/auslegung">Auslegung</a>)</td></tr>
</tbody></table></div>
<p>Gearbeitet wird auf L0 bis L2. Jeder Befund nennt außerdem seine Herkunft: ungeprüft, steht so im Bundesgesetzblatt, oder nur in der Konsolidierung.</p>
<h2>Stufen eines Befunds</h2>
<ul>
<li><span class="stufe stufe-kandidat">Kandidat</span> maschinell gefunden, nicht gelesen. Viele Kandidaten sind Lesefehler des Parsers oder gewollt historische Verweise.</li>
<li><span class="stufe stufe-gelesen">gelesen</span> einmal am amtlichen Text gelesen.</li>
<li><span class="stufe stufe-bestaetigt">bestätigt</span> zweimal gelesen, die zweite Lesung von einer anderen Modellfamilie. Nur das gilt öffentlich als Fehler.</li>
<li><span class="stufe stufe-verworfen">verworfen</span> gelesen und kein Fehler. Zurückgezogene Funde stehen <a href="/fehler/zurueckgezogen">öffentlich mit Grund</a>.</li>
</ul>
<h2>Was nicht geprüft wird</h2>
<ul>
<li>Ob eine Norm nötig, gerecht oder zeitgemäß ist. Solche Urteile stehen nur unter <a href="/patches">Vorschläge</a>, getrennt von den Befunden.</li>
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
schreibe('methode.html', seite('Methode und Grenzen', pfad_html([("/", "de"), (None, "methode")]) + methode, url='/methode', md='/methode.md', aktiv='methode', breit=False))
schreibe('methode.md', re.sub(r'<[^>]+>', '', methode.replace('<h1>', '# ').replace('<h2>', '\n## ').replace('<li>', '- ').replace('</p>', '\n').replace('&lt;', '<').replace('&gt;', '>')))
imp = '''<h1>Impressum</h1>
<div class="prosa">
<p>Angaben nach § 5 DDG:</p>
<p><span class="luecke">Anbieter: Name, Anschrift</span></p>
<p><span class="luecke">Kontakt: E-Mail</span></p>
<p>Diese Seite ist eine nicht öffentliche Vorschau. Sie setzt keine Cookies und lädt nichts von fremden Servern.</p>
</div>'''
schreibe('impressum.html', seite('Impressum', pfad_html([("/", "de"), (None, "impressum")]) + imp, url='/impressum', breit=False))

# ------------------------------------------------------------ Agenten, Auslieferung
schreibe('llms.txt', f'''# rechtslint

> Lesearchiv des geltenden deutschen Rechts. Jede Norm mit Text, verlinkten Verweisen und Befunden nach Fehlercode. Text: nichtamtliche Konsolidierung von gesetze-im-internet.de; amtlich ist das Bundesgesetzblatt. Kein Rechtsrat.

## Adressschema

- Kennungen sind Pfade: `<ebene>/<gesetz>/<norm>`, z. B. `bund/bgb/823`, `bund/gg/art-20`, `bund/sgb-8/60`.
- HTML: `/<kennung>`, Markdown: `/<kennung>.md`. Gilt für Ebene (`/bund.md`), Gesetz (`/bund/bgb.md`) und Norm (`/bund/bgb/823.md`).
- Verzeichnis je Ebene: `/bund/index.json` (alle Gesetze mit Kennzahlen); je Gesetz: `/bund/<gesetz>/index.json` (alle Normen).
- Befunde: `/fehler/<code>` (Liste), `/fehler/<id>` (einzeln), jeweils auch `.md`. Codes: {", ".join(c for c in CODES if c not in MESSGROESSE)}. Zurückgezogene Befunde: `/fehler/zurueckgezogen`.
- Messgrößen (keine Fehler): `/auslegung/<code>`, `/auslegung/<id>`. Codes: {", ".join(sorted(MESSGROESSE))}.
- Jeder Befund nennt Prüfstufe (L0 Quelltext, L1 Verweise, L2 Beträge und Daten, L4 Wertung) und Herkunft (ungeprueft, gesetzblatt, konsolidierung).
- Stufen: kandidat (maschinell), gelesen, bestaetigt (zwei Lesungen, zweite aus anderer Modellfamilie), verworfen. Als Fehler gilt nur bestaetigt.
- Vorschläge (Urteile, keine Befunde): `/patches`, `/patches/<id>`.

## Einstiege

- [Start](/index.md)
- [Bund](/bund.md): {bund["gesetze"]} Gesetze, {bund["normen"]} Normen
- [Fehler](/fehler.md)
- [Verflechtung](/verflechtung.md)
- [Auslegung](/auslegung.md)
- [Vorschläge](/patches.md)
- [Methode und Grenzen](/methode.md)
''')
schreibe('.vercelignore', '.bau.json\n.inhalte.json\n.env*\n.gitignore\n')
schreibe('robots.txt', 'User-agent: *\nDisallow: /\n')
schreibe('vercel.json', json.dumps({
    'cleanUrls': True, 'trailingSlash': False,
    'headers': [
        {'source': '/(.*)', 'headers': [{'key': 'X-Robots-Tag', 'value': 'noindex, nofollow'}, {'key': 'X-Content-Type-Options', 'value': 'nosniff'},
                                        {'key': 'Referrer-Policy', 'value': 'no-referrer'}, {'key': 'Permissions-Policy', 'value': 'interest-cohort=(), browsing-topics=()'},
                                        {'key': 'Content-Security-Policy', 'value': "default-src 'self'; img-src 'self' data:; style-src 'self'; script-src 'self' 'unsafe-inline'; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"}]},
        {'source': '/(.*)\\.md', 'headers': [{'key': 'Content-Type', 'value': 'text/markdown; charset=utf-8'}]},
        {'source': '/llms.txt', 'headers': [{'key': 'Content-Type', 'value': 'text/plain; charset=utf-8'}]},
        {'source': '/statisch/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=600, stale-while-revalidate=86400'}]},
    ]}, indent=1))
os.makedirs(os.path.join(OUT, 'statisch'), exist_ok=True)
for n in os.listdir(os.path.join(HIER, 'statisch')):
    shutil.copyfile(os.path.join(HIER, 'statisch', n), os.path.join(OUT, 'statisch', n))

# Veraltete Dateien (z. B. umbenannte Befunde) nicht löschen, sondern aus out/ nach .cache/veraltet/ verschieben.
if not nur:
    for rel in INHALTE:
        teile = rel.split('/')
        if len(teile) >= 2 and '/'.join(teile[:2]).removesuffix('.md') in unveraendert:
            AKTUELL.add(rel)
    fest = {'vercel.json', '.bau.json', '.inhalte.json', '.vercelignore', '.env.local', '.gitignore'}
    veraltet = 0
    ziel_v = os.path.join(HIER, '.cache', 'veraltet', time.strftime('%Y%m%d-%H%M%S'))
    for d, _, fs in os.walk(OUT):
        for fn in fs:
            rel = os.path.relpath(os.path.join(d, fn), OUT)
            if rel in AKTUELL or rel in fest or rel.startswith('statisch/') or rel.startswith('.vercel/'):
                continue
            os.makedirs(os.path.dirname(os.path.join(ziel_v, rel)), exist_ok=True)
            os.replace(os.path.join(d, fn), os.path.join(ziel_v, rel))
            INHALTE.pop(rel, None)
            veraltet += 1
    if veraltet:
        print(f'veraltet verschoben: {veraltet} nach {os.path.relpath(ziel_v, HIER)}', file=sys.stderr)
json.dump(INHALTE, open(INHALTE_P, 'w'), separators=(',', ':'))
print(f'geschrieben {GESCHRIEBEN[0]}, unverändert {GESCHRIEBEN[1]}', file=sys.stderr)
dateien = sum(len(fs) for _, _, fs in os.walk(OUT))
print(f'fertig: {round(time.time() - T0, 1)} s, {dateien} Dateien in out/', file=sys.stderr)
