"""Liest Lukas Kaweraus Repo lean4germanlaw (nachbar/lean4germanlaw) für Website, API und MCP-Server.

Nur Standardbibliothek. Übernommen werden Abdeckung je Norm, Aussagen je Absatz mit Link auf die
Lean-Quelle am festen Commit und die Auffälligkeiten aus docs/rechtsbefunde.md. Lean-Quelltext wird
nicht kopiert, nur verlinkt.

  import kawerau
  k = kawerau.lade(repo, gii_zu_id)   # None, wenn das Repo fehlt
"""
import collections, json, os, re, subprocess

NAME, PROJEKT = 'Lukas Kawerau', 'lean4germanlaw'
REPO_URL = 'https://github.com/lukaskawerau/lean4germanlaw'
GESETZE = [('bgb', 'bund/bgb'), ('hgb', 'bund/hgb'), ('stgb', 'bund/stgb')]
STEUER = {'EStG': 'bund/estg', 'UStG': 'bund/ustg-1980', 'AO': 'bund/ao-1977'}
STAND = collections.OrderedDict([
    ('vollstaendig', 'vollständig erfasst'), ('teilweise', 'teilweise erfasst'), ('verknuepft', 'mit Regeln verknüpft'),
    ('regeln', 'Regeltext mit Lean-Regeln'), ('ohne', 'Normtext gespeichert, noch keine Regel')])
# Wo die Auffälligkeit im Text steht (Hand-Zuordnung je Überschriftanfang); alle verlinkten Normen stehen in 'erwaehnt'.
# Hauptnormen je Auffälligkeit, nach laufender Nummer in docs/rechtsbefunde.md am festen Commit
# (von Hand gelesen; der Text nennt daneben weitere Normen, die als „ebenfalls genannt“ erscheinen).
COMMIT_GELESEN = '4c8d3d7'
BETROFFEN = {
    1: ['bund/bgb/75'], 2: ['bund/bgb/738', 'bund/bgb/740c'], 3: ['bund/zag-2018/60'], 4: ['bund/bgb/1502'],
    5: ['bund/bgb/1517'], 6: ['bund/bgbeg/art-229-72'], 7: ['bund/bgb/1832'], 8: ['bund/bgb/1862'],
    9: ['bund/bgb/1863'], 10: ['bund/bgb/1874'], 11: ['bund/bgb/650c'], 12: ['bund/hoai-2013/35'], 13: ['bund/bgb/357b'],
}
DEKL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|partial|unsafe)\s+)*"
                  r"(?:def|theorem|lemma|abbrev|structure|inductive|instance|class|opaque|axiom)\s+([\w.'!?]+)")


def _sha(repo):
    try:
        return subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return ''


def gii_norm(url, gii_zu_id):
    """https://www.gesetze-im-internet.de/<gii>/__823.html -> bund/bgb/823"""
    m = re.match(r'https?://www\.gesetze-im-internet\.de/([^/]+)/([^/#?]+)\.html', url)
    if not m or m.group(1) not in gii_zu_id:
        return None
    g, s = gii_zu_id[m.group(1)], m.group(2)
    if s.startswith('__'):
        return f'{g}/{s[2:]}'
    m2 = re.fullmatch(r'art_(\w+?)__(\w+)', s)
    if m2:
        return f'{g}/art-{m2.group(1)}-{m2.group(2)}'
    m2 = re.fullmatch(r'art_(\w+)', s)
    return f'{g}/art-{m2.group(1)}' if m2 else None


class _Zeilen:
    """Deklarationsname -> Zeile, je Lean-Datei einmal gelesen."""

    def __init__(self, repo):
        self.repo, self.cache = repo, {}

    def zeile(self, datei, name):
        if datei not in self.cache:
            idx = {}
            p = os.path.join(self.repo, datei)
            if os.path.isfile(p):
                for i, z in enumerate(open(p, encoding='utf-8', errors='replace'), 1):
                    m = DEKL.match(z)
                    if m:
                        idx.setdefault(m.group(1).rsplit('.', 1)[-1], i)
            self.cache[datei] = idx
        return self.cache[datei].get(name.rsplit('.', 1)[-1])


def _absatzlabel(s):
    t = []
    if s.get('absatz'):
        t.append(f'Abs. {s["absatz"]}')
    if s.get('satz'):
        t.append(f'Satz {s["satz"]}')
    if s.get('nummer'):
        t.append(f'Nr. {s["nummer"]}')
    return ' '.join(t)


