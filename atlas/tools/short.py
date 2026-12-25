#!/usr/bin/env python3
"""The short way to write a city. A writer types lines, this makes the full file (and the city's network), mends what a script can mend,
and prints only what still needs a reader.    short.py <folder of short files> <folder for networks> <id> ...    (RESIM_CACHE as for source.py)
One fact a line, parts divided by " | ", an empty part is unknown. [2] at the end of a line = page 2 of your reading, none = page 1, the city's own.
  ABOUT one or two sentences                     OPEN a question nobody answers
  ERA 1100 1265 | what changed | who held it
Under an ERA:
  RULERS none      only when the state's rulers from the list do not fit here
  R name | title | from to | what they did here   a ruler: adds the deed to the one in the list, or is new
  P name | who | born died | what they did here   a person of the city
  E #12 | what happened                           the year and the source come from sentence #12. E #12 1207 | ... takes another year of that same sentence
  N #12 | 10000   or  N #12 | 8000-10000          people counted in the city
  LANG  REL  FOOD  CLOTHES  WORK  MONEY  text      "~" before the text: true of the region, not only the city
  LOOK what one would see                         HAS walls, market, harbour
Places, anywhere after the eras:
  B name | kind | from to (years, or #12 for the year of a sentence) | where | wide x deep x high in metres, "?" unknown | made of, made of | look | documented or partly or estimated: why | page title
  C #12 | what changed (of the place above)
Network, last:
  G name | kind                                   a group or state
  T name > rival > name | from to | what          H name | army, court | from to | what          W #12 | loser > winner | conquest | what"""
import json, os, re, sys, unicodedata, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import draft as d, source, check, net, finish, tidy
slug = lambda n: re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()).strip('-') or 'x'
PLAIN = set('coin coins silver gold copper bronze money trade local region regional with from then also later among under their other goods sold made early late many some used paid'.split())
LIFE = dict(LANG='language', REL='religion', FOOD='food', CLOTHES='clothes', WORK='work', MONEY='money')
def ys(t):
    n = [int(x) for x in re.findall(r'(?<![\d])-?\d+', t.replace('–', ' ').replace(' to ', ' ')) if int(x)]
    return None if not n else n[:2] if len(n) > 1 else [n[0], n[0]]
def life(t):
    t = t.strip().split()
    v = [int(x) if re.fullmatch(r'-?\d+', x) else None for x in t[:2]]
    return v if len(v) == 2 and None not in v and v[0] <= v[1] else None
