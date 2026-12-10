"""Abgleich unserer Befunde mit den Fehlerlisten von lean-german-law.

Quelle: github.com/0hEve/lean-german-law (Kevin Gruetters, MIT), lokal unter nachbar/lean-german-law/
(ignoriert). Gelesen werden nur ihre Listen in results/. Ins Repo kommt nur die abgeleitete Zuordnung
nach pruefungen/abgleich-lean-german-law/.

Schritt 1, `zuordnung()`: Jede ihrer Zeilen bekommt unsere Kennungen. Ihr `law` ist der GII-Slug, also
unser Feld `gii`. Ihr `site` („para:9/abs:2“, „Art 1|para:3“, „other/nr:1“) und ihr Ziel (`target_kind`,
`target_label`, `target_ctx`, `target_path`) werden über unsere Normkennung (`norm_slug`) zugeordnet; ist
die Bezeichnung mehrdeutig oder fehlt sie („other“), entscheidet, in welcher unserer Normen ihr zitierter
Text steht. Ergebnis: zuordnung.tsv. Daraus setzt befunde.py das Feld `zweitfund`.

Schritt 2, `abgleich()`: je Klasse gemeinsam, nur sie, nur wir, mit Grund je Fall.

Klassen:  repealed-target        ~ V01 (Ziel weggefallen)
          unit-missing           ~ V02, Ebene norm (Zielnorm gibt es nicht)
          path-missing           ~ V02, Ebene absatz (Zielabsatz gibt es nicht); Nummer und Buchstabe prüfen wir nicht
          duplicate-designation  ~ T03 (Bezeichnung doppelt)
"""
import collections
import csv
import glob
import json
import os
import re

from .kennung import gesetz_kennung, norm_slug

WURZEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NACHBAR = os.path.join(WURZEL, 'nachbar', 'lean-german-law', 'results')
ZIEL = os.path.join(WURZEL, 'pruefungen', 'abgleich-lean-german-law')
ZUORDNUNG = os.path.join(ZIEL, 'zuordnung.tsv')
DATEN = os.path.join(WURZEL, 'daten', 'bund')
BEFUNDE = os.path.join(WURZEL, 'befunde')

LISTEN = ('repealed-target', 'unit-missing', 'path-missing', 'duplicate-designation')
ART = {'para': '§', 'art': 'Art', 'anlage': 'Anlage', 'anhang': 'Anhang'}
FELDER_Z = ['liste', 'ihr_law', 'ihr_site', 'text', 'ihr_ziel', 'ihr_pfad', 'quelle', 'ziel', 'ziel_absatz', 'ihr_urteil']


def basis(k):
    return k.split('~')[0] if k else k


def ihr_slug(kind, label, ctx=''):
    """Ihre Bezeichnung -> unser Normslug. ctx „Art 1“ steht vor dem §."""
    if kind not in ART or not label:
        return None
    s = norm_slug(f'{ART[kind]} {label}')
    if ctx and not ctx.startswith(('Anlage', 'Anhang')):
        s = norm_slug(ctx) + '-' + s
    return s


def erster_absatz(path):
    m = re.match(r'abs:([^/]+)', path or '')
    return m.group(1) if m else None


def nachbar_da():
    return os.path.isdir(NACHBAR)


def lade_gesetze():
    out = {}
    for p in sorted(glob.glob(os.path.join(DATEN, '*.json'))):
        with open(p, encoding='utf-8') as f:
            G = json.load(f)
        out[G['id']] = G
    return out


class Bestand:
    def __init__(self, gesetze):
        self.normen, self.nach_gii, self.idx = {}, {}, {}
        for G in gesetze.values():
            self.nach_gii[G['gii']] = G['id']
            idx = collections.defaultdict(list)
            for N in G['normen']:
                self.normen[N['id']] = N
                idx[basis(N['id']).rsplit('/', 1)[1]].append(N['id'])
                b = N.get('bereich')
                if b and b['von'].isdigit() and b['bis'].isdigit() and int(b['bis']) - int(b['von']) < 2000:
                    for n in range(int(b['von']), int(b['bis']) + 1):   # „§§ 3 bis 6“: jede Nummer
                        idx[str(n)].append(N['id'])
            self.idx[G['id']] = (G, idx)

    def quellnormen(self, gid, site, text):
        G, idx = self.idx[gid]
        ctx, _, rest = site.rpartition('|')
        m = re.match(r'(para|art|anlage|anhang):([^/]+)', rest)
        kand = []
        if m:
            kand = list(idx.get(ihr_slug(m.group(1), m.group(2), ctx), []))
            if not kand and ctx:
                kand = list(idx.get(ihr_slug(m.group(1), m.group(2)), []))

        def enthaelt(nid):
            return any(text in a['text'] for a in self.normen[nid]['absaetze'])
        if len(kand) > 1:
            kand = [k for k in kand if enthaelt(k)] or kand
        if not kand and text:
            kand = [N['id'] for N in G['normen'] if enthaelt(N['id'])]
        return kand


