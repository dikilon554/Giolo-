// варианты цвета плашек кадрами: node plates.js <папка>
const {chromium}=require('playwright');const D='linear-gradient(135deg,#12493c,#062a22 55%,#0d3d32)',C='linear-gradient(135deg,#fffaf0,#efe3c8)',G='linear-gradient(135deg,#f8e2a0,#d9a840 55%,#c08c2e)',B='linear-gradient(135deg,#0a2620,#03120f 55%,#08201a)';
const V=[ // имя, плашка субтитров, текст, карточка, текст на карточке, обводка
['1',"rgba(4,34,27,.9)",'#fff',D,'#fff','inset 0 0 0 2px rgba(120,205,172,.32)'],
['2','#f6edda','#0b3b2f',C,'#0b3b2f','none'],
['3',G,'#2a1a02',D,'#fff','inset 0 0 0 2px rgba(227,193,110,.55)'],
['4','rgba(4,34,27,.9)','#f3d68c',B,'#fff','inset 0 0 0 2px rgba(227,193,110,.6)'],
['5','#ffffff','#0b3b2f',D,'#fff','inset 0 0 0 2px rgba(120,205,172,.32)'],
['6','transparent','#fff',D,'#fff','inset 0 0 0 2px rgba(120,205,172,.32)']];
(async()=>{const o=process.argv[2],b=await chromium.launch({args:['--allow-file-access-from-files']});
await Promise.all([['no3b.html',2.45],['pro2.html',4.25]].map(async([f,t])=>{const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+__dirname+'/'+f);await p.evaluate(()=>window.ready);await p.evaluate(t=>seek(t),t);
for(const v of V){await p.evaluate(([n,sb,sc,cb,cc,ln])=>{const s=document.querySelector('#sub span');s.style.background=sb;s.style.color=sc;s.style.textShadow=n=='6'?'0 4px 18px rgba(0,0,0,.75),0 2px 4px rgba(0,0,0,.6)':'none';s.style.boxShadow=n=='4'?'inset 0 0 0 3px rgba(227,193,110,.75)':'none';
 document.querySelectorAll('.pn,.cd').forEach(e=>{e.style.background=cb;e.style.color=cc;e.style.boxShadow='0 44px 90px rgba(0,0,0,.5)'+(ln=='none'?'':','+ln)});
 const L=cc!='#fff';document.querySelectorAll('#mi svg rect').forEach(e=>e.setAttribute('fill',L?cc:'#fff'));document.querySelectorAll('#mi svg path').forEach((e,i)=>e.setAttribute('stroke',i==0?(L?'#f6edda':'#0b3b2f'):(L?cc:'#fff')));document.querySelectorAll('.lv').forEach(e=>e.style.background=L?cc:(n=='3'||n=='4'?'#ecc66e':'#fff'));
 document.querySelectorAll('#mc > div').forEach(e=>{if(e.textContent=='Forge Vision')e.style.color=L?'#4d7467':'#a9cbbf'})},v);await p.screenshot({path:`${o}/${f[0]}${v[0]}.jpg`,type:'jpeg',quality:93})}}));await b.close()})();
