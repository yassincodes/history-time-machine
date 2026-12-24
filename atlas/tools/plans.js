// ground plans of every landmark model, measured in the page itself
const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('http://localhost:8000');await p.waitForTimeout(2500);
const ids=fs.readdirSync('./site/cities').map(f=>f.slice(0,-5));
const o=await p.evaluate(async ids=>{const O={};for(const id of ids){const d=await(await fetch(`cities/${id}.json`)).json();await new Promise(r=>{const s=document.createElement('script');s.src=`lm/${id}.js`;s.onload=s.onerror=r;document.head.append(s)});O[id]={};d.landmarks.forEach((m,n)=>{const M=TM.models[m.model];let f=m.foot;try{f=f||M&&M.foot&&M.foot({rot:0,state:'whole',year:m.from||0,...m})}catch(e){}if(f)O[id][n]=f.map(v=>Math.round(v*10)/10)})}return O},ids);
fs.writeFileSync('./atlas/tools/plans.json',JSON.stringify(o));console.log(Object.entries(o).map(([k,v])=>k+Object.keys(v).length).join(' '));await b.close()})()
