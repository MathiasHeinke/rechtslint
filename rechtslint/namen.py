"""Namensindex: Gesetzesnamen, Abkürzungen und Normbestand aller Gesetze.

Ein Name wird zu einer Folge von Wortstämmen. So passen „Bürgerliches Gesetzbuch“,
„des Bürgerlichen Gesetzbuchs“ und „Zivilprozeßordnung“/„Zivilprozessordnung“ aufeinander,
ohne dass Beugungsformen erzeugt werden müssen.
"""
import re

from .kennung import schluessel
from .korpus import absatz_nummern

WORT = re.compile(r"[A-Za-zÄÖÜäöüß0-9]+(?:-[A-Za-zÄÖÜäöüß0-9]+)*")
# Ein Name endet an diesen Zeichen; Kommas und Bindestriche zwischen Wörtern stören nicht.
NAMENSGRENZE = re.compile(r'[()\[\];:„“"»«\n]|\.(?:\s|$)')
ENDUNGEN = ('es', 'en', 'em', 'er', 'e', 's', 'n')
ALLGEMEIN = {'gesetz', 'verordnung', 'ordnung', 'bekanntmachung', 'anordnung', 'erlass', 'satzung', 'abkommen',
             'vertrag', 'grundgesetz_x', 'buch', 'richtlinie', 'beschluss', 'vereinbarung', 'protokoll',
             'uebereinkommen', 'übereinkomm', 'verfügung', 'bestimmung', 'erlaß'}

# Gattungswörter: „Kostenordnung für Maßnahmen nach …“ heißt im Text nicht „die Kostenordnung“ (die meint die KostO),
# „Rechtsverordnung (§ 30c)“ ist keine bestimmte Verordnung
GATTUNG = re.compile(r'(?:Kosten|Gebühren|Rechts|Durchführungs|Ausführungs|Einführungs|Übergangs|Bereinigungs|Verfassungs|Rahmen|'
                     r'Zustimmungs|Prüfungs|Vergütungs|Vergabe|Dach|Begleit|Kooperations|Landes|Bundes|Verwaltungs|Verfahrens|'
                     r'Geschäfts|Wahl|Haus|Zulassungs|Berufszugangs|Berg|Betriebs|Geheimschutz|Änderungs|Ergänzungs|Vertrags)?'
                     r'(?:[Gg]esetz|[Vv]erordnung|[Oo]rdnung|[Aa]nordnung)')

ORDNUNG = ['Ersten', 'Zweiten', 'Dritten', 'Vierten', 'Fünften', 'Sechsten', 'Siebten', 'Achten', 'Neunten',
           'Zehnten', 'Elften', 'Zwölften', 'Dreizehnten', 'Vierzehnten']
ORDNUNG_NOM = ['Erstes', 'Zweites', 'Drittes', 'Viertes', 'Fünftes', 'Sechstes', 'Siebtes', 'Achtes', 'Neuntes',
               'Zehntes', 'Elftes', 'Zwölftes', 'Dreizehntes', 'Vierzehntes']
ROEM = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI', 'XII', 'XIII', 'XIV']
SGB_GII = {1: 'sgb_1', 2: 'sgb_2', 3: 'sgb_3', 4: 'sgb_4', 5: 'sgb_5', 6: 'sgb_6', 7: 'sgb_7', 8: 'sgb_8',
           9: 'sgb_9_2018', 10: 'sgb_10', 11: 'sgb_11', 12: 'sgb_12', 14: 'sgb_14'}

MONATE = {'januar': 1, 'jänner': 1, 'februar': 2, 'märz': 3, 'april': 4, 'mai': 5, 'juni': 6, 'juli': 7,
          'august': 8, 'september': 9, 'oktober': 10, 'november': 11, 'dezember': 12}


def stamm(w):
    w = w.lower().replace('ß', 'ss').replace('-', '')
    w = re.sub(r'([a-z])\1\1', r'\1\1', w)   # „Schifffahrt“ (neu) und „Schiffahrt“ (alt) sind ein Wort
    for e in ENDUNGEN:
        if w.endswith(e) and len(w) - len(e) >= 3:
            return w[:-len(e)]
    return w


def stämme(text):
    return tuple(stamm(w) for w in WORT.findall(text))


