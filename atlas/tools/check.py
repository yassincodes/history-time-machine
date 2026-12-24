#!/usr/bin/env python3
"""Accepts or refuses the city files and counts the percentage. The format is in site/atlas/README.md.

    check.py                 every file, and the percentage (writes site/atlas/index.json)
    check.py aksum merv      only these, with every fault
    check.py point cairo 1200   everything known about one city in one year, ready to build from
    check.py todo cairo      what is still null in one city"""
import csv, json, os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); D = os.path.join(R, 'site/atlas')
ROSTER = {r['id']: r for r in csv.DictReader(open(os.path.join(R, 'atlas/roster.tsv'), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
NEED = {'city': 'id name at years about eras places open sources', 'era': 'years title state leaders people known_people city standing src',
        'people': 'count language religion food clothes work money', 'look': 'look has area_km2', 'place': 'id name kind years where size made_of look sure src',
        'person': 'name title years did src', 'where': 'text near metres bearing', 'size': 'width depth height'}
MORE = {'city': 'scene leaders_without_years leaders_note', 'era': 'events', 'people': 'note src wider', 'look': '', 'place': 'changes', 'person': 'depict years_are', 'where': 'from', 'size': None}
nxt = lambda y: 1 if y == -1 else y + 1
number = lambda v: isinstance(v, (int, float)) and not isinstance(v, bool)
load = lambda i: json.load(open(os.path.join(D, i + '.json'), encoding='utf8'))

def check(i, o):
    E = []; e = lambda *a: E.append(' '.join(map(str, a))); full = [0, 0]; loose = 0; used = set()
    def shape(x, kind, w):
        if not isinstance(x, dict): e(w, 'is not an object'); return False
        gone = [k for k in NEED[kind].split() if k not in x]
        for k in gone: e(w, 'has no', k + ', write null if it is unknown')
        if MORE[kind] is not None:
            for k in x:
                if k not in NEED[kind].split() + MORE[kind].split(): e(w, 'unknown field', k)
        return not gone
    def count(*v):
        for x in v: full[0] += x is not None; full[1] += 1
    def years(v, w, lo, hi, null=False):
        if v is None and null: return None
        if not (isinstance(v, list) and len(v) == 2 and all(isinstance(y, int) and y != 0 for y in v) and v[0] <= v[1]): e(w, 'years must be [first, last]'); return None
        if v[0] < lo or v[1] > hi: e(w, 'years', v, 'are outside', [lo, hi])
        return v
    def cite(v, w):
        nonlocal loose
        if v is None: loose += 1; return
        if not isinstance(v, list) or not v: e(w, 'src must be a list or null'); return
        for k in v:
            if k not in o.get('sources', {}): e(w, 'names an unknown source', k)
            used.add(k)
    def person(p, w, lo, hi):
        if not shape(dict(p, years=p.get('years')), 'person', w): return
        years(p.get('years'), w + ' ' + str(p.get('name')), lo, hi, True); cite(p.get('src'), w)
    if not shape(o, 'city', i) or E: return E, None
    if i not in ROSTER: e('id is not in roster.tsv')
    elif any(abs(a - float(ROSTER[i][k])) > .6 for a, k in zip(o['at'], ('lat', 'lon'))): e('at: too far from the place in roster.tsv')
    if o['id'] != i: e('id does not match the file name')
    if not years(o['years'], i, -20000, 1900): return E, None
    a, b = o['years']; t = json.dumps(o, ensure_ascii=False)
    if re.search('[\u0590-\u06ff\u4e00-\u9fff]', re.sub(r'https?://[^"]+', '', t)): e('English only')
    if re.search(r'\b(TODO|TBD|lorem)\b|\?\?', t): e('unfinished text')
    if 'scene' in o and not os.path.exists(os.path.join(R, 'site/cities', o['scene'] + '.json')): e('no such scene')
    S = o['sources']; U = [s.get('url', '') for s in S.values()]
    if len(S) < 2: e('needs two sources')
    if len(set(U)) < len(U): e('the same address twice in sources')
    for k, s in S.items():
        if not re.fullmatch(r's\d+', k) or not s.get('title') or not re.fullmatch(r'https?://[^\s]+\.[^\s]+', s.get('url', '')): e('bad source', k)
    ids = [p.get('id') for p in o['places']]
    if len(set(ids)) < len(ids): e('two places with one id')
    if len(ids) < 4: e('needs four places')
    sized = 0; P = {}
    for p in o['places']:
        w = 'place ' + str(p.get('id'))
        if not shape(p, 'place', w): continue
        P[p['id']] = p; y = years(p['years'], w, a, b); cite(p['src'], w)
        if shape(p['where'], 'where', w):
            n = p['where']['near']
            if n not in (None, 'center') and n not in ids or n == p['id']: e(w, 'is near an unknown place', n)
            z = p['where']['bearing']
            if z is not None and not (number(z) and 0 <= z < 360): e(w, 'bearing must be 0 to 359, clockwise from north')
            count(p['where']['near'], p['where']['metres'])
        if shape(p['size'], 'size', w):
            for k, v in p['size'].items():
                if k in ('text', 'src') or v is None: continue
                for n in v if isinstance(v, list) else [v]:
                    if not number(n) or n <= 0: e(w, 'size', k, 'must be a number in metres')
                if k == 'height' and p['kind'] != 'hill' and max(v if isinstance(v, list) else [v]) > 330: e(w, 'is higher than anything built before 1900')
            if 'src' in p['size']: cite(p['size']['src'], w + ' size')
            m = [k for k, v in p['size'].items() if k not in ('text', 'model_plan', 'src') and v is not None]; sized += bool(m) or 'model_plan' in p['size']; count(True if m else None)
        count(p['kind'], p['made_of'], p['look'])
        if (p['sure'] or {}).get('level') not in ('documented', 'partly', 'estimated') or not p['sure'].get('why'): e(w, 'sure needs a level (documented, partly, estimated) and why')
        for c in p.get('changes', []):
            if not isinstance(c.get('year'), int) or not c.get('what'): e(w, 'a change needs year and what')
    if not sized: e('no place has a size')
    want = a
    for r in o['eras']:
        w = 'era ' + str(r.get('years'))
        if not shape(r, 'era', w): continue
        y = years(r['years'], w, a, b); cite(r['src'], w)
        if not y: continue
        if y[0] != want: e(w, 'should begin in', want)
        want = nxt(y[1])
        for k in ('leaders', 'known_people'):
            for p in r[k] or []:
                person(p, w + ' ' + k, -20000, 1990)
                if p.get('years') and (p['years'][0] > y[1] or p['years'][1] < y[0]): e(w, p['name'], 'did not live in this era')
        if shape(r['people'], 'people', w):
            for c in r['people']['count'] or []:
                if {*c} != {'min', 'max', 'year'} or c['min'] is None and c['max'] is None or None not in (c['min'], c['max']) and c['min'] > c['max']: e(w, 'bad count', c)
                elif max(c['min'] or 0, c['max'] or 0) > 8e6: e(w, 'more people than any city had before 1900')
            count(*(r['people'][k] for k in NEED['people'].split())); r['people'].get('src') and cite(r['people']['src'], w)
            for k in r['people'].get('wider', []):
                if not r['people'].get(k): e(w, 'wider names an empty field', k)
        if shape(r['city'], 'look', w): count(*(r['city'][k] for k in NEED['look'].split()))
        count(r['state'], r['leaders'], r['known_people'])
        real = [k for k in ids if k in P and P[k]['years'][0] <= y[1] and P[k]['years'][1] >= y[0]]
        if sorted(real) != sorted(r['standing']): e(w, 'standing does not agree with the years of the places:', sorted(set(real) ^ set(r['standing'])))
        for v in r.get('events', []):
            if not isinstance(v.get('year'), int) or not v.get('what') or not y[0] <= v['year'] <= y[1]: e(w, 'bad event', str(v)[:60])
            cite(v.get('src'), w + ' event')
    if want != nxt(b): e('eras do not reach the last year')
    for p in o.get('leaders_without_years', []): person(p, 'leader', a, b)
    if len(o['open']) < 2: e('needs two open questions')
    for k in S:
        if k not in used and not loose: e('source', k, 'is never used')
    return E, {'id': i, 'name': o['name'], 'years': [a, b], 'scene': o.get('scene'), 'eras': len(o['eras']), 'places': len(ids),
               'people': len({p['name'] for r in o['eras'] for k in ('leaders', 'known_people') for p in r[k] or []}), 'known': round(100 * full[0] / max(1, full[1])), 'loose': loose}

def point(i, y):
    o = load(i); r = next((r for r in o['eras'] if r['years'][0] <= y <= r['years'][1]), None)
    if not r: sys.exit(f"{o['name']} is written from {o['years'][0]} to {o['years'][1]}")
    r = dict(r); r['standing'] = [p for p in o['places'] if p['years'][0] <= y <= p['years'][1]]
    L = r['leaders'] or []; r['leaders'] = [p for p in L if p['years'][0] <= y <= p['years'][1]] or None
    if not r['leaders'] and L: r['other_leaders_of_the_era'] = L
    return {'city': o['name'], 'year': y, 'at': o['at'], 'era': r, 'open': o['open'], 'sources': o['sources']}

def todo(o):
    for r in o['eras']:
        v = [k for k in ('state', 'leaders', 'known_people') if r[k] is None] + ['people.' + k for k in NEED['people'].split() if r['people'][k] is None] + ['city.' + k for k in NEED['look'].split() if r['city'][k] is None]
        print(*r['years'], ' '.join(v))
    for p in o['places']:
        v = [k for k in ('kind', 'made_of', 'src') if p[k] is None] + ['where.' + k for k in ('near', 'metres') if p['where'][k] is None] + ['size.' + k for k in ('width', 'depth', 'height') if p['size'][k] is None]
        if v: print(p['id'], ' '.join(v))
    for q in o['open']: print('?', q)

def main():
    A = sys.argv[1:]
    if A[:1] == ['point']: return print(json.dumps(point(A[1], int(A[2])), ensure_ascii=False, indent=1))
    if A[:1] == ['todo']: return todo(load(A[1]))
    ok = []; bad = 0
    for i in A or sorted(f[:-5] for f in os.listdir(D) if f.endswith('.json') and f != 'index.json'):
        try: E, x = check(i, load(i))
        except (ValueError, OSError, KeyError, TypeError, AttributeError) as z: E, x = [f'cannot be read: {type(z).__name__} {z}'], None
        if E: bad += 1; print('REFUSED', i); [print('   ', l) for l in (E if A else E[:6])]
        else:
            ok.append(x)
            if A: print('accepted', x)
    if A: sys.exit(bad > 0)
    reg = {}
    for r in ROSTER.values(): reg.setdefault(r['region'], [0, 0])[1] += 1
    for x in ok: x['region'] = ROSTER[x['id']]['region']; reg[x['region']][0] += 1
    pc = 100 * len(ok) / len(ROSTER); reg = dict(sorted(reg.items()))
    json.dump({'done': len(ok), 'total': len(ROSTER), 'regions': reg, 'cities': [{k: v for k, v in x.items() if v is not None} for x in ok]}, open(os.path.join(D, 'index.json'), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    print(f"{len(ok)} of {len(ROSTER)} places accepted, {bad} refused: {pc:.1f}%")
    for k, (n, m) in reg.items(): print(f'  {k:30} {n:4} of {m}')
    if ok: print('  eras', sum(x['eras'] for x in ok), ' places to build', sum(x['places'] for x in ok), ' people', sum(x['people'] for x in ok), ' fields known in these cities', f"{sum(x['known'] for x in ok) / len(ok):.0f}%", ' cities with facts not tied to one source', sum(x['loose'] > 0 for x in ok))
    sys.exit(bad > 0)
if __name__ == '__main__': main()
