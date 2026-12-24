const H=require('./h');const id=process.argv[2]||'carthage';const o=H.mk(1100,640);const v=new TM.View(o.r,{});v.size(1100,640);
const T=Date.now();v.begin(H.city(id));let s=0;for(;;){const t=Date.now();const d=v.step();console.log('stage',s++,Date.now()-t,'ms');if(d)break}
const W=v.world;console.log('items',W.items.length,'houses',W.items.filter(i=>i.t==='house').length,'solids',W.solids.length,'chunks',W.chunks.size,'start',W.start);
const views=JSON.parse(process.argv[3]||'null')||[['a',W.start.x,W.start.z,W.start.yaw,0]];
for(const [n,x,z,yaw,pitch,up] of views){v.put(x,z,yaw);v.pitch=pitch||0;v.world.stream(v.P.x,v.P.z,true);if(up){v.P.y+=up;v.eye=v.P.y}v.sx=1e9;v.frame(.016);v.frame(.016);const i=o.r.info.render;console.log(n,v.P.x.toFixed(1),v.P.y.toFixed(1),v.P.z.toFixed(1),'calls',i.calls,'tris',i.triangles);H.shot(o,'out/'+id+'_'+n+'.jpg')}
