#!/usr/bin/env python3
"""Real ground of Petra for the 3D scene. Reads petra/petra.json (scene.cliff, scene.levels) and petra/sources, writes petra/land.json. Run petra/tools/build.py after it.
Heights: Copernicus DEM 30 m. Cliff lines, paths, stream beds: OpenStreetMap. Nothing is shortened: 1 unit = 1 metre.
x = east, z = south, metres from the scene origin (lat 30.3280, lon 35.4478). y = metres above 860 m above sea level."""
import json, math, base64, os
import numpy as np, rasterio
from shapely import wkt
from shapely.geometry import LineString, Point
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.join(HERE, '..', '..'); SRC = os.path.join(HERE, '..', 'sources')
LAT, LON = 30.3280, 35.4478; KX = math.cos(math.radians(LAT)) * 111320; KY = 110860; HALF, G, BASE = 1850, 7.4, 860
xz = lambda lo, la: ((lo - LON) * KX, -(la - LAT) * KY)
d = rasterio.open(os.path.join(SRC, 'dem-copernicus-30m.tif')); A = d.read(1).astype(float); T = d.transform
def cub(f): return np.stack([((-.5*f+1)*f-.5)*f, (1.5*f-2.5)*f*f+1, ((-1.5*f+2)*f+.5)*f, (.5*f-.5)*f*f], -1)
def dem(x, z):
    x = np.asarray(x, float); z = np.asarray(z, float)
    c = (x / KX + LON - T.c) / T.a - .5; r = (-z / KY + LAT - T.f) / T.e - .5; i = np.floor(c).astype(int); j = np.floor(r).astype(int); wx = cub(c - i); wy = cub(r - j); h = 0
    for a in range(4):
        for b in range(4): h = h + wy[..., a] * wx[..., b] * A[np.clip(j + a - 1, 0, A.shape[0] - 1), np.clip(i + b - 1, 0, A.shape[1] - 1)]
    return h - BASE
def h2(x, y):
    n = (x * 374761393 + y * 668265263) & 0xffffffff; n = ((n ^ (n >> 13)) * 1274126177) & 0xffffffff; return ((n ^ (n >> 16)) & 0xffffffff) / 4294967296
def noise(x, y):
    xi = np.floor(x).astype(np.int64); yi = np.floor(y).astype(np.int64); u = x - xi; v = y - yi; u = u*u*(3-2*u); v = v*v*(3-2*v)
    return (h2(xi, yi)*(1-u)+h2(xi+1, yi)*u)*(1-v)+(h2(xi, yi+1)*(1-u)+h2(xi+1, yi+1)*u)*v
smooth = lambda a, b, v: (lambda t: t*t*(3-2*t))(np.clip((v - a) / (b - a), 0, 1))
O = json.load(open(os.path.join(SRC, 'osm-extract.json')))['items']
def way(k):
    o = next(o for o in O if o['osm'].split('@')[0] == k); g = wkt.loads(o['wkt']); return [xz(*p[:2]) for p in (g.exterior.coords if g.geom_type == 'Polygon' else g.coords)]
