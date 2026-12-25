#!/usr/bin/env python3
"""Turns cached Wikipedia pages (pull.py) into drafts in our language: site/atlas/draft/<city id>.json
A draft holds only what a script can take from a page without understanding it: dated sentences, counted people,
named people with their years, buildings with their page. Sentences are Wikipedia's own words (CC BY-SA 4.0).

    draft.py cache            every city of the roster whose page is in the cache, and site/atlas/draft/index.json
    draft.py cache trier      print one
    draft.py cache --retry    titles to try for the pages that were about something else (for pull.py)"""
import csv, html, json, os, re, sys, unicodedata, urllib.parse
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); OUT = os.path.join(R, 'site/atlas/draft')
ROSTER = {r['id']: r for r in csv.DictReader(open(os.path.join(R, 'atlas/roster.tsv'), encoding='utf8'), delimiter='\t', quoting=csv.QUOTE_NONE)}

def plain(t):
    t = re.sub(r'<!--.*?-->|<ref[^>]*?/>|<ref.*?</ref>|<gallery.*?</gallery>|<math.*?</math>|<timeline.*?</timeline>', '', t, flags=re.S | re.I)
    t = re.sub(r'\{\{\s*(?:circa|c\.|ca\.?)\s*\|([^{}|]+)(?:\|([^{}|=]+))?[^{}]*\}\}', lambda m: 'c. ' + m[1].strip() + ('–' + m[2].strip() if m[2] else ''), t, flags=re.I)
    t = re.sub(r'\{\{\s*(?:circa|c\.|ca\.?)\s*\}\}', 'c. ', t, flags=re.I)
    t = re.sub(r'\{\{\s*(?:convert|cvt)\|([^{}|]+)\|([^{}|]+)(?:\|([^{}|]+)\|([^{}|]+))?[^{}]*\}\}', lambda m: ' '.join(x for x in ([m[1], m[2], m[3], m[4]] if m[2] in ('to', '-', '–', 'and', 'by', 'x', '×') else [m[1], m[2]]) if x), t, flags=re.I)
    t = re.sub(r'\{\{\s*(?:lang|langx|transl|transliteration|translit)\s*\|[^{}|]*\|([^{}|]*)[^{}]*\}\}', r'\1', t, flags=re.I)
    t = re.sub(r'\{\{\s*(?:nowrap|nobr|small|em|abbr|ill|interlanguage link|illm)\s*\|([^{}|]*)[^{}]*\}\}', r'\1', t, flags=re.I)
    t = re.sub(r'\{\{\s*(?:snd|spnd|ndash|endash|spaced ndash)\s*\}\}', ' – ', t, flags=re.I); t = re.sub(r'\{\{\s*(BCE?|AD|CE)\s*\|([^{}|]*)[^{}]*\}\}', r'\2 \1', t)
    for _ in range(6): t = re.sub(r'\{\{[^{}]*\}\}', '', t)
    t = re.sub(r'\{\|.*?\n\|\}', '', t, flags=re.S)
    t = re.sub(r'\[\[(?:File|Image|Category):(?:[^\[\]]|\[\[[^\[\]]*\]\])*\]\]', '', t, flags=re.I)
    return t
def words(t):
    t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t); t = re.sub(r'\[https?://\S+ ?([^\]]*)\]', r'\1', t)
    t = html.unescape(re.sub(r'<[^>]+>', '', t)).replace("'''", '').replace("''", '').replace('\xa0', ' ')
    t = re.sub(r'\(\s*[;,:]?\s*\)', '', t); t = re.sub(r'\(\s*[;,]\s*', '(', t); return re.sub(r'\s+([,.;)])', r'\1', re.sub(r'\s+', ' ', t)).strip()

