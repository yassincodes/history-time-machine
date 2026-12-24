// headless harness: real three.js + engine code on a software GL (no browser)
const fs=require('fs'),path=require('path'),vm=require('vm');const C=require('@napi-rs/canvas');const createGL=require('gl');
const S=path.join(__dirname,process.env.SITE||'../site');
global.window=global;global.self=global;
const probe=C.createCanvas(2,2);global.HTMLCanvasElement=probe.constructor;
try{Object.defineProperty(probe.constructor.prototype,'data',{value:undefined,configurable:true})}catch(e){};{const gc=C.createCanvas;for(const k of ['data']){const d=Object.getOwnPropertyDescriptor(probe,k);if(d)console.log('own',k)}}
global.document={createElement:n=>{if(n!=='canvas')throw Error(n);return C.createCanvas(2,2)},createElementNS:(a,n)=>document.createElement(n)};
const w0=console.warn;console.warn=(...a)=>{if(!/deprecated|WebGL 1|WebGL1/.test(String(a[0])))w0(...a)};
global.load=f=>vm.runInThisContext(fs.readFileSync(path.join(S,f),'utf8'),{filename:f});
vm.runInThisContext('(function(){var module=undefined,exports=undefined,define=undefined;'+fs.readFileSync(path.join(S,'three.min.js'),'utf8')+'}).call(globalThis)');
for(const f of ['core.js',...(fs.existsSync(S+'/look.js')?['house.js','world.js','models.js','kits.js']:['house.js','world.js','models.js','kits.js']),...(fs.existsSync(S+'/places.js')?['places.js']:[]),...(fs.existsSync(S+'/city.js')?['city.js']:[]),...['look.js','life.js'].filter(f=>fs.existsSync(S+'/'+f)),...(fs.existsSync(S+'/view.js')?['view.js']:[]),])load(f);
const mk=(w,h)=>{const gl=createGL(w,h,{preserveDrawingBuffer:true,antialias:false});const cv={width:w,height:h,style:{},addEventListener(){},removeEventListener(){},getContext:()=>gl};const r=new THREE.WebGLRenderer({canvas:cv,context:gl});r.setSize(w,h,false);return{gl,r,w,h}};
const shot=(o,file)=>{const{gl,w,h}=o,p=new Uint8Array(w*h*4);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,p);const c=C.createCanvas(w,h),g=c.getContext('2d'),d=g.createImageData(w,h);for(let y=0;y<h;y++)d.data.set(p.subarray((h-1-y)*w*4,(h-y)*w*4),y*w*4);for(let i=3;i<d.data.length;i+=4)d.data[i]=255;g.putImageData(d,0,0);fs.writeFileSync(file,c.toBuffer('image/jpeg',88));};
const city=id=>JSON.parse(fs.readFileSync(S+'/cities/'+id+'.json'));
module.exports={mk,shot,city,S,C};
