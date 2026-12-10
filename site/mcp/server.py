"""Lese-MCP-Server für das Lesearchiv: stdio, JSON-RPC 2.0, nur Python-Standardbibliothek, nur lesend.

Liest daten/ (Strang A), befunde/, site/beitraege/ und, falls vorhanden, nachbar/lean4germanlaw
(Lukas Kawerau). Werkzeuge: search_laws, get_law, get_norm, list_findings, find_references,
lean_get, lean_coverage.

  python3 -I site/mcp/server.py               # stdio
  python3 -I site/mcp/server.py --ohne-nachbar

Einbinden, etwa in Claude Code: claude mcp add recht -- python3 -I /pfad/site/mcp/server.py
"""
import collections, json, os, re, sys

HIER = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(HIER)
WURZEL = os.path.dirname(SITE)
sys.path.insert(0, SITE)
import kawerau  # noqa: E402
import stellen as ST  # noqa: E402

DATEN = os.environ.get('RECHT_DATEN') or os.path.join(WURZEL, 'daten')
BEFUNDE = os.environ.get('RECHT_BEFUNDE') or os.path.join(WURZEL, 'befunde')
BEITRAEGE = os.path.join(SITE, 'beitraege')
NACHBAR = os.path.join(WURZEL, 'nachbar', 'lean4germanlaw')
CACHE = os.path.join(SITE, '.cache', 'mcp-rueckverweise.json')
NAME = json.load(open(os.path.join(SITE, 'konfig.json'), encoding='utf-8'))['name']
OHNE_NACHBAR = '--ohne-nachbar' in sys.argv
VERSION = '1.0.0'
PROTOKOLLE = ('2025-06-18', '2025-03-26', '2024-11-05')


# ------------------------------------------------------------ Daten (lazy, im Speicher)
class Archiv:
    def __init__(self):
        self._index = None
        self._gesetze = {}
        self._befunde = None
        self._rueck = None
        self._k = False
        self._beitraege = None

    def index(self):
        if self._index is None:
            self._index = []
            for eb in sorted(os.listdir(DATEN)):
                if eb.endswith('-index.json'):
                    for x in json.load(open(os.path.join(DATEN, eb), encoding='utf-8')):
                        x.setdefault('ebene', eb[:-len('-index.json')])
                        self._index.append(x)
        return self._index

    def gesetz(self, gid):
        if gid not in self._gesetze:
            p = os.path.join(DATEN, gid + '.json')
            if not os.path.isfile(p) or '..' in gid:
                return None
            self._gesetze[gid] = json.load(open(p, encoding='utf-8'))
            if len(self._gesetze) > 64:  # kleiner Speicher: älteste raus
                self._gesetze.pop(next(iter(self._gesetze)))
        return self._gesetze[gid]

    def norm(self, nid):
        g = self.gesetz(nid.rsplit('/', 1)[0])
        if not g:
            return None, None
        for n in g['normen']:
            if n['id'] == nid:
                return g, n
        return g, None

    def befunde(self):
        if self._befunde is None:
            self._befunde = []
            for fn in sorted(os.listdir(BEFUNDE)):
                if re.fullmatch(r'[A-Z]\d{2}\.jsonl', fn):
                    for z in open(os.path.join(BEFUNDE, fn), encoding='utf-8'):
                        if z.strip():
                            self._befunde.append(json.loads(z))
        return self._befunde

    def kawerau(self):
        if self._k is False:
            gii = {x['gii']: x['id'] for x in self.index() if x.get('gii')}
            self._k = None if OHNE_NACHBAR else kawerau.lade(NACHBAR, gii)
        return self._k

    def beitraege(self):
        if self._beitraege is None:
            self._beitraege = [json.load(open(os.path.join(BEITRAEGE, f), encoding='utf-8')) for f in sorted(os.listdir(BEITRAEGE)) if f.endswith('.json')] if os.path.isdir(BEITRAEGE) else []
        return self._beitraege

    def rueckverweise(self):
        """Ziel-Norm -> [[Quelle, Quellstelle, Zielstelle]]; einmal über alle Gesetze, danach aus dem Zwischenspeicher."""
        if self._rueck is not None:
            return self._rueck
        stempel = max(os.path.getmtime(os.path.join(r, f)) for r, _, fs in os.walk(DATEN) for f in fs if f.endswith('.json'))
        if os.path.isfile(CACHE):
            c = json.load(open(CACHE, encoding='utf-8'))
            if c.get('stempel') == stempel:
                self._rueck = c['rueck']
                return self._rueck
        rueck = collections.defaultdict(list)
        normen = {}
        alle = []
        for x in self.index():
            g = self.gesetz(x['id'])
            if g:
                alle.append(g)
                for n in g['normen']:
                    normen[n['id']] = n
        for g in alle:
            for n in g['normen']:
                st = ST.stellen_von(n)
                zuo = None
                for vi, v in enumerate(n.get('verweise', [])):
                    z = v.get('ziel')
                    if z and z in normen and z != n['id']:
                        zuo = zuo or ST.verweis_absaetze(n)
                        ai = zuo.get(vi)
                        zst = ST.stelle_fuer_absatz(normen[z], v.get('ziel_absatz')) if v.get('ziel_absatz') else None
                        rueck[z].append([n['id'], st[ai] if ai is not None else None, zst])
        self._rueck = dict(rueck)
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        with open(CACHE, 'w', encoding='utf-8') as f:
            json.dump({'stempel': stempel, 'rueck': self._rueck}, f, separators=(',', ':'))
        return self._rueck


