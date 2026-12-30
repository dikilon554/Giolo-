# python3 big.py рилс сцена:сек,... -> крупные кадры с полоской формулы
import json,os,subprocess,sys
sys.argv=[sys.argv[0]]+sys.argv[1:];K=sys.argv[1];L=[x.split(':') for x in sys.argv[2:]]
src=open('/home/user/Giolo-/motion_morph/reel_n.py').read();src=src[:src.index("if MODE=='plan':")]
sys.argv=['x',K,'none'];os.chdir('/home/user/Giolo-/motion_morph');g={};exec(src,g)
S='/tmp/claude-0/s/528700751458/scratchpad/';ps=[];fs=[]
for i,(n,t) in enumerate(L):
    v=next(v for v in g['V'] if v['n']==n);o=S+f'big/{K}_{i}';os.makedirs(o,exist_ok=True);[os.remove(o+'/'+f) for f in os.listdir(o)]
    if v['sc']: ps.append(subprocess.Popen(['node','rr.js',v['sc'],o,'0','0','0',t],env=g['env'](v)))
    else:
        f,ss,z=v.get('av') or v['clip'];f=str(g['A']/f'{f}.mp4') if v.get('av') else str(f);ps.append(subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-ss',str(ss+float(t)),'-i',f,'-frames:v','1','-vf',f"scale={int(1080*z/2)*2}:-2,crop=1080:1920:{'(iw-1080)/2' if v.get('av') else 'iw-1080'}:(ih-1920)*0.3",o+'/a.jpg']))
    if i%6==5: [p.wait() for p in ps]
    fs.append((o,v['t0']+float(t)))
[p.wait() for p in ps]
from PIL import Image
if g['BAR']:
    open(S+'bar.js','w').write("const {chromium}=require('/opt/node22/lib/node_modules/playwright');")
    js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1080,height:1920}});await p.addInitScript('window.PARAMS='+process.argv[2]);await p.goto('file://'+__dirname+'/nm_bar.html');await p.evaluate(()=>window.ready);const T=JSON.parse(process.argv[3]);for(let i=0;i<T.length;i++){await p.evaluate(t=>seek(t),T[i]);await p.screenshot({path:process.argv[4]+i+'.png',omitBackground:true,clip:{x:0,y:0,width:1080,height:220}})}await b.close()})()"
    open('_bar1.js','w').write(js);subprocess.run(['node','_bar1.js',json.dumps(g['BAR']),json.dumps([t for _,t in fs]),S+'big/bar'],check=True);os.remove('_bar1.js')
C=6;R=-(-len(fs)//C);W=Image.new('RGB',(C*330+10,R*586+10),(18,20,20))
for i,(o,t) in enumerate(fs):
    f=sorted(os.listdir(o));im=Image.open(o+'/'+f[0]).convert('RGB')
    if g['BAR']: q=Image.open(S+f'big/bar{i}.png');im.paste(q,(0,0),q)
    W.paste(im.resize((320,569),Image.LANCZOS),(10+i%C*330,10+i//C*586))
W.save(S+f'big_{K}.jpg',quality=90)
