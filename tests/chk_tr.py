import json,sys,re
for f in sys.argv[1:]:
    a=json.load(open('/root/w/tr/'+f));b=json.load(open('/root/w/tr/en/'+f));bad=[i for i,x in enumerate(b) if not isinstance(x,str) or not x.strip() or re.search('[\u0600-\u06ff\u2014\u2013]',x)]
    num=lambda s:sorted(re.findall(r'\d+',s.replace(',','')))
    nd=[i for i,(x,y) in enumerate(zip(a,b)) if num(x)!=num(y)]
    print(f,len(a),len(b),'OK' if len(a)==len(b) and not bad else 'PROBLEM',bad[:10],'numbers differ (check):',nd[:25])
