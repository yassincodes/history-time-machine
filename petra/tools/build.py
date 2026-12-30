#!/usr/bin/env python3
"""petra/petra.json (the document) + petra/land.json (the ground) -> site/cities/petra.json (the 3D) and petra/PETRA.html (the page).
Checks the document first and stops when a value has no unit, precision or source.
A fact changes in petra.json first. Then run: terrain.py (only when scene.cliff or scene.levels changed), then build.py."""
import json, math, base64, html, os, sys, struct
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, '..'); ROOT = os.path.join(P, '..')
D = json.load(open(os.path.join(P, 'petra.json'))); G = json.load(open(os.path.join(P, 'land.json'))); LM = D['landmarks']; SRC = D['sources']
# ---------- check
FIELDS = ['names', 'position', 'start', 'end', 'periods', 'before', 'after', 'description', 'length', 'width', 'height', 'area', 'materials', 'colours', 'today']
bad = []; none = lambda v: isinstance(v, dict) and v.get('found') is False
ids = [l['id'] for l in LM]
if len(set(ids)) != len(ids): bad.append('double ids')
for l in LM:
    w = lambda t: bad.append(l['id'] + ': ' + t)
    for f in FIELDS:
        if f not in l: w('no field ' + f)
    if sorted(l['missing']) != sorted(f for f in FIELDS if none(l[f])): w('"missing" does not match the fields')
    for f in ('length', 'width', 'height', 'area', 'facing'):
        v = l.get(f)
        if v is None or none(v): continue
        for q in v if isinstance(v, list) else [v]:
            if not q.get('unit') or q.get('precision') not in ('exact', 'approximate', 'inferred') or q.get('source') not in SRC: w(f + ' without unit, precision or source')
            if f != 'area' and f != 'facing' and not q.get('of'): w(f + ' does not say what it measures (of)')
            if not q.get('quote') and not q.get('note'): w(f + ' without quote or note')
    def walk(o):
        if isinstance(o, dict):
            if 'source' in o and o['source'] not in SRC: w('unknown source ' + str(o['source']))
            if 'quote' in o and not o['quote']: w('empty quote')
            if 'text' in o and 'source' not in o and not o.get('precision') and not o.get('basis') and not o.get('note'): w('a statement with no source: ' + o['text'][:60])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    walk({f: l[f] for f in FIELDS})
    if not none(l['periods']):
        for a, b in zip(l['periods'], l['periods'][1:]):
            if a['to'] != b['from']: w('periods do not join at %s' % a['to'])
    if 'scene' not in l: w('no scene block')
    elif 'in' in l['scene'] and l['scene']['in'] not in D['scenes']: w('unknown scene')
if bad: print('\n'.join(bad)); sys.exit('%d faults in the document; nothing written' % len(bad))
# ---------- the ground
H = struct.unpack('<%dh' % (G['n'] ** 2), base64.b64decode(G['h']))
def ground(x, z):
    n, g, h = G['n'], G['g'], G['half']; fx = min(max((x + h) / g, 0), n - 1.001); fz = min(max((z + h) / g, 0), n - 1.001); i, j = int(fx), int(fz); u, v = fx - i, fz - j; a, b, c, e = [H[q] / 50 for q in (j * n + i, j * n + i + 1, (j + 1) * n + i, (j + 1) * n + i + 1)]
    return a + (b - a) * u + (c - a) * v if u + v < 1 else e + (c - e) * (1 - u) + (b - e) * (1 - v)
turn = lambda looks: round(math.remainder(math.pi - math.radians(looks), 2 * math.pi), 4)   # compass direction of the front -> turn in the scene
yr = lambda y: ('%d BC' % -y if y < 0 else 'AD %d' % y) if y is not None else 'today'
clean = lambda o: {k: v for k, v in o.items() if v is not None}
city = dict(id='petra', name='Petra', lat=D['place']['origin']['lat'], lon=D['place']['origin']['lon'], years=[-7000, 2026], level='marks', kit='punic', climate='petra', half=G['half'], ground=60, rough=0, grid=G['g'], trees=0, folk=40, floors=[1, 2], clear=2200, mountCol='#a8745c')
sc = D['scene']
for k in ('eras', 'streets', 'plazas', 'districts', 'spawns'): city[k] = [clean(o) for o in sc[k]]
city['walls'] = []; city['water'] = []; city['hills'] = []; city['treeRows'] = []; city['notes'] = []; M = city['landmarks'] = []
# cliffs, in lengths of about 200 m
shells = []; cut = {}
for l in LM:
    if l['scene'].get('cliff'): cut[l['id']] = next(p['from'] for p in l['periods'] if p['state'] != 'gone')
