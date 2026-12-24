import csv,re,json,collections,os,sys
from clean import yr,load,seq
from table import T
from rq4 import AL
H,N=load()
W='https://www.wikidata.org/wiki/'
def addrows(D,NM,key,r):
    if r.get('rank','').endswith('DeprecatedRank') or int(r.get('sp') or 9)<8: return
    s=yr(r['s']);e=yr(r['e']) if r.get('e') and not r['e'].startswith('http') else None
    if e is not None and int(r.get('ep') or 9)<8: e=None
    if s is None: return
    h=r['h'].rsplit('/',1)[1]
    D[key].setdefault((h,s),[]).append((r.get('rank','').endswith('PreferredRank'),s,e,r['hen'],int(r.get('sp') or 9)))
def rd(f): return csv.DictReader(open('wdq/'+f,encoding='utf8'))
G=collections.defaultdict(dict);GQ={}
TIT={'king','khan','sultan','emperor','Amir','monarch','ruler','queen','prince','grand prince','caliph','shah','khagan','governor','pharaoh','tsar'}
for r in rd('of.csv'):
    if r['pen'] in TIT: addrows(G,None,'of:'+r['ofl'],r); GQ['of:'+r['ofl']]=(r['ofl'],r['of'].rsplit('/',1)[1])
for k in('jur','dyn'):
    for r in rd(k+'.csv'):
        p=r['p'].rsplit('/',1)[1];key=f"{k}:{r['stl']}@{p}";addrows(G,None,key,r);GQ[key]=(r['pen'],p)
for r in rd('heads.csv'):
    if r.get('hen'): addrows(G,None,'hd:'+r['sar'],r);GQ['hd:'+r['sar']]=(r['sen'] or 'head of state',r['st'].rsplit('/',1)[1])
import glob
for f in glob.glob('wdq/per_*.csv'):
    for r in csv.DictReader(open(f,encoding='utf8')):
        addrows(G,None,'per:'+r['pen']+'='+r['hen'],r);GQ['per:'+r['pen']+'='+r['hen']]=(r['pen'],r['p'].rsplit('/',1)[1],r['h'].rsplit('/',1)[1],r['hen'])
# Chinese emperors: dynasty by person
CN=collections.defaultdict(set)
for r in rd('chdyn.csv'):
    for k in('den','cen'):
        if r[k]: CN[r['h'].rsplit('/',1)[1]].add(r[k])
cnall={}
for p in('Q268218','Q38702033'):
    for (h,s),v in H[p].items(): cnall.setdefault((h,s),[]).extend(v)
HOUSE={'Han dynasty':('House of Liu',),'Tang dynasty':('House of Li',),'Song dynasty':('House of Zhao',),'Ming dynasty':('House of Zhu',),'Qing dynasty':('House of Aisin Gioro','Aisin Gioro'),'Yuan dynasty':('imperial house of the Yuan Empire','Borjigin'),'Jin dynasty':('Jin dynasty',),'Liang dynasty':('Clan Xiao of Lanling',),'Southern Qi':('Clan Xiao of Lanling',),'Jin dynasty (266–420)':('House of Sima',),'Liu Song dynasty':('House of Liu',),'Cao Wei':('House of Cao',),'Northern Wei':('Yuan clan of Henan','Runan Yuan clan'),'Sui dynasty':('House of Yang',)}
def cn(name,f,t):
    D={}
    for (h,s),v in cnall.items():
        c=CN.get(h,set())
        ok=name in c or any(x in c for x in HOUSE.get(name,()))
        if not c and name in('Qin dynasty',) : ok=False
        if ok and f-2<=s<t:D[(h,s)]=v
    return D
used={}
BAN=json.load(open('drop.json'))
def clean(n):
    n=re.sub(r'^King ','',n);n=n.replace(' du Rwanda',' of Rwanda').replace(' du Kongo',' of Kongo').replace(" d'Arménie",' of Armenia');n=re.sub(r' Ier\b',' I',n);n=re.sub(r'(?<=[A-Z])\.$','',n)
    return 'Emperor Wu of Liang' if n=='Wu' else n
