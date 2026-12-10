"""Strang D, Sachsen-Anhalt: Prototyp Datenvertrag und erster Lint.

Eingabe: von Hand im Browser geöffnete Einzelnormen in laender/st/cache/*.txt
(Kopfzeilen mit @feld, danach Absätze „(1) …“) und Portal-Trefferlisten als .tsv.
Kein Abruf aus dem Netz: robots.txt des Portals sperrt Programme, siehe quellen.md.

Ausgabe:
  daten/st/<gesetz>.json        nach Datenvertrag (PLAN.md), je Gesetz nur die geladenen Normen
  laender/st/kandidaten.jsonl   Befundformat des Plans, stufe=kandidat

Bundesverweise werden gegen daten/bund/ (Strang A) aufgelöst, sonst roh gelassen.
Nur Standardbibliothek.  Aufruf:  python3 laender/st/bauen.py
"""
import datetime
import glob
import json
import os
import re

WURZEL = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
CACHE = os.path.join(WURZEL, 'laender', 'st', 'cache')
AUS_DATEN = os.path.join(WURZEL, 'daten', 'st')
AUS_KAND = os.path.join(WURZEL, 'laender', 'st', 'kandidaten.jsonl')
BUND_INDEX = os.path.join(WURZEL, 'daten', 'bund-index.json')
BUND_DIR = os.path.join(WURZEL, 'daten', 'bund')
HEUTE = datetime.date(2026, 12, 10)

# --------------------------------------------------------------------------- Einlesen

def lies_cache(pfad):
    kopf, text, fussnote = {}, [], None
    for zeile in open(pfad, encoding='utf-8'):
        zeile = zeile.rstrip('\n')
        if zeile.startswith('@fussnote '):
            fussnote = zeile[len('@fussnote '):]
        elif zeile.startswith('@'):
            k, _, v = zeile[1:].partition(' ')
            kopf[k] = v.strip()
        elif zeile.strip():
            text.append(zeile.strip())
    absaetze = []
    for t in text:
        m = re.match(r'\((\d+[a-z]?)\)\s*(.*)', t)
        if m:
            absaetze.append({'nr': m.group(1), 'text': m.group(2)})
        elif absaetze:
            absaetze[-1]['text'] += ' ' + t
        else:
            absaetze.append({'nr': '0' if t.startswith('(zu ') else '1', 'text': t})
    return kopf, absaetze, fussnote


def normkennung(bez):
    bez = bez.replace(' ', ' ').strip()
    m = re.match(r'§\s*(\d+\s*[a-z]?)', bez)
    if m:
        return m.group(1).replace(' ', '')
    m = re.match(r'Art(?:ikel|\.)\s*(\d+[a-z]?)', bez)
    if m:
        return 'art-' + m.group(1)
    return re.sub(r'[^a-z0-9]+', '-', bez.lower()).strip('-')


def iso(d):
    t, m, j = d.split('.')
    return f'{j}-{m}-{t}'

# --------------------------------------------------------------------------- Bundesindex

ENDUNGEN = ('es', 'en', 'em', 'er', 'e', 's', 'n')


def stamm(w):
    w = w.lower().replace('ß', 'ss').replace('-', '')
    for e in ENDUNGEN:
        if w.endswith(e) and len(w) - len(e) >= 3:
            return w[:-len(e)]
    return w


def staemme(text):
    return tuple(stamm(w) for w in re.findall(r'[A-Za-zÄÖÜäöüß0-9-]+', text))