def where(t):
    """the place a page is about, as decimal degrees"""
    t = re.sub(r'\{\{\s*maplink(?:[^{}]|\{\{[^{}]*\}\})*\}\}', '', t, flags=re.I)   # the middle of a map is not the place
    M = list(re.finditer(r'\{\{\s*coord\s*\|([^{}]*)\}\}', t, re.I)); M.sort(key=lambda m: not re.search(r'display\s*=[^|]*(?:title|\bit\b)', m[1], re.I))   # the position in the page's title first, then map markers
    for m in M:
        a = [x.strip() for x in m[1].split('|')]; n = []; out = []
        for x in a:
            if re.fullmatch(r'-?\d+(\.\d+)?', x): n.append(float(x))
            elif x.upper() in ('N', 'S', 'E', 'W') and n:
                v = sum(q / 60 ** i for i, q in enumerate(n)); out.append(-v if x.upper() in 'SW' else v); n = []
            elif x: break
        if not out and len(n) >= 2: out = n[:2]
        if len(out) == 2: return [round(v, 4) for v in out]
    g = {k.lower(): v for k, v in re.findall(r'\|\s*(lat[_ ]?(?:d|deg|m|min|NS)|long?[_ ]?(?:d|deg|m|min|EW)|latitude|longitude)\s*=\s*([-\d.NSEW]+)', t, re.I)}
    try: return [round(float(g['latitude']), 4), round(float(g['longitude']), 4)]
    except (KeyError, ValueError): return None

LANDS = dict(x.split(':') for x in ('IN:India,TR:Turkey,IT:Italy,CN:China,FR:France,GR:Greece,ES:Spain,IQ:Iraq,EG:Egypt,DE:Germany,GB:England|Scotland|Wales|United Kingdom,MX:Mexico,JP:Japan,SY:Syria,US:United States,IR:Iran,TN:Tunisia,RU:Russia,NG:Nigeria,'
 'BG:Bulgaria,DZ:Algeria,UA:Ukraine,PK:Pakistan,MM:Myanmar,IL:Israel,BE:Belgium,SA:Saudi Arabia,RO:Romania,PL:Poland,LY:Libya,AF:Afghanistan,YE:Yemen,PE:Peru,NL:Netherlands,MA:Morocco,ID:Indonesia,HR:Croatia,CY:Cyprus,SD:Sudan,KR:South Korea,JO:Jordan,GT:Guatemala,BR:Brazil,RS:Serbia,'
 'PT:Portugal,LB:Lebanon,VN:Vietnam,UZ:Uzbekistan,TH:Thailand,PS:Palestine,GE:Georgia,ET:Ethiopia,BO:Bolivia,AL:Albania,TM:Turkmenistan,ML:Mali,MK:North Macedonia,LK:Sri Lanka,GH:Ghana,CZ:Czech Republic,CO:Colombia,CH:Switzerland,AU:Australia,AT:Austria,AO:Angola,AM:Armenia,ZA:South Africa,'
 'TZ:Tanzania,TD:Chad,SI:Slovenia,SE:Sweden,PA:Panama,NI:Nicaragua,NE:Niger,LV:Latvia,LT:Lithuania,KP:North Korea,KH:Cambodia,IE:Ireland,HU:Hungary,EC:Ecuador,DK:Denmark,CU:Cuba,CL:Chile,CA:Canada,BJ:Benin,BD:Bangladesh,AZ:Azerbaijan,ZW:Zimbabwe,VE:Venezuela,SK:Slovakia,SN:Senegal,'
 'PH:Philippines,NP:Nepal,NO:Norway,MZ:Mozambique,MY:Malaysia,MT:Malta,MN:Mongolia,MG:Madagascar,KZ:Kazakhstan,KE:Kenya,HN:Honduras,FI:Finland,ER:Eritrea,EE:Estonia,BY:Belarus,BA:Bosnia and Herzegovina,AR:Argentina,UY:Uruguay,PY:Paraguay,TW:Taiwan,SO:Somalia,SV:El Salvador,CR:Costa Rica').split(','))