seg = [(o, [xz(*p[:2]) for p in wkt.loads(o['wkt']).coords]) for o in O if o['type'] == 'segment' and wkt.loads(o['wkt']).geom_type == 'LineString']
pick = lambda n, a: next(c for o, c in seg if len(c) == n and math.hypot(c[0][0] - a[0], c[0][1] - a[1]) < 3)
# the way of a visitor: Bab as-Siq, Siq, Treasury, Outer Siq, theatre, street, Qasr al-Bint
S1 = pick(202, (1860, 615)); S2 = pick(29, (91, 442)); S3 = pick(36, (-23, 117)); MAIN = LineString(S1 + S2[1:] + S3[1:])
# floor along it. Outside the gorge: lowest ground around the path. Inside, the 30 m model cannot see the floor: an even fall between both ends.
IN, KH, OUT = 690., 1888., 2240.
def low(p, R=(0, 10, 18)): return min(float(dem(p.x + math.sin(q) * r, p.y + math.cos(q) * r)) for r in R for q in np.arange(0, 6.28, .8))
ss = np.arange(0, MAIN.length + 10, 10); fl = []
for s in ss: fl.append(None if IN < s < OUT else low(MAIN.interpolate(s)))
yi, yo = min(f for s, f in zip(ss, fl) if s <= IN and f), next(f for s, f in zip(ss, fl) if s >= OUT)
fl = [yi + (yo - yi) * (s - IN) / (OUT - IN) if f is None else f for s, f in zip(ss, fl)]
for i in range(1, len(fl)): fl[i] = min(fl[i], fl[i - 1] - .01)
k = np.ones(7) / 7; fs = np.convolve(np.pad(fl, 3, 'edge'), k, 'valid'); floor_at = lambda s: np.interp(s, ss, fs)
# ---- grid
n = int(round(2 * HALF / G)) + 1; ax = np.arange(n) * G - HALF; X, Z = np.meshgrid(ax, ax); H = dem(X, Z)
def seg_field(pts, R):
    """signed distance (+ = left of the line) and position along the line, for grid points nearer than R"""
    D = np.full(X.shape, 1e9); Sg = np.zeros(X.shape); Al = np.zeros(X.shape); s0 = 0
    for (ax0, az0), (bx, bz) in zip(pts, pts[1:]):
        L = math.hypot(bx - ax0, bz - az0)
        if L < .01: continue
        i0, i1 = [int(np.clip((v + HALF) / G, 0, n)) for v in (min(ax0, bx) - R, max(ax0, bx) + R + G)]; j0, j1 = [int(np.clip((v + HALF) / G, 0, n)) for v in (min(az0, bz) - R, max(az0, bz) + R + G)]
        if i0 < i1 and j0 < j1:
            x = X[j0:j1, i0:i1]; z = Z[j0:j1, i0:i1]; dx, dz = (bx - ax0) / L, (bz - az0) / L; t = np.clip((x - ax0) * dx + (z - az0) * dz, 0, L); u = x - ax0 - dx * t; v = z - az0 - dz * t; q = np.hypot(u, v); m = q < D[j0:j1, i0:i1]
            D[j0:j1, i0:i1][m] = q[m]; Sg[j0:j1, i0:i1][m] = np.sign((x - ax0) * dz - (z - az0) * dx)[m]; Al[j0:j1, i0:i1][m] = (s0 + t)[m]
        s0 += L
    return D, Sg, Al
# ---- cliffs. OSM draws a cliff with the high ground on the left
def res(pts, st):
    l = LineString(pts); m = max(1, round(l.length / st)); return [(p.x, p.y) for p in (l.interpolate(i / m, normalized=True) for i in range(m + 1))]
norm = lambda P, i: (lambda a, b: (lambda L: ((b[1] - a[1]) / L, -(b[0] - a[0]) / L))(math.hypot(b[0] - a[0], b[1] - a[1]) or 1))(P[max(0, i - 1)], P[min(len(P) - 1, i + 1)])  # points to the left
CL = {}
S_, N_ = LineString(way('w216224569')), LineString(way('w629034791'))
CL['south'] = S_   # south side of the gorge, Treasury side, theatre hill
CL['khubtha'] = N_ # north side of the gorge, Khubtha with the royal tombs
for k_, w_ in dict(habis_w='w216067030', habis_e='w783554725', habis_s='w216225671', north='w216225670', biy1='w1146902843', biy2='w1146902849', biy3='w1146902851', biy4='w1146902845', biy5='w1146902844', biy6='w1146902846', biy7='w1146902847', biy8='w1146902848', kh_e1='w488839858', kh_e2='w488821493', bab='w488839863', deir1='w216067033', deir2='w714020394', urn1='w488821497', urn2='w488821495').items(): CL[k_] = LineString(way(k_ and w_))

# ---- monuments cut into a cliff: their straight fronts replace the cliff line (positions and sizes come from the document)
DOC = json.load(open(os.path.join(HERE, '..', 'petra.json')))
FR = [dict(l['scene']['cliff'], id=l['id']) for l in DOC['landmarks'] if (l.get('scene') or {}).get('cliff') and not l['scene'].get('in')]   # tomb fronts set into a cliff line
LEV = [q for l in DOC['landmarks'] if not (l.get('scene') or {}).get('in') for q in (l.get('scene') or {}).get('levels', [])]   # ground made flat under a building: {x,z,w,d,looks,ref:[x,z],up}
def project(pts, x, z):
    l = LineString(pts); return l.project(Point(x, z))
def cut(pts, L0, L1):
    l = LineString(pts); a, b = l.interpolate(L0), l.interpolate(L1); q = []; s = 0; pre = []; post = []
    for i, p in enumerate(pts):
        if i: s += math.dist(pts[i - 1], p)
        (pre if s < L0 - .5 else post if s > L1 + .5 else q).append(p)
    return pre, (a.x, a.y), (b.x, b.y), post