def expand(i, text, T):
    PAGES = source.fold(' '.join(open(os.path.join(source.CACHE, f), encoding='utf8').read() for f in source.mine(i)))   # to see that a word was not written from memory
    r = d.ROSTER[i]; bad = []; page = open(os.path.join(source.CACHE, i + '.txt'), encoding='utf8').readline().strip().replace('_', ' ')
    url = lambda t: 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(t.replace(' ', '_'), safe='(),_')
    S = {'s1': {'title': page + ' (Wikipedia)', 'url': url(page)}}
    q = os.path.join(source.CACHE, 'facts', i + '.json'); K = json.load(open(q, encoding='utf8')) if os.path.exists(q) else {'pages': {}, 'facts': {}}
    if not re.search(r'^SRC ', text, re.M): S.update({f's{k}': {'title': t + ' (Wikipedia)', 'url': url(t)} for t, k in K['pages'].items() if k > 1})
    def num(l, w):
        """#12 -> the year and page of that sentence"""
        m = re.match(r'#(\d+)(?: +(-?\d+))? *\|', l)
        if not m: return l
        y, about, cen, p, t = K['facts'][m[1]]; rest = l[m.end():].strip()
        if m[2] and int(m[2]) != y:
            if re.search(r'(?<!\d)' + m[2].lstrip('-') + r'(?!\d)', t): y = int(m[2]); about = False; cen = ''
            else: bad.append(f'#{m[1]} does not say {m[2]}, so {y} was taken: {t[:90]}')
        if w in 'EC' and cen and 'century' not in rest: rest = f'In the {cen}: ' + rest
        elif w in 'EC' and about and not re.search(r'\b(?:about|around|century)\b', rest, re.I): rest = f"About {abs(y)}{' BC' if y < 0 else ''}: " + rest
        return f'{y} | {rest}' + ('' if re.search(r'\[[\d, ]+\]$', rest) else f' [{p}]')
    o = {'id': i, 'name': r['name'], 'at': [float(r['lat']), float(r['lon'])], 'years': None, 'about': '', 'eras': [], 'places': [], 'open': [], 'sources': S}
    N = {'people': {}, 'groups': {}, 'power': [], 'ties': [], 'turns': []}; era = place = None; made = {}; known = {}
    def src(l):
        m = re.search(r'\s*\[([s\d, ]+)\]\s*$', l); c = ['s' + x for x in re.findall(r'\d+', m[1])] if m else ['s1']
        ok = [x for x in c if x in S]; ok == c or bad.append('no SRC line for ' + l[-60:]); return (l[:m.start()] if m else l), ok or ['s1']
    def who(n):
        n = n.strip(); f = source.fold(n)
        if f in made: return made[f]
        hit = next((k for k in known if f == k or f in k.split(' / ')[0]), None); k = slug(n); made[f] = k
        N['people'][k] = {'name': known[hit][0] if hit else n, 'life': known[hit][1] if hit else None, 'page': known[hit][2] if hit else page}; return k
    for raw in sorted(text.split('\n'), key=lambda l: not l.startswith('G ')):   # groups first, so a tie may name one that is written lower down
        l = raw.strip()
        if not l or l[0] in '#`': continue
        w, _, rest = l.partition(' ')
        try: rest = num(rest, w)
        except KeyError: bad.append('no sentence with that number: ' + l[:70]); continue
        rest, c = src(rest) if w not in ('SRC', 'OPEN', 'ABOUT') else (rest, ['s1']); f = [x.strip() for x in rest.split('|')]; g = lambda n: (f[n] if len(f) > n and f[n] not in ('', '?', '-', 'null') else None)
        try:
            if w == 'ABOUT': o['about'] = rest
            elif w == 'OPEN': o['open'].append(rest)
            elif w == 'SRC':
                t = g(1)
                if source.raw(t, T) is None: bad.append('page not in the cache: ' + t)
                S['s' + g(0).strip('s ')] = {'title': t + ' (Wikipedia)', 'url': url(t)}
            elif w == 'ERA':
                era = {'years': ys(f[0]), 'title': g(1), 'state': g(2), 'leaders': 'auto', 'did': {}, 'known_people': None, 'people': dict({'count': None}, **{k: None for k in LIFE.values()}, src=[]), 'city': {'look': None, 'has': None, 'area_km2': None}, 'standing': [], 'events': [], 'src': c}; era['_new'] = []; o['eras'].append(era)
            elif w == 'RULERS':
                if era: era['leaders'] = None
            elif w == 'R': era['_new'].append({'name': f[0], 'title': g(1) or 'ruler', 'years': life(g(2) or ''), 'did': [g(3)] if g(3) else None, 'src': c}); known[source.fold(f[0])] = (f[0], None, S[c[0]]['title'][:-12])
            elif w == 'P': era['known_people'] = (era['known_people'] or []) + [{'name': f[0], 'title': g(1) or 'known here', 'years': life(g(2) or ''), 'did': g(3) or g(1), 'src': c}]; known[source.fold(f[0])] = (f[0], life(g(2) or ''), S[c[0]]['title'][:-12])
            elif w == 'E': era['events'].append({'year': ys(f[0])[0], 'what': g(1), 'src': c})
            elif w == 'N':
                q = [int(x.replace(',', '')) for x in re.findall(r'\d[\d,]*', f[1])]; era['people']['count'] = (era['people']['count'] or []) + [{'min': min(q), 'max': max(q), 'year': ys(f[0])[0]}]; era['people']['src'] += c
            elif w in LIFE:
                t = rest.strip()
                if t in ('', '?', '-', 'null'): continue
                if '~' in t and w in ('MONEY', 'FOOD', 'CLOTHES') and not any(k.rstrip('s') in PAGES for k in re.findall(r'[a-z]{4,}', source.fold(t)) if k not in PLAIN): bad.append(f'{w} {t}: no word of it is on the pages, left out'); continue
                if '~' in t: t = ' '.join(t.replace('~', ' ').split()); era['people'].setdefault('wider', []).append(LIFE[w])
                era['people'][LIFE[w]] = t; era['people']['src'] += c
            elif w == 'LOOK': era['city']['look'] = rest
            elif w == 'HAS': era['city']['has'] = [x.strip() for x in rest.split(',') if x.strip()] or None
            elif w == 'B':
                if len(f) > 2: f[2] = re.sub(r'#(\d+)', lambda m: str(K['facts'][m[1]][0]), f[2])
                z = [float(x) if re.fullmatch(r'[\d.]+', x.strip()) else None for x in re.split(r'[x×]', g(4) or '')]; z = [int(x) if x and x == int(x) else x for x in (z + [None] * 3)[:3]]; v = (g(7) or 'partly: from the page named').split(':', 1)
                k = slug(f[0]); 
                while k in [p['id'] for p in o['places']]: k += '-2'
                place = {'id': k, 'name': f[0], 'kind': g(1), 'years': (lambda y: y and ([y[0], 1900] if y[0] == y[1] else y))(ys(g(2) or '')), 'where': {'text': g(3) or 'in the city', 'near': None, 'metres': None, 'bearing': None}, 'size': dict(zip(('width', 'depth', 'height'), z), text=None if re.fullmatch(r'[\s\d.x×?]*', g(4) or '') else g(4)), 'made_of': [x.strip() for x in (g(5) or '').split(',') if x.strip(' ?-')] or None, 'look': g(6), 'changes': [], 'sure': {'level': v[0].strip().lower(), 'why': (v[1] if len(v) > 1 else '').strip() or 'from the page named'}, 'src': c}
                if g(8): place['page'] = g(8)
                o['places'].append(place)
            elif w == 'C': place['changes'].append({'year': ys(f[0])[0], 'what': g(1), 'src': c})
            elif w == 'G': made[source.fold(f[0])] = slug(f[0]); N['groups'][slug(f[0])] = {'name': f[0], 'kind': g(1) or 'group', 'page': S[c[0]]['title'][:-12]}
            elif w == 'T': a, t, b = [x.strip() for x in f[0].split('>')]; N['ties'].append({'from': who(a), 'tie': t, 'to': who(b), 'years': ys(g(1) or ''), 'what': g(2), 'sure': 'accepted', 'page': S[c[0]]['title'][:-12]})
            elif w == 'H': N['power'].append({'who': who(f[0]), 'holds': [x.strip() for x in f[1].split(',')], 'years': ys(g(2) or ''), 'what': g(3) or f[1], 'page': S[c[0]]['title'][:-12]})
            elif w == 'W': a, b = [x.strip() for x in f[1].split('>')]; N['turns'].append({'year': ys(f[0])[0], 'from': who(a), 'to': who(b), 'how': g(2), 'what': g(3) or '', 'page': S[c[0]]['title'][:-12]})
            else: bad.append('line not understood: ' + l[:80])
        except (IndexError, TypeError, ValueError, KeyError, AttributeError) as x: bad.append(f'line not understood ({type(x).__name__}): ' + l[:90])
    if not o['eras'] or any(not e['years'] for e in o['eras']): return o, N, bad + ['an ERA has no years']
    # mending: eras without gaps, events and people in their own era, places inside the city's years, only used sources
    L = o['eras']; L.sort(key=lambda e: e['years'][0]); prev = lambda y: y - 1 if y != 1 else -1
    for a, b in zip(L, L[1:]): a['years'][1] = prev(b['years'][0])
    o['years'] = [L[0]['years'][0], min(L[-1]['years'][1], 1900)]; L[-1]['years'][1] = o['years'][1]; lo, hi = o['years']
    inside = lambda y: next((e for e in L if e['years'][0] <= y <= e['years'][1]), None)
    for e in L:
        for v in e['events'][:]:
            t = inside(v['year'])
            if t is not e:
                e['events'].remove(v)
                if t: t['events'].append(v)
                else: bad.append(f"event {v['year']} is outside {o['years']}: {v['what'][:50]}")
        for p in e['known_people'] or []:
            if p['years'] and (p['years'][0] > e['years'][1] or p['years'][1] < e['years'][0]): bad.append(f"{p['name']} {p['years']} did not live in the era {e['years']}")
        e['people']['src'] = list(dict.fromkeys(e['people']['src'])) or None
        if not e['people']['src']: del e['people']['src']
    for e in L: e['events'].sort(key=lambda v: v['year'])
    for p in o['places'][:]:
        if not p['years'] or p['years'][0] > hi or p['years'][1] < lo: bad.append('place without years in the city\'s time, left out: ' + p['name']); o['places'].remove(p); continue
        if p['years'][1] < hi and not re.search(r'destroy|demolish|ruin|lost|burn|pulled|razed|abandon|replaced|until|gone|remains', json.dumps(p), re.I): bad.append(f"{p['name']} ends in {p['years'][1]}: is that when building ended? The second year is when it was gone, {hi} if it still stood")
        p['years'] = [max(lo, p['years'][0]), min(hi, max(p['years']))]
    if not any(v for p in o['places'] for k, v in p['size'].items() if k != 'text') and not any('size' in q.lower() for q in o['open']): o['open'].append('What was the size of the main buildings? The pages read give none.')
    # rulers: the state's list, plus what the writer adds
    ST = d.states(float(r['lat']), float(r['lon']), r['country'])
    for e in L:
        new = e.pop('_new'); a, b = e['years']; auto = e['leaders'] == 'auto'
        names = [source.fold(n) for s in ST if s['years'][0] <= b and s['years'][1] >= a for n, t, p, q in s['rulers'] or [] if (p or a) <= b and (q or b) >= a] if auto else []
        own = []
        for p in new:
            h = [n for n in names if source.fold(p['name']) in n or n in source.fold(p['name'])]
            if h and p['did']: e['did'][p['name'] if source.fold(p['name']) in h[0] else h[0]] = [p['did'], p['src']]
            elif not h:
                if p['years'] and (p['years'][0] > b or p['years'][1] < a): p['years'] = None
                own.append(p)
        e['_own'] = own
        if e['state'] in (None, 'auto'): e['state'] = ', '.join(dict.fromkeys(s['state'] for s in ST if s['years'][0] <= b and s['years'][1] >= a)) or None
    return o, N, bad
