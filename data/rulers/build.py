#!/usr/bin/env python3
"""Merge every names/guide source into compact page data. Safe to rerun: reads sources, rewrites next/data/hist.txt and guide.json only.
usage: python3 build.py"""
import csv,json,re,glob,gzip,math,collections,unicodedata,os,sys
W='/root/w';H=W+'/hist';NX=W+'/next';OUT=os.environ.get('OUT',W+'/v3b_data/data')
GDIR=os.environ.get('GUIDE',NX+'/guide')
MINY,MAXY=-10000,1901
warn=[]
def strip(s): return ''.join(c for c in unicodedata.normalize('NFD',s) if not unicodedata.combining(c))
def key(s): return re.sub(r'[^a-z0-9\u0600-\u06ff]','',strip(s).lower().replace('ß','ss').replace('ł','l').replace('ø','o').replace('đ','d').replace('æ','ae').replace('ı','i'))
def isar(s): return any('\u0600'<=c<='\u06ff' for c in s or '')
AR=dict(zip('بتثجحخدذرزسشصضطظعغفقكلمنهةويىگپچژڤ','bttghkddrzsSsdtdXgfkklmnhhwyygbSSf'))
def skel(x):
    if isar(x): o=''.join(AR.get(c,'') for c in re.sub(r'^ال','',x))
    else:
        x=re.sub(r'^(al|as|ad|at|ar|an|el|az)[- ]','',strip(x.lower().replace('š','sh').replace('ġ','g').replace('ḫ','kh').replace('č','ch').replace('ǧ','j')))
        for a,b in (('sh','S'),('ch','S'),('kh','k'),('gh','g'),('th','t'),('dh','d'),('ph','f'),('q','k'),('c','k'),('j','g'),('v','f'),('p','b')): x=x.replace(a,b)
        o=re.sub(r'[^bdfghklmnrstwyzS]','',x)
    o=re.sub(r'[hwyX]','',o);return re.sub(r'(.)\1+',r'\1',o)
def km(a,b,c,d):
    x=abs(b-d); x=360-x if x>180 else x
    return 111.2*math.hypot(a-c,x*math.cos(math.radians((a+c)/2)))
class P: # one place
    __slots__='la lo cc ar n f e cid per pops size alias src rank approxf doc seen'.split()
    def __init__(s,la,lo,cc,n,ar=''):
        s.la,s.lo,s.cc,s.n,s.ar=la,lo,cc,n,ar;s.f=s.e=s.cid=s.seen=None;s.per=[];s.pops={};s.size=[];s.alias=set();s.src=set();s.rank=0;s.approxf=1;s.doc=None
PL=[];grid=collections.defaultdict(list)
def cell(la,lo): return (int(math.floor(la*4)),int(math.floor(lo*4)))
def add(p): PL.append(p);grid[cell(p.la,p.lo)].append(p);return p
def near(la,lo,r):
    k=int(r/111.2*4)+1;kx=min(40,int(r/111.2*4/max(.15,math.cos(math.radians(la))))+1);i,j=cell(la,lo);o=[]
    for a in range(i-k,i+k+1):
        for b in range(j-kx,j+kx+1):
            for p in grid.get((a,b),()):
                d=km(la,lo,p.la,p.lo)
                if d<=r:o.append((d,p))
    o.sort(key=lambda t:t[0]);return o
def names(p): return {key(p.n),key(p.ar)}|{key(x) for x in p.alias}|{key(q) for r in p.per for q in (r['ar'],*r['la'].split('/'))}-{''}
def same(a,b): # loose spelling match
    if a==b: return True
    if len(a)>4 and len(b)>4 and (a.startswith(b) or b.startswith(a)): return True
    return False
def match(la,lo,ks,r_name,r_any):
    c=near(la,lo,r_name)
    for d,p in c:
        n=names(p)
        if any(same(k,q) for k in ks for q in n if k and q): return p
    if c and c[0][0]<=r_any: return c[0][1]
    return None
# ---- source registry
SRC={};SL=[]
def src(s):
    if s not in SRC: SRC[s]=len(SL);SL.append(s)
    return SRC[s]
S_PL=src('pleiades');S_BU=src('buringh');S_RE=src('reba');S_RW=src('renamed');S_GN=src('geonames')
def srckey(t): # several sources in one field: the first is shown
    t=re.split(r';\s*',t.strip())[0].strip()
    if t.startswith('http'): return t.split(' ')[0]
    if t.lower().startswith('reba'): return 'reba'
    if t.lower().startswith('buringh'): return 'buringh'
    if t.lower().startswith('pleiades'): return 'pleiades'
    return 'wp:'+re.sub(r'^wikipedia:\s*','',t)
def enf(s): # the form shown: before the first slash, without a gloss in brackets
    a=[re.sub(r'\s+',' ',re.sub(r'\([^)]*\)?','',x)).strip(' ,') for x in (s or '').split('/')];a=[x for x in a if x];return a
