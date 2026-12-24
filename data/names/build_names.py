#!/usr/bin/env python3
"""Merge every names/guide source into compact page data. Safe to rerun: reads sources, rewrites next/data/hist.txt and guide.json only.
usage: python3 build.py"""
import csv,json,re,glob,gzip,math,collections,unicodedata,os,sys
W='/root/w';H=W+'/hist';NX=W+'/next';OUT=os.environ.get('OUT',W+'/v3c_data')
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
    __slots__='la lo cc ar n f e cid per pops size alias src rank approxf doc seen pid'.split()
    def __init__(s,la,lo,cc,n,ar=''):
        s.la,s.lo,s.cc,s.n,s.ar=la,lo,cc,n,ar;s.f=s.e=s.cid=s.seen=None;s.per=[];s.pops={};s.size=[];s.alias=set();s.src=set();s.rank=0;s.approxf=1;s.doc=None;s.pid=None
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
            G.setdefault((k,cc),[]).append((float(la),float(lo),cc,mar,ml,I(fo),I(en),I(a),I(b),nar,nl,int(sz or 0),int(ap or 0),so))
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
            r[11] and p.size.append((a,b,r[11]));last=b if b is not None else MAXY
        q=p.per[-1] if p.per else None
        if p.e is None and q and q['t'] is not None and q['t']<1850 and same(key(q['la'].split('/')[0].split('(')[0]),key(p.n)): p.e=q['t'] # the name everyone still uses stops being used: the place was abandoned
# ---- 2 places.js known list
kn=json.load(open(H+'/known.json')) if os.path.exists(H+'/known.json') else []
for v in kn:
    ks={key(v['n'])}|{key(a) for a in v['ar']};p=match(v['la'],v['lo'],ks,15,-1)
    if not p: p=add(P(v['la'],v['lo'],v['c'],v['n'],v['ar'][0]));p.rank=1
    p.alias|=set(v['ar'])|{v['n']};p.doc=v['n']
    if p.f is None: p.f=v['f']
    if p.e is None and v.get('end') and not (p.rank==2 and p.per and p.per[-1]['t'] is None and p.cid is None and p.per[-1]['f']>=v['end']): p.e=v['end']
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
        nplm+=1;p.pid=p.pid or q['id'];p.alias|={x for x in [*mod,*arb,*[a[2] for a in anc]]};p.src.add(S_PL)
        if p.rank<2 or not p.per: # extend a place that has no curated names
            if len(T)>len(p.per): p.per=T[:7];pper+=len(p.per)
        if p.f is None and T and p.rank<2: p.seen=min(p.seen or 9999,T[0]['f'])
        continue
    if not T: continue
    p=add(P(la,lo,'',title.split('/')[0].strip()));npl+=1;p.pid=q['id'];p.per=T[:7];pper+=len(p.per);p.rank=-1;p.alias|=set(mod)|set(arb);p.src.add(S_PL);p.seen=T[0]['f'];p.e=None if T[-1]['t']>=1800 else T[-1]['t']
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
# ---- 7b Wikidata (CC0): founding years of today's cities, Arabic labels of ancient places
def wy(s):
    m=re.match(r'(-?)(\d{4})',s or '')
    if not m: return None
    y=int(m[2]);return -(y+1) if m[1] else (y or None)
WI={}
for f in (H+'/wdq/inception.csv',H+'/names2/big.csv'):
    for r in csv.DictReader(open(f,encoding='utf8')):
        m=re.match(r'Point\((\S+) (\S+)\)',r.get('c') or '');y=wy(r.get('s'))
        if not m or not (r['i'] or '').startswith('http') or not r.get('en'): continue
        v=WI.setdefault(r['i'].rsplit('/',1)[1],[r['en'],r.get('ar') or '',float(m[2]),float(m[1]),[]])
        if y is not None: v[4].append(y)
