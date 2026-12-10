"""Liest ein Gesetz aus dem XML von gesetze-im-internet.de in das Normmodell.

Ein Gesetz wird zu einem dict nach dem Datenvertrag (PLAN.md), noch ohne Verweise.
Nur Standardbibliothek.
"""
import re
import xml.etree.ElementTree as ET

from .kennung import gesetz_kennung, norm_slug

GII = 'https://www.gesetze-im-internet.de/'

STRICH = re.compile(r'[\s\-–—.]+')
WEG = re.compile(r'^\s*[\(\[]?\s*(?:weggefallen|aufgehoben|gestrichen|entfallen|nicht mehr anzuwenden)\s*[\)\]]?\s*\.?\s*$', re.I)
KUENFTIG = re.compile(r'künftig in Kraft|noch nicht in Kraft', re.I)
KUENFTIG_FN = re.compile(r'\+\+\+[^+]*Tr(?:itt|eten)\s+gem\.[^+]*in Kraft\s*\+\+\+')
ABSATZ_KOPF = re.compile(r'^\((\d+[a-z]?)\)\s*')
# „(3) und (4) (weggefallen)“, „(1) u. (2) (Änderungsvorschriften)“, „(2) bis (5) …“
ABSATZ_BEREICH = re.compile(r'^\((\d+[a-z]?)\)\s*(und|u\.|bis|,|-|–)\s*\((\d+[a-z]?)\)\s*')


def absatz_nummern(a):
    """Alle Absatznummern, die ein Absatz trägt: „(3) und (4)“ trägt 3 und 4, „(2) bis (5)“ trägt 2 bis 5."""
    if not a.get('nr'):
        return []
    bis = a.get('bis')
    if not bis:
        return [a['nr']]
    if a['nr'].isdigit() and bis.isdigit() and int(bis) - int(a['nr']) < 50:
        return [str(k) for k in range(int(a['nr']), int(bis) + 1)]
    return [a['nr'], bis]
ART_CONTAINER = re.compile(r'^Art(?:ikel)?\s+(\d+[a-z]?|[IVXL]+)$')

# Elemente, deren Inhalt nicht in den Normtext gehört (Fußnotenverweise, Fußnoten im Text)
SKIP = {'FnR', 'Footnote', 'Footnotes', 'FnArea', 'IMG', 'FILE', 'colspec', 'thead_skip'}
BLOCK = {'P', 'Title', 'Subtitle', 'pre', 'TOC'}


class Render:
    """Wandelt einen XML-Teilbaum in Text mit Zeilenumbrüchen um."""

    def __init__(self):
        self.parts = []
        self.tabelle = False

    def nl(self):
        self.parts.append('\n')

    def walk(self, e):
        tag = e.tag
        if tag in SKIP:
            self.tail(e)
            return
        if tag == 'table':
            self.tabelle = True
            self.nl()
            for row in e.iter('row'):
                cells = [' '.join(''.join(en.itertext()).split()) for en in row.findall('entry')]
                self.parts.append(' | '.join(cells))
                self.nl()
            self.tail(e)
            return
        if tag == 'BR':
            self.nl()
            self.tail(e)
            return
        if tag == 'DT':
            self.nl()
        if tag in BLOCK:
            self.nl()
        if e.text:
            self.parts.append(e.text)
        for c in e:
            self.walk(c)
        if tag == 'DT':
            self.parts.append(' ')
        if tag in BLOCK or tag == 'DL':
            self.nl()
        self.tail(e)

    def tail(self, e):
        if e.tail:
            self.parts.append(e.tail)

    def text(self):
        raw = ''.join(self.parts)
        lines = []
        for ln in raw.split('\n'):
            ln = re.sub(r'[ \t\r\f\v ]+', ' ', ln).strip()
            if ln:
                lines.append(ln)
        return '\n'.join(lines)


def render(el):
    if el is None:
        return '', False
    r = Render()
    if el.text:
        r.parts.append(el.text)
    for c in el:
        r.walk(c)
    return r.text(), r.tabelle


def naechste(vor, nr):
    """Ist Absatz nr der Nachfolger von vor? (2 -> 3, 2 -> 2a, 2a -> 3, 2a -> 2b)"""
    a, b = re.fullmatch(r'(\d+)([a-z]?)', vor), re.fullmatch(r'(\d+)([a-z]?)', nr)
    if not a or not b:
        return False
    va, vb = int(a.group(1)), int(b.group(1))
    return (vb == va + 1 and not b.group(2)) or (vb == va and b.group(2) > a.group(2))