def per(fr,to,ar,la,ap,s): return {'f':fr,'t':to,'ar':ar,'la':la,'ap':ap,'s':s}
I=lambda x:int(float(x)) if str(x).strip() not in('','None') else None

# ---- 1 curated TSVs
cur=0;curper=0
def read_tsv(f):
    G=collections.OrderedDict()
    for n,l in enumerate(open(f,encoding='utf8'),1):
        c=l.rstrip('\n').split('\t')
        if len(c)<2: continue
        try:
            if len(c)!=15: raise ValueError(f'{len(c)} fields')
            k,la,lo,cc,mar,ml,fo,en,a,b,nar,nl,sz,ap,so=[x.strip() for x in c]
            G.setdefault((k,cc),[]).append((float(la),float(lo),cc,mar,ml,I(fo),I(en),I(a),I(b),nar,nl,int(sz or 1),int(ap or 1),so))
            if I(a) is None: raise ValueError('no from')
        except Exception as e:
            G.get((c[0],c[3] if len(c)>3 else ''),[]) and G[(c[0],c[3])] and None
            warn.append(f'{os.path.basename(f)}:{n} {e}')
    return G
files=[f for f in sorted(glob.glob(NX+'/names/*.tsv')) if not os.path.basename(f).startswith('_')]
for f in files:
    for (k,cc),R in read_tsv(f).items():
        R=[r for r in R if r[7] is not None]
        if not R: continue
        R.sort(key=lambda r:r[7]);la,lo=R[0][0],R[0][1];ks={key(k),key(R[0][3]),key(R[0][4])}
        p=match(la,lo,ks,12,-1)
        if p: # two regions wrote the same place: keep the fuller one
            if sum(1 for r in p.per)>=len(R):
                p.alias|={x for r in R for x in (r[9],*r[10].split('/'))};continue
            p.alias|={x for r in p.per for x in (r['ar'],*r['la'].split('/'))};p.per=[];p.size=[]
        else: p=add(P(la,lo,cc,R[0][4] or k,R[0][3]));cur+=1
        p.n,p.ar=R[0][4] or k,R[0][3];p.alias.add(k)
        fo=[r[5] for r in R if r[5] is not None];en=[r[6] for r in R if r[6] is not None];p.f=min(fo) if fo else None;p.e=max(en) if en else None;p.rank=2
        last=None
        for r in R:
            a,b=r[7],r[8]
            if last is not None and a<last: warn.append(f'{os.path.basename(f)} overlap {k} {a}');a=last
            if b is not None and b<=a: continue
            s=src(srckey(r[13]))
            if p.per and p.per[-1]['ar']==r[9] and p.per[-1]['la']==r[10] and p.per[-1]['t']==a: p.per[-1]['t']=b
            else: p.per.append(per(a,b,r[9],r[10],r[12],s));curper+=1
            p.size.append((a,b,r[11]));last=b if b is not None else MAXY
        q=p.per[-1] if p.per else None
        if p.e is None and q and q['t'] is not None and q['t']<1850 and same(key(q['la'].split('/')[0].split('(')[0]),key(p.n)): p.e=q['t'] # the name everyone still uses stops being used: the place was abandoned
# ---- 2 places.js known list
kn=json.load(open(H+'/known.json')) if os.path.exists(H+'/known.json') else []
for v in kn:
    ks={key(v['n'])}|{key(a) for a in v['ar']};p=match(v['la'],v['lo'],ks,15,-1)
    if not p: p=add(P(v['la'],v['lo'],v['c'],v['n'],v['ar'][0]));p.rank=1
    p.alias|=set(v['ar'])|{v['n']};p.doc=v['n']
    if p.f is None: p.f=v['f']
    if p.e is None and v.get('end'): p.e=v['end']
    if not p.size: p.size=[(p.f,p.e,3 if v.get('city') else 2)]
# ---- 3 Reba et al. (Chandler, Modelski)
RP={r['place_id']:r for r in csv.DictReader(open(H+'/lc/data/places.csv',encoding='utf8'))};RE=collections.defaultdict(dict)
for r in csv.DictReader(open(H+'/lc/data/estimates.csv',encoding='utf8')):
    y=int(float(r['year']));v=float(r['population'])
    if y<=1900 and v>0: RE[r['place_id']].setdefault(y,[]).append(v)
nre=0
for i,d in RE.items():
    r=RP[i]
    try: la,lo=float(r['lat']),float(r['lon'])
    except ValueError: continue
    if lo>0 and r['country'] in('Mexico','Canada','United States of America'): lo=-lo # a lost minus sign in the source
    ks={key(r['name'])}|{key(x) for x in r['other_names'].split(',') if x.strip()}
    p=match(la,lo,ks,25,3)
    if not p: p=add(P(la,lo,'',r['name']));nre+=1
    p.alias|={r['name']}|{x.strip() for x in r['other_names'].split(',') if x.strip() and '?' not in x}
    for y,v in d.items(): p.pops.setdefault(y,[]).extend((x,S_RE) for x in v)
