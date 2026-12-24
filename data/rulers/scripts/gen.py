import json,csv,re,collections,os
import realms
from clean import yr
R,rep=realms.build();OUT='/root/w/next/guide/';SH='data/rulers/'
os.makedirs(SH,exist_ok=True);os.makedirs('/root/w/v3b_data/guide',exist_ok=True)
rows=[]
for reg,d in R.items():
    for r in d['realms']:
        q=r.pop('_q')
        for x,h in zip(r['rulers'],q): rows.append([reg,r['id'],r['name'],*x,h,' '.join(r.get('rs',[]))])
        if 's' not in r: r['nosrc']=1
    # a realm needs a source; without one it is left out
    out=[r for r in d['realms'] if 'nosrc' in r]
    if out: print(reg,'no source, left out:',[r['id'] for r in out])
    d['realms']=[r for r in d['realms'] if 'nosrc' not in r]
def region(la,lo):
    if 15<=la<=37.6 and -18<=lo<=37 and not(la>35.9 and lo<-5 ) and not (la>34.5 and 11.7<lo<37) and not (lo>34.3 and la>28): return 'north_africa' if la>=17 or lo>21 else 'africa'
    if la<17 and -26<=lo<=55 and not(lo>42 and la>12): return 'africa'
    if lo<-26 or (lo>111 and la<-8) or lo>165 or (la<-9 and lo>105): return 'americas_oceania'
    if 5<=la<=36 and 61<=lo<=92.4 and not(la>29 and lo>80): return 'south_asia'
    if lo>=92.4 and la<=55 or (lo>73 and la<48 and la>36) or (lo>80 and la<50): return 'east_asia'
    if la>34 and lo<16.5 or (la>49 and lo<14.5) or (la>55 and lo<32 and lo<21) or lo<14: return 'west_europe'
    if 12<=la<=37 and 34<=lo<=63: return None
    return 'east_europe'
P=collections.defaultdict(lambda:collections.defaultdict(set));I={}
for r in csv.DictReader(open('wdq/cpop.csv',encoding='utf8')):
    m=re.match(r'Point\(([-\d.]+) ([-\d.]+)\)',r['c']);y=yr(r['t'])
    try:n=float(r['n'])
    except ValueError: continue
    if not m or y is None or y>1900 or not 100<=n<=7e6 or re.match(r'Q\d+$',r['en'] or 'Q1'): continue
    i=r['i'].rsplit('/',1)[1];I[i]=(r['en'],float(m[2]),float(m[1]));P[i][y].add(int(n))
drop=0;npop=0;C={}
for i,Y in P.items():
    L=sorted(Y.items());mid=lambda v:(min(v)*max(v))**.5
    ok=[]
    for k,(y,v) in enumerate(L):
        nb=[mid(L[j][1]) for j in(k-1,k+1) if 0<=j<len(L) and abs(L[j][0]-y)<=60]
        if max(v)>3*min(v) or (len(nb)==2 and all(mid(v)>4*b or mid(v)<b/4 for b in nb)): drop+=1;continue
        ok.append((y,v))
    # one point per about ten years is enough
    th=[]
    for y,v in ok:
        if th and y-th[-1][0]<8 and y!=ok[-1][0]: continue
        th.append((y,v))
    en,la,lo=I[i];g=region(la,lo)
    if not g or not th: continue
    for y,v in th: R[g]['pops'].append({'key':en,'lat':round(la,3),'lon':round(lo,3),'year':y,'lo':min(v),'hi':max(v),'s':'P1082','q':i});npop+=1
    C[i]=1
for g,d in R.items():
    if d['pops']: d['src']['P1082']=['Wikidata: population of places, dated values','https://www.wikidata.org/wiki/Property:P1082']
    use={r['s'] for r in d['realms']}|{q for r in d['realms'] for q in r.get('rs',[])}|({'P1082'} if d['pops'] else set())
    d['src']={k:v for k,v in d['src'].items() if k in use}
    json.dump(d,open(OUT+'r_'+g+'.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
with open('/root/w/v3b_data/ruler_sources.csv','w',newline='',encoding='utf8') as f:
    w=csv.writer(f);w.writerow(['region','realm_id','realm','from','to','ruler','title','ruler_item','office_items']);w.writerows(rows)
print('rulers',len(rows),'pops',npop,'cities',len(C),'outliers dropped',drop)
