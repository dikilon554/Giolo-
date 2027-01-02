"""Надписи на 3D-обложку «Новогодние скидки». python3 scripts/cover_gift.py <рендер.png> <выход.jpg> [строка1] [строка2]"""
import base64, subprocess, sys, tempfile
from pathlib import Path
R = Path(__file__).resolve().parent.parent
u = lambda p, m: f'data:{m};base64,' + base64.b64encode(Path(p).read_bytes()).decode()
f = lambda n, w: f"@font-face{{font-family:M;font-weight:{w};src:url({u(R/'assets/fonts'/n,'font/ttf')})}}"
A, B_ = (sys.argv[3:5] + ['Новогодние', 'Скидки'][len(sys.argv[3:5]):])
html = f"""<meta charset=utf8><style>{f('Montserrat_900Black_full.ttf',900)}{f('Montserrat_800ExtraBold_full.ttf',800)}
*{{margin:0;box-sizing:border-box}}body{{width:1280px;height:720px;overflow:hidden;position:relative;font-family:M;color:#fff;background:#060403}}
.bg{{position:absolute;inset:0;width:100%;height:100%}}.gl{{position:absolute;inset:0;width:100%;height:100%;filter:blur(22px) brightness(1.1);mix-blend-mode:screen;opacity:.32}}
.sh{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,4,3,.88) 0,rgba(6,4,3,.62) 34%,transparent 56%),linear-gradient(0deg,rgba(6,4,3,.55),transparent 22%)}}
.lg{{position:absolute;left:64px;top:48px;height:46px}}
.t{{position:absolute;left:60px;top:184px;font-weight:900;text-transform:uppercase;letter-spacing:-.035em;line-height:1}}
.a{{font-size:61px}}.b{{font-size:113px;margin-top:6px;margin-left:-4px;background:linear-gradient(180deg,#ffb04a,#ff7a14 55%,#f45a00);-webkit-background-clip:text;color:transparent;padding-bottom:12px}}
.r{{position:absolute;left:64px;top:410px;display:flex;gap:34px}}.c b{{display:block;font-weight:900;font-size:50px;letter-spacing:-.03em;line-height:1}}.c i{{display:block;font-style:normal;font-weight:800;font-size:23px;color:#e9ddd2;margin-top:9px}}
.c+.c{{border-left:2px solid rgba(255,150,60,.4);padding-left:34px}}
.d{{position:absolute;left:64px;top:560px;font-weight:800;font-size:30px;color:#180a02;background:linear-gradient(180deg,#ffa53c,#ff7410);border-radius:40px;padding:14px 32px}}</style>
<img class=bg src="{u(sys.argv[1],'image/png')}"><img class=gl src="{u(sys.argv[1],'image/png')}"><div class=sh></div>
<img class=lg src="{u(R/'assets/cover/fm_logo.png','image/png')}">
<div class=t><div class=a>{A}</div><div class=b>{B_}</div></div>
<div class=r><div class=c><b>10%</b><i>Vision</i></div><div class=c><b>5%</b><i>Voice</i></div><div class=c><b>5%</b><i>Radar</i></div></div>
<div class=d>до 5 января</div>"""
d = Path(tempfile.mkdtemp()); (d/'p.html').write_text(html)
(d/'s.js').write_text("const{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1280,height:720},deviceScaleFactor:2});await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:process.argv[3],type:'jpeg',quality:93});await b.close()})()")
subprocess.run(['node', d/'s.js', d/'p.html', Path(sys.argv[2]).resolve()], check=True)