# ---- 4 Buringh
ISO=None;BU=collections.OrderedDict()
for l in open(H+'/s/bur.txt',encoding='utf-16').read().split('\n')[1:]:
    c=l.split('@')
    if len(c)<12: continue
    try: la,lo,y,v=float(c[5].replace(',','.')),float(c[6].replace(',','.')),int(c[8]),float(c[9].replace(',','.') or 0)
    except ValueError: continue
    if y>1900: continue
    b=BU.setdefault((c[0],c[3]),{'la':la,'lo':lo,'alt':c[1],'d':{}})
    if v>=1: b['d'][y]=(v*1000,'imputed' in c[11] or 'proxied' in c[11])
nbu=0
for (n,co),b in BU.items():
    if not b['d']: continue
    alt=[x.strip() for x in b['alt'].split(',') if x.strip()]
    p=match(b['la'],b['lo'],{key(n)}|{key(x) for x in alt},35,2.5) # the 2021 file has a few shifted coordinates
    if not p: p=add(P(b['la'],b['lo'],'',n));nbu+=1
    p.alias|={n}|{x for x in alt if '?' not in x}
    if S_RE in {s for L in p.pops.values() for _,s in L}: # keep both, both are shown as a range
        pass
    for y,(v,im) in b['d'].items():
        if not im or not p.pops.get(y): p.pops.setdefault(y,[]).append((v,S_BU))
# region guides may carry more city populations
GF=[f for f in sorted(glob.glob(GDIR+'/*.json'))];GD={}
for f in GF:
    try: GD[os.path.basename(f)[:-5]]=json.load(open(f,encoding='utf8'))
    except Exception as e: warn.append(f'{f}: {e}')
npop=0
for g,d in GD.items():
    for q in d.get('pops',[]):
        try:
            p=match(q['lat'],q['lon'],{key(q['key'])},20,3)
            if not p: p=add(P(q['lat'],q['lon'],'',q['key']))
            u=d.get('src',{}).get(q.get('s'),['',''])[1];s=src(u or 'guide')
            if q['year']<=1900: p.pops[q['year']]=[(q['lo'],s),(q['hi'],s)];npop+=1
        except Exception as e: warn.append(f'{g} pops {q}: {e}')
# ---- 5 modern gazetteer: link, Arabic name, country
C=[]
for i,l in enumerate(open(NX+'/data/cities.csv',encoding='utf8').read().split('\n')[1:]):
    c=l.split(',')
    if len(c)<6 or not c[2]: C.append(None);continue
    C.append((c[0],c[1].split('/')[0],float(c[2]),float(c[3]),float(c[4] or 0),c[5]))
cg=collections.defaultdict(list)
for i,c in enumerate(C):
    if c: cg[cell(c[2],c[3])].append(i)
used={}
def link(p,rn=20,ra=2.2):
    i,j=cell(p.la,p.lo);best=None;ks=names(p)
    for a in range(i-1,i+2):
        for b in range(j-2,j+3):
            for q in cg.get((a,b),()):
                c=C[q];d=km(p.la,p.lo,c[2],c[3]);nm=any(same(key(c[0]),k) or (c[1] and key(c[1])==k) for k in ks if k)
                if d<=(rn if nm else ra):
                    s=(1000 if nm else 0)-d+math.log10(c[4]+1)*(3 if nm else 1)
                    if best is None or s>best[0]: best=(s,q,nm)
    return best
for p in sorted(PL,key=lambda p:-p.rank):
    b=link(p)
    if b:
        q=b[1]
        if q in used: 
            if not p.cc: p.cc=C[q][5]
            continue
        used[q]=p;p.cid=q
        if not p.cc: p.cc=C[q][5]
        if not p.ar and b[2]: p.ar=C[q][1]
        elif not p.ar and km(p.la,p.lo,C[q][2],C[q][3])<2.2 and p.rank==0: p.ar=C[q][1];p.alias.add(C[q][0])
        if p.rank==0: p.la,p.lo=C[q][2],C[q][3];p.n=C[q][0] if b[2] and not re.search('Borough|County|District|Municip',C[q][0]) else p.n
# ---- 6 Pleiades
R=lambda f:csv.DictReader(open(f'{H}/gis/{f}.csv',encoding='utf-8-sig'))
ty=collections.defaultdict(set)
for t in R('places_place_types'): ty[t['place_id']].add(t['place_type'])
SET={'settlement','urban','city','polis','fortified-settlement','tell','oppidum','colony','port','town','township','emporium'}
BIG={'urban','port','fortified-settlement','theatre','amphitheatre','city-center','colony','city-wall','architecturalcomplex'}
MOD={'en','it','fr','de','es','tr','el','ro','pt','ru','ca','bg','hr','pl','uk','sq','mk','sr','he','hu','nl','ka','hy','ku','zh','arz'}
con=collections.Counter()
nm=collections.defaultdict(list)
for x in R('names'):
    if x['name_type'] in('ethnic','unknown','undefined'): continue
    nm[x['place_id']].append(x)
