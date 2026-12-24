import sys,json
f=sys.argv[1];d=json.load(open(f,encoding='utf8'));bad=0
def e(*a):
    global bad;bad+=1;print(*a)
S=d.get('src',{})
for k,v in S.items():
    if len(v)!=2 or not v[1].startswith('http'): e('src',k,v)
ar=lambda t:isinstance(t,str) and any('\u0600'<=c<='\u06ff' for c in t)
def spans(L,w,name='name'):
    for x in L:
        if not isinstance(x.get('from'),int) or (x.get('to') is not None and x['to']<x['from']): e(w,'years',x)
        if name and not ar(x.get(name)): e(w,'arabic',x)
        if 's' in x and x['s'] not in S: e(w,'unknown source',x.get('s'))
def over(L,w):
    L=sorted(L,key=lambda x:x['from'])
    for a,b in zip(L,L[1:]):
        if a.get('to') is None or b['from']<a['to']: e(w,'overlap',a.get('name'),b.get('name'),a.get('to'),b['from'])
if 'realms' in d:
    n=0
    for r in d['realms']:
        spans([r],'realm')
        if not r.get('areas'): e('no areas',r.get('id'))
        for a in r.get('areas',[]):
            if not a.get('cc') : e('area cc',r['id'])
        q=None
        for x in r.get('rulers',[]):
            n+=1
            if len(x)<4 or not ar(x[2]) or x[1]<x[0]: e('ruler',r['id'],x)
        for l in r.get('life',[]):
            for k in ('lang','rel','money','food','work'):
                if k in l and not ar(l[k]): e('life',r['id'],k)
    print('realms',len(d['realms']),'rulers',n,'pops',len(d.get('pops',[])),'events',len(d.get('events',[])),'problems',bad)
else:
    spans(d.get('states',[]),'state');over(d.get('states',[]),'state');spans(d.get('rulers',[]),'ruler');over(d.get('rulers',[]),'ruler');spans(d.get('life',[]),'life',None)
    for p in d.get('pop',[]):
        if not p['lo']<=p['hi'] or p.get('s') not in S: e('pop',p)
    for p in d.get('events',[]):
        if not ar(p.get('text')) or not isinstance(p.get('year'),int) or p.get('s') not in S: e('event',p)
    print(d['id'],'states',len(d.get('states',[])),'rulers',len(d.get('rulers',[])),'pop',len(d.get('pop',[])),'events',len(d.get('events',[])),'problems',bad)
