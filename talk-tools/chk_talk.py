import json,re,sys
T={'jobs','trade','prices','tax','ranks','power','conflict','neighbours','food','homes','health','school','law','customs','mood','leisure','climate','world'}
G={'economy':{'jobs','trade','prices','tax','ranks'},'politics':{'power','conflict','neighbours'},'living':{'food','homes','health','school','law','customs'},'mood':{'mood','leisure'},'climate':{'climate'},'world':{'world'}}
f=sys.argv[1];d=json.load(open(f));E=[];W=[];src=d.get('src',{});used=set()
def srcs(o,w):
    s=o.get('s');s=s if isinstance(s,list) else [s]
    for k in s:
        if k not in src:E.append(f'{w}: unknown source {k}')
        used.add(k)
def span(o,w):
    a,b=o.get('from'),o.get('to')
    if not isinstance(a,int) or not isinstance(b,int) or a>=b or a==0:E.append(f'{w}: bad years {a} {b}')
    elif b-a>700:W.append(f'{w}: spans {b-a} years, is it true for all of them?')
def bc(m):return -int(m[1]) if m[2] else int(m[1])
def words(t,y,w):
    for m in re.finditer(r'\b(\d{3,4})\b(?!\s*(?:dirham|dinar|people|men|women|houses|shops|pounds|years|days|miles|km|kilomet|metres|meters|soldiers|troops|boats|ships|slaves|baths|mosques|workers))( ?BC)?',t):
        v=bc(m)
        if v>y+1 and v<2100 and y<v and (y>0 or v<0 or m[2]):W.append(f'{w}: says {m[0]}, after {y}: {t[:90]}')
    m=re.search(r'\b(until|later|would become|eventually|today|modern|nowadays|historian|scholars think|archaeolog|excavat|ruins?|century|centuries|medieval|ancient|era|period|lasted|survives?|still stands|by then|at the time)\b',t,re.I)
    if m:W.append(f'{w}: "{m[0]}": {t[:110]}')
    if len(t)>330:W.append(f'{w}: long ({len(t)})')
    if '—' in t or '–' in t:E.append(f'{w}: dash')
for k,v in src.items():
    if not(isinstance(v,list) and len(v)==2 and re.match(r'https://[^\s]+$',v[1])):E.append(f'src {k}: bad {v}')
seen=set()
for i,o in enumerate(d.get('facts',[])):
    w=f'fact {i}'
    if o.get('t') not in T:E.append(f'{w}: topic {o.get("t")}')
    span(o,w);srcs(o,w);words(o['text'],o.get('from') or 0,w)
    if o['text'] in seen:E.append(f'{w}: twice')
    seen.add(o['text'])
for i,o in enumerate(d.get('news',[])):
    w=f'news {i}';srcs(o,w)
    if not isinstance(o.get('year'),int):E.append(w+': year')
    else:words(o['text'],o.get('to') or o['year'],w)
for i,o in enumerate(d.get('names',[])):span(o,f'names {i}');srcs(o,f'names {i}')
ids=set()
for o in d.get('people',[]):
    w='person '+str(o.get('id'));span(o,w);srcs(o,w);words(o.get('work',''),o.get('from') or 0,w)
    if o.get('id') in ids:E.append(w+': twice')
    ids.add(o.get('id'))
    if o.get('rank') not in('poor','middling','rich') or o.get('sex') not in('m','f','any') or not o.get('role') or not o.get('work'):E.append(w+': missing fields')
for k in set(src)-used:W.append('unused source '+k)
y0,y1=(int(sys.argv[2]),int(sys.argv[3])) if len(sys.argv)>3 else (min([o['from'] for o in d['facts']] or [0]),max([o['to'] for o in d['facts']] or [0]))
inn=lambda o,y:o['from']<=y<o['to']
print('year  facts',*G,'people f names');st=max(10,(y1-y0)//16)
for y in range(y0,y1+1,st):
    F=[o for o in d['facts'] if inn(o,y)];P=[o for o in d.get('people',[]) if inn(o,y)]
    print(y,len(F),*[sum(o['t'] in G[g] for o in F) for g in G],len(P),sum(o['sex']!='m' for o in P),sum(inn(o,y) for o in d.get('names',[])),'missing:',' '.join(sorted(T-{o['t'] for o in F})))
print(f"facts {len(d['facts'])} news {len(d.get('news',[]))} people {len(d.get('people',[]))} sources {len(src)}")
for x in W:print('warn',x)
for x in E:print('ERROR',x)
print('errors',len(E))