def rows(spec,f,t,rid=''):
    a=f;b=t
    m=re.match(r'^(.*?):(-?\d+):(-?\d+)$',spec)
    if m: spec,a,b=m[1],int(m[2]),int(m[3])
    if spec.startswith('cn:'):
        D=cn(spec[3:],f,t);src=('Q268218','Emperor of China')
        if not D: return None
    elif spec.startswith('per:'):
        p,ns=spec[4:].split('=');D={};src=None
        for n in ns.split(';'):
            k='per:'+p+'='+n
            if k in G: D.update(G[k]);src=(GQ[k][2],n)
    elif spec.startswith('Q'):
        D=H.get(spec);src=(spec,N.get(spec))
    else:
        ks=[k for k in G if k==spec or (('@' not in spec) and k.startswith(spec+'@'))]
        if not ks: return None
        k=max(ks,key=lambda k:len(G[k]));D=G[k];src=(GQ[k][1],GQ[k][0])
    if not D: return None
    bad={n for r,n in BAN if r in('*',rid)}
    D={k:v for k,v in D.items() if v[0][3] not in bad}
    if not D: return None
    used[spec]=(src,len(D))
    out=[]
    for x in seq(D):
        if x[2]=='Philip V of Spain' and x[0]==1714: x[0]=1700 # the state item gives 1700
        s,e=max(x[0],a,f),min(x[1],b,t)
        if s<e or (s==e and x[0]==x[1] and a<=s<b and f<=s<t): out.append([s,e,clean(x[2]),x[3],x[4],src[0]])
    return out,src
def specs(s):
    # split on spaces that start a new spec
    return re.split(r' (?=(?:Q\d|per:|of:|jur:|dyn:|cn:|hd:))',s) if s else []
def areas(s,f,t):
    out=[]
    for a in s.split(' '):
        m=re.match(r'^([A-Z,]+)(?:\[([-\d.,]+)\])?(?::(-?\d+):(-?\d+))?$',a)
        assert m,(a,s)
        o={'cc':m[1].split(',')}
        if m[2]:
            b=[float(x) for x in m[2].split(',')];assert len(b)==4 and b[0]<b[2] and b[1]<b[3],(a,b);o['box']=b
        o['from']=max(f,int(m[3])) if m[3] else f;o['to']=min(t,int(m[4])) if m[4] else t
        assert o['from']<o['to'],(a,f,t);out.append(o)
    return out
# state items
ST=collections.defaultdict(dict)
import glob
for f in glob.glob('wdq/st_*.csv'):
    for r in csv.DictReader(open(f,encoding='utf8')):
        q=r['i'].rsplit('/',1)[1];x=ST[r['l'].lower()].setdefault(q,dict(n=int(r['n']),d=r['d'],s=set(),e=set()))
        for k in 'se':
            if r[k] and not r[k].startswith('http'): x[k].add(yr(r[k]))
BADD=re.compile(r'film|series|game|novel|album|band|song|ship|genus|village|river|football|company|magazine|human settlement|book|opera|family name|disambig|given name|newspaper|railway|crater|asteroid|painting|town|airport|district|clan$|street|station|language',re.I)
def state(name,f,t):
    n=AL.get(name,name).lower();c=[]
    for q,x in ST.get(n,{}).items():
        if BADD.search(x['d'] or ''): continue
        sc=min(x['n'],150)/150
        if x['s']: sc+=1-min(1,min(abs(y-f) for y in x['s'])/300)
        if x['e']: sc+=1-min(1,min(abs(y-t) for y in x['e'])/300)
        c.append((sc,q,x))
    return max(c,key=lambda z:z[0]) if c else None
