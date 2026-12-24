exec(open('patch1.py').read().split("off('numidia'")[0])
def rep(a,b):
    global s
    assert a in s,a; s=s.replace(a,b)
rep('MA[31.5,-10,36,-1]:1248:1269','MA[32.6,-10,36,-1]:1248:1269')
rep('IN[15.5,73.5,20.3,79.5]:1347:1500','IN[15.6,73.5,20.3,79.5]:1347:1500')
rep('IN[15,73.5,18,77]:1500:1686','IN[15.6,73.5,18,77]:1500:1565 IN[15,73.5,18,77]:1565:1686')
rep('PK:1206:1398','PK:1206:1398 PK[29,70,34,75]:1451:1526')
rep('CH,AT:537:843','CH:537:843 AT:788:843')
rep('PL[52,15.5,54.2,18.8]:1793:1807','PL[52,15.5,54.2,18.8]:1793:1807 PL[51.9,18.8,54.9,23.5]:1795:1807')
off('milan','Q58796672 Q58005590:1540:1700 Q6412254:1740:1780');off('sicily_no','Q3930923:1072:1282 Q181765:1220:1250')
off('algeria_fr','Q3439814:1830:1848 Q191954:1848:1852 Q5373953:1852:1870 Q191954:1870:1900')
off('france2','Q5373953:1804:1815 Q3439814:1814:1848 Q3439798:1824:1830 Q191954:1848:1852 Q5373953:1852:1870 Q191954:1870:1900')
off('senegal_f','Q3439798:1659:1792 Q5373953:1804:1814 Q3439814:1814:1848 Q3439798:1824:1830 Q191954:1848:1852 Q5373953:1852:1870 Q191954:1870:1900')
# republic and empire, west and east
L=s.split('\n');O=[]
for l in L:
    f=l.split('|')
    if len(f)>7 and f[1]=='rome_af':
        A=[a for a in f[7].split(' ')]
        early=[];rest=[];byz=[]
        for a in A:
            h,x,y=a.rsplit(':',2);x,y=int(x),int(y)
            if x<395: rest.append(f'{h}:{x}:{min(y,435 if h[:2]!="LY" or "11.3" in h else 395)}' if not h.startswith('EG') and '19.9' not in h else f'{h}:{x}:{min(y,395)}')
            if y>435 and (x>=534 or h.startswith('EG') or '19.9' in h): byz.append(f'{h}:{max(x,395)}:{y}')
        f[4]='435';f[6]='Q842606:-27:395 Q111841409:395:435';f[7]=' '.join(rest)
        O.append('|'.join(f));O.append('north_africa|byz_na|Eastern Roman (Byzantine) Empire|395|698|Emperor|Q18577504:395:698|'+' '.join(byz)+'|');continue
    O.append(l)
L=O;O=[]
for l in L:
    f=l.split('|')
    if len(f)>7 and f[1] in('rome_af','rome_ee','rome_we'):
        R=[];E=[]
        for a in f[7].split(' '):
            h,x,y=a.rsplit(':',2);x,y=int(x),int(y)
            if x<-27: R.append(f'{h}:{x}:{min(y,-27)}')
            if y>-27: E.append(f'{h}:{max(x,-27)}:{y}')
        O.append('|'.join([f[0],f[1]+'_r','Roman Republic',f[3],'-27','Consuls','',' '.join(R),'']))
        f[3]='-27';f[7]=' '.join(E);O.append('|'.join(f));continue
    O.append(l)
s='\n'.join(O)
open('table.py','w').write(s)
r=open('realms.py').read()
r=r.replace("SQ={","SQ={'rome_af_r':('Q17167','Roman Republic'),'rome_ee_r':('Q17167','Roman Republic'),'rome_we_r':('Q17167','Roman Republic'),",1)
r=r.replace("        r['rulers']=[[x[0],x[1],x[2],title] for x in L]","        r['rulers']=[[x[0],x[1],x[2],ttl(i,title,x[0],x[2],x[5])] for x in L]")
r=r.replace("if M and M[-1][3]==x[3] and M[-1][1]==x[0]:","if M and M[-1][3]==x[3] and M[-1][1]==x[0] and not x[2].startswith('Napoleon III'):")
r=r.replace("def build():",'''FEM=re.compile(r"^(Victoria|Anne of|Elizabeth I|Mary|Margaret|Isabella|Maria |Juana|Joan |Blanche|Catherine|Petronilla|Urraca|Sancha of|Tamar|Wilhelmina|Ranavalona|Seaxburh|Jadwiga|Theodora P|Irene of|Wu Zetian|Suiko|Jit|K.gyoku|Gensh|Genmei|Meish|Go-Sakuramachi|Christina|Ulrika|Lilavati|Kalyanavati|Barbara of|Anna I|Shin Sawbu|Kempa Nanj)")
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
    if re.search(r'\\bEmp(eror|ress)\\b',n) and t.startswith('Emp'): t=''
    return t
def build():''',1)
open('realms.py','w').write(r)
g=open('/root/w/v3b_data/guide.js').read()
a="let best = 0; for (const [cc, box, f, t] of r.a)";assert a in g
g=g.replace(a,"let best = -9; for (const [cc, box, f, t] of r.a)").replace("if (best) out.push([best -","if (best > -9) out.push([best -")
open('/root/w/v3b_data/guide.js','w').write(g)
