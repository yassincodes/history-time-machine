# merge_talk.py out.json id part1.json part2.json ... : joins parts, renaming source keys and sharing equal addresses
import json,sys
out,cid,*P=sys.argv[1:];S={};by={};R={'id':cid,'src':S,'facts':[],'news':[],'names':[],'people':[]};ids=set();seen=set()
for p in P:
    d=json.load(open(p));m={}
    for k,(t,u) in d['src'].items():
        if u not in by:by[u]='s%d'%(len(by)+1);S[by[u]]=[t,u]
        m[k]=by[u]
    for g in('facts','news','names','people'):
        for o in d.get(g,[]):
            o=dict(o);s=o['s'];o['s']=[m[x] for x in s] if isinstance(s,list) else m[s]
            if isinstance(o['s'],list) and len(o['s'])==1:o['s']=o['s'][0]
            if o.get('text') and o['text'] in seen:continue
            seen.add(o.get('text'))
            if g=='people':
                i=o['id'];n=2
                while o['id'] in ids:o['id']=f'{i}-{n}';n+=1
                ids.add(o['id'])
            R[g].append(o)
for g in('facts','people','names'):R[g].sort(key=lambda o:o['from'])
R['news'].sort(key=lambda o:o['year'])
def dump(R):
    f=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':'))
    return '{"id":%s,"src":{\n%s},\n'%(f(cid),',\n'.join(f(k)+':'+f(v) for k,v in S.items()))+',\n'.join('"%s":[\n%s]'%(g,',\n'.join(map(f,R[g]))) for g in('facts','news','names','people'))+'}\n'
open(out,'w').write(dump(R));print(out,{g:len(R[g]) for g in('facts','news','names','people')},len(S),'sources')
