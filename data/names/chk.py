import csv,glob,os
bad=0;tot=0;pl=set()
for f in sorted(glob.glob('/root/w/next/names/*.tsv')):
    last={};n=0
    for i,l in enumerate(open(f,encoding='utf8'),1):
        c=l.rstrip('\n').split('\t');n+=1
        e=[]
        if len(c)!=15: e.append('fields')
        else:
            k=(c[0],c[3]);a=int(c[8]) if c[8] else None;b=int(c[9]) if c[9] else 1900
            if a is None: e.append('from')
            else:
                if a==0 or b==0: e.append('year 0')
                if b<=a: e.append('order')
                if k in last and a<last[k]: e.append('overlap')
                last[k]=b
            if not c[11] and not c[10]: e.append('no name')
            if not c[14]: e.append('no source')
            if not(-90<=float(c[1])<=90 and -180<=float(c[2])<=180): e.append('xy')
            if len(c[3])!=2: e.append('cc '+c[3])
        if e: bad+=1; print(os.path.basename(f),i,c[0],e) if bad<25 else 0
    print(os.path.basename(f),n,len(last));tot+=n;pl|=set(last)
print('rows',tot,'places',len(pl),'bad',bad)
