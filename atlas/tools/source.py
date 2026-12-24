#!/usr/bin/env python3
"""The cached pages (pull.py), for whoever writes a city. Set RESIM_CACHE to the cache folder, or it is ./cache

    source.py pages fez                 the cached pages that belong to one city
    source.py read "Fez, Morocco"       a page as plain text        (add  | head -c 20000  for a part)
    source.py find "Fez, Morocco" 1276  only the sentences with a word or a year
    source.py box "Bou Inania Madrasa"  its fact box: built, size, material
    source.py where fez                 for each building page of the city: metres and bearing from the city's centre
    source.py verify fez                every name, year and size in site/atlas/fez.json that its own sources do not contain"""
import json, math, os, re, sys, unicodedata, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import draft as d
CACHE = os.environ.get('RESIM_CACHE', 'cache'); SELF = os.path.join(d.R, 'site/atlas')
fold = lambda s: re.sub(r'[^a-z0-9]+', ' ', unicodedata.normalize('NFKD', s.replace('ı', 'i').replace('ø', 'o').replace('ł', 'l').replace('đ', 'd').replace("'", '').replace('ʿ', '').replace('ʾ', '').replace('’', '').replace('‘', '')).encode('ascii', 'ignore').decode().lower()).strip()
def files():
    T = {}
    for f in sorted(os.listdir(CACHE)):
        if f.endswith('.txt'):
            with open(os.path.join(CACHE, f), encoding='utf8') as h: T.setdefault(fold(h.readline().replace('_', ' ')), f)
    return T
def raw(title, T=None):
    T = T or files(); f = T.get(fold(title.replace('_', ' ')))
    return open(os.path.join(CACHE, f), encoding='utf8').read().partition('\n')[2] if f else None
def text(t):
    out = []
    for h, b in d.sections(d.plain(t)):
        if re.search(r'references|external links|further reading|bibliography|see also', h, re.I): continue
        b = [d.words(l) for l in b.split('\n') if l.strip() and l[:1] not in '|!{}']
        if any(b): out.append(('\n## ' + h if h else '') + '\n' + '\n'.join(x for x in b if x))
    return '\n'.join(out)
def box(t):
    i = t.find('{{Infobox'); i = t.find('{{infobox') if i < 0 else i
    if i < 0: return ''
    n = 0
    for m in re.finditer(r'\{\{|\}\}', t[i:]):
        n += 1 if m[0] == '{{' else -1
        if not n: t = t[i:i + m.end()]; break
    L = [d.words(re.sub(r'\{\{|\}\}', ' ', re.sub(r'<ref.*?</ref>|<ref[^>]*/>|<!--.*?-->', '', l, flags=re.S))) for l in re.sub(r'<ref.*?</ref>', '', t, flags=re.S).split('\n')]
    return '\n'.join(l for l in L if re.search(r'=\s*\S', l) and not re.search(r'image|map|caption|website|logo|pushpin|postal|timezone|utc|blank_|population_(?:density|rank|footnotes)', l.split('=')[0], re.I))
def way(a, b):
    k = 111195; y = (b[0] - a[0]) * k; x = ((b[1] - a[1] + 180) % 360 - 180) * k * math.cos(math.radians(a[0])); return round(math.hypot(x, y)), round(math.degrees(math.atan2(x, y))) % 360
