#!/usr/bin/env python3
"""Adds Wikipedia's own list of historical cities to atlas/roster.tsv.   widen.py <folder of city pages> <folder of pages kept by id>   (--write to save)
atlas/wiki-list.tsv = the cities of Wikipedia's Vital Articles (level 5) with a founding date before 1900 or ten or more old dates in the text,
and the pages Wikidata calls an ancient city that exist in ten or more languages. Every place already on the list stays, with its id."""
import csv, os, re, sys, unicodedata, contextlib, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import draft as d; from bulk import name
R = d.R; P = os.path.join(R, 'atlas/roster.tsv'); F, C = sys.argv[1:3]
read = lambda p: list(csv.DictReader(open(p, encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE))
base = lambda n: re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', re.sub(r'\(.*?\)|,.*', '', n)).encode('ascii', 'ignore').decode().lower())
src = open(os.path.join(R, 'atlas/tools/roster.py'), encoding='utf8').read(); REG = eval('{' + re.search(r'REG = \{(.*?)\}\n', src, re.S)[1] + '}')
region = {c: r for r, s in REG.items() for c in s.split()}
towns = [l.split(',') for l in open(os.path.join(R, 'site/data/cities.csv'), encoding='utf8').read().split('\n')[1:] if l]; towns = [(float(t[2]), float(t[3]), t[5]) for t in towns if len(t) > 5]
near = lambda la, lo: min(towns, key=lambda t: (t[0] - la) ** 2 + ((t[1] - lo + 180) % 360 - 180) ** 2)[2]
km = lambda a, b: 111.2 * ((a[0] - b[0]) ** 2 + (((a[1] - b[1] + 180) % 360 - 180) * __import__('math').cos(a[0] / 57.3)) ** 2) ** .5
rows = [r for r in read(P) if not (r.get('from') or '').startswith('wiki')]; at = {}
for r in rows:
    r['from'] = 'data'; r['page'] = ''; p = os.path.join(C, r['id'] + '.txt'); at[r['id']] = (float(r['lat']), float(r['lon']))
    if os.path.exists(p): r['page'] = open(p, encoding='utf8').readline().strip().replace('_', ' ')
pages = {r['page']: r for r in rows if r['page']}; ids = {r['id'] for r in rows}; same = []; lost = []; new = []; both = 0
for w in sorted(read(os.path.join(R, 'atlas/wiki-list.tsv')), key=lambda w: ('vital' not in w['from'], w['page'])):
    t = w['page']
    if t in pages: both += 1; continue
    a = d.where(open(os.path.join(F, name(t)), encoding='utf8').read())
    if not a and w['lat']: a = [float(w['lat']), float(w['lon'])]   # from Wikidata, when the page itself has none
    if not a: lost.append(t); continue
    hit = next((r for r in rows + new if km(a, at[r['id']]) < (60 if base(r['name']) == base(t) else 3 if 'vital' not in w['from'] else 0)), None)
    if hit: same.append((t, hit['name'])); hit['page'] = hit['page'] or t; continue
    n = re.sub(r' \((?:ancient )?(?:city|town)\)$', '', t); k = re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', n.split(',')[0]).encode('ascii', 'ignore').decode().lower()).strip('-') or 'place'; cc = near(*a)
    if k in ids: k += '-' + cc.lower()
    while k in ids: k += '2'
    ids.add(k); at[k] = a; pages[t] = 1
    new.append({'id': k, 'name': n.split(',')[0], 'lat': f'{a[0]:.2f}', 'lon': f'{a[1]:.2f}', 'country': cc, 'region': region.get(cc, 'Europe'), 'first': w['founded'], 'last': '', 'size': '2', 'from': 'wiki', 'page': t})
print('kept', len(rows), '| already there', both, '| same place, other name', len(same), '| new', len(new), '| no position', len(lost), '| total', len(rows) + len(new))
print('SAME', [x for x in same if base(x[0]) != base(x[1])]); print('NO POSITION', lost)
__import__('random').seed(3); print('SAMPLE', [r['name'] + ' ' + r['country'] for r in __import__('random').sample(new, 70)])
if '--write' in sys.argv:
    H = 'id name lat lon country region first last size from page'.split()
    open(P, 'w', encoding='utf8').write('\n'.join(['\t'.join(H)] + ['\t'.join(r[h] or '' for h in H) for r in rows + new]) + '\n')