class Bund:
    """Name → Bundeskennung; Normbestand je Gesetz lazy aus daten/bund/<id>.json."""

    def __init__(self):
        self.da = os.path.exists(BUND_INDEX)
        self.namen, self.abk, self._normen = {}, {}, {}
        if not self.da:
            return
        for g in json.load(open(BUND_INDEX, encoding='utf-8')):
            titel = g.get('titel') or ''
            for form in {titel, re.sub(r'\s*\([^()]*\)', '', titel).strip()}:
                if form:
                    self.namen.setdefault(staemme(form), g['id'])
            for kurz in re.findall(r'\(([^()]*)\)', titel):
                for teil in re.split(r'\s+[-–]\s+', kurz):
                    if re.search(r'(gesetz|ordnung|gesetzbuch)$', teil.strip(), re.I):
                        self.namen.setdefault(staemme(teil), g['id'])
            for a in (g.get('abk'), g.get('amtabk')):
                if a:
                    self.abk.setdefault(a, g['id'])
        # Langtitel aus dem Inhaltsverzeichnis von gesetze-im-internet.de (der Index führt teils nur Kurztitel)
        toc = os.path.join(WURZEL, 'korpus', 'gii-toc.xml')
        if os.path.exists(toc):
            per_gii = {g['gii']: g['id'] for g in json.load(open(BUND_INDEX, encoding='utf-8'))}
            xml = open(toc, encoding='utf-8').read()
            for titel, slug in re.findall(r'<title>(.*?)</title>\s*<link>[^<]*?/([^/<]+)/xml\.zip</link>', xml, re.S):
                titel = titel.replace('&quot;', '"').replace('&amp;', '&')
                if slug in per_gii:
                    for form in {titel, re.sub(r'\s*\([^()]*\)', '', titel).replace('*)', '').strip()}:
                        self.namen.setdefault(staemme(form), per_gii[slug])

    def gesetz(self, name):
        """Längster Anfang von name, der ein Bundesgesetz benennt."""
        st = staemme(name)
        for n in range(min(len(st), 14), 0, -1):
            if st[:n] in self.namen:
                return self.namen[st[:n]], n
        return None, 0

    def normen(self, gid):
        if gid not in self._normen:
            pfad = os.path.join(BUND_DIR, gid.split('/', 1)[1] + '.json')
            d = json.load(open(pfad, encoding='utf-8')) if os.path.exists(pfad) else {'normen': []}
            self._normen[gid] = {n['id']: n for n in d['normen']}
        return self._normen[gid]

# --------------------------------------------------------------------------- Verweise

ZAHL = r'\d+\s?[a-z]?\b'
TEIL = r'(?:Abs\.|Absatz|Absätze|Satz|Sätze|Nr\.|Nrn\.|Buchst\.|Halbsatz|Alt\.)'
PARA = re.compile(r'(§§?)\s*(' + ZAHL + r')((?:\s*' + TEIL + r'\s*\d*\s?[a-z]?\b(?:\s*(?:,|und|bis|oder)\s*\d+\s?[a-z]?\b(?!\.))*)*)')
# Name eines Gesetzes am Anfang eines Textstücks: bis zum ersten Wort auf -gesetz, -ordnung, -gesetzbuch
NAMENSKERN = re.compile(r'((?:[\w\-äöüßÄÖÜ]+\s+){0,9}?[\w\-äöüßÄÖÜ]*(?:[Gg]esetz(?:es|s)?|[Gg]esetzbuch(?:es|s)?|[Oo]rdnung)\b'
                        r'(?:\s+(?:des Landes\s+)?Sachsen-Anhalt)?)')
# Ein Gesetz, nach dem eine Aufzählung bloßer Paragrafen folgt: „nach dem Zweiten Wohnungsbaugesetz …: … § 83“
KONTEXTGESETZ = re.compile(r'\b(?:nach dem|des|dem)\s+(?:[A-ZÄÖÜ][\w\-äöüß]*\s+){0,4}[A-ZÄÖÜ][\w\-äöüß]*?(?<!Ver)'
                           r'(?:gesetz|gesetzes|ordnung)\b(?!\s+(?:des Landes|Sachsen))')
VERBINDER = re.compile(r'\s*(?:,|und|oder|sowie|bis)\s*$')
GENERISCH = re.compile(r'(?:Gesetz(?:es|s)?|Verordnung|Ordnung)')
NAMENSENDE = re.compile(r'[^;,()]*?(?=\s+vom\s|\s+in der\s|\s+(?:ist|sind|gilt|gelten|findet|obliegt|anzuwenden|für|'
                        r'noch|eingeleitet|vorgesehenen|zuständig|sowie)\b|[;()]|,(?!\s+[A-ZÄÖÜ]\w+\s+und\s)|\.\s|$)')


