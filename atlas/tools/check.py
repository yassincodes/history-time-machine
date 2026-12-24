#!/usr/bin/env python3
"""Accepts or refuses the city texts and counts the percentage. See atlas/README.md."""
import csv, json, os, re, sys
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); D = os.path.join(R, 'site/atlas')
ROSTER = {r['id']: r for r in csv.DictReader(open(os.path.join(R, 'atlas/roster.tsv'), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
SPAN = re.compile(r'(-?\d+) to (-?\d+)'); URL = re.compile(r'https?://[^\s|]+\.[^\s|]+$')
def nxt(y): return 1 if y == -1 else y + 1

def parse(t):
    d = {'head': {}, 'sec': {}}; sec = blk = None
    for n, l in enumerate(t.split('\n'), 1):
        l = l.rstrip()
        if not l: continue
        if l.startswith('### '):
            blk = {'title': l[4:], 'f': [], 'n': n}
            if sec is not None: d['sec'][sec].append(blk)
        elif l.startswith('## '): sec = l[3:]; d['sec'].setdefault(sec, []); blk = None
        elif l.startswith('# '): d['name'] = l[2:]
        elif sec is None:
            k, _, v = l.partition(': '); d['head'][k] = v
        elif blk is not None:
            k, _, v = l.partition(': '); blk['f'].append((k, v, n))
        else: d['sec'][sec].append(l)
    return d

def check(i, t):
    E = []; e = lambda *a: E.append(' '.join(map(str, a))); d = parse(t); H, S = d['head'], d['sec']; loose = 0
    if i not in ROSTER: e('id is not in roster.tsv')
    if H.get('id') != i: e('id line does not match the file name')
    if not d.get('name'): e('no name')
    try:
        la, lo = map(float, H.get('at', '').split(','))
        if i in ROSTER and (abs(la - float(ROSTER[i]['lat'])) > .6 or abs(lo - float(ROSTER[i]['lon'])) > .6): e('at: too far from the place in roster.tsv')
    except ValueError: e('at: needs latitude, longitude')
    m = SPAN.fullmatch(H.get('span', '')); a, b = map(int, m.groups()) if m else (0, 0)
    if not m or a >= b or b > 1900 or a == 0: e('span: needs first to last year, at most 1900')
    if 'scene' in H and not os.path.exists(os.path.join(R, 'site/cities', H['scene'] + '.json')): e('scene: no such scene')
    if re.search('[\u0590-\u06ff\u4e00-\u9fff]', t): e('English only')
    if re.search(r'\b(TODO|TBD|lorem|\?\?)', t): e('unfinished text')
    for s in ('Summary', 'Periods', 'Build', 'Open', 'Sources'):
        if not S.get(s): e('no', s)
    src = {}
    for l in S.get('Sources', []):
        k, _, v = (l if isinstance(l, str) else '').partition(': '); p = v.rsplit(' | ', 1)
        if not re.fullmatch(r's\d+', k) or len(p) != 2 or not URL.search(p[1]): e('bad source line:', str(l)[:60]); continue
        if k in src: e('source twice:', k)
        if p[1] in src.values(): e('same address twice:', p[1])
        src[k] = p[1]
    if len(src) < 2: e('needs two sources')
    used = set()
    def cite(v, w):
        nonlocal loose
        if v == 'all': loose += 1; return
        ks = (v or '').split()
        if not ks: e(w, 'has no src')
        for k in ks:
            if k not in src: e(w, 'names an unknown source', k)
            used.add(k)
    def fields(x, need, w, allowed):
        f = {}
        for k, v, n in x['f']:
            if k not in allowed: e('line', n, 'unknown field', k[:30]); continue
            if not v.strip(): e('line', n, k, 'is empty')
            if k == 'change': f.setdefault(k, []).append((v, n))
            elif k in f: e('line', n, k, 'twice')
            else: f[k] = v
        for k in need:
            if k not in f: e(w, 'has no', k)
        return f
    blocks = lambda s: [x for x in S.get(s, []) if isinstance(x, dict)]
    want = a
    for x in blocks('Periods'):
        m = re.fullmatch(r'(-?\d+) to (-?\d+): (.+)', x['title']); w = 'period ' + x['title'][:40]
        if not m: e(w, 'needs "year to year: title"'); continue
        p, q = int(m[1]), int(m[2])
        if p != want: e(w, 'should begin in', want)
        if q < p: e(w, 'ends before it begins')
        want = nxt(q); cite(fields(x, ('ruled by', 'people', 'look'), w, ('ruled by', 'people', 'look', 'src')).get('src'), w)
    if want != nxt(b): e('periods do not reach the end of the span')
    B = blocks('Build'); sized = 0; names = set()
    if len(B) < 4: e('needs four things to build')
    for x in B:
        w = 'building ' + x['title'][:40]
        if x['title'] in names: e(w, 'twice')
        names.add(x['title']); f = fields(x, ('stands', 'where', 'size', 'look', 'sure'), w, ('stands', 'where', 'size', 'look', 'change', 'sure', 'src')); cite(f.get('src'), w)
        m = SPAN.fullmatch(f.get('stands', ''))
        if not m: e(w, 'stands: needs year to year')
        elif int(m[1]) < a or int(m[2]) > b or int(m[1]) > int(m[2]): e(w, 'stands outside the span')
        sized += bool(re.search(r'\d', f.get('size', '')) and re.search(r'\b(m|meters|metres|hectares|km)\b', f.get('size', '')))
        if not re.match(r'(documented|partly|estimated)\b', f.get('sure', '')): e(w, 'sure: begins with documented, partly or estimated')
        for v, n in f.get('change', []):
            if not re.match(r'-?\d+: \S', v): e('line', n, 'change: needs "year: what"')
    if B and not sized: e('no building has a measured size')
    for x in blocks('Life'):
        w = 'life ' + x['title']; cite(fields(x, (), w, ('language', 'religion', 'money', 'food', 'work', 'src')).get('src'), w)
        if not SPAN.fullmatch(x['title']): e(w, 'needs year to year')
    for l in S.get('Events', []):
        m = re.fullmatch(r'- (about )?-?\d+: .+ \[((?:s\d+ ?)+|all)\]', l) if isinstance(l, str) else None
        if not m: e('bad event line:', str(l)[:60])
        else: cite(m[2], 'event ' + l[:30])
    if len([l for l in S.get('Open', []) if isinstance(l, str) and l.startswith('- ')]) < 2: e('needs two open questions')
    for k in src:
        if k not in used and not loose: e('source', k, 'is never used')
    if len(t.split()) < 350: e('too short:', len(t.split()), 'words')
    return E, {'id': i, 'name': d.get('name'), 'span': [a, b], 'scene': H.get('scene'), 'build': len(B), 'open': len([l for l in S.get('Open', []) if isinstance(l, str)]), 'loose': loose, 'words': len(t.split()), 'sources': len(src)}

def main():
    only = sys.argv[1:]; ok = []; bad = 0
    for f in sorted(os.listdir(D)):
        if not f.endswith('.txt') or only and f[:-4] not in only: continue
        E, x = check(f[:-4], open(os.path.join(D, f), encoding='utf8').read())
        if E: bad += 1; print('REFUSED', f); [print('   ', l) for l in (E if only else E[:6])]
        else:
            ok.append(x)
            if only: print('accepted', f, x)
    if only: sys.exit(bad > 0)
    reg = {}
    for r in ROSTER.values(): reg.setdefault(r['region'], [0, 0])[1] += 1
    for x in ok: x['region'] = ROSTER[x['id']]['region']; reg[x['region']][0] += 1
    pc = 100 * len(ok) / len(ROSTER)
    json.dump({'done': len(ok), 'total': len(ROSTER), 'regions': dict(sorted(reg.items())), 'cities': [{k: v for k, v in x.items() if v is not None} for x in ok]}, open(os.path.join(D, 'index.json'), 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    print(f"{len(ok)} of {len(ROSTER)} places accepted, {bad} refused: {pc:.1f}%"); print('#' * round(pc / 2.5) + '.' * (40 - round(pc / 2.5)))
    for k, (n, m) in sorted(reg.items()): print(f'  {k:30} {n:4} of {m}')
    print('  words', sum(x['words'] for x in ok), ' things to build', sum(x['build'] for x in ok), ' open questions', sum(x['open'] for x in ok), ' places still using src: all', sum(1 for x in ok if x['loose']))
    sys.exit(bad > 0)
main()
