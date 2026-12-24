// look at a city file: node city.js <id> <year> <outdir> '[["name",x,z,yaw,pitch,up],...]'   (up = metres above the eye; leave views out for the start view)
const H=require('./h'),fs=require('fs');const [id,y,out,vs]=process.argv.slice(2);const f=H.S+'/lm/'+id+'.js';if(fs.existsSync(f))require('vm').runInThisContext(fs.readFileSync(f,'utf8'),{filename:f});
const doc=H.city(id),spec=TM.cityAt(doc,+y);const o=H.mk(1000,600);const v=new TM.View(o.r,{});v.size(1000,600);const T=Date.now();v.begin(spec);while(!v.step());const W=v.world;fs.mkdirSync(out,{recursive:true});
console.log(id,y,'kit',spec.kit,'built in',Date.now()-T,'ms | houses',W.items.filter(i=>i.t==='house').length,'| solids',W.solids.length);
for(const m of W.marks){const b=new TM.Builder(null);b.at(0,0,0,0,b=>TM.models[m.model].build(b,m,W));let t=0;for(const k in b.g)t+=b.g[k].i.length/3;console.log('  ',(m.name||m.model).padEnd(28),m.state||'','tris',t|0,'mats',Object.keys(b.g).length,t>20000?'<-- OVER BUDGET':'')}
const views=vs?JSON.parse(vs):[['start',W.start.x,W.start.z,W.start.yaw,0,0]];
for(const [n,x,z,yaw,pitch,up] of views){v.put(x,z,yaw);v.pitch=pitch||0;W.stream(v.P.x,v.P.z,true);if(up){v.P.x=x;v.P.z=z;v.P.y+=up;v.eye=v.P.y}v.sx=1e9;v.frame(.016);v.frame(.016);H.shot(o,out+'/'+n+'.jpg');console.log('view',n,'stands at',v.P.x.toFixed(0),v.P.y.toFixed(1),v.P.z.toFixed(0))}process.exit()
