import sys,re,weasyprint,base64,subprocess,os
W,H=int(sys.argv[1]),int(sys.argv[2]);F='/root/w/t/node_modules/@fontsource/'
ff=''.join("@font-face{font-family:%s;font-weight:%d;src:url(file://%s)}"%(n,w,F+p) for n,w,p in [('PassionX',400,'passion-one/files/passion-one-latin-400-normal.woff2'),('PassionX',700,'passion-one/files/passion-one-latin-700-normal.woff2'),*[('FigX',w,'figtree/files/figtree-latin-%d-normal.woff2'%w) for w in(400,500,600)]])
def media(css,W,H):
    out='';i=0
    while i<len(css):
        j=css.find('@media',i)
        if j<0: out+=css[i:];break
        out+=css[i:j];k=css.index('{',j);q=css[j+6:k];d=1;e=k+1
        while d: d+= {'{':1,'}':-1}.get(css[e],0);e+=1
        ok=all(eval({'min-width':'W>=','max-width':'W<=','max-height':'H<=','min-height':'H>='}[a]+b) for a,b in re.findall(r'\((m\w+-\w+):(\d+)px\)',q)) and 'prefers' not in q
        if ok: out+=css[k+1:e-1]
        i=e
    return out
def fixcss(s):

    s=s.replace('"Passion One"','PassionX').replace('Figtree,','FigX,')
    s=media(s,W,H);s=re.sub(r'env\([^()]*\)','0px',s)
    for n,v in dict(reversed(re.findall(r'(--[\w-]+):([^;}]+)',s))).items(): s=s.replace('var(%s)'%n,v)
    s=s.replace('"Passion One"','PassionX').replace('Figtree,','FigX,')
    s=s.replace('150vmax',str(int(1.5*max(W,H)))+'px').replace('clamp(72px,23vw,170px)',str(int(min(170,max(72,W*.23))))+'px').replace('min(320px,82vw)',str(min(320,int(W*.82)))+'px').replace('min(300px,40vh)','300px').replace('min(380px,46vh)',str(min(380,int(H*.46)))+'px').replace('max(16px,calc(50% - 560px))',str(max(16,W//2-560))+'px').replace('calc(100vw - 120px)',str(W-120)+'px')
    s=re.sub(r'max\(16px,0px\)','16px',s)
    s=re.sub(r'calc\(([\d.]+)px \+ 0px\)',r'\1px',s)
    def inset(m):
        p=m.group(1).split();n=len(p);p=p*4 if n==1 else [p[0],p[1],p[0],p[1]] if n==2 else [p[0],p[1],p[2],p[1]] if n==3 else p;return 'top:%s;right:%s;bottom:%s;left:%s'%tuple(p)
    s=re.sub(r'(?<![\w-])inset:([^;}]+)',inset,s);s=re.sub(r'#trips\{display:flex;flex:none;gap:8px;overflow-x:auto','#trips{display:block;height:44px;overflow:hidden',s) if W<860 else s;s=s.replace('#machine{position:fixed;inset:0;display:flex;','#machine{position:fixed;inset:0;display:block;') if 0 else s;s=s.replace('position:fixed','position:absolute').replace('background:var(--night);display:grid;place-items:center','background:#04302f;display:flex;align-items:center;justify-content:center').replace('background:#04302f;display:grid;place-items:center','background:#04302f;display:flex;align-items:center;justify-content:center')
    return s
for f in sys.argv[3:]:
    h=open(f).read();V=lambda t:(re.search(r'value="([^"]*)"',t) or [0,''])[1];h=re.sub(r'<input id="year"[^>]*>',lambda m:'<div id="year">%s</div>'%V(m.group(0)),h);h=re.sub(r'<input id="place"[^>]*>',lambda m:'<div id="place" style="line-height:52px">%s</div>'%(V(m.group(0)) or 'Search a city'),h);h=re.sub(r'<style>(.*?)</style>',lambda m:'<style>'+ff+'@page{size:%dpx %dpx;margin:0}html,body{width:%dpx;height:%dpx}'%(W,H,W,H)+fixcss(m.group(1))+'.seg{width:104px;height:52px}#when{width:%dpx}#go{width:%dpx!important;flex:none!important}#mtools svg{fill:none;stroke:#fff}[hidden]{display:none}</style>'%((236,W-32-246) if 380<=W<600 else (216,W-24-224) if 340<=W<380 else (204,W-24-212) if W<600 else (264,170) if W>=860 else (230,130)),h,flags=re.S)
    p=f.replace('.html','.pdf');weasyprint.HTML(string=h,base_url='.').write_pdf(p);subprocess.run(['pdftoppm','-r','96','-f','1','-l','1','-png','-singlefile',p,f.replace('.html','')])
