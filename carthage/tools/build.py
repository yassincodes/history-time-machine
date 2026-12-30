#!/usr/bin/env python3
"""Carthage: builds the document from data/ and checks it.
  python3 carthage/tools/build.py          write carthage.json and the pages in doc/
  python3 carthage/tools/build.py count    how many landmarks are finished
Every fact names a page and a few words of it; this program takes the whole sentence from the
saved page itself, so a quoted sentence can only be one that is really there."""
import json, math, os, re, sys, glob
from urllib.parse import quote
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
NOT = 'Looked and did not find'
ERAS = [('P', 'Punic', 'punic'), ('R', 'Roman', 'roman'), ('B', 'Christian, Vandal and Byzantine', 'christian'), ('I', 'Islamic, to 1881', 'islamic'), ('M', 'Modern', 'modern')]
FIELDS = [('start', 'Building began'), ('end', 'Building finished'), ('change', 'Changes and repairs'), ('ruin', 'Ruin'), ('before', 'What was there before'), ('after', 'What came after'),
          ('desc', 'Description'), ('area', 'Area'), ('length', 'Length'), ('width', 'Width'), ('height', 'Height'), ('size', 'Other sizes'), ('count', 'Counts'), ('material', 'Materials'), ('color', 'Colours'), ('today', 'Left today')]
KINDS = {k: k for k in 'quarter wall gate port square civic temple tophet house street workshop water cemetery siege palace theatre bath circus aqueduct church fort mosque museum station park'.split()}
SURV = {'yes': 'still there', 'part': 'partly there', 'no': 'gone', '?': 'not known'}
errs = []
def lines(f):
    for n, l in enumerate(open(R + 'data/' + f, encoding='utf8'), 1):
        l = l.rstrip('\n')
        if l.strip() and not l.startswith('#'): yield n, l
PG = dict(l.split('=', 1) for _, l in lines('pages.txt'))
REV = {f'{a}/{b}': c for a, b, c in (l.rstrip('\n').split('\t') for l in open(R + 'pages/index.tsv', encoding='utf8'))}
WD = json.load(open(R + 'pages/wikidata.json', encoding='utf8'))
_t = {}
def page(k):
    p = PG[k]
    if p not in _t: _t[p] = open(R + f'pages/{p}.txt', encoding='utf8').read()
    return p, _t[p]
WEB = dict(l.rstrip('\n').split('\t') for l in open(R + 'pages/web.tsv', encoding='utf8'))
def url(p):
    if p in WEB: return WEB[p]
    l, t = p.split('/', 1); r = REV.get(p); q = quote(t.replace(' ', '_'), safe="_(),'")
    return f'https://{l}.wikipedia.org/w/index.php?title={q}&oldid={r}' if r else f'https://{l}.wikipedia.org/wiki/{q}'
END = re.compile(r'(?<!\bav)(?<!\bapr)(?<!\bSt)(?<!\bc)(?<!\bca)(?<!\bno)(?<!\bp)(?<!\s[A-Z])[.!?؟](?:["”»)]| »)?\s+(?=[A-ZÀ-Ý«“"(\[*\u0600-\u06ff])|\n')
def sentence(k, frag, where):
    if k == 'W':
        if frag not in WD: errs.append(f'{where}: no {frag}'); return None
        n = WD[frag]['names']; pos = WD[frag]['pos']
        return dict(url=f'https://www.wikidata.org/wiki/{frag}', page='Wikidata ' + frag, quote=f"{n.get('en') or n.get('fr')}: coordinate location {pos[0][0]}, {pos[0][1]}" + ''.join(f'; area {a}' + ({'Q35852': ' ha', 'Q25343': ' m²'}.get(u, ' ' + u)) for a, u in WD[frag]['area']))
    if k not in PG: errs.append(f'{where}: no page key {k}'); return None
    p, t = page(k); i = t.find(frag)
    if i < 0: errs.append(f'{where}: not in {p}: {frag}'); return None
    a = 0; b = len(t)
    for m in END.finditer(t):
        if m.end() <= i: a = m.end()
        elif m.start() >= i + len(frag) - 1: b = m.end(); break
    return dict(url=url(p), page=p, quote=t[a:b].strip())
