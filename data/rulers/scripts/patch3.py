exec(open('patch1.py').read().split("off('numidia'")[0])
NEW='''east_europe|d_warsaw|Duchy of Warsaw|1807|1815|Duke||PL[50.2,15.8,53.9,23.7]:1807:1815|
east_europe|hetman|Cossack Hetmanate|1649|1764|Hetman||UA[48.5,29.5,52.4,35]:1649:1764|l
east_europe|karabakh|Karabakh Khanate|1748|1822|Khan||AZ[38.9,45.8,40.6,48]:1748:1822|l
west_europe|it_nap|Kingdom of Italy (Napoleonic)|1805|1814|King||IT[43,8.6,46.8,13.6]:1805:1814|
west_europe|rhine|Confederation of the Rhine|1806|1813|Ruler||DE:1806:1813|l
west_europe|holland|Kingdom of Holland|1806|1810|King||NL:1806:1810|
west_europe|batav|Batavian Republic|1795|1806|Ruler||NL:1795:1806|
west_europe|northger|North German Confederation|1866|1871|Ruler||DE[50,6,55,14.8]:1866:1871|l
west_europe|helvet|Helvetic Republic|1798|1803|Ruler||CH:1798:1803|
west_europe|midfr|Middle Francia|843|855|Ruler||IT[42.6,7,46.6,13]:843:855 BE[49.5,4,51.5,6.4]:843:855 NL:843:855 LU:843:855 FR[43,4.8,49.6,7.8]:843:855|
west_europe|lothar|Lotharingia|855|959|Ruler||BE[49.5,4,51.5,6.4]:855:959 NL:855:959 LU:855:959 FR[47.8,5,49.6,7]:855:925|l'''
for l in NEW.split('\n'): add(l)
s=s.replace('RU[54.3,19.5,55.3,22.9]:1255:1525 PL[53,18.3,54.9,22]:1230:1466 EE,LV:1237:1561|l','RU[54.3,19.5,55.3,22.9]:1255:1525 PL[53,18.3,54.9,22]:1230:1466 EE,LV:1237:1561|')
s=s.replace('RO[45.4,21,48,26.3]:1003:1541 RO[45.4,21,48,26.3]:1711:1900','RO[45.45,20.2,48.3,26.4]:1003:1541 RO[45.45,20.2,48.3,26.4]:1711:1900 RO[44.6,20.2,45.45,22.4]:1030:1552 RO[44.6,20.2,45.45,22.4]:1718:1900')
s=s.replace('RO[45.4,21.5,48,26.3]:1541:1711','RO[45.45,20.2,48.3,26.4]:1541:1711')
s=s.replace('ME:1499:1696|','ME:1499:1696 RO[43.7,27,45.3,29.7]:1420:1878 RO[44.6,20.2,46.2,22.4]:1552:1716|')
s=s.replace('BG:1185:1396 MK:1204:1282|','BG:1185:1396 MK:1204:1282 RO[43.6,22.5,45,29.7]:1185:1330|')
s=s.replace('IT[44.2,6.7,46.4,8.6]:1416:1861','IT[44.1,6.6,46.5,8.95]:1416:1802 IT[44.1,6.6,46.5,8.95]:1814:1861')
s=s.replace('west_europe|swiss2|Swiss Confederation|1815|1900|President|Q688230|CH:1815:1900','west_europe|swiss2|Swiss Confederation|1803|1900|President|Q688230|CH:1803:1900')
open('table.py','w').write(s)
r=open('realms.py').read()
r=r.replace("SQ={","SQ={'d_warsaw':('Q152115','Duchy of Warsaw'),'hetman':('Q212439','Cossack Hetmanate'),'karabakh':('Q1636212','Karabakh Khanate'),'it_nap':('Q223936','Kingdom of Italy'),'rhine':('Q154741','Confederation of the Rhine'),'holland':('Q212278','Kingdom of Holland'),'batav':('Q188553','Batavian Republic'),'northger':('Q150981','North German Confederation'),'helvet':('Q206696','Helvetic Republic'),'midfr':('Q468902','Middle Francia'),'lothar':('Q6673921','Lotharingia'),",1)
open('realms.py','w').write(r)