A = Archiv()


def teile_kennung(k):
    """bund/bgb/823/abs1 oder bund/bgb/823#abs1 -> (bund/bgb/823, abs1)"""
    k = k.strip().strip('/').replace('#', '/')
    m = re.fullmatch(r'(.+?)/((?:abs|t)\d[\w-]*)', k)
    return (m.group(1), m.group(2)) if m else (k, None)


def norm_daten(g, n, nur_stelle=None):
    st = ST.stellen_von(n)
    zuo = ST.verweis_absaetze(n)
    bef = [b for b in A.befunde() if b['ort'] == n['id']]
    k = A.kawerau()
    lean = (k or {}).get('normen', {}).get(n['id']) if k else None
    stellen = []
    for ai, ab in enumerate(n['absaetze']):
        key = st[ai]
        if nur_stelle and not (nur_stelle == key or nur_stelle.startswith(key + '-')):
            continue
        stellen.append({
            'schluessel': key, 'adresse': f'{n["id"]}/{key}', 'text': ab['text'],
            'nummern': list(ST.nummern_schluessel(key, ab['text']).values()),
            'verweise_aus': [{'roh': v.get('roh'), 'ziel': v.get('ziel'), 'ergebnis': v.get('ergebnis')} for vi, v in enumerate(n.get('verweise', [])) if zuo.get(vi) == ai],
            'befunde': [{'id': b['id'], 'code': b['code'], 'stufe': b['stufe']} for b in bef if ST.stelle_fuer_absatz(n, b.get('absatz')) == key],
            'lean': [a['id'] for a in (lean or {}).get('aussagen', []) if a.get('absatz') and ST.stelle_fuer_absatz(n, a['absatz']) == key]})
    aus = {'id': n['id'], 'gesetz': g['id'], 'abk': g['abk'], 'bez': n['bez'], 'titel': n.get('titel'), 'status': n.get('status', 'geltend'),
           'quelle': g.get('quelle'), 'stellen': stellen, 'befunde_gesamt': len(bef),
           'hinweis': 'Text: nichtamtliche Konsolidierung von gesetze-im-internet.de; amtlich ist das Bundesgesetzblatt. Kein Rechtsrat.'}
    if lean:
        aus['lean'] = {'stand': lean['stand_text'], 'aussagen': len(lean['aussagen']), 'quelle': f'{k["name"]}, {k["projekt"]} ({k["repo"]})'}
    lks = [lk['id'] for lk in (k or {}).get('befunde', []) if n['id'] in lk['normen']]
    if lks:
        aus['kawerau_befunde'] = lks
    bei = [p['id'] for p in A.beitraege() if p['stelle'] == n['id'] or p['stelle'].startswith(n['id'] + '/')]
    if bei:
        aus['beitraege'] = bei
    return aus