def place(s, where):
    s = s.strip()
    if s == '?': return None
    if s.startswith('near '): return dict(near=s[5:])
    if s[0] == 'Q':
        if s not in WD: errs.append(f'{where}: no {s}'); return None
        la, lo = WD[s]['pos'][0]; return dict(lat=la, lon=lo, q=s, **sentence('W', s, where))
    c, k = s.split('@'); la, lo = map(float, c.split(',')); p = PG[k.strip()]
    return dict(lat=la, lon=lo, url=url(p), page=p, quote='Table of coordinates on the page' if k.strip() == 'S' else 'Coordinates')
def load():
    L = {}
    for n, l in lines('list.txt'):
        c = [x.strip() for x in l.split('|')]; w = f'list.txt:{n}'
        if len(c) != 8: errs.append(f'{w}: {len(c)} columns'); continue
        i, kind, en, ar, fr, surv, pl, pr = c
        if i in L: errs.append(f'{w}: {i} twice')
        if kind not in KINDS: errs.append(f'{w}: kind {kind}')
        if surv not in SURV: errs.append(f'{w}: remains {surv}')
        k, f = pr.split('~', 1); P = place(pl, w)
        L[i] = dict(id=i, kind=kind, names=dict(en=en, ar=ar, fr=fr), remains=surv, place=P, proof=sentence(k, f, w), done=False, imagined=None, facts=[])
        if P and P.get('q'): L[i]['wikidata'] = P['q']
    for i, x in L.items():
        n = (x['place'] or {}).get('near')
        if n and n not in L: errs.append(f'{i}: near {n}?')
    F = dict(FIELDS)
    for f in sorted(glob.glob(R + 'data/facts-*.txt')):
        cur = None; f = os.path.basename(f)
        for n, l in lines(f):
            w = f'{f}:{n}'; m = re.match(r'\[(\w+)\]\s*(Q\d+)?\s*(done)?$', l)
            if m:
                cur = L.get(m.group(1))
                if not cur: errs.append(f'{w}: {l}'); continue
                if m.group(2): cur['wikidata'] = m.group(2)
                cur['done'] = bool(m.group(3)); continue
            k, _, r = l.partition(':'); k = k.strip()
            if k == 'name':
                lang, v, pk, fr = [x.strip() for x in r.split('~', 3)]; s = sentence(pk, fr, w)
                if s: cur.setdefault('morenames', []).append(dict(lang=lang, name=v, **s))
                continue
            if k not in F: errs.append(f'{w}: field {k}'); continue
            p = [x.strip() for x in r.split('~')]
            if len(p) < 3 or len(p) % 2 == 0: errs.append(f'{w}: need value ~ page ~ words, and more pairs of page ~ words if one sentence is not enough'); continue
            s = [sentence(a, b, w) for a, b in zip(p[1::2], p[2::2])]
            if all(s): cur['facts'].append(dict(field=k, value=p[0], **s[0], **({'also': s[1:]} if s[1:] else {})))
    if os.path.exists(R + 'data/models.txt'):
        for n, l in lines('models.txt'):
            i, _, r = l.partition(':')
            if i.strip() not in L: errs.append(f'models.txt:{n}: {i}')
            else: L[i.strip()]['imagined'] = r.strip()
    for n, l in lines('choices.txt'):
        i, _, r = l.partition(':')
        if i.strip() not in L: errs.append(f'choices.txt:{n}: {i}')
        else: L[i.strip()]['choice'] = (L[i.strip()].get('choice', '') + ' ' + r.strip()).strip()
    for x in L.values():
        if x.get('wikidata'): x['wdnames'] = WD.get(x['wikidata'], {}).get('names', {})
        for f in x['facts']: f.update(read(f['field'], f['value']))
    drawn(L); around(L)
    return L