# the two walls of the gorge: the path itself, set apart by the real width (3 m at the narrowest; widths between are inferred)
def gorge(side):
    o = []
    for i, s in enumerate(np.arange(IN + 12, KH - 14, 5)):
        p = MAIN.interpolate(s); a = MAIN.interpolate(s - 3); b = MAIN.interpolate(s + 3); L = math.hypot(b.x - a.x, b.y - a.y); t = (s - IN) / (KH - IN)
        w = 1.7 + 2.6 * float(noise(s * .021 + 3, 1.7)) ** 1.5 + float(smooth(.965, 1, t)) * .6 + (2.2 if abs(t - .63) < .03 else 0) + float(smooth(.03, 0, t)) * 3
        o.append((p.x + side * (b.y - a.y) / L * w, p.y - side * (b.x - a.x) / L * w))
    return o
Lf, Rt = gorge(1), gorge(-1)  # walking west: left = south wall, right = north wall
s_all, n_all = list(S_.coords), list(N_.coords)
near = lambda pts, q: min(range(len(pts)), key=lambda i: math.dist(pts[i], q))
S2_ = res(s_all, 6); N2_ = res(n_all, 6)
if True:
    # which side is which: the south line runs from the entrance to the Treasury and on
    a, b = near(S2_, Lf[0]), near(S2_, Lf[-1]); south = Lf + S2_[max(a, b) + 1:]; 
    a, b = near(N2_, Rt[-1]), near(N2_, Rt[0]); nl = N2_[:min(a, b)] + Rt[::-1]
    south_in = S2_[:near(S2_, Lf[0])]; north_in = N2_[near(N2_, Rt[0]) + 1:]
lines = dict(south=south_in + south, khubtha=nl + north_in)
for k in ('habis_w', 'habis_e', 'habis_s', 'north', 'biy3', 'biy4', 'biy5', 'biy6', 'urn1', 'urn2'): lines[k] = res(CL[k].coords, 8)
for f in FR:
    if f.get('line') not in ('own', None): continue
    a = math.radians(f['face']); t = (math.cos(a), math.sin(a)); w = f['w'] / 2 + f.get('wing', 14); lines['own_' + f['id']] = res([(f['x'] - t[0] * w, f['z'] - t[1] * w), (f['x'] + t[0] * w, f['z'] + t[1] * w)] if f.get('flip') else [(f['x'] + t[0] * w, f['z'] + t[1] * w), (f['x'] - t[0] * w, f['z'] - t[1] * w)], 5)
SH = 11.
MD, _, MA = seg_field(list(MAIN.coords), 190); FY = floor_at(MA)
gor = (MA > IN - 20) & (MA < KH - 10)
valley = np.where(MD < 190, FY + .22 * np.maximum(0, MD - 14), 1e9)
H0 = H.copy()
# low ground of the Outer Siq and the theatre valley, which the 30 m model blurs
low_ok = (MA > KH - 20) & (MA < 2760) & (MD < 190)
DW = np.full(X.shape, 1e9); LW = np.zeros(X.shape, bool)
for k in ('south', 'khubtha'):
    D, sg, al = seg_field(lines[k], 230); m = D < DW; DW[m] = D[m]; LW[m] = sg[m] > 0
