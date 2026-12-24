const H=require('./h'),fs=require('fs');TM.loadCities(fs.readFileSync(H.S+'/data/cities.csv','utf8'));TM.earth=JSON.parse(fs.readFileSync(H.S+'/data/world.json'));
const o=H.mk(960,560);const v=new TM.View(o.r,{});v.size(960,560);
const L=[['carthage'],['tenochtitlan'],['بغداد',800],['روما',120],['باريس',1300],['كيوتو',1600],['تمبكتو',1450],['البندقية',1500],['تونس',1700],['لندن',1850],['القاهرة',-1300],['نيروبي',-3000]];
L.forEach(([q,y],i)=>{const s=y?TM.imagine(TM.search(q)[0],y):H.city(q);v.begin(s);while(!v.step());v.frame(.016);const t=Date.now();for(let k=0;k<4;k++)v.frame(.016);o.gl.finish();console.log(i,q,y,'ms/frame',(Date.now()-t)/4,'calls',o.r.info.render.calls,'tris',o.r.info.render.triangles);H.shot(o,'v1/'+i+'.jpg')});process.exit()
