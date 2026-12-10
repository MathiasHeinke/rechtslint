"""Erzeugt site/vorlagen/karte.json (SVG-Pfade der 16 Länder) aus Natural Earth 10m admin-1 (gemeinfrei).

Einmalig: python3 -I site/werkzeug/karte.py <de.json> ; de.json = DEU-Features aus
ne_10m_admin_1_states_provinces.geojson (github.com/nvkelso/natural-earth-vector).
"""
import json, math, sys, os
src = json.load(open(sys.argv[1]))
K = math.cos(math.radians(51.2))
W = 520


def proj(lon, lat):
    return lon * K, -lat


def dp(pts, eps):
    if len(pts) < 3:
        return pts
    a, b = pts[0], pts[-1]
    dx, dy = b[0] - a[0], b[1] - a[1]
    n = math.hypot(dx, dy) or 1e-12
    dmax, idx = 0, 0
    for i in range(1, len(pts) - 1):
        p = pts[i]
        d = abs(dy * (p[0] - a[0]) - dx * (p[1] - a[1])) / n
        if d > dmax:
            dmax, idx = d, i
    if dmax > eps:
        return dp(pts[:idx + 1], eps)[:-1] + dp(pts[idx:], eps)
    return [a, b]


rings = []
for f in src['features']:
    g = f['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for poly in polys:
        for ring in poly:
            rings.append([proj(*c[:2]) for c in ring])
xs = [p[0] for r in rings for p in r]; ys = [p[1] for r in rings for p in r]
x0, y0 = min(xs), min(ys)
s = W / (max(xs) - x0)
H = round((max(ys) - y0) * s)
out = {'w': W, 'h': H, 'laender': []}
for f in src['features']:
    pr = f['properties']
    g = f['geometry']
    polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    d = []
    area_max, cen = 0, (0, 0)
    for poly in polys:
        for ri, ring in enumerate(poly):
            pts = [((proj(*c[:2])[0] - x0) * s, (proj(*c[:2])[1] - y0) * s) for c in ring]
            m = len(pts) // 2
            sp = dp(pts[:m + 1], 0.6)[:-1] + dp(pts[m:], 0.6)
            if len(sp) < 4:
                continue
            a = sum(sp[i][0] * sp[i + 1][1] - sp[i + 1][0] * sp[i][1] for i in range(len(sp) - 1)) / 2
            if abs(a) < 6 and ri == 0 and len(polys) > 1:
                continue  # kleine Inseln weglassen
            d.append('M' + 'L'.join(f'{x:.1f},{y:.1f}' for x, y in sp[:-1]) + 'Z')
            if ri == 0 and abs(a) > area_max:
                area_max = abs(a)
                cx = sum(p[0] for p in sp) / len(sp); cy = sum(p[1] for p in sp) / len(sp)
                cen = (round(cx, 1), round(cy, 1))
    out['laender'].append({'kz': pr['iso_3166_2'].split('-')[1].lower(), 'name': pr['name'], 'd': ''.join(d), 'mitte': cen})
ziel = os.path.join(os.path.dirname(__file__), '..', 'vorlagen', 'karte.json')
os.makedirs(os.path.dirname(ziel), exist_ok=True)
json.dump(out, open(ziel, 'w'), ensure_ascii=False, separators=(',', ':'))
print(W, H, sum(len(l['d']) for l in out['laender']))
