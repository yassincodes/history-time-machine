import csv,glob,collections,re
def yr(t):
    m=re.match(r'(-?)(\d+)-',t)
    if not m: return None
    y=int(m[2])*(-1 if m[1] else 1)
    return y-1 if y<=0 else y
def load():
    H=collections.defaultdict(dict);N={}
    for f in sorted(glob.glob('wdq/hold*.csv')):
        for r in csv.DictReader(open(f,encoding='utf8')):
            p=r['p'].rsplit('/',1)[1];h=r['h'].rsplit('/',1)[1];N[p]=r['pen']
            if r['rank'].endswith('Deprecated') : continue
            if int(r['sp'] or 9)<8: continue
            s=yr(r['s']);e=yr(r['e']) if r['e'] and not r['e'].startswith('http') else None
            if e is not None and int(r['ep'] or 9)<8: e=None
            if s is None: continue
            pref=r['rank'].endswith('PreferredRank')
            H[p].setdefault((h,s),[]).append((pref,s,e,r['hen'],int(r['sp'] or 9)))
    return H,N
def seq(rows,maxlen=72):
    # one entry per holder and start; keep later pieces of a second reign
    L=[]
    for (h,s),v in rows.items():
        v.sort(key=lambda x:(not x[0],x[2] is None)); L.append([s,v[0][2],v[0][3],h,v[0][4]<9])
    L.sort(key=lambda x:(x[0],x[1] if x[1] is not None else 9999))
    # near-duplicate starts of the same holder
    out=[];last={}
    for x in L:
        q=last.get(x[3])
        if q is not None and (q[1] is None or x[0]<=q[1]) :
            if q[1] is None and x[1] is not None: q[1]=x[1]
            elif x[1] is not None: q[1]=max(q[1],x[1]) if x[1]-q[0]<=maxlen else q[1]
            continue
        out.append(x);last[x[3]]=x
    L=out
    for i,x in enumerate(L):
        if x[1] is None:
            n=next((y[0] for y in L[i+1:] if y[0]>x[0]),None)
            x[1]=n if n is not None and n-x[0]<=45 else None
    L=[x for x in L if x[1] is not None and 0<=x[1]-x[0]<=maxlen]
    out=[]
    for x in L:
        if out and x[0]<out[-1][1]:
            c=out[-1]
            if x[1]<=c[1]: continue
            x=[c[1],*x[1:]]
        out.append(x)
    return out
if __name__=='__main__':
    H,N=load()
    for p,r in sorted(H.items(),key=lambda k:-len(k[1])):
        S=seq(r)
        if len(S)<2: continue
        cov=sum(x[1]-x[0] for x in S)/max(1,S[-1][1]-S[0][0])
        print(p,N[p],'raw',len(r),'n',len(S),S[0][0],S[-1][1],f'{cov:.2f}',S[0][2],'..',S[-1][2])