def absaetze(content):
    """Teilt den Inhalt einer Norm in Absätze. Ein Absatz beginnt mit „(n)“ am Anfang eines P."""
    out = []
    if content is None:
        return out
    blocks = []
    for child in content:
        t, tab = render_el(child)
        if t:
            blocks.append((t, tab))
    if content.text and content.text.strip():
        blocks.insert(0, (content.text.strip(), False))
    def kopf(zeile, tab):
        """Absatznummer am Zeilenanfang (in Tabellen auch nach leerer erster Zelle „| (7)“) und Bereichsende."""
        z = zeile.lstrip('| ') if tab else zeile
        m = ABSATZ_KOPF.match(z)
        if not m:
            return None, None
        mb = ABSATZ_BEREICH.match(z)
        return m.group(1), (mb.group(3) if mb else None)

    zitat = None   # nach „… in folgender Fassung anzuwenden:“ gehören fremde Absatznummern zum Zitat
    for t, tab in blocks:
        # Ein Absatz beginnt am Anfang eines Blocks, oder mitten im Block nach einer Aufzählung,
        # wenn die Zeile mit der nächsten Absatznummer beginnt („… ausübt.\n(2) Die …“).
        # In Tabellen nur, wenn die Norm schon nummerierte Absätze hat oder die Tabelle mit „(1)“ beginnt
        # (EBO §§ 11 und 15 setzen ihre Absätze in eine Layouttabelle).
        teile = [t]
        absatztabelle = tab and (any(a['nr'] for a in out) or ABSATZ_KOPF.match(t))
        if (not tab or absatztabelle) and '\n' in t:
            teile = []
            letzte = (out[-1].get('bis') or out[-1]['nr']) if out else None
            for zeile in t.split('\n'):
                nr, bis = kopf(zeile, tab)
                if teile and nr and letzte and naechste(letzte, nr):
                    teile.append(zeile)
                    letzte = bis or nr
                elif teile:
                    teile[-1] += '\n' + zeile
                else:
                    teile.append(zeile)
                    if nr:
                        letzte = bis or nr
        for t in teile:
            nr, bis = kopf(t, tab)
            if nr and zitat and not naechste(zitat, nr):
                nr = None
            if nr or not out:
                out.append({'nr': nr, 'text': t, 'tabelle': tab})
                if bis:
                    out[-1]['bis'] = bis
                zitat = None
            else:
                out[-1]['text'] += '\n' + t
                out[-1]['tabelle'] = out[-1]['tabelle'] or tab
            if out[-1]['nr'] and t.rstrip().endswith(':'):
                zitat = zitat or out[-1].get('bis') or out[-1]['nr']
    for a in out:
        kopf = ABSATZ_BEREICH if a.get('bis') else ABSATZ_KOPF
        if a['nr'] is not None and WEG.match(kopf.sub('', a['text'], count=1)):
            a['weggefallen'] = True
        if not a['tabelle']:
            del a['tabelle']
    return out


def render_el(el):
    r = Render()
    r.walk(el)
    return r.text(), r.tabelle


def _t(md, tag):
    v = md.findtext(tag)
    return re.sub(r'\s+', ' ', v).strip() if v else None