def same_place(t, r):
    """(position, None) when the page is about this place of the roster, else (None, why)"""
    title, _, t = t.partition('\n')
    if re.search(r'\{\{\s*(?:[^{}|\n]*disambig[^{}|\n]*|geodis|hndis|surname|given name|SIA|set index[^{}|\n]*)[^{}]*\}\}', t, re.I): return None, 'the page is a list of meanings'
    at = where(t)
    if at: return (at, None) if abs(at[0] - float(r['lat'])) <= .6 and abs((at[1] - float(r['lon']) + 180) % 360 - 180) <= .8 else (None, 'another place: ' + title + ' ' + str(at))
    m = re.search(r'\{\{\s*coord[^{}]*region:([A-Z]{2})', t, re.I)  # Wikipedia keeps some positions elsewhere: then the country has to agree
    if m and m[1].upper() == r['country']: return [float(r['lat']), float(r['lon'])], None
    if not m and re.search(r'\{\{\s*coord', t, re.I) and title.split(',')[0] == r['name'].split(',')[0] and any(c and c in words(plain(t[:12000]))[:1500] for c in LANDS.get(r['country'], '').split('|')): return [float(r['lat']), float(r['lon'])], None
    if r['page'] == title and title.split(',')[0].split(' (')[0] == r['name'].split(',')[0].split(' (')[0] and any(c and c in words(plain(t[:15000]))[:2500] for c in LANDS.get(r['country'], '').split('|')): return [float(r['lat']), float(r['lon'])], None   # the list names this very page, and it speaks of the right country
    return None, 'no position on the page: ' + title
def other_titles(i, cache):
    r = ROSTER[i]; f = os.path.join(cache, i + '.txt'); C = LANDS.get(r['country'], '').split('|'); n = r['name'].split(',')[0]; T = [n + ', ' + c for c in C if c] + [n + ' (city)', 'Ancient ' + n]
    if os.path.exists(f):
        t = open(f, encoding='utf8').read(); near = []; far = []
        for l in t.split('\n'):
            m = re.match(r'\s*\*+\s*[^\[]{0,30}\[\[([^|\]#]+)', l)
            if m and ':' not in m[1] and re.search(r'cit(?:y|ies)|town|ancient|capital|archaeolog|site|municipal|village|kingdom|settlement|port|commune|state', l, re.I): (near if any(c and c in l for c in C) else far).append(m[1].strip())
        T = near[:4] + T + far[:4]
        if 'list of meanings' not in (same_place(t, r)[1] or ''): T.append(n + ' (disambiguation)')
    return list(dict.fromkeys(T))[:10]

SKIP = re.compile(r'see also|references|notes|external|further reading|bibliography|sources|citations|geograph|climate|transport|education|sport|media|twin|sister|in popular|excavation|archaeolog|etymology|toponymy|name$|names|government|politic|administrat|econom|literature|film|gallery|footnotes|research|preservation|conservation|tourism|legacy|scholar|today|modern dig|discovery', re.I)
LATE = re.compile(r'20th|21st|contemporary|post-?war|world war|modern site|since 19|independen.*19', re.I)
YR = re.compile(r'(?P<c>\bc\. ?|\bcirca |\baround |\babout )?(?<![\d.,/#–-])(?P<a>[12]?\d{3}|\d{1,3}(?= ?(?:–|-|BC|AD\b|CE\b)))(?P<r>\s?(?:–|-|to|and|or|until)\s?(?:c\. ?)?(?P<b>\d{1,4}))?(?P<e>\s?(?:BCE?|AD|CE)\b)?(?![\d%°]|,\d|\.\d)')
PRE = re.compile(r'(?:\b(?:in|by|until|till|from|since|between|during|before|after|of|to|on|and|year|early|late|mid|circa|c\.|around|about|summer|winter|spring|autumn|january|february|march|april|may|june|july|august|september|october|november|december)\s*|[(\[,–-]\s*|^\s*|AD\s*)$', re.I)
UNIT = re.compile(r'^\s*(?:[a-z]+ )?(?:m\b|km|metres|meters|feet|ft|people|inhabitants|houses|families|soldiers|men\b|troops|ships|years|hectares|ha\b|acres|households|tablets|miles|kg|tons|pounds|talents|horse|cavalry|infantry|prisoners|residents|temples|churches|mosques|students|books|dead|days|other|Jews|persons|settlers|workers|buildings|st\b|nd\b|rd\b|th\b|or so|different|slaves|citizens|knights|dinars|columns|rooms)')
def year(s, top=1900):
    """the first year a sentence names: (year, about) or None. A number is a year only when its neighbours say so."""
    bc = re.search(r'\d\s?BCE?\b', s)
    for m in YR.finditer(s):
        a = int(m['a']); e = (m['e'] or '').strip(); pre = s[:m.start()]; rest = s[m.end():]
        if not a or UNIT.match(rest) or re.search(r'[$£€]\s*$|\b(?:No\.|number|page|p\.|psalm|chapter|room|gate) ?$', pre, re.I): continue
        if not e and m['b'] and re.match(r'\s?BCE?\b', rest): e = 'BC'
        if e[:1] == 'B': return (-a, bool(m['c'])) if a < 12000 else None
        ad = e in ('AD', 'CE') or re.search(r'\bAD\s*$', pre)
        if bc and not ad and not m['e']:  # "in 539, ..." inside a sentence about BC: only sure when both ends say it
            k = re.search(r'(\d{1,4})\s?BCE?\b', rest)
            if k and a >= int(k[1]) and re.match(r'\s*(?:–|-|to|and|or|until|/)', rest): return -a, bool(m['c'])
            if a < 1000: return None
        if ad or (a >= 100 and (PRE.search(pre) or m['c'])):
            if a < 1000 and not ad and not re.match(r'\s*(?:[,.;:)–-]|$|(?:the|a|an|he|she|it|they|by|when|under|after|and|to|with|was|as|during|king|emperor|caliph|its|his|their|at|in|but|because|until|for|who|which|this|that|is|were|had|on)\b|[A-Z])', rest): continue
            return (a, bool(m['c'])) if a <= top else None
    return None

