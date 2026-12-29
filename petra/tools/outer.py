#!/usr/bin/env python3
"""The scenes outside the square of Petra: petra/petra.json (scenes, landmarks with scene.in) -> site/cities/<scene>.json.
Each scene has its own origin and its own square; nothing is shortened: 1 unit = 1 metre. x = east, z = south.
Ground: Copernicus DEM 30 m. Cliffs, paths, outlines: OpenStreetMap through Overture (petra/sources/outer-extract.json).
Gorge widths and rims stand in the document under scenes.<id>.gorge and are imagined where it says so.
usage: outer.py [scene ...]   MAP=dir writes a picture of the ground"""
import json, math, base64, os, sys, random
import numpy as np, rasterio
from shapely import wkt
from shapely.geometry import LineString, Point, Polygon
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..'); SRC = os.path.join(HERE, '..', 'sources'); KY = 110860
D = json.load(open(os.path.join(HERE, '..', 'petra.json'))); O = json.load(open(os.path.join(SRC, 'outer-extract.json')))['items']
KX = D['place']['metres_per_degree']['lon']
d = rasterio.open(os.path.join(SRC, 'dem-copernicus-30m-outer.tif')); A = d.read(1).astype(float); T = d.transform
smooth = lambda a, b, v: (lambda t: t*t*(3-2*t))(np.clip((np.asarray(v, float) - a) / (b - a), 0, 1))
def cub(f): return np.stack([((-.5*f+1)*f-.5)*f, (1.5*f-2.5)*f*f+1, ((-1.5*f+2)*f+.5)*f, (.5*f-.5)*f*f], -1)
def h2(x, y): n = (x * 374761393 + y * 668265263) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffffffff) / 4294967296
def noise(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float); xi = np.floor(x).astype(np.int64); yi = np.floor(y).astype(np.int64); u = x - xi; v = y - yi; u = u*u*(3-2*u); v = v*v*(3-2*v)
    return (h2(xi, yi)*(1-u)+h2(xi+1, yi)*u)*(1-v)+(h2(xi, yi+1)*(1-u)+h2(xi+1, yi+1)*u)*v
none = lambda v: isinstance(v, dict) and v.get('found') is False
clean = lambda o: {k: v for k, v in o.items() if v is not None}
turn = lambda looks: round(math.remainder(math.pi - math.radians(looks), 2 * math.pi), 4)
R2 = lambda P: [[round(a, 2), round(b, 2)] for a, b in P]