def gesetzesname(name):
    """Der Gesetzesname am Anfang von name.  '' = bloßes „des Gesetzes“ (Rückbezug), None = kein Name.

    Zusammengesetzte Namen enden am Wort auf -gesetz/-ordnung („Bundesnaturschutzgesetzes“, „Verwaltungs-
    verfahrensgesetzes Sachsen-Anhalt“); generische laufen weiter („Gesetzes über Ordnungswidrigkeiten“,
    „Dritten Gesetzes zur Änderung der Bauordnung des Landes Sachsen-Anhalt“)."""
    k = NAMENSKERN.match(name)
    if not k:
        return None
    kopf = k.group(1)
    letztes = kopf.split()[-1]
    if not GENERISCH.fullmatch(letztes):
        return kopf
    rest = name[k.end(1):]
    if re.match(r'\s+(?:über|zur|zum|zu|des|der|für)\b', rest):
        ende = NAMENSENDE.match(rest)
        return kopf + (ende.group(0) if ende else re.match(r'[^;()]{0,80}', rest).group(0))
    return '' if len(kopf.split()) == 1 else kopf
EU = re.compile(r'(Richtlinie|Verordnung)\s*(?:\((EWG|EG|EU|EURATOM)\)\s*Nr\.\s*(\d+)/(\d{2,4})|(\d{2,4})/(\d+)/(EWG|EG|EU))')
VOLLZITAT = re.compile(r'(?:des|der|dem|den)\s+((?:[A-ZÄÖÜ][\w\-äöüß]*\s+|(?:über|zur|zum|für|von|und|des|der|die|den|dem|in|im|bei|auf)\s+){0,12}?'
                       r'[A-ZÄÖÜ][\w\-äöüß]*(?:gesetz(?:es|buch(?:es|s)?)?|ordnung|verordnung|vertrag(?:es|s)?))'
                       r'(?:\s+in der[^;()]*?Fassung)?\s+vom\s+(\d{1,2})\.\s+(\w+)\s+(\d{4})')
LANDNAME = re.compile(r'Sachsen-Anhalt|des Landes|LSA\b|Investitionserleichterungsgesetz')
MONATE = {m: i + 1 for i, m in enumerate(['Januar', 'Februar', 'März', 'April', 'Mai', 'Juni', 'Juli', 'August',
                                          'September', 'Oktober', 'November', 'Dezember'])}

# Bekannte Fakten zu EU-Akten (Strang B prüft künftig gegen EUR-Lex; hier nur, was sicher ist)
EU_STAND = {
    '31985L0337': ('aufgehoben', 'aufgehoben und ersetzt durch Richtlinie 2011/92/EU (Kodifizierung)'),
    '32006L0042': ('laeuft-aus', 'Maschinenrichtlinie, ab 20.01.2027 aufgehoben durch Verordnung (EU) 2023/1230; '
                                 'die Landesfassung ist bis 19.01.2027 befristet, eine Folgefassung ist also vorgesehen'),
}


def celex(m):
    if m.group(2):  # Verordnung (EU) Nr. 305/2011
        jahr = m.group(4)
        jahr = jahr if len(jahr) == 4 else ('19' + jahr if int(jahr) > 50 else '20' + jahr)
        return f'3{jahr}R{int(m.group(3)):04d}'
    a, b = m.group(5), m.group(6)
    jahr, nr = (a, b) if len(a) == 4 or int(a) > 50 or m.group(7) == 'EU' else (b, a)
    jahr = jahr if len(jahr) == 4 else ('19' + jahr if int(jahr) > 50 else '20' + jahr)
    art = 'L' if m.group(1) == 'Richtlinie' else 'R'
    return f'3{jahr}{art}{int(nr):04d}'