nwf=nwn=0
for q,(en,ar,la,lo,ys) in WI.items():
    en=re.sub(r'\s*\(.*','',en);ys=[y for y in ys if y<1900]
    p=match(la,lo,{key(en)}|({key(ar)} if ar else set()),12,-1);w='https://www.wikidata.org/wiki/'+q
    if p:
        if ar: 
            if not p.ar and p.rank<2: p.ar=ar
            p.alias.add(ar)
        if ys and p.f is None:
            st=[x for x in (p.seen,min(p.pops) if p.pops else None,p.per[0]['f'] if p.per else None) if x is not None]
            if not st or min(ys)<min(st) and min(ys)>-800: p.f=min(ys);nwf+=1;p.src.add(src('wikidata'))
        continue
    if not ys: continue
    t=P(la,lo,'',en,ar);b=link(t,12,-1)
    if not b or b[1] in used or C[b[1]][4]<int(os.environ.get('MINPOP','100')): continue
    t.cc,t.cid,t.f=C[b[1]][5],b[1],min(ys);t.ar=ar or C[b[1]][1];t.size=[(min(ys),None,1)];add(t);used[b[1]]=t;nwn+=1
PA={r['p']:r['ar'] for r in csv.DictReader(open(H+'/wdq/pleiades_ar.csv',encoding='utf8')) if r.get('ar') and r.get('p')}
npa=0
for p in PL:
    a=PA.get(getattr(p,'pid',None) or '')
    if a:
        npa+=1
        if not p.ar and p.rank<2: p.ar=a
        p.alias.add(a)
print('wikidata founding set',nwf,'new places',nwn,'arabic labels on ancient places',npa)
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
        elif D and D[-1][1]>2 and y<max(p.pops): D.append((y,2))
    if not D and p.pops: D=[(min(p.pops),2)]
    st=[]
    for i,(y,s) in enumerate(D):
        if not st or st[-1][1]!=s: st.append((y,s))
    if p.rank==2 and p.size: continue # done just below
    a=min(p.pops);p.seen=min(p.seen if p.seen is not None else 9999,a);old=p.size;p.size=[]
    if p.seen<st[0][0]: p.size.append((p.seen,st[0][0],min(st[0][1],2)))
    for i,(y,s) in enumerate(st): p.size.append((y,st[i+1][0] if i+1<len(st) else None,s))
    z=max(p.pops) # counts stop: no longer counted among the big ones; a site without a modern town ends there
    if z<1750 and (p.e is None or p.e>z+200):
        if p.e is None and p.cid is None and p.f is None: p.e=max(z+150,(p.per[-1]['t'] or z) if p.per else z)
        if p.e is None or p.e>z+200: p.size.append((max(z+200,p.size[-1][0]+1),None,min(2,p.size[-1][2])))
for p in PL: # curated: counts lead where there are any, the hand-given size elsewhere
    if p.rank!=2 or not p.size: continue
    a0=min(x[0] for x in p.size if x[0] is not None);o=[];ks_=sorted(p.pops);cs=sorted({x[0] for x in p.size if x[0] is not None}|{x[1] for x in p.size if x[1] is not None and x[1]<1900}|{y for y in YS if y>=a0})
    for y in cs:
        c=[x for x in p.size if x[0]<=y and (x[1] is None or y<x[1])];b=c[-1][2] if c else (2 if p.cid is not None else 1)
        yy=max([k for k in YS if k<=y],default=None);v=cl.get((id(p),yy)) if yy is not None and ks_ and ks_[0]<=y else None
        if v: b=v if c or v<3 else v
        elif ks_ and ks_[0]<y<ks_[-1]: b=min(b,3)
        elif ks_ and y>ks_[-1]+250: b=min(b,2)
        elif not ks_ and c and p.cid is None and y-c[-1][0]>1000: b=1
        elif ks_ and y<ks_[0] and ks_[0]>1600: b=min(b,2)
        elif not ks_ and c and y-c[-1][0]>600: b=min(b,2)
        if y>=1850 and p.pops and max(p.pops)<1800: b=min(b,2)
        if y>=1850 and not p.pops: b=min(b,3)
        if not o or o[-1][2]!=b: o.append((y,None,b))
    p.size=o
