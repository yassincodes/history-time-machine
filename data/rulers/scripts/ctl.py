import csv,re,json,glob,collections,unicodedata
from clean import yr
G=collections.defaultdict(list)
L=open('/root/w/v3/data/cities.csv',encoding='utf8').read().split('\n')
hd=L[0].split(',');print(hd)
for l in csv.reader(L[1:]):
    if len(l)<5: continue
    try: d=dict(zip(hd,l));la,lo,cc=float(d.get('lat') or l[1]),float(d.get('lon') or l[2]),d.get('cc') or d.get('country') or l[3]
    except Exception: continue
    G[(round(la),round(lo))].append((la,lo,cc))
def cc(la,lo):
    b=None
    for i in(-1,0,1):
        for j in(-1,0,1):
            for a,o,c in G[(round(la)+i,round(lo)+j)]:
                e=(a-la)**2+(o-lo)**2
                if b is None or e<b[0]: b=(e,c)
    return b and b[1]
RR=[]
for f in glob.glob('/root/w/next/guide/r_*.json'):
    d=json.load(open(f))
    for r in d['realms']: r['g']=f;RR.append(r)
def at(la,lo,c,y):
    o=[]
    for r in RR:
        if not r['from']<=y<r['to']: continue
        for a in r['areas']:
            b=a.get('box')
            if c in a['cc'] and a.get('from',r['from'])<=y<a.get('to',r['to']) and (not b or b[0]<=la<=b[2] and b[1]<=lo<=b[3]):
                o.append(((b[2]-b[0])*(b[3]-b[1]) if b else 1e4,bool(r.get('loose')),r));break
    o.sort(key=lambda x:(bool(x[2].get('stateless')),x[1],x[0]))
    return [x[2] for x in o]
if __name__=='__main__':
    n=h=ru=0;miss=collections.Counter();seen=set();era=collections.defaultdict(lambda:[0,0,0])
    for r in csv.DictReader(open('wdq/control.csv',encoding='utf8')):
        m=re.match(r'Point\(([-\d.]+) ([-\d.]+)\)',r['c'])
        s=yr(r['s']) if r['s'] else None;e=yr(r['e']) if r['e'] else None
        if not m or s is None: continue
        e=min(e if e is not None else 1900,1900)
        if e<=s: continue
        y=(s+e)//2;lo,la=float(m[1]),float(m[2]);k=(round(la,1),round(lo,1),y//50)
        if k in seen: continue
        seen.add(k);c=cc(la,lo)
        if not c: continue
        A=at(la,lo,c,y);n+=1;z=era[y//500*500];z[0]+=1
        if A and not A[0].get('stateless'):
            h+=1;z[1]+=1
            if any(q[0]<=y<q[1] for q in A[0].get('rulers',[])): ru+=1;z[2]+=1
        else: miss[(c,y//100*100)]+=1
    print('city years',n,'state',h,'state and ruler',ru);print({k:v for k,v in sorted(era.items())});print(miss.most_common(40))