def sections(t):
    path = []; cur = ['', []]; out = [cur]
    for l in t.split('\n'):
        m = re.match(r'^(=+)\s*(.*?)\s*=+\s*$', l)
        if m:
            d = len(m[1]); path = path[:max(0, d - 2)]; path += [''] * (d - 2 - len(path)) + [words(m[2])]; cur = [' / '.join(x for x in path if x), []]; out.append(cur)
        else: cur[1].append(l)
    return [(h, '\n'.join(b)) for h, b in out]
ABB = r'(?<!\bc\.)(?<!\bSt\.)(?<!\bDr\.)(?<!\bMt\.)(?<!\bMr\.)(?<!\bvs\.)(?<!\bca\.)(?<!\bb\.)(?<!\bd\.)(?<!\br\.)(?<!\bfl\.)(?<!\b[A-Z]\.)(?<!\bie\.)(?<!\bJr\.)'
def sentences(b):
    for l in words_lines(b):
        for s in re.split(ABB + r'(?<=[.!?])["”)]?\s+(?=["“(]?[A-Z0-9])', l):
            s = s.strip(' *#:')
            if 35 <= len(s) <= 420 and s[-1:] in '.!?"”)' and s.count('(') == s.count(')') and not re.search(r'[|{}\[\]<>=]|https?:', s): yield s
def words_lines(b):
    for l in b.split('\n'):
        if l[:1] in '|!{}<' or not l.strip(): continue
        yield words(l)

LIFE = re.compile(r'\(\s*(?P<k>born|b\.|died|d\.|fl\.|r\.)?\s*(?:[^()\d]{0,40}?)(?P<a>\d{1,4})?\s*(?P<ae>BCE?|AD|CE)?\s*(?:[–-]|to)?\s*(?:[^()\d]{0,30}\d{0,2} ?(?:January|February|March|April|May|June|July|August|September|October|November|December)?,? ?)?(?:c\. ?)?(?P<b>\d{1,4})?\s*(?P<be>BCE?|AD|CE)?[^()]{0,25}\)')
def person(l):
    m = re.match(r'\s*[*#]+\s*(?:\'*)\[\[([^|\]#]+)(?:\|([^\]]+))?\]\]', l)
    if not m or ':' in m[1]: return None
    s = words(l).strip('* '); p = LIFE.search(s[:200])
    if not p or not (p['a'] or p['b']): return None
    a, b = (int(x) if x else None for x in (p['a'], p['b'])); k = (p['k'] or '')[:1]
    if p['be'] and p['be'][0] == 'B': a = -a if a and not (p['ae'] and p['ae'][0] != 'B') else a; b = -b if b else b
    elif p['ae'] and p['ae'][0] == 'B': a = -a
    if k == 'd' and a and b is None: a, b = None, a
    if a == 0 or b == 0 or a and b and (b < a or b - a > 110) or not a and not b: return None
    if (b or 0) > 1990 or a and a > 1870 or a is None and b > 1930 or b is None and a > 1800: return None
    did = re.sub(r'^[\s,;:–—-]+', '', s[p.end():]).strip()
    return {'name': words(m[2] or m[1]), 'life': [a, b] if k not in ('f', 'r') else None, **({'active': [a, b]} if k in ('f', 'r') else {}), 'known_as': did[:160] or None, 'page': m[1].strip()}
