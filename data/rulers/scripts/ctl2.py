import ctl,csv,re,collections
from clean import yr
# where the holder named by the source and our realm differ
D=collections.Counter()
for r in csv.DictReader(open('wdq/control.csv',encoding='utf8')):
    m=re.match(r'Point\(([-\d.]+) ([-\d.]+)\)',r['c']);s=yr(r['s']) if r['s'] else None;e=yr(r['e']) if r['e'] else None
    if not m or s is None: continue
    e=min(e if e is not None else 1900,1900)
    if e<=s: continue
    y=(s+e)//2;lo,la=float(m[1]),float(m[2]);c=ctl.cc(la,lo)
    if not c: continue
    A=ctl.at(la,lo,c,y);D[(r['oen'],c,A[0]['id'] if A else '-')]+=1
for k,n in D.most_common(130): print(*k,n,end=' ; ')