RULE = '> **This document is the standard.** Whoever builds or changes something in Carthage starts here. A fact changes in the document first, with its source, and only then in the 3D.'
ABOUT = dict(
    rule='This document is the standard for the 3D and for any agent. A fact changes here first, with its source, and only then in the 3D.',
    unknown='A field with no fact was looked for and not found. Do not fill it from memory.',
    conflict='Several facts under one field are all kept. They may differ.',
    fact='field, value (English), quote (exact words of the source, in its own language), page, url. also: more sentences, when the value stands on more than one. numbers: value (or from and to), unit. years: from and to, BC is negative; only to = before it, only from = after it. precision: exact = the source gives it plainly, approximate = the source says about or gives a range, inferred = the source itself calls it a guess or an estimate, or says it seems so.',
    place='lat, lon (WGS84); or near = id of the landmark the source puts it beside; or null = not known.',
    choice='Where the facts of a landmark differ: which of them the 3D follows, and why. Build with this one unless you have a better source.',
    missing='Fields for which the sources we read give nothing, so whatever stands in the 3D there is imagined. place = no coordinates of its own.',
    front_from='Where the direction in model comes from: source = a source gives it; map = measured on the map of today; ground = it follows the fall of the ground; imagined = nobody gives it. Not there when nothing is drawn.',
    far='In place: the point of the source and the place in the 3D are more than 25 metres apart. A point in a table can be a label or an entrance, not the centre.',
    size='In model, metres. w = along the front, d = front to back, h = height of the walls or columns as the model needs it (not the top of the roof), r = radius (for the sheds: the line of their open fronts, for the round harbour: the back of the colonnade), ri = radius of the inner ring, len = length of one shed, nw = width of the middle aisle, ap = radius of the apse, court = depth of the court in front, w0 d0 aw ad = inner sizes. For the whole drawn size use built. No size = the drawing has one fixed form: use built and parts.',
    built='In model, measured in the finished 3D, metres. from = year, ground = height of the ground above the sea, across = along the front, deep = front to back, tall = from the ground to the highest point. Trees are not counted in tall. This is what is drawn, with stairs, courts and scaffolds, and much of it is imagined; it is not a fact. It can be larger than the size a source gives, because the source measures the building alone.',
    parts='In model, the parts of a large building when it is complete, as drawn. across, deep, bottom and top in metres (bottom and top from the ground of the building, so below 0 is a foundation or a slope). right and forward = where the middle of the part lies, from the middle of the building, for someone who stands in front and looks at it: right hand, and towards the front. lat, lon = the same point on the earth. of = the landmark that this part is. The place and size of a part are facts only where a fact or imagined says so.',
    part_of='In model: this landmark is a part of the drawing of another one. Its own piece is in parts; built is that of the whole.',
    with_='with = landmarks drawn together with this one, in one drawing.',
    neighbours='Landmarks with a drawing of their own within 200 metres, nearest first: distance between the middles, bearing from this one, and the years in which both are there. Streets, houses and walls are not in the list.',
    ground='Heights of the ground are those of the height map of today. No source gives the ancient ground, except where a fact says so.',
    words='In years, early and late in a century mean its first and last third (33 years), and middle the third between them. The value keeps the words of the source.',
    see='A landmark can need another one: P11 to P14 are one harbour, P24 and P25 stand on P06, R53 to R55 stand on the island of P12, I13 and M01 stand on P06. with and neighbours give the rest.',
    model='How the 3D shows it now. lat, lon = the middle of the drawing (built), front = compass bearing the front faces in degrees, size and built = metres, periods = state in each span of years (from is included, to is not). These follow the facts where there are facts. All the rest is imagined, and imagined says what.',
    drawn_as='Drawn as part of the streets, houses, walls or water in site/cities/<scene>.json, not as one building.',
    states='build = being built, whole, changed, ruin. Before the first and after the last period it is not there. changed = still in use, but not as first built. note = what is different in that period. A ruin is drawn as low walls, stumps and rubble at the old size.',
    turns='Years are drawn as whole years. The fall of the city is 146 BC: what was destroyed then is whole or burning in the year -146 and gone or a ruin from -145. The temple P24 burns in -146 itself, and the workshops stop in that year. There was no year 0: 0 in model stands for the turn from 1 BC to AD 1, and it is a drawn date, not a fact. A model can begin or end later than its facts because of the scene it stands in: carthage is -814 to -30, carthage2 -29 to 900, carthage3 901 to 2026.',
    front='The side called the front: of a temple, church or house the side of the main door; of a theatre or odeon the outer side of the stage wall, so the seats are at the back; of the Antonine Baths the sea side; of the amphitheatre and the circus one of the long sides.',
    kind='What sort of thing it is. names, morenames, wdnames = names (en, ar, fr; others from the pages; all languages of Wikidata). wikidata, and q in place = its number there. proof = the sentence that shows it existed. done = every field was looked for. remains = what is left today: yes, part, no or ? (not known).',
    imagined='What in the 3D no source gives, in words. Read it before you build: it says which numbers in model are not facts.',
    scene='carthage, carthage2 or carthage3 = site/cities/<scene>.json. shape = the name of the drawing in site/lm/ or site/models.js; you do not need either to build from this document.')
