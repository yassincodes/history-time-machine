# region | id | name | from | to | title | offices (QID or QID:from:to, of:Label, dyn:/jur:Label@QID, cn:Name, hd:arabic) | areas | flags(l loose,z stateless)
T='''
north_africa|egypt_anc|Ancient Egypt|-3000|-332|Pharaoh|Q37110|EG:-3000:-525 EG:-404:-343 PS,IL[31.2,34.2,32.2,35]:-1450:-1150|l
north_africa|persia_eg|Achaemenid Empire|-525|-332|King of Kings|Q37110:-525:-404 Q37110:-343:-332|EG:-525:-404 EG:-343:-332|
north_africa|ptolemy|Ptolemaic Kingdom|-305|-30|Pharaoh|Q37110:-305:-30|EG:-305:-30 LY[29,19,33.2,25.2]:-300:-96 CY:-294:-58|
north_africa|kush|Kingdom of Kush|-1070|350|King|Q38037531|SD[13,29,22,37]:-1070:350 EG:-744:-656|l
north_africa|makuria|Makuria|550|1400|King|Q14957157|SD[16,29,22,34]:550:1400|l
north_africa|sennar|Sultanate of Sennar|1504|1821|Sultan|Q14954314|SD[9,30,19,36.5]:1504:1821|l
north_africa|mahdist|Mahdist State|1885|1899|Ruler||SD:1885:1899|l
north_africa|carthage|Carthage|-814|-146|King|Q106571005|TN[35,8.9,37.6,11.6]:-814:-146 TN:-480:-202 DZ[35.5,1,37.2,8.7]:-450:-202 LY[31.8,11.3,33.3,16.5]:-500:-161|l
north_africa|numidia|Kingdom of Numidia|-202|-46|King|Q2738140|DZ[34.5,-1,37.2,9]:-202:-46 TN[33.8,7.4,37,9.2]:-150:-46|l
north_africa|mauretania|Kingdom of Mauretania|-110|40|King||MA[33,-9,36,-1]:-110:40 DZ[34.5,-1,37,5]:-33:40|l
north_africa|cyrene|Cyrene and the Greek cities of Cyrenaica|-631|-300|King|of:Cyrene|LY[31.5,19.9,33.1,23]:-631:-300|l
north_africa|rome_af_r|Roman Republic|-146|-27|Consuls||TN[35,8.9,37.6,11.6]:-146:-46 TN:-46:-27 LY[31.8,11.3,33.3,16.5]:-46:-27 LY[31.5,19.9,33.1,23.5]:-96:-27 DZ[34.5,2,37.2,9]:-46:-27 EG:-30:-27|
north_africa|rome_af|Roman Empire|-27|435|Emperor|Q842606:-27:395 Q111841409:395:435|TN:-27:435 LY[31.8,11.3,33.3,16.5]:-27:435 LY[31.5,19.9,33.1,23.5]:-27:395 DZ[34.5,2,37.2,9]:-27:435 DZ[34.5,-2,37.2,9]:40:435 MA[33.5,-7,36,-2]:40:430 EG:-27:395|
north_africa|byz_na|Eastern Roman (Byzantine) Empire|395|698|Emperor|Q18577504:395:698|LY[31.5,19.9,33.1,23.5]:395:643 EG:395:619 EG:629:641 TN:534:698 LY[31.8,11.3,33.3,16.5]:534:643 DZ[35,5,37.2,9]:534:698|
north_africa|vandal|Vandal Kingdom|435|534|King|Q28121087|TN:439:534 DZ[35,5,37.2,9]:435:534 LY[31.8,11.3,33.3,16.5]:455:534|
north_africa|rashidun_na|Rashidun Caliphate|641|661|Caliph|Q180465|EG:641:661 LY:643:661|l
north_africa|umayyad_na|Umayyad Caliphate|661|750|Caliph|Q67497236|EG:661:750 LY:661:747 TN:698:747 DZ[34,-2,37.2,9]:705:747 MA:708:740|
north_africa|abbasid_na|Abbasid Caliphate|750|935|Caliph|Q28541943|EG:750:868 EG:905:935 LY[31.5,19.9,33.1,25.2]:750:868 TN:761:800 LY[31.8,11.3,33.3,16.5]:761:800|
north_africa|aghlabid|Aghlabid Emirate of Ifriqiya|800|909|Emir|Q51680298:800:909|TN:800:909 DZ[34.8,5,37.2,9]:800:909 LY[31.8,11.3,33.3,16.5]:800:909|
north_africa|rustamid|Rustamid Imamate|776|909|Imam|of:Rustamid|DZ[32,-1,36.5,4.9]:776:909|l
north_africa|idrisid|Idrisid Dynasty|788|974|Sultan|of:Idrisid dynasty|MA[31,-10,36,-1]:788:974|l
north_africa|tulunid_na|Tulunid Emirate|868|905|Emir|of:Tulunids|EG:868:905 LY[31.5,19.9,33.1,25.2]:868:905|
north_africa|ikhshid_na|Ikhshidid Emirate|935|969|Emir|of:Ikhshidid dynasty|EG:935:969|
north_africa|fatimid_na|Fatimid Caliphate|909|1171|Caliph|Q14979753|TN:909:972 DZ[34.5,2,37.2,9]:909:972 LY[31.8,11.3,33.3,16.5]:909:972 EG:969:1171 LY[31.5,19.9,33.1,25.2]:914:1050|
north_africa|zirid|Zirid Emirate of Ifriqiya|972|1148|Emir|Q51680298:972:1108 per:viceroy of Ifriqiya=Yahya ibn Tamim;Ali ibn Yahya|TN:972:1057 TN[34.2,9.8,36.9,11.6]:1057:1148 DZ[34.5,2,37.2,9]:972:1014 LY[31.8,11.3,33.3,16.5]:972:1001|
north_africa|hammadid|Hammadid Emirate|1014|1152|Emir|Q14693806|DZ[34.5,1.5,37.2,8.7]:1014:1152|l
north_africa|almoravid|Almoravid Empire|1060|1147|Emir|Q14959045|MA:1060:1147 DZ[34,-2.2,37,3.2]:1082:1147 MR:1060:1147|
north_africa|almohad|Almohad Caliphate|1147|1269|Caliph|Q14723495|MA:1147:1269 DZ:1152:1235 TN:1159:1229 LY[31.8,11.3,33.3,16.5]:1160:1229|
north_africa|hafsid|Hafsid Sultanate|1229|1574|Sultan|Q50975712|TN:1229:1574 DZ[34.5,4.5,37.2,9]:1229:1510 LY[31.8,11.3,33.3,16.5]:1229:1510|
north_africa|marinid|Marinid Sultanate|1244|1465|Sultan|of:Marinid dynasty|MA[32.6,-10,36,-1]:1248:1269 MA:1269:1465|
north_africa|zayyanid|Zayyanid Kingdom of Tlemcen|1235|1554|Sultan|of:Kingdom of Tlemcen Q137596297|DZ[33.5,-2.2,37,4.4]:1235:1516 DZ[33.5,-2.2,36,1.5]:1516:1554|l
north_africa|wattasid|Wattasid Sultanate|1472|1554|Sultan|Q14566713:1472:1549|MA:1472:1525 MA[33,-7,36,-1]:1525:1549|l
north_africa|saadi|Saadi Sultanate|1510|1659|Sultan|Q14566713:1549:1659|MA:1549:1659 MA[29,-10.5,33,-5]:1525:1549|
north_africa|alaouite|Alaouite Sultanate of Morocco|1666|1900|Sultan|Q14566713:1666:1908|MA:1666:1900|
north_africa|ayyubid_na|Ayyubid Sultanate|1171|1250|Sultan|jur:Ayyubid dynasty@Q4115925:1171:1250|EG:1171:1250 LY[31.5,19.9,33.1,25.2]:1173:1250|
north_africa|mamluk_na|Mamluk Sultanate|1250|1517|Sultan|Q4115925:1250:1382 Q48896564:1382:1517|EG:1250:1517 LY[31.5,19.9,33.1,25.2]:1250:1517|
north_africa|ottoman_na|Ottoman Empire|1517|1900|Sultan|Q15315411|EG:1517:1798 EG:1801:1805 LY:1551:1711 LY:1835:1900 DZ[34,-2,37.2,9]:1525:1830|
north_africa|egypt_ma|Egypt under the Muhammad Ali dynasty|1805|1900|Wali or Khedive|per:wali=Abbas I of Egypt per:khedive=Isma'il Pasha;Abbas II dyn:Muhammad Ali dynasty@Q127878|EG:1805:1900 SD:1821:1885|
north_africa|algiers|Regency of Algiers (Ottoman)|1516|1830|Beylerbey|jur:Regency of Algiers@Q51211994|DZ[34,-2,37.2,9]:1516:1830|l
north_africa|tunis_ott|Regency of Tunis (Ottoman)|1574|1705|Bey|Q744514:1631:1705|TN:1574:1705|
north_africa|tunis_hus|Beylik of Tunis (Husainid)|1705|1881|Bey|Q744514:1705:1881|TN:1705:1881|
north_africa|tunis_fr|French Protectorate of Tunisia|1881|1900|Bey|Q744514:1881:1902|TN:1881:1900|
north_africa|karamanli|Karamanli Tripolitania|1711|1835|Pasha|of:Karamanli|LY:1711:1835|l
north_africa|algeria_fr|French Algeria|1830|1900|Head of state of France|Q3439814:1830:1848 Q191954:1848:1852 Q5373953:1852:1870 Q191954:1870:1900|DZ[35,-2.2,37.2,9]:1830:1900 DZ:1870:1900|
east_europe|rome_ee_r|Roman Republic|-168|-27|Consuls||GR:-146:-27 AL,MK:-148:-27 TR[36,26,42.2,30]:-129:-27 CY:-58:-27|
east_europe|rome_ee|Roman Empire|-27|395|Emperor|Q842606:-27:395|GR:-27:395 AL,MK:-27:395 HR,BA,SI:-9:395 RS[42.2,19,45,23]:15:395 BG:46:395 HU[45.7,16,48,19.2]:9:395 RO[44,21,47.5,25.6]:106:271 RO[43.6,27,45.3,29.7]:46:395 TR[36,26,42.2,30]:-27:395 TR:-17:395 ME,XK:9:395 CY:-27:395|
east_europe|greece_c|Greek city-states|-800|-338|Ruler||GR[36,20,40,28.3]:-800:-338 TR[36.5,26,40.2,27.8]:-800:-546 GR[34.8,23.4,35.8,26.4]:-800:-67|l
east_europe|mycenae|Mycenaean Greece|-1600|-1100|Ruler||GR[36.4,21,39.7,24.2]:-1600:-1100|l
east_europe|minoan|Minoan civilization|-2700|-1450|Ruler||GR[34.8,23.4,35.8,26.4]:-2700:-1450|l
east_europe|hittite|Hittite Empire|-1650|-1180|King|per:monarch=Muwatalli II|TR[36.5,30,42,39]:-1650:-1180|l
east_europe|phrygia|Phrygia|-1100|-695|King|of:Phrygia|TR[37.5,29,40.7,34]:-1100:-695|l
east_europe|urartu|Kingdom of Urartu|-860|-590|King|Q14488671|TR[37.5,39,41,45]:-860:-590 AM:-780:-590|l
east_europe|lydia|Kingdom of Lydia|-680|-546|King|Q27926942|TR[37,27,40.5,33]:-680:-546|l
east_europe|persia_ee|Achaemenid Empire|-546|-330|King of Kings||TR:-546:-333 AM,GE:-546:-330 CY:-525:-332|l
east_europe|macedon_ee|Kingdom of Macedon|-393|-168|King|Q622602|GR[39.8,21,41.8,26.4]:-393:-168 GR:-338:-196 TR:-333:-301 BG[41.5,22.3,43,28]:-341:-281 MK:-350:-168|
east_europe|pergamon|Kingdom of Pergamon|-282|-129|King|per:ruler=Philetaerus per:king=Attalus I|TR[37,26,41,30]:-282:-129|l
east_europe|seleucid_ee|Seleucid Empire|-301|-64|King|Q28089939|TR[36,30.5,38,40]:-301:-64 TR[36.5,27,40,32]:-281:-188 AM:-200:-190|l
east_europe|armenia_k|Kingdom of Armenia|-190|428|King|Q14368159:-190:428|AM:-190:428 TR[37.5,39.5,41.5,45]:-190:387|l
east_europe|byzantium|Eastern Roman (Byzantine) Empire|395|1453|Emperor|Q18577504:395:1204 Q141104507:1204:1261 Q18577504:1259:1453|GR:395:1204 GR[36.4,21.5,38.2,23.3]:1262:1453 GR[40,22.5,41.2,24.5]:1246:1423 TR:395:1071 TR[40.8,27,42,29.6]:1071:1204 TR[36.5,26,41.5,30.5]:1097:1300 TR[40.9,28.5,41.4,29.4]:1261:1453 TR[40,26,42,29]:1261:1360 BG:395:681 BG:1018:1185 AL:395:1204 MK:395:850 MK:1018:1204 RS[42.2,19,45,23]:395:610 RS[42.2,19,45,23]:1018:1180 HR[42.3,15,44.5,18.6]:535:1060 BA,ME,XK:395:610 RO[43.6,27,45.3,29.7]:395:680 CY:395:1191 UA[44.3,33,45.2,34.2]:395:1204|
east_europe|latin_e|Latin Empire of Constantinople|1204|1261|Emperor|of:Latin Empire|TR[40.8,27,42,29.6]:1204:1261 GR[37.5,21.5,41,24]:1204:1224|l
east_europe|trebizond|Empire of Trebizond|1204|1461|Emperor|Q28150764|TR[40.3,37,41.6,41.6]:1204:1461|
east_europe|rum|Sultanate of Rum|1077|1308|Sultan|Q28478595|TR[36.5,30.5,41.2,41]:1077:1308|l
east_europe|ottoman_ee|Ottoman Empire|1299|1900|Sultan|Q15315411|TR[39.3,28.6,41.2,31.5]:1299:1361 TR[39,26,42.1,33]:1361:1400 TR[39,26,42.1,33.4]:1400:1453 TR:1453:1900 BG:1396:1878 GR:1460:1830 GR[39.5,19.5,41.8,26.5]:1387:1900 GR[34.8,23.4,35.8,26.4]:1669:1898 MK:1392:1900 RS,XK:1459:1804 XK:1804:1900 BA:1463:1878 AL:1479:1900 HU[45.7,16.5,48,22]:1541:1686 HR[44.8,16.8,46,19.5]:1526:1687 UA[44.3,28.5,46.5,36.7]:1478:1774 CY:1571:1878 ME:1499:1696 RO[43.7,27,45.3,29.7]:1420:1878 RO[44.6,20.2,46.2,22.4]:1552:1716|
east_europe|bulg1|First Bulgarian Empire|681|1018|Ruler|of:First Bulgarian Empire of:Danube Bulgar Khanate Q12298699:900:1018|BG:681:1018 MK:850:1018 RO[43.6,22,46,29.7]:681:1000 RS[42.2,19,45,23]:924:1018|
east_europe|bulg2|Second Bulgarian Empire|1185|1396|Tsar|Q12298699:1185:1396|BG:1185:1396 MK:1204:1282 RO[43.6,22.5,45,29.7]:1185:1330|
east_europe|bulg3|Principality of Bulgaria|1878|1900|Prince|Q12298699:1878:1918 jur:Principality of Bulgaria|BG:1878:1900|
east_europe|serbia_med|Medieval Serbia|1166|1459|Ruler|per:monarch=Stefan Dušan dyn:Nemanjić dynasty@Q12097|RS[42.2,19,44.5,23]:1180:1459 XK,ME:1186:1455 MK:1282:1392 AL:1343:1360|l
east_europe|serbia_mod|Principality and Kingdom of Serbia|1804|1900|Ruler|jur:Principality of Serbia jur:Kingdom of Serbia dyn:House of Obrenović|RS[42.8,19,44.9,23]:1804:1900|
east_europe|bosnia|Kingdom of Bosnia|1154|1463|Ruler|Q140235974|BA:1154:1463|l
east_europe|croatia|Kingdom of Croatia|925|1102|King|Q84020495:925:1102|HR:925:1102|l
east_europe|ragusa|Republic of Ragusa|1358|1808|Ruler||HR[42.4,17,43,18.6]:1358:1808|
east_europe|avars|Avar Khaganate|568|796|Khagan|of:Avar Khaganate|HU,RO[45.5,16,48.5,27]:568:796 HU:568:796 SK:568:796|l
east_europe|hungary|Kingdom of Hungary|895|1900|King|Q6412254|HU:895:1541 HU[45.7,16,48.6,19]:1541:1686 HU:1686:1900 SK:1000:1900 HR:1102:1900 RO[45.45,20.2,48.3,26.4]:1003:1541 RO[45.45,20.2,48.3,26.4]:1711:1900 RO[44.6,20.2,45.45,22.4]:1030:1552 RO[44.6,20.2,45.45,22.4]:1718:1900 RS[44.9,18.8,46.2,21.6]:1100:1526 RS[44.9,18.8,46.2,21.6]:1699:1900|
east_europe|poland|Kingdom of Poland and Commonwealth|966|1795|King|Q55850874:960:1300 Q3273712:1025:1795|PL:966:1793 PL[49,16,54.2,24.2]:966:1795 UA[48.5,22.6,51.5,26.5]:1349:1772 UA[48,26,52,32]:1569:1667 UA[48,26,51.8,30]:1667:1793 LT,BY:1569:1795 LV:1561:1721|
east_europe|lithuania|Grand Duchy of Lithuania|1236|1569|Grand Duke|Q2639920|LT:1236:1569 BY:1300:1569 UA[48,26,52,33]:1362:1569 RU[53,30.5,56,33.5]:1404:1514|
east_europe|teutonic|State of the Teutonic Order|1230|1561|Grand Master|Q9373006|RU[54.3,19.5,55.3,22.9]:1255:1525 PL[53,18.3,54.9,22]:1230:1466 EE,LV:1237:1561|
east_europe|kievan|Kievan Rus|882|1240|Grand Prince|Q26943762:882:1240|UA[48.5,24,52.4,34]:882:1240 BY:980:1130 RU[52,29,60.5,41]:882:1157|l
east_europe|novgorod|Novgorod Republic|1136|1478|Prince|Q110950777:1136:1478|RU[57.5,28,64,42]:1136:1478|l
east_europe|vladimir|Vladimir-Suzdal|1157|1363|Grand Prince|Q100708814|RU[54,35.5,58.6,46]:1157:1363|l
east_europe|moscow|Grand Principality of Moscow|1263|1547|Grand Prince|Q12370487|RU[54.8,35,57,40]:1263:1478 RU[53.5,29,64,46]:1478:1547|
east_europe|russia|Tsardom of Russia and Russian Empire|1547|1900|Ruler|Q12370489:1547:1721 Q12370487:1645:1676 Q2618625:1721:1900|RU[51,29,68,48]:1547:1900 RU[50,44,68,60]:1556:1900 RU:1640:1900 EE:1721:1900 LV:1721:1900 LT,BY:1795:1900 UA[48,30,52.4,40.2]:1667:1900 UA[45.2,31,48.5,40]:1774:1900 UA:1795:1900 UA[44.3,32.4,46.2,36.7]:1783:1900 PL[50,18,54.5,24.2]:1815:1900 FI:1809:1900 GE,AM,AZ:1828:1900 GE,AZ:1813:1828 GE:1801:1813 MD:1812:1900 TR[40,42,41.3,43.8]:1878:1900|
east_europe|horde|Golden Horde|1242|1480|Khan|of:Golden Horde|RU[45,40,53.5,56]:1242:1480 UA[45,30,49,40]:1242:1400 RU[53.5,46,57,54]:1242:1438 KZ[46,47,52,60]:1242:1480 UA[44.3,32.4,46.2,36.7]:1242:1441|l
east_europe|kazan|Khanate of Kazan|1438|1552|Khan|Q28488145|RU[54,46,57.5,53.5]:1438:1552|
east_europe|crimea|Crimean Khanate|1441|1783|Khan|Q110811870|UA[44.3,32.4,46.5,36.7]:1441:1783|
east_europe|khazar|Khazar Khaganate|650|969|Khagan|of:Khazars|RU[42.5,38,50,49]:650:969 UA[44.5,33,49,40]:650:969|l
east_europe|volgab|Volga Bulgaria|900|1236|Ruler|of:Volga Bulgaria|RU[53,47,56.5,53]:900:1236|l
east_europe|scythia|Scythian peoples|-700|-200|Ruler|of:Scythia|UA:-700:-200 RU[45,37,52,48]:-700:-300|lz
east_europe|bosporan|Bosporan Kingdom|-438|370|King|of:Bosporan Kingdom Q22338431|UA[44.7,34.8,45.6,36.7]:-438:370 RU[44.5,36.5,47.4,39.6]:-438:370|l
east_europe|dacia|Dacian Kingdom|-82|106|King|of:Dacia|RO[44.5,22,47.5,27]:-82:106|l
east_europe|wallachia|Principality of Wallachia|1330|1862|Prince|Q673697|RO[43.6,22.5,45.5,28.2]:1330:1862|
east_europe|moldavia|Principality of Moldavia|1346|1862|Prince|Q27569220|RO[45.5,26.2,48.3,28.3]:1346:1862 MD:1359:1812 UA[47.8,25,48.6,27.5]:1346:1775|
east_europe|transylvania|Principality of Transylvania|1541|1711|Prince|Q7244362|RO[45.45,20.2,48.3,26.4]:1541:1711|
east_europe|romania|Principality and Kingdom of Romania|1862|1900|Ruler|Q1788734 Q36789395:1862:1900|RO[43.6,22.5,45.5,29.7]:1862:1900 RO[45.5,26.2,48.3,29.7]:1862:1900|
east_europe|greece_m|Kingdom of Greece|1830|1900|King|Q87071077|GR[36,20.5,39.2,26]:1830:1881 GR[36,19.3,39.95,26]:1881:1900|
east_europe|montenegro|Montenegro|1696|1900|Prince|dyn:Petrović-Njegoš dynasty jur:Principality of Montenegro|ME:1696:1900|
east_europe|georgia_u|Kingdom of Georgia|1008|1490|King|Q135778367 of:Kingdom of Georgia|GE:1008:1490 AM:1190:1236|
east_europe|kartli|Kingdom of Kartli|1484|1801|King|of:Kingdom of Kartli|GE[41,43.3,42.6,45.1]:1484:1801|
east_europe|kakheti|Kingdom of Kakheti|1465|1762|King|of:Kingdom of Kakheti|GE[41,45.1,42.6,46.8]:1465:1762|
east_europe|imereti|Kingdom of Imereti|1455|1810|King|Q15725932:1455:1810|GE[41.8,41.5,43.2,43.3]:1455:1810|
east_europe|iberia_k|Kingdom of Iberia|-302|580|King|Q28147363|GE[41,42.8,42.8,46.5]:-302:580|l
east_europe|safavid_ee|Safavid Iran|1501|1736|Shah|Q20110796|AZ:1501:1736 AM[38.8,44,40.6,46.7]:1555:1722|
east_europe|habsburg_ee|Habsburg Monarchy and Austrian Empire|1526|1900|Ruler|Q6412254:1740:1780 Q181765:1526:1806 Q166877:1804:1900|SI:1526:1900 HR:1526:1900 UA[48,22.6,50.6,26.2]:1772:1900 PL[49.3,19,50.6,23]:1772:1900 BA:1878:1900 CZ:1526:1900|
east_europe|bohemia|Kingdom of Bohemia|870|1526|Ruler|Q27562678:870:1198 Q45341328:1085:1526|CZ:870:1526|
west_europe|rome_we_r|Roman Republic|-509|-27|Consuls||IT[41.4,12,42.3,13.3]:-509:-27 IT[37.9,8,43,18.6]:-272:-27 IT:-200:-27 ES,PT:-133:-27 ES[36,-7,43.2,3.4]:-206:-133 FR:-51:-27 FR[42.4,3,44.5,7.6]:-121:-51 BE,LU:-51:-27 MT:-218:-27|
west_europe|rome_we|Roman Empire|-27|476|Emperor|Q842606:-27:395 Q111841409:393:476|IT[41.4,12,42.3,13.3]:-27:476 IT[37.9,8,43,18.6]:-27:476 IT:-27:476 ES,PT:-27:409 FR:-27:476 BE,LU:-27:450 NL[50.7,3.3,52.1,6.2]:-12:406 CH:-15:401 AT:-15:476 DE[47.2,6,50.7,8.6]:-12:406 DE[47.2,6,48.95,13]:-15:450 GB[50,-5.8,55,1.8]:43:410 MT:-27:476|
west_europe|kings_rome|Kingdom of Rome|-753|-509|King|Q55375123|IT[41.6,12.1,42.1,12.9]:-753:-509|
west_europe|etruscan|Etruscan cities|-800|-264|Ruler||IT[42.05,10.2,44,12.4]:-800:-264|l
west_europe|magna_g|Greek cities of southern Italy and Sicily|-735|-272|Ruler|of:Syracuse|IT[37.2,14.1,40.9,18.6]:-735:-272 IT[36.6,14,38.3,15.7]:-735:-212|l
west_europe|celts|Celtic peoples (Gauls)|-500|-51|Ruler||FR:-500:-51 BE,CH,LU:-500:-51|lz
west_europe|iberians|Iberian and Celtiberian peoples|-600|-133|Ruler||ES,PT:-600:-206 PT:-206:-139 ES[40,-9.4,43.8,-1.5]:-206:-133|lz
west_europe|punic_we|Carthage|-237|-206|Ruler||ES[36,-7.5,39.5,0.3]:-237:-206|l
west_europe|britons|Celtic Britons|-600|43|Ruler||GB[49.9,-5.8,55.8,1.8]:-600:43|lz
west_europe|odoacer|Kingdom of Odoacer|476|493|King|Q271148:476:493|IT:476:493|
west_europe|ostrogoth|Ostrogothic Kingdom|493|553|King|Q22953196:493:553|IT:493:540 IT[43,7,46.8,13.5]:540:553|
west_europe|byz_it|Eastern Roman (Byzantine) Empire|536|1071|Emperor|Q18577504:536:1071|IT[41.6,12.1,42.2,12.9]:540:751 IT[44,12,45.5,12.8]:540:717 IT[44,11.9,44.8,12.5]:540:751 IT[39.9,15.6,41.5,18.6]:876:1071 IT[36.6,12.4,38.3,15.7]:535:878 IT[40.6,14,40.95,14.5]:540:763 MT:535:870|
west_europe|lombard|Kingdom of the Lombards|568|774|King|Q22997793|IT[42.6,7,46.6,13]:568:774|
west_europe|papal|Papal States|754|1870|Pope|Q19546|IT[41.3,11.5,42.9,13.3]:754:1870 IT[42.6,12,43.9,13.9]:1210:1860 IT[44,11,44.9,12.5]:1506:1859|
west_europe|sicily_ar|Emirate of Sicily|878|1072|Emir|dyn:Kalbids@Q51954429|IT[36.6,12.4,38.3,15.7]:878:1072 MT:870:1091|
west_europe|sicily_no|Kingdom of Sicily|1072|1282|King|Q3930923:1072:1282 Q181765:1220:1250|IT[36.6,12.4,41.7,18.6]:1130:1282 IT[36.6,12.4,38.3,15.7]:1072:1130 MT:1091:1282|
west_europe|naples|Kingdom of Naples|1282|1816|King|Q21096118 Q58005590:1504:1700|IT[38,13.5,41.8,18.6]:1282:1816|
west_europe|sicily_ar2|Kingdom of Sicily (Aragonese and Spanish)|1282|1816|King|Q3930923:1282:1409 Q58631963:1409:1700 Q3930923:1700:1816|IT[36.6,12.4,38.3,15.7]:1282:1713|
west_europe|twosic|Kingdom of the Two Sicilies|1816|1861|King|per:Monarch of the Kingdom of the Two Sicilies=Ferdinand II of the Two Sicilies|IT[36.6,12.4,41.8,18.6]:1816:1861|
west_europe|venice|Republic of Venice|697|1797|Doge|Q858316|IT[45.2,12,45.7,12.9]:697:1405 IT[45,10.5,46.6,13.4]:1405:1797 HR[43.4,13.5,45.4,16.6]:1409:1797 GR[34.8,23.4,35.8,26.4]:1212:1669 GR[38,19.3,39.9,20.9]:1386:1797 CY:1489:1571|
west_europe|genoa|Republic of Genoa|1099|1797|Doge|Q3712541|IT[43.8,7.5,44.6,10]:1099:1797 FR[41.3,8.5,43.1,9.6]:1284:1768|
west_europe|milan|Duchy of Milan|1277|1796|Duke|Q58796672 Q58005590:1540:1700 Q6412254:1740:1780|IT[44.9,8.7,46.2,10.4]:1277:1796|
west_europe|florence|Republic of Florence|1115|1532|Ruler||IT[43.3,10.3,44.2,12]:1115:1532|
west_europe|tuscany|Duchy of Florence and Grand Duchy of Tuscany|1532|1859|Grand Duke|per:list of rulers of Tuscany=Cosimo I de' Medici, Grand Duke of Tuscany per:Grand Duchy of Tuscany=Cosimo I de' Medici, Grand Duke of Tuscany|IT[42.3,9.8,44.2,12.2]:1532:1859|
west_europe|savoy|Savoy and Kingdom of Sardinia|1416|1861|Ruler|Q111730452 Q3715903 Q21329101|IT[44.1,6.6,46.5,8.95]:1416:1802 IT[44.1,6.6,46.5,8.95]:1814:1861 IT[38.8,8,41.3,9.9]:1720:1861 IT[43.8,7.5,44.6,10]:1815:1861|
west_europe|italy|Kingdom of Italy|1861|1900|King|Q271148:1861:1900|IT:1861:1900 IT[41.6,12.1,42.2,12.9]:1870:1900|
west_europe|suebi|Kingdom of the Suebi|409|585|King|Q65028901:409:585|PT[39,-9.5,42.2,-6]:409:585 ES[41.8,-9.4,43.8,-7]:409:585|l
west_europe|visigoth|Visigothic Kingdom|418|720|King|Q22953238|FR[43,-1.8,46.5,3]:418:507 ES:476:711 PT:585:711 FR[42.4,1,43.8,4.2]:507:720|
west_europe|umayyad_es|Umayyad Caliphate|711|756|Caliph|Q67497236:711:750|ES[36,-9,42,3.4]:711:756 PT:711:756|
west_europe|cordoba_e|Emirate of Cordoba|756|929|Emir|Q14565744|ES[36,-9,41.8,1]:756:929 PT[37,-9.5,41.2,-6.5]:756:929|
west_europe|cordoba_c|Caliphate of Cordoba|929|1031|Caliph|Q15057711|ES[36,-9,41.8,1]:929:1031 PT[37,-9.5,41.2,-6.5]:929:1031|
west_europe|taifas|Taifa kingdoms|1031|1091|Ruler||ES[36,-9,41.8,0.7]:1031:1091 PT[37,-9.5,40.2,-6.5]:1031:1091|l
west_europe|almoravid_es|Almoravid Empire|1091|1147|Emir|Q14959045|ES[36,-7.5,39.8,0.5]:1091:1147 PT[37,-9.5,39.5,-7]:1094:1147|
west_europe|almohad_es|Almohad Caliphate|1147|1238|Caliph|Q14723495|ES[36,-7.5,39,-0.5]:1147:1236 ES[36,-7,37.8,-4.9]:1147:1248 PT[37,-9.5,38.5,-7]:1147:1238|
west_europe|granada|Emirate of Granada|1238|1492|Sultan|Q33083118 Q115556515|ES[36,-5.6,37.7,-1.7]:1238:1492|
west_europe|asturias|Kingdom of Asturias|718|910|King|Q58769733|ES[42,-9.4,43.8,-4]:718:910|
west_europe|leon|Kingdom of León|910|1230|King|Q55502624|ES[41,-9.4,43.8,-4.6]:910:1230|
west_europe|castile|Crown of Castile|1065|1516|King|Q58005513:1065:1230 Q58005590:1230:1516|ES[41,-4.6,43.6,-2]:1065:1516 ES[39.5,-7,41.6,-1.8]:1085:1516 ES[37,-7.5,43.8,-2]:1248:1516 ES[41,-9.4,43.8,-4.6]:1230:1516 ES[36,-7.5,43.8,-1.7]:1492:1516|
west_europe|barcelona|County of Barcelona|801|1164|Count|Q38673587:801:1164|ES[40.9,0.6,42.6,3.4]:801:1164|
west_europe|aragon|Kingdom and Crown of Aragon|1035|1516|King|Q24349189:1035:1164 Q58631963:1164:1516|ES[41,-1.8,42.9,0.7]:1118:1516 ES[41.9,-1.2,42.9,0.7]:1035:1118 ES[40.5,0.2,42.6,3.4]:1164:1516 ES[37.8,-1.2,40.8,0.6]:1238:1516 ES[38.6,1.1,40.2,4.4]:1229:1516 IT[38.8,8,41.3,9.9]:1326:1516|
west_europe|navarre|Kingdom of Navarre|905|1512|King|Q29166132 hd:مملكة نبرة|ES[42.2,-2.5,43.3,-0.8]:905:1512|
west_europe|portugal|Kingdom of Portugal|1139|1900|King|Q58800860|PT:1249:1580 PT[38.6,-9.6,42.2,-6]:1139:1249 PT:1640:1900|
west_europe|spain|Spanish Monarchy|1516|1900|King|Q58005590:1516:1700 Q3847454:1700:1900|ES:1516:1900 PT:1580:1640 IT[38.8,8,41.3,9.9]:1516:1708 BE:1556:1714 LU:1556:1684 NL:1556:1581|
west_europe|franks|Frankish Kingdom|481|843|King|Q22923081:481:843|FR:507:843 BE,NL,LU:481:843 DE[47.2,6,51.5,10]:500:843 CH:537:843 AT:788:843 DE:804:843 IT[42.6,7,46.6,13]:774:843|
west_europe|france|Kingdom of France|843|1792|King|Q22923081:843:1180 Q29168087:843:1190 Q18384454:1180:1617 Q3439798:1610:1792 Q3439814:1610:1792|FR[43,-2,51.1,4.4]:843:1792 FR[43,-5,51.1,6]:1486:1792 FR[43,-2,51.1,7.2]:1601:1792 FR[48,6,49.3,8.3]:1681:1792|
west_europe|france2|France|1792|1900|Head of state|Q5373953:1804:1815 Q3439814:1814:1848 Q3439798:1824:1830 Q191954:1848:1852 Q5373953:1852:1870 Q191954:1870:1900|FR:1792:1900 BE:1795:1814 NL:1810:1813 FR[42.4,6.6,46.4,7.8]:1860:1900 IT[43.8,6.6,45.9,9]:1802:1814|
west_europe|burgundy_nl|Burgundian Netherlands|1384|1556|Duke||BE:1384:1556 NL:1433:1556|l
west_europe|brittany|Duchy of Brittany|939|1532|Duke||FR[47,-5.2,48.9,-1.1]:939:1532|
west_europe|normandy|Duchy of Normandy|911|1204|Duke|jur:Duchy of Normandy@Q460244|FR[48.5,-2,50.1,1.8]:911:1204|
west_europe|eastfr|East Francia|843|962|King|Q125664067|DE:843:962 AT:843:962|
west_europe|hre|Holy Roman Empire|962|1806|Emperor|Q181765:962:1806 Q782985:1024:1190 Q782985:1250:1508|DE:962:1806 AT:962:1806 CH:1032:1499 NL:962:1384 BE[49.5,4,51.5,6.4]:962:1384 LU:962:1443 CZ:1002:1526 IT[43.9,6.8,46.6,12]:962:1250 FR[43,5.6,47.8,7.8]:1033:1380 FR[48,6,49.3,8.3]:962:1648|l
west_europe|brandenburg|Brandenburg and Prussia|1157|1871|Ruler|Q3240735:1701:1871 Q27956904|DE[51.8,11.5,53.5,14.8]:1415:1871 PL[53,14,54.9,19.8]:1720:1871 PL[50,14.7,52,18.8]:1742:1871 PL[52,15.5,54.2,18.8]:1793:1807 PL[51.9,18.8,54.9,23.5]:1795:1807 PL[52,15.5,54.2,18.8]:1815:1871 RU[54.3,19.5,55.3,22.9]:1525:1871 DE[50.3,6,52.3,8.5]:1815:1871|
west_europe|bavaria|Duchy, Electorate and Kingdom of Bavaria|1180|1871|Ruler|Q23011565:1180:1623 Q4389210:1806:1871|DE[47.4,10.4,49.2,13.9]:1180:1871 DE[47.4,9.9,50.4,13.9]:1806:1871|
west_europe|saxony|Electorate and Kingdom of Saxony|1356|1871|Ruler|Q110471264:1356:1806 Q111594854|DE[50.3,12,51.6,15]:1485:1871|
west_europe|germany_c|German Confederation|1815|1866|Ruler||DE:1815:1866|l
west_europe|germany|German Empire|1871|1900|Emperor|Q501503|DE:1871:1900 FR[47.4,6.8,49.3,8.3]:1871:1900 PL[50,14.1,54.9,18.9]:1871:1900 RU[54.3,19.5,55.3,22.9]:1871:1900|
west_europe|austria|Austria under the Habsburgs|1282|1900|Ruler|Q6412254:1740:1780 Q181765:1440:1806 Q166877:1804:1900|AT:1282:1900 IT[45,8.7,46.6,13.4]:1815:1859 IT[45,11,46.6,14]:1859:1866 IT[46.2,10.4,47.1,12.5]:1363:1900 IT[45.5,13.5,45.9,14]:1382:1900 BE:1714:1794|
west_europe|swiss|Old Swiss Confederacy|1291|1798|Ruler||CH:1499:1798 CH[46.4,6.8,47.8,9]:1353:1499|l
west_europe|swiss2|Swiss Confederation|1803|1900|President|Q688230|CH:1803:1900|
west_europe|dutch|Dutch Republic|1581|1795|Stadtholder|per:stadtholder=William the Silent per:stadtholder of Holland=Maurice of Nassau per:stadtholder=William II, Prince of Orange;William III of England|NL:1581:1795|
west_europe|netherl|Kingdom of the Netherlands|1815|1900|King|Q2045066|NL:1815:1900 BE:1815:1830 LU:1815:1890|
west_europe|belgium|Kingdom of Belgium|1831|1900|King|Q13592862|BE:1831:1900|
west_europe|wessex|Kingdom of Wessex|519|927|King|Q21715287|GB[50.6,-3.6,51.8,-0.9]:519:927|l
west_europe|mercia|Kingdom of Mercia|527|918|King|Q21013651|GB[51.8,-3,53.5,-0.3]:527:918|l
west_europe|northumb|Kingdom of Northumbria|604|954|King|Q21162517|GB[53.6,-3.2,56,0.1]:604:954|l
west_europe|gwynedd|Kingdom of Gwynedd|450|1283|King|Q139765204|GB[52.5,-4.7,53.5,-3]:450:1283|l
west_europe|england|Kingdom of England|927|1707|King or Queen|Q18810062:899:1707|GB[49.9,-5.8,55.3,-2.9]:927:1283 GB[49.9,-5.8,55,1.8]:927:1283 GB[49.9,-5.8,55,1.8]:1283:1707 IE:1541:1707 IE[52.8,-7.2,53.9,-6]:1175:1541 FR[43.3,-1.8,45.6,0.3]:1154:1453|
west_europe|scotland|Kingdom of Scotland|843|1707|King or Queen|Q12716207|GB[55,-6.5,59,-1.7]:843:1707|
west_europe|ireland_g|Gaelic Ireland|432|1541|High King|Q889997:432:1175|IE:432:1541|l
west_europe|gbritain|Great Britain|1707|1801|King or Queen|Q110324075|GB:1707:1801 IE:1707:1801|
west_europe|uk|United Kingdom|1801|1900|King or Queen|Q111722535|GB:1801:1900 IE:1801:1900 MT:1814:1900|
west_europe|malta|Malta under the Order of Saint John|1530|1798|Grand Master||MT:1530:1798|
west_europe|iceland|Icelandic Commonwealth|930|1262|Ruler||IS:930:1262|
west_europe|denmark|Kingdom of Denmark|935|1900|King|Q18341329|DK:935:1900 SE[55.3,12.4,56.5,14.6]:980:1658 NO:1537:1814 IS:1380:1900 EE[58.9,23,59.7,28]:1219:1346 DE[54.3,8.6,54.9,10]:1460:1864|
west_europe|norway|Kingdom of Norway|872|1900|King|Q1294765|NO:872:1537 IS:1262:1380 NO:1814:1900|
west_europe|sweden|Kingdom of Sweden|970|1900|King or Queen|Q1268572|SE[56.4,11,69.1,24.2]:970:1658 SE:1658:1900 FI:1250:1809 EE:1561:1721 LV[56.5,21,58,26]:1621:1721 DE[53.9,12.5,54.7,14.2]:1648:1815|
south_asia|indus|Indus Valley Civilization|-2600|-1900|Ruler||PK:-2600:-1900 IN[22,68.5,31,77.5]:-2600:-1900|lz
south_asia|vedic|Vedic peoples|-1500|-600|Ruler||IN[24,72,33,82]:-1500:-600 PK[29,70,34,75]:-1500:-600|lz
south_asia|magadha|Kingdom of Magadha|-600|-322|King|of:Magadha of:Nanda Empire|IN[24,83,27,87.5]:-600:-322|l
south_asia|maurya|Maurya Empire|-322|-185|Emperor|Q27582039|IN[15,68,33,89]:-322:-185 PK:-305:-200 NP,BD:-300:-185|l
south_asia|satavahana|Satavahana Dynasty|-50|220|King|of:Satavahana|IN[15,73,21,82]:-50:220|l
south_asia|kushan_sa|Kushan Empire|30|350|Emperor|of:Kushan Empire|PK:30:300 IN[25,72,34,83]:78:240|l
south_asia|gupta|Gupta Empire|319|550|Emperor|Q27596022|IN[21,72,31,89]:319:550 BD:350:550|l
south_asia|pallava|Pallava Dynasty|275|897|King|Q116161761|IN[10.5,78,14.5,80.4]:275:897|l
south_asia|chalukya|Chalukya Dynasty|543|753|King|Q15962467|IN[14.5,73.5,20,79]:543:753|l
south_asia|rashtrak|Rashtrakuta Empire|753|973|King||IN[14.5,73,22,79.5]:753:973|l
south_asia|pala|Pala Empire|750|1161|King|dyn:Pala dynasty of:Pala Empire|BD:750:1161 IN[22,83.5,27,89]:750:1161|l
south_asia|chola|Chola Dynasty|848|1279|King|Q27976784|IN[8,76.8,13.6,80.4]:897:1279 LK[7.2,79.7,9.9,81.4]:1017:1070|
south_asia|w_chalukya|Western Chalukya Empire|973|1189|King|Q27960917|IN[14.5,73.5,19,79]:973:1189|l
south_asia|hoysala|Hoysala Kingdom|1026|1343|King|Q27863558|IN[12,74.5,14.5,77.8]:1026:1343|l
south_asia|ghaznavid_sa|Ghaznavid Empire|1010|1186|Sultan|Q28477649|PK:1010:1186|l
south_asia|delhi|Delhi Sultanate|1206|1526|Sultan|Q15501900|IN[24,73,32.5,88]:1206:1398 IN[25,74,31,84]:1398:1526 PK:1206:1398 PK[29,70,34,75]:1451:1526 BD:1206:1338 IN[15,73,24,80]:1310:1347|
south_asia|bengal_s|Bengal Sultanate|1338|1576|Sultan|Q28051747|BD:1338:1576 IN[21.5,86,26.6,89]:1338:1576|l
south_asia|gujarat_s|Gujarat Sultanate|1407|1573|Sultan|Q27675987 of:Gujarat Sultanate|IN[20.1,68.5,24.6,74.4]:1407:1573|
south_asia|bahmani|Bahmani Sultanate|1347|1527|Sultan|Q27803789|IN[15.6,73.5,20.3,79.5]:1347:1500|
south_asia|bijapur|Sultanate of Bijapur|1490|1686|Sultan|Q27678248|IN[15.6,73.5,18,77]:1500:1565 IN[15,73.5,18,77]:1565:1686|
south_asia|golconda|Golconda Sultanate|1518|1687|Sultan|dyn:Qutb Shahi dynasty of:Golconda|IN[16,77.5,19,82]:1518:1687|
south_asia|vijaya|Vijayanagara Empire|1336|1646|Emperor|Q27863878|IN[8,74,16,80.4]:1336:1565 IN[11.5,75.5,14.5,80.4]:1565:1646|
south_asia|mughal|Mughal Empire|1526|1857|Emperor|Q15390704|IN[24,74,32.5,84]:1526:1540 IN[24,74,32.5,84]:1555:1757 IN[20,69,34,89]:1576:1720 IN[14,73,21,80.4]:1687:1724 BD:1576:1717 PK:1526:1540 PK:1555:1748 IN[28.3,76.8,29,77.6]:1526:1857|
south_asia|sur|Sur Empire|1540|1555|Sultan|Q15501900:1540:1555 of:Sur Empire|IN[24,74,32.5,88]:1540:1555 PK:1540:1555|
south_asia|bengal_n|Nawabs of Bengal|1717|1765|Nawab|Q2637089|BD:1717:1765 IN[21.5,84,27,89]:1717:1765|
south_asia|awadh|Awadh|1722|1856|Nawab|Q2614237|IN[25.5,79.5,28.5,83.4]:1722:1856|
south_asia|hyderabad|Hyderabad State|1724|1900|Nizam|Q613006|IN[15.8,74.7,20.6,81]:1724:1900|
south_asia|maratha|Maratha Empire|1674|1818|Chhatrapati|Q2963206|IN[15.8,72.7,20.5,76.5]:1674:1818 IN[20.5,72,26,81]:1737:1803|
south_asia|mysore|Kingdom of Mysore|1399|1900|Maharaja|Q16931937:1600:1900|IN[11.7,74.9,14.6,78]:1600:1900|
south_asia|sikh|Sikh Empire|1799|1849|Maharaja|per:Maharaja=Ranjit Singh|PK[29,70,35,75.4]:1799:1849 IN[30.8,73.8,34.5,76.8]:1799:1849|
south_asia|goa|Portuguese India|1510|1900|King of Portugal|Q58800860:1510:1580 Q58800860:1640:1900|IN[14.9,73.6,15.8,74.3]:1510:1900|
south_asia|eic|British India (East India Company)|1757|1858|Governor-General|Q641589:1774:1858|BD:1765:1858 IN[21.5,84,27,89]:1765:1858 IN[8,77,16,80.4]:1801:1858 IN[24,77,31,84]:1803:1858 IN[18.8,72.7,19.4,73.3]:1757:1858 IN:1818:1858 IN[12.8,80,13.3,80.4]:1757:1858 PK[23.5,66,29,71]:1843:1858 PK:1849:1858|
south_asia|raj|British Raj|1858|1900|Viceroy and Governor-General|Q641589:1858:1905|IN,PK,BD:1858:1900|
south_asia|ahom|Ahom Kingdom|1228|1826|King|Q27341831|IN[25.8,90.5,28,96.2]:1228:1826|
south_asia|nepal_m|Malla kingdoms of the Kathmandu Valley|1201|1768|King|of:Malla|NP:1201:1768|l
south_asia|nepal|Kingdom of Nepal|1768|1900|King|Q19700527|NP:1768:1900|
south_asia|kashmir_s|Kashmir Sultanate|1339|1586|Sultan|Q24895003 of:Kashmir Sultanate|IN[33,73.8,35.5,78]:1339:1586|
south_asia|anuradhap|Anuradhapura Kingdom|-437|1017|King|Q48605742|LK:-437:1017|
south_asia|polonnar|Kingdom of Polonnaruwa|1055|1232|King|Q47528365|LK:1070:1232|
south_asia|jaffna|Jaffna Kingdom|1215|1624|King|Q51090576|LK[8.8,79.5,9.9,81]:1215:1624|
south_asia|kotte|Kingdom of Kotte|1412|1597|King|Q47494268|LK[5.8,79.6,7.9,80.5]:1412:1597|
south_asia|kandy|Kingdom of Kandy|1469|1815|King|Q47494356|LK[6.7,80.3,8.6,81.9]:1469:1815|
south_asia|ceylon_p|Portuguese and Dutch coastal Ceylon|1597|1796|Ruler||LK[5.8,79.6,7.9,80.3]:1597:1796|l
south_asia|ceylon_b|British Ceylon|1796|1900|King or Queen|Q111722535:1801:1900|LK[5.8,79.6,7.9,80.3]:1796:1900 LK:1815:1900|
east_asia|xia|Xia Dynasty (traditional)|-2070|-1600|King|cn:Xia dynasty|CN[33,109,36.5,115]:-2070:-1600|l
east_asia|shang|Shang Dynasty|-1600|-1046|King|cn:Shang dynasty|CN[32.5,109,38,118.5]:-1600:-1046|l
east_asia|zhou|Zhou Dynasty|-1046|-256|King|cn:Zhou dynasty|CN[30,105,40.5,121]:-1046:-256|l
east_asia|qin|Qin Dynasty|-221|-206|Emperor|cn:Qin dynasty|CN[22,102,41,123]:-221:-206|
east_asia|han|Han Dynasty|-202|220|Emperor|cn:Han dynasty|CN[21,99,42.5,125]:-202:9 CN[21,99,42.5,125]:23:220 CN[36.5,75,42,99]:-60:9 VN[16,102,23.4,108]:-111:220|
east_asia|xin|Xin Dynasty|9|23|Emperor|cn:Xin dynasty|CN[21,99,42.5,125]:9:23|
east_asia|wei3|Wei (Three Kingdoms)|220|265|Emperor|cn:Cao Wei|CN[32.5,95,42,125]:220:265|
east_asia|shu3|Shu Han|221|263|Emperor|cn:Shu Han|CN[24.5,99,33.2,110]:221:263|
east_asia|wu3|Eastern Wu|222|280|Emperor|cn:Eastern Wu|CN[21,108,32.5,123]:222:280|
east_asia|jin1|Jin Dynasty (265 to 420)|265|420|Emperor|cn:Jin dynasty (266–420)|CN[21,99,42,125]:280:311 CN[32.5,95,42,125]:265:280 CN[21,99,33,123]:311:420|
east_asia|liusong|Liu Song|420|479|Emperor|cn:Liu Song dynasty|CN[21,99,33,123]:420:479|
east_asia|sqi|Southern Qi|479|502|Emperor|cn:Southern Qi|CN[21,99,33,123]:479:502|
east_asia|liang|Liang Dynasty|502|557|Emperor|cn:Liang dynasty|CN[21,99,33,123]:502:557|
east_asia|chen|Chen Dynasty|557|589|Emperor|cn:Chen dynasty|CN[21,107,32,123]:557:589|
east_asia|nwei|Northern Wei|386|534|Emperor|cn:Northern Wei|CN[33,103,42.5,123]:439:534 CN[38.5,109,42.5,117]:386:439|
east_asia|nqi|Northern Qi|550|577|Emperor|cn:Northern Qi|CN[33,111.5,42,123]:550:577|
east_asia|nzhou|Northern Zhou|557|581|Emperor|cn:Northern Zhou|CN[28,99,40,111.5]:557:581 CN[33,111.5,42,123]:577:581|
east_asia|sui|Sui Dynasty|581|618|Emperor|cn:Sui dynasty|CN[33,99,42,123]:581:589 CN[21,99,42,123]:589:618|
east_asia|tang|Tang Dynasty|618|907|Emperor|cn:Tang dynasty|CN[21,99,42.5,125]:618:907 CN[36,75,45,99]:640:755 VN[16,102,23.4,108]:618:907|
east_asia|fived|Five Dynasties and Ten Kingdoms|907|960|Emperor|cn:Later Liang cn:Later Tang cn:Later Jin cn:Later Han cn:Later Zhou|CN[33,107,39.5,121]:907:960 CN[21,99,33,123]:907:975|l
east_asia|liao|Liao Dynasty|916|1125|Emperor|cn:Liao dynasty|CN[39.4,113,54,135]:938:1122 CN[42,113,54,135]:916:1125 MN:924:1120|
east_asia|song|Song Dynasty|960|1279|Emperor|cn:Song dynasty|CN[33,104,39.4,121]:960:1127 CN[21,103,33,123]:975:1279|
east_asia|wxia|Western Xia|1038|1227|Emperor|of:Western Xia|CN[36,94,42,108.8]:1038:1227|
east_asia|jin2|Jin Dynasty (1115 to 1234)|1115|1234|Emperor|cn:Jin dynasty|CN[42,113,54,135]:1125:1215 CN[33,108.5,42.5,123]:1127:1215 CN[33,108.5,36.5,119]:1215:1234|
east_asia|mongol|Mongol Empire|1206|1271|Great Khan|Q60484572|MN:1206:1271 CN[36,103,54,135]:1215:1271 CN[33,108.5,42,121]:1234:1271 KZ,KG,UZ:1220:1260 RU[50,95,58,118]:1207:1271|
east_asia|yuan|Yuan Dynasty|1271|1368|Emperor|cn:Yuan dynasty|CN[33,99,54,135]:1271:1368 CN[21,97,54,135]:1279:1368 MN:1271:1368 CN[27,79,33,99]:1271:1354|
east_asia|ming|Ming Dynasty|1368|1644|Emperor|cn:Ming dynasty|CN[21,97.5,41,125]:1368:1644 VN[16,102,23.4,108]:1407:1427|
east_asia|qing|Qing Dynasty|1644|1900|Emperor|cn:Qing dynasty|CN:1759:1900 CN[21,97.5,54,135]:1644:1759 MN:1691:1900 TW:1683:1895|
east_asia|tibet_e|Tibetan Empire|618|842|Tsenpo|jur:Tibetan Empire@Q20019155|CN[27,79,36,99]:618:842|
east_asia|tibet_g|Tibet under the Ganden Phodrang|1642|1900|Dalai Lama|Q37349|CN[27,79,34,98.8]:1642:1900|
east_asia|xiongnu|Xiongnu|-209|93|Chanyu|Q1062502|MN:-209:93|l
east_asia|turk_mn|Turkic Khaganates|552|744|Khagan|per:khagan=Bilge Qaghan|MN:552:744|l
east_asia|uyghur|Uyghur Khaganate|744|840|Khagan|of:Uyghur Khaganate|MN:744:840|l
east_asia|nyuan|Northern Yuan and Mongol khanates|1368|1691|Khan|Q60484572:1368:1635 of:Northern Yuan dynasty|MN:1368:1691|l
east_asia|jomon|Jomon culture|-10000|-300|Ruler||JP:-10000:-300|lz
east_asia|yayoi|Yayoi culture|-300|250|Ruler||JP[30,129,41.6,142]:-300:250|lz
east_asia|yamato|Imperial Japan (Yamato to Heian periods)|250|1192|Emperor|Q208233:500:1192|JP[30,129,41.6,142]:250:1192|
east_asia|kamakura|Kamakura Shogunate|1192|1333|Shogun|Q131767:1192:1333|JP[30,129,41.6,142]:1192:1333|
east_asia|kenmu|Kenmu Restoration|1333|1336|Emperor|Q208233:1333:1336|JP[30,129,41.6,142]:1333:1336|
east_asia|muromachi|Ashikaga Shogunate|1336|1573|Shogun|Q131767:1336:1573|JP[30,129,41.6,142]:1336:1573|
east_asia|momoyama|Japan in the Azuchi-Momoyama period|1573|1603|Emperor|Q208233:1573:1603|JP[30,129,41.6,142]:1573:1603|
east_asia|tokugawa|Tokugawa Shogunate|1603|1868|Shogun|Q131767:1603:1868|JP[30,129,41.8,142.2]:1603:1868|
east_asia|meiji|Empire of Japan|1868|1900|Emperor|Q208233:1868:1912|JP:1879:1900 JP[30,129,45.6,146]:1868:1879 TW:1895:1900|
east_asia|ryukyu|Ryukyu Kingdom|1429|1879|King|Q56230659:1429:1879|JP[24,122.9,28.6,131]:1429:1879|
east_asia|ainu|Ainu people|1200|1868|Ruler||JP[41.8,139.3,45.6,146]:1200:1868|lz
east_asia|gojoseon|Gojoseon|-400|-108|King|of:Gojoseon|KP:-400:-108|l
east_asia|goguryeo|Goguryeo|-37|668|King|Q141739813|KP:-37:668 CN[40.5,122.5,43.5,130]:-37:668|l
east_asia|baekje|Baekje|-18|660|King|of:Baekje|KR[34.2,126,37.7,127.6]:-18:475 KR[34.2,126,37,127.6]:475:660|l
east_asia|silla|Silla|-57|668|King|Q7187249 of:Silla Q6814060:-57:668|KR[35,127.6,37.5,129.7]:-57:668|l
east_asia|usilla|Unified Silla|668|935|King|Q6814060:668:935 of:Later Silla|KR:668:935|
east_asia|balhae|Balhae|698|926|King|of:Balhae|KP[39.2,125.5,43,131]:698:926 CN[41,125,46,131.5]:698:926|l
east_asia|goryeo|Goryeo|918|1392|King|per:wang=Gongmin per:monarch=Gwangjong of Goryeo|KR,KP:935:1392 KP[37.7,124.5,39.8,127.5]:918:935|
east_asia|joseon|Joseon|1392|1897|King|Q22304810|KR,KP:1392:1897|
east_asia|korea_e|Korean Empire|1897|1900|Emperor|Q22304810:1897:1907 hd:إمبراطورية كوريا|KR,KP:1897:1900|
east_asia|nanyue|Nanyue|-204|-111|King|of:Nanyue|CN[21,107,25,117]:-204:-111 VN[16,102,23.4,108]:-180:-111|
east_asia|ly_vn|Dai Viet (Ly Dynasty)|1009|1225|Emperor|jur:Lý dynasty of:Lý dynasty|VN[17,102,23.4,108]:1009:1225|
east_asia|tran_vn|Dai Viet (Tran Dynasty)|1225|1400|Emperor|jur:Trần dynasty of:Trần dynasty|VN[17,102,23.4,108]:1225:1400|
east_asia|dinh_vn|Dai Co Viet (Dinh and Early Le)|968|1009|Emperor|of:Đinh dynasty of:Early Lê dynasty|VN[17,102,23.4,108]:968:1009|
east_asia|le_vn|Dai Viet (Le Dynasty)|1428|1789|Emperor|of:Lê dynasty|VN[17,102,23.4,108]:1428:1527 VN[13,107,17,109.5]:1471:1789 VN[17,102,23.4,108]:1592:1789|
east_asia|mac_vn|Dai Viet (Mac Dynasty)|1527|1592|Emperor|of:Mạc dynasty|VN[17,102,23.4,108]:1527:1592|
east_asia|nguyen|Nguyen Dynasty of Vietnam|1802|1900|Emperor|dyn:Nguyễn dynasty of:Nguyễn dynasty dyn:House of Nguyễn|VN:1802:1900|
east_asia|champa|Champa|192|1471|King|of:Champa|VN[11,107,17,109.5]:192:1471|l
east_asia|funan|Funan|68|550|King|of:Funan|KH:68:550 VN[8.5,104.4,11.3,107]:68:550|l
east_asia|chenla|Chenla|550|802|King|Q42298242:550:802|KH:550:802|l
east_asia|khmer|Khmer Empire|802|1431|King|Q42298242:802:1431|KH:802:1431 TH[13.5,101,17.5,105.6]:900:1350 LA[13.9,104,18.5,107.6]:900:1300 TH[13,99.5,16.5,101.5]:1000:1240 VN[8.5,104.4,11.3,107]:802:1431|
east_asia|cambodia|Kingdom of Cambodia|1431|1863|King|Q42298242:1431:1863|KH:1431:1863|
east_asia|indochina|French Indochina|1863|1900|Head of state of France|Q5373953:1863:1870 Q191954:1870:1900|KH:1863:1900 VN[8.5,104.4,11.6,107.6]:1862:1900 VN[17,102,23.4,108]:1887:1900 LA:1893:1900|
east_asia|sukhothai|Sukhothai Kingdom|1238|1438|King|Q27330121:1238:1351|TH[13,98.5,18,101.5]:1238:1351 TH[16,98.5,18,101]:1351:1438|
east_asia|ayutthaya|Ayutthaya Kingdom|1351|1767|King|Q27330121:1351:1767|TH[7,98,17.5,103]:1351:1767|
east_asia|thonburi|Thonburi Kingdom|1767|1782|King|Q27330121:1767:1782|TH:1767:1782|
east_asia|siam|Kingdom of Siam (Rattanakosin)|1782|1900|King|Q27330121:1782:1910|TH:1782:1900 LA:1782:1893|
east_asia|lanna|Lan Na Kingdom|1292|1558|King|Q60297231|TH[17.8,97.3,20.5,101.2]:1292:1558|
east_asia|lanxang|Lan Xang|1353|1707|King|Q1614478|LA:1353:1707|
east_asia|vientiane|Lao kingdoms (Vientiane and Luang Prabang)|1707|1782|King|of:Kingdom of Vientiane|LA:1707:1782|l
east_asia|pagan|Pagan Kingdom|849|1297|King|Q27334179:849:1297|MM[16,94,24,97.5]:1057:1297 MM[20,94,22.5,96.5]:849:1057|
east_asia|ava|Kingdom of Ava|1364|1555|King|of:Ava Kingdom Q27334179:1364:1555|MM[19.5,94,24.5,97]:1364:1555|
east_asia|pegu|Hanthawaddy Kingdom|1287|1539|King|hd:مملكة هنثوادي|MM[15,94,19,98]:1287:1539|
east_asia|toungoo|Toungoo Dynasty|1510|1752|King|Q27334179:1510:1752|MM[15,94,19.5,98]:1539:1752 MM[15,94,24.5,97.5]:1555:1752 TH[17.8,97.3,20.5,101.2]:1558:1774|
east_asia|konbaung|Konbaung Dynasty|1752|1885|King|Q27334179:1752:1885|MM:1784:1824 MM[17.5,94,27,98]:1752:1885|
east_asia|burma_b|British Burma|1824|1900|King or Queen|Q111722535:1824:1900|MM[15,92,18.8,98]:1852:1900 MM:1885:1900|
east_asia|malacca|Malacca Sultanate|1400|1511|Sultan|Q28497392|MY[1.2,100,5,104.3]:1400:1511|
east_asia|johor|Johor Sultanate|1528|1824|Sultan|Q6112610|MY[1.2,101.5,3.5,104.3]:1528:1824 SG:1528:1824|l
east_asia|malaya_b|British Straits Settlements and Malaya|1786|1900|King or Queen|Q111722535:1801:1900|SG:1819:1900 MY[2.1,102,2.5,102.5]:1824:1900 MY[5.2,100.1,5.6,100.5]:1786:1900 MY[1.2,100,6,104.3]:1895:1900|
east_asia|port_mal|Portuguese Malacca|1511|1641|King of Portugal|Q58800860:1511:1580|MY[2.1,102,2.5,102.5]:1511:1641|
east_asia|dutch_mal|Dutch Malacca|1641|1824|Governor-General|Q1432239:1641:1824|MY[2.1,102,2.5,102.5]:1641:1824|
east_asia|srivijaya|Srivijaya|650|1025|King|of:Srivijaya|ID[-6,95,6,107]:650:1025 MY[1.2,100,7,104.3]:700:1025|l
east_asia|majapahit|Majapahit|1293|1527|King|of:Majapahit jur:Majapahit dyn:Rajasa dynasty|ID[-9,105,-5.8,116]:1293:1527|l
east_asia|mataram|Mataram Sultanate|1587|1755|Sultan|Q122237633|ID[-8.5,108,-6.3,113]:1587:1755|
east_asia|yogya|Sultanate of Yogyakarta|1755|1900|Sultan|Q4437068|ID[-8.2,110,-7.6,110.6]:1755:1900|
east_asia|banten|Banten Sultanate|1527|1813|Sultan|Q28471281|ID[-7,105,-5.8,106.6]:1527:1813|
east_asia|aceh|Aceh Sultanate|1514|1900|Sultan|Q28470012|ID[2.5,95,6,98.5]:1514:1900|
east_asia|dei|Dutch East Indies|1619|1900|Governor-General|Q1432239|ID[-6.5,106.6,-5.9,107.2]:1619:1900 ID[-9,105,-5.8,115]:1755:1900 ID[-4,126,-3,129]:1605:1900 ID:1816:1900|
east_asia|brunei|Sultanate of Brunei|1405|1900|Sultan|Q889927|BN:1405:1900 MY[2,109.5,7,119]:1450:1841|
east_asia|phil_es|Spanish Philippines|1565|1898|Governor-General|Q1542521|PH:1571:1898|
east_asia|phil_us|Philippines under United States rule|1898|1900|President of the United States|Q11696:1898:1901|PH:1898:1900|
east_asia|macau|Portuguese Macau|1557|1900|King of Portugal|Q58800860:1557:1580 Q58800860:1640:1900|MO:1557:1900|
east_asia|hongkong|British Hong Kong|1841|1900|King or Queen|Q111722535:1841:1900|HK:1841:1900|
africa|aksum|Kingdom of Aksum|100|940|King|Q18687305|ET[11,36.5,15,41]:100:940 ER:100:940|l
africa|zagwe|Zagwe Dynasty of Ethiopia|1137|1270|King|Q10962705:1132:1270|ET[8,36,15,41]:1137:1270 ER:1137:1270|l
africa|ethiopia|Ethiopian Empire|1270|1900|Emperor|Q10962705:1270:1913|ET[8.5,36,15,41]:1270:1887 ER[14.3,37,16,39.8]:1270:1885 ET:1887:1900|
africa|eritrea_i|Italian Eritrea|1890|1900|King of Italy|Q271148:1890:1900|ER:1890:1900|
africa|adal|Adal Sultanate|1415|1577|Sultan|of:Adal Sultanate|ET[8.5,41,12,48]:1415:1577 DJ:1415:1577 SO[9,42,11.6,49]:1415:1577|l
africa|harar|Emirate of Harar|1647|1887|Emir|Q28452945 of:Emirate of Harar|ET[9,41.8,9.7,42.6]:1647:1887|
africa|ajuran|Ajuran Sultanate|1300|1700|Imam|of:Ajuran Sultanate|SO[0,41,6,49]:1300:1700|l
africa|kilwa|Kilwa Sultanate|957|1513|Sultan|of:Kilwa Sultanate|TZ[-11.5,38,-6.5,40.6]:957:1513|l
africa|zanzibar|Sultanate of Zanzibar|1856|1900|Sultan|Q28471602|TZ[-7,38.8,-4.8,39.9]:1856:1900 KE[-4.7,39,-1.5,41.5]:1856:1895|
africa|oman_af|Omani rule on the Swahili coast|1698|1856|Ruler|Q28452868|TZ[-7,38.8,-4.8,39.9]:1698:1856 KE[-4.7,39,-1.5,41.5]:1698:1856|l
africa|port_ke|Portuguese Mombasa|1593|1698|King of Portugal|Q58800860:1640:1698|KE[-4.3,39.4,-3.9,39.9]:1593:1698|
africa|kenya_b|British East Africa|1895|1900|King or Queen|Q111722535:1895:1900|KE:1895:1900|
africa|gea|German East Africa|1885|1900|Emperor of Germany|Q501503:1885:1900|TZ:1885:1900 RW,BI:1897:1900|
africa|buganda|Kingdom of Buganda|1300|1900|Kabaka|Q938484|UG[-1,31,1.6,33.3]:1300:1900|l
africa|rwanda|Kingdom of Rwanda|1400|1900|King|Q27513155|RW:1400:1900|l
africa|burundi|Kingdom of Burundi|1680|1900|King|of:Kingdom of Burundi|BI:1680:1900|l
africa|ghana_e|Ghana Empire|700|1240|King|of:Ghana Empire|MR[15,-12,18,-5]:700:1240 ML[14,-12,16.5,-6]:700:1240|l
africa|mali|Mali Empire|1235|1600|Mansa|Q1886285|ML:1235:1430 ML[11,-12,14.5,-5]:1430:1600 GN[9.5,-13,12.6,-8]:1235:1600 SN,GM:1235:1450|l
africa|songhai|Songhai Empire|1464|1591|Emperor|of:Songhai Empire jur:Songhai Empire dyn:Askia dynasty|ML[13,-5,18,4.3]:1464:1591 NE[12,0,17.5,8.5]:1490:1591|l
africa|arma|Pashalik of Timbuktu|1591|1833|Pasha|of:Pashalik of Timbuktu|ML[15,-5,17.8,1]:1591:1833|l
africa|bamana|Bamana Empire of Segou|1712|1861|King|Q28452911 of:Bamana Empire|ML[12,-9,15,-4]:1712:1861|l
africa|kanem|Kanem-Bornu Empire|700|1893|Mai|jur:Bornu Empire dyn:Sayfawa dynasty of:Kanem-Bornu Empire|TD[12,13.5,17,20]:700:1380 NG[10.8,11.5,13.8,14.7]:1380:1893|l
africa|hausa|Hausa city-states|1000|1804|King||NG[10.8,3.8,13.8,10]:1000:1804 NE[13,4,14.5,10]:1000:1804|l
africa|sokoto|Sokoto Caliphate|1804|1900|Sultan|Q28064643|NG[7.8,3.8,13.8,11.4]:1804:1900|
africa|oyo|Oyo Empire|1400|1835|Alaafin|Q3510435|NG[7,2.7,9.2,4.9]:1400:1835|l
africa|benin|Kingdom of Benin|1180|1897|Oba|Q887176|NG[5.5,4.9,7.5,6.6]:1180:1897|l
africa|dahomey|Kingdom of Dahomey|1600|1894|King|Q887306|BJ[6.2,1.6,8,2.7]:1600:1894|
africa|asante|Asante Empire|1701|1900|Asantehene|Q452581|GH[5.8,-3.2,8.5,0]:1701:1900|
africa|goldc|British Gold Coast|1821|1900|King or Queen|Q111722535:1821:1900|GH[4.7,-3.2,5.8,1.2]:1821:1900|
africa|lagos|British Lagos|1861|1900|King or Queen|Q111722535:1861:1900|NG[6.3,3,6.8,3.9]:1861:1900|
africa|senegal_f|French Senegal and West Africa|1659|1900|Head of state of France|Q3439798:1659:1792 Q5373953:1804:1814 Q3439814:1814:1848 Q3439798:1824:1830 Q191954:1848:1852 Q5373953:1852:1870 Q191954:1870:1900|SN[14.5,-17.6,14.8,-17.2]:1677:1900 SN[15.8,-16.6,16.2,-16.2]:1659:1900 SN:1890:1900 CI:1893:1900 ML,GN,BF:1896:1900 BJ:1894:1900|
africa|wolof|Jolof Empire and Wolof kingdoms|1350|1890|King|of:Jolof Empire|SN[13.5,-17.6,16.7,-14]:1450:1890|l
africa|sleone|British Sierra Leone|1787|1900|King or Queen|Q111722535:1801:1900|SL[8,-13.4,8.7,-12.8]:1787:1900 SL:1896:1900|
africa|liberia|Republic of Liberia|1847|1900|President|Q19161825|LR:1847:1900|
africa|kongo|Kingdom of Kongo|1390|1857|Manikongo|Q926643|AO[-8,12,-5.9,16.5]:1390:1857 CD[-6,12,-4.5,16]:1390:1700|l
africa|angola_p|Portuguese Angola|1575|1900|King of Portugal|Q58800860:1575:1580 Q58800860:1640:1900|AO[-9.6,12.8,-8.4,14.6]:1575:1900 AO[-13,13,-12,14]:1617:1900 AO:1885:1900|
africa|ndongo|Kingdoms of Ndongo and Matamba|1500|1671|Ruler|of:Kingdom of Ndongo|AO[-10,14.6,-8,17]:1500:1671|l
africa|congofs|Congo Free State|1885|1900|Sovereign|Q13592862:1885:1908|CD:1885:1900|
africa|mapung|Kingdom of Mapungubwe|1075|1220|King||ZA[-23,28.5,-22,30.5]:1075:1220|l
africa|gzimb|Kingdom of Zimbabwe (Great Zimbabwe)|1220|1450|King||ZW[-22.4,29,-18.5,33]:1220:1450|l
africa|mutapa|Kingdom of Mutapa|1430|1760|Mwenemutapa|Q28452973 of:Kingdom of Mutapa|ZW[-19,29,-15.6,33]:1430:1760|l
africa|moz_p|Portuguese Mozambique|1507|1900|King of Portugal|Q58800860:1507:1580 Q58800860:1640:1900|MZ[-15.3,40.5,-14.8,41]:1507:1900 MZ[-18.2,36.7,-17.6,37.2]:1544:1900 MZ:1891:1900|
africa|cape_d|Dutch Cape Colony|1652|1806|Commander|per:commandant=Jan van Riebeeck|ZA[-34.9,17.8,-31,25]:1652:1795 ZA[-34.9,17.8,-31,26]:1803:1806|
africa|cape_b|British Cape Colony|1795|1900|King or Queen|Q110324075:1795:1801 Q111722535:1801:1900|ZA[-34.9,17.8,-31,26]:1795:1803 ZA[-34.9,16.4,-28.5,28]:1806:1900 ZA[-31.2,29,-27,33]:1843:1900|
africa|zulu|Zulu Kingdom|1816|1897|King|of:Zulu Kingdom Q28452895|ZA[-29.4,30,-27,32.9]:1816:1887|
africa|ofs|Orange Free State|1854|1900|President|jur:Orange Free State@Q855602|ZA[-30.7,24.3,-26.8,29.7]:1854:1900|
africa|zar|South African Republic (Transvaal)|1852|1900|President|Q20018034|ZA[-27,25,-22.1,32]:1852:1900|
africa|rhodesia|Southern Rhodesia (British South Africa Company)|1890|1900|King or Queen|Q111722535:1890:1900|ZW:1890:1900|
africa|merina|Kingdom of Madagascar (Merina)|1540|1896|King or Queen|Q65556515|MG[-20,46,-18,48.6]:1540:1817 MG:1817:1896|
africa|madag_f|French Madagascar|1896|1900|Head of state of France|Q191954:1896:1900|MG:1896:1900|
africa|gsw|German South West Africa|1884|1900|Emperor of Germany|Q501503:1884:1900|NA:1884:1900|
africa|swazi|Kingdom of Swaziland|1745|1900|King|Q29570674:1745:1900|SZ:1745:1900|
americas_oceania|olmec|Olmec civilization|-1500|-400|Ruler||MX[17,-96.5,18.9,-93]:-1500:-400|l
americas_oceania|zapotec|Zapotec civilization (Monte Alban)|-500|1521|Ruler|of:Zapotec|MX[16,-97.6,17.6,-95.5]:-500:1521|l
americas_oceania|teotih|Teotihuacan|-100|600|Ruler||MX[18.9,-99.6,20.2,-98.2]:-100:600|l
americas_oceania|toltec|Toltecs of Tula|900|1168|Ruler|of:Toltec Empire|MX[19.2,-100,20.8,-98.5]:900:1168|l
americas_oceania|maya|Maya city-states|-400|1697|Ruler||GT:-400:1524 GT[16.3,-91,17.9,-89]:-400:1697 BZ:-400:1638 MX[17.5,-93,21.7,-86.6]:-400:1546 HN[14.5,-89.4,15.9,-87.8]:-100:900|l
americas_oceania|tikal|Maya kingdom of Tikal|90|900|Ajaw|jur:Tikal@Q120932169|GT[17,-89.9,17.4,-89.4]:90:900|
americas_oceania|palenque|Maya kingdom of Palenque|431|799|Ajaw|jur:Palenque@Q120931640|MX[17.3,-92.2,17.7,-91.8]:431:799|
americas_oceania|aztec|Aztec Empire (Tenochtitlan)|1325|1521|Tlatoani|Q16104362 hd:تينوتشتيتلان|MX[19.2,-99.4,19.7,-98.9]:1325:1428 MX[16.8,-100.5,21,-95.8]:1428:1521|
americas_oceania|tarascan|Tarascan (Purepecha) State|1350|1530|Cazonci|of:Tarascan State|MX[18,-103,20.4,-100.6]:1350:1530|l
americas_oceania|newspain|New Spain|1521|1821|Viceroy|Q42079568:1535:1821|MX[16,-105,22,-94]:1521:1821 MX:1600:1821 GT,SV,HN,NI,CR:1525:1821 US[28,-107,37,-97]:1690:1821 US[32,-124.5,38.5,-116]:1769:1821 US[29,-83,31,-81]:1565:1763|
americas_oceania|mexico|Mexico|1821|1900|President|Q628004|MX:1821:1900 US[25.8,-106,34,-94]:1821:1836 US[32,-124.5,42,-103]:1821:1848|
americas_oceania|cam_fed|Federal Republic of Central America|1823|1839|President|hd:جمهورية أمريكا الوسطى الاتحادية|GT,SV,HN,NI,CR:1823:1839|
americas_oceania|guatemala|Guatemala|1839|1900|President|jur:Guatemala@Q6085537|GT:1839:1900|
americas_oceania|salvador|El Salvador|1839|1900|President|Q878151|SV:1839:1900|
americas_oceania|honduras|Honduras|1838|1900|President|Q13341442:1838:1903|HN:1838:1900|
americas_oceania|nicaragua|Nicaragua|1838|1900|President|jur:Nicaragua@Q852448|NI:1838:1900|
americas_oceania|costarica|Costa Rica|1838|1900|President|Q27977064|CR:1838:1900|
americas_oceania|cuba_es|Spanish Cuba|1511|1898|King of Spain|Q58005590:1511:1700 Q3847454:1700:1898|CU:1511:1898|
americas_oceania|prico_es|Spanish Puerto Rico|1508|1898|King of Spain|Q58005590:1508:1700 Q3847454:1700:1898|PR:1508:1898|
americas_oceania|hisp_es|Spanish Santo Domingo|1496|1821|King of Spain|Q58005590:1496:1700 Q3847454:1700:1821|DO:1496:1795 DO:1809:1821 HT:1496:1659|
americas_oceania|domrep|Dominican Republic|1844|1900|President|Q607982|DO:1844:1861 DO:1865:1900|
americas_oceania|sdomingue|French Saint-Domingue|1659|1804|King of France|Q3439798:1659:1792|HT:1659:1804|
americas_oceania|haiti|Haiti|1804|1900|President|Q3290543 Q30068270|HT:1804:1900 DO:1822:1844|
americas_oceania|jamaica|British Jamaica|1655|1900|King or Queen|Q18810062:1660:1707 Q110324075:1707:1801 Q111722535:1801:1900|JM:1655:1900 BB:1627:1900|
americas_oceania|chavin|Chavin culture|-900|-200|Ruler||PE[-10.5,-79,-7,-76]:-900:-200|lz
americas_oceania|norte|Norte Chico (Caral) civilization|-3000|-1800|Ruler||PE[-11.6,-78.3,-10.2,-77]:-3000:-1800|lz
americas_oceania|nazca|Nazca culture|-100|800|Ruler||PE[-16,-76.5,-13.5,-74]:-100:800|lz
americas_oceania|moche|Moche culture|100|700|Ruler||PE[-9.5,-80.5,-5,-78]:100:700|l
americas_oceania|tiwan|Tiwanaku|400|1000|Ruler||BO[-18,-70,-15,-66]:400:1000 PE[-17.5,-71.5,-14.5,-69]:500:1000|l
americas_oceania|wari|Wari Empire|600|1100|Ruler||PE[-15,-77.5,-10,-73]:600:1100|l
americas_oceania|chimu|Chimu (Chimor)|900|1470|Ruler|of:Chimor|PE[-10.5,-80.6,-4.5,-77.8]:900:1470|l
americas_oceania|muisca|Muisca Confederation|1450|1540|Zipa|Q3575603|CO[4,-75,6.6,-72.7]:1450:1540|l
americas_oceania|cusco_k|Kingdom of Cusco|1200|1438|Sapa Inca|Q165948:1200:1438|PE[-14.2,-73,-12.8,-71]:1200:1438|l
americas_oceania|inca|Inca Empire|1438|1533|Sapa Inca|Q165948:1438:1533|PE:1470:1533 PE[-14.5,-74,-12,-70.5]:1438:1470 EC:1480:1533 BO[-22,-70,-14,-65]:1470:1533 CL[-33.6,-71,-17.5,-68]:1480:1533|
americas_oceania|peru_v|Viceroyalty of Peru|1533|1824|Viceroy|Q42077331|PE:1533:1824 EC:1534:1739 BO:1538:1776 CL:1541:1818 CO:1540:1718 AR[-35.5,-70,-22,-57]:1573:1776 PY:1537:1776|
americas_oceania|ngranada|Viceroyalty of New Granada|1717|1819|Viceroy|Q102149811|CO:1739:1819 EC:1739:1822 VE:1739:1777 PA:1739:1821|
americas_oceania|venez_es|Spanish Venezuela|1527|1811|King of Spain|Q58005590:1527:1700 Q3847454:1700:1811|VE:1527:1739 VE:1777:1811|
americas_oceania|rplata|Viceroyalty of the Rio de la Plata|1776|1810|Viceroy|jur:Viceroyalty of the Río de la Plata@Q9094454|AR[-41,-71,-22,-55]:1776:1810 UY:1776:1811 PY:1776:1811 BO:1776:1809|
americas_oceania|gcolomb|Gran Colombia|1819|1831|President|hd:كولومبيا الكبرى Q853475:1819:1831|CO,VE,PA:1821:1831 EC:1822:1830|
americas_oceania|colombia|Colombia|1831|1900|President|Q853475:1831:1904|CO,PA:1831:1900|
americas_oceania|venezuela|Venezuela|1830|1900|President|Q11942698:1830:1902|VE:1831:1900|
americas_oceania|ecuador|Ecuador|1830|1900|President|Q732562|EC:1830:1900|
americas_oceania|peru|Peru|1821|1900|President|Q5708511|PE:1824:1900 PE[-13,-77.5,-11,-76]:1821:1824|
americas_oceania|bolivia|Bolivia|1825|1900|President|jur:Bolivia@Q373548|BO:1825:1900 CL[-26,-71,-21.5,-68]:1825:1879|
americas_oceania|chile|Chile|1818|1900|President|Q466956|CL:1818:1900|
americas_oceania|argentina|Argentina|1810|1900|President|Q12969145:1826:1900|AR:1810:1900|
americas_oceania|uruguay|Uruguay|1828|1900|President|Q4524807|UY:1828:1900|
americas_oceania|paraguay|Paraguay|1811|1900|President|Q34071|PY:1811:1900|
americas_oceania|brazil_c|Colonial Brazil (Portugal)|1500|1822|King of Portugal|Q58800860:1500:1580 Q58800860:1640:1822|BR[-28,-50,0,-34]:1530:1822 BR:1750:1822|
americas_oceania|brazil_e|Empire of Brazil|1822|1889|Emperor|Q106547235 hd:إمبراطورية البرازيل|BR:1822:1889|
americas_oceania|brazil_r|Republic of Brazil|1889|1900|President|Q5176750|BR:1889:1900|
americas_oceania|cahokia|Mississippian culture (Cahokia)|1050|1350|Ruler||US[33,-92.5,39.5,-84]:1050:1350|lz
americas_oceania|pueblo|Ancestral Pueblo people|750|1300|Ruler||US[34,-112,38.5,-106]:750:1300|lz
americas_oceania|natives_us|Indigenous peoples of North America|-1000|1607|Ruler||US:-1000:1607 CA:-1000:1608|lz
americas_oceania|colonies|British American colonies|1607|1776|King or Queen|Q18810062:1607:1707 Q110324075:1707:1776|US[36.5,-78,39,-75]:1607:1776 US[41,-73.8,45,-69]:1620:1776 US[31,-85,37,-75.5]:1670:1776 US[38.5,-80,42.5,-73.6]:1664:1776|
americas_oceania|nnether|New Netherland|1624|1664|Director|Q112806795|US[40.4,-75,43,-73.5]:1624:1664|
americas_oceania|nfrance|New France|1608|1763|King of France|Q18384454:1608:1610 Q3439798:1610:1763|CA[45,-80,49,-64]:1608:1763 US[29,-94,31,-88.8]:1699:1763|
americas_oceania|louis_es|Spanish Louisiana|1763|1803|King of Spain|Q3847454:1763:1803|US[29,-94,40,-89.4]:1763:1803|
americas_oceania|usa|United States|1776|1900|President|Q11696|US[31,-90,47,-66.9]:1776:1900 US[29,-98,49,-89]:1803:1900 US[25.8,-106,36.5,-93.5]:1845:1900 US[24,-88,31,-80]:1821:1900 US[32,-125,49,-103]:1848:1900 US[51,-180,72,-130]:1867:1900 US[18,-161,23,-154]:1898:1900 PR:1898:1900|
americas_oceania|texas|Republic of Texas|1836|1845|President|jur:Republic of Texas@Q16157683|US[25.8,-106,34,-93.5]:1836:1845|
americas_oceania|csa|Confederate States|1861|1865|President|hd:الولايات الكونفدرالية الأمريكية|US[29,-106,36.5,-75.5]:1861:1865|
americas_oceania|canada_b|British North America|1763|1867|King or Queen|Q110324075:1763:1801 Q111722535:1801:1867|CA:1763:1867|
americas_oceania|canada|Dominion of Canada|1867|1900|Governor General|Q390776:1867:1904|CA:1867:1900|
americas_oceania|alaska_r|Russian America|1799|1867|Emperor of Russia|Q2618625:1799:1867|US[51,-180,72,-130]:1799:1867|
americas_oceania|hawaii|Hawaiian Kingdom|1795|1893|King or Queen|per:king=Kamehameha II;Kalākaua|US[18,-161,23,-154]:1795:1893|
americas_oceania|aborig|Aboriginal peoples of Australia|-10000|1788|Ruler||AU:-10000:1788|lz
americas_oceania|nsw|British Australia|1788|1900|King or Queen|Q110324075:1788:1801 Q111722535:1801:1900|AU:1829:1900 AU[-44,140,-10,154]:1788:1829|
americas_oceania|maori|Maori people|1300|1840|Ruler||NZ:1300:1840|lz
americas_oceania|nz|British New Zealand|1840|1900|Governor|Q455690|NZ:1840:1900|
americas_oceania|tonga|Tonga|1845|1900|King|Q42298576|TO:1845:1900|
americas_oceania|fiji|British Fiji|1874|1900|King or Queen|Q111722535:1874:1900|FJ:1874:1900|
americas_oceania|polyf|French Polynesia|1880|1900|Head of state of France|Q191954:1880:1900|PF:1880:1900|
east_europe|d_warsaw|Duchy of Warsaw|1807|1815|Duke||PL[50.2,15.8,53.9,23.7]:1807:1815|
east_europe|hetman|Cossack Hetmanate|1649|1764|Hetman||UA[48.5,29.5,52.4,35]:1649:1764|l
east_europe|karabakh|Karabakh Khanate|1748|1822|Khan||AZ[38.9,45.8,40.6,48]:1748:1822|l
west_europe|it_nap|Kingdom of Italy (Napoleonic)|1805|1814|King||IT[43,8.6,46.8,13.6]:1805:1814|
west_europe|rhine|Confederation of the Rhine|1806|1813|Ruler||DE:1806:1813|l
west_europe|holland|Kingdom of Holland|1806|1810|King||NL:1806:1810|
west_europe|batav|Batavian Republic|1795|1806|Ruler||NL:1795:1806|
west_europe|northger|North German Confederation|1866|1871|Ruler||DE[50,6,55,14.8]:1866:1871|l
west_europe|helvet|Helvetic Republic|1798|1803|Ruler||CH:1798:1803|
west_europe|midfr|Middle Francia|843|855|Ruler||IT[42.6,7,46.6,13]:843:855 BE[49.5,4,51.5,6.4]:843:855 NL:843:855 LU:843:855 FR[43,4.8,49.6,7.8]:843:855|
west_europe|lothar|Lotharingia|855|959|Ruler||BE[49.5,4,51.5,6.4]:855:959 NL:855:959 LU:855:959 FR[47.8,5,49.6,7]:855:925|l
'''
