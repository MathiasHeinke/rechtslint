"""Befunde V06, T04, T05: Ermächtigungsgrundlagen, Inhaltsübersichten, Vermerke der Konsolidierung.

V06  Die Eingangsformel nennt eine Ermächtigungsgrundlage, die heute weggefallen ist oder fehlt.
     Ein loses Ende, keine Unwirksamkeit: Eine Verordnung bleibt gültig, wenn ihre Grundlage später
     entfällt. Quelle sind die Verweise, die die Verweiserkennung in Eingangsformeln findet und dort
     als historisch zurückstellt (`grund: eingangsformel`).
T04  Die Inhaltsübersicht passt nicht zum Gesetz: Eintrag ohne Norm, Norm fehlt in der Übersicht,
     weggefallene Norm noch mit Titel, geltende Norm als weggefallen geführt, Titel weicht ab.
T05  Die Dokumentation nennt einen Änderungsbefehl, der nicht ausführbar war, oder bezeichnet die
     Konsolidierung als noch nicht abschließend bearbeitet (Kopfvermerke `Sonst` und `Hinweis`).
"""
import difflib
import re

from .kennung import norm_slug, UML

# ---------------------------------------------------------------- V06

def v06(G, N, beleg):
    out, gesehen = [], set()
    for v in N['verweise']:
        if v.get('grund') != 'eingangsformel' or v['art'] != 'extern':
            continue   # intern hieße: die Verordnung ermächtigt sich selbst, also ein unaufgelöster Name
        if v['ergebnis'] not in ('weggefallen', 'fehlt') or v.get('aenderungsnachweis'):
            continue   # „der durch Artikel 1 Nr. 15 des … eingefügt worden ist“: Änderungsnachweis, keine Grundlage
        key = (v['ziel'], v['ziel_absatz'])
        if key in gesehen:
            continue
        gesehen.add(key)
        A = next(a for a in N['absaetze'] if a['nr'] == v['absatz'])
        from .befunde import zitat
        b = {'code': 'V06', 'ort': N['id'], 'absatz': v['absatz'], 'zitat': zitat(A['text'], v['von'], v['bis']),
             'ziel': v['ziel'], 'ziel_absatz': v['ziel_absatz'], 'stufe': 'kandidat', 'beleg': beleg,
             'notiz': ('Ermächtigungsgrundlage heute weggefallen' if v['ergebnis'] == 'weggefallen'
                       else 'Ermächtigungsgrundlage im heutigen Gesetz nicht vorhanden')
             + '; loses Ende, die Verordnung bleibt gültig',
             'vorschlag': '', 'roh': v['roh'], 'art': v['art'],
             'ebene': 'absatz' if v['ziel_absatz'] and v.get('fehlt_ebene', 'absatz') == 'absatz' else 'norm',
             'treffer': v['ergebnis']}
        grund = 'neufassung-gleichen-namens' if v.get('v05') else None
        out.append((b, grund))
    return out


# ---------------------------------------------------------------- T04

BEZ = re.compile(r'^(?P<k>§§?|Art(?:ikel|\.)?|Anlagen?|Anl\.)\s*(?P<a>[0-9]+[a-zA-Z]{0,2}|[IVXLC]+[a-z]?)\b'
                 r'(?:\s*(?:bis|-|–|und|u\.|,)\s*(?:§|Art\.?|Artikel)?\s*(?P<b>[0-9]+[a-zA-Z]{0,2}|[IVXLC]+)\b)?(?:\s+(?P<rest>.*))?$')
NUR_NR = re.compile(r'^(?P<a>[0-9]+[a-z]?)(?:\s*(?:bis|-|–)\s*(?P<b>[0-9]+[a-z]?))?$')
WEG = re.compile(r'^\(?\s*(?:weggefallen|aufgehoben|gestrichen|entfallen|-+|–)\s*\)?\.?$', re.I)
GLIED = re.compile(r'^(?:[A-ZÄÖÜ][a-zäöüß]+(?:r|s)?\s+)?(?:Abschnitt|Unterabschnitt|Teil|Kapitel|Titel|Untertitel|Buch|ABSCHNITT|TEIL|KAPITEL|BUCH)\b'
                   r'|^(?:Abschnitt|Unterabschnitt|Teil|Kapitel|Titel|Buch)\s+[0-9IVX]+[a-z]?\b|:\s*$')