SQ={'rome_af_r':('Q17167','Roman Republic'),'rome_ee_r':('Q17167','Roman Republic'),'rome_we_r':('Q17167','Roman Republic'),'nguyen':('Q6500483','Nguyễn dynasty'),'iberians':('Q5011445','Celtiberians'),'natives_us':('Q36747','Indigenous peoples of the Americas'),'d_warsaw':('Q152115','Duchy of Warsaw'),'hetman':('Q212439','Cossack Hetmanate'),'karabakh':('Q1636212','Karabakh Khanate'),'it_nap':('Q223936','Kingdom of Italy'),'rhine':('Q154741','Confederation of the Rhine'),'holland':('Q212278','Kingdom of Holland'),'batav':('Q188553','Batavian Republic'),'northger':('Q150981','North German Confederation'),'helvet':('Q206696','Helvetic Republic'),'midfr':('Q468902','Middle Francia'),'lothar':('Q6673921','Lotharingia'),'mamluk_na':('Q282428','Mamluk Sultanate of Egypt'),'mauretania':('Q309272','Mauretania'),'latin_e':('Q178897','Latin Empire'),'volgab':('Q185488','Volga Bulgaria'),'dacia':('Q173082','Dacia'),'britons':('Q849967','Celtic Britons'),'jomon':('Q52824','Jōmon period'),'harar':('Q5372551','Emirate of Harar'),'buganda':('Q473748','Buganda'),'arma':('Q3360048','Pashalik of Timbuktu'),'mapung':('Q98085401','Kingdom of Mapungubwe'),'toltec':('Q17523945','Toltec Empire'),'tunis_ott':('Q2477859','Muradid dynasty')}
NOST={'britons','nepal_m','mauretania','netherl','france2','swiss2','belgium'}
FEM=re.compile(r"^(Victoria|Anne of|Elizabeth I|Mary|Margaret|Isabella|Maria |Juana|Joan |Blanche|Catherine|Petronilla|Urraca|Sancha of|Tamar|Wilhelmina|Ranavalona|Seaxburh|Jadwiga|Theodora P|Irene of|Wu Zetian|Suiko|Jit|K.gyoku|Gensh|Genmei|Meish|Go-Sakuramachi|Christina|Ulrika|Lilavati|Kalyanavati|Barbara of|Anna I|Shin Sawbu|Kempa Nanj)")
def ttl(i,t,y,n,q):
    F=bool(FEM.search(n))
    if i=='brandenburg': t='King' if y>=1701 else 'Elector' if y>=1356 else 'Margrave'
    elif i=='bavaria': t='King' if y>=1806 else 'Duke'
    elif i=='saxony': t='Elector'
    elif i=='savoy': t='King' if q=='Q111730452' and y>=1720 else 'Duke'
    elif i=='russia': t='Emperor' if y>=1721 else 'Tsar'
    elif i in('austria','habsburg_ee'): t='Emperor' if not F else 'Archduchess'
    elif i=='bohemia': t='King'
    elif i=='romania': t='King' if y>=1881 else 'Prince'
    elif i=='serbia_med': t='King'
    elif i=='egypt_ma': t='Khedive' if y>=1863 else 'Wali'
    elif i in('france2',) or 'France' in t and 'Head' in t:
        t='President' if q=='Q191954' else 'Emperor' if q=='Q5373953' else 'King'
        if i!='france2': t={'President':'President of France','Emperor':'Emperor of the French','King':'King of France'}[t]
    if t.startswith('King or Queen'): t='Queen' if F else 'King'
    elif F and t.startswith('King'): t='Queen'+t[4:]
    elif F and t.startswith('Emperor') : t='Empress'+t[7:]
    elif F and t=='Governor-General': pass
    if re.search(r'\bEmp(eror|ress)\b',n) and t.startswith('Emp'): t=''
    return t
def build():
    R=collections.OrderedDict();rep=[]
    for l in T.strip().split('\n'):
        reg,i,name,f,t,title,off,ar,fl=l.split('|');f,t=int(f),int(t)
        d=R.setdefault(reg,{'region':reg,'src':{},'realms':[],'pops':[],'events':[]})
        L=[];srcs=[]
        for s in specs(off):
            g=rows(s,f,t,i)
            if g is None: rep.append(('noholders',i,s));continue
            o,src=g
            new=[]
            for x in o: # earlier spec wins; later ones fill gaps
                a,b=x[0],x[1]
                for y in L:
                    if y[0]<=a<y[1]: a=y[1]
                    if y[0]<b<=y[1]: b=y[0]
                    if a<=y[0] and y[1]<=b and y[1]>y[0]: b=y[0]
                if a<b and (b-a>=1) and not any(y[0]<b and a<y[1] for y in L): new.append([a,b]+x[2:])
            if new: srcs.append(src)
            L=sorted(L+new,key=lambda x:(x[0],x[1]))
        L=[x for x in L if not any(x[2]==n and (r in('*',i)) for r,n in BAN)]
        # merge neighbours of the same person
        M=[]
        for x in L:
            if M and M[-1][3]==x[3] and M[-1][1]==x[0] and not x[2].startswith('Napoleon III'): M[-1][1]=x[1]
            else: M.append(list(x))
        L=M
        st=None if i in NOST else state(name,f,t)
        r={'id':i,'name':name,'from':f,'to':t,'areas':areas(ar,f,t)}
        if 'l' in fl or True and 'z' in fl: r['loose']=1
        if 'z' in fl: r['stateless']=1
        r['rulers']=[[x[0],x[1],x[2],ttl(i,title,x[0],x[2],x[5])] for x in L]
        r['_q']=[x[3] for x in L]
        if i in SQ:
            d['src'][SQ[i][0]]=['Wikidata: '+SQ[i][1],W+SQ[i][0]];r['s']=SQ[i][0];st=None
        if st: d['src'][st[1]]=['Wikidata: '+AL.get(name,name),W+st[1]];r['s']=st[1]
        for q,n in srcs: d['src'][q]=['Wikidata: '+(n or q),W+q]
        if srcs: r['rs']=[q for q,_ in srcs]; r.setdefault('s',srcs[0][0])
        cov=sum(x[1]-x[0] for x in L)/(t-f)
        rep.append((reg,i,f,t,len(L),round(cov,2),st and (st[1],st[2]['d'][:40],sorted(st[2]['s'])[:2],sorted(st[2]['e'])[:2]),L and L[0][2],L and L[-1][2]))
        d['realms'].append(r)
    return R,rep
if __name__=='__main__':
    R,rep=build()
    for x in rep: print(*x)
    print('USED');[print(k,v) for k,v in used.items()]