for p in PL: # counted before its first dated name
    if p.rank==2 and p.pops and p.f is None and (not p.per or min(p.pops)<p.per[0]['f']): p.seen=min(p.seen if p.seen is not None else 9999,min(p.pops)); p.size=([(p.seen,None,2)] if not p.size or p.size[0][0]>p.seen else [])+p.size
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
E2={'Babilim': 'Babylon', 'Ninua': 'Nineveh', 'Hut-waret': 'Avaris', 'Inebu-hedj': 'Memphis', 'Men-nefer': 'Memphis', 'Unug': 'Uruk', 'Shushan': 'Susa', 'Sousa': 'Susa', 'Seleukeia': 'Seleucia', 'Ḫattuša': 'Hattusa', 'al-Fustat': 'Fustat', 'Ianua': 'Genoa', 'Balarm': 'Palermo', 'Waset': 'Thebes', 'Ḫalab': 'Aleppo', 'Qaisariya': 'Kayseri', 'Quniya': 'Konya', 'Isbahan': 'Isfahan', 'Tisfon': 'Ctesiphon', 'Syracusae': 'Syracuse', 'Bardašir': 'Kerman', 'Raiy': 'Rayy', 'Rhagai': 'Rhages', 'Per-Ramessu': 'Pi-Ramesses', 'Ḳara Āmid': 'Amid', 'Trapezounta': 'Trebizond', 'Maryab': 'Marib', 'Šapinuwa': 'Sapinuwa', 'Sidunu': 'Sidon', 'Kroton': 'Croton', 'Sardeis': 'Sardis', 'Sparda': 'Sardis', 'Djanet': 'Tanis', 'Ṣurru': 'Tyre', 'Iunu': 'Heliopolis', 'Mykenai': 'Mycenae', 'Nibru': 'Nippur', 'Ṭušpa': 'Tushpa', 'ko-no-so': 'Knossos', 'Zau': 'Sais', 'Anourogrammon Basileion': 'Anuradhapura', 'Kaneš': 'Kanesh', 'Zimbir': 'Sippar', 'Velch': 'Vulci', 'Tarchna': 'Tarquinia', 'Cisra': 'Caere', 'Velzna': 'Volsinii', 'Velathri': 'Volterra', 'ar-Raqqa': 'Raqqa', 'Selinous': 'Selinus', 'al-Massisa': 'Massisa', 'Nova Traiana Bostra': 'Bostra', 'Bijaya': 'Béjaïa', 'Lepcis Magna': 'Leptis Magna', 'Qurtuba': 'Córdoba', 'Ishbiliya': 'Seville', 'Madinat az-Zahra': 'Madinat al-Zahra', 'Leopoldstad': 'Léopoldville', 'Col. Augusta Treverorum': 'Augusta Treverorum', 'Alexandria@Merv': 'Alexandria Margiana', 'Antiochia@Merv': 'Antioch in Margiana'}
E2.update({'Dimašqa': 'Damascus', 'Orcha': 'Uruk', 'al-Ushbuna': 'Lisbon', 'Andouerpis': 'Antwerp', 'Ziz': 'Panormus', 'Balansiya': 'Valencia', 'Apaša': 'Ephesus', 'Hadrianoupolis': 'Adrianople', 'Edirne@Edirne': 'Edirne', 'Messene@Messina': 'Messana', 'Ḫalpa': 'Aleppo', 'Beroia@Aleppo': 'Beroea', 'Baruth': 'Beirut', 'Eusebeia': 'Caesarea Mazaca', 'Makka': 'Mecca', 'Marida': 'Mérida', 'Mopsouestia': 'Mopsuestia', 'ar-Ruha': 'Edessa', 'Širaz': 'Shiraz', 'Amēdi': 'Amida', 'Āmid': 'Amid', 'Tulaytula': 'Toledo', 'Kefe': 'Caffa', 'Colonia Laus Iulia Corinthus': 'Corinth', 'Tarša': 'Tarsus', 'Tarzu': 'Tarsus', 'Tyrus': 'Tyre', 'Sur@Tyre': 'Tyre', 'Arbuna': 'Narbonne', 'Neša': 'Kanesh', 'Antiocheia Mygdonia': 'Nisibis', 'Nasibin': 'Nisibis', 'Konstantia': 'Salamis', 'Thourioi': 'Thurii', 'te-qa': 'Thebes', 'Atiq': 'Utica', "'s-Gravenhage": 'The Hague', 'Takshashila': 'Taxila', 'Katane': 'Catana', 'Aitna': 'Aetna', 'Malaka': 'Malaca', 'Qart Hadasht': 'Carthago Nova', 'Qartajanna': 'Cartagena', 'Samarobriva Ambianorum': 'Samarobriva', 'Rhegion': 'Rhegium', 'Madinat Mayurqa': 'Mallorca', 'Sharish': 'Jerez', 'Karaly': 'Caralis', 'Perusna': 'Perusia', 'Marqasu': 'Marqasi', 'Germanikeia Kaisareia': 'Germanicia', 'Maraš': 'Marash', 'al-Mariyya': 'Almería', 'Colonia Iulia Pola': 'Pola', 'Aritim': 'Arretium', 'Hamat': 'Hamath', 'Epiphaneia': 'Epiphania', 'Lykopolis': 'Lycopolis', 'İşkodra': 'Scutari', 'Camulodunon': 'Camulodunum', 'Colonia Augusta Achaica Patrensis': 'Patrae', 'Odessos': 'Odessus', 'Per-Bastet': 'Bubastis', 'Kerkyra': 'Corcyra', 'Magnisiya': 'Magnesia', 'Per-Medjed': 'Oxyrhynchus', 'Pemdje': 'Oxyrhynchus', 'Peiraieus': 'Piraeus', 'Batalyaws': 'Badajoz', 'Colonia Aelia Mursa': 'Mursa', 'Khemenu': 'Hermopolis', 'Kition': 'Citium', 'Sao Paulo da Assuncao de Loanda': 'Luanda', 'Tarabulus al-Gharb': 'Tripoli', 'Urkeš': 'Urkesh', 'Curtun': 'Cortona', 'Jayyan': 'Jaén', 'Istija': 'Écija', 'Colonia Iader': 'Iader', 'Lefkoşa': 'Nicosia', 'Kandiye': 'Candia', 'Abu@Elephantine': 'Elephantine', 'Chalkis': 'Chalcis', 'Eğriboz': 'Negroponte', 'Avlonya': 'Valona', 'Ambrakia': 'Ambracia', 'Epidamnos': 'Epidamnus', 'Dyrrhachium': 'Dyrrachium', 'Purušḫanda': 'Purushanda', 'Barke': 'Barca', 'Philadelpheia': 'Philadelphia', 'Amaseia': 'Amasia', 'Amathous': 'Amathus', 'Anazarbos': 'Anazarbus', 'Attaleia': 'Attalia', 'Antaliya': 'Adalia', 'Atalya': 'Adalia', 'Sozousa': 'Sozusa', 'Colonia Ulpia Ratiaria': 'Ratiaria', 'Arados': 'Aradus', 'Asqalanu': 'Ascalon', 'Asqalan': 'Ascalon', 'Seleukeia pros to Euphrate': 'Seleucia on the Euphrates', 'Berenice Troglodytica': 'Berenice', 'Colonia Aelia Hadriana Augusta Bulla Regia': 'Bulla Regia', 'Gubla': 'Byblos', 'Iustiniana Prima': 'Justiniana Prima', 'Iustiniana Capsa': 'Capsa', 'ku-do-ni-ja': 'Cydonia', 'Kydonia': 'Cydonia', 'Hanya': 'Canea', 'Clevsin': 'Clusium', 'Kolophon': 'Colophon', 'Kyme@Cumae': 'Cumae', 'Cyrrus': 'Cyrrhus', 'Daras': 'Dara', 'Delphoi': 'Delphi', 'Kelainai': 'Celaenae', 'Apameia Kibotos': 'Apamea', 'Europos@Dura-Europos': 'Dura-Europos', "Arba'ilu": 'Arbela', 'Arbaira': 'Arbela', 'Kyzikos': 'Cyzicus', 'Stratonikeia': 'Stratonicea', 'Dorylaion': 'Dorylaeum', 'Pharsalos': 'Pharsalus', 'Phoinike': 'Phoenice', 'Phokaia': 'Phocaea', 'Ḫazzatu': 'Gaza', 'Kibyra': 'Cibyra', 'Ḫarranu': 'Harran', 'Henen-nesut': 'Heracleopolis', 'Herakleopolis Magna': 'Heracleopolis', 'Chalkedon': 'Chalcedon', 'Crac': 'Kerak', 'Qastamuniya': 'Kastamonu', 'Tuḫana': 'Tyana', 'Tuwana': 'Tyana', 'İnebaḫtı': 'Lepanto', 'Xanthos': 'Xanthus', 'Lampsakos': 'Lampsacus', 'Lokroi Epizephyrioi': 'Locri', 'Hierapolis Bambyke': 'Hierapolis', 'Perinthos': 'Perinthus', 'Djedet': 'Mendes', 'Metapontion': 'Metapontum', 'Flavia Neapolis': 'Neapolis', 'Negrana': 'Najran', 'Dunqula': 'Dongola', 'Nea Paphos': 'Paphos', 'pa-i-to': 'Phaistos', 'Philippoi': 'Philippi', 'Colonia Augusta Iulia Philippensis': 'Philippi', 'Colonia Cornelia Veneria Pompeianorum': 'Pompeii', 'Fufluna': 'Populonia', 'Gebtu': 'Coptos', 'Chalcis ad Belum': 'Chalcis', 'Sergioupolis': 'Sergiopolis', 'Rasela': 'Rusellae', 'Seleukeia Pieria': 'Seleucia Pieria', 'Tjebnutjer': 'Sebennytos', 'Kummuḫu': 'Kummuh', 'Sumaisat': 'Samosata', 'Amisos': 'Amisus', 'Sulky': 'Sulci', 'Egesta': 'Segesta', 'Tēma': 'Tayma', 'Alalaḫ': 'Alalakh', 'Gudua': 'Kutha', 'Atrabulus': 'Tripoli', 'Tarabulus al-Sham': 'Tripoli', 'Pherai': 'Pherae', 'Hyele': 'Elea', 'Beroia@Veria': 'Beroea', 'Ḳaraferye': 'Veria', 'Vatluna': 'Vetulonia', 'Colonia Caesarea Antiochia': 'Antioch of Pisidia', 'Antiochia@Yalvaç': 'Antioch of Pisidia', 'Gordion': 'Gordium', 'Samal': "Sam'al", 'Sebasteia': 'Sebaste', 'Lu': 'Qufu', 'Čoġa Zanbil': 'Dur-Untash', 'Karkamış': 'Carchemish', 'Urusalim': 'Jerusalem', 'Biruta': 'Beirut', 'Swenett': 'Syene', 'Zawty': 'Asyut', 'Diospolis Magna': 'Thebes', 'Nahçıvan': 'Nakhchivan', 'Temeşvar': 'Temesvar', 'Tırhala': 'Trikala', 'Naḫita': 'Nahita', 'Šarišša': 'Sarissa', 'Šuštar': 'Shushtar', 'Medinat al-Zahra': 'Madinat al-Zahra', 'Istanbul@Istanbul': 'Constantinople'})
SOFT=str.maketrans('āēīōūĀĒĪŌŪḥḤḍḌṣṢṭṬẓẒḳḲṛṇḷḫġḏṯẖ','aeiouAEIOUhHdDsStTzZkKrnlhgdth','ʿʾ')
E3={strip(k):v for k,v in E2.items()}
E3.update({'Antakiya@Antakya':'Antioch','Poona@Pune':'Poona','Pune@Pune':'Poona','Istanbul@Istanbul':'Constantinople','Dunedin@Edinburgh':'Edinburgh','Babylon@Fustat':'Babylon in Egypt','Seraz@Shiraz':'Shiraz'})
for p in PL:
    p.alias|={x for x in re.findall(r'\(([^)]*)\)',p.n) if len(x)<22};m=enf(p.n);p.n=m[0] if m else p.n;p.alias.add(p.n);p.n=FIX.get(p.n,p.n);p.alias|=set(m[1:])
    o=[]
    for r in p.per:
        f=enf(r['la'])
        if not f: p.alias.add(r['ar']);continue
        k=[i for i,x in enumerate(f) if key(x)==key(p.n)]
        if k and k[0] and (r['f']>=600 or r['t'] is None) and not SL[r['s']].startswith('https://www.wikidata') and 'renamed c' not in SL[r['s']] and 'city name' not in SL[r['s']]: f.insert(0,f.pop(k[0])) # today's name was already in use
        full=f[0]
        e2=E2.get(f[0]+'@'+p.n) or E2.get(f[0])
        if e2: f[0]=e2
        if re.search('[ḥḍṣṭẓḳʿʾāīū]',f[0]): f[0]=f[0].translate(SOFT)
        f[0]=ENG.get(strip(f[0]),f[0])
        e3=E3.get(strip(f[0])+'@'+p.n) or E3.get(strip(f[0]))
        if e3: f[0]=e3;e2=e3
        if f[0] in LOCAL and r['f']>=400: f[0]=p.n
        if f[0]!=full: f.append(full)
        f=[x for i,x in enumerate(f) if x not in f[:i]]
        if r['f']>=600 and r['ar'] and not e2 and key(r['ar'])==key(p.ar) and (p.cc in AW or skel(f[0])==skel(p.n)) and not (r['t'] and r['t']<1700): f[0]=p.n
        if key(f[0])==key(p.n): f[0]=p.n # only accents differ from today's name
        r['la']='/'.join(x for i,x in enumerate(f) if x not in f[:i]);o.append(r)
    q=[]
    for r in o: # neighbours that now read the same
        if q and q[-1]['la'].split('/')[0]==r['la'].split('/')[0] and q[-1]['t']==r['f']:
            if r['ar'] and r['ar']!=q[-1]['ar']: p.alias.add(r['ar'])
            q[-1]['t']=r['t'];continue
        q.append(r)
    p.per=q