SPANNE = re.compile(r'\(§§\s*(\d+[a-z]*)\s*(?:-|–|bis)\s*(\d+[a-z]*)\)')
ZITAT = re.compile(r'^(?:des|der|zum|zur|Kapitel)\b|Einigungsvertrag')
KUENFTIG = re.compile(r'zukünftig in Kraft|künftig in Kraft', re.I)
KOPF = re.compile(r'^(?:Inhaltsübersicht|Inhaltsverzeichnis)$')


def norm_titel(t):
    t = (t or '').translate(UML).lower()
    t = re.sub(r'\((?:weggefallen|aufgehoben)\)|\(zu (?:den )?(?:§§?|art\.?|artikel|nummer|nr\.)[^)]*\)', '', t)
    return re.sub(r'[^a-z0-9]+', '', t)


FUELLWORT = {'der', 'die', 'das', 'den', 'dem', 'des', 'ein', 'eine', 'einer', 'eines', 'einem', 'einen', 'von', 'vom',
             'und', 'oder', 'sowie', 'für', 'bei', 'beim', 'auf', 'zu', 'zum', 'zur', 'im', 'in', 'an', 'am', 'mit', 'aus',
             'über', 'nach', 'gegen', 'durch', 'bzw', 'als'}


def inhaltswoerter(t):
    """Stämme der Inhaltswörter eines Titels, ohne Füllwörter, Zahl und Schreibweise („Basis-Schulung“, „Genehmigungen“)."""
    from .namen import stamm
    t = re.sub(r'\((?:weggefallen|aufgehoben)\)|\(zu (?:den )?(?:§§?|Art\.?|Artikel|Nummer|Nr\.)[^)]*\)', '', t or '')
    return frozenset(stamm(w).rstrip('ns') for w in re.findall(r'[A-Za-zÄÖÜäöüß]+(?:-[A-Za-zÄÖÜäöüß]+)*', t)
                     if w.lower() not in FUELLWORT)


def _art(k):
    return 'para' if k.startswith('§') else 'art' if k.startswith('Art') else 'anlage'


def toc_eintraege(text):
    """-> Liste (art, nummern, titel, zeile). Zeilenformen: „§ 1 | Titel“, „Titel | § 1“, „Titel | 1“
    unter einer Spalte „§§“, „§ 1 Titel“."""
    out = []
    bare = False
    for zeile in text.split('\n'):
        zellen = [c.strip() for c in zeile.split('|') if c.strip()]
        if not zellen:
            continue
        if zellen in (['§§'], ['§'], ['Art'], ['Artikel']):
            bare = True
            continue
        for c in zellen:   # „Kommanditgesellschaft auf Aktien (§§ 278 - 290)“: Spanne einer Gliederung
            for m in SPANNE.finditer(c):
                out.append(('para', m.group(1), m.group(2), '', zeile.strip()))
        if len(zellen) == 1 and zellen[0].startswith('('):
            continue
        treffer = None
        gliederung = any(GLIED.match(c) and not BEZ.match(c) for c in zellen)
        for i, c in enumerate(zellen):
            m = BEZ.match(c)
            if m:   # auch „Anlage 27“ allein in der Zeile, Titel in den Folgezeilen
                rest = [x for j, x in enumerate(zellen) if j != i]
                titel = ' '.join(rest + ([m.group('rest')] if m.group('rest') else []))
                treffer = (_art(m.group('k')), m.group('a'), m.group('b'), titel)
                break
        if not treffer and bare and len(zellen) >= 2:
            m = NUR_NR.match(zellen[-1])
            if m:
                treffer = ('para', m.group('a'), m.group('b'), ' '.join(zellen[:-1]))
        if not treffer:
            continue
        art, a, b, titel = treffer
        # steht eine Gliederungsangabe in derselben Zeile, gehört der Titel vielleicht zum Abschnitt: nicht vergleichen
        out.append((art, a, b, '' if gliederung else titel.strip(), zeile.strip()))
    return out