def ihre_urteile():
    """(law, site, text, target_slug, target_label, target_path) -> „Urteil (Klasse; Quelle)“"""
    u = {}
    d = json.load(open(os.path.join(NACHBAR, 'verify2-faults-verdicts.json'), encoding='utf-8'))
    for r in csv.DictReader(open(os.path.join(NACHBAR, 'verify2-faults-sample.csv'), encoding='utf-8')):
        v = d['verdicts'].get(r['sample_id'])
        if v:
            u[(r['law'], r['site'], r['text'], r['target_slug'], r['target_label'], r['target_path'])] = \
                f"{v['verdict']} ({v.get('class') or v.get('cause') or ''}; verify2 {r['sample_id']})"
    d = json.load(open(os.path.join(NACHBAR, 'verify3-parser-check.json'), encoding='utf-8'))
    for r in d['keptSample']['rows']:
        u[(r['law'], r['site'], r['text'], r['target_slug'], r['target_label'], r['target_path'])] = \
            f"{r['verdict']} ({r.get('cause', '')}; verify3 {r['id']})"
    return u


def zuordnung(gesetze=None):
    """Schritt 1: ihre Zeilen auf unsere Kennungen. Schreibt zuordnung.tsv."""
    B = Bestand(gesetze or lade_gesetze())
    urteile = ihre_urteile()
    out = []
    for liste in LISTEN:
        for r in csv.DictReader(open(os.path.join(NACHBAR, f'faults-{liste}.csv'), encoding='utf-8')):
            gid = B.nach_gii.get(r['law'])
            z = {'liste': liste, 'ihr_law': r['law'], 'ihr_site': r['site'], 'text': r['text'],
                 'ihr_ziel': ' '.join(x for x in (r['target_slug'], r['target_ctx'], r['target_kind'], r['target_label']) if x),
                 'ihr_pfad': r['target_path'], 'quelle': '', 'ziel': '', 'ziel_absatz': '',
                 'ihr_urteil': urteile.get((r['law'], r['site'], r['text'], r['target_slug'], r['target_label'], r['target_path']), '')}
            if liste == 'duplicate-designation':
                if gid:
                    z['ziel'] = f"{gid}/{ihr_slug(r['target_kind'], r['target_label'])}"
                out.append(z)
                continue
            if gid:
                z['quelle'] = ';'.join(B.quellnormen(gid, r['site'], r['text']))
            zid = B.nach_gii.get(r['target_slug'])
            zs = ihr_slug(r['target_kind'], r['target_label'], r['target_ctx'])
            if zid and zs:
                z['ziel'] = f'{zid}/{zs}'
            if liste != 'unit-missing':
                z['ziel_absatz'] = erster_absatz(r['target_path']) or ''
            out.append(z)
    os.makedirs(ZIEL, exist_ok=True)
    with open(ZUORDNUNG, 'w', encoding='utf-8', newline='') as f:
        w = csv.DictWriter(f, fieldnames=FELDER_Z, delimiter='\t')
        w.writeheader()
        w.writerows(out)
    return out


def lies_zuordnung():
    if not os.path.exists(ZUORDNUNG):
        return []
    with open(ZUORDNUNG, encoding='utf-8') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def zweitfund_schluessel():
    """Schlüssel, unter denen lean-german-law einen Fund führt, für befunde.py:
    {('paar', quelle, ziel): {listen}, ('tripel', quelle, ziel, absatz): {listen}, ('doppelt', normkennung): {…}}"""
    out = collections.defaultdict(set)
    for z in lies_zuordnung():
        if z['liste'] == 'duplicate-designation':
            if z['ziel']:
                out[('doppelt', z['ziel'])].add(z['liste'])
            continue
        if not z['ziel']:
            continue
        for q in filter(None, z['quelle'].split(';')):
            out[('paar', basis(q), z['ziel'])].add(z['liste'])
            out[('tripel', basis(q), z['ziel'], z['ziel_absatz'] or None)].add(z['liste'])
    return out


