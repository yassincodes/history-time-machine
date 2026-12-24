s=open('build_names.py').read()
s=s.replace("os.environ.get('OUT',W+'/v3/data')","os.environ.get('OUT',W+'/v3c_data')")
# blank size = from population counts
s=s.replace("int(sz or 1),int(ap or 1),so))","int(sz or 0),int(ap or 0),so))")
s=s.replace("p.size.append((a,b,r[11]));last=","r[11] and p.size.append((a,b,r[11]));last=")
# old English table before the general one
E2={'Babilim':'Babylon','Ninua':'Nineveh','Hut-waret':'Avaris','Inebu-hedj':'Memphis','Men-nefer':'Memphis','Unug':'Uruk','Shushan':'Susa','Sousa':'Susa','Seleukeia':'Seleucia','Ḫattuša':'Hattusa','al-Fustat':'Fustat','Ianua':'Genoa','Balarm':'Palermo','Waset':'Thebes','Ḫalab':'Aleppo','Qaisariya':'Kayseri','Quniya':'Konya','Isbahan':'Isfahan','Tisfon':'Ctesiphon','Syracusae':'Syracuse','Bardašir':'Kerman','Raiy':'Rayy','Rhagai':'Rhages','Per-Ramessu':'Pi-Ramesses','Ḳara Āmid':'Amid','Trapezounta':'Trebizond','Maryab':'Marib','Šapinuwa':'Sapinuwa','Sidunu':'Sidon','Kroton':'Croton','Sardeis':'Sardis','Sparda':'Sardis','Djanet':'Tanis','Ṣurru':'Tyre','Iunu':'Heliopolis','Mykenai':'Mycenae','Nibru':'Nippur','Ṭušpa':'Tushpa','ko-no-so':'Knossos','Zau':'Sais','Anourogrammon Basileion':'Anuradhapura','Kaneš':'Kanesh','Zimbir':'Sippar','Velch':'Vulci','Tarchna':'Tarquinia','Cisra':'Caere','Velzna':'Volsinii','Velathri':'Volterra','ar-Raqqa':'Raqqa','Selinous':'Selinus','al-Massisa':'Massisa','Nova Traiana Bostra':'Bostra','Bijaya':'Béjaïa','Lepcis Magna':'Leptis Magna','Qurtuba':'Córdoba','Ishbiliya':'Seville','Madinat az-Zahra':'Madinat al-Zahra','Geumseong':'Seorabeol','Dur-Sharrukin':'Dur-Sharrukin','Leopoldstad':'Léopoldville','Col. Augusta Treverorum':'Augusta Treverorum','Alexandria@Merv':'Alexandria Margiana','Antiochia@Merv':'Antioch in Margiana'}
del E2['Geumseong'],E2['Dur-Sharrukin']
s=s.replace("# ---- write\n","# ---- write\n",1)
s=s.replace("        full=f[0]\n","        full=f[0]\n        e2=E2.get(f[0]+'@'+p.n) or E2.get(f[0])\n        if e2: f[0]=e2\n",1)
s=s.replace("SOFT=str.maketrans(","E2="+repr(E2)+"\nSOFT=str.maketrans(",1)
# Wikidata founding dates and Arabic labels
WD='''# ---- 7b Wikidata (CC0): founding years of today's cities, Arabic labels of ancient places
def wy(s):
    m=re.match(r'(-?)(\\d{4})',s or '')
    if not m: return None
    y=int(m[2]);return -(y+1) if m[1] else (y or None)
WI={}
for f in (H+'/wdq/inception.csv',H+'/names2/big.csv'):
    for r in csv.DictReader(open(f,encoding='utf8')):
        m=re.match(r'Point\\((\\S+) (\\S+)\\)',r.get('c') or '');y=wy(r.get('s'))
        if not m or not (r['i'] or '').startswith('http') or not r.get('en'): continue
        v=WI.setdefault(r['i'].rsplit('/',1)[1],[r['en'],r.get('ar') or '',float(m[2]),float(m[1]),[]])
        if y is not None: v[4].append(y)
nwf=nwn=0
for q,(en,ar,la,lo,ys) in WI.items():
    en=re.sub(r'\\s*\\(.*','',en);ys=[y for y in ys if y<1900]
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
'''
s=s.replace("# ---- sizes by era from population ranks",WD+"npa=0\nfor p in PL:\n    a=PA.get(getattr(p,'pid',None) or '')\n    if a:\n        npa+=1\n        if not p.ar and p.rank<2: p.ar=a\n        p.alias.add(a)\nprint('wikidata founding set',nwf,'new places',nwn,'arabic labels on ancient places',npa)\n# ---- sizes by era from population ranks",1)
s=s.replace("rank approxf doc seen'.split()","rank approxf doc seen pid'.split()").replace("s.rank=0;s.approxf=1;s.doc=None","s.rank=0;s.approxf=1;s.doc=None;s.pid=None")
s=s.replace("        nplm+=1;p.alias|=","        nplm+=1;p.pid=p.pid or q['id'];p.alias|=").replace("npl+=1;p.per=T[:7]","npl+=1;p.pid=q['id'];p.per=T[:7]")
# Arabic search keys must survive the alias cut
s=s.replace("for x in sorted(p.alias,key=len):","for x in sorted(p.alias,key=lambda x:(not isar(x),len(x))):")
# credit
s=s.replace("CRED=[","CRED=[['wikidata','Wikidata','https://www.wikidata.org','CC0'],",1)
# names only: no guide output
i=s.index("TRM={};TRN=[]");s=s[:i]+"gz=lambda f:len(gzip.compress(open(f,'rb').read(),9))\nprint(dict(stat));print('curated new',cur,'curated periods',curper,'| periods',periods,'with Arabic',arper,'| Pleiades only',npl,'renamed periods',nrw)\nprint('hist.txt',os.path.getsize(OUT+'/hist.txt'),'gz',gz(OUT+'/hist.txt'))\nprint('warnings',len(warn));print('\\n'.join(warn[:int(os.environ.get('W','8'))]))\n"
open('build_names.py','w').write(s)
