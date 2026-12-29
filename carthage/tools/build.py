#!/usr/bin/env python3
"""Carthage: builds the document from data/ and checks it.
  python3 carthage/tools/build.py          write carthage.json and the pages in doc/
  python3 carthage/tools/build.py count    how many landmarks are finished
Every fact names a page and a few words of it; this program takes the whole sentence from the
saved page itself, so a quoted sentence can only be one that is really there."""
import json, os, re, sys, glob
from urllib.parse import quote
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'
NOT = 'دوّرت وما لقيت'
ERAS = [('P', 'البونيقي', 'punic'), ('R', 'الروماني', 'roman'), ('B', 'المسيحي والوندالي والبيزنطي', 'christian'), ('I', 'الإسلامي حتى 1881', 'islamic'), ('M', 'الحديث', 'modern')]
FIELDS = [('start', 'بداية البناء'), ('end', 'نهاية البناء'), ('change', 'تغييرات وتجديد'), ('ruin', 'الهدم'), ('before', 'شو كان قبله'), ('after', 'شو صار بعده'),
          ('desc', 'الوصف'), ('area', 'المساحة'), ('length', 'الطول'), ('width', 'العرض'), ('height', 'الارتفاع'), ('count', 'أعداد وأبعاد ثانية'), ('material', 'المواد'), ('color', 'الألوان'), ('today', 'الباقي اليوم')]
KINDS = dict(quarter='حي', wall='سور', gate='باب', port='ميناء', square='ساحة', civic='مبنى عام', temple='معبد', tophet='توفة', house='بيت', street='شارع', workshop='ورشة', water='ماء', cemetery='مقبرة', siege='حصار', palace='قصر', theatre='مسرح', bath='حمّام', circus='سيرك', aqueduct='قناة', church='كنيسة', fort='حصن', mosque='جامع', museum='متحف', station='محطة', park='حديقة')
SURV = {'yes': 'باقي', 'part': 'باقي جزء', 'no': 'راح', '?': 'مش معروف'}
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
    return dict(lat=la, lon=lo, url=url(p), page=p, quote='جدول الإحداثيات في الصفحة' if k.strip() == 'S' else 'Coordinates')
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
            p = [x.strip() for x in r.split('~', 2)]
            if len(p) != 3: errs.append(f'{w}: need value ~ page ~ words'); continue
            s = sentence(p[1], p[2], w)
            if s: cur['facts'].append(dict(field=k, value=p[0], **s))
    if os.path.exists(R + 'data/models.txt'):
        for n, l in lines('models.txt'):
            i, _, r = l.partition(':')
            if i.strip() not in L: errs.append(f'models.txt:{n}: {i}')
            else: L[i.strip()]['imagined'] = r.strip()
    for x in L.values():
        if x.get('wikidata'): x['wdnames'] = WD.get(x['wikidata'], {}).get('names', {})
    return L
def md(x, L):
    o = [f"## {x['id']} · {x['names']['ar']}", '', f"{x['names']['en']} · *{x['names']['fr']}* · {KINDS[x['kind']]} · {SURV[x['remains']]}", '']
    wn = x.get('wdnames') or {}
    if wn: o += ['**الأسماء بكل اللغات** ([Wikidata](https://www.wikidata.org/wiki/%s)): ' % x['wikidata'] + '، '.join(f'{v} ({k})' for k, v in wn.items()), '']
    for m in x.get('morenames', []): o += [f"- **اسم ({m['lang']}):** {m['name']}  ", f"  «{m['quote']}» [{m['page']}]({m['url']})"]
    P = x['place']
    if not P: o.append(f'- **المكان:** {NOT}')
    elif 'near' in P: o.append(f"- **المكان:** الإحداثيات نفسها: {NOT}. المصدر بحدده بالنسبة لـ {P['near']} ({L[P['near']]['names']['ar']})")
    else: o.append(f"- **المكان:** {P['lat']}, {P['lon']} [{P['page']}]({P['url']})")
    if not x['done']: o += ['', '*بالقائمة. تفاصيله لسا ما انكتبت.*', f"> {x['proof']['quote']} [{x['proof']['page']}]({x['proof']['url']})" if x['proof'] else '', '']; return '\n'.join(o)
    for k, t in FIELDS:
        fs = [f for f in x['facts'] if f['field'] == k]
        if not fs: o.append(f'- **{t}:** {NOT}')
        for f in fs: o += [f"- **{t}:** {f['value']}  ", f"  «{f['quote']}» [{f['page']}]({f['url']})"]
    o.append(f"- **بالـ3D:** {x['imagined'] or 'لسا ما انبنى'}"); o.append(''); return '\n'.join(o)
if __name__ == '__main__':
    L = load()
    if errs: print('\n'.join(errs)); print(len(errs), 'errors'); sys.exit(1)
    for e, ar, en in ERAS:
        z = [x for x in L.values() if x['id'][0] == e]; d = sum(x['done'] for x in z); print(f'{en:10} {d:3} of {len(z)}')
    print(f"{'all':10} {sum(x['done'] for x in L.values()):3} of {len(L)}   facts {sum(len(x['facts']) for x in L.values())}")
    if 'count' in sys.argv: sys.exit()
    json.dump(list(L.values()), open(R + 'carthage.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    os.makedirs(R + 'doc', exist_ok=True); T = ['# قائمة معالم قرطاج', '', 'مكتوبة من `carthage/data/`. لا تعدّلها باليد.', '', '| العصر | خلص | المجموع |', '|---|---|---|']
    for e, ar, en in ERAS:
        z = [x for x in L.values() if x['id'][0] == e]; T.append(f"| {ar} | {sum(x['done'] for x in z)} | {len(z)} |")
        open(R + f'doc/{en}.md', 'w', encoding='utf8').write(f'# قرطاج: العصر {ar}\n\nالكلام بين «» منسوخ حرفيًا من الصفحة. النص الأصلي من ويكيبيديا، رخصة CC BY-SA 4.0.\n\n' + '\n'.join(md(x, L) for x in z))
    T += [f"| **الكل** | **{sum(x['done'] for x in L.values())}** | **{len(L)}** |", '']
    for e, ar, en in ERAS:
        T += [f'## {ar}', '', '| الرقم | المعلم | النوع | الباقي | المكان | خلص |', '|---|---|---|---|---|---|']
        for x in L.values():
            if x['id'][0] != e: continue
            P = x['place']; T.append(f"| {x['id']} | {x['names']['ar']} · {x['names']['en']} | {KINDS[x['kind']]} | {SURV[x['remains']]} | {NOT if not P else ('عند ' + P['near'] if 'near' in P else '%.5f, %.5f' % (P['lat'], P['lon']))} | {'✓' if x['done'] else ''} |")
        T.append('')
    open(R + 'LIST.md', 'w', encoding='utf8').write('\n'.join(T))