npl=nplm=0;pper=0
def clean(s): return re.sub(r'\s+',' ',s.replace('\u200e','').strip())
for q in R('places'):
    t=ty.get(q['id'],set())
    if not t&SET or 'unlocated' in t or 'settlement-modern' in t and len(t)==1: continue
    if not q['representative_latitude'] or q['location_precision'] not in('precise','rough'): continue
    la,lo=float(q['representative_latitude']),float(q['representative_longitude']);N=nm.get(q['id'],[])
    title=clean(q['title']).replace('*','').replace('[','').replace(']','');anc=[];mod=[];arb=[]
    for x in N:
        l=x['language_tag'];r=clean(x['romanized_form_1']);a=clean(x['attested_form'])
        if isar(a): arb.append(a)
        if not r or not re.match(r"^[A-Za-zÀ-ɏḀ-ỿʿʾ‘’'][^\[\]?*(){}\d]*$",r) or len(r)>30 or len(r)<3: continue
        lo_,hi=x['year_after_which'],x['year_before_which']
        if lo_=='' or hi=='': mod.append(r);continue
        lo_,hi=int(lo_),int(hi)
        if l in('ota','fa') and not (25<=la<=48 and 18<=lo<=50 or 24<=la<=38 and -3<=lo<=36): continue
        if lo_>=1600 or l in MOD: mod.append(r);continue
        if l in('ar','arb','arz','fa','ota'): lo_=max(lo_,1300 if l=='ota' else 620)
        if hi<=lo_: continue
        sc=(3 if key(r)==key(title.split('/')[0]) else 0)+(1.5 if l in('','la','grc') else 0)+(1 if x['association_certainty']=='certain' else 0)+(1 if x['transcription_accuracy']=='accurate' else 0)-(0.5 if ' ' in r else 0)
        anc.append((max(MINY,lo_),min(hi,1900),r,sc,isar(a) and a or ''))
    ks={key(x) for x in [*title.split('/'),*mod,*[a[2] for a in anc]]}-{''}
    p=match(la,lo,ks,7,-1)
    # build the timeline: at each moment the best attested name
    cuts=sorted({y for a in anc for y in a[:2]});T=[]
    for a,b in zip(cuts,cuts[1:]):
        c=[n for n in anc if n[0]<=a and n[1]>=b]
        if not c: continue
        n=max(c,key=lambda n:(n[3],-(n[1]-n[0]),n[2]))
        if T and T[-1]['la']==n[2] and T[-1]['t']==a: T[-1]['t']=b
        else: T.append(per(a,b,n[4] if a>=600 else '',n[2],1,S_PL))
    if p:
        nplm+=1;p.alias|={x for x in [*mod,*arb,*[a[2] for a in anc]]};p.src.add(S_PL)
        if p.rank<2 or not p.per: # extend a place that has no curated names
            if len(T)>len(p.per): p.per=T[:7];pper+=len(p.per)
        if p.f is None and T and p.rank<2: p.seen=min(p.seen or 9999,T[0]['f'])
        continue
    if not T: continue
    p=add(P(la,lo,'',title.split('/')[0].strip()));npl+=1;p.per=T[:7];pper+=len(p.per);p.rank=-1;p.alias|=set(mod)|set(arb);p.src.add(S_PL);p.seen=T[0]['f'];p.e=None if T[-1]['t']>=1800 else T[-1]['t']
    b=link(p,6,1.2)
    if b:
        c=C[b[1]];p.cc=c[5]
        if b[1] not in used:
            used[b[1]]=p;p.cid=b[1];p.ar=c[1];p.n=c[0];p.e=None
    z=2 if len(t&BIG)>=2 or len(N)>=9 else 1;p.size=[(p.seen,p.e,z)]
# ---- 7 renamed-world (Wikidata, CC0): dated names before 1900 for places already here or real towns
yr=lambda s:(lambda m:int(m.group(1)) if m else None)(re.match(r'"?([+-]?\d{4,})-',s))
PREF=['en','fr','de','es','it','pt','nl','pl','cs','hu','ro','tr','sv','nb','fi','hr','la','da']
Q=collections.defaultdict(list)
for l in gzip.open(H+'/rw/data/raw/renamed.tsv.gz','rt'):
    c=l.rstrip('\n').split('\t')
    if len(c)<8 or not c[2].startswith('POINT'): continue
    m=re.match(r'"(.*)"@([\w-]+)$',c[5])
    if not m: continue
    a,b=yr(c[6]),yr(c[7])
    if a is None and b is None: continue
    if not ((a is not None and a<1900) or (b is not None and 1500<b<=2010)): continue
    Q[c[0]].append((c[1].strip('"').split('"@')[0],c[2],m.group(1),m.group(2),a,b))