def finde_verweise(text, absatz, gesetz_id, bund):
    out = []
    for m in PARA.finditer(text):
        nach = text[m.end():m.end() + 160]
        roh_ende = m.end()
        ziel, art, ergebnis = None, 'intern', 'unpruefbar'
        nm = re.match(r'\s*(?:in der[^;]{0,60}?Fassung\s+)?(?:des|der)\s+(.{3,150})', nach)
        name = nm.group(1) if nm else ''
        nr = m.group(2).replace(' ', '')
        voll = gesetzesname(name) if nm and name[:1].isupper() else None
        if voll == '':
            art = 'unaufgeloest'  # „des Gesetzes“: Rückbezug auf ein zuvor genanntes Gesetz, hier nicht aufgelöst
        if voll:
            roh_ende = m.end() + nm.start(1) + len(voll)
            amtsblatt = text[roh_ende:roh_ende + 80]
            if LANDNAME.search(voll) or 'GVBl. LSA' in amtsblatt:
                art = 'land'
            else:
                gid, n = bund.gesetz(voll) if bund.da else (None, 0)
                if gid:
                    art = 'extern'
                    ziel = f'{gid}/{nr}'
                    normen = bund.normen(gid)
                    if ziel not in normen:
                        ergebnis = 'fehlt'
                    elif normen[ziel]['status'] != 'geltend':
                        ergebnis = 'weggefallen'
                    else:
                        ergebnis = 'ok'
                else:
                    art = 'unaufgeloest'
                    # Nur mit Bundes-Fundstelle sicher Bundesrecht; sonst kann es ein Landesgesetz sein
                    if bund.da and re.match(r'[^;]{0,60}?BGBl', text[roh_ende:roh_ende + 80]):
                        ergebnis = 'gesetz-nicht-im-bestand'
        elif art != 'unaufgeloest':
            vorher = text[max(0, m.start() - 300):m.start()]
            k = list(KONTEXTGESETZ.finditer(vorher))
            if k and not re.search(r';\s*\d+\.\s', vorher[k[-1].end():]):
                art = 'unaufgeloest'  # bloßer Paragraf im Satz über ein zuvor genanntes Gesetz
            else:
                ziel = f'{gesetz_id}/{nr}'
        out.append({'absatz': absatz, 'von': m.start(), 'bis': roh_ende, 'roh': text[m.start():roh_ende].strip(),
                    'ziel': ziel, 'ziel_absatz': None, 'art': art, 'ergebnis': ergebnis, 'historisch': False})
    # Aufzählungen „§ 6 Satz 1 und § 11 des Gesetzes X“: das Gesetz des letzten Glieds gilt für alle
    for a, b in reversed(list(zip(out, out[1:]))):
        if a['art'] == 'intern' and b['art'] in ('extern', 'land', 'unaufgeloest') and \
                VERBINDER.fullmatch(text[a['bis']:b['von']]):
            nr = a['ziel'].rsplit('/', 1)[1]
            a['art'] = b['art']
            a['ziel'] = (b['ziel'].rsplit('/', 1)[0] + '/' + nr) if b['ziel'] and b['art'] == 'extern' else None
            if a['ziel']:
                normen = bund.normen(a['ziel'].rsplit('/', 1)[0])
                a['ergebnis'] = 'ok' if normen.get(a['ziel'], {}).get('status') == 'geltend' else \
                    ('fehlt' if a['ziel'] not in normen else 'weggefallen')
            else:
                a['ergebnis'] = b['ergebnis']
    for m in EU.finditer(text):
        c = celex(m)
        stand = EU_STAND.get(c, ('unpruefbar', ''))[0]
        out.append({'absatz': absatz, 'von': m.start(), 'bis': m.end(), 'roh': m.group(0), 'ziel': f'eu/{c}',
                    'ziel_absatz': None, 'art': 'eu',
                    'ergebnis': {'aufgehoben': 'weggefallen'}.get(stand, 'unpruefbar'), 'historisch': False})
    # Vollzitate ohne Paragraf: „des Zweiten Wohnungsbaugesetzes in der Fassung vom …“
    for m in VOLLZITAT.finditer(text):
        if any(v['von'] <= m.start() < v['bis'] + 40 for v in out):
            continue
        name = m.group(1)
        danach = text[m.end():m.end() + 40]
        if LANDNAME.search(name) or 'GVBl. LSA' in danach:
            continue
        # Änderungshistorie („zuletzt geändert durch Artikel 2 des Gesetzes … vom …“) ist kein Normverweis
        segment = text[max(0, m.start() - 160):m.start()]
        historisch = bool(re.search(r'geändert durch[^;:]*$', segment))
        gid, _ = bund.gesetz(name) if bund.da else (None, 0)
        bundesfundstelle = 'BGBl' in danach
        out.append({'absatz': absatz, 'von': m.start(), 'bis': m.end(), 'roh': m.group(0), 'ziel': gid,
                    'ziel_absatz': None, 'art': 'extern' if gid else 'unaufgeloest',
                    'ergebnis': 'ok' if gid else ('gesetz-nicht-im-bestand' if bund.da and bundesfundstelle
                                                  else 'unpruefbar'),
                    'historisch': historisch})
    return sorted(out, key=lambda v: v['von'])