for p in PL:
    if p.rank==2 and not p.size and p.per: p.size=[(p.per[0]['f'],None,2)]
AA=dict((x.split(':')[0],x.split(':')[1].split(',')) for x in 'Mumbai:بومباي,بمباي|Chennai:مدراس|Istanbul:الأستانة,إسلامبول,القسطنطينية|Yangon:رانغون|Ho Chi Minh City:سايغون|Jakarta:باتافيا|Tokyo:إيدو|Gdańsk:دانتسيغ,دانزيغ|Wrocław:بريسلاو|Kaliningrad:كونيغسبرغ|Lviv:لمبرغ|Volgograd:ستالينغراد,تساريتسين|Harare:سالزبوري|Kinshasa:ليوبولدفيل|Maputo:لورينسو ماركيز|Izmir:سميرنا,أزمير|Thessaloniki:سالونيك,سلانيك|Paris:لوتيتيا,لوتيشيا|London:لوندينيوم|Lyon:لوغدونوم|Vienna:فيندوبونا|Beijing:خان بالق,بيكين|Mexico City:تينوتشتيتلان|New York City:نيو أمستردام|Oslo:كريستيانيا|Tallinn:ريفال|Ulaanbaatar:أورغا|Almaty:ألما آتا|Dnipro:يكاترينوسلاف|Saint Petersburg:لينينغراد,بطرسبرغ|Kolkata:كلكتا|Dhaka:داكا'.split('|'))
for p in PL:
    if p.rank>=0 and p.n in AA and max([x[2] for x in p.size] or [1])>=2 and p.cc not in('US','CA') or p.n=='New York City': p.alias|=set(AA[p.n])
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
    for x in sorted(p.alias,key=lambda x:(x not in AA.get(p.n,()),not isar(x),len(x))):
        k=key(x)
        if k and k not in shown and k not in seen and 2<len(x)<26 and len(al)<(6 if p.rank>=0 else 3): seen.add(k);al.append(T(x).replace('/',' '))
    OUTL.append('\t'.join([f'{round(p.la*100)}',f'{round(p.lo*100)}',p.cc,T(p.ar),T(p.n),str(a),'' if e is None else str(e),'' if p.cid is None else str(p.cid),str(p.rank)+('f' if p.f is not None else ''),';'.join(ps),';'.join(sz),';'.join(pop),'/'.join(al),p.doc or '']))
    stat['places']+=1;stat['size%d'%max([s[2] for s in p.size] or [1])]+=1;stat['with dated names']+=bool(p.per);stat['curated']+=p.rank==2;stat['arabic modern']+=bool(p.ar);stat['with pops']+=bool(p.pops)
