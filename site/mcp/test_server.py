"""Prüft den MCP-Server mit echten JSON-RPC-Aufrufen über stdio.

  python3 -I site/mcp/test_server.py
"""
import json, os, subprocess, sys, time

SERVER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'server.py')


class Klient:
    def __init__(self, *arg):
        self.p = subprocess.Popen([sys.executable, '-I', SERVER, *arg], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, encoding='utf-8')
        self.n = 0

    def rufe(self, methode, params=None, benachrichtigung=False):
        m = {'jsonrpc': '2.0', 'method': methode, **({'params': params} if params is not None else {})}
        if not benachrichtigung:
            self.n += 1
            m['id'] = self.n
        self.p.stdin.write(json.dumps(m) + '\n')
        self.p.stdin.flush()
        if benachrichtigung:
            return None
        r = json.loads(self.p.stdout.readline())
        assert r['id'] == self.n and r['jsonrpc'] == '2.0', r
        return r

    def werkzeug(self, name, **arg):
        t = time.time()
        r = self.rufe('tools/call', {'name': name, 'arguments': arg})['result']
        return r, round(time.time() - t, 2)

    def ende(self):
        self.p.stdin.close()
        self.p.wait(timeout=10)


def pruefe(bed, text):
    print(('ok    ' if bed else 'FEHLER') + ' ' + text)
    if not bed:
        pruefe.fehler += 1


pruefe.fehler = 0
k = Klient()
r = k.rufe('initialize', {'protocolVersion': '2025-06-18', 'capabilities': {}, 'clientInfo': {'name': 'test', 'version': '0'}})['result']
pruefe(r['protocolVersion'] == '2025-06-18' and 'tools' in r['capabilities'], f'initialize: {r["serverInfo"]}')
k.rufe('notifications/initialized', benachrichtigung=True)
t = k.rufe('tools/list')['result']['tools']
namen = [x['name'] for x in t]
pruefe(namen == ['search_laws', 'get_law', 'get_norm', 'list_findings', 'find_references', 'lean_get', 'lean_coverage'], f'tools/list: {namen}')

