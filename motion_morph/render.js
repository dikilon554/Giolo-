// node render.js <out_dir> <from_frame> <to_frame> <sub>   (30 к/с, sub подкадров для смаза)
const {chromium}=require('playwright');(async()=>{const[,,o,a,b,n,list]=process.argv;const br=await chromium.launch({args:['--allow-file-access-from-files']});const p=await br.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+__dirname+'/'+(process.env.SCENE||'scene.html')+(process.env.BG?'#'+process.env.BG:''));await p.evaluate(()=>window.ready);
if(list){for(const t of list.split(',')){await p.evaluate(t=>seek(t),+t);await p.screenshot({path:`${o}/t${(+t).toFixed(2)}.jpg`,type:'jpeg',quality:80})}}
else for(let f=+a;f<+b;f++)for(let k=0;k<+n;k++){await p.evaluate(t=>seek(t),Math.max(0,(f+k/n*.55)/30));await p.screenshot({path:`${o}/${String(f*n+k).padStart(6,'0')}.jpg`,type:'jpeg',quality:95})}
await br.close()})();
