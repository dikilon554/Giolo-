"""Правки 24.12 по рилсу C: c_world2.html (медвежонок целиком + флаг США), c_no3c.html (кадр 9:16 без обрезки). python3 mk3.py"""
def sub(s, a, b, n=1):
    assert s.count(a) >= 1, a[:70]
    return s.replace(a, b, n)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]

# ---------- глобус → мультик → флаг
s = open('c_world.html').read()
s = between(s, '<div id="vc"', '<script>bg(', '''<div id="vc" class="a bk" style="left:275px;top:270px;width:530px;height:942px;border-radius:54px;opacity:0;overflow:hidden"><canvas id="cv" class="a" width="530" height="942" style="inset:0"></canvas><div class="a" style="inset:0;border-radius:54px;box-shadow:inset 0 0 0 4px rgba(227,193,110,.95)"></div></div></div></div>
<canvas id="fl" class="a" width="1080" height="1920" style="left:0;top:0"></canvas></div>''')
s = between(s, "$('#wv').innerHTML", 'tl.to(G,{o:1', "const F={x:1500,y:700,s:1.9,r:-.5,o:0};\n")
s = between(s, ".fromTo('#b1'", ".fromTo(w,{ry:-8}",
  ".to(F,{o:1,duration:.05},3.42).to(F,{x:540,y:1240,s:1,r:-.07,duration:.6,ease:'back.out(1.25)'},3.42).to('#vc',{y:-60,scale:.94,duration:.45,ease:'power2.out'},3.6)\n ")
s = between(s, 'const en=t>3.8', "$('#w3').style.transformOrigin", 'flag(t);')
s = sub(s, "const T0=[.8", '''// флаг США: полотно из вертикальных полосок, волна + светотень
const FC=document.createElement('canvas');FC.width=760;FC.height=400;{const c=FC.getContext('2d'),h=400/13;for(let i=0;i<13;i++){c.fillStyle=i%2?'#fff':'#b22234';c.fillRect(0,i*h,760,h+1)}c.fillStyle='#3c3b6e';c.fillRect(0,0,304,h*7);c.fillStyle='#fff';
for(let r=0;r<9;r++)for(let k=0;k<(r%2?5:6);k++){const x=304/12*(1+2*k+(r%2)),y=h*7/10*(r+1);c.beginPath();for(let p=0;p<10;p++){const a=-Math.PI/2+p*Math.PI/5,R=p%2?4.7:12;c.lineTo(x+R*Math.cos(a),y+R*Math.sin(a))}c.fill()}}
function flag(t){const c=$('#fl').getContext('2d');c.clearRect(0,0,1080,1920);if(F.o<=0)return;c.save();c.translate(F.x,F.y);c.rotate(F.r);c.scale(F.s,F.s);const W=760,H=400,wv=x=>Math.sin(x*.0125-t*6)*(8+x*.026);
 c.save();c.filter='blur(26px)';c.fillStyle='rgba(0,0,0,.55)';c.fillRect(-W/2+20,-H/2+50,W-40,H-20);c.restore();
 for(let x=0;x<W;x+=2){c.drawImage(FC,x,0,2,H,x-W/2,-H/2+wv(x),2.6,H);const d=Math.cos(x*.0125-t*6);c.fillStyle=d>0?`rgba(255,255,255,${d*.2})`:`rgba(0,0,0,${-d*.3})`;c.fillRect(x-W/2,-H/2+wv(x),2,H)}c.restore()}
const T0=[.8''')
open('c_world2.html', 'w').write(s)

# ---------- «А этот ролик я сделал сам: без камеры, микрофона, монтажа»
s = open('c_no3.html').read()
s = sub(s, 'width="1080" height="808"', 'width="720" height="1280"')
s = sub(s, 'left:40px;top:430px;width:1000px;height:750px', 'left:200px;top:210px;width:680px;height:1130px')
s = sub(s, 'left:110px;top:1080px;width:860px;height:220px', 'left:110px;top:1170px;width:860px;height:220px')
s = sub(s, 'left:60px;top:1080px;width:960px;height:220px', 'left:60px;top:1165px;width:960px;height:240px')
s = between(s, "['q0','q3','q6','q7'].map", "+'<div id=\"ph\"", '''['q0','q1','q2','q3','q4','q5','q6','q7'].map((f,i)=>`<div class="k a" style="left:${30+i*114}px;top:26px;width:105px;height:187px;border-radius:16px;overflow:hidden"><img src="a/${f}.jpg" style="width:100%;height:100%;object-fit:cover"></div>`).join('')''')
s = sub(s, 'height:260px;background:#ecc66e', 'height:280px;background:#ecc66e')
s = sub(s, 'v={y:805,w:940,h:705,r:52}', 'v={y:775,w:560,h:996,r:52}')
s = sub(s, '{w:960,h:720,duration:.1}', '{w:574,h:1020,duration:.1}')
s = sub(s, '{w:940,h:705,duration:.25}', '{w:560,h:996,duration:.25}')
s = sub(s, '{y:830,w:1010,h:1010,r:64', '{y:830,w:680,h:1209,r:60')
s = sub(s, 'Math.max(v.w/1080,v.h/808)*1.01', 'Math.max(v.w/720,v.h/1280)*1.004')
s = sub(s, "c.width=1080*k+'px';c.height=808*k+'px';c.marginLeft=-540*k+'px';c.marginTop=-404*k+'px'", "c.width=720*k+'px';c.height=1280*k+'px';c.marginLeft=-360*k+'px';c.marginTop=-640*k+'px'")
s = sub(s, 'drawImage(IM[f],0,420,720,539,0,0,1080,808)', 'drawImage(IM[f],0,0,720,1280)')
open('c_no3c.html', 'w').write(s)

# ---------- раскладка и звуки
s = open('reel_cd.py').read()
if 'c_kids2' not in s:
    s = sub(s, "seg('av1',0,.95,av=(H,.25,1.0)),seg('kids',.95,2.75,'c_kids.html'),seg('av2',2.75,4.85,av=(H,3.0,1.14))",
               "seg('av1',0,.81,av=(H,.25,1.0)),seg('kids',.81,3.61,'c_kids2.html',None,[[0,0],[.9,.42],[1.75,1.6],[2.8,2.65]]),seg('av2',3.61,4.85,av=(H,3.86,1.14))")
    s = sub(s, "'c_world.html'", "'c_world2.html'"); s = sub(s, "'c_no3.html'", "'c_no3c.html'")
    open('reel_cd.py', 'w').write(s)
s = open('sfx_cd.py').read()
if "at('kids',1.65)" not in s:
    s = sub(s, "hit(at('kids',1.4),'4558',.24)", "hit(at('kids',1.65),'4558',.24)")
    s = sub(s, "hit(at('world',3.95),'4558',.24)", "hit(at('world',3.6),'a4855',.2,.85)")
    open('sfx_cd.py', 'w').write(s)
print('ок')
