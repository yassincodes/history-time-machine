#!/usr/bin/env python3
"""Packs the text for the page that follows it: follow.py <folder>  (the page itself is follow/index.html)"""
import json, os, shutil, sys, csv
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); A = os.path.join(R, 'site/atlas'); O = sys.argv[1]; N = 12
J = lambda f: json.load(open(f, encoding='utf8'))
def put(f, o): os.makedirs(os.path.dirname(os.path.join(O, f)), exist_ok=True); open(os.path.join(O, f), 'w', encoding='utf8').write(json.dumps(o, ensure_ascii=False, separators=(',', ':')))
shutil.copy(os.path.join(R, 'follow/index.html'), os.path.join(O, 'index.html')) if os.path.isdir(O) or not os.makedirs(O) else 0
W = J(os.path.join(R, 'site/data/world.json')); put('data/land.json', [p for p in W['land'] if len(p) > 16])
AR = [l.split('\t') for l in open(os.path.join(R, 'site/data/hist.txt'), encoding='utf8').read().split('\n')[1:] if l]
def arabic(r):  # the Arabic name of the same place in the site's own list
    q = [a for a in AR if abs(int(a[0]) / 100 - float(r['lat'])) < .02 and abs(int(a[1]) / 100 - float(r['lon'])) < .02 and a[4] == r['name']]
    return q[0][3] if q and any('\u0600' <= x <= '\u06ff' for x in q[0][3]) else None
ix = J(A + '/index.json'); read = {c['id'] for c in ix['cities']}; D = A + '/draft'; dr = {f[:-5] for f in os.listdir(D) if f not in ('index.json', 'states.json')} if os.path.isdir(D) else set()
C = []; chunk = [{} for _ in range(N)]; whole = [{} for _ in range(N)]; T = dict(events=0, people=0, buildings=0, population=0); parts = {}
for r in csv.DictReader(open(os.path.join(R, 'atlas/roster.tsv'), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE):
    i = r['id']; d = J(f'{D}/{i}.json') if i in dr else None; ys = set(); k = len(C) % N
    if d:
        ys |= {e['year'] for e in d['events'] or []}
        for q in T: T[q] += len(d[q] or [])
    if i in read:
        o = J(f'{A}/{i}.json'); whole[k][i] = o; ys |= {e['year'] for x in o['eras'] for e in x.get('events', [])} | {p['years'][0] for p in o['places']}
        ys |= {p['years'][0] for x in o['eras'] for p in x['leaders'] or [] if p.get('years')}
    if d: chunk[k][i] = {q: v for q, v in d.items() if q not in ('id', 'region', 'license', 'made_by')}
    C.append([i, r['name'], float(r['lat']), float(r['lon']), r['region'], 2 if i in read else 1 if d else 0, k, sorted(ys), arabic(r)])
for k in range(N): put(f'data/pulled/{k}.json', chunk[k]); put(f'data/read/{k}.json', whole[k])
if dr: Z = J(D + '/states.json')['states']; put('data/states.json', [{'n': z['state'], 'u': z['from'], 'r': z['rulers']} for z in Z]); T['rulers'] = len({(x[0], x[2]) for z in Z for x in z['rulers']})
put('data/power.json', J(A + '/power.json'))
put('data/cities.json', {'cities': C, 'totals': T, 'read': {'places': sum(c['places'] for c in ix['cities']), 'people': sum(c['people'] for c in ix['cities']), 'eras': sum(c['eras'] for c in ix['cities'])}, 'date': sys.argv[2] if len(sys.argv) > 2 else None})
print(len(C), 'cities', len(read), 'read', len(dr), 'pulled', T, sum(os.path.getsize(os.path.join(a, f)) for a, _, F in os.walk(O) for f in F) // 1024, 'KB', sum(len(F) for _, _, F in os.walk(O)), 'files')
