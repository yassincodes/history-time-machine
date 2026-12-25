#!/usr/bin/env python3
"""Fills in what a script can do better than a writer, then writes the city file nicely: finish.py fez
- an era with "leaders": "auto" gets every ruler of the states that held the city then (Wikidata, already in the site).
  "did": {"Ruler name": ["what they did here", ["s2"]]} in the same era adds deeds to them
- "standing" is worked out from the years of the places
- a place with "page": "Wikipedia title" gets metres and bearing from the centre by the coordinates of the two pages"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import draft as d, source
def dump(o, ind=0, w=170):
    s = json.dumps(o, ensure_ascii=False)
    if len(s) + ind <= w or not isinstance(o, (dict, list)) or not o: return s
    p = ' ' * (ind + 1)
    if isinstance(o, dict): return '{\n' + ',\n'.join(p + json.dumps(k, ensure_ascii=False) + ': ' + dump(v, ind + 1, w) for k, v in o.items()) + '\n' + ' ' * ind + '}'
    return '[\n' + ',\n'.join(p + dump(v, ind + 1, w) for v in o) + '\n' + ' ' * ind + ']'
def finish(i):
    f = os.path.join(d.R, 'site/atlas', i + '.json'); o = json.load(open(f, encoding='utf8')); r = d.ROSTER[i]; S = o['sources']; note = []
    byurl = {s['url']: k for k, s in S.items()}
    def key(title, url):
        if url not in byurl: byurl[url] = 's%d' % (max([int(k[1:]) for k in S] + [0]) + 1); S[byurl[url]] = {'title': title, 'url': url}
        return byurl[url]
    ST = d.states(float(r['lat']), float(r['lon']), r['country'])
    for e in o['eras']:
        did = e.pop('did', {}); a, b = e['years']
        if e['leaders'] == 'auto':
            L = {}
            for s in ST:
                x, y = max(a, s['years'][0]), min(b, s['years'][1])
                if x > y: continue
                for n, t, p, q in s['rulers'] or []:
                    p, q = max(p, s['years'][0]) if p < s['years'][0] - 60 else p, q
                    if p <= y and q >= x and p <= q and p and q and (n, p) not in L: L[(n, p)] = {'name': n, 'title': t or 'ruler', 'years': [p, min(q, 1900)], 'did': None, 'src': [key('Rulers: ' + s['state'], s['from'])]}
            e['leaders'] = sorted(L.values(), key=lambda p: p['years']) or None
        for n, (w, c) in did.items():
            h = [p for p in e['leaders'] or [] if source.fold(p['name']) == source.fold(n)] or [p for p in e['leaders'] or [] if source.fold(n) in source.fold(p['name'])]
            if len(h) >= 1: h[0]['did'] = w; h[0]['src'] = list(dict.fromkeys(h[0]['src'] + c))
            else: note.append(f'era {a} to {b}: no ruler called {n}; there are: ' + ', '.join(p['name'] for p in e['leaders'] or []))
        e['standing'] = [p['id'] for p in o['places'] if p['years'][0] <= b and p['years'][1] >= a]
    c = source.raw(o['sources'].get('s1', {}).get('title', '').replace(' (Wikipedia)', '')); c = c and d.where(c); c = c if c and all(abs(c[k] - float(r[q])) < .3 for k, q in ((0, 'lat'), (1, 'lon'))) else [float(r['lat']), float(r['lon'])]; o['at'] = [round(v, 4) for v in c]
    for p in o['places']:
        g = p.pop('page', None); t = g and source.raw(g); w = t and d.where(t)
        if w:
            m, z = source.way(c, w)
            if m > 30000: note.append(f'{p["name"]}: its page is about a place {m // 1000} km away'); continue
            p['where'].update(near='center', metres=m, bearing=z)
        elif g: note.append(f'{p["name"]}: no position on the page {g}')
    open(f, 'w', encoding='utf8').write(dump(o) + '\n'); return note
if __name__ == '__main__':
    for i in sys.argv[1:]: print(*(finish(i) or ['done']), sep='\n')