def namensformen(titel):
    """Alle Namensformen eines Titels: ohne Klammerzusätze, und die Kurznamen in Klammern."""
    if not titel:
        return set(), set()
    t = titel.replace('*)', ' ').strip()
    namen, abk = set(), set()
    for inner in re.findall(r'\(([^()]*)\)', t):
        teile = [x.strip() for x in re.split(r'\s+[-–]\s+', inner) if x.strip()]
        for x in teile:
            # Kurzname in Klammern nur, wenn er selbst ein Name ist: „(Handwerksordnung - HwO)“,
            # nicht „(Anlage C zu dem Gesetz …)“
            if re.search(r'(?:gesetz|ordnung|gesetzbuch|verordnung)\b', x, re.I) and len(x.split()) <= 4 \
                    and all(w[:1].isupper() or w[:1].isdigit() for w in x.split()):
                namen.add(x)
            elif re.fullmatch(r'[A-ZÄÖÜ][\w\-äöüÄÖÜ]*[A-ZÄÖÜ0-9][\w\-äöüÄÖÜ]*(?: \d{4})?', x):
                abk.add(x)
    ohne = re.sub(r'\([^()]*\)', ' ', t)
    ohne = re.sub(r'\([^()]*\)', ' ', ohne)
    ohne = re.sub(r'[()]', ' ', ohne)
    ohne = re.split(r'\s+[-–]\s+', ohne)[0] if not ohne.startswith('Sozialgesetzbuch') else ohne
    namen.add(' '.join(ohne.split()))
    # „Grundgesetz für die Bundesrepublik Deutschland“ heißt im Text „Grundgesetz“
    erstes = ohne.split()[0] if ohne.split() else ''
    if len(ohne.split()) > 1 and re.fullmatch(r'[A-ZÄÖÜ][\w\-äöüß]*(?:gesetz|gesetzbuch|ordnung)', erstes) \
            and not GATTUNG.fullmatch(erstes) and ohne.split()[1] in ('für', 'über', 'zur', 'zum', 'des', 'der', 'vom'):
        namen.add(erstes)
    return namen, abk


def datum_aus_text(s):
    """'11.9.2012' oder '11. September 2012' -> '2012-09-11'."""
    m = re.search(r'(\d{1,2})\.\s?(\d{1,2})\.\s?(\d{4})', s)
    if m:
        return f'{int(m.group(3)):04d}-{int(m.group(2)):02d}-{int(m.group(1)):02d}'
    m = re.search(r'(\d{1,2})\.\s*([A-Za-zä]+)\s+(\d{4})', s)
    if m and m.group(2).lower() in MONATE:
        return f'{int(m.group(3)):04d}-{MONATE[m.group(2).lower()]:02d}-{int(m.group(1)):02d}'
    return None


class Bestand:
    """Welche Normen ein Gesetz hat: Schlüssel -> Status, Absätze; dazu weggefallene Bereiche."""
    __slots__ = ('normen', 'bereiche', 'ohne_text', 'hat_par', 'hat_art', 'doppelt', 'luecke_par', 'luecke_art', 'gegliedert')

    def __init__(self, G):
        self.normen = {}
        self.bereiche = []
        self.ohne_text = []
        self.hat_par = False
        self.hat_art = False
        self.doppelt = set()
        for N in G['normen']:
            slug = N['id'].rsplit('/', 1)[1]
            basis = slug.split('~')[0]
            if re.fullmatch(r'\d+[a-z]*', basis):
                self.hat_par = True
            elif re.fullmatch(r'art-\d+[a-z]*(?:-\d+[a-z]*)?', basis):
                self.hat_art = True
            if N.get('bereich'):
                b = N['bereich']
                if N['status'] == 'weggefallen':
                    self.bereiche.append((b['von'], b['bis']))
                else:
                    self.ohne_text.append((b['von'], b['bis']))
                if b['von'].startswith('art-'):
                    self.hat_art = True
                else:
                    self.hat_par = True
                continue
            abs_nr = {nr: bool(a.get('weggefallen')) for a in N['absaetze'] for nr in absatz_nummern(a)}
            if len(N['absaetze']) > 1 and not N['absaetze'][0].get('nr') and N['absaetze'][1].get('nr') == '2':
                abs_nr['1'] = False   # GII druckt die „(1)“ nicht immer mit (KredAnstWiAG § 12)
            eintrag = (N['status'], abs_nr)
            if basis in self.normen:
                self.doppelt.add(basis)
                # bei Doppelbelegung zählt die geltende Fassung
                if self.normen[basis][0] == 'geltend':
                    continue
            self.normen[basis] = eintrag
        # „Art 102 § 1“ bis „§ 11“: der Artikel ist untergliedert, nicht weggefallen (EGInsO Art. 102)
        self.gegliedert = {k.rsplit('-', 1)[0] for k in self.normen if re.fullmatch(r'art-\d+[a-z]*-\d+[a-z]*', k)}
        self.luecke_par = self._luecke(False)
        self.luecke_art = self._luecke(True)

    def _luecke(self, art):
        """Lückenhafter Bestand: weniger als 90 % der Nummern bis zur höchsten sind vorhanden.
        Dann ist eine fehlende Norm eher eine Lücke der Veröffentlichung als ein Fehler."""
        nums = set()
        for k in self.normen:
            m = re.fullmatch(r'art-(\d+)[a-z]*' if art else r'(\d+)[a-z]*', k)
            if m:
                nums.add(int(m.group(1)))
        for von, bis in self.bereiche + self.ohne_text:
            if von.startswith('art-') == art:
                a = schluessel(von[4:] if art else von)[0]
                b = schluessel(bis[4:] if art else bis)[0]
                if b - a < 10000:
                    nums.update(range(a, b + 1))
        if not nums:
            return False
        return len(nums) < 0.9 * max(nums)

    def im_bereich(self, slug, bereiche=None):
        art = slug.startswith('art-')
        k = schluessel(slug[4:] if art else slug)
        for von, bis in (self.bereiche if bereiche is None else bereiche):
            if von.startswith('art-') != art:
                continue
            a = schluessel(von[4:] if art else von)
            b = schluessel(bis[4:] if art else bis)
            if a <= k <= b:
                return True
        return False