nrw=0
for q,L in Q.items():
    lab=L[0][0];g=re.match(r'POINT\((\S+) (\S+)\)',L[0][1])
    if not g: continue
    lo,la=float(g[1]),float(g[2]);ks={key(lab)}-{''}
    c=[(d,p) for d,p in near(la,lo,8) if key(lab) in names(p)] if ks else []
    if c: p=c[0][1]
    else:
        t=P(la,lo,'',lab);b=link(t,8,-1)
        if not b or C[b[1]][4]<60 or b[1] in used: continue
        t.cc,t.ar,t.cid=C[b[1]][5],C[b[1]][1],b[1];p=t
    if p.rank==2 and len(p.per)>0: 
        p.alias|={x[2] for x in L if x[3] in PREF or x[3]=='ar'};continue
    best={}
    for _,_,n,l,a,b in L:
        if l not in PREF or len(n)>32 or re.search(r'\b(city|commune|municip|district|county|kommune|gemeinde|stadt|town of|village|borough)\b',n,re.I): continue
        if a is None: a=max(1500,p.seen or p.f or 1500) if b and b<=1900 else 1800
        if a>=1900: continue
        k=(a,b if b and b<=1900 else None);w=PREF.index(l)
        if k not in best or w<best[k][0]: best[k]=(w,n,l)
    T=[]
    for (a,b),(w,n,l) in sorted(best.items(),key=lambda t:(t[0][0],t[0][1] or 9999)):
        if T and (T[-1]['t'] is None or a<T[-1]['t']):
            if a<=T[-1]['f']: continue
            T[-1]['t']=a
        T.append(per(a,b,n if l=='ar' else '',n if l!='ar' else '',1,S_RW))
    T=[t for t in T if key(t['la'] or t['ar'])!=key(p.n)] 
    if not T: continue
    if p is not (c and c[0][1]): add(p);used[p.cid]=p;p.size=[(T[0]['f'],None,1)]
    if p.per:
        T=[t for t in T if t['f']>=(p.per[-1]['t'] or 9999)]
    if not T: continue
    p.per+=T;p.per.sort(key=lambda t:t['f']);nrw+=len(T);p.src.add(S_RW);p.seen=min(p.seen or 9999,T[0]['f'])
# ---- sizes by era from population ranks
YS=[-3500,-3000,-2500,-2000,-1500,-1200,-1000,-800,-600,-430,-200,1,100,200,361,500,622,700,800,900,1000,1100,1200,1300,1400,1500,1550,1600,1650,1700,1750,1800,1825,1850,1875,1900]
for p in PL: p.pops={y:sorted(L) for y,L in p.pops.items()}
def popat(p,y):
    if not p.pops: return None
    K=sorted(p.pops);g=lambda k:math.exp(sum(math.log(max(1,v)) for v,_ in p.pops[k])/len(p.pops[k]))
    if y<K[0] or y>K[-1]+60: return None
    for a,b in zip(K,K[1:]):
        if a<=y<=b:
            if b-a>450: return g(a) if y-a<150 else g(b) if b-y<60 else None
            t=(y-a)/(b-a);return math.exp(math.log(g(a))*(1-t)+math.log(g(b))*t)
    return g(K[-1])
cl={}
for y in YS:
    v=sorted(((popat(p,y),id(p)) for p in PL if p.pops and popat(p,y)),reverse=True);n=len(v)
    for i,(q,k) in enumerate(v):
        s=5 if i<10 else 4 if i<45 and q>=8000 else 3 if (i<220 and q>=6000) else 2 if q>=3000 else 1
        cl[(k,y)]=s
for p in PL:
    if not p.pops: continue
    D=[]
    for i,y in enumerate(YS):
        s=cl.get((id(p),y))
        if s: D.append((y,s))
    if not D and p.pops: D=[(min(p.pops),2)]
    st=[]
    for i,(y,s) in enumerate(D):
        if not st or st[-1][1]!=s: st.append((y,s))
    if p.rank==2 and p.size:
        continue # curated sizes stay
    a=min(p.pops);p.seen=min(p.seen if p.seen is not None else 9999,a);old=p.size;p.size=[]
    if p.seen<st[0][0]: p.size.append((p.seen,st[0][0],min(st[0][1],2)))
    for i,(y,s) in enumerate(st): p.size.append((y,st[i+1][0] if i+1<len(st) else None,s))
    z=max(p.pops) # counts stop: no longer counted among the big ones; a site without a modern town ends there
    if z<1750 and (p.e is None or p.e>z+200):
        if p.e is None and p.cid is None and p.f is None: p.e=max(z+150,(p.per[-1]['t'] or z) if p.per else z)
        if p.e is None or p.e>z+200: p.size.append((max(z+200,p.size[-1][0]+1),None,min(2,p.size[-1][2])))