UNIT = {'metres': 'm', 'metre': 'm', 'm': 'm', 'km': 'km', 'm²': 'm²', 'km²': 'km²', 'm³': 'm³', 'cm': 'cm', 'hectares': 'ha', 'hectare': 'ha', 'feet': 'ft', 'acres': 'acre', 'tonnes': 't', 'litres': 'l', 'spectators': 'spectators', 'graves': 'graves', 'ships': 'ships'}
NUM = r'\d(?:[\d,]*\d)?(?:\.\d+)?'
val = lambda t: float(t.replace(',', '')) if '.' in t else int(t.replace(',', ''))
def read(k, v):
    """numbers, years and precision, read from the value"""
    GUESS = re.search(r'\b([Pp]erhaps|may (?:be|have)|[Ss]uppos\w*|guess|[Ll]ikely|[Pp]robably|hypothesis|estimate|it seems|must have)\b', v)
    o = {'precision': 'inferred'} if GUESS else {}; U = '|'.join(sorted(UNIT, key=len, reverse=True)); N = []; Y = []
    for m in re.finditer(rf'({NUM}(?: × {NUM})+|{NUM})(?: ?(?:to|-) ?({NUM}))? ?({U})(?![\w²³])', v):
        if ' × ' in m.group(1): N.append(dict(value=[val(t) for t in m.group(1).split(' × ')], unit=UNIT[m.group(3)]))
        elif m.group(2): N.append({'from': val(m.group(1)), 'to': val(m.group(2)), 'unit': UNIT[m.group(3)]})
        else: N.append(dict(value=val(m.group(1)), unit=UNIT[m.group(3)]))
    if k == 'count' and not N:
        for m in re.finditer(rf'(?<![\d,.])({NUM}),?(?: ?(?:to|-) ?({NUM}))? (million )?((?:marble|stained|glass|burial|equal|Roman|small|great) )*([A-Za-z]\w+)', v):
            q = 1000000 if m.group(3) else 1; u = m.group(5); u = 'people' if v.startswith('People') else m.group(4) + u if u == 'feet' and m.group(4) else 'cisterns' if u == 'according' else u
            N.append({**({'from': val(m.group(1)) * q, 'to': val(m.group(2)) * q} if m.group(2) else {'value': val(m.group(1)) * q}), 'unit': u})
    if k in ('start', 'end', 'change', 'ruin'):
        C = r'(early |late |middle of the |the middle of the )?\b(\d+)(?:st|nd|rd|th)'
        def one(q, n, bc):
            n = int(n); a, b = (-n * 100, -n * 100 + 99) if bc else (n * 100 - 99, n * 100); q = (q or '').strip().lower()
            return (a, a + 33) if q == 'early' else (b - 33, b) if q == 'late' else (a + 33, b - 33) if q else (a, b)
        def add(a, b, before):
            q = re.search(r'(?i)\b(before|after)(?: the)? $', before); q = q and q.group(1).lower()
            Y.append({'to': a - 1} if q == 'before' else {'from': b} if q == 'after' else {'from': a, 'to': b}); return ' '
        def cen(m):
            bc = bool(m.group(6)); a = one(m.group(1), m.group(2), bc)
            if not m.group(5): return add(*a, m.string[:m.start()])
            c = one(m.group(4), m.group(5), bc)
            if m.group(3).strip().startswith('or'): add(*a, ''); return add(*c, '')
            return add(a[0], c[1], '')
        w = re.sub(rf'(?i){C}(?:( to| or| and)(?: the)? {C})?[ -]century( BC)?', cen, v)
        for m in re.finditer(rf'(?<![\d,.])(\d{{2,4}})(?: ?(-|to|and) ?(\d{{2,4}}))?( BC)?(?![\d,.]\d|\d|s\b| ?(?:{U}|metres|×|francs|men|coins|Roman|years)\b)', w):
            a = int(m.group(1)); b = int(m.group(3) or a); bc = bool(m.group(4))
            if not bc and b < 100 and 'AD' not in v: continue
            if m.group(2) == 'and' and not re.search(r'(?i)between $', w[:m.start()]): add(-a if bc else a, -a if bc else a, ''); add(-b if bc else b, -b if bc else b, ''); continue
            add(-a if bc else a, -b if bc else b, w[:m.start()])
    if N: o['numbers'] = N
    if Y: o['years'] = Y
    if N or Y:
        A = r'(?i)\b(about|around|more than|higher than|wider than|up to|at least|no more|twice)\b|\d to \d' + (r'|\b(middle|early|late|before|after|between)\b|century' if Y else '')
        o['precision'] = 'inferred' if GUESS else 'approximate' if re.search(A, v) else 'exact'
    return o
