#!/usr/bin/env python3
"""python3 -I today.py <folder with building.json and segment.json from ov.py> <out.json>
Houses and streets of Carthage today inside the scene, in metres from 36.84975 N, 10.32512 E. Overture Maps 2026-12-16.0: OpenStreetMap, Microsoft and Google outlines (ODbL).
houses: [x, z, width along the street, depth, angle, metres to the nearest railway station]; streets: [class, points]; rails: points; outlines: named buildings."""
import json, math, sys
from shapely import wkb, STRtree
from shapely.geometry import box, Point
from shapely.ops import transform, linemerge, nearest_points
D, OUT = sys.argv[1:3]; X0, Z0, KX, KZ = 10.32512, 36.84975, 89075, 110980
geo = lambda r: transform(lambda x, y, z=None: ((x - X0) * KX, (Z0 - y) * KZ), wkb.loads(bytes.fromhex(r['geometry'])))
A = box(-1788, -1788, 1788, 1788); W = {'motorway': 12, 'trunk': 12, 'primary': 10, 'secondary': 9, 'tertiary': 8, 'residential': 6, 'unclassified': 6, 'living_street': 5, 'pedestrian': 5}
ST = [(-534, 893), (-293, 391), (51, -50), (344, -422), (882, -1322), (1103, -1872)]
by, rails = {}, []
for r in json.load(open(D + '/segment.json')):
    g = geo(r).intersection(A)
    if g.is_empty: continue
    L = [x for x in (g.geoms if hasattr(g, 'geoms') else [g]) if x.geom_type == 'LineString' and x.length > 3]
    if r['subtype'] == 'rail' and r.get('class') == 'light_rail': rails += L
    elif r['subtype'] == 'road' and r.get('class') in W: by.setdefault(r['class'], []).extend(L)
streets = []
for c, L in by.items():
    m = linemerge(L)
    for g in (m.geoms if hasattr(m, 'geoms') else [m]):
        if g.length > 12: streets.append([c, [[round(x, 1), round(z, 1)] for x, z in g.simplify(1.2).coords]])
lines = [g for L in by.values() for g in L]; T = STRtree(lines)
houses, out = [], {}
NAMED = {'palace': (1204, -779), 'zarrouk': (659, -245), 'cathedral': (-155, -437), 'mosque': (356, -1068), 'monique': (1222, -1335), 'ocean': (88, 721)}
for r in json.load(open(D + '/building.json')):
    g = geo(r)
    if g.geom_type != 'Polygon': g = max(g.geoms, key=lambda q: q.area)
    c = g.centroid
    if not A.buffer(-8).contains(c): continue
    k = next((n for n, p in NAMED.items() if math.dist(p, (c.x, c.y)) < 9 and g.area > 700), None)
    if k: out[k] = [[round(x, 1), round(z, 1)] for x, z in g.simplify(1).exterior.coords[:-1]]; continue
    if g.area < 32: continue
    e = list(g.minimum_rotated_rectangle.exterior.coords); m = g.minimum_rotated_rectangle.centroid; f = min(1, math.sqrt(g.area / g.minimum_rotated_rectangle.area) * 1.03)
    p, q = nearest_points(m, lines[T.nearest(m)]); toward = math.atan2(q.x - m.x, q.y - m.y); best = None
    for a, b, d in ((e[0], e[1], e[2]), (e[1], e[2], e[3])):                       # a-b is one side, b-d the other; the front is the side turned most to the street
        n = math.atan2(d[0] - b[0], d[1] - b[1])
        for s in (0, math.pi):
            t = math.cos(n + s - toward)
            if best is None or t > best[0]: best = (t, n + s, math.dist(a, b), math.dist(b, d))
    houses.append([round(m.x, 1), round(m.y, 1), round(best[2] * f, 1), round(best[3] * f, 1), round(math.degrees(best[1]) % 360, 1), round(min(math.dist(s, (m.x, m.y)) for s in ST))])
houses.sort()
mr = [[[round(x, 1), round(z, 1)] for x, z in g.simplify(.6).coords] for g in rails]
json.dump({'houses': houses, 'streets': streets, 'rails': mr, 'outlines': out}, open(OUT, 'w'), separators=(',', ':'))
print(len(houses), 'houses', len(streets), 'streets', len(mr), 'rails', {k: len(v) for k, v in out.items()}, 'biggest', sorted((h[2] * h[3] for h in houses))[-6:])
