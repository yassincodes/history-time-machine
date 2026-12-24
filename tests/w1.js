// walks: no rendering needed beyond building. Random walkers must keep moving, never leave the ground, and any stop must be escapable.
const H=require('./h'),fs=require('fs');TM.loadCities(fs.readFileSync(H.S+'/data/cities.csv','utf8'));TM.earth=JSON.parse(fs.readFileSync(H.S+'/data/world.json'));
const o=H.mk(64,64);const v=new TM.View(o.r,{});v.size(64,64);
const jobs=process.argv[2]==='docs'?process.argv.slice(3).map(id=>[id,0,H.city(id)]):JSON.parse(process.argv[2]).map(([q,y])=>{const p=TM.search(q)[0];return[q+' '+y,p,TM.imagine(p,y)]});
for(const [n,p,s] of jobs){v.begin(s);while(!v.step());const W=v.world,r=TM.rng(7);let stuck=0,under=0,jumps=0,far=0,trap=0,N=0,wet=0,inside=0;
 for(let w=0;w<30;w++){const a=w?r()*6.28:0,f=W.findFree(w?(r()-.5)*W.half*1.7:W.start.x,w?(r()-.5)*W.half*1.7:W.start.z),P={...f};let yaw=r()*6.28,still=0;const x0=P.x,z0=P.z;let mx=0;
  for(let i=0;i<1500;i++){N++;const px=P.x,pz=P.z,py=P.y;W.move(P,Math.sin(yaw)*.12,Math.cos(yaw)*.12);const d=Math.hypot(P.x-px,P.z-pz);if(d<.02){still++;yaw+=1.3+r()*2}else still=0;if(still>25){stuck++;still=0;let ok=0;for(let k=0;k<16;k++){const q={...P};for(let j=0;j<20;j++)W.move(q,Math.sin(k*.39)*.12,Math.cos(k*.39)*.12);if(Math.hypot(q.x-P.x,q.z-P.z)>1)ok=1}if(!ok){trap++;break}}
   if(P.y<W.height(P.x,P.z)-.02&&!(W.hard.length&&W.hardD(P.x,P.z)>-1))under++;if(Math.abs(P.y-py)>.7)jumps++;if(P.y<-.3)wet++;if(i%25===0)for(const k of W.near(P.x,P.z)||[]){const q=W.solids[k];if(q.r||q.slope)continue;const dx=P.x-q.x,dz=P.z-q.z,lx=dx*q.c-dz*q.s,lz=dx*q.s+dz*q.c;if(Math.abs(lx)<q.hx-.05&&Math.abs(lz)<q.hz-.05&&q.y1>P.y+.7&&q.y0<P.y+1.5)inside++}if(!isFinite(P.x+P.y+P.z)){trap+=100;break}mx=Math.max(mx,Math.hypot(P.x-x0,P.z-z0))}
  if(mx<6)far++}
 console.log((inside||trap||under||jumps||wet||far?'!! ':'ok ')+n,'steps',N,'trapped',trap,'under',under,'jumps',jumps,'inside walls',inside,'below water',wet,'walkers that got <6m',far)}