# ------------------------------------------------------------ Werkzeuge
def search_laws(query, limit=20):
    q = query.strip().lower()
    treffer = []
    m = re.fullmatch(r'(?:(§|art\.?)\s*)?(\d+[a-z]?)\s+(.+)|(.+?)\s+(?:(§|art\.?)\s*)?(\d+[a-z]?)', q)
    if m:
        num = m.group(2) or m.group(6)
        abk = (m.group(3) or m.group(4)).strip()
        for x in A.index():
            if x['abk'].lower().replace(' ', '') == abk.replace(' ', ''):
                for kand in (f'{x["id"]}/{num}', f'{x["id"]}/art-{num}'):
                    g, n = A.norm(kand)
                    if n:
                        treffer.append({'art': 'norm', 'id': n['id'], 'bez': f'{x["abk"]} {n["bez"]}', 'titel': n.get('titel')})
                        break
    woerter = q.split()
    gew = []
    for x in A.index():
        a, t = x['abk'].lower(), x['titel'].lower()
        s = 100 if a == q else 80 if a.startswith(q) else 40 if all(w in a or w in t for w in woerter) else 0
        if s:
            gew.append((s, x.get('normen', 0), x))
    gew.sort(key=lambda y: (-y[0], -y[1]))
    treffer += [{'art': 'gesetz', 'id': x['id'], 'abk': x['abk'], 'titel': x['titel'], 'normen': x.get('normen')} for _, _, x in gew[:limit]]
    return {'treffer': treffer[:limit], 'gesamt': len(gew)}


def get_law(id, mit_normen=True):
    g = A.gesetz(id.strip('/'))
    if not g:
        raise KeyError(f'Gesetz {id} nicht im Bestand')
    aus = {k: g.get(k) for k in ('id', 'abk', 'titel', 'langtitel', 'ausfertigung', 'stand', 'quelle')}
    aus['normen_anzahl'] = len(g['normen'])
    aus['gliederung'] = [{'id': x['id'], 'bez': x['bez'], 'titel': x.get('titel')} for x in g.get('gliederung', [])]
    if mit_normen:
        aus['normen'] = [{'id': n['id'], 'bez': n['bez'], 'titel': n.get('titel'), 'status': n.get('status'), 'stellen': ST.stellen_von(n)} for n in g['normen']]
    return aus


def get_norm(id):
    nid, stelle = teile_kennung(id)
    g, n = A.norm(nid)
    if not n:
        raise KeyError(f'Norm {nid} nicht im Bestand')
    return norm_daten(g, n, stelle)


def list_findings(code=None, ort=None, stufe=None, limit=50, offset=0):
    bs = A.befunde()
    if code:
        bs = [b for b in bs if b['code'] == code.upper()]
    if ort:
        o, st = teile_kennung(ort)
        bs = [b for b in bs if b['ort'] == o or b['ort'].startswith(o + '/')]
        if st:
            bs = [b for b in bs if (A.norm(b['ort'])[1] and ST.stelle_fuer_absatz(A.norm(b['ort'])[1], b.get('absatz')) == st)]
    if stufe:
        bs = [b for b in bs if b['stufe'] == stufe]
    felder = ('id', 'code', 'ort', 'absatz', 'stufe', 'pruefstufe', 'herkunft', 'zweitfund', 'zitat', 'ziel', 'notiz')
    return {'gesamt': len(bs), 'offset': offset, 'befunde': [{k: b.get(k) for k in felder if b.get(k) not in (None, '')} for b in bs[offset:offset + limit]],
            'hinweis': 'Als Fehler gilt nur stufe=bestaetigt. F- und O-Codes sind Messgrößen, keine Fehler.'}