for p in PL: # a site with no town today and nothing known after its last count
    if p.e is None and p.cid is None and p.doc is None and p.pops and not any(r['t'] is None for r in p.per):
        z=max(max(p.pops),max((r['t'] for r in p.per),default=-9999))
        if z<1700: p.e=z+150;p.size=[x for x in p.size if x[0] is None or x[0]<p.e]
for p in PL:
    if p.rank==2 and p.e is None and p.cid is None and p.doc is None and not p.pops and p.per and p.per[-1]['t'] is not None and p.per[-1]['t']<1700: p.e=p.per[-1]['t']+50
# ---- the same name before and after a gap was in use in between; a last known name equal to today's runs on
def eq(a,b): return key(a['la'].split('/')[0])==key(b['la'].split('/')[0]) or (a['ar'] and key(a['ar'])==key(b['ar'])) or len(skel(a['la'].split('/')[0]))>1 and skel(a['la'].split('/')[0])==skel(b['la'].split('/')[0]) and key(a['la'])[:2]==key(b['la'])[:2]
for p in PL:
    if p.rank==2 or not p.per: continue
    o=[]
    for r in p.per:
        if o and eq(o[-1],r): o[-1]['t']=r['t'];o[-1]['ar']=o[-1]['ar'] or r['ar'];o[-1]['ap']=1
        else: o.append(r)
    p.per=o;l=o[-1]
    if l['t'] is not None and p.e is None and p.cid is not None and (key(l['la'].split('/')[0])==key(p.n) or p.ar and len(skel(l['la']))>1 and skel(l['la'].split('/')[0])==skel(p.ar)): l['t']=None
# ---- English forms
FIX={'Yadz':'Yazd','Hamadān':'Hamadan','İznik':'Iznik','İzmit':'Izmit','Archaia Korinthos':'Corinth','Thiva':'Thebes'}
AW=set('TN DZ MA LY EG SD SY LB PS JO IQ KW SA YE OM AE QA BH IR AF PK EH MR IL'.split()) # places whose people wrote Arabic letters: native form kept beside the name
ENG={'Constantinopolis':'Constantinople','Konstantinoupolis':'Constantinople','Byzantion':'Byzantium','Lutetia Parisiorum':'Lutetia','Parisius':'Paris','Thessalonike':'Thessalonica','Selanik':'Salonica','Kostantiniyye':'Constantinople','Athenai':'Athens','Korinthos':'Corinth','Thebai':'Thebes','Roma':'Rome','Neapolis (Napoli)':'Naples','Venetia':'Venice','Mediolanum':'Mediolanum','Marakanda':'Maracanda','Khanbalik':'Khanbaliq','Smyrne':'Smyrna','Ephesos':'Ephesus','Miletos':'Miletus','Pergamon':'Pergamon','Halikarnassos':'Halicarnassus','Trapezous':'Trebizond','Nikaia':'Nicaea','Nikomedeia':'Nicomedia','Antiocheia':'Antioch','Alexandreia':'Alexandria','Hierosolyma':'Jerusalem','Damaskos':'Damascus','Kyrene':'Cyrene','Karthago':'Carthage','Colonia Iulia Carthago':'Carthage','Colonia Iulia Concordia Carthago':'Carthage','Carthago':'Carthage','Syrakousai':'Syracuse','Massalia':'Massalia','Philippoupolis':'Philippopolis','Rhodos':'Rhodes','Sparte':'Sparta','Knosos':'Knossos','Ankyra':'Ancyra','Kaisareia':'Caesarea','Mun. Vindobona':'Vindobona','Tarsos':'Tarsus','Tarquinii':'Tarquinii','Thebae':'Thebes'}
# today's English name simply written the local way
LOCAL=set("Sankt Petersburg|Dimashq|Dimashq al-Sham|ar-Rayy|Sao Sebastiao do Rio de Janeiro|Napoli|Bruocsella|Lisboa|Sao Paulo dos Campos de Piratininga|Fiorenza|Firenze|Florentia Tuscorum|Venetiae|Tpilisi|Bayt al-Maqdis|al-Quds|al-Quds al-Sharif|Kirman|Hemedan|al-Mawsil|Tinbuktu|Taurinum|Straßburg|Strasburg|Strateburgum|Padova|Mantova|Bruggia|Reggio di Calabria|Reggio nell'Emilia|Freie und Hansestadt Lübeck|Irbil|Mocambique|Suba|Genova|Milano|Torino|Bizanzio|Moskva|Warszawa|Praha|Wien|München|Köln|al-Iskandariyya|al-Basra|al-Kufa|al-Raqqa|Nyizsnyij Novgorod|Derbend|Qumm|Ruha|Tırnova|Sevilla|Marsilia|Belgrad|Beograd|Bucuresti|Athina|Roma|Halab|Hims|Hama|Dimyat|Makka|al-Madina|Uchqubo".split('|'))
SOFT=str.maketrans('āēīōūĀĒĪŌŪḥḤḍḌṣṢṭṬẓẒḳḲṛṇḷḫġḏṯẖ','aeiouAEIOUhHdDsStTzZkKrnlhgdth','ʿʾ')
for p in PL:
    p.alias|={x for x in re.findall(r'\(([^)]*)\)',p.n) if len(x)<22};m=enf(p.n);p.n=m[0] if m else p.n;p.alias.add(p.n);p.n=FIX.get(p.n,p.n);p.alias|=set(m[1:])
    o=[]
    for r in p.per:
        f=enf(r['la'])
        if not f: p.alias.add(r['ar']);continue
        k=[i for i,x in enumerate(f) if key(x)==key(p.n)]
        if k and k[0] and (r['f']>=600 or r['t'] is None): f.insert(0,f.pop(k[0])) # today's name was already in use
        full=f[0]
        if re.search('[ḥḍṣṭẓḳʿʾāīū]',f[0]): f[0]=f[0].translate(SOFT)
        f[0]=ENG.get(strip(f[0]),f[0])
        if f[0] in LOCAL and r['f']>=400: f[0]=p.n
        if f[0]!=full: f.append(full)
        f=[x for i,x in enumerate(f) if x not in f[:i]]
        if r['f']>=600 and r['ar'] and key(r['ar'])==key(p.ar) and (p.cc in AW or skel(f[0])==skel(p.n)) and not (r['t'] and r['t']<1700): f[0]=p.n
        if key(f[0])==key(p.n): f[0]=p.n # only accents differ from today's name
        r['la']='/'.join(x for i,x in enumerate(f) if x not in f[:i]);o.append(r)
    q=[]
    for r in o: # neighbours that now read the same
        if q and q[-1]['la'].split('/')[0]==r['la'].split('/')[0] and q[-1]['t']==r['f']:
            if r['ar'] and r['ar']!=q[-1]['ar']: p.alias.add(r['ar'])
            q[-1]['t']=r['t'];continue
        q.append(r)
    p.per=q