CRED=[['wikidata','Wikidata','https://www.wikidata.org','CC0'],['pleiades','Pleiades','https://pleiades.stoa.org','CC BY 3.0'],['buringh','E. Buringh, European urban population 700 to 2000','https://doi.org/10.17026/dans-xzy-u62q','CC0'],['reba','Reba, Reitsma & Seto 2016 (Chandler, Modelski)','https://doi.org/10.1038/sdata.2016.34','CC BY 4.0'],['renamed','T. Hotham, The Renamed World (Wikidata)','https://github.com/Tristan-Hotham/renamed-world','CC0'],['geonames','GeoNames','https://www.geonames.org','CC BY 4.0']]
head={'n':len(OUTL),'cities':sum(1 for c in C if c),'src':SL,'credit':CRED}
open(OUT+'/hist.txt','w',encoding='utf8').write(json.dumps(head,ensure_ascii=False,separators=(',',':'))+'\n'+'\n'.join(OUTL)+'\n')
gz=lambda f:len(gzip.compress(open(f,'rb').read(),9))
print(dict(stat));print('curated new',cur,'curated periods',curper,'| periods',periods,'with Arabic',arper,'| Pleiades only',npl,'renamed periods',nrw)
print('hist.txt',os.path.getsize(OUT+'/hist.txt'),'gz',gz(OUT+'/hist.txt'))
print('warnings',len(warn));print('\n'.join(warn[:int(os.environ.get('W','8'))]))