def ist_zweitfund(b, ihre):
    """Führt lean-german-law diesen Befund in der passenden Liste?"""
    if b['code'] == 'T03':
        return bool(b.get('treffer', '').startswith('doppelt') and ihre.get(('doppelt', basis(b['ort']))))
    if not b.get('ziel'):
        return False
    paar = ihre.get(('paar', basis(b['ort']), basis(b['ziel'])), set())
    if b['code'] == 'V01':
        return 'repealed-target' in paar
    if b['code'] == 'V05':
        return bool(paar)
    if b['code'] == 'V02':
        if b.get('ebene') == 'norm':
            return 'unit-missing' in paar
        return any('path-missing' in ihre.get(('tripel', basis(b['ort']), basis(b['ziel']), za), set())
                   for za in b.get('fehlende_absaetze') or [b['ziel_absatz']])
    return False


# ---------------------------------------------------------------- Schritt 2

def lade_befunde():
    out = collections.defaultdict(list)
    for code in ('V01', 'V02', 'V05', 'T03'):
        for suf in ('', '-gefiltert'):
            p = os.path.join(BEFUNDE, f'{code}{suf}.jsonl')
            if not os.path.exists(p):
                continue
            with open(p, encoding='utf-8') as f:
                for z in f:
                    b = json.loads(z)
                    b['_gefiltert'] = bool(suf)
                    out[code].append(b)
    return out


KLASSE = {'repealed-target': ('V01', None), 'unit-missing': ('V02', ('norm',)),
          'path-missing': ('V02', ('absatz', 'absatz-intern')), 'duplicate-designation': ('T03', None)}


def passt_klasse(b, liste):
    code, ebenen = KLASSE[liste]
    return b['code'] == code and (ebenen is None or b.get('ebene') in ebenen)


DATIERT = re.compile(r'in der (?:bis|am|vor)\b|in der Fassung|geltenden Fassung|vom \d{1,2}\. \w+ \d{4}')


def grund_nur_wir(b, ihre):
    anders = ihre.get(('paar', basis(b['ort']), basis(b['ziel'] or '')), set())
    if anders:
        return 'andere-klasse-bei-ihnen: ' + ','.join(sorted(anders))
    if b.get('uebergang'):
        return 'uebergangsnorm'
    if DATIERT.search(b['zitat']):
        return 'datierte-fassung-im-zitat (bei ihnen ausser Pruefbereich)'
    if b.get('ebene') == 'absatz-intern':
        return 'blosser-absatzverweis (relativ)'
    return 'nicht-in-ihren-listen'