# ---- write
def start(p): 
    c=[x for x in (p.f,p.seen,p.per[0]['f'] if p.per else None,p.size[0][0] if p.size else None) if x is not None];return min(c) if c else None
OUTL=[];stat=collections.Counter();periods=0;arper=0
def T(s): return (s or '').replace('\t',' ').replace('|',' ').replace(';',',').replace('\n',' ').strip()
def order(p): return (-max([s[2] for s in p.size] or [1]),-max([v for L in p.pops.values() for v,_ in L] or [5000 if p.rank==2 else 0]),-p.rank,p.n)
PL=[p for p in PL if start(p) is not None and start(p)<1900]
PL.sort(key=order)
for p in PL:
    a=start(p);e=p.e
    ps=[]
    for r in p.per:
        ar,la=T(r['ar']),T(r['la'])
        if not ar and p.ar and (key(la.split('/')[0])==key(p.n) or len(skel(la))>1 and skel(la)==skel(p.ar)): ar=p.ar # the same name, already known in Arabic letters
        if ar: arper+=1
        ps.append('~'.join([str(r['f']),'' if r['t'] is None else str(r['t']),ar,la,str(r['s'])+('a' if r['ap'] else '')]));periods+=1
    sz=[];
    for f,t,s in p.size: sz.append(f'{max(MINY,f if f is not None else a)}:{s}')
    pop=[]
    for y,L in sorted(p.pops.items()):
        v=[x for x,_ in L];lo_,hi=min(v),max(v);z=lambda x:f'{x/1000:.1f}'.rstrip('0').rstrip('.');pop.append(f'{y}:{z(lo_)}'+('' if hi<=lo_*1.05 else '-'+z(hi))+':'+','.join(str(s) for s in sorted({s for _,s in L})))
    shown={key(p.n),key(p.ar)}|{key(q) for r in p.per for q in (r['ar'],*r['la'].split('/'))};al=[];seen=set()
    for x in sorted(p.alias,key=len):
        k=key(x)
        if k and k not in shown and k not in seen and 2<len(x)<26 and len(al)<(6 if p.rank>=0 else 3): seen.add(k);al.append(T(x).replace('/',' '))
    OUTL.append('\t'.join([f'{round(p.la*100)}',f'{round(p.lo*100)}',p.cc,T(p.ar),T(p.n),str(a),'' if e is None else str(e),'' if p.cid is None else str(p.cid),str(p.rank)+('f' if p.f is not None else ''),';'.join(ps),';'.join(sz),';'.join(pop),'/'.join(al),p.doc or '']))
    stat['places']+=1;stat['size%d'%max([s[2] for s in p.size] or [1])]+=1;stat['with dated names']+=bool(p.per);stat['curated']+=p.rank==2;stat['arabic modern']+=bool(p.ar);stat['with pops']+=bool(p.pops)