def mine(i): return [f for f in sorted(os.listdir(CACHE)) if re.match(re.escape(i) + r'(\.|\+)', f)]
def verify(i):
    o = json.load(open(os.path.join(SELF, i + '.json'), encoding='utf8')); T = files(); P = {}; miss = []; whole = ''; own = set()
    for k, s in o['sources'].items():
        n = urllib.parse.unquote(s['url'].split('/wiki/')[-1]).replace('_', ' '); r = raw(n, T) if 'en.wikipedia.org' in s['url'] else None
        if s['title'].startswith('Rulers: '): own.add(k); r = ''
        if r is None: miss.append(f'source {k}: not in the cache: {s["url"]}'); r = ''
        P[k] = fold(r) + ' ' + re.sub(r'(\d),(\d)', r'\1\2', r); whole += P[k]
    pg = lambda src: ' '.join(P.get(k, '') for k in src or []) or whole
    has = lambda n, t: re.search(r'(?<!\d)' + re.escape(str(abs(n))) + r'(?!\d)', t)
    def name(n, t, w):
        q = [x for x in fold(n).split() if len(x) > 2 and x not in ('the', 'ibn', 'pope', 'king', 'emperor', 'sultan', 'and', 'of')]
        if q and not all(x in t for x in q): miss.append(f'{w}: "{n}" is not named so in {"its source" if t is not whole else "any source"}')
    for r in o['eras']:
        for k in ('leaders', 'known_people'):
            for p in r[k] or []:
                if own & set(p['src'] or []): continue
                t = pg(p['src']); w = f"{k} {r['years']}"; name(p['name'], t, w)
                for y in p.get('years') or []:
                    if not has(y, t): miss.append(f"{w}: {p['name']} year {y} is not in its source")
        for e in r.get('events', []):
            if not has(e['year'], pg(e.get('src'))): miss.append(f"event {e['year']}: the year is not in its source: {e['what'][:60]}")
        for c in r['people']['count'] or []:
            for n in {c['min'], c['max']} - {None}:
                if not has(n, whole) and not (n % 1000000 == 0 or n % 100000 == 0) : miss.append(f'people {c["year"]}: {n} is not in any source')
    for p in o['places']:
        t = pg((p['src'] or []) + (p['size'].get('src') or [])); name(p['name'], t, 'place'); L = []
        for k, v in p['size'].items():
            if k in ('text', 'src', 'model_plan') or v is None: continue
            for n in v if isinstance(v, list) else [v]:
                if not has(n, t) and not any(abs(float(x) * u - n) <= max(.06 * n, .05) for x in re.findall(r'(?<![\d.])\d+(?:\.\d+)?', t[:400000]) for u in (.3048,)): miss.append(f"place {p['name']}: size {k} {n} is not in its source")
        for y in p['years']:
            if y != 1900 and not has(y, t) and p['sure']['level'] == 'documented' and y not in o['years']: miss.append(f"place {p['name']}: year {y} is not in its source; correct it, or say in sure that it is an estimate")
        for c in p.get('changes', []):
            if not has(c['year'], t): miss.append(f"place {p['name']}: change {c['year']} is not in its source")
    return miss
def main():
    a, x = sys.argv[1], sys.argv[2:]
    if a == 'pages': [print(open(os.path.join(CACHE, f), encoding='utf8').readline().strip(), os.path.getsize(os.path.join(CACHE, f)) // 1024, 'KB', sep='\t') for f in mine(x[0])]
    elif a == 'verify': M = verify(x[0]); [print(m) for m in M]; print(x[0], len(M), 'to look at')
    elif a == 'where':
        F = mine(x[0]); c = None
        for f in F:
            n, _, t = open(os.path.join(CACHE, f), encoding='utf8').read().partition('\n'); at = d.where(t)
            if f == x[0] + '.txt': c = at or [float(d.ROSTER[x[0]][k]) for k in ('lat', 'lon')]; print('centre:', n, c); continue
            if '+b' in f and c: m = way(c, at) if at else None; print(n, f'{m[0]} m, bearing {m[1]}' if m and m[0] < 40000 else 'elsewhere: not a building of this city' if m else 'no position', sep='\t')
    else:
        t = raw(x[0])
        if t is None: sys.exit('not in the cache: ' + x[0])
        if a == 'read': print(text(t))
        elif a == 'box': print(box(t) or 'no fact box')
        elif a == 'find': [print('-', s) for l in text(t).split('\n') for s in re.split(d.ABB + r'(?<=[.;])\s+(?=[A-Z])', l) if re.search(x[1], s, re.I)]
if __name__ == '__main__':
    try: main()
    except BrokenPipeError: os._exit(0)