def metres(la1, lo1, la2, lo2): return round(math.hypot((la1 - la2) * 110980, (lo1 - lo2) * 89075))
def drawn(L):
    import docid
    MEAS = json.load(open(R + 'data/measured.json', encoding='utf8'))
    for x in L.values(): x['model'] = []; x['drawn_as'] = []
    base = lambda m: 'ruin' if 'ruinfield' in m['model'] else m.get('state', 'whole')
    SIZE = ('w', 'd', 'h', 'w0', 'd0', 'aw', 'ad', 'nw', 'ap', 'court', 'r', 'ri', 'len')
    for c in ('carthage', 'carthage2', 'carthage3'):
        S = json.load(open(R + f'../site/cities/{c}.json', encoding='utf8')); y0, y1 = S['years'][0], S['years'][1] + 1
        for m in S['landmarks']:
            a, b = max(y0, m.get('from', y0)), min(y1, m.get('to', y1)); P = []; t = a
            if a >= b: continue
            cuts = sorted({a, b, *[y for s in m.get('states', []) for y in (s.get('from', a), s.get('to', b)) if a < y < b]})
            for p, q in zip(cuts, cuts[1:]):
                s = next((s for s in m.get('states', []) if s.get('from', a) <= p < s.get('to', b)), {}); st = s.get('state', base(m)); size = {k: s[k] for k in SIZE if k in s and s[k] != m.get(k)}
                if st == 'gone': continue
                if P and P[-1]['state'] == st and P[-1]['to'] == p and P[-1].get('size', {}) == size and not s.get('info'): P[-1]['to'] = q
                else: P.append({'from': p, 'to': q, 'state': {'build': 'build', 'ruin': 'ruin', 'changed': 'changed'}.get(st, 'whole'), **({'size': size} if size else {}), **({'note': s['info']} if s.get('info') else {})})
            key = '|'.join([m['model'], *(('%g' % m[k]) for k in 'xz' + ('r' if m.get('r') else ''))]); ms = MEAS.get(c, {}).get(key)
            if not ms: errs.append(f"{c} {key} ({m['doc'][0]}): not measured. Run: node carthage/tools/measure.js"); ms = []
            built = [dict({'from': max(a, q[0])}, ground=q[1], **(dict(across=q[2], deep=q[3], tall=q[4]) if len(q) > 2 else {})) for n, q in enumerate(ms) if q[0] < b and (n + 1 == len(ms) or ms[n + 1][0] > a)]
            la, lo, fr = 36.84975 - m['z'] / 110980, 10.32512 + m['x'] / 89075, math.radians((180 - math.degrees(m.get('rot', 0))) % 360)
            def part(q):   # a named part of the building, with its own place on the earth
                n, x, z, w, d, y0, y1 = q; of, _, t = n.partition(' ') if re.match(r'[PRBIM]\d\d ', n) else (None, '', n); e = z * math.sin(fr) + x * math.sin(fr - math.pi / 2); o = z * math.cos(fr) + x * math.cos(fr - math.pi / 2)
                return {**({'of': of} if of else {}), 'name': t, 'right': x, 'forward': z, 'across': w, 'deep': d, 'bottom': y0, 'top': y1, 'lat': round(la + o / 110980, 6), 'lon': round(lo + e / 89075, 6)}
            full = [q for q in ms if len(q) > 5 and a <= q[0] < b]; parts = [part(q) for q in full[-1][5]] if full else []
            for i in m['doc']:
                mine = [q for q in parts if q.get('of') == i] if any(q.get('of') for q in parts) and i != m['doc'][0] else parts
                L[i]['model'].append(dict(scene=c, shape=m['model'], **({'name': m['name']} if m.get('name') else {}), **({'part_of': m['doc'][0]} if m['doc'][0] != i else {}), **({'parts': mine} if mine else {}), lat=round(36.84975 - m['z'] / 110980, 6), lon=round(10.32512 + m['x'] / 89075, 6), front=round((180 - math.degrees(m.get('rot', 0))) % 360, 1), **({'size': z} if (z := {k: m[k] for k in SIZE if k in m}) else {}), built=built, periods=P))
        for i, how in docid.LINES[c].items(): L[i]['drawn_as'].append(dict(scene=c, how=how))
    for x in L.values():
        x['missing'] = [k for k, _ in FIELDS if k not in {f['field'] for f in x['facts']}] + (['place'] if not (x['place'] or {}).get('lat') else []); P = x['place'] or {}
        T = [t for t in re.split(r'(?<=[.;]) ', x['imagined'] or '') if re.search(r'(?i)\b(directions?|front is)\b', t)]
        x['front_from'] = None if not x['model'] else next((w for t in T for k, w in ((r'follows the fall of the ground', 'ground'), (r'imagined', 'imagined'), (r'\bmap\b|outline|measured', 'map'), (r'source|excavation', 'source')) if re.search(k, t)), 'imagined')
        x['with'] = sorted({j for j, o in L.items() if j != x['id'] and any((m['shape'], m['lat'], m['lon']) == (n['shape'], n['lat'], n['lon']) for m in x['model'] for n in o['model'])})
        if P.get('lat'):
            D = [metres(P['lat'], P['lon'], m['lat'], m['lon']) for m in x['model']]
            if D and min(D) > 25: P['far'] = f'The 3D stands {min(D)} metres from this point. See imagined and choice.'
        no = (x['imagined'] or '').startswith('Not drawn'); d = bool(x['model'] or x['drawn_as'])
        if no and d and 'on its own' not in x['imagined'] and 'as a' not in x['imagined']: errs.append(f"{x['id']}: models.txt says not drawn, but the 3D has it")
        if not no and not d: errs.append(f"{x['id']}: models.txt says drawn, but the 3D does not have it")
        if x['imagined'] is None: errs.append(f"{x['id']}: no line in models.txt")
