import re
s=open('table.py').read()
def off(i,new):
    global s
    n=0
    L=s.split('\n')
    for k,l in enumerate(L):
        f=l.split('|')
        if len(f)>7 and f[1]==i: f[6]=new;L[k]='|'.join(f);n=1
    assert n,i
    s='\n'.join(L)
def title(i,t):
    global s
    L=s.split('\n')
    for k,l in enumerate(L):
        f=l.split('|')
        if len(f)>7 and f[1]==i: f[5]=t;L[k]='|'.join(f)
    s='\n'.join(L)
def add(l):
    global s
    s=s.rstrip().rstrip("'").rstrip('\n')+'\n'+l+"\n'''\n"
off('numidia','Q2738140');off('mauretania','');off('makuria','Q14957157');off('persia_ee','')
off('egypt_ma','per:wali=Abbas I of Egypt Q127878')
off('zirid',"Q51680298:972:1108 Q14698333:1108:1148")
off('urartu','Q14488671');off('lydia','Q27926942');off('pergamon','per:ruler=Philetaerus per:king=Attalus I');off('hittite','per:monarch=Muwatalli II')
off('croatia','Q84020495:925:1102');off('bosnia','Q140235974');off('ostrogoth','Q22953196:493:553');off('lombard','Q22997793')
off('twosic','Q58006517');off('tuscany',"per:list of rulers of Tuscany=Cosimo I de' Medici, Grand Duke of Tuscany per:Grand Duchy of Tuscany=Cosimo I de' Medici, Grand Duke of Tuscany")
off('savoy','Q111730452 Q3715903 Q21329101');off('burgundy_nl','Q16145107');off('brittany','');off('saxony','Q110471264:1356:1806 Q111594854')
off('bavaria','Q23011565:1180:1623 Q4389210:1806:1871');off('brandenburg','Q3240735:1701:1871 Q27956904');off('sicily_no','Q3930923:1072:1282')
off('dutch',"per:stadtholder=William the Silent per:stadtholder of Holland=Maurice of Nassau per:stadtholder=William II, Prince of Orange;William III of England")
off('malta','');off('hoysala','Q27863558');off('chalukya','Q15962467');off('pallava','Q116161761');off('bengal_s','Q28051747');off('awadh','Q2614237');off('hyderabad','Q613006')
off('sikh','per:Maharaja=Ranjit Singh');off('kotte','Q47494268');off('goryeo','per:wang=Gongmin per:monarch=Gwangjong of Goryeo');off('ryukyu','Q56230659:1429:1879')
off('tibet_g','Q37349');off('xiongnu','Q1062502');off('turk_mn','per:khagan=Bilge Qaghan');off('banten','Q28471281');off('brunei','Q889927');off('rwanda','Q27513155')
off('zar','Q20018034');off('costarica','Q27977064');off('haiti','Q3290543 Q30068270');off('muisca','Q3575603');off('nnether','Q112806795');off('hawaii','per:king=Kamehameha II;Kalākaua')
off('ceylon_b','Q111722535:1801:1900');off('serbia_med','per:monarch=Stefan Dušan dyn:Nemanjić dynasty@Q12097')
off('spain','Q58005590:1516:1700 Q3847454:1700:1900');off('mapung','')
off('rashtrak','');off('mysore','Q16931937:1600:1900')
for i,a,b in(('cuba_es',1511,1898),('prico_es',1508,1898),('hisp_es',1496,1821),('venez_es',1527,1811)): off(i,f'Q58005590:{a}:1700 Q3847454:1700:{b}')
off('cape_d','per:commandant=Jan van Riebeeck');title('cape_d','Commander')
title('zirid','Emir');title('egypt_ma','Wali or Khedive')
off('sdomingue','Q3439798:1659:1792');off('mexico','Q628004')
off('twosic','Q58006517')
open('table.py','w').write(s)
