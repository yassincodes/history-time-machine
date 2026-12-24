s=open('build_names.py').read()
T='''Dimašqa:Damascus|Orcha:Uruk|al-Ushbuna:Lisbon|Andouerpis:Antwerp|Ziz:Panormus|Balansiya:Valencia|Apaša:Ephesus|Hadrianoupolis:Adrianople|Edirne@Edirne:Edirne|Messene@Messina:Messana|Ḫalpa:Aleppo|Beroia@Aleppo:Beroea|Baruth:Beirut|Eusebeia:Caesarea Mazaca|Makka:Mecca|Marida:Mérida|Mopsouestia:Mopsuestia|ar-Ruha:Edessa|Širaz:Shiraz|Amēdi:Amida|Āmid:Amid|Tulaytula:Toledo|Kefe:Caffa|Colonia Laus Iulia Corinthus:Corinth|Tarša:Tarsus|Tarzu:Tarsus|Tyrus:Tyre|Sur@Tyre:Tyre|Arbuna:Narbonne|Neša:Kanesh|Antiocheia Mygdonia:Nisibis|Nasibin:Nisibis|Konstantia:Salamis|Thourioi:Thurii|te-qa:Thebes|Atiq:Utica|'s-Gravenhage:The Hague|Takshashila:Taxila|Katane:Catana|Aitna:Aetna|Malaka:Malaca|Qart Hadasht:Carthago Nova|Qartajanna:Cartagena|Pushkalavati:Pushkalavati|Samarobriva Ambianorum:Samarobriva|Eboracum:Eboracum|Rhegion:Rhegium|Madinat Mayurqa:Mallorca|Sharish:Jerez|Karaly:Caralis|Perusna:Perusia|Marqasu:Marqasi|Germanikeia Kaisareia:Germanicia|Maraš:Marash|al-Mariyya:Almería|Colonia Iulia Pola:Pola|Aritim:Arretium|Hamat:Hamath|Epiphaneia:Epiphania|Lykopolis:Lycopolis|İşkodra:Scutari|Camulodunon:Camulodunum|Colonia Augusta Achaica Patrensis:Patrae|Odessos:Odessus|Per-Bastet:Bubastis|Kerkyra:Corcyra|Magnisiya:Magnesia|Per-Medjed:Oxyrhynchus|Pemdje:Oxyrhynchus|Peiraieus:Piraeus|Batalyaws:Badajoz|Colonia Aelia Mursa:Mursa|Khemenu:Hermopolis|Kition:Citium|Sao Paulo da Assuncao de Loanda:Luanda|Tarabulus al-Gharb:Tripoli|Urkeš:Urkesh|Curtun:Cortona|Jayyan:Jaén|Istija:Écija|Colonia Iader:Iader|Lefkoşa:Nicosia|Kandiye:Candia|Mediolanum Santonum:Mediolanum Santonum|Abu@Elephantine:Elephantine|Chalkis:Chalcis|Eğriboz:Negroponte|Avlonya:Valona|Ambrakia:Ambracia|Epidamnos:Epidamnus|Dyrrhachium:Dyrrachium|Purušḫanda:Purushanda|Barke:Barca|Philadelpheia:Philadelphia|Amaseia:Amasia|Amathous:Amathus|Anazarbos:Anazarbus|Attaleia:Attalia|Antaliya:Adalia|Atalya:Adalia|Sozousa:Sozusa|Colonia Ulpia Ratiaria:Ratiaria|Arados:Aradus|Asqalanu:Ascalon|Asqalan:Ascalon|Seleukeia pros to Euphrate:Seleucia on the Euphrates|Berenice Troglodytica:Berenice|Colonia Aelia Hadriana Augusta Bulla Regia:Bulla Regia|Gubla:Byblos|Iustiniana Prima:Justiniana Prima|Iustiniana Capsa:Capsa|ku-do-ni-ja:Cydonia|Kydonia:Cydonia|Hanya:Canea|Clevsin:Clusium|Kolophon:Colophon|Kyme@Cumae:Cumae|Cyrrus:Cyrrhus|Daras:Dara|Delphoi:Delphi|Kelainai:Celaenae|Apameia Kibotos:Apamea|Europos@Dura-Europos:Dura-Europos|Emporion:Emporion|Arba'ilu:Arbela|Arbaira:Arbela|Kyzikos:Cyzicus|Stratonikeia:Stratonicea|Dorylaion:Dorylaeum|Pharsalos:Pharsalus|Phoinike:Phoenice|Phokaia:Phocaea|Ḫazzatu:Gaza|Kibyra:Cibyra|Ḫarranu:Harran|Henen-nesut:Heracleopolis|Herakleopolis Magna:Heracleopolis|Chalkedon:Chalcedon|Crac:Kerak|Qastamuniya:Kastamonu|Tuwanuwa:Tuwanuwa|Tuḫana:Tyana|Tuwana:Tyana|İnebaḫtı:Lepanto|Xanthos:Xanthus|Lampsakos:Lampsacus|Lokroi Epizephyrioi:Locri|Hierapolis Bambyke:Hierapolis|Perinthos:Perinthus|Djedet:Mendes|Metapontion:Metapontum|Flavia Neapolis:Neapolis|Negrana:Najran|Neocaesarea:Neocaesarea|Dunqula:Dongola|Nea Paphos:Paphos|pa-i-to:Phaistos|Philippoi:Philippi|Colonia Augusta Iulia Philippensis:Philippi|Colonia Cornelia Veneria Pompeianorum:Pompeii|Fufluna:Populonia|Gebtu:Coptos|Chalcis ad Belum:Chalcis|Sergioupolis:Sergiopolis|Rasela:Rusellae|Seleukeia Pieria:Seleucia Pieria|Tjebnutjer:Sebennytos|Kummuḫu:Kummuh|Sumaisat:Samosata|Amisos:Amisus|Sulky:Sulci|Egesta:Segesta|Tēma:Tayma|Alalaḫ:Alalakh|Gudua:Kutha|Atrabulus:Tripoli|Tarabulus al-Sham:Tripoli|Theveste:Theveste|Pherai:Pherae|Hyele:Elea|Beroia@Veria:Beroea|Ḳaraferye:Veria|Vatluna:Vetulonia|Colonia Caesarea Antiochia:Antioch of Pisidia|Antiochia@Yalvaç:Antioch of Pisidia|Gordion:Gordium|Samal:Sam'al|Comana:Comana|Sebasteia:Sebaste|Akragas:Akragas|Lu:Qufu|Čoġa Zanbil:Dur-Untash|Karkamış:Carchemish|Urusalim:Jerusalem|Biruta:Beirut|Swenett:Syene|Zawty:Asyut|Diospolis Magna:Thebes|Nahçıvan:Nakhchivan|Temeşvar:Temesvar|Purušḫanda:Purushanda|Tırhala:Trikala|Naḫita:Nahita|Šarišša:Sarissa|Šuštar:Shushtar|Medinat al-Zahra:Madinat al-Zahra|Istanbul@Istanbul:Constantinople'''
E={}
for x in T.split('|'):
    a,b=x.rsplit(':',1)
    if a.split('@')[0]!=b or '@' in a: E[a]=b
