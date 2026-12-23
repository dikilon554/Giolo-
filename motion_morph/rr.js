// node rr.js <сцена.html> <папка> <от> <до> <подкадров|0> [t1,t2,…]; env: PARAMS (json), WARP [[реальное,сцена],…], SUBS [[a,b,текст],…]
const {chromium}=require('playwright');(async()=>{const[,,sc,o,a,b,n,list]=process.argv,E=process.env,W=JSON.parse(E.WARP||'null');
const wp=t=>{if(!W)return t;let i=0;while(i<W.length-2&&t>W[i+1][0])i++;const[x,y]=W[i],[u,v]=W[i+1];return Math.max(0,y+(t-x)*(v-y)/(u-x))};
const br=await chromium.launch({args:['--allow-file-access-from-files']}),p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',sc,e.message));p.on('console',m=>m.type()=='error'&&console.log('CON',sc,m.text()));
await p.addInitScript(`window.PARAMS=${E.PARAMS||'{}'};window.SUBS=${E.SUBS||'null'};`);await p.goto('file://'+__dirname+'/'+sc);await p.evaluate(()=>window.ready);
const sk=t=>p.evaluate(([r,w])=>{window.ST=r;seek(w)},[t,wp(t)]);
if(list){for(const t of list.split(',')){await sk(+t);await p.screenshot({path:`${o}/t${(+t).toFixed(2).padStart(5,'0')}.jpg`,type:'jpeg',quality:80})}}
else for(let f=+a;f<+b;f++)for(let k=0;k<+n;k++){await sk((f+k/n*.55)/30);await p.screenshot({path:`${o}/${String(f*n+k).padStart(6,'0')}.jpg`,type:'jpeg',quality:93})}
await br.close()})();