def grund_nur_sie(z, liste, B, befunde_idx, lueckig):
    """Warum führen wir ihren Fund nicht als Kandidaten?"""
    if liste == 'duplicate-designation':
        zs = [n for n in B.normen if basis(n) == z['ziel']]
        st = [B.normen[n]['status'] for n in zs]
        if st.count('geltend') < 2:
            return 'eine-fundstelle-nicht-geltend (wir zaehlen nur geltende Doppelungen): ' + ','.join(st)
        return 'unser-t03-sieht-es-nicht'
    quellen = [q for q in z['quelle'].split(';') if q]
    if not quellen or not z['ziel']:
        return 'kennung-nicht-zuordenbar'
    za = z['ziel_absatz'] or None
    # 1. Befund bei uns, aber gefiltert oder andere Klasse?
    for q in quellen:
        for b in befunde_idx.get((basis(q), z['ziel']), []):
            if liste == 'path-missing' and za not in (b.get('fehlende_absaetze') or [b['ziel_absatz']]):
                if passt_klasse(b, liste) and not b['_gefiltert']:
                    return 'gleicher-verweis-anderer-absatz'
                continue
            if b['_gefiltert']:
                return 'unser-filter: ' + b.get('filter', '?')
            if not passt_klasse(b, liste):
                return f"andere-klasse-bei-uns: {b['code']} {b.get('ebene')}"
    Nq = [B.normen[q] for q in quellen]
    if all(N['status'] != 'geltend' for N in Nq):
        return 'quellnorm-bei-uns-nicht-geltend: ' + Nq[0]['status']
    # 2. Was sagt unser Bestand über das Ziel?
    zn = [n for n in B.normen if basis(n) == z['ziel']]
    if liste == 'path-missing' and re.search(r'(?:^|/)(?:nr|bst|dbst):', z['ihr_pfad']):
        if not zn or any(any(a.get('nr') == za for a in B.normen[n]['absaetze']) for n in zn) or za is None:
            return 'nummer-oder-buchstabe (pruefen wir nicht)'
    if liste == 'path-missing' and zn:
        abs_da = [a for n in zn for a in B.normen[n]['absaetze'] if a.get('nr') == za or za in nummern(a)]
        if abs_da:
            return 'absatz-steht-im-zieltext (bei uns vorhanden)'
        if za == '1' and not any(a.get('nr') for n in zn for a in B.normen[n]['absaetze']):
            return 'absatz-1-einer-norm-ohne-zaehlung'
    if liste == 'repealed-target' and zn and all(B.normen[n]['status'] == 'geltend' for n in zn):
        return 'ziel-bei-uns-geltend'
    if liste == 'unit-missing' and zn:
        return 'zielnorm-bei-uns-vorhanden: ' + B.normen[zn[0]]['status']
    if liste != 'path-missing' and not zn and z['ziel'].rsplit('/', 1)[0] in lueckig:
        return 'lueckenhafter-bestand (bei uns bewusst unpruefbar)'
    # 3. Sieht unser Parser den Verweis?
    vs = [v for N in Nq for v in N['verweise'] if basis(v['ziel']) == z['ziel']]
    if vs:
        v = vs[0]
        if v['historisch']:
            return 'unser-parser: historisch (' + v.get('grund', 'fassung') + ')'
        if v['ergebnis'] == 'unpruefbar':
            return 'unser-parser: unpruefbar' + (' (mehrdeutig)' if v.get('mehrdeutig') else '')
        if liste == 'path-missing':
            return 'unser-parser: liest diesen absatz nicht aus der kette'
        return 'unser-parser: ergebnis ' + v['ergebnis']
    # gleiche Fundstelle, bei uns anderes Ziel? („§§ 23 bis 25 der Ausführungsbestimmungen“: anderes Regelwerk)
    t = z['text']
    for N in Nq:
        for v in N['verweise']:
            if v['roh'] and (v['roh'] in t or t in v['roh']):
                if not v.get('ziel'):
                    return 'unser-parser: anderes regelwerk oder nicht zuordenbar (' + v['ergebnis'] + ')'
                return 'unser-parser: anderes ziel (' + v['ziel'] + ')'
    if re.match(r'Anlage|Anhang', t) or ' Anlage' in t[:12]:
        return 'unser-parser: anlagen pruefen wir nicht'
    return 'unser-parser-sieht-verweis-nicht'


def nummern(a):
    if a.get('bis') and a.get('nr', '').isdigit() and str(a['bis']).isdigit():
        return [str(i) for i in range(int(a['nr']), int(a['bis']) + 1)]
    return []