s=s.replace("\nSOFT=str.maketrans(","\nE2.update("+repr(E)+")\nSOFT=str.maketrans(",1)
# apply the English table after the reorder for today's name, and keep hand-written Wikidata rows as written
s=s.replace("if k and k[0] and (r['f']>=600 or r['t'] is None): f.insert","if k and k[0] and (r['f']>=600 or r['t'] is None) and not SL[r['s']].startswith('https://www.wikidata') and 'renamed c' not in SL[r['s']] and 'city name' not in SL[r['s']]: f.insert")
s=s.replace("r['ar'] and key(r['ar'])==key(p.ar) and (p.cc","r['ar'] and not e2 and key(r['ar'])==key(p.ar) and (p.cc")
# sizes
s=s.replace("        if s: D.append((y,s))\n","        if s: D.append((y,s))\n        elif D and D[-1][1]>2 and y<max(p.pops): D.append((y,2))\n",1)
s=s.replace("    if p.rank==2 and p.size:\n        continue # curated sizes stay\n",'''    if p.rank==2 and p.size: continue # done just below\n''')
s=s.replace("cl={}\nfor y in YS:","cl={}\nfor y in YS:",1)
s=s.replace("for p in PL: # a site with no town today",'''for p in PL: # curated: counts lead where there are any, the hand-given size elsewhere
    if p.rank!=2 or not p.size: continue
    a0=min(x[0] for x in p.size if x[0] is not None);o=[];ks_=sorted(p.pops);cs=sorted({x[0] for x in p.size if x[0] is not None}|{x[1] for x in p.size if x[1] is not None and x[1]<1900}|{y for y in YS if y>=a0})
    for y in cs:
        c=[x for x in p.size if x[0]<=y and (x[1] is None or y<x[1])];b=c[-1][2] if c else (2 if p.cid is not None else 1)
        yy=max([k for k in YS if k<=y],default=None);v=cl.get((id(p),yy)) if yy is not None and ks_ and ks_[0]<=y else None
        if v: b=v if c or v<3 else v
        elif ks_ and ks_[0]<y<ks_[-1]: b=min(b,3)
        elif ks_ and y>ks_[-1]+250: b=min(b,2)
        elif not ks_ and c and p.cid is None and y-c[-1][0]>1000: b=1
        if not o or o[-1][2]!=b: o.append((y,None,b))
    p.size=o
for p in PL: # a site with no town today''',1)
open('build_names.py','w').write(s)
g=open('gen.py').read()
if 'Kinshasa' not in g:
    g=g.replace("X=lambda v","nmod=en\n    X=lambda v").replace("        rows.append(","        nm='/'.join([x for i,x in enumerate(nm.split('/')) if i==0 or x!=en])\n        rows.append(")
    g=g.replace("H=[l.rstrip","# Kinshasa\nH=[l.rstrip",1)
    g=g.replace("b=N.get(q)\n","b=N.get(q)\n    if fo=='1610' and q=='Q1354': pass\n")
    g=g.replace("LIST={","LIST={'1':'wikipedia:Timeline of Yangon','2':'wikipedia:Timeline of Ottawa history','3':'wikipedia:Early history of Singapore','4':'wikipedia:Ürümqi','5':'wikipedia:Qingdao','6':'wikipedia:Timeline of Dhaka','7':'wikipedia:Timeline of Kinshasa',")