def around(L):
    """who stands near whom, and in which years both are there"""
    A = [(i, m['lat'], m['lon'], m['periods'][0]['from'], m['periods'][-1]['to']) for i, x in L.items() for m in x['model'] if 'part_of' not in m]
    for i, x in L.items():
        best = {}
        for m in x['model']:
            for j, la, lo, a, b in A:
                if j == i or j in x['with']: continue
                d = metres(m['lat'], m['lon'], la, lo); f, t = max(a, m['periods'][0]['from']), min(b, m['periods'][-1]['to'])
                if d > 200 or f >= t: continue
                if j not in best or d < best[j]['metres']: best[j] = {'id': j, 'metres': d, 'bearing': round(math.degrees(math.atan2((lo - m['lon']) * 89075, (la - m['lat']) * 110980)) % 360), 'from': f, 'to': t}
                elif best[j]['metres'] == d: best[j]['from'] = min(best[j]['from'], f); best[j]['to'] = max(best[j]['to'], t)
        x['neighbours'] = sorted(best.values(), key=lambda q: q['metres'])[:8]
def yr(y): return f'{-y} BC' if y < 0 else str(y)
def md(x, L):
    o = [f"## {x['id']} · {x['names']['en']}", '', f"{x['names']['ar']} · *{x['names']['fr']}* · {KINDS[x['kind']]} · {SURV[x['remains']]}", '']
    wn = x.get('wdnames') or {}
    if wn: o += ['**Names in all languages** ([Wikidata](https://www.wikidata.org/wiki/%s)): ' % x['wikidata'] + ', '.join(f'{v} ({k})' for k, v in wn.items()), '']
    for m in x.get('morenames', []): o += [f"- **Name ({m['lang']}):** {m['name']}  ", f"  “{m['quote']}” [{m['page']}]({m['url']})"]
    P = x['place']
    if not P: o.append(f'- **Place:** {NOT}')
    elif 'near' in P: o.append(f"- **Place:** no coordinates of its own: {NOT.lower()}. The source puts it by {P['near']} ({L[P['near']]['names']['en']})")
    else: o.append(f"- **Place:** {P['lat']}, {P['lon']} [{P['page']}]({P['url']})")
    for k, t in FIELDS:
        fs = [f for f in x['facts'] if f['field'] == k]
        if not fs: o.append(f'- **{t}:** {NOT}')
        for f in fs: o += [f"- **{t}:** {f['value']}" + (f" ({f['precision']})" if f.get('precision') in ('approximate', 'inferred') else '') + '  ', '  \n'.join(f"  “{q['quote']}” [{q['page']}]({q['url']})" for q in [f, *f.get('also', [])])]
    if x.get('choice'): o.append(f"- **Where the facts differ, the 3D follows:** {x['choice']}")
    o.append(f"- **In the 3D, what is imagined:** {x['imagined']}" + ('' if x['front_from'] in (None, 'source', 'map') else ' No source gives the direction of the front.'))
    for m in x['model'][:6]:
        z = ', '.join(f'{k} {v}' for k, v in m.get('size', {}).items())
        o.append(f"  - {m['scene']}, {m['shape']}: {m['lat']}, {m['lon']}, front to {m['front']}°" + (f', {z}' if z else '') + ''.join(f"; ground {q['ground']} m above the sea" + (f", drawn {q['across']} × {q['deep']} m and {q['tall']} high" if 'tall' in q else '') for q in m['built'][:1]) + '; ' + ', '.join(f"{yr(p['from'])} to {yr(p['to'])} {p['state']}" for p in m['periods']))
        for q in m.get('parts', []): o.append(f"    - {q['name']}" + (f" ({q['of']})" if q.get('of') and q['of'] != x['id'] else '') + f": {q['across']} × {q['deep']} m, top at {q['top']} m; its middle is {abs(q['right'])} m to the {'right' if q['right'] >= 0 else 'left'} and {abs(q['forward'])} m to the {'front' if q['forward'] >= 0 else 'back'}")
    if len(x['model']) > 6: o.append(f"  - and {len(x['model']) - 6} more in carthage.json")
    for m in x['drawn_as']: o.append(f"  - {m['scene']}: drawn as {m['how']}")
    o.append(''); return '\n'.join(o)