low_ok &= ~(LW & (DW > 40))
Hlow = np.where(low_ok, np.minimum(H, valley), H)
open_ = np.zeros(X.shape, bool); D2 = np.full(X.shape, 1e9); left2 = np.zeros(X.shape, bool)
hi_ = H.copy()
for k, P in lines.items():
    D, sg, al = seg_field(P, 60); m = D < D2; l = LineString(P); D2[m] = D[m]; left2[m] = (sg[m] > 0)
    ss_ = np.arange(0, l.length + 12, 12); pts = [l.interpolate(min(s, l.length)) for s in ss_]; nn = []
    for i, s in enumerate(ss_):
        a = l.interpolate(max(0, s - 9)); b = l.interpolate(min(l.length, s + 9)); q = math.hypot(b.x - a.x, b.y - a.y) or 1; nn.append(((b.y - a.y) / q, -(b.x - a.x) / q))
    hi = np.array([max(float(dem(p.x + n_[0] * r, p.y + n_[1] * r)) for r in (18, 34)) for p, n_ in zip(pts, nn)]); lo = np.array([min(float(dem(p.x - n_[0] * r, p.y - n_[1] * r)) for r in (0, 16, 30)) for p, n_ in zip(pts, nn)])
    hi = np.convolve(np.pad(hi, 2, 'edge'), np.ones(5) / 5, 'valid'); lo = np.convolve(np.pad(lo, 2, 'edge'), np.ones(5) / 5, 'valid')
    hh = np.interp(al, ss_, hi); ll = np.interp(al, ss_, lo); e = smooth(8, 56, D)
    up = m & (sg > 0) & (D < 60); dn = m & (sg <= 0) & (D < 60)
    hi_[up] = (np.maximum(hh, H0) * (1 - e) + H0 * e)[up]
    Hlow[dn] = np.minimum(Hlow, ll * (1 - e) + H0 * e)[dn]; Hlow[up] = np.minimum(Hlow, ll)[up]
rock = left2 & (D2 < 60)
H = np.where(rock & (D2 >= SH), hi_, np.where(rock, np.where(low_ok, np.minimum(Hlow, FY + 4), Hlow), Hlow))
H = np.where(gor & (MD < SH + 5), FY, H)
# fronts: level ground before them, rock kept back behind them
for f in FR:
    if f.get('line') == 'free': continue
    P = lines.get(f['line']) if f.get('line') not in ('own', None) else lines['own_' + f['id']]
    l = LineString(P); c = l.project(Point(f['x'], f['z'])); a = l.interpolate(max(0, c - f['w'] / 2)); b = l.interpolate(min(l.length, c + f['w'] / 2)); q = math.dist((a.x, a.y), (b.x, b.y)); t = ((b.x - a.x) / q, (b.y - a.y) / q); n_ = (t[1], -t[0]); cx, cz = (a.x + b.x) / 2, (a.y + b.y) / 2
    f.update(cx=cx, cz=cz, tx=t[0], tz=t[1], L0=c - f['w'] / 2, L1=c + f['w'] / 2)
    u = (X - cx) * t[0] + (Z - cz) * t[1]; v = -((X - cx) * n_[0] + (Z - cz) * n_[1])  # v > 0 in front
    s = MAIN.project(Point(cx, cz)); dm = MAIN.distance(Point(cx, cz))
    y = f['y'] if f.get('y') is not None else float(floor_at(s)) + min(8, .12 * dm) if KH - 30 < s < 2700 and dm < 110 else float(np.median([dem(cx - n_[0] * r, cz - n_[1] * r) for r in (10, 18, 26)]))
    f['Y'] = y; w_ = f['w'] / 2; fd = f.get('court', 14)
    front = (np.abs(u) < w_ + 6) & (v > -SH) & (v < fd); near_ = np.clip(np.maximum(np.abs(u) - w_ - 6, np.maximum(v - fd, -SH - v)) / 16, 0, 1)
    zone = (v > -SH) & (near_ < 1) & ~(rock & (D2 >= SH) & (v <= 0)); H = np.where(zone, y * (1 - near_) + H * near_, H)
    if f.get('back'): H = np.where((np.abs(u) < w_ - 1) & (v <= 0) & (v > -f['back']), y - 1, H)   # rooms cut deep into the rock
for q in LEV:
    fx, fz = [int(round((v + HALF) / G)) for v in q['ref']]; y = float(H[fz, fx]) + q['up']; a = math.pi - math.radians(q['looks']); u = np.abs((X - q['x']) * math.cos(a) - (Z - q['z']) * math.sin(a)) - q['w'] / 2; v = np.abs((X - q['x']) * math.sin(a) + (Z - q['z']) * math.cos(a)) - q['d'] / 2
    e = smooth(0, q.get('blend', 8), np.maximum(u, v)); H = y * (1 - e) + H * e