CRED=[['pleiades','Pleiades','https://pleiades.stoa.org','CC BY 3.0'],['buringh','E. Buringh, European urban population 700 to 2000','https://doi.org/10.17026/dans-xzy-u62q','CC0'],['reba','Reba, Reitsma & Seto 2016 (Chandler, Modelski)','https://doi.org/10.1038/sdata.2016.34','CC BY 4.0'],['renamed','T. Hotham, The Renamed World (Wikidata)','https://github.com/Tristan-Hotham/renamed-world','CC0'],['geonames','GeoNames','https://www.geonames.org','CC BY 4.0']]
head={'n':len(OUTL),'cities':sum(1 for c in C if c),'src':SL,'credit':CRED}
open(OUT+'/hist.txt','w',encoding='utf8').write(json.dumps(head,ensure_ascii=False,separators=(',',':'))+'\n'+'\n'.join(OUTL)+'\n')
TRM={};TRN=[]
for f in glob.glob(W+'/tr/en/g_r_*.json'):
    try:
        a,b=json.load(open(W+'/tr/'+os.path.basename(f),encoding='utf8')),json.load(open(f,encoding='utf8'))
        if len(a)==len(b): TRM.update(zip(a,b))
        else: warn.append(f'{f}: {len(a)} strings, {len(b)} translated')
    except Exception as e: warn.append(f'{f}: {e}')
def tr(o):
    if isinstance(o,dict): return {k:tr(v) for k,v in o.items()}
    if isinstance(o,list): return [tr(v) for v in o]
    if isinstance(o,str) and isar(o):
        if o not in TRM: TRN.append(o)
        return TRM.get(o,o)
    return o
# ---- guide: one light file for regions, one per city stays as written
cur_guides=[g for g in GD if not g.startswith('r_') and not g.startswith('_')]
realms=[];rs=[];rsi={};ev=[]
def rsrc(d,s):
    v=d.get('src',{}).get(s)
    if not v: return None
    k=tuple(v)
    if k not in rsi: rsi[k]=len(rs);rs.append(v)
    return rsi[k]
for g,d in GD.items():
    if not g.startswith('r_') : continue
    for r in d.get('realms',[]):
        try:
            x={'n':r['name'],'f':r['from'],'t':r.get('to'),'a':[[a['cc'],a.get('box'),a.get('from'),a.get('to')] for a in r['areas']],'s':rsrc(d,r.get('s')),'g':g[2:]}
            if r.get('rs'): x['q']=rsrc(d,r['rs'][0])
            if r.get('capital'): x['c']=r['capital']
            if r.get('stateless'): x['z']=1
            if r.get('loose'): x['l']=1
            if r.get('rulers'): x['r']=[q[:4] for q in r['rulers']]
            if r.get('life'): x['i']=[{**{k:v for k,v in l.items() if k!='s'},'s':rsrc(d,l.get('s',r.get('s')))} for l in r['life']]
            realms.append(x)
        except Exception as e: warn.append(f'{g} realm {r.get("id")}: {e}')
    for q in d.get('events',[]):
        try: ev.append([q['from'],q.get('to'),q.get('cc'),q['text'],rsrc(d,q.get('s'))])
        except Exception as e: warn.append(f'{g} event {q}: {e}')
# rulers go into one small file per region, loaded for the place that is visited; guide.json keeps the states for all places
RX=collections.OrderedDict()
for k,x in enumerate(realms):
    if x.get('r'): RX.setdefault(x['g'],{})[str(k)]=x.pop('r');x['k']=x['g']
    x.pop('g')
GJ=tr({'src':rs,'cities':sorted(cur_guides),'realms':realms,'events':ev,'split':1})
if TRN: warn.append(f'{len(set(TRN))} guide strings have no English yet')
json.dump(GJ,open(OUT+'/guide.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
NR=0
for g,d in RX.items():
    NR+=sum(len(v) for v in d.values())
    json.dump(tr(d),open(OUT+f'/rulers_{g}.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
gz=lambda f:len(gzip.compress(open(f,'rb').read(),9))
print(dict(stat));print('curated new places',cur,'curated periods',curper,'| periods',periods,'with Arabic',arper,'| Reba only',nre,'Buringh only',nbu,'Pleiades only',npl,'merged',nplm,'renamed periods',nrw,'guide pops',npop)
print('hist.txt',os.path.getsize(OUT+'/hist.txt'),'gz',gz(OUT+'/hist.txt'),'| guide.json',os.path.getsize(OUT+'/guide.json'),'gz',gz(OUT+'/guide.json'),'realms',len(realms),'rulers',NR,{g:gz(OUT+f'/rulers_{g}.json') for g in RX},'city guides',len(cur_guides))
print('warnings',len(warn));print('\n'.join(warn[:int(os.environ.get('W','8'))]))