# --------------------------------------------------------------------------- Lint

ALTE_BEHOERDE = {
    r'Regierungspräsidi(?:um|en|ums)': 'Regierungspräsidien LSA zum 1.1.2004 aufgelöst; Aufgaben nach § 2 VwAEG auf das '
                                       'Landesverwaltungsamt übergeleitet (überholt, nicht unbedingt falsch)',
    r'Bezirksregierung(?:en)?': 'Bezirksregierungen LSA 1998 in Regierungspräsidien umbenannt, 2004 aufgelöst',
    r'Deutsche[n]? Ausgleichsbank': 'Deutsche Ausgleichsbank 2003 in der KfW aufgegangen',
    r'Recht der Europäischen Gemeinschaften|Europäischen Gemeinschaft(?:en)?\b': 'seit 1.12.2009 Europäische Union '
                                                                                 '(Vertrag von Lissabon)',
    r'Deutschen Demokratischen Republik|\bDDR\b': 'Bezug auf die DDR; häufig gewollt (Überleitung, Rehabilitierung)',
}
NACHFOLGER = {
    'Zivilschutzgesetz': 'Zivilschutzgesetz 2009 neu gefasst als Zivilschutz- und Katastrophenhilfegesetz (ZSKG); '
                         '§ 10 Aufenthaltsregelung besteht dort fort: Zitat überholt, Inhalt auffindbar',
    'Zweiten Wohnungsbaugesetz': 'II. WoBauG zum 1.1.2002 durch das Wohnraumförderungsgesetz abgelöst',
    'Bundessozialhilfegesetz': 'BSHG zum 1.1.2005 durch SGB XII abgelöst; zitiert wird hier das '
                               'Landes-Ausführungsgesetz dazu',
}
ALTE_WAEHRUNG =r'Deutsche[n]? Mark|\bDM\b|Pfennig|Reichsmark'
ALTE_SCHREIBUNG = r'\b(?:daß|muß|läßt|beläßt|überläßt|Paß|paß\w*|Schluß|gewiß|Anlaß|Erlaß)\b'
AENDERUNGSBEFEHL = re.compile(r'werden die Worte|wird das Wort|durch die Worte|ersetzt')


def datum_moeglich(t, mon, j):
    try:
        datetime.date(int(j), MONATE[mon], int(t))
        return True
    except (ValueError, KeyError):
        return False