for a, b in zip(G['shells'], G['shells'][1:]):   # runs of one cliff follow each other: join their ends without a gap
    if a['k'] == b['k'] and math.dist(a['p'][-1][:2], b['p'][0][:2]) < 8:
        t, o = (b['p'][0], a['p'][-1]) if b['tag'] else (a['p'][-1], b['p'][0]); o[0], o[1] = t[0], t[1]; o[2] = t[2] = min(o[2], t[2])
for i, s in enumerate(G['shells']):   # the rim above a monument runs on from the rim beside it, but never below the monument
    if s['tag'] and not s['k'].startswith('own'):
        e = [n['p'][j][3] for n, j in ((G['shells'][i - 1], -1), (G['shells'][(i + 1) % len(G['shells'])], 0)) if n['k'] == s['k'] and not n['tag']] or [s['top'] + 2]
        for j, q in enumerate(s['p']): f = j / (len(s['p']) - 1); q[3] = round(max(s['top'] + 2, e[0] + (e[-1] - e[0]) * f), 2)
tags = [(q[0], q[1], q[3], s['k']) for s in G['shells'] if s['tag'] for q in (s['p'][0], s['p'][-1])]   # the rock beside a monument rises to meet the rock above it
for s in G['shells']:
    if not s['tag']:
        for q in s['p']:
            q[3] = round(max([q[3]] + [t - .55 * math.dist(q[:2], (x, z)) for x, z, t, k in tags if k == s['k']]), 2)
            if s['k'].startswith('own'): d = min(math.dist(q[:2], (x, z)) for x, z, t, k in tags if k == s['k']); q[3] = round(max(q[2] + 3, q[3] - max(0, d - 6) * 2.4), 2)   # a front with its own cliff: the rock falls away on both sides
for i, s in enumerate(G['shells']):   # beside a monument the rock is smooth and flat, so both runs share one edge: q[4] is how rough it is
    P_ = s['p']; pre = G['shells'][i - 1] if i else None; nxt = G['shells'][i + 1] if i + 1 < len(G['shells']) else None
    s['pre'] = pre['p'][-2][:2] if pre and pre['k'] == s['k'] else None; s['nxt'] = nxt['p'][1][:2] if nxt and nxt['k'] == s['k'] else None
    inG = lambda q: s['k'] in ('south', 'khubtha') and q[0] > 402; edge = [k_ for k_ in range(1, len(P_)) if inG(P_[k_]) != inG(P_[k_ - 1])]
    for j, q in enumerate(P_):
        d = min([math.dist(q[:2], P_[0][:2])] * bool(s['pre']) + [math.dist(q[:2], P_[-1][:2])] * bool(s['nxt']) + [math.dist(q[:2], P_[k_][:2]) for k_ in edge] + [1e9]); q.append(round(min(.1 if s['tag'] else 1, d / 28), 2))
