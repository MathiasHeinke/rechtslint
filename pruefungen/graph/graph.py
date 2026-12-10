"""Verweisgraph auf Norm- und Gesetzesebene und seine Kennzahlen. Nur Standardbibliothek."""
import collections


class Graph:
    """Gerichteter Graph über Normen. Kante a -> b, wenn a auf b verweist und b auflösbar ist (ergebnis ok).

    Verweise aus der Eingangsformel einer Verordnung („Auf Grund des § 4 des …“) nennen die
    Ermächtigungsgrundlage. Wer die Verordnung anwendet, muss sie nicht öffnen; sie gehen darum
    nicht in den Graphen, sondern in `ermaechtigung` (Normpaare)."""

    def __init__(self, gesetze):
        self.normen = {}            # id -> norm
        self.gesetz_von = {}        # norm id -> gesetz id
        for gid, G in gesetze.items():
            for n in G['normen']:
                self.normen[n['id']] = n
                self.gesetz_von[n['id']] = gid
        self.ids = list(self.normen)
        self.idx = {k: i for i, k in enumerate(self.ids)}
        self.gidx = {g: i for i, g in enumerate(gesetze)}
        self.gids = list(gesetze)
        self.g_of = [self.gidx[self.gesetz_von[k]] for k in self.ids]
        aus = [set() for _ in self.ids]
        self.kanten_roh = 0
        self.ermaechtigung = set()
        for k, n in self.normen.items():
            a = self.idx[k]
            eingang = n['bez'].lower().startswith('eingangsformel')
            if n.get('status') == 'zukuenftig':  # noch nicht in Kraft: keine Kanten, nicht in Ketten und Zyklen
                continue
            for v in n.get('verweise', []):
                if eingang:
                    if v['ergebnis'] == 'ok' and v['ziel'] in self.idx:
                        self.ermaechtigung.add((a, self.idx[v['ziel']]))
                    continue
                if v['ergebnis'] == 'ok' and v['ziel'] in self.idx and \
                        self.normen[v['ziel']].get('status') != 'zukuenftig':
                    b = self.idx[v['ziel']]
                    if b != a:
                        aus[a].add(b)
                        self.kanten_roh += 1
        self.aus = [sorted(s) for s in aus]
        ein = [[] for _ in self.ids]
        for a, s in enumerate(self.aus):
            for b in s:
                ein[b].append(a)
        self.ein = ein

    # ------------------------------------------------------------ Schritte
    def stufen(self, a, k=3):
        """Normen und Gesetze, die man über 1..k Schritte von a aus öffnen muss (a selbst nicht mitgezählt)."""
        gesehen = {a}
        rand = [a]
        normen, gesetze = [], []
        gs = set()
        for _ in range(k):
            neu = []
            for x in rand:
                for y in self.aus[x]:
                    if y not in gesehen:
                        gesehen.add(y)
                        neu.append(y)
                        gs.add(self.g_of[y])
            rand = neu
            normen.append(len(gesehen) - 1)
            gesetze.append(len(gs - {self.g_of[a]}))
        return normen, gesetze

    def tiefe(self, a, grenze=60):
        """Zahl der Schritte, bis von a aus nichts Neues mehr hinzukommt (Exzentrizität), höchstens grenze."""
        gesehen = {a}
        rand = [a]
        t = 0
        while rand and t < grenze:
            neu = [y for x in rand for y in self.aus[x] if y not in gesehen]
            neu = list(dict.fromkeys(neu))
            gesehen.update(neu)
            if neu:
                t += 1
            rand = neu
        return t

    # ------------------------------------------------------------ starke Zusammenhangskomponenten
    def scc(self):
        """Tarjan, iterativ. Gibt Liste von Komponenten (Listen von Knoten) in umgekehrter Topologie zurück."""
        n = len(self.ids)
        index = [-1] * n
        low = [0] * n
        auf_stapel = [False] * n
        stapel, komps = [], []
        zaehler = 0
        for s in range(n):
            if index[s] != -1:
                continue
            arbeit = [(s, 0)]
            index[s] = low[s] = zaehler
            zaehler += 1
            stapel.append(s)
            auf_stapel[s] = True
            while arbeit:
                v, i = arbeit[-1]
                if i < len(self.aus[v]):
                    arbeit[-1] = (v, i + 1)
                    w = self.aus[v][i]
                    if index[w] == -1:
                        index[w] = low[w] = zaehler
                        zaehler += 1
                        stapel.append(w)
                        auf_stapel[w] = True
                        arbeit.append((w, 0))
                    elif auf_stapel[w]:
                        low[v] = min(low[v], index[w])
                else:
                    arbeit.pop()
                    if arbeit:
                        u = arbeit[-1][0]
                        low[u] = min(low[u], low[v])
                    if low[v] == index[v]:
                        k = []
                        while True:
                            w = stapel.pop()
                            auf_stapel[w] = False
                            k.append(w)
                            if w == v:
                                break
                        komps.append(k)
        return komps

    def huelle(self):
        """Transitive Hülle je Norm: Zahl der erreichbaren Normen und Gesetze (ohne sich selbst, ohne eigenes Gesetz).

        Über die Kondensation in Komponenten, Mengen als Bitfelder (Python-int)."""
        komps = self.scc()
        komp_von = [0] * len(self.ids)
        for ci, k in enumerate(komps):
            for v in k:
                komp_von[v] = ci
        rn = [0] * len(komps)   # erreichbare Normen
        rg = [0] * len(komps)   # erreichbare Gesetze
        for ci, k in enumerate(komps):  # Tarjan liefert Senken zuerst
            bn, bg = 0, 0
            for v in k:
                bn |= 1 << v
                bg |= 1 << self.g_of[v]
            for v in k:
                for w in self.aus[v]:
                    cw = komp_von[w]
                    if cw != ci:
                        bn |= rn[cw]
                        bg |= rg[cw]
            rn[ci], rg[ci] = bn, bg
        normen = [0] * len(self.ids)
        gesetze = [0] * len(self.ids)
        for v in range(len(self.ids)):
            ci = komp_von[v]
            normen[v] = rn[ci].bit_count() - 1
            gesetze[v] = rg[ci].bit_count() - (1 if (rg[ci] >> self.g_of[v]) & 1 else 0)
        return normen, gesetze, komps, komp_von


def gesetzesgraph(g):
    """Kanten zwischen Gesetzen: (a, b) -> Zahl der Normverweise von a nach b, a != b."""
    k = collections.Counter()
    for a, s in enumerate(g.aus):
        ga = g.g_of[a]
        for b in s:
            gb = g.g_of[b]
            if ga != gb:
                k[(ga, gb)] += 1
    return k