def abgleich(gesetze=None):
    """Schritt 2: je Klasse gemeinsam, nur sie, nur wir. Schreibt <liste>.tsv und zusammenfassung.json."""
    B = Bestand(gesetze or lade_gesetze())
    from .namen import Bestand as NB
    lueckig = {gid for gid, (G, _) in B.idx.items() if (lambda nb: nb.luecke_par or nb.luecke_art)(NB(G))}
    alle = lade_befunde()
    befunde_idx = collections.defaultdict(list)
    for code, L in alle.items():
        for b in L:
            if b.get('ziel'):
                befunde_idx[(basis(b['ort']), basis(b['ziel']))].append(b)
    ihre = zweitfund_schluessel()
    Z = lies_zuordnung()
    zusammen = {}
    for liste in LISTEN:
        rows = [z for z in Z if z['liste'] == liste]
        code, _ = KLASSE[liste]
        out = []
        gefunden = set()
        for z in rows:
            treffer = None
            if liste == 'duplicate-designation':
                treffer = next((b for b in alle['T03'] if not b['_gefiltert'] and basis(b['ort']) == z['ziel']
                                and b.get('treffer', '').startswith('doppelt')), None)
            else:
                for q in filter(None, z['quelle'].split(';')):
                    for b in befunde_idx.get((basis(q), z['ziel']), []):
                        if b['_gefiltert'] or not passt_klasse(b, liste):
                            continue
                        if liste == 'path-missing' and (z['ziel_absatz'] or None) not in (b.get('fehlende_absaetze') or [b['ziel_absatz']]):
                            continue
                        treffer = b
            zeile = {'seite': '', 'grund': '', 'quelle': z['quelle'], 'ziel': z['ziel'], 'ziel_absatz': z['ziel_absatz'],
                     'text': z['text'], 'ihr_law': z['ihr_law'], 'ihr_site': z['ihr_site'],
                     'ihr_ziel': (z['ihr_ziel'] + ' ' + z['ihr_pfad']).strip(), 'ihr_urteil': z['ihr_urteil'], 'unser_befund': ''}
            if treffer:
                gefunden.add(treffer['id'])
                zeile.update(seite='gemeinsam', unser_befund=treffer['id'])
            else:
                zeile.update(seite='nur_sie', grund=grund_nur_sie(z, liste, B, befunde_idx, lueckig))
            out.append(zeile)
        for b in alle[code]:
            if b['_gefiltert'] or not passt_klasse(b, liste) or b['id'] in gefunden:
                continue
            if liste == 'duplicate-designation' and not b.get('treffer', '').startswith('doppelt'):
                continue
            if liste != 'duplicate-designation' and ist_zweitfund(b, ihre):
                continue   # gleicher Fund, ihre Zeile weicht nur im Absatz ab
            out.append({'seite': 'nur_wir', 'grund': grund_nur_wir(b, ihre), 'quelle': b['ort'], 'ziel': b.get('ziel') or '',
                        'ziel_absatz': b.get('ziel_absatz') or '', 'text': b.get('roh') or b['zitat'], 'ihr_law': '',
                        'ihr_site': '', 'ihr_ziel': '', 'ihr_urteil': '', 'unser_befund': b['id']})
        felder = ['seite', 'grund', 'quelle', 'ziel', 'ziel_absatz', 'text', 'ihr_law', 'ihr_site', 'ihr_ziel', 'ihr_urteil', 'unser_befund']
        with open(os.path.join(ZIEL, f'{liste}.tsv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=felder, delimiter='\t')
            w.writeheader()
            w.writerows(sorted(out, key=lambda z: (z['seite'], z['grund'], z['quelle'], z['ziel'], z['ziel_absatz'])))

        def schl(z):   # ihre Zeilen auf (Quelle, Ziel, Absatz) verdichtet; unsere sind es schon
            return (z['quelle'] or z['ihr_law'] + '|' + z['ihr_site'] + '|' + z['text'], z['ziel'], z['ziel_absatz'])

        def kurz(g):
            return g.split(' (')[0].split(': ')[0] if not g.startswith(('unser-filter', 'unser-parser:')) else g.split(' (')[0]
        zusammen[liste] = {
            'unser_code': {'repealed-target': 'V01', 'unit-missing': 'V02 Ebene norm',
                           'path-missing': 'V02 Ebene absatz', 'duplicate-designation': 'T03 doppelt'}[liste],
            'ihre_zeilen': len(rows),
            'schluessel': {s: len({schl(z) for z in out if z['seite'] == s}) for s in ('gemeinsam', 'nur_sie', 'nur_wir')},
            'zeilen': dict(collections.Counter(z['seite'] for z in out)),
            'gruende_nur_sie': dict(collections.Counter(kurz(z['grund']) for z in out if z['seite'] == 'nur_sie').most_common()),
            'gruende_nur_wir': dict(collections.Counter(kurz(z['grund']) for z in out if z['seite'] == 'nur_wir').most_common()),
            'ihr_urteil_nur_sie': dict(collections.Counter(z['ihr_urteil'].split(' ')[0] for z in out
                                                           if z['seite'] == 'nur_sie' and z['ihr_urteil'])),
        }
    with open(os.path.join(ZIEL, 'zusammenfassung.json'), 'w', encoding='utf-8') as f:
        json.dump(zusammen, f, ensure_ascii=False, indent=1)
    return zusammen


# ---------------------------------------------------------------- neue Klassen V06, T04, T05

T04_KLASSE = {'title-mismatch': 'titel-weicht-ab', 'title-minor': 'titel-weicht-leicht-ab', 'title-prefix': 'titel-prefix',
              'repealed-titled': 'weggefallen-noch-betitelt', 'live-marked-repealed': 'geltend-als-weggefallen',
              'unit-unlisted': 'norm-fehlt-in-uebersicht', 'unit-unlisted-inactive': 'norm-fehlt-in-uebersicht (weggefallen)',
              'entry-no-unit': 'eintrag-ohne-norm', 'entry-no-unit-placeholder': 'eintrag-ohne-norm (weggefallen)',
              'entry-not-reproduced': 'eintrag-norm-nicht-abgedruckt', 'duplicate': 'zwei-uebersichten'}


def _bez_slug(d):
    d = re.sub(r'^\(X+\)\s*', '', d or '')
    m = re.match(r'(§§?|Art|Anlage)\s*(\S+)', d)
    return norm_slug(f'{m.group(1)} {m.group(2)}') if m else None


def abgleich_neu(gesetze=None):
    """V06, T04, T05 gegen ihre Listen. Schreibt neue-klassen.json und <code>.tsv in diesem Ordner."""
    G_all = gesetze or lade_gesetze()
    nach_gii = {G['gii']: G['id'] for G in G_all.values()}
    unsere = {}
    for code in ('V06', 'T04', 'T05'):
        with open(os.path.join(BEFUNDE, f'{code}.jsonl'), encoding='utf-8') as f:
            unsere[code] = [json.loads(z) for z in f]
    erg = {}
    # V06: ihre bewiesenen Fehler je (Verordnung, Zielnorm); Absatz nur bei path-missing
    ihre = {}
    for r in csv.DictReader(open(os.path.join(NACHBAR, 'enabling-lean.csv'), encoding='utf-8')):
        if r['lean'] == 'ok':
            continue
        gid, zid = nach_gii.get(r['reg']), nach_gii.get(r['tslug'])
        zs = ihr_slug(r['kind'], r['label'], r['ctx'])
        if gid and zid and zs:
            ihre.setdefault((gid, f'{zid}/{zs}'), []).append(r)
    wir = {}
    for b in unsere['V06']:
        wir.setdefault((b['ort'].rsplit('/', 1)[0], basis(b['ziel'])), []).append(b)
    zeilen = []
    for k in sorted(set(ihre) | set(wir)):
        seite = 'gemeinsam' if k in ihre and k in wir else 'nur_sie' if k in ihre else 'nur_wir'
        grund = ''
        if seite == 'nur_sie':
            G = G_all.get(k[0])
            vs = [v for N in (G or {}).get('normen', []) for v in N['verweise'] if basis(v.get('ziel')) == k[1]]
            ef = [v for v in vs if v.get('grund') == 'eingangsformel']
            grund = ('unser-parser: ' + ef[0]['ergebnis']) if ef else ('verweis-ausserhalb-der-eingangsformel' if vs else 'unser-parser-sieht-verweis-nicht')
        elif seite == 'nur_wir':
            grund = 'nicht-in-ihren-listen'
        zeilen.append({'seite': seite, 'grund': grund, 'ort': k[0], 'ziel': k[1],
                       'ihr_ergebnis': ','.join(sorted({r['lean'] for r in ihre.get(k, [])})),
                       'unser_befund': ','.join(b['id'] for b in wir.get(k, []))})
    erg['V06'] = zeilen
    # T04: (Gesetz, Norm) je Art des Fehlers
    ihre = []
    for p in sorted(glob.glob(os.path.join(NACHBAR, 'structure-toc-*.csv'))):
        kl = os.path.basename(p)[len('structure-toc-'):-4]
        for r in csv.DictReader(open(p, encoding='utf-8')):
            gid = nach_gii.get(r['slug'])
            s = _bez_slug(r['designation'])
            ihre.append((gid, f'{gid}/{s}' if gid and s else None, T04_KLASSE.get(kl, kl), r['designation'], r['detail']))
    wir = {}
    for b in unsere['T04']:
        art = b['treffer'].split(':')[0]
        wir[(b['ort'].rsplit('/', 1)[0], basis(b['ziel']) if b['ziel'] else None)] = (art, b)
    zeilen, gesehen = [], set()
    for gid, ziel, kl, bez, detail in ihre:
        w = wir.get((gid, ziel))
        if w:
            gesehen.add((gid, ziel))
            zeilen.append({'seite': 'gemeinsam' if w[0].split(' ')[0] == kl.split(' ')[0] else 'gemeinsam-andere-art',
                           'grund': '' if w[0] == kl else f'wir: {w[0]}', 'ort': gid or '', 'ziel': ziel or bez,
                           'ihr_ergebnis': f'{kl}: {detail[:120]}', 'unser_befund': w[1]['id']})
        else:
            g = 'wir vergleichen keine praefixe' if kl == 'titel-prefix' else \
                'nicht-abgedruckt (kein widerspruch bei uns)' if kl.startswith('eintrag-norm-nicht') else \
                'weggefallene norm, ohne eintrag (bei uns kein befund)' if kl.endswith('(weggefallen)') else \
                'unser-leser-findet-es-nicht'
            zeilen.append({'seite': 'nur_sie', 'grund': g, 'ort': gid or '', 'ziel': ziel or bez,
                           'ihr_ergebnis': f'{kl}: {detail[:120]}', 'unser_befund': ''})
    for k, (art, b) in sorted(wir.items(), key=lambda x: x[1][1]['id']):
        if k not in gesehen:
            zeilen.append({'seite': 'nur_wir', 'grund': art, 'ort': k[0], 'ziel': k[1] or '',
                           'ihr_ergebnis': '', 'unser_befund': b['id']})
    erg['T04'] = zeilen
    # T05: (Gesetz, Vermerktext)
    ihre = {}
    for name, art in (('structure-amendment-not-executable', 'nicht-ausfuehrbar'), ('structure-consolidation-incomplete', 'unvollstaendig')):
        for r in csv.DictReader(open(os.path.join(NACHBAR, name + '.csv'), encoding='utf-8')):
            kopf = r['designation'] == '(head)'
            ihre[(nach_gii.get(r['slug']), re.sub(r'^\w+:\s*', '', r['detail']).strip())] = art + ('' if kopf else f" ({r['designation']})")
    wir = {(b['ort'], b['zitat'].split(': ', 1)[1].strip()): b for b in unsere['T05']}
    zeilen = []
    for k in sorted(set(ihre) | set(wir), key=lambda x: (x[0] or '', x[1])):
        seite = 'gemeinsam' if k in ihre and k in wir else 'nur_sie' if k in ihre else 'nur_wir'
        zeilen.append({'seite': seite, 'grund': '' if seite == 'gemeinsam' else (('vermerk-an-der-norm, wir lesen nur kopfvermerke' if '(' in ihre[k] else 'vermerk-wortlaut') if seite == 'nur_sie' else 'nicht-in-ihren-listen'),
                       'ort': k[0] or '', 'ziel': '', 'ihr_ergebnis': ihre.get(k, ''), 'unser_befund': wir[k]['id'] if k in wir else '',
                       'vermerk': k[1][:200]})
    erg['T05'] = zeilen
    zusammen = {}
    for code, zs in erg.items():
        felder = ['seite', 'grund', 'ort', 'ziel', 'ihr_ergebnis', 'unser_befund'] + (['vermerk'] if code == 'T05' else [])
        with open(os.path.join(ZIEL, f'{code}.tsv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=felder, delimiter='\t')
            w.writeheader()
            w.writerows(zs)
        zusammen[code] = {'seiten': dict(collections.Counter(z['seite'] for z in zs)),
                          'gruende_nur_sie': dict(collections.Counter(z['grund'] for z in zs if z['seite'] == 'nur_sie').most_common()),
                          'gruende_nur_wir': dict(collections.Counter(z['grund'] for z in zs if z['seite'] == 'nur_wir').most_common())}
    with open(os.path.join(ZIEL, 'neue-klassen.json'), 'w', encoding='utf-8') as f:
        json.dump(zusammen, f, ensure_ascii=False, indent=1)
    return zusammen