def lint(norm, gesetz_id, quelle):
    funde = []

    def fund(code, absatz, zitat, ziel='', notiz=''):
        funde.append({'code': code, 'ort': norm['id'], 'absatz': absatz, 'zitat': zitat, 'ziel': ziel,
                      'stufe': 'kandidat', 'beleg': quelle, 'notiz': notiz, 'vorschlag': ''})

    uebergang = 'Übergang' in norm['titel']
    for a in norm['absaetze']:
        t = a['text']
        befehl = bool(AENDERUNGSBEFEHL.search(t))
        for m in re.finditer(r'\b(\d{1,2})\.\s+(' + '|'.join(MONATE) + r')\s+(\d{4})', t):
            if not datum_moeglich(*m.groups()):
                fund('T01', a['nr'], m.group(0))
            elif uebergang and datetime.date(int(m.group(3)), MONATE[m.group(2)], int(m.group(1))) < HEUTE:
                fund('A01', a['nr'], t[max(0, m.start() - 60):m.end() + 20].strip(),
                     notiz='Stichtag in Übergangsvorschrift liegt in der Vergangenheit; lesen, ob erledigt')
        for m in re.finditer(r'\b(\w{3,})\s+\1\b', t):
            if m.group(1).lower() not in ('die', 'der', 'das', 'den', 'dem', 'des'):  # Relativpronomen
                fund('T02', a['nr'], m.group(0))
        # Aufzählung mit fehlendem Punkt: „1. …, 2 Mittel- … und 3. …“
        for m in re.finditer(r'\b(\d)\.\s[^;]{2,160}?,\s(\d)\s(?=[A-ZÄÖÜ][a-zäöü])([^;]{2,200}?)\s(\d)\.\s', t):
            if int(m.group(2)) == int(m.group(1)) + 1 and int(m.group(4)) == int(m.group(2)) + 1:
                fund('T03', a['nr'], m.group(2) + ' ' + m.group(3)[:40],
                     notiz='Gliederungsnummer ohne Punkt; prüfen, ob im GVBl. ebenso oder nur in der juris-Fassung')
        if not befehl:
            for m in re.finditer(ALTE_WAEHRUNG, t):
                fund('A02', a['nr'], t[max(0, m.start() - 40):m.end() + 20].strip())
        for muster, notiz in ALTE_BEHOERDE.items():
            for m in re.finditer(muster, t):
                fund('A03', a['nr'], t[max(0, m.start() - 50):m.end() + 30].strip(), notiz=notiz)
        for m in re.finditer(ALTE_SCHREIBUNG, t):
            fund('A04', a['nr'], m.group(0))
    for v in norm['verweise']:
        if v['historisch']:
            continue
        if v['art'] == 'extern' and v['ergebnis'] == 'weggefallen':
            fund('V01', v['absatz'], v['roh'], v['ziel'])
        elif v['art'] == 'extern' and v['ergebnis'] == 'fehlt':
            fund('V02', v['absatz'], v['roh'], v['ziel'])
        elif v['ergebnis'] == 'gesetz-nicht-im-bestand':
            bekannt = next((n for k, n in NACHFOLGER.items() if k in v['roh']), '')
            fund('V03', v['absatz'], v['roh'], notiz=bekannt or 'Gesetz nicht im geltenden Bundesbestand '
                                                                '(gesetze-im-internet.de); aufgehoben, umbenannt '
                                                                'oder Erkennungsfehler')
        elif v['art'] == 'eu' and v['ziel'].split('/')[1] in EU_STAND:
            fund('V04', v['absatz'], v['roh'], v['ziel'], EU_STAND[v['ziel'].split('/')[1]][1])
    return funde


def trefferliste(pfad):
    """Portal-Trefferliste (.tsv) → Kandidaten für Normen, deren Volltext nicht geladen ist."""
    funde = []
    for zeile in open(pfad, encoding='utf-8'):
        if zeile.startswith('#') or not zeile.strip():
            continue
        docid, abk, bez, titel, ab, zitat = zeile.rstrip('\n').split('\t')
        gid = 'st/' + re.sub(r'[^a-z0-9]+', '-', abk.lower().replace('ä', 'ae').replace('ö', 'oe')
                             .replace('ü', 'ue').replace(' st', '')).strip('-')
        ort = f'{gid}/{normkennung(bez)}'
        beleg = (f'https://www.landesrecht.sachsen-anhalt.de/bsst/document/{docid}' if docid != '?'
                 else 'https://www.landesrecht.sachsen-anhalt.de/bsst/search?query=Regierungspr%C3%A4sidium')
        for muster, notiz in ALTE_BEHOERDE.items():
            if re.search(muster, zitat):
                funde.append({'code': 'A03', 'ort': ort, 'absatz': '', 'zitat': zitat, 'ziel': '', 'stufe': 'kandidat',
                              'beleg': beleg, 'notiz': notiz + f'; nur Trefferauszug gelesen, gültig ab {ab}',
                              'vorschlag': ''})
    return funde

# --------------------------------------------------------------------------- Hauptlauf