BUILT = re.compile(r'mosque|church|cathedral|temple|palace|castle|fort|citadel|tower|gate|bridge|wall|mausoleum|tomb|shrine|abbey|monaster|madrasa|bazaar|market|theat|amphith|stadium|aqueduct|bath|hammam|pagoda|library|university|synagogue|basilica|pyramid|ziggurat|hall|column|arch\b|harbou?r|fountain|lighthouse|garden|caravanserai|minaret|stupa|gurdwara|kremlin|convent|chapel|obelisk|observatory|town hall|city hall|hospital|museum|house|villa|cemetery|agora|forum|acropolis|necropolis|monument|minster|priory|square|fortress|alcazar|alcázar|qasr|masjid|duomo|château|schloss|rathaus|great wall|canal|dome|station', re.I)
SIGHT = re.compile(r'sight|landmark|architect|cityscape|monument|attraction|building|places of interest|historic|heritage|tourist|culture|religio|worship|church|mosque|temple|palace|castle|fort|ruins|site|old town|structure|remains|layout', re.I)
def number(x):
    x = re.sub(r'[,\s]', '', x); m = re.match(r'\d+$', x); return int(x) if m else None
def counts(t):
    m = re.search(r'\{\{\s*(?:historical pop(?:ulations?)?|US Census population|Canada census|historical population)\b(.*?)\n?\}\}', re.sub(r'<ref.*?</ref>|<ref[^>]*/>|<!--.*?-->|\{\{(?:cite|efn|sfn|formatnum)[^{}]*\}\}', '', t, flags=re.S | re.I), re.S | re.I); out = []
    if m:
        f = [x.strip() for x in m[1].split('|')]; q = [x for x in f if x and '=' not in x]
        named = re.findall(r'(\d{3,4})\s*=\s*([\d,]+)', m[1]); y = {re.match(r'\w+?(\d+)', k)[0]: v for k, v in []}
        pairs = named or list(zip(q[::2], q[1::2]))
        for a, b in pairs:
            w = re.match(r'(?:c\.? ?|circa )?(\d{1,4})\s*(BCE?|BC)?(?: ?(?:AD|CE))?$', words(a)); n = number(words(b))
            if w and n and n < 8e6:
                k = int(w[1]) * (-1 if w[2] else 1)
                if k and k <= 1900: out.append({'year': k, 'people': n})
    return sorted({c['year']: c for c in out}.values(), key=lambda c: c['year'])

REALMS = json.load(open(os.path.join(R, 'site/data/guide.json'), encoding='utf8'))
def states(la, lo, cc):
    """the states that held a place and their rulers, from the site's own data (Wikidata, CC0). Borders are rough boxes."""
    inb = lambda b: b is None or b[0] <= la <= b[2] and b[1] <= lo <= b[3]; out = []; parts = states.__dict__.setdefault('parts', {})
    for k, x in enumerate(REALMS['realms']):
        ys = [(a, b) for C, box, a, b in x['a'] if cc in C and inb(box) and a <= 1900]
        if not ys: continue
        a, b = min(y[0] for y in ys), min(1900, max(y[1] for y in ys)); part = x.get('k')
        if part and part not in parts: parts[part] = json.load(open(os.path.join(R, 'site/data/rulers_%s.json' % part), encoding='utf8'))
        L = x.get('r') or parts.get(part, {}).get(str(k)) or []
        out.append({'state': x['n'], 'years': [a or 1, b or -1], 'rulers': [[n, t, max(p, -9999), q] for p, q, n, t in L if p <= b and q >= a] or None, 'from': REALMS['src'][x['s']][1]})
    return sorted(out, key=lambda x: x['years'])
