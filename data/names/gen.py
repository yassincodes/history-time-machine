from lib import *
import json,math
A=json.load(open('A.json'));N={b['q']:b for b in json.load(open('need.json'))}
XY={'Q3838':(-4.32,15.31,'كينشاسا'),'Q60':(40.71,-74.01,'نيويورك'),'Q1489':(19.43,-99.13,'مدينة مكسيكو')}
import glob
for f in glob.glob('lab*.csv'):
    for r in csv.DictReader(open(f)):
        if not (r['i'] or '').startswith('http'): continue
        q=r['i'].rsplit('/',1)[1];m=re.match(r'Point\((\S+) (\S+)\)',r['c'])
        if q not in N: N[q]={'q':q,'en':r['en'],'ar':r['ar'],'lat':float(m[2]),'lon':float(m[1])}
        A.setdefault(q,(r['en'],r['cc'],r['alt']))
GEO={}
for r in csv.DictReader(open('/root/w/next/data/cities.csv')): pass
C=[l.split(',') for l in open('/root/w/next/data/cities.csv',encoding='utf8').read().split('\n')[1:]]
# Kinshasa
H=[l.rstrip('\n').split('\t') for l in open('/root/w/v3/data/hist.txt')][1:]
def earliest(la,lo):
    c=[(math.hypot(int(h[0])/100-la,int(h[1])/100-lo),int(h[5]),h[4]) for h in H if abs(int(h[0])/100-la)<.12 and abs(int(h[1])/100-lo)<.12]
    return min(c)[1] if c else None
LIST={'1':'wikipedia:Timeline of Yangon','2':'wikipedia:Timeline of Ottawa history','3':'wikipedia:Early history of Singapore','4':'wikipedia:Ürümqi','5':'wikipedia:Qingdao','6':'wikipedia:Timeline of Dhaka','7':'wikipedia:Timeline of Kinshasa','C':'wikipedia:List of city name changes','R':'wikipedia:List of renamed cities and towns in Russia','U':'wikipedia:List of renamed cities in Ukraine','P':'pleiades'}
S2=set(x.strip() for x in open('spec2.txt'));F=None;out=collections.defaultdict(list);miss=[]
for l in list(open('spec.txt'))+list(open('spec2.txt')):
    l=l.strip()
    if l.startswith('# file'): F=l.split()[2];continue
    if not l: continue
    q,cc,fo,ps=l.split('|')
    b=N.get(q)
    if fo=='1610' and q=='Q1354': pass
    if b: la,lo,ar=b['lat'],b['lon'],b['ar']
    elif q in XY: la,lo,ar=XY[q]
    else: miss.append((q,A.get(q,['?'])[0]));continue
    en='Kinshasa' if q=='Q3838' else (A.get(q) or [b and b['en'],''])[0];cc=(A.get(q) or ['',''])[1] or cc
    if q=='Q7903': cc='MA'
    if q=='Q134279' or q=='Q43070': cc='UA'
    e0=None;l0=l in S2
    if '*' in fo+ps:
        e0=earliest(la,lo)
        if q=='Q7903': e0=max(e0 or 0,1850)
        if e0 is None or l0 and e0<0: e0=1800;miss.append((q,en,'1800'))
        if fo=='*': fo='*'
    nmod=en
    X=lambda v:str(e0) if v=='*' else v
    rows=[]
    for p in ps.split(';'):
        t=p.split(',');a,z,nm=t[:3];fl=t[3] if len(t)>3 else ''
        if z and int(z)<=int(X(a)): continue
        so=next((LIST[c] for c in fl if c in LIST),None)
        wd='https://www.wikidata.org/wiki/'+('Q3520' if False else q)
        nm='/'.join([x for i,x in enumerate(nm.split('/')) if i==0 or x!=en])
        rows.append([en,f'{la:.4f}',f'{lo:.4f}',cc,ar or '',en,'' if fo=='*' else X(fo),'',X(a),z,'',nm,'','1' if 'a' in fl or a=='*' else '0',(so+'; '+wd) if so else wd])
    out[F]+=rows
for f,R in out.items():
    with open(f'/root/w/next/names/{f}.tsv','w',encoding='utf8') as h: h.write(''.join('\t'.join(r)+'\n' for r in R))
    print(f,len({r[0] for r in R}),len(R))
print('missing',miss)