for s in G['shells']:
    p = s['p']; n = 0
    while n < len(p) - 1:
        gorge = lambda q: s['k'] in ('south', 'khubtha') and q[0] > 402
        e = n + 1
        while e < len(p) - 1 and (s['tag'] or (e - n < 40 and gorge(p[e]) == gorge(p[n]))): e += 1
        o = dict(p=p[n:e + 1])
        if gorge(p[n]) and not s['tag']: o['n'] = 1
        if s['tag']: o['tag'] = s['tag']; o['top'] = s['top']
        if n or s['pre']: o['a'] = p[n - 1][:2] if n else s['pre']
        if e < len(p) - 1 or s['nxt']: o['z'] = p[e + 1][:2] if e < len(p) - 1 else s['nxt']
        mid = o['p'][len(o['p']) // 2]; M.append(dict(model='petra_rock', x=mid[0], z=mid[1], rot=0, i=len(shells), pad=False)); shells.append(o); n = e
for l in LM:
    S = l['scene']; per = [] if none(l['periods']) else l['periods']; pcs = []
    if not per or 'not_shown' in S or 'in' in S: continue
    img = S['imagined']; text = lambda f: '' if none(l[f]) else l[f][0]['text']
    pp = {} if none(l['position']) else l['position']; basis = {'sourced': 'the years come from the sources', 'inferred': 'the years are worked out from the sources', 'imagined': 'the years are imagined'}
    sure = ('Place: %s. ' % pp['precision'] if pp.get('precision') else 'Place: not found. ') + 'Imagined: ' + (' '.join(img) if img else 'nothing.')
    states = [clean({'from': p['from'], 'to': p['to'], 'state': p['state'], 'info': (text('description') + ' ' + p['text']).strip(), 'sure': sure[0:1] + sure[1:] + ' Time: ' + basis[p['basis']] + '.'}) for p in per]
    first = next((p['from'] for p in per if p['state'] != 'gone'), None)
    for q in S['pieces']:
        q = dict(q); x = q.pop('x', None); z = q.pop('z', None); looks = q.pop('looks', None); f = q.pop('front', None); ref = q.pop('ref', None); up = q.pop('up', None); model = 'petra_' + q.pop('model')
        if q.pop('at', None) == 'siq':
            ev = q.pop('every')
            for i in range(0, len(G['siq']['path']) - 2, ev): a = G['siq']['path'][min(i + ev // 2, len(G['siq']['path']) - 1)]; pcs.append(dict(model=model, x=a[0], z=a[1], rot=0, i=i, e=ev, pad=False))
            continue
        o = dict(model=model, x=x, z=z, rot=turn(looks) if looks is not None else 0)
        if f: a = G['fronts'][l['id'] if f == 1 else f]; o.update(x=a[0], z=a[1], y=a[2], rot=a[3])
        if 'pts' in q: m = q['pts'][len(q['pts']) // 2]; o.update(x=m[0], z=m[1], pad=False)
        if ref: o.update(y=round(ground(*ref), 2), pad=False)
        if up: o['y'] = round(ground(x, z) + up, 2)
        o.update(q); pcs.append(o)
    named = 0
    for o in pcs:
        o['doc'] = l['id']; o['from'] = max(o.get('from', -99999), first); o['states'] = states
        if not named: named = 1; o['name'] = l['name']; o['info'] = states[-1]['info']; o['sure'] = sure
        M.append(o)
    if not pcs and pp and l['id'] not in ('houses', 'city-water', 'wadi-walls', 'bedul-caves', 'urn-church'):
        for s in states: city['notes'].append(clean(dict(x=pp['scene_x'], z=pp['scene_z'], h=5, name=l['name'], info=s['info'], sure=s['sure'], doc=l['id'], **{'from': s['from'], 'to': s.get('to')})))
    for w_ in S.get('walls', []):
        for p in per:
            if p['state'] != 'ruin': city['walls'].append(clean(dict(pts=w_['pts'], h=1.6, t=.8, kind='low', doc=l['id'], **{'from': p['from'], 'to': p['to']})))
city['horizon'] = [dict(az=a, width=w, h=h, seed=s, dist=4200, haze=.35) for a, w, h, s in ((0, 90, 260, 3), (80, 80, 520, 8), (170, 90, 420, 13), (262, 90, 300, 19))]
shown = [l for l in LM if 'not_shown' not in l['scene'] and 'in' not in l['scene']]; outer = [l for l in LM if 'in' in l['scene']]
city['known'] = ['Places, distances and the ground are real: 1 metre here is 1 metre in Petra', 'Heights of the ground come from the Copernicus height model, cliff lines and paths from OpenStreetMap', 'Every monument carries the id of its entry in petra/petra.json, where each number stands with its source and the exact sentence', '%d of the %d landmarks in that document stand in this scene' % (len(shown), len(LM))]
city['guess'] = [l['name'] + ': ' + ' '.join(l['scene']['imagined']) for l in shown if l['scene']['imagined']] + [t for t in sc['imagined']] + ['Not in the scene: ' + l['name'] + ' (' + l['scene']['not_shown'] + ')' for l in LM if 'not_shown' in l['scene']] + ['In a scene of its own: %s (choose %s)' % (l['name'], D['scenes'][l['scene']['in']]['name']) for l in outer]
city['sources'] = [[s['title'], s['url']] for s in SRC.values()]
city['land'] = dict(n=G['n'], g=G['g'], half=G['half'], cut=cut, siq=G['siq'], shells=shells, h=G['h'])
json.dump(city, open(os.path.join(ROOT, 'site', 'cities', 'petra.json'), 'w'), ensure_ascii=False, separators=(',', ':'))
# ---------- the page
E = lambda t: html.escape(str(t)); src = lambda k: '<a href="%s">%s</a>' % (E(SRC[k]['url']), E(SRC[k]['title']))
def stmt(o):
    if none(o): return '<p class=no>Looked and did not find.</p>'
    if isinstance(o, list): return ''.join(map(stmt, o))
    t = o['text'] if 'text' in o else '%s %s' % (' to '.join(map(str, o['value'])) if isinstance(o['value'], list) else o['value'], o['unit'])
    bits = [o.get('precision'), o.get('basis')]; t = '<p><b>%s</b>' % E(t) if 'value' in o else '<p>' + E(t)
    t += ''.join(' <i class=%s>%s</i>' % (b, b) for b in bits if b)
    if o.get('use'): t += ' <b>(build with this one%s)</b>' % (': ' + E(o['why']) if o.get('why') else '')
    if o.get('of'): t += ' <span>of: ' + E(o['of']) + '.</span>'
    if o.get('note'): t += ' <span>' + E(o['note']) + '.</span>'
    if o.get('source'): t += '<small>' + src(o['source']) + (': “' + E(o['quote']) + '”' if o.get('quote') else '') + '</small>'
    return t + '</p>'
def card(l):
    r = ['<section id="%s"><h3>%s</h3><p class=k>id <code>%s</code> · %s</p><dl>' % (l['id'], E(l['name']), l['id'], E(l['kind']))]; add = lambda k, v: r.append('<dt>%s</dt><dd>%s</dd>' % (k, v))
    add('Names', E('; '.join('%s: %s' % (g, ', '.join(v)) for g, v in l['names'].items())) + ('<small>' + src('wd') + ' ' + l['wikidata'] + '</small>' if l.get('wikidata') else ''))
    q = l['position']; add('Position', stmt(q) if none(q) else 'lat %s, lon %s; scene x %s, z %s <i class=%s>%s</i> <span>%s</span><small>%s %s</small>' % (q['lat'], q['lon'], q['scene_x'], q['scene_z'], q['precision'], q['precision'], E(q.get('note', '')), src(q['source']) if q.get('source') else '', E(q.get('ref', ''))))
    if l.get('facing'): add('Front looks', stmt(l['facing']))
    add('Building began', stmt(l['start'])); add('Ended', stmt(l['end']))
    add('Periods', stmt(l['periods']) if none(l['periods']) else '<table><tr><th>From<th>To<th>State<th>What it was</tr>' + ''.join('<tr><td>%s<td>%s<td>%s<td>%s</tr>' % (yr(p['from']), yr(p['to']), p['state'], stmt(p)) for p in l['periods']) + '</table>')
    for f, t in (('before', 'Before it'), ('after', 'After it'), ('description', 'Description'), ('length', 'Length'), ('width', 'Width'), ('height', 'Height'), ('area', 'Area and amounts'), ('materials', 'Materials'), ('colours', 'Colours'), ('today', 'Left today')): add(t, stmt(l[f]))
    if l.get('parts'): add('Parts', ''.join('<p><b>%s</b> before: %s. Now:</p>%s' % (E(p['part']), E(p['before']), stmt(p['now'])) for p in l['parts']))
    if l.get('see_also'): add('See also', ', '.join('<a href="#%s">%s</a>' % (i, i) for i in l['see_also']))
    if l.get('placed'): q = l['placed']; add('Where to build it', 'scene %s: x %s, z %s, ground %s m above sea%s' % (E(q['scene']), q['x'], q['z'], q['ground_m_above_sea'], ', front looks %s degrees <i class=%s>%s</i>' % (q['looks_degrees'], q['facing'], q['facing']) if 'looks_degrees' in q else ''))
    if l['scene'].get('levels') or l['scene'].get('cliff'): add('Ground and rock made for it', E(json.dumps({k: l['scene'][k] for k in ('levels', 'cliff') if l['scene'].get(k)}, ensure_ascii=False)))
    s = l['scene']; add('In the 3D scene', 'Not shown: ' + E(s['not_shown']) if 'not_shown' in s else ''.join('<p><i class=imagined>imagined</i> %s</p>' % E(t) for t in s['imagined']) + ('<p>Shown together with <a href="#%s">%s</a>.</p>' % (s['shown_with'], s['shown_with']) if s.get('shown_with') else '') + ('<details><summary>%d pieces</summary><code>%s</code></details>' % (len(s['pieces']), E(json.dumps(s['pieces'], ensure_ascii=False))) if s['pieces'] else '') + ('<p>Stands in the scene <b>%s</b>; x and z count from its origin, lat %s, lon %s.</p>' % (E(D['scenes'][s['in']]['name']), D['scenes'][s['in']]['origin']['lat'], D['scenes'][s['in']]['origin']['lon']) if 'in' in s else ''))
    return ''.join(r) + '</dl></section>'
gr = D['groups']; full = sum(len(FIELDS) - len(l['missing']) for l in LM); tot = len(FIELDS) * len(LM)
page = '<!doctype html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>Petra: the document</title><style>:root{--b:#fbf6ef;--t:#33241c;--l:#a4492f;--m:#806c5e;--r:#e4d6c6}@media(prefers-color-scheme:dark){:root{--b:#1d1613;--t:#efe3d6;--l:#e8967a;--m:#ab9787;--r:#443530}}body{background:var(--b);color:var(--t);font:16px/1.55 Georgia,serif;margin:0 auto;max-width:60rem;padding:1.5rem}a{color:var(--l)}h1{font-size:2.2rem;margin:.2em 0}h2{margin-top:2.5rem;border-bottom:2px solid var(--l)}section{border-top:1px solid var(--r);padding:.6rem 0 1.4rem}h3{margin:.4rem 0 0;font-size:1.3rem}.k,small,span,.no{color:var(--m)}small{display:block;font-size:.82rem;overflow-wrap:anywhere}dl{display:grid;grid-template-columns:9rem minmax(0,1fr);gap:.35rem 1rem;margin:.6rem 0}dt{color:var(--m)}dd{margin:0;min-width:0}dd p{margin:0 0 .4rem}i{font:italic .8rem Georgia;border:1px solid var(--r);border-radius:3px;padding:0 .3rem}.imagined{border-color:var(--l);color:var(--l)}table{border-collapse:collapse;width:100%}td,th{text-align:left;vertical-align:top;padding:.25rem .6rem .25rem 0;border-top:1px solid var(--r)}code{font-size:.82rem;overflow-wrap:anywhere}@media(max-width:600px){dl{display:block}dt{margin-top:.6rem}}</style>'
page += '<h1>Petra: the document</h1><p>%d landmarks, %d of %d fields filled. Made from <code>petra/petra.json</code> by <code>petra/tools/build.py</code>; do not edit this page.</p><h2>The rule</h2><ol>%s</ol>' % (len(LM), full, tot, ''.join('<li>' + E(t) + '</li>' for t in D['rule']))
hr = D['how_to_read']; page += '<h2>How to read it</h2><p>%s. Years: %s.</p><ul>%s</ul><p>%s. %s. %s.</p>' % (E(hr['value']), E(hr['years']), ''.join('<li><b>%s</b>: %s</li>' % (E(k), E(v)) for g in ('precision', 'basis', 'states') for k, v in hr[g].items()), E(D['place']['axes']), E('The origin is lat %s, lon %s' % tuple(D['place']['origin'].values())), E(D['place']['ground']))
page += ''.join('<h3>%s</h3><dl>%s</dl>' % (t, ''.join('<dt>%s</dt><dd>%s</dd>' % (E(k), E(v)) for k, v in hr[g].items())) for t, g in (('Where it is placed', 'placed'), ('Words used under scene', 'scene_words'))) + '<p>%s. %s. %s.</p>' % (E(hr['of']), E(hr['use']), E(hr['parts']))
page += '<h2>What the list covers</h2><p>%s</p><p>It cannot cover:</p><ul>%s</ul><p>Sites that could not be opened: %s.</p>' % (E(D['list_covers']['text']), ''.join('<li>' + E(t) + '</li>' for t in D['list_covers']['cannot']), E(', '.join(D['list_covers']['sources_not_opened'])))
page += '<h2>The list</h2>' + ''.join('<h3>%s (%d)</h3><p>%s</p>' % (E(t), sum(l['group'] == g for l in LM), ', '.join('<a href="#%s">%s</a>' % (l['id'], E(l['name'])) for l in LM if l['group'] == g)) for g, t in gr.items())
page += ''.join('<h2>%s</h2>' % E(t) + ''.join(card(l) for l in LM if l['group'] == g) for g, t in gr.items())
page += '<h2>Sources</h2><ul>' + ''.join('<li><code>%s</code> %s, %s, read %s</li>' % (k, src(k), E(s['kind']), s['read']) for k, s in SRC.items()) + '</ul></html>'
open(os.path.join(P, 'PETRA.html'), 'w').write(page)
print('%d landmarks, %d in the scene, %d in scenes of their own, %d of %d fields filled; %d models placed' % (len(LM), len(shown), len(outer), full, tot, len(M)))