def lade(repo, gii_zu_id):
    if not os.path.isdir(os.path.join(repo, 'reports')):
        return None
    sha = _sha(repo)
    blob = f'{REPO_URL}/blob/{sha or "main"}/'
    zeilen = _Zeilen(repo)
    gesetze, normen = [], {}

    for kurz, gid in GESETZE:
        p = os.path.join(repo, 'reports', f'{kurz}-pakete.json')
        if not os.path.isfile(p):
            continue
        d = json.load(open(p, encoding='utf-8'))
        pakete = {pk['id']: pk for pk in d['packages']}
        s = d['summary']
        st = collections.Counter()
        for pc in d['paragraphCoverage']:
            nid = f'{gid}/{pc["paragraph"]}'
            if pc.get('packageInventoryComplete') and pc.get('allInventoriedPackageStatementsModeled'):
                stand = 'vollstaendig'
            elif pc.get('packages'):
                stand = 'teilweise'
            elif pc.get('linkedRules'):
                stand = 'verknuepft'
            else:
                stand = 'ohne'
            st[stand] += 1
            eintrag = {'stand': stand, 'stand_text': STAND[stand], 'pakete': [], 'aussagen': []}
            for pid in pc.get('packages') or []:
                pk = pakete.get(pid)
                if not pk:
                    continue
                datei = pk['leanModule'].replace('.', '/') + '.lean'
                eintrag['pakete'].append({'id': pid, 'modul': pk['leanModule'], 'url': blob + datei})
                for sec in pk.get('sections', []):
                    if str(sec.get('paragraph')) != str(pc['paragraph']):
                        continue
                    for a in sec.get('statements', []):
                        regel = (a.get('leanRules') or [''])[0]
                        z = zeilen.zeile(datei, regel) if regel else None
                        eintrag['aussagen'].append({
                            'id': a['id'], 'absatz': a.get('absatz') or '', 'satz': a.get('satz'), 'nummer': a.get('nummer'),
                            'stelle': _absatzlabel(a), 'status': a.get('status'), 'auszug': a.get('excerpt') or '',
                            'regel': regel, 'url': blob + datei + (f'#L{z}' if z else ''), 'faelle': len(a.get('caseIds') or [])})
            normen[nid] = eintrag
        gesetze.append({'id': gid, 'kurz': kurz.upper() if kurz != 'stgb' else 'StGB', 'mit_text': s['paragraphsWithSourceText'],
                        'mit_regeln': s['paragraphsWithAnyLinkedRules'], 'vollstaendig': s['paragraphsWithModeledCompleteInventories'],
                        'aussagen': s.get('packageStatementsByStatus', {}), 'faelle': s.get('executedCases', 0),
                        'stand': dict(st), 'bericht': blob + f'reports/{kurz}-pakete.md', 'inventur': blob + f'reports/{kurz}-inventar.md'})

    p = os.path.join(repo, 'reports', 'steuerrecht-inventar.json')
    if os.path.isfile(p):
        for law in json.load(open(p, encoding='utf-8')):
            gid = STEUER.get(law['law'])
            if not gid:
                continue
            mit, regeln = 0, 0
            for r in law['records']:
                for pc in r.get('paragraphCoverage') or []:
                    m = re.fullmatch(r'(?:§|Art\.?)\s*(\S+)', pc['paragraph'])
                    if not m:
                        continue
                    nid = f'{gid}/{m.group(1)}'
                    mit += 1
                    regeln += pc.get('ruleCount') or 0
                    eintrag = normen.setdefault(nid, {'stand': 'regeln', 'stand_text': STAND['regeln'], 'pakete': [], 'aussagen': []})
                    eintrag['pakete'].append({'id': 'steuerrecht', 'modul': f'GermanLegalLean.Statutes.{law["law"]}',
                                              'url': f'{REPO_URL}/tree/{sha or "main"}/GermanLegalLean/Statutes/{law["law"]}'})
                    eintrag['regeln'] = (eintrag.get('regeln') or 0) + (pc.get('ruleCount') or 0)
                    eintrag['absaetze'] = {k: len(v.get('rules') or []) for k, v in (pc.get('subsections') or {}).items()}
            gesetze.append({'id': gid, 'kurz': law['law'], 'mit_text': len(law['records']), 'mit_regeln': mit, 'vollstaendig': None,
                            'aussagen': {'regeln': regeln}, 'faelle': None, 'stand': {'regeln': mit},
                            'bericht': blob + 'reports/steuerrecht.md', 'inventur': blob + 'reports/steuerrecht-inventar.json'})

    befunde = []
    p = os.path.join(repo, 'docs', 'rechtsbefunde.md')
    if os.path.isfile(p):
        teile = re.split(r'^## ', open(p, encoding='utf-8').read(), flags=re.M)[1:]
        for i, t in enumerate(teile, 1):
            titel, _, rumpf = t.partition('\n')
            erw = []
            for url in re.findall(r'\]\((https?://www\.gesetze-im-internet\.de/[^)]+)\)', rumpf):
                nid = gii_norm(url, gii_zu_id)
                if nid and nid not in erw:
                    erw.append(nid)
            betr = BETROFFEN.get(i, erw[:1]) if sha.startswith(COMMIT_GELESEN) else erw[:1]
            befunde.append({'id': f'LK{i:02d}', 'titel': titel.strip(), 'markdown': rumpf.strip(), 'normen': betr, 'erwaehnt': erw,
                            'url': blob + 'docs/rechtsbefunde.md#' + _gh_anker(titel.strip())})
    return {'name': NAME, 'projekt': PROJEKT, 'repo': REPO_URL, 'commit': sha, 'blob': blob, 'gesetze': gesetze, 'normen': normen, 'befunde': befunde}


def _gh_anker(t):
    t = t.lower()
    t = re.sub(r'[^\w\- ]', '', t)
    return t.replace(' ', '-')
