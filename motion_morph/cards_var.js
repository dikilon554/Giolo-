// варианты цвета карты доступа и плашек: node cards_var.js <папка>
const {chromium}=require('playwright');const e=(c,w=3)=>`inset 0 0 0 ${w}px ${c}`;
const br=(a,b)=>`repeating-linear-gradient(92deg,rgba(255,255,255,.05) 0 2px,rgba(0,0,0,.05) 2px 5px),${a}`;
const V=[['1','radial-gradient(120% 140% at 15% 0%,#2a2a2a 0,#0b0b0b 45%,#000 100%)','#fff','#ecc66e','rgba(227,193,110,.95)','#c9b98f','#ecc66e'],
['2','linear-gradient(135deg,#8c1f38,#4a0d1c 55%,#6d162b)','#fff','#f3d68c','rgba(240,205,125,.85)','#e6b9c2','#f3d68c'],
['3','linear-gradient(135deg,#27408f,#0d1a47 55%,#1c3074)','#fff','#f3d68c','rgba(240,205,125,.8)','#b4c1ea','#f3d68c'],
['4',br('linear-gradient(120deg,#f6f7f8,#b9bec4 38%,#eef0f2 58%,#a3a9b0)'),'#14181b','#14181b','rgba(255,255,255,.9)','#4a5258','#14181b'],
['5',br('linear-gradient(120deg,#f9e6ae,#cf9d3b 40%,#f5dc97 60%,#b17d25)'),'#2a1a02','#2a1a02','rgba(255,243,205,.9)','#5e4410','#2a1a02'],
['6','linear-gradient(135deg,#c56a3d,#7c3517 55%,#a85229)','#fff','#ffe0a6','rgba(255,221,170,.75)','#f1cdb6','#ffe0a6']];
(async()=>{const o=process.argv[2],b=await chromium.launch({args:['--allow-file-access-from-files']});
await Promise.all([['no3b.html',2.45],['pro2.html',4.32]].map(async([f,t])=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/'+f);await p.evaluate(()=>window.ready);await p.evaluate(t=>seek(t),t);
for(const v of V){await p.evaluate(([n,bg,c,ac,ln,sm,wv])=>{const s=document.querySelector('#sub span');s.style.background='rgba(2,20,16,.92)';
 document.querySelectorAll('.pn,.cd').forEach(x=>{x.style.background=bg;x.style.color=c;x.style.boxShadow=`0 60px 110px rgba(0,0,0,.62),0 14px 30px rgba(0,0,0,.4),inset 0 0 0 3px ${ln}`});
 document.querySelectorAll('#mi svg rect').forEach(x=>x.setAttribute('fill',c));document.querySelectorAll('#mi svg path').forEach((x,i)=>x.setAttribute('stroke',i==0?({'1':'#0b0b0b','2':'#5a1123','3':'#142456','4':'#d5d9dd','5':'#e0b65c','6':'#8f4120'})[n]:c));document.querySelectorAll('.lv').forEach(x=>x.style.background=wv);
 const lg=document.querySelector('#mc img');if(lg){lg.style.cssText=n=='5'||n=='4'?'left:48px;top:44px;width:170px;background:#0b0b0b;border-radius:30px;padding:22px 20px':'left:56px;top:52px;width:150px';const ch=lg.nextElementSibling;ch.style.background=n=='5'?'linear-gradient(135deg,#fff,#c3c8cd)':'linear-gradient(135deg,#f3d98f,#b98a34)'}
 document.querySelectorAll('#mc > div').forEach(x=>{if(x.textContent=='Forge Vision')x.style.color=sm})},v);await p.screenshot({path:`${o}/${f[0]}${v[0]}.jpg`,type:'jpeg',quality:94})}}));await b.close()})();
