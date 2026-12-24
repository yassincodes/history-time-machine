import json,glob,csv,collections,re
from clean import yr
RR={}
for f in glob.glob('/root/w/next/guide/r_*.json'):
    if 'middle' in f: continue
    for r in json.load(open(f))['realms']: RR[r['id']]=r
# certain dates, written from general knowledge, not from the data
K='''rome_af 14 Augustus|rome_af 117 Trajan|rome_af 337 Constantine|vandal 477 Geiseric|byzantium 565 Justinian I|byzantium 1025 Basil II|byzantium 1453 XI|umayyad_na 705 Abd al-Malik|abbasid_na 809 Harun|aghlabid 909 Ziyadat|fatimid_na 1021 Hakim|almohad 1199 Mansur|hafsid 1277 Mustansir|ayyubid_na 1193 Saladin|mamluk_na 1277 Baibars|ottoman_ee 1481 Mehmed II|ottoman_ee 1566 Suleiman|ottoman_ee 1839 Mahmud II|tunis_hus 1735 Husayn I|tunis_hus 1814 Hammuda|tunis_hus 1855 Ahmad I|tunis_hus 1859 Muhammad II|tunis_fr 1882 Sadiq|egypt_anc -1212 Ramesses II|ptolemy -30 Cleopatra|macedon_ee -323 Alexander the Great|macedon_ee -336 Philip II|england 1087 William the Conqueror|england 1509 Henry VII |england 1547 Henry VIII|england 1603 Elizabeth I|england 1649 Charles I |scotland 1329 Robert I |uk 1837 William IV|france 1270 Louis IX|france 1547 Francis I |france 1610 Henry IV|france 1715 Louis XIV|france2 1814 Napoleon|spain 1598 Philip II |spain 1788 Charles III|portugal 1521 Manuel I |portugal 1750 John V |granada 1391 Muhammad V|cordoba_c 961 Rahman III|cordoba_e 788 Rahman I|visigoth 507 Alaric II|ostrogoth 526 Theodoric|hre 1190 Barbarossa|hre 1378 Charles IV|hre 1556 Charles V|brandenburg 1786 Frederick II|germany 1888 Wilhelm I|austria 1780 Maria Theresa|hungary 1490 Matthias Corvinus|poland 1370 Casimir III|poland 1696 Sobieski|russia 1584 Ivan the Terrible|russia 1725 Peter the Great|russia 1796 Catherine II|russia 1881 Alexander II |sweden 1560 Gustav I |denmark 1648 Christian IV|norway 1263 Haakon IV|kievan 1015 Vladimir the Great|maurya -232 Ashoka|gupta 415 Chandragupta II|chola 1014 Rajaraja I|delhi 1236 Iltutmish|mughal 1605 Akbar|mughal 1707 Aurangzeb|vijaya 1529 Krishnadeva|maratha 1680 Shivaji|sikh 1839 Ranjit|raj 1880 Lytton|qin -210 Qin Shi|han -87 Wu of Han|tang 649 Taizong|tang 705 Wu Zetian|yuan 1294 Kublai|ming 1398 Hongwu|ming 1424 Yongle|ming 1620 Wanli|qing 1722 Kangxi|qing 1796 Qianlong|qing 1861 Xianfeng|mongol 1227 Genghis|tokugawa 1651 Iemitsu|tokugawa 1745 Yoshimune|joseon 1450 Sejong|khmer 1218 Jayavarman VII|siam 1868 Mongkut|ayutthaya 1605 Naresuan|konbaung 1878 Mindon|ethiopia 1468 Zara Yaqob|ethiopia 1868 Tewodros II|ethiopia 1889 Yohannes IV|zulu 1828 Shaka|kongo 1543 Afonso I|merina 1828 Radama I|aztec 1469 Moctezuma I|aztec 1520 Moctezuma II|inca 1471 Pacha|inca 1533 Atahualpa|usa 1797 Washington|usa 1865 Lincoln|usa 1809 Jefferson|brazil_e 1889 Pedro II|brazil_e 1831 Pedro I |gcolomb 1830 Bol|mexico 1876 Lerdo|palenque 683 Pakal|tikal 734 Jasaw|venice 1423 Mocenigo|savoy 1849 Carlo Alberto|italy 1878 Victor Emmanuel II|belgium 1865 Leopold I |papal 1303 Boniface|papal 1521 Leo X|papal 1846 Gregory XVI|hoysala 1152 Vishnuvardhana|almoravid 1106 ashfin|marinid 1331 Uthman II|alaouite 1727 Ismail|alaouite 1822 Slimane|saadi 1603 Ahmad al-Mansur|bengal_n 1756 Alivardi|bosnia 1391 Tvrtko|numidia -148 Masinissa|kushan_sa 150 Kanishka'''.split('|')
good=bad=0;B=[]
for k in K:
    i,y,n=k.split(' ',2);y=int(y)
    m=[r for r in RR[i]['rulers'] if n.strip().lower() in (r[2]+' ').lower() or (n.endswith(' ') and (n.lower() in (r[2]+' ').lower()))]
    hit=[r for r in m if abs(r[1]-y)<=1]
    if hit: good+=1
    else: bad+=1;B.append((k,[r[:3] for r in m][:3]))
print('certain end dates: agree',good,'of',good+bad);[print('  miss',b) for b in B]
# second statement in the source: heads listed on the state item itself
rs=list(csv.DictReader(open('/root/w/v3b_data/ruler_sources.csv')));byh=collections.defaultdict(list)
for r in rs: byh[r['ruler_item']].append((int(r['from']),int(r['to']),r['realm_id'],r['ruler']))
ok=no=0;M=[]
for r in csv.DictReader(open('wdq/heads.csv')):
    h=r['h'].rsplit('/',1)[1];s=yr(r['s']) if r['s'] else None;e=yr(r['e']) if r['e'] and not r['e'].startswith('http') else None
    if h not in byh or s is None or s>1900: continue
    if any(abs(a-s)<=1 or (e and abs(b-e)<=1) for a,b,_,_ in byh[h]): ok+=1
    else: no+=1;M.append((r['hen'],r['sen'],s,e,byh[h][:2]))
print('state item statements: agree',ok,'of',ok+no);[print('  ',m) for m in M[:25]]