def nummer(x):
    m = re.match(r'(\d+)', x or '')
    return int(m.group(1)) if m else -1


def slug_von(art, nr):
    return norm_slug({'para': '§ ', 'art': 'Art ', 'anlage': 'Anlage '}[art] + nr)


def t04(G, beleg_fn):
    out = []
    tocs = [N for N in G['normen'] if KOPF.match(N['bez'] or '')]
    if not tocs:
        return out
    normen = {}
    bereiche = []
    for N in G['normen']:
        s = N['id'].rsplit('/', 1)[1].split('~')[0]
        if N.get('bereich'):
            b = N['bereich']
            bereiche.append((b['von'], b['bis'], N))
        if s not in normen or normen[s]['status'] != 'geltend':
            normen[s] = N

    def finde(slug):
        if slug in normen:
            return normen[slug]
        for von, bis, N in bereiche:
            pre = 'art-' if slug.startswith('art-') else ''
            if von.startswith(pre) and bis.startswith(pre):
                x, a, b = slug[len(pre):], von[len(pre):], bis[len(pre):]
                if x.isdigit() and a.isdigit() and b.isdigit() and int(a) <= int(x) <= int(b):
                    return N
        return None
    for T in tocs:
        text = '\n'.join(a['text'] for a in T['absaetze'])
        E = toc_eintraege(text)
        if len(E) < 3:
            continue
        treffer = sum(1 for art, a, _, _, _ in E if finde(slug_von(art, a)))
        if treffer < 0.5 * len(E):
            continue   # Übersicht eines anderen Regelwerks oder einer Anlage (ESO: Signale), nicht des Gesetzes
        bel = beleg_fn(G, T)
        gelistet = set()
        spannen = []   # „Erster Teil | §§ 1 - 22“: Übersicht nur bis zur Gliederung, die Spanne deckt ihre Normen
        arten = {art for art, _, _, _, _ in E}

        def befund(art_fehler, zeile, ziel, notiz, grund=None):
            out.append(({'code': 'T04', 'ort': T['id'], 'absatz': None, 'zitat': zeile[:220], 'ziel': ziel,
                         'ziel_absatz': None, 'stufe': 'kandidat', 'beleg': bel, 'notiz': notiz, 'vorschlag': '',
                         'ebene': 'norm', 'treffer': art_fehler + ': ' + (ziel.rsplit('/', 1)[1] if ziel else zeile[:60])},
                        grund))
        for art, nr, bis, titel, zeile in E:
            t_weg = bool(WEG.match(titel)) or bool(re.search(r'\((?:weggefallen|aufgehoben)\)\s*$', titel))
            if bis:
                spannen.append((art, nummer(nr), nummer(bis)))
                continue
            for nr in (nr,):
                slug = slug_von(art, nr)
                gelistet.add(slug)
                N = finde(slug)
                if N is None:
                    # ohne Titel (Artikel eines Änderungsgesetzes, nicht abgedruckt) oder Zitat („§ 23b des BImSchG“): kein Eintrag
                    if titel and not t_weg and not KUENFTIG.search(titel) and not ZITAT.match(titel):   # „(weggefallen)“ ohne Norm im Text ist kein Widerspruch
                        befund('eintrag-ohne-norm', zeile, f"{G['id']}/{slug}", f'Übersicht nennt {zeile[:60]}, im Text fehlt die Norm')
                    continue
                if N.get('bereich'):
                    continue
                if N['status'] == 'weggefallen' and titel and not t_weg:
                    befund('weggefallen-noch-betitelt', zeile, N['id'], f'Norm weggefallen, Übersicht führt sie als „{titel[:60]}“')
                elif N['status'] == 'geltend' and t_weg and any(a['text'].strip() for a in N['absaetze']):
                    befund('geltend-als-weggefallen', zeile, N['id'], 'Übersicht führt die Norm als weggefallen, im Text gilt sie')
                elif N['status'] == 'geltend' and titel and N['titel'] and not t_weg:
                    a, b = norm_titel(titel), norm_titel(N['titel'])
                    if a and b and a != b and not (a.startswith(b) or b.startswith(a)):
                        r = difflib.SequenceMatcher(None, a, b).ratio()
                        # gleiche Inhaltswörter („Inanspruchnahme der Genehmigung“ / „… von Genehmigungen“): nur Schreibweise
                        befund('titel-weicht-ab' if r < 0.9 else 'titel-weicht-leicht-ab', zeile, N['id'],
                               f'Übersicht „{titel[:70]}“, Norm „{N["titel"][:70]}“',
                               'nur-schreibweise' if inhaltswoerter(titel) == inhaltswoerter(N['titel']) else None)
        # geltende Normen, die die Übersicht nicht nennt
        nach = False
        for N in G['normen']:
            if N is T:
                nach = True
                continue
            if not nach or N['status'] != 'geltend' or N.get('bereich'):
                continue
            s = N['id'].rsplit('/', 1)[1].split('~')[0]
            art = 'para' if re.fullmatch(r'\d+[a-z]*', s) else 'art' if re.fullmatch(r'art-\d+[a-z]*', s) else \
                'anlage' if s.startswith('anlage-') else None
            if art and art in arten and s not in gelistet and not any(
                    a == art and lo <= nummer(s.replace('art-', '').replace('anlage-', '')) <= hi for a, lo, hi in spannen):
                befund('norm-fehlt-in-uebersicht', N['bez'] + ' ' + (N['titel'] or ''), N['id'],
                       f'{N["bez"]} steht im Text, nicht in der Übersicht')
    return out