class Scene:
    def __init__(s, k):
        s.k = k; s.S = S = json.loads(json.dumps(D['scenes'][k])); s.la, s.lo = S['origin']['lat'], S['origin']['lon']; s.half, s.g, s.base = S['half'], S['grid'], S['base']
        s.n = int(round(2 * s.half / s.g)) + 1; ax = np.arange(s.n) * s.g - s.half; s.X, s.Z = np.meshgrid(ax, ax); s.H = s.dem(s.X, s.Z); s.H0 = s.H.copy()
        s.items = [o for o in O if o['scene'] == k]; s.shells = []; s.cut = {}; s.calm = np.full(s.X.shape, 1e9); s.L = [l for l in D['landmarks'] if l['scene'].get('in') == k]
        if S.get('gorge'): s.gorge()
        for c in S.get('cliffs', []): s.face(c, s.way(c), None, None)
        for q in S.get('peaks', []):   # a sharp top that cells of 30 m blur: lifted to its real height, falling away on all sides
            r = np.hypot(s.X - q['x'], s.Z - q['z']); y = q['top'] - s.base; e = np.clip(1 - r / q['r'], 0, 1) ** 1.6; c = float(s.dem(q['x'], q['z'])); s.H = np.where(r < q['r'], np.maximum(s.H, s.H + (y - c) * e), s.H); s.H = np.where(r < q['r'], np.minimum(s.H, y - .85 * np.clip(r - 17, 0, 45) - .3 * np.maximum(0, r - 62)), s.H)
        for l in s.L:
            for q in l['scene'].get('levels', []): s.level(q)
        s.texture(); s.lips(); s.city()
    xz = lambda s, lo, la: ((lo - s.lo) * KX, -(la - s.la) * KY)
    def way(s, ref):
        o = next(o for o in s.items if (o['ref'] or '').split('@')[0] == ref); g = wkt.loads(o['wkt']); return [s.xz(*p[:2]) for p in (g.exterior.coords if g.geom_type == 'Polygon' else g.coords)]
    def dem(s, x, z):
        x = np.asarray(x, float); z = np.asarray(z, float); c = (x / KX + s.lo - T.c) / T.a - .5; r = (-z / KY + s.la - T.f) / T.e - .5; i = np.floor(c).astype(int); j = np.floor(r).astype(int); wx = cub(c - i); wy = cub(r - j); h = 0
        for a in range(4):
            for b in range(4): h = h + wy[..., a] * wx[..., b] * A[np.clip(j + a - 1, 0, A.shape[0] - 1), np.clip(i + b - 1, 0, A.shape[1] - 1)]
        return h - s.base
    def bil(s, x, z):
        n, g, H = s.n, s.g, s.H; fx = min(max((x + s.half) / g, 0), n - 1.001); fz = min(max((z + s.half) / g, 0), n - 1.001); i, j = int(fx), int(fz); u, v = fx - i, fz - j; a, b, c, e = H[j, i], H[j, i + 1], H[j + 1, i], H[j + 1, i + 1]
        return float(a + (b - a) * u + (c - a) * v if u + v < 1 else e + (c - e) * (1 - u) + (b - e) * (1 - v))
    def field(s, pts):
        "distance, side (+ = left of the line) and way along the line, for every grid point"
        D_ = np.full(s.X.shape, 1e9); Sg = np.zeros(s.X.shape); Al = np.zeros(s.X.shape); s0 = 0
        for (ax, az), (bx, bz) in zip(pts, pts[1:]):
            L = math.hypot(bx - ax, bz - az)
            if L < .01: continue
            dx, dz = (bx - ax) / L, (bz - az) / L; t = np.clip((s.X - ax) * dx + (s.Z - az) * dz, 0, L); q = np.hypot(s.X - ax - dx * t, s.Z - az - dz * t); m = q < D_
            D_[m] = q[m]; Sg[m] = np.sign((s.X - ax) * dz - (s.Z - az) * dx)[m]; Al[m] = (s0 + t)[m]; s0 += L
        return D_, Sg, Al
    def gorge(s):
        G = s.S['gorge']; P = s.way(G['path']); P = [p for p in P if p[0] <= G['from_x']] ; l = LineString(P); s.path = l; W = G['widths']
        w = lambda a: float(np.interp(a, [q[0] for q in W], [q[1] for q in W])); F = G['floor']; fl = lambda a: np.interp(a, [q[0] for q in F], [q[1] - s.base for q in F]); s.floor = fl
        walls = {}
        for k, side in (('s', 1), ('n', -1)):
            o = []
            for a in np.arange(0, l.length + .1, 4):
                p = l.interpolate(a); A_ = l.interpolate(max(0, a - 7)); B_ = l.interpolate(min(l.length, a + 7)); L = math.hypot(B_.x - A_.x, B_.y - A_.y) or 1; h = w(a) / 2 * (1 + (.3 * (float(noise(a * .06 + side * 9, 2.2)) - .5) if w(a) > 5 else 0))
                o.append((p.x + side * (B_.y - A_.y) / L * h, p.y - side * (B_.x - A_.x) / L * h))
            walls[k] = o
        south = [tuple(p) for p in G['outer_south']] + walls['s']; north = walls['n'][::-1] + [tuple(p) for p in G['outer_north']]
        D_, Sg, Al = s.field(P); f = fl(Al); wid = np.interp(Al, [q[0] for q in W], [q[1] for q in W]); inside = D_ < 40
        rim = lambda a: G['rim'][0] + (G['rim'][1] - G['rim'][0]) * noise(np.asarray(a) / 31., 5.5)
        for k, P_ in (('south', south), ('north', north)):
            line = LineString(P_); Dq, Sq, Aq = s.field(P_); rock = (Sq > 0) & (Dq < 70); front = (Sq <= 0) & (Dq < 26)
            near = np.array([float(fl(l.project(Point(line.interpolate(a))))) for a in np.arange(0, line.length + 6, 6)]); foot = np.interp(Aq, np.arange(0, line.length + 6, 6), near); end = smooth(0, 45, np.minimum(Aq, line.length - Aq)); lip = foot + rim(Aq) * end
            e = smooth(20, 70, Dq); up = np.maximum(s.H0, lip) * (1 - e) + s.H0 * e; s.H = np.where(rock & (Dq >= 9), np.maximum(up, np.where(s.done if hasattr(s, 'done') else False, s.H, -1e9)), s.H)
            s.H = np.where((rock & (Dq < 9)), foot * end + s.H * (1 - end), s.H); e2 = smooth(10, 26, Dq); s.H = np.where(front & ~(D_ < wid / 2 + 1), np.minimum(s.H, foot + .3) * (1 - e2) * end + s.H * (1 - (1 - e2) * end), s.H); s.done = rock if not hasattr(s, 'done') else s.done | rock
            s.runs(k, P_, lambda a, near=near: float(np.interp(a, np.arange(0, len(near)) * 6, near)))
        s.H = np.where(D_ < wid / 2 + 6, f, s.H); s.calm = np.minimum(s.calm, D_ * .5)
    def runs(s, k, P, foot=None):
        "cuts a cliff line at the monuments that stand in it"
        l = LineString(P); F = []
        for m in s.L:
            for q in m['scene']['pieces']:
                if q.get('wall') == k: c = l.project(Point(q['x'], q['z'])); F.append((c - q['w'] / 2 - .5, c + q['w'] / 2 + .5, q, m))
        F.sort(key=lambda f: f[0]); a = 0; out = []
        for L0, L1, q, m in F:
            A_, B_ = l.interpolate(L0), l.interpolate(L1); t = (B_.x - A_.x, B_.y - A_.y); L = math.hypot(*t); t = (t[0] / L, t[1] / L); c = ((A_.x + B_.x) / 2, (A_.y + B_.y) / 2)
            y = (foot((L0 + L1) / 2) if foot else s.bil(c[0] - t[1] * 4, c[1] + t[0] * 4)) + q.get('up', 0); q['_at'] = (round(c[0], 2), round(c[1], 2), round(y, 2), round(math.atan2(-t[1], t[0]), 4))
            if L0 - a > .6: out.append((a, L0, None, 0))
            out.append((L0, L1, m['id'] + q.get('tag', ''), round(y + q['h'] + 1.5, 2))); a = L1; s.at = getattr(s, 'at', {}); s.at[m['id'] + q.get('tag', '')] = q['_at']; s.cut[m['id'] + q.get('tag', '')] = q.get('from', m['periods'][0]['from'])
        if l.length - a > .6: out.append((a, l.length, None, 0))
        for i, (a, b, tag, top) in enumerate(out):
            m_ = max(1, round((b - a) / 4)); pts = [l.interpolate(a + (b - a) * j / m_) for j in range(m_ + 1)]
            if tag: e = (pts[0], pts[-1]); pts = [Point(e[0].x + (e[1].x - e[0].x) * j / m_, e[0].y + (e[1].y - e[0].y) * j / m_) for j in range(m_ + 1)]
            s.shells.append(dict(k=k, tag=tag, top=top, p=[(p.x, p.y) for p in pts], foot=[foot(a + (b - a) * j / m_) for j in range(m_ + 1)] if foot else None, first=i == 0, last=i == len(out) - 1))
    def face(s, k, P, *_):
        "a mapped cliff; OpenStreetMap draws it with the high ground on the left"
        l = LineString(P); P = [l.interpolate(a) for a in np.arange(0, l.length, 7)]; P = [(p.x, p.y) for p in P if max(abs(p.x), abs(p.y)) < s.half - 20]
        if len(P) < 3: return
        Dq, Sq, Aq = s.field(P); l = LineString(P); ss = np.arange(0, l.length + 7, 7); hi, lo = [], []
        for a in ss:
            p = l.interpolate(min(a, l.length)); A_ = l.interpolate(max(0, a - 9)); B_ = l.interpolate(min(l.length, a + 9)); L = math.hypot(B_.x - A_.x, B_.y - A_.y) or 1; nx, nz = (B_.y - A_.y) / L, -(B_.x - A_.x) / L
            hi.append(max(float(s.dem(p.x + nx * r, p.y + nz * r)) for r in (10, 22, 34))); lo.append(min(float(s.dem(p.x - nx * r, p.y - nz * r)) for r in (0, 12, 26)))
        sm = lambda v: np.convolve(np.pad(v, 2, 'edge'), np.ones(5) / 5, 'valid'); hi, lo = sm(hi), sm(lo); hh, ll = np.interp(Aq, ss, hi), np.interp(Aq, ss, lo); e = smooth(8, 46, Dq); ends = smooth(0, 24, np.minimum(Aq, l.length - Aq))
        up = (Sq > 0) & (Dq < 46); s.H = np.where(up & (Dq >= 8), np.maximum(hh, s.H) * (1 - e) + s.H * e, s.H); s.H = np.where(up & (Dq < 8), ll, s.H); dn = (Sq <= 0) & (Dq < 40); s.H = np.where(dn, np.minimum(s.H, ll * (1 - e) + s.H * e), s.H); s.runs(k, P)
    def level(s, q):
        c = [int(round((v + s.half) / s.g)) for v in q.get('ref', [q['x'], q['z']])]; y = float(s.H[c[1], c[0]]) + q.get('up', 0); a = turn(q['looks']); u = np.abs((s.X - q['x']) * math.cos(a) - (s.Z - q['z']) * math.sin(a)) - q['w'] / 2; v = np.abs((s.X - q['x']) * math.sin(a) + (s.Z - q['z']) * math.cos(a)) - q['d'] / 2; m = np.maximum(u, v)
        e = smooth(0, q.get('blend', 8), m); s.H = y * (1 - e) + s.H * e; s.calm = np.minimum(s.calm, np.maximum(0, m))
    def texture(s):
        if not s.S.get('weathered'): return
        gy, gx = np.gradient(s.H0, s.g); st = smooth(.2, .55, np.hypot(gx, gy)); r1 = (1 - np.abs(2 * noise(s.X / 19 + 9, s.Z / 19 + 4) - 1)) ** 1.4; r2 = (1 - np.abs(2 * noise(s.X / 47 + 3, s.Z / 61 + 8) - 1)) ** 1.4; s.H = s.H + st * smooth(12, 34, s.calm) * (r1 * 7 + r2 * 12 - 8) * s.S['weathered']
    def lips(s):
        out = []; S_ = s.shells
        for q in S_:
            P = q['p']; n = len(P); q['r'] = []
            for i, (x, z) in enumerate(P):
                a, b = P[max(0, i - 1)], P[min(n - 1, i + 1)]; L = math.hypot(b[0] - a[0], b[1] - a[1]) or 1; nx, nz = (b[1] - a[1]) / L, -(b[0] - a[0]) / L; f = min(s.bil(x, z), s.bil(x - nx * 3, z - nz * 3), *( [q['foot'][i]] if q['foot'] else [])); lip = max(s.bil(x + nx * r, z + nz * r) for r in (14, 19, 24)); q['r'].append([round(x, 2), round(z, 2), round(f, 2), round(max(lip, f + .6), 2)])
        for i, q in enumerate(S_):   # a rim above a monument, and the runs beside it, meet at one height
            if q['tag']:
                for p in q['r']: p[3] = round(max(p[3], q['top'] + 2), 2)
                for o, j, e in ((S_[i - 1] if not q['first'] else None, -1, 0), (S_[i + 1] if not q['last'] else None, 0, -1)):
                    if o and not o['tag']:
                        for p in o['r']: p[3] = round(max(p[3], q['r'][e][3] - .6 * math.dist(p[:2], q['r'][e][:2])), 2)
        for a, b in zip(S_, S_[1:]):   # the two runs at a joint share one rim and one foot
            if a['k'] == b['k'] and not a['last']: t = max(a['r'][-1][3], b['r'][0][3]); a['r'][-1][3] = b['r'][0][3] = t
        for i, q in enumerate(S_):
            P = q['r']; pre = None if q['first'] else S_[i - 1]['r']; nxt = None if q['last'] else S_[i + 1]['r']
            if pre: P[0][:2] = pre[-1][:2]
            for p in P: e = [math.dist(p[:2], P[0][:2])] * bool(pre) + [math.dist(p[:2], P[-1][:2])] * bool(nxt) + [1e9]; p.append(round(min(.1 if q['tag'] else 1, min(e) / 22), 2))
            n = 0
            while n < len(P) - 1:
                e = len(P) - 1 if q['tag'] else min(len(P) - 1, n + 40); o = dict(p=P[n:e + 1])
                if s.S.get('gorge') and not q['tag']: o['n'] = 1
                if q['tag']: o.update(tag=q['tag'], top=q['top'])
                if n or pre: o['a'] = P[n - 1][:2] if n else pre[-2][:2]
                if e < len(P) - 1 or nxt: o['z'] = P[e + 1][:2] if e < len(P) - 1 else nxt[1][:2]
                out.append(o); n = e
        s.out = out
    def city(s):
        S = s.S; c = dict(id=s.k, name=S['name'], lat=s.la, lon=s.lo, years=[-7000, 2026], level='marks', kit=S.get('kit', 'tents'), climate='petra', half=s.half, ground=round(float(np.percentile(np.concatenate([s.H[0], s.H[-1], s.H[:, 0], s.H[:, -1]]), 12)), 1), rough=0, grid=s.g, trees=S.get('trees', 0), folk=8, floors=[1, 2], clear=S.get('clear', 1500), mountCol='#a8745c')
        for k in ('eras', 'streets', 'plazas', 'districts', 'spawns', 'walls'): c[k] = [clean(dict(o)) for o in S.get(k, [])]
        for o in c['streets']:
            if 'way' in o: o['pts'] = R2([p for p in s.way(o.pop('way')) if max(map(abs, p)) < s.half - 6])
        c.update(water=[], hills=[], treeRows=[], notes=[]); M = c['landmarks'] = [dict(model='petra_rock', x=q['p'][len(q['p']) // 2][0], z=q['p'][len(q['p']) // 2][1], rot=0, i=i, pad=False) for i, q in enumerate(s.out)]
        basis = {'sourced': 'the years come from the sources', 'inferred': 'the years are worked out from the sources', 'imagined': 'the years are imagined'}
        for l in s.L:
            if none(l['periods']): continue
            B = l['scene']; t = '' if none(l['description']) else l['description'][0]['text']; sure = ('Place: %s. ' % l['position']['precision'] if not none(l['position']) else 'Place: not found. ') + 'Imagined: ' + (' '.join(B['imagined']) or 'nothing.')
            st = [clean({'from': p['from'], 'to': p['to'], 'state': p['state'], 'info': (t + ' ' + p['text']).strip(), 'sure': sure + ' Time: ' + basis[p['basis']] + '.'}) for p in l['periods']]; first = next(p['from'] for p in l['periods'] if p['state'] != 'gone'); named = 0
            for w in B.get('walls', []): c['walls'].append(clean(dict(pts=w['pts'], h=w.get('h', 1), t=.8, kind='low', doc=l['id'], **{'from': l['periods'][0]['from'], 'to': None})))
            for q in s.expand(l, B['pieces']):
                q = dict(q); at = q.pop('_at', None); looks = q.pop('looks', None); up = q.pop('up', None); q.pop('tag', None); o = dict(model='petra_' + q.pop('model'), x=q.pop('x', 0), z=q.pop('z', 0), rot=turn(looks) if looks is not None else 0)
                if at: o.update(x=at[0], z=at[1], y=at[2], rot=at[3], pad=False); q.pop('wall', None)
                elif up is not None: o['y'] = round(s.bil(o['x'], o['z']) + up, 2)
                if at and up: o['up'] = up
                o.update(q); o['doc'] = l['id']; o['from'] = max(o.get('from', -99999), first); o['states'] = st
                if not named: named = 1; o.update(name=l['name'], info=st[-1]['info'], sure=sure)
                M.append(clean(o))
        c['horizon'] = [dict(az=a, width=w, h=h, seed=e, dist=max(3000, s.half * 2.4), haze=.4) for a, w, h, e in ((0, 90, 200, 3), (85, 80, 380, 8), (180, 90, 300, 13), (270, 90, 120, 19))]
        c['known'] = ['Places, distances and the ground are real: 1 metre here is 1 metre there', 'Heights of the ground come from the Copernicus height model, cliffs, paths and outlines from OpenStreetMap', 'Every landmark carries the id of its entry in petra/petra.json, where each number stands with its source and the exact sentence']
        c['guess'] = [l['name'] + ': ' + ' '.join(l['scene']['imagined']) for l in s.L if l['scene']['imagined']] + S['imagined']
        use = {'osm', 'dem'} | {q.get('source') for l in s.L for f in l.values() for q in (f if isinstance(f, list) else [f]) if isinstance(q, dict)} - {None}; c['sources'] = [[v['title'], v['url']] for k, v in D['sources'].items() if k in use]
        c['land'] = dict(n=s.n, g=s.g, half=s.half, cut=s.cut, shells=s.out, h=base64.b64encode(np.clip(np.round(s.H * 50), -32768, 32767).astype('<i2').tobytes()).decode())
        f = os.path.join(ROOT, 'site', 'cities', s.k + '.json'); json.dump(c, open(f, 'w'), ensure_ascii=False, separators=(',', ':')); print(s.k, 'grid', s.n, 'heights %.0f to %.0f' % (s.H.min(), s.H.max()), 'cliff runs', len(s.out), 'landmark pieces', len(M) - len(s.out), os.path.getsize(f) // 1024, 'KB')
        if os.environ.get('MAP'):
            from PIL import Image
            gy, gx = np.gradient(s.H, s.g); im = np.clip(150 + (gx + gy) * 60, 10, 245); Image.fromarray(im.astype('uint8')).resize((1100, 1100)).save(os.path.join(os.environ['MAP'], s.k + '.png'))
    def expand(s, l, pieces):
        for q in pieces:
            if q['model'] == 'outline':   # a building with its mapped outline
                r = Polygon(s.way(q['way'])).minimum_rotated_rectangle; yield dict(q, model='block', x=round(r.centroid.x, 1), z=round(r.centroid.y, 1), **s.box(r), way=None, front=None)
            elif q['model'] == 'mapped_town':
                S = q['grow']; B = []
                for o in s.items:
                    if o['type'] != 'building' or (o['ref'] or '').split('@')[0] in q['skip']: continue
                    g = wkt.loads(o['wkt']); g = Polygon([s.xz(*p[:2]) for p in (g if g.geom_type == 'Polygon' else max(g.geoms, key=lambda a: a.area)).exterior.coords])
                    if g.area < 20 or max(abs(g.centroid.x), abs(g.centroid.y)) > s.half - 25: continue
                    B.append((g, o))
                rnd = random.Random(7); c0 = q['centre']; B.sort(key=lambda b: math.dist((b[0].centroid.x, b[0].centroid.y), c0) * (.6 + .8 * rnd.random())); n = len(B); cells = {}
                pop = lambda y: np.interp(y, [a for a, _ in S], [b for _, b in S])
                yrs = np.arange(S[0][0], S[-1][0] + 1); part = np.array([pop(y) for y in yrs]) / S[-1][1]
                for i, (g, o) in enumerate(B):
                    y = int(yrs[min(len(yrs) - 1, int(np.searchsorted(part, (i + 1) / n)))]); r = g.minimum_rotated_rectangle; b = s.box(r); fl = 1 + int(rnd.random() * (2.2 + min(2.4, g.area / 260))); hd = q.get('hold'); y = max(y, hd[3]) if hd and math.dist((r.centroid.x, r.centroid.y), hd[:2]) < hd[2] else y; x, z = r.centroid.x, r.centroid.y
                    ys = [s.bil(x + u * b['w'] / 2 * math.cos(turn(b['looks'])) + v * b['d'] / 2 * math.sin(turn(b['looks'])), z - u * b['w'] / 2 * math.sin(turn(b['looks'])) + v * b['d'] / 2 * math.cos(turn(b['looks']))) for u in (-1, 0, 1) for v in (-1, 0, 1)]
                    cells.setdefault((int((x + s.half) // 300), int((z + s.half) // 300)), []).append([round(x, 1), round(z, 1), round(b['w'], 1), round(b['d'], 1), round(turn(b['looks']), 3), round(min(ys), 1), round(max(ys), 1), fl, y])
                for (i, j), L in sorted(cells.items(), key=lambda c: -len(c[1])): yield dict(model='town', x=round(sum(b[0] for b in L) / len(L), 1), z=round(sum(b[1] for b in L) / len(L), 1), pad=False, b=L)
            elif q['model'] == 'mapped_roads':
                for cls, w in q['w'].items():
                    P = [[p for p in ([s.xz(*p[:2]) for p in wkt.loads(o['wkt']).coords]) if max(map(abs, p)) < s.half - 8] for o in s.items if o['type'] == 'segment' and o['cls'] == cls and wkt.loads(o['wkt']).geom_type == 'LineString']
                    P = [R2(LineString(p).simplify(1.2).coords) for p in P if len(p) > 1]
                    for i in range(0, len(P), 40): yield dict(model='roads', x=P[i][0][0], z=P[i][0][1], pad=False, w=w, lines=P[i:i + 40], **{'from': q['from']})
            elif q['model'] == 'trail':
                p = LineString(s.way(q['way'])); a, b = q.get('part', [0, p.length]); off = p.length - s.path.length if 'part' in q else 0; P = [p.interpolate(min(p.length, v + off)) for v in np.arange(a, b + .1, 4)]; P = [(v.x, v.y) for v in P if max(abs(v.x), abs(v.y)) < s.half - 10]
                yield dict(model='trail', x=round(P[len(P) // 2][0], 1), z=round(P[len(P) // 2][1], 1), pad=False, pts=R2(P), col='#c79a76')
            elif 'wall_as' in q: yield dict({k: v for k, v in q.items() if k != 'wall_as'}, _at=s.at[q['wall_as']])
            else: yield q
    def box(s, r):
        P = list(r.exterior.coords)[:4]; a, b = math.dist(P[0], P[1]), math.dist(P[1], P[2]); u = (P[1][0] - P[0][0], P[1][1] - P[0][1]) if a >= b else (P[2][0] - P[1][0], P[2][1] - P[1][1]); w, d_ = max(a, b), min(a, b); rot = math.atan2(-u[1], u[0]); return dict(w=round(w, 2), d=round(d_, 2), looks=round(math.degrees(math.pi - rot) % 360, 1))
if __name__ == '__main__':
    for k in sys.argv[1:] or [k for k in D['scenes'] if k != 'note']: Scene(k)