def find_references(id, richtung='beide', limit=200):
    nid, stelle = teile_kennung(id)
    g, n = A.norm(nid)
    if not n:
        raise KeyError(f'Norm {nid} nicht im Bestand')
    aus = {'id': nid, 'stelle': stelle}
    if richtung in ('aus', 'beide'):
        st, zuo = ST.stellen_von(n), ST.verweis_absaetze(n)
        aus['ausgehend'] = [{'von_stelle': st[zuo[vi]] if vi in zuo else None, 'roh': v.get('roh'), 'ziel': v.get('ziel'), 'ergebnis': v.get('ergebnis')}
                            for vi, v in enumerate(n.get('verweise', [])) if not stelle or (vi in zuo and st[zuo[vi]] == stelle)][:limit]
    if richtung in ('ein', 'beide'):
        ein = A.rueckverweise().get(nid, [])
        if stelle:
            ein = [e for e in ein if e[2] == stelle]
        aus['eingehend_gesamt'] = len(ein)
        aus['eingehend'] = [{'von': e[0], 'von_stelle': e[1], 'ziel_stelle': e[2]} for e in ein[:limit]]
    return aus


def _k():
    k = A.kawerau()
    if not k:
        raise KeyError('Law as Code ist nicht geladen (nachbar/lean4germanlaw fehlt oder --ohne-nachbar)')
    return k


def lean_get(id):
    k = _k()
    nid, _ = teile_kennung(id)
    e = k['normen'].get(nid)
    lks = [{'id': lk['id'], 'titel': lk['titel'], 'quelle': lk['url']} for lk in k['befunde'] if nid in lk['normen']]
    if not e and not lks:
        return {'id': nid, 'stand': 'nicht erfasst', 'quelle': f'{k["name"]}, {k["projekt"]}'}
    return {'id': nid, 'quelle': {'name': k['name'], 'projekt': k['projekt'], 'repo': k['repo'], 'commit': k['commit']},
            **({'stand': e['stand_text'], 'pakete': e['pakete'], 'aussagen': e['aussagen'], **({'regeln': e['regeln']} if e.get('regeln') else {})} if e else {}),
            'auffaelligkeiten': lks}


def lean_coverage(gesetz=None):
    k = _k()
    if not gesetz:
        return {'quelle': {'name': k['name'], 'projekt': k['projekt'], 'repo': k['repo'], 'commit': k['commit']}, 'gesetze': k['gesetze'],
                'auffaelligkeiten': [{'id': lk['id'], 'titel': lk['titel'], 'normen': lk['normen']} for lk in k['befunde']]}
    g = gesetz.strip('/')
    normen = {nid: {'stand': e['stand'], 'aussagen': len(e['aussagen'])} for nid, e in k['normen'].items() if nid.rsplit('/', 1)[0] == g}
    return {'gesetz': g, 'normen': normen, 'zusammenfassung': next((x for x in k['gesetze'] if x['id'] == g), None)}