# ---------------------------------------------------------------- T05

NICHT_AUSF = re.compile(r'nicht ausf[üu]e?hrbar|nicht ausgef[üu]e?hrt|konnte nicht (?:ausgeführt|durchgeführt|eingearbeitet)'
                        r'|nicht eingearbeitet|nicht vollziehbar', re.I)
UNVOLLST = re.compile(r'dokumentarisch noch nicht abschlie(?:ß|ss)end bearbeitet|noch nicht (?:vollständig )?(?:eingearbeitet|berücksichtigt)', re.I)


def t05(G):
    out = []
    bel = f"https://www.gesetze-im-internet.de/{G['gii']}/index.html"
    for s in G.get('standangaben') or []:
        t = s.get('text', '')
        if s.get('typ') not in ('Sonst', 'Hinweis'):
            continue
        for art, rx, notiz in (('nicht-ausfuehrbar', NICHT_AUSF, 'Änderungsbefehl laut Vermerk nicht ausführbar'),
                               ('unvollstaendig', UNVOLLST, 'Konsolidierung laut Vermerk nicht abgeschlossen')):
            if rx.search(t):
                m = re.search(r'Art\.?\s*\d+[a-z]?(?:\s*Nr\.\s*\d+\w*)?[^,;]*?\b(?:G|V|Bek)\s+v\.\s*[\d.]+\s+(?:I|II)\s+(?:Nr\.\s*)?\d+(?:,\s*\d+)?', t)
                out.append(({'code': 'T05', 'ort': G['id'], 'absatz': None, 'zitat': f"{s['typ']}: {t}"[:300],
                             'ziel': None, 'stufe': 'kandidat', 'beleg': bel, 'notiz': notiz, 'vorschlag': '',
                             'ebene': 'gesetz', 'treffer': f"{art}: {m.group(0) if m else t[:80]}"}, None))
                break
    return out