def lese_gesetz(pfad, gii_slug):
    root = ET.parse(pfad).getroot()
    gid = gesetz_kennung(gii_slug)
    G = {'id': gid, 'gii': gii_slug, 'abk': None, 'amtabk': None, 'titel': None, 'langtitel': None,
         'ausfertigung': None, 'stand': '', 'standangaben': [], 'quelle': GII + gii_slug + '/',
         'hinweis': '', 'gliederung': [], 'normen': []}
    norms = list(root.iter('norm'))
    gl_aktuell = None
    gl_bez = ''
    seen = {}
    for i, n in enumerate(norms):
        md = n.find('metadaten')
        if md is None:
            continue
        if i == 0:
            G['abk'] = _t(md, 'jurabk')
            G['amtabk'] = _t(md, 'amtabk')
            G['langtitel'] = _t(md, 'langue')
            G['titel'] = _t(md, 'kurzue') or G['langtitel']
            G['ausfertigung'] = _t(md, 'ausfertigung-datum')
            for sa in md.findall('standangabe'):
                typ, kom = _t(sa, 'standtyp'), _t(sa, 'standkommentar')
                G['standangaben'].append({'typ': typ, 'text': kom})
            G['stand'] = ' '.join(s['text'] or '' for s in G['standangaben'] if s['typ'] == 'Stand')
            G['hinweis'] = render(n.find('textdaten/fussnoten/Content'))[0]
        ge = md.find('gliederungseinheit')
        enbez = _t(md, 'enbez') or ''
        content = n.find('textdaten/text/Content')
        hat_text = content is not None and ''.join(content.itertext()).strip() != ''
        if ge is not None:
            kz = _t(ge, 'gliederungskennzahl') or str(len(G['gliederung']))
            gb = _t(ge, 'gliederungsbez') or ''
            gt = _t(ge, 'gliederungstitel') or ''
            if not enbez and not hat_text:
                gidg = f'{gid}/gliederung/{kz}'
                if any(x['id'] == gidg for x in G['gliederung']):
                    gidg += f'-{len(G["gliederung"])}'
                G['gliederung'].append({'id': gidg, 'bez': gb, 'titel': gt, 'ebene': max(1, len(kz) // 3)})
                gl_aktuell, gl_bez = gidg, gb
                continue
        if i == 0 and not hat_text:
            continue
        if not enbez and not hat_text:
            continue
        if enbez:
            bez = enbez
            if ge is not None and ART_CONTAINER.match(_t(ge, 'gliederungsbez') or '') and enbez.startswith('§'):
                bez = (_t(ge, 'gliederungsbez') or '') + ' ' + enbez
        elif ge is not None:
            bez = _t(ge, 'gliederungsbez') or 'Text'
        else:
            bez = 'Text' if i else 'Vorspann'
        titel = render(md.find('titel'))[0].replace('\n', ' ')
        abs_ = absaetze(content)
        body = '\n'.join(a['text'] for a in abs_)
        # „(XXXX)“ ist bei GII nur ein Platzhalter; was er bedeutet, sagt der Titel:
        # „(weggefallen)“, „(zukünftig in Kraft)“, „Änderungsvorschriften“ …
        weg = bool(WEG.match(titel)) or bool(WEG.match(body)) or (
            not body and bool(re.search(r'weggefallen|aufgehoben', titel, re.I))) or (
            # ohne Titel steht „-“ (GII-Seite „----“) für eine aufgehobene Vorschrift: HdlKlG § 6, 3. ÜberlG §§ 1 bis 15;
            # mit Titel heißt ein bloßer Strich nur „Text nicht abgedruckt“
            not titel and (bool(STRICH.fullmatch(body)) if body else bez.startswith('(XXXX)')))
        fn_text = render(n.find('textdaten/fussnoten/Content'))[0]
        kuenftig = not weg and (bool(KUENFTIG.search(titel)) or (not body and bool(KUENFTIG_FN.search(fn_text))))
        slug = norm_slug(bez)
        if not slug:
            slug = 'text'
        if slug in seen:
            seen[slug] += 1
            slug = f'{slug}~{seen[slug]}'
        else:
            seen[slug] = 1
        N = {'id': f'{gid}/{slug}', 'bez': bez.replace('(XXXX) ', ''), 'titel': titel,
             'status': 'weggefallen' if weg else 'zukuenftig' if kuenftig else 'geltend', 'gliederung': gl_aktuell,
             'absaetze': abs_, 'verweise': []}
        if fn_text:
            N['fussnote'] = fn_text
        # Sammelbezeichnungen: „§§ 73 bis 76“, „Art 16 u. 17“, „§§ 22 u 23 (weggefallen)“
        if bez.startswith('(XXXX)') or re.match(r'(?:§|Art)', bez):
            b = bereich(bez)
            if b:
                N['bereich'] = b
        G['normen'].append(N)
    return G


BER = re.compile(r'^(?:\(XXXX\)\s*)?(§§?|Art)\s*(\d+[a-z]*)((?:\s*(?:bis|und|u\.?|,|-|–)\s*(?:Art\s*)?\d+[a-z]*)+)')


def bereich(bez):
    """„§§ 73 bis 76“, „Art 16 u. 17“, „§ 10, 10a und 11“ -> erste und letzte Nummer."""
    m = BER.match(bez)
    if not m:
        return None
    pre = 'art-' if m.group(1) == 'Art' else ''
    letzte = re.findall(r'\d+[a-z]*', m.group(3))[-1]
    return {'von': pre + m.group(2), 'bis': pre + letzte}
