#!/usr/bin/env python3
"""The first text of a city that already has a 3D scene, from site/cities, site/guide. Does not overwrite.
Ground plans come from atlas/tools/plans.json (measured from the models themselves by plans.js)."""
import csv, json, math, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '..', '..')
MAP = {'giza': 'giza', 'machupicchu': 'machu-picchu', 'newyork': 'new-york-city', 'tenochtitlan': 'mexico-city', 'carthage': 'carthage', 'carthage2': 'carthage'}
ROSTER = {r['id']: r for r in csv.DictReader(open(R + '/atlas/roster.tsv', encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
PLANS = json.load(open(H + '/plans.json')); YEARS = {'carthage': [-300, -146], 'tenochtitlan': [1487, 1521]}
prv = lambda y: -1 if y == 1 else y - 1
def clean(s): return re.sub(r'\s+', ' ', s or '').replace('—', ',').strip().rstrip('.')
def J(p): return json.load(open(os.path.join(R, 'site', p), encoding='utf8'))
def make(ids):
    cid = MAP.get(ids[0], ids[0]); r = ROSTER[cid]; C = [J(f'cities/{i}.json') for i in ids]; G = [J(f'guide/{i}.json') for i in ids]
    src = {}; key = lambda t, u: src.setdefault(u, ('s%d' % (len(src) + 1), clean(t).replace(' | ', ', ')))[0]
    K = [{k: key(*v[:2]) for k, v in g['src'].items() if re.match('https?://', v[1])} for g in G]
    for c in C:
        for t, u in c['sources']:
            if re.match('https?://', u): key(t, u)
    cite = lambda n, *ks: ' '.join(sorted({K[n][k] for k in ks if k in K[n]}, key=lambda s: int(s[1:]))) or 'all'
    # a building is tied to a source only when the source's title names it
    common = set('great house square temple mosque church palace tower bridge street gate walls hall market city cathedral museum north south east west royal grand saint imperial'.split()) | set(re.findall('[a-z]+', (r['name'] + ' ' + ' '.join(ids)).lower()))
    def own(name, c):
        ws = [x for x in re.findall(r"[\w'-]{4,}", name.lower()) if x not in common]
        ks = [src[u][0] for t, u in c['sources'] if u in src and ws and all(x in t.lower() for x in ws)]
        return ' '.join(dict.fromkeys(ks[:2])) or 'all'
    yrs = [c.get('years') or YEARS[c['id']] for c in C]; lo = min(y[0] for y in yrs); hi = min(1900, max(y[1] for y in yrs))
    st = sorted([(s['from'], s.get('to') or 1901, clean(s['name']), n, s['s']) for n, g in enumerate(G) for s in g['states'] if s['from'] <= 1900], key=lambda s: s[0])
    a = min([lo] + [s[0] for s in st]); b = min(1900, max([hi] + [prv(s[1]) for s in st]))
    eras = [(e['from'], e['to'], clean(e.get('sub')), c['id']) for c, y in zip(C, yrs) for e in (c.get('eras') or [{'from': y[0], 'to': y[1], 'sub': c.get('sub')}])]
    cuts = sorted({a, 1901 if b == 1900 else b + 1} | {y for e in eras for y in e[:2] if a < y <= b} | ({y for s in st for y in s[:2] if a < y <= b and not any(e[0] <= y <= e[1] for e in eras)}))
    cuts = [1 if c == 0 else c for c in cuts]; cuts = sorted(set(cuts)); O = []; w = O.append
    w(f"# {r['name']}"); w(f"id: {cid}"); w(f"at: {r['lat']}, {r['lon']}"); w(f"span: {a} to {b}"); w(f"scene: {ids[-1] if cid == 'carthage' else ids[0]}\n")
    n3 = sum(1 for c in C for m in c['landmarks'] if m.get('name')); subs = [e[2] for e in eras if e[2]]
    w('## Summary'); w(f"This city already stands in the time machine in 3D, with {n3} named landmarks. {' '.join(x + '.' for x in dict.fromkeys(subs[:1] + subs[len(subs) // 2:len(subs) // 2 + 1] + subs[-1:]))}\n"); w('## Periods')
    for p, q in zip(cuts, cuts[1:]):
        S = [s for s in st if s[0] < q and s[1] > p]; e = next((e for e in eras if e[0] <= p < e[1]), None); end = prv(q)
        pop = [(x, n) for n, g in enumerate(G) for x in g.get('pop') or [] if p <= x['year'] < q]; ks = {K[s[3]].get(s[4]) for s in S} | {K[n].get(x['s']) for x, n in pop}; ks.discard(None)
        title = e[2] if e and e[2] else S[0][2] if S else 'Nothing known yet'
        w(f"### {p} to {end}: {title}"); w('ruled by: ' + ('; '.join(dict.fromkeys(s[2] for s in S)) or 'unknown'))
        w('people: ' + ('; '.join((f"about {x['lo']:,}" if x['lo'] == x['hi'] else f"{x['lo']:,} to {x['hi']:,}") + f" in {x['year']}" for x, n in pop[:3]) or 'unknown'))
        built = [clean(m['name']) for c in C for m in c['landmarks'] if m.get('name') and m.get('from', a) < q and m.get('to', 9999) > p and e and e[3] == c['id']]
        w('look: ' + (f"{title}. Landmarks standing: {', '.join(dict.fromkeys(built))}" if built else 'unknown')); w('src: ' + (' '.join(sorted(ks, key=lambda s: int(s[1:]))) if ks and not built else 'all'))
    w('\n## Build'); seen = {}; opens = []
    for c, y in zip(C, yrs):
        for n, m in enumerate(c['landmarks']):
            if not m.get('name') or not (m.get('info') or m.get('sure')): continue
            f, t = max(a, m.get('from', y[0])), min(b, prv(m['to']) if 'to' in m else y[1]); nm = clean(m['name'])
            if f > t: continue
            if nm in seen: nm = f"{nm} ({f} to {t})"
            while nm in seen: nm += ' bis'
            seen[nm] = 1; w('### ' + nm); w(f"stands: {f} to {t}"); d = math.hypot(m['x'], m['z']); az = ['north', 'northeast', 'east', 'southeast', 'south', 'southwest', 'west', 'northwest'][round(math.degrees(math.atan2(m['x'], -m['z'])) / 45) % 8]
            w('where: ' + (f"{round(d / 5) * 5} m {az} of the middle of our scene" if d > 15 else 'the middle of our scene') + '. The scene may shorten real distances, see Open'); P = PLANS.get(c['id'], {}).get(str(n))
            w('size: ' + (f"ground plan of our model {P[0]:g} by {P[1]:g} m" if P else 'unknown')); w('look: ' + (clean(m.get('info')) or 'see the model')); 
            for s in m.get('states', []):
                if s.get('info') and a <= s['from'] <= b: w(f"change: {s['from']}: {clean(s['info'])}")
            u = clean(m.get('sure')); est = re.search(r'estimat|approximat|unknown|uncertain|imagin|simplif|reduc|not known|guess', u, re.I); w('sure: ' + (('partly. ' if est else 'documented. ') + u if u else 'estimated. No note was kept')); w('src: ' + own(m['name'], c))
    life = [(l, n) for n, g in enumerate(G) for l in g.get('life') or [] if l['from'] <= 1900]
    if life:
        w('\n## Life')
        for l, n in life:
            w(f"### {l['from']} to {min(1900, prv(l.get('to') or 1901))}")
            for k, t in (('lang', 'language'), ('rel', 'religion'), ('money', 'money'), ('food', 'food'), ('work', 'work')):
                if l.get(k): w(f"{t}: {clean(l[k])}")
            w('src: ' + cite(n, l['s']))
    ev = sorted([(x['year'], clean(x['text']), n, x) for n, g in enumerate(G) for x in g['events'] if x['year'] <= 1900], key=lambda x: x[0])
    if ev:
        w('\n## Events')
        for y, t, n, x in ev: w(f"- {'about ' if x.get('approx') else ''}{y}: {t} [{cite(n, x['s'])}]")
    w('\n## Open')
    for x in dict.fromkeys(clean(g) for c in C for g in c.get('guess') or []): w('- Estimated so far: ' + x)
    w('- Tie each building to the one source that proves it, and give its real place on the ground instead of its place in our scene')
    w('\n## Sources')
    for u, (k, t) in src.items(): w(f"{k}: {t} | {u}")
    p = os.path.join(R, 'site/atlas', cid + '.txt')
    if os.path.exists(p) and '--again' not in sys.argv: print('kept', cid); return
    open(p, 'w', encoding='utf8').write('\n'.join(O) + '\n'); print('wrote', cid, len(' '.join(O).split()), 'words')
done = set()
for f in sorted(os.listdir(R + '/site/cities')):
    i = f[:-5]
    if i == 'carthage2': continue
    make(['carthage', 'carthage2'] if i == 'carthage' else [i])