if __name__ == '__main__':
    L = load()
    for x in L.values():
        t = json.dumps([x['imagined'], [f['value'] for f in x['facts']], x['names']['en']], ensure_ascii=False)
        if re.search('[\u0600-\u06ff]', t): errs.append(f"{x['id']}: text that is not English")
    if errs: print('\n'.join(errs)); print(len(errs), 'errors'); sys.exit(1)
    for e, t, en in ERAS:
        z = [x for x in L.values() if x['id'][0] == e]; d = sum(x['done'] for x in z); print(f'{en:10} {d:3} of {len(z)}')
    print(f"{'all':10} {sum(x['done'] for x in L.values()):3} of {len(L)}   facts {sum(len(x['facts']) for x in L.values())}   in the 3D {sum(bool(x['model'] or x['drawn_as']) for x in L.values())}")
    if 'count' in sys.argv: sys.exit()
    json.dump(dict(about={k.rstrip('_'): v for k, v in ABOUT.items()}, landmarks=list(L.values())), open(R + 'carthage.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    os.makedirs(R + 'doc', exist_ok=True); T = ["# Carthage: the list of landmarks", '', RULE, '', 'Written from `carthage/data/` by `carthage/tools/build.py`. Do not edit by hand.', '', '| Age | Done | Total |', '|---|---|---|']
    for e, t, en in ERAS:
        z = [x for x in L.values() if x['id'][0] == e]; T.append(f"| [{t}](doc/{en}.md) | {sum(x['done'] for x in z)} | {len(z)} |")
        open(R + f'doc/{en}.md', 'w', encoding='utf8').write(f'# Carthage: {t}\n\n{RULE}\n\nThe words in “ ” are copied from the page, in its own language. Text from Wikipedia is under CC BY-SA 4.0.\n\n' + '\n'.join(md(x, L) for x in z))
    T += [f"| **All** | **{sum(x['done'] for x in L.values())}** | **{len(L)}** |", '']
    for e, t, en in ERAS:
        T += [f'## {t}', '', '| Id | Landmark | Kind | Left today | Place | In the 3D |', '|---|---|---|---|---|---|']
        for x in L.values():
            if x['id'][0] != e: continue
            P = x['place']; T.append(f"| {x['id']} | {x['names']['en']} | {KINDS[x['kind']]} | {SURV[x['remains']]} | {NOT if not P else ('by ' + P['near'] if 'near' in P else '%.5f, %.5f' % (P['lat'], P['lon']))} | {'yes' if x['model'] or x['drawn_as'] else 'no'} |")
        T.append('')
    open(R + 'LIST.md', 'w', encoding='utf8').write('\n'.join(T))
