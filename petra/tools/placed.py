#!/usr/bin/env python3
"""Writes into petra/petra.json where the 3D really puts each landmark ("placed"), read back from the built scenes.
Run it after build.py and outer.py, then build.py once more so that the page shows it."""
import json, math, os, base64, struct
P = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); F = os.path.join(P, 'petra.json'); D = json.load(open(F)); at = {}
for k in ['petra'] + [k for k in D['scenes'] if k != 'note']:
    c = json.load(open(os.path.join(P, '..', 'site', 'cities', k + '.json'))); G = c['land']; H = struct.unpack('<%dh' % G['n'] ** 2, base64.b64decode(G['h'])); base = 860 if k == 'petra' else D['scenes'][k]['base']
    ground = lambda x, z: H[min(G['n'] - 1, max(0, round((z + G['half']) / G['g']))) * G['n'] + min(G['n'] - 1, max(0, round((x + G['half']) / G['g'])))] / 50
    for m in c['landmarks']:
        if m.get('doc') and m.get('name') and m['doc'] not in at: at[m['doc']] = dict(scene=c['name'], x=round(m['x'], 1), z=round(m['z'], 1), looks_degrees=round(math.degrees(math.pi - m['rot']) % 360) if m['model'] not in ('petra_trail', 'petra_siq', 'petra_town', 'petra_roads') else None, ground_m_above_sea=round(base + m.get('y', ground(m['x'], m['z']))))
for l in D['landmarks']:
    l.pop('placed', None); a = at.get(l['id']); f = next((q['front'] for q in l['scene'].get('pieces', []) if isinstance(q.get('front'), str)), None)   # stands on the cliff of another entry
    if a:
        if a['looks_degrees'] is None: a.pop('looks_degrees')
        else: a['facing'] = 'measured' if l.get('facing') or f and any(o['id'] == f and o.get('facing') for o in D['landmarks']) else 'imagined'
        l['placed'] = a
json.dump(D, open(F, 'w'), indent=1, ensure_ascii=False); print(len(at), 'of', len(D['landmarks']), 'landmarks have a place in a scene')
