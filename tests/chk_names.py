import sys,collections
P=collections.defaultdict(list);bad=0
for n,l in enumerate(open(sys.argv[1],encoding='utf8'),1):
    l=l.rstrip('\n')
    if not l.strip(): continue
    f=l.split('\t')
    def e(m):
        global bad;bad+=1;print(n,m,'|',l[:140])
    if len(f)!=15: e(f'{len(f)} fields, need 15');continue
    k,la,lo,cc,mar,ml,fo,en,a,b,nar,nl,sz,ap,src=f
    try: la=float(la);lo=float(lo);assert abs(la)<85 and abs(lo)<=180
    except Exception: e('lat/lon');continue
    try: I=lambda x:int(x) if x.strip() else None; fo,en,a,b=map(I,(fo,en,a,b))
    except Exception: e('year');continue
    if a is None: e('from missing');continue
    if len(cc)!=2: e('country')
    if sz not in '12345' or not sz: e('size')
    if ap not in('0','1'): e('approx')
    if not any('\u0600'<=c<='\u06ff' for c in nar) or not any('\u0600'<=c<='\u06ff' for c in mar): e('Arabic name missing')
    if b is not None and b<=a: e('to<=from')
    if not src: e('source')
    P[k].append((a,b if b is not None else 9999,n))
for k,v in P.items():
    v.sort()
    for x,y in zip(v,v[1:]):
        if y[0]<x[1]: bad+=1;print('overlap',k,x,y)
print('places',len(P),'periods',sum(map(len,P.values())),'problems',bad)
