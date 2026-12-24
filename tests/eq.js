const H=require('./h'),fs=require('fs'),C=require('crypto');const o=H.mk(16,16);const v=new TM.View(o.r,{level:1});TM.texJobs.length=0;
const h=x=>C.createHash('md5').update(x).digest('hex').slice(0,8);
for(const a of process.argv.slice(2)){const [id,y]=a.split(':');const f=H.S+'/lm/'+id+'.js';let spec;if(fs.existsSync(H.S+'/cities/'+id+'.json')){if(fs.existsSync(f))require('vm').runInThisContext(fs.readFileSync(f,'utf8'),{filename:f});spec=TM.cityAt(H.city(id),+y)}else{if(!TM.earth){TM.loadCities(fs.readFileSync(H.S+'/data/cities.csv','utf8'));TM.earth=JSON.parse(fs.readFileSync(H.S+'/data/world.json'))}const p=TM.search(id)[0];spec=TM.imagine(p,+y)}
const W=new TM.World(spec,v.env);W.layout();const T=Date.now();let ok=0,s=0;for(let i=0;i<4000;i++){const x=(i*37.7%1-.5)*W.half*2,z=(i*91.3%1-.5)*W.half*2;s+=Math.max(-50,W.softD(x,z))+Math.max(-50,W.hardD(x,z))}
console.log(a,'ras',h(W.ras),'H',h(Buffer.from(W.H.buffer)),'items',W.items.length,h(JSON.stringify(W.items)),'solids',W.solids.length,'wd',s.toFixed(3))}
process.exit()
