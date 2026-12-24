// windows and doors with no wall behind them: node float.js <id> <years>
const H=require('./h'),fs=require('fs');const [id,ys]=process.argv.slice(2);const f=H.S+'/lm/'+id+'.js';if(fs.existsSync(f))require('vm').runInThisContext(fs.readFileSync(f,'utf8'),{filename:f});
const doc=H.city(id);const o=H.mk(64,64);const seen={};
for(const y of ys.split(',')){const v=new TM.View(o.r,{});v.size(64,64);v.begin(TM.cityAt(doc,+y));while(!v.step());const W=v.world;
for(const m of W.marks){const key=m.model+'|'+(m.state||'')+'|'+(m.name||'');if(seen[key])continue;const b=new TM.Builder(null);let bad=0,n=0,ex=[];const V=[];const orig=b.quad;b.quad=function(mat,p0,p1,p2,p3){if(mat==='decal'){const t=this.t,g=p=>[t.x+p[0]*t.c+p[2]*t.s,t.y+p[1],t.z-p[0]*t.s+p[2]*t.c];V.push([p0,p1,p2,p3].map(g))}return orig.apply(this,arguments)};
try{b.at(0,0,0,0,b=>TM.models[m.model].build(b,m,W))}catch(e){continue}
const T=[];for(const k in b.g){if(k==='decal')continue;const G=b.g[k],p=G.p||G.pos,I=G.i;for(let i=0;i<I.length;i+=3)T.push([0,1,2].map(j=>{const q=I[i+j]*3;return[p[q],p[q+1],p[q+2]]}))}
const sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],cr=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dt=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2];
if(V.length>400)V.length=400;
for(const q of V){n++;const c=[0,1,2].map(i=>(q[0][i]+q[1][i]+q[2][i]+q[3][i])/4);let N=cr(sub(q[1],q[0]),sub(q[3],q[0]));const l=Math.hypot(...N)||1;N=N.map(a=>a/l);const O=c.map((a,i)=>a+N[i]*.3),D=N.map(a=>-a);let hit=false;
for(const t of T){const e1=sub(t[1],t[0]),e2=sub(t[2],t[0]),h=cr(D,e2),a=dt(e1,h);if(Math.abs(a)<1e-7)continue;const s=sub(O,t[0]),u=dt(s,h)/a;if(u<-.001||u>1.001)continue;const qq=cr(s,e1),w=dt(D,qq)/a;if(w<-.001||u+w>1.001)continue;const d=dt(e2,qq)/a;if(d>0&&d<1.6){hit=true;break}}
if(!hit){bad++;if(ex.length<3)ex.push(c.map(a=>+a.toFixed(1)).join(','))}}
seen[key]=1;if(bad)console.log(id,y,m.model,m.state||'',(m.name||''),'bare',bad,'of',n,ex.join(' ; '))}}
console.log(id,'done');process.exit()