def main():
    bund = Bund()
    gesetze, funde = {}, []
    for pfad in sorted(glob.glob(os.path.join(CACHE, '*.txt'))):
        kopf, absaetze, fussnote = lies_cache(pfad)
        gid = 'st/' + kopf['gesetz']
        g = gesetze.setdefault(gid, {
            'id': gid, 'abk': kopf.get('abk', ''), 'titel': kopf.get('titel', ''),
            'ausfertigung': None, 'stand': kopf.get('stand', ''),
            'quelle': re.sub(r'NN\d{11}$', '', kopf['quelle']), 'fundstelle': kopf.get('fundstelle', ''),
            'gliederungsnr': kopf.get('gliederungsnr', ''), 'gliederung': [], 'normen': [],
            'vollstaendig': False})
        m = re.search(r'vom (\d{1,2})\. (\w+) (\d{4})', g['titel'])
        if m and m.group(2) in MONATE:
            g['ausfertigung'] = f'{m.group(3)}-{MONATE[m.group(2)]:02d}-{int(m.group(1)):02d}'
        nid = f'{gid}/{normkennung(kopf["bez"])}'
        verweise = []
        for a in absaetze:
            verweise += finde_verweise(a['text'], a['nr'], gid, bund)
        if fussnote:
            verweise += [dict(v, absatz='fussnote') for v in finde_verweise(fussnote, 'fussnote', gid, bund)]
        von, _, bis = kopf.get('gueltig', '').partition(' bis ')
        norm = {'id': nid, 'bez': kopf['bez'], 'titel': kopf.get('normtitel', ''), 'status': 'geltend',
                'gliederung': None, 'gueltig_ab': von.strip() or None, 'gueltig_bis': bis.strip() or None,
                'auszug': kopf.get('auszug') == 'ja', 'absaetze': absaetze, 'verweise': verweise,
                'fussnote': fussnote, 'quelle': kopf['quelle']}
        g['normen'].append(norm)
        funde += lint(norm, gid, kopf['quelle'])
        if fussnote:
            funde += [dict(f, absatz='fussnote') for f in lint({**norm, 'absaetze': [{'nr': 'fussnote', 'text': fussnote}],
                                                                'verweise': []}, gid, kopf['quelle'])]
    for pfad in sorted(glob.glob(os.path.join(CACHE, '*.tsv'))):
        funde += trefferliste(pfad)

    # Doppelte (gleiche Stelle aus Volltext und Trefferliste) zusammenlegen, Volltext gewinnt
    gesehen, eindeutig = set(), []
    for f in funde:
        schluessel = (f['code'], f['ort'],
                      f['absatz'] if f['code'] == 'A01' else '' if f['code'] == 'A03' else f['zitat'][:30])
        if schluessel in gesehen:
            continue
        gesehen.add(schluessel)
        eindeutig.append(f)
    for i, f in enumerate(eindeutig, 1):
        f['id'] = f'ST-{f["code"]}-{i:06d}'

    os.makedirs(AUS_DATEN, exist_ok=True)
    for g in gesetze.values():
        g['normen'].sort(key=lambda n: (len(n['id']), n['id']))
        with open(os.path.join(AUS_DATEN, g['id'].split('/', 1)[1] + '.json'), 'w', encoding='utf-8') as f:
            json.dump(g, f, ensure_ascii=False, indent=1)
    felder = ['id', 'code', 'ort', 'absatz', 'zitat', 'ziel', 'stufe', 'beleg', 'notiz', 'vorschlag']
    with open(AUS_KAND, 'w', encoding='utf-8') as f:
        for x in eindeutig:
            f.write(json.dumps({k: x[k] for k in felder}, ensure_ascii=False) + '\n')

    vw = [v for g in gesetze.values() for n in g['normen'] for v in n['verweise']]
    zaehl = lambda xs, k: {w: sum(1 for x in xs if x[k] == w) for w in sorted({x[k] for x in xs})}
    print(f'Gesetze {len(gesetze)}, Normen {sum(len(g["normen"]) for g in gesetze.values())}, '
          f'Verweise {len(vw)}, Bundesindex {"ja" if bund.da else "nein"}')
    print('Verweise nach Art:', zaehl(vw, 'art'))
    print('Verweise nach Ergebnis:', zaehl(vw, 'ergebnis'))
    print('Kandidaten nach Code:', zaehl(eindeutig, 'code'))


if __name__ == '__main__':
    main()
