// node render.js <файл.html> <кадры-папка> stills t1,t2.. | all
const{chromium}=require('playwright');const path=require('path'),fs=require('fs');
const[,,html,out,mode,list]=process.argv;
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();
const open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);return p};
if(mode==='stills'){const p=await open();for(const t of list.split(',')){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${out}/t${t}.png`})}}
else{const d=await (await open()).evaluate(()=>window.DUR);const N=Math.round(d*30);let i=0;
await Promise.all([0,1,2,3].map(async()=>{const p=await open();while(i<N){const k=i++;await p.evaluate(t=>seek(t),k/30);await p.screenshot({path:`${out}/f${String(k).padStart(4,'0')}.jpg`,quality:95})}}));}
await b.close()})();