# the weathered sandstone: domes and ribs the 30 m model cannot show (inferred texture, never on the valley floor)
gy, gx = np.gradient(H0, G); steep = smooth(.22, .6, np.hypot(gx, gy)); r1 = (1 - np.abs(2 * noise(X / 19 + 9, Z / 19 + 4) - 1)) ** 1.4; r2 = (1 - np.abs(2 * noise(X / 47 + 3, Z / 61 + 8) - 1)) ** 1.4
far = smooth(10, 30, np.where(low_ok | gor, np.where(rock, D2, 0), MD)) * smooth(16, 34, np.where(D2 < 60, D2, 60)); H = H + steep * far * (r1 * 9 + r2 * 17 - 11)
def ground(x, z): return float(H[int(np.clip(round((z + HALF) / G), 0, n - 1)), int(np.clip(round((x + HALF) / G), 0, n - 1))])
def bil(x, z):
    fx = min(max((x + HALF) / G, 0), n - 1.001); fz = min(max((z + HALF) / G, 0), n - 1.001); i, j = int(fx), int(fz); u, v = fx - i, fz - j; a, b, c, e = H[j, i], H[j, i + 1], H[j + 1, i], H[j + 1, i + 1]
    return a + (b - a) * u + (c - a) * v if u + v < 1 else e + (c - e) * (1 - u) + (b - e) * (1 - v)
# ---- cliff faces for the scene: [x, z, foot, lip] every few metres, cut in runs; a run with a tag is the rock above that monument
shells = []
for k, P in lines.items():
    cuts = sorted([f for f in FR if (f.get('line') == k or 'own_' + f['id'] == k)], key=lambda f: f['L0']); l = LineString(P); s = 0; runs = []
    for f in cuts:
        if f['L0'] - s > 1: runs.append((s, f['L0'], None))
        runs.append((f['L0'], f['L1'], f)); s = f['L1']
    if l.length - s > 1: runs.append((s, l.length, None))
    for a, b, f in runs:
        st = 5 if k in ('south', 'khubtha') else 8; m_ = max(1, round((b - a) / st)); q = []
        for i in range(m_ + 1):
            p = l.interpolate(a + (b - a) * i / m_)
            if f: p = Point(f['cx'] + f['tx'] * f['w'] * (i / m_ - .5), f['cz'] + f['tz'] * f['w'] * (i / m_ - .5))
            A_ = l.interpolate(max(0, a + (b - a) * i / m_ - 8)); B_ = l.interpolate(min(l.length, a + (b - a) * i / m_ + 8)); L = math.hypot(B_.x - A_.x, B_.y - A_.y) or 1; N__ = (f['tz'], -f['tx']) if f else ((B_.y - A_.y) / L, -(B_.x - A_.x) / L)
            foot = min(bil(p.x, p.y), bil(p.x - N__[0] * 3, p.y - N__[1] * 3)); lip = max(bil(p.x + N__[0] * r, p.y + N__[1] * r) for r in (16, 21, 26))
            q.append([round(p.x, 2), round(p.y, 2), round(foot, 2), round(max(lip, foot + 3), 2)])
        shells.append(dict(k=k, tag=f['id'] if f else None, top=round(f['Y'] + f['h'], 2) if f else None, p=q))
fronts = {f['id']: [round(f['cx'], 2), round(f['cz'], 2), round(f['Y'], 2), round(math.atan2(-f['tz'], f['tx']) + 0, 4)] for f in FR if 'Y' in f}
siq = []
for s in np.arange(IN + 12, KH - 14, 5): p = MAIN.interpolate(s); siq.append([round(p.x, 2), round(p.y, 2)])
b64 = base64.b64encode(np.clip(np.round(H * 50), -32768, 32767).astype('<i2').tobytes()).decode()
js = json.dumps(dict(about='Made by petra/tools/terrain.py. Do not edit by hand. Heights: Copernicus DEM (c) ESA/DLR/Airbus. Lines: (c) OpenStreetMap contributors, ODbL.', n=n, g=G, half=HALF, base=BASE, fronts=fronts, siq=dict(path=siq, s=[list(map(lambda v: round(v, 2), p)) for p in Lf], n=[list(map(lambda v: round(v, 2), p)) for p in Rt]), shells=shells, h=b64), separators=(',', ':'))
open(os.path.join(HERE, '..', 'land.json'), 'w').write(js); print('grid', n, 'file', len(js) // 1024, 'KB', 'shell runs', len(shells), 'points', sum(len(s['p']) for s in shells)); print(fronts)
if os.environ.get('MAP'):
    from PIL import Image
    gy, gx = np.gradient(H, G); im = np.clip(150 + (gx + gy) * 60, 10, 245); im = np.stack([im * (.75 + .25 * np.clip(H / 250, 0, 1)), im * .85, im * .75], -1).astype('uint8'); Image.fromarray(im).resize((1503, 1503)).save(os.environ['MAP'])
