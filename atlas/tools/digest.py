#!/usr/bin/env python3
"""The cheap way to read a city: digest.py amman   (set RESIM_CACHE as for source.py)
Prints only what a writer needs from the cached pages: the sentences with a year or century up to 1900, the ones about daily life, the states that held
the city, and for each building its fact box, distance and best sentences. Quoted text of Wikipedia: read it, do not copy it. Lines keep the page's headings."""
import os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import draft as d, source as s
SKIP = re.compile(r'climate|geography|sport|transport|infrastructure|education|twin|sister|media|health|notable|government|administrat|districts|neighbo|tourism|geology|flora|environment|weather|film|music|hotel|airport|econom.*(?:today|modern)|20th|21st|contemporary|modern era|since 19|recent|in popular|gallery|current|parks|universit|international|naming rights', re.I)
AGE = re.compile(r'(?<![\d,.])(?:[1-9]\d{2}|1[0-8]\d{2}|1900)(?![\d,]|\.\d|\s*(?:km|m\b|mm|metre|meter|feet|ft|people|inhabitants))|\b(?:BC|BCE|CE|AD)\b|\d(?:st|nd|rd|th)[ -](?:century|millennium)', re.I)
LIFE = re.compile(r'\b(?:population|inhabitants|language|spoke|religio|food|bread|wine|dish|cuisine|cloth|dress|wore|silk|wool|cotton|leather|weav|market|bazaar|caravan|merchant|craft|artisan|coin|currency|slave|farm|orchard|canal|aqueduct|wall|gate|street|houses|brick|stone|timber|adobe|marble)', re.I)
LATE = re.compile(r'\b(?:19[0-9]{2}|20[0-2]\d)\b(?<!1900)')
DAY = re.compile(r'\b(?:language|spoke|spoken|religio|christian|muslim|jew|buddhis|hindu|pagan|temple|food|bread|wheat|barley|rice|wine|fish|meat|fruit|dish|tea|cloth|clothes|clothing|dress|wore|robe|turban|silk|wool|cotton|leather|weav|merchant|craft|artisan|potter|smith|farm|orchard|coin|dirham|dinar|currency|slave|inhabitants|households|houses)', re.I)
WHO = re.compile(r'\b(?:born|died|poet|scholar|philosopher|writer|painter|architect|physician|historian|geographer|travell?er|astronomer|theologian|jurist|saint|bishop|governor|founder|merchant|general|visited|lived|taught|wrote|described|commissioned|ordered|built by|founded by)\b', re.I)
NAME = re.compile(r'(?<![.\n] )(?<!^)\b[A-Z][a-z]+(?:[ -](?:al-|ibn |van |de |of |bin )?[A-Z][a-z]+)+')
OLDIE = re.compile(r'histor|antiq|ancient|medieval|roman|greek|islamic|ottoman|colonial|period|dynast|empire|demograph|religio|econom|cuisine|culture|notable|people|architect', re.I)
SIZE = re.compile(r'\d\s*(?:m|metres?|meters?|ft|feet|cm|km|hectares?|acres?)\b', re.I)
SHORT = 10
def cuts(b): return [x.strip() for l in b.split('\n') for x in re.split(d.ABB + r'(?<=[.;])\s+(?=[A-Z])', l) if x.strip()]
def good(x, late_ok=False):
    a = LATE.sub('', x); n = 2 * len(AGE.findall(a)) + len(LIFE.findall(x)) + (2 if SIZE.search(x) else 0)
    return 0 if LATE.search(x) and not (late_ok or AGE.search(a)) else n
def pick(t, room, seen, late_ok=False):
    rows = []; head = ''
    for l in t.split('\n'):
        if l.startswith('## '): head = l[3:]; continue
        if SKIP.search(head): continue
        for x in cuts(l):
            k = s.fold(x)[:90]; n = good(x, late_ok)
            if n and len(x) > 25 and k not in seen: seen.add(k); rows.append([len(rows), n + (1 if re.search('histor|ancient|period|dynast|empire|rule', head, re.I) else 0), head, x[:420]])
    keep = set(); used = 0
    for r in sorted(rows, key=lambda r: (-r[1], r[0])):
        if used + len(r[3]) > room: continue
        used += len(r[3]); keep.add(r[0])
    out = []; last = None
    for n, _, h, x in rows:
        if n not in keep: continue
        if h != last: out.append('[' + h.split(' / ')[-1] + ']'); last = h
        out.append(x)
    return '\n'.join(out)