S = lambda **p: {'type': 'object', 'properties': p, 'additionalProperties': False}  # noqa: E731
STR = {'type': 'string'}
WERKZEUGE = [
    ('search_laws', 'Gesetze und Verordnungen nach Abkürzung oder Titel suchen; „bgb 823“ oder „art 20 gg“ liefert die Norm.',
     {**S(query={**STR, 'description': 'Abkürzung, Titelwort oder Paragraf'}, limit={'type': 'integer', 'default': 20}), 'required': ['query']}, search_laws),
    ('get_law', 'Ein Gesetz mit Gliederung und allen Normen samt Stellenschlüsseln.',
     {**S(id={**STR, 'description': 'Kennung, z. B. bund/bgb'}, mit_normen={'type': 'boolean', 'default': True}), 'required': ['id']}, get_law),
    ('get_norm', 'Eine Norm mit Stellen (Absätze mit festem Schlüssel), Text, Verweisen, Befunden und Lean-Stand. Mit Stelle (bund/bgb/823/abs1) nur diese.',
     {**S(id={**STR, 'description': 'Kennung, z. B. bund/bgb/823 oder bund/bgb/823/abs1'}), 'required': ['id']}, get_norm),
    ('list_findings', 'Befunde nach Code, Ort (Gesetz, Norm oder Stelle) und Stufe. Als Fehler gilt nur stufe=bestaetigt.',
     S(code={**STR, 'description': 'z. B. V01, T01, F01'}, ort={**STR, 'description': 'bund/sgb-8 oder bund/sgb-8/60'},
       stufe={'type': 'string', 'enum': ['kandidat', 'gelesen', 'bestaetigt', 'verworfen']}, limit={'type': 'integer', 'default': 50}, offset={'type': 'integer', 'default': 0}), list_findings),
    ('find_references', 'Aus- und eingehende Verweise einer Norm oder Stelle. Eingehend wird beim ersten Aufruf einmal über alle Gesetze berechnet.',
     {**S(id=STR, richtung={'type': 'string', 'enum': ['aus', 'ein', 'beide'], 'default': 'beide'}, limit={'type': 'integer', 'default': 200}), 'required': ['id']}, find_references),
    ('lean_get', 'Law as Code für eine Norm: Stand, Aussagen je Absatz mit Link zur Lean-Regel, Auffälligkeiten (Lukas Kawerau, lean4germanlaw).',
     {**S(id=STR), 'required': ['id']}, lean_get),
    ('lean_coverage', 'Abdeckung in Lean je Gesetz oder, mit gesetz, je Norm eines Gesetzes (Lukas Kawerau, lean4germanlaw).',
     S(gesetz={**STR, 'description': 'optional, z. B. bund/stgb'}), lean_coverage),
]
FN = {w[0]: w[3] for w in WERKZEUGE}


# ------------------------------------------------------------ JSON-RPC über stdio
def antwort(id_, result=None, fehler=None):
    m = {'jsonrpc': '2.0', 'id': id_}
    if fehler:
        m['error'] = fehler
    else:
        m['result'] = result
    sys.stdout.write(json.dumps(m, ensure_ascii=False) + '\n')
    sys.stdout.flush()


def behandle(msg):
    meth, id_, par = msg.get('method'), msg.get('id'), msg.get('params') or {}
    if id_ is None:  # Benachrichtigung
        return
    if meth == 'initialize':
        pv = par.get('protocolVersion')
        antwort(id_, {'protocolVersion': pv if pv in PROTOKOLLE else PROTOKOLLE[0], 'capabilities': {'tools': {'listChanged': False}},
                      'serverInfo': {'name': re.sub(r'[^a-z0-9]+', '-', NAME.lower()).strip('-') + '-lesen', 'version': VERSION},
                      'instructions': f'Lesezugriff auf das Archiv {NAME} des deutschen Rechts: Normen mit Stellenschlüsseln, Verweise, Befunde, Law as Code. Nur lesend. Text nichtamtlich, kein Rechtsrat.'})
    elif meth == 'ping':
        antwort(id_, {})
    elif meth == 'tools/list':
        antwort(id_, {'tools': [{'name': n, 'description': d, 'inputSchema': s, 'annotations': {'readOnlyHint': True, 'openWorldHint': False}} for n, d, s, _ in WERKZEUGE]})
    elif meth == 'tools/call':
        name, arg = par.get('name'), par.get('arguments') or {}
        if name not in FN:
            antwort(id_, fehler={'code': -32602, 'message': f'unbekanntes Werkzeug: {name}'})
            return
        try:
            r = FN[name](**arg)
            antwort(id_, {'content': [{'type': 'text', 'text': json.dumps(r, ensure_ascii=False)}], 'structuredContent': r, 'isError': False})
        except (KeyError, TypeError, ValueError) as e:
            antwort(id_, {'content': [{'type': 'text', 'text': str(e).strip("'")}], 'isError': True})
    else:
        antwort(id_, fehler={'code': -32601, 'message': f'Methode nicht unterstützt: {meth}'})


def main():
    for zeile in sys.stdin:
        zeile = zeile.strip()
        if not zeile:
            continue
        try:
            msg = json.loads(zeile)
        except json.JSONDecodeError:
            antwort(None, fehler={'code': -32700, 'message': 'kein gültiges JSON'})
            continue
        for m in (msg if isinstance(msg, list) else [msg]):
            behandle(m)


if __name__ == '__main__':
    main()
