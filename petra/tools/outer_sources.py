#!/usr/bin/env python3
"""Cuts the raw downloads for the scenes outside Petra (Little Petra, Aaron's mountain, Wadi Musa) into petra/sources.
usage: outer_sources.py <Copernicus tile N30 E035 .tif> <overture.json> [<overture.json> ...]
Writes dem-copernicus-30m-outer.tif and outer-extract.json. Needed again only when a scene is added or moved."""
import json, os, sys, rasterio
from rasterio.windows import from_bounds
from shapely import wkt
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sources')
D = json.load(open(os.path.join(SRC, '..', 'petra.json')))
with rasterio.open(sys.argv[1]) as d:
    w = from_bounds(35.385, 30.29, 35.535, 30.395, d.transform).round_offsets().round_lengths(); a = d.read(1, window=w)
    p = dict(driver='GTiff', dtype='float32', count=1, height=a.shape[0], width=a.shape[1], crs=d.crs, transform=d.window_transform(w), compress='deflate', predictor=3)
    with rasterio.open(os.path.join(SRC, 'dem-copernicus-30m-outer.tif'), 'w', **p) as o: o.write(a, 1)
seen, out = set(), []
for f in sys.argv[2:]:
    for q in json.load(open(f)):
        if q['type'] == 'place' or q['id'] in seen: continue
        g = wkt.loads(q['geometry']); c = g.centroid
        for k, s in D['scenes'].items():
            r = s['half'] / 96086; o = s['origin']
            if abs(c.x - o['lon']) < r and abs(c.y - o['lat']) < r * .87:
                seen.add(q['id']); n = q.get('names') or {}; e = q['sources'][0]
                out.append(dict(scene=k, ref=e.get('record_id') or e['dataset'], type=q['type'], cls=q.get('class'), name=n.get('primary') if n else None, h=q.get('height'), wkt=wkt.dumps(g, rounding_precision=6))); break
json.dump(dict(note='Extract of Overture Maps release 2026-12-16.0: OpenStreetMap data (c) OpenStreetMap contributors, ODbL, and building outlines of the open sets named in ref, ODbL', items=out), open(os.path.join(SRC, 'outer-extract.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
from collections import Counter; print(Counter((o['scene'], o['type']) for o in out)); print(Counter(o['ref'] for o in out if '@' not in (o['ref'] or '')).most_common(8))