def digest(i):
    F = s.mine(i); seen = set(); at = None; T = s.files(); far = []
    o, _ = d.draft(i, s.CACHE)
    print('STATES (rulers are filled in by "leaders": "auto")'); [print(' ', x['years'], x['state']) for x in (o or {}).get('states') or []]
    top = lambda f: open(os.path.join(s.CACHE, f), encoding='utf8').readline().strip().replace('_', ' ')
    main = list({top(f): f for f in F if '+b' not in f and f != i + '.txt'}.values()); first = top(i + '.txt'); main = [i + '.txt'] + [f for f in main if top(f) != first]
    for f in sorted(main, key=lambda f: ('timeline' in f, 'history' not in f)):
        n, _, r = open(os.path.join(s.CACHE, f), encoding='utf8').read().partition('\n'); n = n.replace('_', ' ')
        if f == i + '.txt': at = d.where(r)
        t = pick(s.text(r), SHORT * (8500 if 'history' in f else 3000 if 'timeline' in f else 6500) // 10, seen)
        if t: print(f'\n=== PAGE "{n}"\n' + t)
    for title, want, room in (('DAILY LIFE: language, religion, food, clothes, work, money, numbers', DAY, 2400 * SHORT // 10), ('PEOPLE of the city (candidates for known_people; some sentences repeat)', WHO, 2200 * SHORT // 10)):
        rows = []; had = set()
        for f in main:
            n, _, r = open(os.path.join(s.CACHE, f), encoding='utf8').read().partition('\n'); head = ''
            for l in s.text(r).split('\n'):
                if l.startswith('## '): head = l[3:]; continue
                for x in cuts(l):
                    k = s.fold(x)[:90]; old = AGE.search(LATE.sub('', x))
                    if k in seen and want is not WHO or LATE.search(x) or len(x) < 30 or not (old or OLDIE.search(head)) or re.search(r'20th|21st|contemporary|modern|sport|\b(?:is|are) (?:a|the|home|one|located|currently)\b', head + x) or want is WHO and not (old and NAME.search(x)): continue
                    v = len(set(m.lower() for m in want.findall(x))) + (1 if old else 0)
                    if want.search(x) and k not in had: had.add(k); rows.append((v, len(rows), n.replace('_', ' '), x[:380], k))
        used = 0; keep = []
        for q in sorted(rows, key=lambda q: (-q[0], q[1])):
            if used + len(q[3]) < room: used += len(q[3]); keep.append(q); seen.add(q[4])
        if keep: print(f'\n=== {title}'); [print(f'({q[2]}) {q[3]}') for q in sorted(keep, key=lambda q: q[1])]
    at = at or [float(d.ROSTER[i][k]) for k in ('lat', 'lon')]
    shown = 0
    for f in F:
        if '+b' not in f or shown >= 8: continue
        n, _, r = open(os.path.join(s.CACHE, f), encoding='utf8').read().partition('\n'); n = n.replace('_', ' '); w = d.where(r); m = s.way(at, w) if w else None
        if m and m[0] > 40000: continue
        t = pick(s.text(r), 700, seen, True)
        if not AGE.search(LATE.sub('', t + s.box(r))): continue   # nothing on it before 1900
        shown += 1; print(f'\n=== PLACE "{n}"' + (f' {m[0]} m from the center' if m else '') + '\n' + '\n'.join(s.box(r).split('\n')[:14])[:420] + '\n' + t)
    if shown < 4:   # an old site: its buildings are described on its own page, often without a year
        rows = []; used = 0
        for f in main:
            n, _, r = open(os.path.join(s.CACHE, f), encoding='utf8').read().partition('\n'); head = ''
            for l in s.text(r).split('\n'):
                if l.startswith('## '): head = l[3:]; continue
                for x in cuts(l):
                    if 40 < len(x) and s.fold(x)[:90] not in seen and re.search(r'\b(?:temple|palace|wall|gate|ziggurat|tomb|house|court|room|precinct|mosque|church|theatre|sanctuary|pyramid|platform|street|canal|citadel|tower|hall|bath|fresco|brick|stone|stupa|shrine|pottery|tablet)s?\b', x, re.I) and not re.search(r'UNESCO|museum|tourist|visitor', x):
                        rows.append((2 * bool(SIZE.search(x)) + len(set(re.findall(r'temple|palace|wall|gate|ziggurat|tomb|house|court|precinct|mosque|theatre|citadel|brick|stone|plaster|painted|column|roof', x, re.I))) - 2 * bool(re.search(r'excavat|expedition|archaeologist|season', x)), len(rows), n.replace('_', ' '), x[:340]))
        keep = []
        for q in sorted(rows, key=lambda q: (-q[0], q[1])):
            if used + len(q[3]) < 4500: used += len(q[3]); keep.append(q)
        if keep: print('\n=== REMAINS: what stood here (places can come from this)'); [print(f'({q[2]}) {q[3]}') for q in sorted(keep, key=lambda q: q[1])]
if __name__ == '__main__': digest(sys.argv[1])