def clean(o):
    for e in o['eras']:
        own = e.pop('_own', [])
        if own: e['leaders'] = sorted((e['leaders'] or []) + own, key=lambda p: (p['years'] or [e['years'][0]])[0])
    t = set(re.findall(r'"(s\d+)"', json.dumps([o['eras'], o['places']]))); o['sources'] = {k: v for k, v in o['sources'].items() if k in t}
def network(N):
    u = {x[k] for q, ks in (('ties', ('from', 'to')), ('turns', ('from', 'to'))) for x in N[q] for k in ks}
    N['power'] = [p for p in N['power'] if p['who'] in u]
    for k in ('people', 'groups'): N[k] = {a: b for a, b in N[k].items() if a in u}
    return N
if __name__ == '__main__':
    A, B = sys.argv[1:3]; T = source.files()
    for i in sys.argv[3:]:
        f = os.path.join(d.R, 'site/atlas', i + '.json'); o, N, bad = expand(i, open(os.path.join(A, i + '.txt'), encoding='utf8').read(), T)
        if o['years'] is None: print(f'== {i}: NOT MADE', *bad, sep='\n  '); continue
        json.dump(o, open(f, 'w', encoding='utf8'), ensure_ascii=False); note = finish.finish(i); o = json.load(open(f, encoding='utf8')); clean(o); save = lambda: open(f, 'w', encoding='utf8').write(finish.dump(o) + '\n'); save(); tidy.run(i, True); o = json.load(open(f, encoding='utf8')); clean(o); save()
        bad += [n for n in note if 'no position' not in n]; json.dump(network(N), open(os.path.join(B, i + '.json'), 'w', encoding='utf8'), ensure_ascii=False)
        try: E, _ = check.check(i, o)
        except Exception as x: E = [repr(x)]
        V = source.verify(i) or []; q = os.popen(f'{sys.executable} {os.path.dirname(os.path.abspath(__file__))}/net.py --try {os.path.join(B, i + ".json")}').read()
        print(f'== {i}:', 'ACCEPTED' if not E else 'REFUSED'); [print('  must fix:', x[:200]) for x in E]; [print('  look at:', x[:170]) for x in bad + V[:14]]; 'is good' in q or print('  network:', ' '.join(q.split())[:600])