r, s = k.werkzeug('search_laws', query='bgb 823')
pruefe(r['structuredContent']['treffer'][0]['id'] == 'bund/bgb/823', f'search_laws bgb 823 -> {r["structuredContent"]["treffer"][0]} ({s} s)')
r, s = k.werkzeug('search_laws', query='Strafgesetzbuch', limit=3)
pruefe(any(x['id'] == 'bund/stgb' for x in r['structuredContent']['treffer']), f'search_laws Strafgesetzbuch -> {[x["id"] for x in r["structuredContent"]["treffer"]]} ({s} s)')
r, s = k.werkzeug('get_law', id='bund/gg', mit_normen=True)
sc = r['structuredContent']
pruefe(sc['abk'] == 'GG' and any(n['id'] == 'bund/gg/art-20' for n in sc['normen']), f'get_law bund/gg: {sc["normen_anzahl"]} Normen ({s} s)')
r, s = k.werkzeug('get_norm', id='bund/bgb/823')
sc = r['structuredContent']
pruefe([x['schluessel'] for x in sc['stellen']] == ['abs1', 'abs2'], f'get_norm bund/bgb/823: Stellen {[x["adresse"] for x in sc["stellen"]]} ({s} s)')
r, s = k.werkzeug('get_norm', id='bund/stgb/242/abs1')
sc = r['structuredContent']
pruefe(len(sc['stellen']) == 1 and sc['stellen'][0]['lean'] and sc.get('lean'), f'get_norm bund/stgb/242/abs1: lean {sc["stellen"][0]["lean"]}, {sc.get("lean")} ({s} s)')
r, s = k.werkzeug('list_findings', code='T01', ort='bund/lngg/13')
sc = r['structuredContent']
pruefe(sc['gesamt'] >= 1 and '31. Juni' in sc['befunde'][0]['zitat'], f'list_findings T01 bund/lngg/13: {sc["gesamt"]} ({s} s)')
r, s = k.werkzeug('list_findings', code='V01', ort='bund/sgb-8/60')
pruefe(r['structuredContent']['gesamt'] >= 1, f'list_findings V01 bund/sgb-8/60: {r["structuredContent"]["gesamt"]} ({s} s)')
r, s = k.werkzeug('find_references', id='bund/sgb-8/60', richtung='aus')
sc = r['structuredContent']
pruefe(any(v['ziel'] == 'bund/zpo/790' for v in sc['ausgehend']), f'find_references aus bund/sgb-8/60: {len(sc["ausgehend"])} ({s} s)')
r, s = k.werkzeug('find_references', id='bund/bgb/823', richtung='ein', limit=5)
sc = r['structuredContent']
pruefe(sc['eingehend_gesamt'] >= 2 and all(e['von'] for e in sc['eingehend']), f'find_references ein bund/bgb/823: {sc["eingehend_gesamt"]} eingehend ({s} s, erster Aufruf)')
r, s = k.werkzeug('find_references', id='bund/zpo/790', richtung='ein', limit=5)
sc = r['structuredContent']
pruefe(any(e['von'] == 'bund/sgb-8/60' and e['von_stelle'] == 't1' for e in sc['eingehend']), f'find_references ein bund/zpo/790: {[(e["von"], e["von_stelle"]) for e in sc["eingehend"]]} ({s} s, aus dem Speicher)')
r, s = k.werkzeug('find_references', id='bund/einigvtr/art-3', richtung='ein', limit=1)
pruefe(r['structuredContent']['eingehend_gesamt'] > 500, f'find_references ein bund/einigvtr/art-3: {r["structuredContent"]["eingehend_gesamt"]} ({s} s)')
r, s = k.werkzeug('lean_get', id='bund/bgb/1517')
sc = r['structuredContent']
pruefe(any(x['id'] == 'LK05' for x in sc['auffaelligkeiten']) and sc['quelle']['name'] == 'Lukas Kawerau', f'lean_get bund/bgb/1517: {sc.get("stand")}, {[x["id"] for x in sc["auffaelligkeiten"]]} ({s} s)')
r, s = k.werkzeug('lean_coverage')
sc = r['structuredContent']
pruefe(len(sc['auffaelligkeiten']) == 13, f'lean_coverage: {[(g["id"], g["mit_regeln"]) for g in sc["gesetze"]]} ({s} s)')
r, s = k.werkzeug('lean_coverage', gesetz='bund/stgb')
pruefe(r['structuredContent']['normen']['bund/stgb/242']['stand'] == 'vollstaendig', f'lean_coverage bund/stgb: {len(r["structuredContent"]["normen"])} Normen ({s} s)')
r, s = k.werkzeug('get_norm', id='bund/gibtsnicht/1')
pruefe(r['isError'], f'Fehlerfall get_norm unbekannt: {r["content"][0]["text"]}')
e = k.rufe('tools/call', {'name': 'schreiben', 'arguments': {}})
pruefe('error' in e, f'unbekanntes Werkzeug: {e.get("error")}')
k.ende()

k = Klient('--ohne-nachbar')
k.rufe('initialize', {'protocolVersion': '2025-06-18', 'capabilities': {}, 'clientInfo': {'name': 'test', 'version': '0'}})
r, s = k.werkzeug('lean_get', id='bund/bgb/1517')
pruefe(r['isError'], f'--ohne-nachbar lean_get: {r["content"][0]["text"]}')
r, s = k.werkzeug('get_norm', id='bund/bgb/1517')
pruefe('lean' not in r['structuredContent'], '--ohne-nachbar get_norm ohne Lean-Teil')
k.ende()
print('Fehler:', pruefe.fehler)
sys.exit(1 if pruefe.fehler else 0)