class Index:
    def __init__(self, gesetze):
        self.gesetze = {}
        self.namen = {}      # Stammfolge -> [gid]
        self.abk = {}        # Abkürzung -> [gid]
        self.bestand = {}
        self.max_len = 1
        self.neufassungen = {}   # gid -> Menge der Daten (Ausfertigung und Neufassungen)
        self.hauptname = set()
        for gid, G in gesetze.items():
            self.gesetze[gid] = {'abk': G['abk'], 'titel': G['titel'], 'ausfertigung': G['ausfertigung'],
                                 'gii': G['gii'], 'langtitel': G['langtitel']}
            self.bestand[gid] = Bestand(G)
            daten = {G['ausfertigung']}
            for s in G['standangaben']:
                if s['typ'] in ('Neuf', 'Stand') and s['text']:
                    for m in re.finditer(r'(?:Bek\.|Neugefasst durch)[^;]*?v\.\s*(\d{1,2}\.\d{1,2}\.\d{4})', s['text']):
                        daten.add(datum_aus_text(m.group(1)))
            self.neufassungen[gid] = daten
            namen = set()
            abks = set()
            haupt = set()
            for t in (G['titel'], G['langtitel']):
                n, a = namensformen(t)
                namen |= n
                abks |= a
                ohne = ' '.join(re.sub(r'\([^()]*\)', ' ', (t or '').replace('*)', ' ')).split())
                haupt.add(stämme(ohne))
            if re.search(r'[-_]ddr\b', G['gii']):
                # „Parteiengesetz der Deutschen Demokratischen Republik“ gegen das Parteiengesetz des Bundes
                namen |= {f'{n} {z}' for n in namen for z in ('der Deutschen Demokratischen Republik', 'der DDR')}
            for n in namen:
                k = stämme(n)
                if not k or (len(k) == 1 and k[0] in ALLGEMEIN):
                    continue
                if k[0] in ('d', 'di', 'da'):
                    k = k[1:]
                self.namen.setdefault(k, []).append(gid)
                if stämme(n) in haupt:
                    self.hauptname.add((k, gid))
                self.max_len = max(self.max_len, len(k))
            for a in {G['abk'], G['amtabk']} | abks:
                if a:
                    self.abk.setdefault(a, []).append(gid)
        self.neufassung_gleichen_namens = {gid for gid, G in gesetze.items()
                                           if re.search(r'[_ ]\d{4}$', G['gii']) or re.search(r' \d{4}$', G['abk'] or '')}
        # Sozialgesetzbuch: Bücher mit Ordnungszahl
        self.sgb = {}
        for n, gii in SGB_GII.items():
            gid = 'bund/' + gii.replace('_', '-')
            if gid in self.gesetze:
                self.sgb[n] = gid
                for a in (f'SGB {ROEM[n - 1]}', f'SGB {n}', f'SGB-{ROEM[n - 1]}'):
                    self.abk[a] = [gid]
                for k in (stämme(f'{ORDNUNG[n - 1]} Buch Sozialgesetzbuch'), stämme(f'{ORDNUNG_NOM[n - 1]} Buch Sozialgesetzbuch'),
                          stämme(f'Sozialgesetzbuch {ORDNUNG_NOM[n - 1]} Buch'), stämme(f'Sozialgesetzbuch {ORDNUNG[n - 1]} Buch')):
                    self.namen[k] = [gid]
        # Mehrdeutige Namen: Bundesrecht vor fortgeltendem DDR-Recht, Hauptname vor Nebenname, dann die
        # jüngste Ausfertigung; die anderen bleiben vermerkt
        def ddr(g):
            G = self.gesetze[g]
            return bool(re.search(r'[-_]ddr\b', G['gii']) or re.search(r'\bDDR\b|Deutschen Demokratischen Republik', G['titel'] or ''))
        self.mehrdeutig = {}
        for tab in (self.namen, self.abk):
            for k, gids in tab.items():
                gids = sorted(set(gids), key=lambda g: (not ddr(g), (k, g) in self.hauptname, self.gesetze[g]['ausfertigung'] or ''))
                if len(gids) > 1:
                    self.mehrdeutig[k] = gids
                tab[k] = gids[-1]
        # Stammgesetz einer Verordnung: das erste andere Gesetz, das im Langtitel genannt ist
        self.stammgesetz = {}
        for gid, G in gesetze.items():
            t = G['langtitel'] or G['titel'] or ''
            kopf = ' '.join(t.split()[:3])
            if not re.search(r'verordnung|anordnung|bekanntmachung|ordnung\b|erlass|erlaß', kopf, re.I) or re.match(r'\S*[Gg]esetz\b', t):
                continue
            # gesucht wird hinter der Präposition nach dem Verordnungswort, sonst träfe „Zweite Wahlordnung
            # zum Mitbestimmungsgesetz“ die Wahlordnung selbst
            m = re.search(r'\b(?:zum|zur|zu|nach|des|der|über|für|auf)\b', t)
            treffer = self.name_im_text(t[m.end():], ausser=gid) if m else None
            treffer = treffer or self.name_im_text(t, ausser=gid)
            if treffer:
                self.stammgesetz[gid] = treffer

    def name_am_anfang(self, text):
        """Längster Gesetzesname am Anfang von text. -> (gid, Länge in Zeichen) oder None."""
        r = self.name_mit_schluessel(text)
        return r[:2] if r else None

    def name_mit_schluessel(self, text):
        """Wie name_am_anfang, dazu die Stammfolge des Namens. -> (gid, Länge, Stämme) oder None."""
        m = NAMENSGRENZE.search(text)
        if m:
            text = text[:m.start()]
        toks = [(mm.start(), mm.end(), stamm(mm.group())) for mm in WORT.finditer(text[:400])][:self.max_len]
        stems = tuple(t[2] for t in toks)
        for n in range(len(stems), 0, -1):
            gid = self.namen.get(stems[:n])
            if gid:
                return gid, toks[n - 1][1], stems[:n]
        return None

    def name_im_text(self, text, ausser=None):
        for mm in WORT.finditer(text):
            r = self.name_mit_schluessel(text[mm.start():])
            # ein Name, den auch das Gesetz selbst trägt („Verordnung über die Prüfung zum … Industriemeister“
            # heißen viele Verordnungen), ist kein anderes Gesetz
            if r and r[0] != ausser and ausser not in self.mehrdeutig.get(r[2], ()):
                return r[0]
        return None

    def abk_am_anfang(self, text):
        """Abkürzung wie 'ZPO', 'SGB V', 'BBG 2009' am Anfang. -> (gid, Länge) oder None."""
        m = re.match(r'([A-ZÄÖÜ][\w\-äöüÄÖÜß]*(?:\s+(?:[IVX]+|\d{1,4})\b)?)', text)
        if not m:
            return None
        kand = m.group(1)
        for k in (kand, kand.split()[0]):
            if k in self.abk and (sum(c.isupper() for c in k) >= 2 or any(c.isdigit() for c in k)):
                return self.abk[k], len(k)
        return None
