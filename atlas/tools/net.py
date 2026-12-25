#!/usr/bin/env python3
"""Joins the network of one or more cities into site/atlas/power.json: net.py folder/rome.json ...
With --try it only says what is wrong and writes nothing.
The same person written by two cities (same name, lives that fit) becomes one. The form of the small files: atlas/README.md"""
import json, os, sys, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import check, source
from finish import dump
F = os.path.join(check.D, 'power.json')
def fits(a, b):
    a, b = a or [None, None], b or [None, None]
    if a == [None, None] or b == [None, None]: return False
    return all(x is None or y is None or abs(x - y) <= 3 for x, y in zip(a, b)) and any(x is not None and y is not None for x, y in zip(a, b))
def join(o, i, n):
    url = {s['url']: k for k, s in o['sources'].items()}; new = {}
    def src(p):
        u = 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(p.replace(' ', '_'), safe='(),_')
        if u not in url: url[u] = 's%d' % (max(int(k[1:]) for k in o['sources']) + 1); o['sources'][url[u]] = {'title': p + ' (Wikipedia)', 'url': u}
        return [url[u]]
    for k, p in n.get('people', {}).items():
        l = p.get('life'); l = l if l and any(l) else None
        same = next((q for q, v in o['people'].items() if source.fold(v['name']) == source.fold(p['name']) and fits(v['life'], l)), None)
        if same: new[k] = same; i in o['people'][same]['city'] or o['people'][same]['city'].append(i); continue
        q = k if k not in o['people'] and k not in o['groups'] else k + '-' + i; new[k] = q
        o['people'][q] = {'name': p['name'], 'life': l, 'city': [i], 'src': src(p['page']), 'ruled_or_lived_in': None}
    for k, g in n.get('groups', {}).items(): q = k if k not in o['people'] and k not in o['groups'] else k + '-' + i; new[k] = q; o['groups'][q] = {'name': g['name'], 'kind': g['kind'], 'city': [i], 'src': src(g['page'])}
    Y = lambda v: v if v and any(v) else None
    for x in n.get('power', []): o['power'].append({'who': new[x['who']], 'holds': x['holds'], 'city': i, 'years': Y(x.get('years')), 'what': x['what'], 'src': src(x['page'])})
    for x in n.get('ties', []): o['ties'].append({'from': new[x['from']], 'tie': x['tie'], 'to': new[x['to']], 'city': i, 'years': Y(x.get('years')), 'what': x.get('what'), 'sure': x.get('sure', 'accepted'), 'src': src(x['page'])})
    for x in n.get('turns', []): o['turns'].append({'year': x['year'], 'city': i, 'from': new[x['from']], 'to': new[x['to']], 'how': x['how'], 'what': x['what'], 'src': src(x['page'])})
    o['cities'].append(i); return o
def leave(o, i):
    """takes a city's own lines out again, so that its mended network can come in"""
    if i not in o['cities']: return o
    for k in ('power', 'ties', 'turns'): o[k] = [x for x in o[k] if x['city'] != i]
    used = {x[k] for g in ('ties', 'turns') for x in o[g] for k in ('from', 'to')} | {x['who'] for x in o['power']}
    for g in ('people', 'groups'):
        for k, v in list(o[g].items()):
            if i in v['city'] and len(v['city']) > 1: v['city'].remove(i)
            elif v['city'] == [i] and k not in used: del o[g][k]
    o['cities'].remove(i); return o
if __name__ == '__main__':
    o = json.load(open(F, encoding='utf8')); T = source.files()
    dry = '--try' in sys.argv
    for f in [a for a in sys.argv[1:] if a != '--try']:
        i = os.path.basename(f)[:-5]
        was = json.loads(json.dumps(o)); o = leave(o, i)   # written before: the new one takes its place
        try:
            n = json.load(open(f, encoding='utf8')); t = join(json.loads(json.dumps(o)), i, n); E = [e for e in check.check_power(t) if e not in check.check_power(o)]
            for x in [*n.get('people', {}).values(), *n.get('groups', {}).values(), *n.get('ties', []), *n.get('turns', []), *n.get('power', [])]:
                r = source.raw(x['page'], T)
                if r is None: E.append('page not in the cache: ' + x['page']); continue
                b = source.fold(r); ys = [x['year']] if 'year' in x else [y for y in x.get('life') or x.get('years') or [] if y]
                E += [f"year {y} is not on {x['page']}: {x.get('name') or x.get('what') or x.get('tie')}" for y in ys if str(abs(y)) not in b.split() and str(abs(y)) not in r]
        except (KeyError, ValueError, TypeError) as x: E = [repr(x)]
        if E: print('REFUSED', i, *E, sep='\n   '); o = was
        elif dry: print(i, 'is good'); o = was
        else: o = t; print(i, 'joined')
    if dry: sys.exit()
    o['about'] = f"Who stood by whom, who held what, and how power moved. Written so far for {len(o['cities'])} cities."
    open(F, 'w', encoding='utf8').write(dump(o) + '\n')