def draft(i, cache):
    r = ROSTER[i]; src = {}; ev = {}; ppl = {}; bld = {}; pop = []; secs = []; at = None; about = None
    for part in ('', '+history', '+timeline'):
        f = os.path.join(cache, i + part + '.txt')
        if not os.path.exists(f): continue
        title, _, t = open(f, encoding='utf8').read().partition('\n')
        if not part:
            at, why = same_place(title + '\n' + t, r)
            if not at: return None, why
        elif not src: return None, 'no page of its own'
        elif title == src['s1']['title']: continue
        elif title.replace('History of ', '').replace('Timeline of ', '').split(',')[0].split(' (')[0].lower() not in (r['name'].split(',')[0].lower(), src['s1']['title'].split(',')[0].split(' (')[0].lower()): continue
        k = 's%d' % (len(src) + 1); src[k] = {'title': title, 'url': 'https://en.wikipedia.org/wiki/' + urllib.parse.quote(title.replace(' ', '_'), safe='(),')}
        pop = pop or counts(t); c = plain(t); S = sections(c)
        if part == '':
            about = next((s for s in sentences(S[0][1]) if re.search(r'\b(?:is|was|were|are)\b', s)), None)
        for h, b in S:
            hist = part or re.search(r'histor|period|era\b|dynast|ancient|medieval|middle age|empire|kingdom|century|rule\b|age\b', h, re.I)
            if SKIP.search(h.split(' / ')[-1]) and not re.search(r'histor', h, re.I): hist = False
            if (hist or not h) and not LATE.search(h.split(' / ')[-1]):
                Y = [(s, year(s)) for s in sentences(b)]; old = [y[0] for s, y in Y if y and y[0] < 0]
                for s, y in Y:
                    if y and old and 0 < y[0] < 1000 and not re.search(r'\b(?:AD|CE)\b', s) and min(old) - 60 <= -y[0] <= max(old) + 60: continue  # the page forgot to write BC
                    if y is None and part == '+timeline': continue
                    if y and s not in ev and s != about: ev[s] = {'year': y[0], **({'about': True} if y[1] else {}), 'what': s, 'in': h or None, 'src': k}
                if part == '+timeline':
                    for l in b.split('\n'):
                        m = re.match(r'\s*\*+\s*(?:c\. ?)?(\d{3,4})( ?BCE?)?(?: ?(?:AD|CE))?\s*(?:[–:-]|$)\s*(.*)', words(l) and l)
                        if m and 8 < len(words(m[3])) < 420:
                            y = int(m[1]) * (-1 if m[2] else 1); w = words(m[3])
                            if y <= 1900 and w not in ev: ev[w] = {'year': y, 'what': w, 'in': None, 'src': k}
            if re.search(r'notable|famous|people|natives|residents|personalit|born', h, re.I):
                for l in b.split('\n'):
                    p = person(l)
                    if p and p['page'] not in ppl: ppl[p['page']] = {**p, 'src': k}
            if not part and SIGHT.search(h) and not re.search(r'twin|sister|people|see also|educat|transport|sport', h, re.I):
                for m in re.finditer(r'\[\[([^|\]#:]+)(?:\|([^\]]+))?\]\]', b):
                    n = m[1].strip()
                    if BUILT.search(n) and n[:1].isupper() and not re.match(r'(?:List|Lists|UNESCO|World Heritage|Architecture|History) ?', n) and len(n.split()) > 1 and n not in bld: bld[n] = {'name': words(m[2] or n) if BUILT.search(m[2] or n) else n, 'page': n, 'src': k}
            if h and len(h.split(' / ')) > 1 and hist:
                m = re.search(r'\(?\b(\d{3,4})( ?BCE?)?\s?[–-]\s?(\d{2,4})( ?BCE?)?', h)
                if m:
                    b0 = bool(m[4] or m[2]); a, z = int(m[1]), int(m[3])
                    if m[4] or m[2]: a = -a; z = -z if m[4] else z
                    if a <= z and a <= 1900: secs.append({'years': [a, min(z, 1900)], 'title': re.sub(r'\s*\(?\b(?:c\. ?)?\d{3,4}( ?BCE?)?\s?[–-].*', '', h.split(' / ')[-1]).strip(' :,') or h.split(' / ')[-1], 'src': k})
    if not src: return None, 'not read yet'
    E = sorted(ev.values(), key=lambda e: e['year'])
    return {'id': i, 'name': r['name'], 'page': src['s1']['title'], 'at': at, 'region': r['region'], 'made_by': 'script, not read by anyone yet', 'license': 'Sentences are quoted from Wikipedia, CC BY-SA 4.0',
            'about': about, 'states': states(at[0], at[1], r['country']) or None, 'eras': secs or None, 'population': pop or None, 'events': E or None, 'people': sorted(ppl.values(), key=lambda p: (p['life'] or p['active'])[0] or (p['life'] or p['active'])[1]) or None,
            'buildings': list(bld.values()) or None, 'sources': src}, None