open('gen.py','w').write(g)
import re
t=open('spec.txt').read()
def rep(q,v):
    global t
    t=re.sub(r'(?m)^'+q+r'\|.*$',q+'||'+v,t) if re.search('(?m)^'+q+r'\|',t) else t+q+'||'+v+'\n'
rep('Q37995','550|550,1755,Dagon/Yangon,a1;1755,,Rangoon/Yangon,1')
rep('Q1930','1826|1826,1855,Bytown/Ottawa,2;1855,,Ottawa,2')
rep('Q334','1300|1300,1390,Temasek/Tumasik/Singapore,a3;1390,,Singapura/Singapore/Temasek,a3')
rep('Q16959','1767|1767,,Dihua/Tihwa/Ürümqi/Urumchi,4')
rep('Q170322','1891|1891,,Tsingtao/Tsingtau/Qingdao/Jiaoao,a5')
rep('Q1354','*|*,1864,Jahangirnagar/Dhaka/Dacca,a6;1864,,Dacca/Dhaka,6')
open('spec.txt','w').write(t)
s=open('build_names.py').read()
s=s.replace("        f[0]=ENG.get(strip(f[0]),f[0])\n","        f[0]=ENG.get(strip(f[0]),f[0])\n        e3=E3.get(strip(f[0])+'@'+p.n) or E3.get(strip(f[0]))\n        if e3: f[0]=e3;e2=e3\n",1)
s=s.replace("\nfor p in PL:\n    p.alias|={x for x in re.findall","\nE3={strip(k):v for k,v in E2.items()}\nE3['Istanbul@Istanbul']='Constantinople'\nfor p in PL:\n    p.alias|={x for x in re.findall",1)
assert 'E3={' in s and 'e3=E3' in s
s=s.replace("    if p.e is None and v.get('end'): p.e=v['end']","    if p.e is None and v.get('end') and not (p.rank==2 and p.per and p.per[-1]['t'] is None and p.cid is None and p.per[-1]['f']>=v['end']): p.e=v['end']")
s=s.replace("        if not o or o[-1][2]!=b: o.append((y,None,b))","        if y>=1850 and p.pops and max(p.pops)<1800: b=min(b,2)\n        if y>=1850 and not p.pops: b=min(b,3)\n        if not o or o[-1][2]!=b: o.append((y,None,b))")
open('build_names.py','w').write(s)
t=open('spec.txt').read()
t=re.sub(r'(?m)^Q1354\|.*$','Q1354||1610|1610,,Dacca/Jahangirnagar/Dhaka,a6',t)
if 'Q3838' not in t: t+='Q3838|CD|1881|1881,,Léopoldville/Leopoldstad/Kinshasa,7\n'
open('spec.txt','w').write(t)
g=open('gen.py').read()
g=g.replace("XY={","XY={'Q3838':(-4.32,15.31,'كينشاسا'),",1) if "'Q3838'" not in g else g
g=g.replace("en=(A.get(q) or [b and b['en'],''])[0]","en='Kinshasa' if q=='Q3838' else (A.get(q) or [b and b['en'],''])[0]")
open('gen.py','w').write(g)
s=open('build_names.py').read()
s=s.replace("E3['Istanbul@Istanbul']='Constantinople'","E3.update({'Istanbul@Istanbul':'Constantinople','Dunedin@Edinburgh':'Edinburgh','Babylon@Fustat':'Babylon in Egypt','Seraz@Shiraz':'Shiraz'})")
s=s.replace("# ---- write\ndef start(p):","for p in PL:\n    if p.rank==2 and not p.size and p.per: p.size=[(p.per[0]['f'],None,2)]\n# ---- write\ndef start(p):",1)
assert 'not p.size and p.per: p.size' in s
open('build_names.py','w').write(s)
s=open('build_names.py').read()
s=s.replace("E3.update({","E3.update({'Pune@Pune':'Poona','Ara Ubiorum@Cologne':'Colonia Agrippina',",1) if False else s.replace("E3.update({","E3.update({'Pune@Pune':'Poona',",1)
AA="Mumbai:بومباي,بمباي|Chennai:مدراس|Istanbul:الأستانة,إسلامبول,القسطنطينية|Yangon:رانغون|Ho Chi Minh City:سايغون|Jakarta:باتافيا|Tokyo:إيدو|Gdańsk:دانتسيغ,دانزيغ|Wrocław:بريسلاو|Kaliningrad:كونيغسبرغ|Lviv:لمبرغ|Volgograd:ستالينغراد,تساريتسين|Harare:سالزبوري|Kinshasa:ليوبولدفيل|Maputo:لورينسو ماركيز|Izmir:سميرنا,أزمير|Thessaloniki:سالونيك,سلانيك|Paris:لوتيتيا,لوتيشيا|London:لوندينيوم|Lyon:لوغدونوم|Vienna:فيندوبونا|Beijing:خان بالق,بيكين|Mexico City:تينوتشتيتلان|New York City:نيو أمستردام|Oslo:كريستيانيا|Tallinn:ريفال|Ulaanbaatar:أورغا|Almaty:ألما آتا|Dnipro:يكاترينوسلاف|Saint Petersburg:لينينغراد,بطرسبرغ|Kolkata:كلكتا|Dhaka:داكا"
s=s.replace("# ---- write\ndef start(p):","AA=dict((x.split(':')[0],x.split(':')[1].split(',')) for x in "+repr(AA)+".split('|'))\nfor p in PL:\n    if p.rank>=0 and p.n in AA and max([x[2] for x in p.size] or [1])>=2 and p.cc not in('US','CA') or p.n=='New York City': p.alias|=set(AA[p.n])\n# ---- write\ndef start(p):",1)
# hand-written Arabic keys first
s=s.replace("key=lambda x:(not isar(x),len(x))","key=lambda x:(x not in AA.get(p.n,()),not isar(x),len(x))")
open('build_names.py','w').write(s)
s=open('build_names.py').read()
s=s.replace("r['ar'] and not e2 and key(r['ar'])==key(p.ar) and (p.cc","r['ar'] and not e2 and not (p.rank==2 and p.cc not in AW) and key(r['ar'])==key(p.ar) and (p.cc",1)
s=s.replace("    p.size=o\nfor p in PL: # a site","    p.size=o\nfor p in PL: # counted before its first dated name\n    if p.rank==2 and p.pops and p.f is None and (not p.per or min(p.pops)<p.per[0]['f']): p.seen=min(p.seen if p.seen is not None else 9999,min(p.pops)); p.size=([(p.seen,None,2)] if not p.size or p.size[0][0]>p.seen else [])+p.size\nfor p in PL: # a site",1)
assert 'counted before' in s and 'p.cc not in AW)' in s
open('build_names.py','w').write(s)
s=open('build_names.py').read()
s=s.replace(" and not (p.rank==2 and p.cc not in AW)","").replace("E3.update({","E3.update({'Poona@Pune':'Poona',",1)
open('build_names.py','w').write(s)
s=open('build_names.py').read()
s=s.replace("        elif not ks_ and c and p.cid is None and y-c[-1][0]>1000: b=1\n","        elif not ks_ and c and p.cid is None and y-c[-1][0]>1000: b=1\n        elif ks_ and y<ks_[0] and ks_[0]>1600: b=min(b,2)\n        elif not ks_ and c and y-c[-1][0]>600: b=min(b,2)\n",1)
assert 'ks_[0]>1600' in s
open('build_names.py','w').write(s)
s=open('build_names.py').read()
s=s.replace("E3.update({","E3.update({'Antakiya@Antakya':'Antioch',",1)
open('build_names.py','w').write(s)
