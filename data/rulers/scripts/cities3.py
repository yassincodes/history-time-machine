import json,os
RG={}
import glob
for f in glob.glob('/root/w/next/guide/r_*.json'):
    if 'middle' in f: continue
    d=json.load(open(f))
    for r in d['realms']: RG[r['id']]=(r,d['src'])
W='https://en.wikipedia.org/wiki/'
def rul(src,parts):
    out=[]
    for rid,a,b in parts:
        r,s=RG[rid];k=(r.get('rs') or [r['s']])[0];src[k]=s[k]
        for f,t,n,ti in r['rulers']:
            f2,t2=max(f,a),min(t,b)
            if f2<t2: 
                if out and out[-1]['to']>f2: f2=out[-1]['to']
                if f2<t2: out.append({'from':f2,'to':t2,'name':n,'title':ti,'s':k})
    return out
def ev(k,s): 
    o=[]
    for l in s.strip().split('\n'):
        y,t=l.split('|')[:2];o.append({'year':int(y.strip('~')),'text':t,'s':(l.split('|')+[k])[2],**({'approx':1} if y[0]=='~' else {})})
    return o
def st(L): return [dict(zip(('from','to','name','s'),x)) for x in L]
R={'id':'rome','lat':41.893,'lon':12.483,'src':{'h':['History of Rome (Wikipedia)',W+'History_of_Rome'],'t':['Timeline of Rome (Wikipedia)',W+'Timeline_of_Rome']}}
R['states']=st([(-753,-509,'Roman Kingdom','h'),(-509,-27,'Roman Republic','h'),(-27,476,'Roman Empire','h'),(476,493,'Kingdom of Odoacer','h'),(493,536,'Ostrogothic Kingdom','h'),(536,751,'Eastern Roman (Byzantine) Empire','h'),(751,756,'Kingdom of the Lombards','h'),(756,1798,'Papal States','h'),(1798,1799,'Roman Republic (1798 to 1799)','h'),(1799,1809,'Papal States','h'),(1809,1814,'French Empire','h'),(1814,1870,'Papal States','h'),(1870,1901,'Kingdom of Italy','h')])
R['rulers']=rul(R['src'],[('kings_rome',-753,-509),('rome_we',-27,476),('odoacer',476,493),('ostrogoth',493,536),('byz_it',536,751),('papal',756,1809),('france2',1809,1814),('papal',1814,1870),('italy',1870,1900)])
R['pop']=[];R['life']=[{'from':-753,'to':-27,'lang':'Latin, with Etruscan and Greek influences','s':'h'},{'from':-27,'to':313,'lang':'Latin','food':'Imported grain, part of it paid for by the state','s':'h'},{'from':380,'to':476,'rel':'Christianity, the official religion from 380','food':'Grain from Africa until the middle of the 5th century','s':'h'},{'from':600,'to':751,'lang':'Latin, with Greek among officials and churchmen','rel':'Christianity','food':'Food from the estates of the popes, above all in Sicily','s':'h'},{'from':751,'to':1870,'rel':'Catholic Christianity, with the pope as the local ruler','s':'h'}]
R['events']=ev('t','''-753|By tradition, Romulus founded the city.
~-578|Servius Tullius built a wall around Rome, by tradition.
~-499|Work began on the Temple of Castor and Pollux.
-390|The Gauls sacked Rome after the Battle of the Allia.
-312|The Appian Way and the first aqueduct, the Aqua Appia, were built.
-264|The First Punic War against Carthage began.
-218|The Second Punic War began.
-49|Julius Caesar crossed the Rubicon and moved on Rome.
-44|Julius Caesar was assassinated in March.
-27|Augustus became the first emperor.
64|The Great Fire of Rome broke out.
72|Work on the Colosseum began.
80|A fire burned for three days and destroyed the Capitoline temples and the Pantheon.
~125|Hadrian rebuilt the Pantheon in the form it has today.
212|All free inhabitants of the empire received Roman citizenship.
~270|Work on the Aurelian Wall began.
312|Constantine defeated Maxentius at the Milvian Bridge.
~320|The first Saint Peter's Basilica was built.
380|Christianity became the official religion.
410|Alaric and the Visigoths sacked Rome.
455|The Vandals sacked Rome.
476|Romulus Augustulus was deposed, the traditional end of the Western Roman Empire.
536|Belisarius took Rome for the Eastern Roman Empire.
546|Totila, king of the Ostrogoths, sacked Rome.
609|The Pantheon became a church.
800|Charlemagne was crowned emperor in Saint Peter's Basilica.
1084|The Normans attacked the city.
1300|Pope Boniface VIII proclaimed the first Holy Year.
1309|The papacy moved to Avignon.
1348|The Black Death reached Rome.
~1508|Michelangelo began to paint the ceiling of the Sistine Chapel.
1527|The soldiers of Charles V plundered the city.
1600|Giordano Bruno was burned at the stake.
1849|A Roman Republic was proclaimed for a short time.
1870|Italian troops captured Rome.''')
C={'id':'carthage','lat':36.853,'lon':10.323,'src':{'c':['Carthage (Wikipedia)',W+'Carthage'],'r':['Roman Carthage (Wikipedia)',W+'Roman_Carthage'],'q':RG['carthage'][1]['Q2429397']}}
C['states']=st([(-814,-146,'Carthage','q'),(-146,-27,'Roman Republic','r'),(-27,439,'Roman Empire','r'),(439,533,'Vandal Kingdom','r'),(533,695,'Eastern Roman (Byzantine) Empire','r'),(695,697,'Umayyad Caliphate','r'),(697,698,'Eastern Roman (Byzantine) Empire','r'),(698,747,'Umayyad Caliphate','r')])
C['rulers']=rul(C['src'],[('carthage',-814,-146),('rome_af',-27,435),('vandal',439,533),('byz_na',533,695),('umayyad_na',695,697),('byz_na',697,698),('umayyad_na',698,747)])
C['pop']=[];C['life']=[{'from':-814,'to':-146,'lang':'Punic, a Semitic language','rel':'Punic religion, with temples of Tanit and Eshmun','food':'Olive oil, wine, fruit and livestock from the farms around the city','work':'Sea trade, metalwork, pottery, glass, weaving and purple dyeing','s':'c'},{'from':-44,'to':397,'food':'Grain, olives and vines','work':'Grain export, shops and trade','s':'c'},{'from':397,'to':439,'rel':'Christianity, with disputes between Catholics and Donatists','s':'c'},{'from':533,'to':698,'rel':'Christianity','s':'c'}]
C['events']=ev('r','''-814|By tradition, the Phoenician city was founded.|q
-264|The First Punic War against Rome began. It lasted until 241 BC.|c
-218|The Second Punic War began. It lasted until 201 BC.|c
-196|Hannibal was elected suffet and began reforms.|c
-149|The Third Punic War began, and Rome besieged the city.|c
-146|Rome captured, burned and razed the city, and enslaved about 50,000 people.|c
-122|Gaius Gracchus founded a colony here that did not last.
-44|Julius Caesar's plan for a new city, Colonia Iulia, was under way on the old site.
~150|The Baths of Antoninus were built, the largest Roman baths in Africa.
~238|The circus was built, with room for up to 45,000 people.
308|Domitius Alexander made Carthage the capital of his short revolt.
397|A church council in Carthage confirmed the books of the Bible for the western church.
439|The Vandals captured Carthage.
533|Belisarius entered Carthage for the Eastern Roman Empire in October.
647|An army from Egypt attacked Byzantine Africa for the first time.
695|Hassan ibn al-Nu'man captured Carthage.
697|Byzantine forces took the city back.
698|Hassan ibn al-Nu'man took Carthage for good, and the city was destroyed. Tunis grew in its place.
1270|Crusaders captured the fortress of Carthage during the Eighth Crusade.
~1271|The Hafsid ruler Muhammad I al-Mustansir had the fortress destroyed.
1833|The Danish consul Christian Tuxen Falbe published his survey of the ruins.|c
1866|Muhammad Khaznadar led the first locally run excavations.|c
1875|Alfred Louis Delattre began a survey of the site, and the museum was founded.|c
1884|The Saint Louis Cathedral was built on Byrsa hill.|c''')
C['events'][7]['approx']=1
M={'id':'tenochtitlan','lat':19.435,'lon':-99.131,'src':{'t':['Tenochtitlan (Wikipedia)',W+'Tenochtitlan'],'m':['Timeline of Mexico City (Wikipedia)',W+'Timeline_of_Mexico_City'],'ns':RG['newspain'][1]['Q170603']}}
M['states']=st([(1325,1428,'Tenochtitlan, city of the Mexica','t'),(1428,1521,'Aztec Empire','t'),(1521,1821,'New Spain','ns'),(1821,1901,'Mexico','m')])
M['rulers']=rul(M['src'],[('aztec',1325,1520),('newspain',1521,1821),('mexico',1821,1900)])
M['rulers']=[r for r in M['rulers'] if r['name']!='Maxtla'] # ruler of Azcapotzalco
M['pop']=[{'year':1519,'lo':200000,'hi':400000,'s':'t'},{'year':1790,'lo':112926,'hi':112926,'s':'m'}]
M['life']=[{'from':1325,'to':1521,'lang':'Classical Nahuatl','rel':'Aztec religion, with the Templo Mayor of Huitzilopochtli and Tlaloc at its center','food':'Crops from the chinampas, garden plots built in the lake','work':'Farming, crafts and long distance trade by the pochteca','s':'t'}]
M['events']=ev('m','''~1325|The Mexica founded Tenochtitlan on an island in Lake Texcoco.|t
1428|The Aztec Empire was formed, with Tenochtitlan as its capital.|t
~1453|A long levee was finished that kept fresh water around the city.|t
~1470|The calendar stone was carved under Axayacatl.|t
1473|Tenochtitlan fought a war against its sister city Tlatelolco.|t
~1500|The city was rebuilt under Ahuitzotl after a flood of the lake.|t
1519|Hernan Cortes arrived on November 8.|t
1521|After a siege that began in May, Cortes captured the city on August 13.|t
1522|Work on the National Palace began.
1537|A mint was built.
1551|The Royal and Pontifical University of Mexico was founded.
1573|Work on the Metropolitan Cathedral began.
1592|The Alameda park was created.
1629|A flood struck the city.
1692|A riot broke out in the city.
1736|The Palace of the Inquisition was built.
1778|The Academy of San Carlos was founded.
1813|The cathedral was completed.
1824|The Federal District was created.
1847|United States troops fought their way into the city in September.
1863|French troops occupied the city.
1864|Maximilian became emperor of Mexico.
1887|The monument to Cuauhtemoc was erected.''')
B=json.load(open('/root/w/v3/guide/beijing.json'))
B['rulers']=rul(B['src'],[('liao',938,1122),('jin2',1125,1215),('mongol',1215,1271),('yuan',1271,1368),('ming',1368,1644),('qing',1644,1901)])
for g in(R,C,M,B):
    json.dump(g,open(f"/root/w/v3b_data/guide/{g['id']}.json",'w',encoding='utf8'),ensure_ascii=False,indent=0)