def write(o):
    L = ['{']; ks = list(o)
    for k in ks:
        v = o[k]; e = '' if k == ks[-1] else ','
        if isinstance(v, list) and v and isinstance(v[0], dict): L.append(f' {json.dumps(k)}: [\n  ' + ',\n  '.join(json.dumps(x, ensure_ascii=False) for x in v) + '\n ]' + e)
        else: L.append(f' {json.dumps(k)}: {json.dumps(v, ensure_ascii=False)}{e}')
    return '\n'.join(L) + '\n}\n'
def main():
    cache = sys.argv[1]; A = sys.argv[2:]
    if A and A[0] != '--retry':
        for i in A: o, why = draft(i, cache); print(write(o) if o else i + ': ' + why)
        return
    os.makedirs(OUT, exist_ok=True); T = {}; bad = {}
    for i in ROSTER:
        if not os.path.exists(os.path.join(cache, i + '.txt')): bad[i] = 'no page'; continue
        o, why = draft(i, cache)
        if o: T[i] = o
        else: bad[i] = why
    if A: return [print(i, *other_titles(i, cache), sep='\t') for i in bad if bad[i] != 'no page' or i in open(os.path.join(cache, 'MISSING')).read().split('\n')]
    done = {f[:-5] for f in os.listdir(os.path.join(R, 'site/atlas')) if f.endswith('.json')}; idx = []; ALL = {}
    for i, o in T.items():
        n = {k: len(o[k] or []) for k in ('eras', 'population', 'events', 'people', 'buildings')}; n['rulers'] = len({(x[0], x[2]) for v in o['states'] or [] for x in v['rulers'] or []})
        idx.append({'id': i, 'name': o['name'], 'at': o['at'], 'region': o['region'], 'first': min([e['year'] for e in o['events'] or []], default=None), **n})
        for v in o['states'] or []:  # the rulers of a state are written once, in states.json
            q = ALL.setdefault(v['state'] + ' ' + v['from'], {'id': len(ALL), 'state': v['state'], 'from': v['from'], 'rulers': {}}); q['rulers'].update({(x[0], x[2]): x for x in v.pop('rulers') or []}); v['id'] = q['id']; v.pop('from')
        open(os.path.join(OUT, i + '.json'), 'w', encoding='utf8').write(write(o))
    open(os.path.join(OUT, 'states.json'), 'w', encoding='utf8').write(write({'about': 'Who held a place and when, by rough borders, and the rulers: name, title, first year, last year. Wikidata, CC0.', 'states': [{**q, 'rulers': sorted(q['rulers'].values(), key=lambda x: x[2])} for q in ALL.values()]}))
    open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8').write(write({'total': len(ROSTER), 'drafts': len(idx), 'without': bad, 'cities': idx}))
    s = lambda k: sum(c[k] for c in idx)
    print(len(idx), 'drafts,', len(bad), 'without;', *(f'{s(k)} {k}' for k in ('eras', 'population', 'events', 'people', 'buildings', 'rulers')))
    for w in sorted({v.split(':')[0] for v in bad.values()}): print('  ', w, sum(v.split(':')[0] == w for v in bad.values()))
if __name__ == '__main__': main()
