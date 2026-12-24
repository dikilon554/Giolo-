"""Правки 24.12 по рилсу D: d_feed2 (Instagram), d_yt2 (аватарка канала), d_flip2 (сценарий → ролик), d_layers2 (иконки). python3 mk4.py"""
def sub(s, a, b):
    assert a in s, a[:80]
    return s.replace(a, b, 1)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]
H = '<!doctype html><html><head><meta charset="utf-8"><script src="gsap.min.js"></script><script src="base.js"></script><style>%s</style></head><body><div id="st">%s</div><script>%s</script></body></html>'

# ---------- 1. открываем Instagram и листаем рилсы
s = open('d_feed.html').read()
IG = '''<div id="ig" class="a" style="left:330px;top:600px;width:420px;height:420px;border-radius:100px;opacity:0;background:radial-gradient(circle at 28% 108%,#fdf497 0,#fdf497 6%,#fd5949 44%,#d6249f 62%,#285aeb 96%);box-shadow:0 50px 110px rgba(0,0,0,.55)"><svg viewBox="0 0 24 24" class="a" style="left:70px;top:70px;width:280px" fill="none" stroke="#fff" stroke-width="1.900"><rect x="2" y="2" width="20" height="20" rx="6"/><circle cx="12" cy="12" r="4.900"/><circle cx="17.700" cy="6.300" r="1.300" fill="#fff" stroke="none"/></svg></div>'''
s = sub(s, '<div id="fd"', IG + '<div id="fd"')
s = sub(s, '>Shorts</div>', '>Reels</div>')
s = between(s, 'const IC=[', "$('#us').innerHTML", '''const IC=['M12 20.500C5 15.500 2.500 12 2.500 8.500 2.500 3.500 9 2 12 7c3-5 9.500-3.500 9.500 1.500 0 3.500-2.500 7-9.500 12z','M20.500 17.500A9.500 9.500 0 1 0 17 20.700l4 .9z','M21.500 3L2.500 9l8 4 4 8zM10.500 13l5-5'];$('#ui').innerHTML=IC.map((d,i)=>`<svg class="a" style="right:44px;top:${960+i*150}px;filter:drop-shadow(0 2px 8px rgba(0,0,0,.6))" viewBox="0 0 24 24" width="84"><path d="${d}" fill="none" stroke="#fff" stroke-width="1.900" stroke-linejoin="round" stroke-linecap="round"/></svg>`).join('')+'<div class="a" style="left:44px;top:110px;font:700 62px R;text-shadow:0 2px 14px rgba(0,0,0,.5)">Reels</div>';
''')
s = sub(s, "[.12,.5,.92].forEach((t,i)=>{", '''tl.fromTo('#ig',{opacity:0,scale:.4,rotation:-12},{opacity:1,scale:1,rotation:0,duration:.3,ease:'back.out(1.7)'},0).to('#ig',{scale:.88,duration:.08},.32).to('#ig',{scale:2.7,opacity:0,duration:.26,ease:'power3.in'},.4)
 .set('#tap',{left:540,top:830},0).fromTo('#tap',{opacity:0,scale:1.5},{opacity:1,scale:.85,duration:.1},.28).to('#tap',{opacity:0,duration:.08},.42).set('#tap',{left:700,top:1250,scale:1},.52)
 .fromTo('#fd',{opacity:0,scale:.4,borderRadius:200},{opacity:1,scale:1,borderRadius:0,duration:.3,ease:'power3.out'},.42);
[.76,1.14].forEach((t,i)=>{''')
open('d_feed2.html', 'w').write(s)

# ---------- 2. канал: сначала аватарка и название, потом ролики
s = open('d_yt.html').read()
s = sub(s, 'src="a/pvava.jpg" style="left:32px;top:384px', 'id="hava" src="a/pvava.jpg" style="left:32px;top:384px')
s = sub(s, 'c={rx:0,ry:0,s:1.18,x:0,y:0,z:0},sc={v:2600}', 'c={rx:0,ry:0,s:1.18,x:91,y:162,z:0},sc={v:0}')
s = sub(s, "tl.to(sc,{v:TOP,duration:1.15,ease:'power4.out'},0).to(c,{s:1,duration:.8,ease:'power3.out'},0)",
  "tl.fromTo('#hava',{scale:.6},{scale:1.08,duration:.4,ease:'back.out(1.8)'},0).to('#hava',{scale:1,duration:.3},.42).to(c,{s:1.21,x:107,y:189,duration:.8,ease:'none'},0).to(sc,{v:TOP,duration:.5,ease:'power3.inOut'},.84).to(c,{s:1,x:0,y:0,duration:.46,ease:'power3.inOut'},.82)")
s = sub(s, "duration:.75,ease:'power3.inOut'},.95)", "duration:.42,ease:'power3.inOut'},1.3)")
s = sub(s, 'const t=1.24+i*.1', 'const t=1.4+i*.07')
open('d_yt2.html', 'w').write(s)

# ---------- 3. сценарий → стрелка → ролик
CAM = "#cam{position:absolute;inset:0;perspective:1600px}#w3{position:absolute;inset:0;transform-style:preserve-3d;transform-origin:540px 780px}"
open('d_flip2.html', 'w').write(H % (CAM + ".ln{position:absolute;left:64px;height:22px;border-radius:11px;background:#fff;transform-origin:0 50%}",
'''<div id="cam"><div id="w3"><div id="dc" class="a bk" style="left:60px;top:560px;width:350px;height:450px;border-radius:52px;opacity:0"><div class="ln" style="top:78px;width:130px;background:#ecc66e;height:28px"></div><div class="ln" style="top:154px;width:222px"></div><div class="ln" style="top:210px;width:190px"></div><div class="ln" style="top:266px;width:222px"></div><div class="ln" style="top:322px;width:120px"></div></div>
<svg id="ar" class="a" style="left:430px;top:705px;overflow:visible" width="170" height="160" viewBox="0 0 170 160"><path id="p1" d="M8 80H150" fill="none" stroke="#ecc66e" stroke-width="16" stroke-linecap="round"/><path id="p2" d="M104 30l50 50-50 50" fill="none" stroke="#ecc66e" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>
<div id="vc" class="a" style="left:620px;top:432px;width:397px;height:706px;border-radius:52px;overflow:hidden;opacity:0;box-shadow:0 60px 120px rgba(0,0,0,.6)"><canvas id="cv" class="a" width="397" height="706" style="inset:0"></canvas><div class="a" style="inset:0;border-radius:52px;box-shadow:inset 0 0 0 4px rgba(227,193,110,.95)"></div></div></div></div>''',
'''bg('emerald');const w={ry:0};for(const[p,l]of[['#p1',142],['#p2',142]])tl.set(p,{strokeDasharray:l,strokeDashoffset:l,opacity:0},0);
tl.fromTo('#dc',{opacity:0,x:305,scale:.5,rotation:-10},{opacity:1,x:305,scale:1.35,rotation:0,duration:.4,ease:'back.out(1.5)'},.05).fromTo('.ln',{scaleX:0},{scaleX:1,duration:.3,stagger:.09,ease:'power3.out'},.28)
 .to('#dc',{x:0,scale:1,duration:.42,ease:'power3.inOut'},.98).set(['#p1','#p2'],{opacity:1},1.24).to('#p1',{strokeDashoffset:0,duration:.24,ease:'power2.out'},1.24).to('#p2',{strokeDashoffset:0,duration:.16,ease:'power2.out'},1.42)
 .fromTo('#vc',{opacity:0,scale:.3,x:-260,rotationY:-50},{opacity:1,scale:1,x:0,rotationY:0,duration:.42,ease:'back.out(1.4)'},1.5).to('#ar',{x:14,duration:.14,yoyo:true,repeat:1},1.72).fromTo(w,{ry:-5},{ry:4,duration:2.2,ease:'sine.inOut'},0).set({},{},5);
start([],t=>{silk(t);cover($('#cv'),IM['DB'+pad(Math.max(1,Math.min(120,45+Math.floor((t-1.5)*30))))]);$('#w3').style.transform=`rotateY(${w.ry}deg)`},seqN('DB',120))'''))

# ---------- 4. четыре простые карточки, по одной на слово
G = 'fill="none" stroke="#ecc66e" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"'
IC = [f'<svg viewBox="0 0 24 24" width="190" {G}><rect x="2.500" y="4" width="19" height="16" rx="3.500"/><circle cx="8" cy="9.300" r="1.700"/><path d="M3 17l5.500-4.500 3.500 3 4-4.500 5 5"/></svg>',
      '<div id="wv" class="a" style="left:0;right:0;top:0;height:190px"></div>',
      f'<svg viewBox="0 0 24 24" width="190" {G}><rect x="2.500" y="4" width="19" height="16" rx="3.500"/><path class="sl" d="M6 12h5M13.500 12H18"/><path class="sl" d="M6 15.800h8M16.500 15.800H18"/></svg>',
      f'<svg viewBox="0 0 24 24" width="190" {G}><circle cx="6" cy="6.200" r="2.700"/><circle cx="6" cy="17.800" r="2.700"/><path d="M8.300 7.800L20.500 17M8.300 16.200L20.500 7"/></svg>']
cards = ''.join(f'<div class="cd bk" style="left:{90 + i % 2 * 465}px;top:{310 + i // 2 * 465}px"><div class="ic">{x}</div><div class="lb">{n}</div><div class="ck"><svg viewBox="0 0 24 24" width="50"><path d="M5 12.500l4.500 4.500L19 7.500" fill="none" stroke="#1a1204" stroke-width="3.200" stroke-linecap="round" stroke-linejoin="round"/></svg></div></div>'
                for i, (n, x) in enumerate(zip(['Картинка', 'Озвучка', 'Субтитры', 'Монтаж'], IC)))
open('d_layers2.html', 'w').write(H % (CAM + ".cd{position:absolute;width:435px;height:435px;border-radius:60px;opacity:0}.ic{position:absolute;left:0;right:0;top:74px;height:190px;text-align:center}.lb{position:absolute;left:0;right:0;top:306px;text-align:center;font-size:54px;letter-spacing:-2px}.ck{position:absolute;right:-14px;top:-14px;width:84px;height:84px;border-radius:50%;background:linear-gradient(135deg,#f8e2a0,#d9a840 55%,#c08f30);display:flex;align-items:center;justify-content:center;box-shadow:0 12px 26px rgba(0,0,0,.45);transform:scale(0)}",
f'<div id="cam"><div id="w3">{cards}</div></div>',
'''bg('emerald');$('#wv').innerHTML=[...Array(9)].map((_,i)=>`<div class="lv a" style="left:${112+i*24}px;top:95px;width:13px;border-radius:7px;background:#ecc66e"></div>`).join('');const LV=$$('.lv'),w={ry:-4};
$$('.cd').forEach((e,i)=>{const t=[0,.8,1.68,2.28][i],dx=(i%2?-1:1)*232,dy=(i>1?-1:1)*232;tl.set(e,{zIndex:10+i},0).fromTo(e,{opacity:0,x:dx,y:dy,scale:.7,rotation:i%2?8:-8},{opacity:1,scale:1.3,rotation:0,duration:.24,ease:'back.out(1.6)'},t).to(e,{x:0,y:0,scale:1,duration:.32,ease:'power3.inOut'},t+(i==3?.22:.36))});
tl.to('.ck',{scale:1,duration:.3,stagger:.08,ease:'back.out(2.2)'},2.95).fromTo('.sl',{strokeDasharray:14,strokeDashoffset:14},{strokeDashoffset:0,duration:.35,stagger:.15},1.8).to(w,{ry:4,duration:3.7,ease:'sine.inOut'},0).set({},{},6);
start([],t=>{silk(t);LV.forEach((e,i)=>{const h=26+140*Math.abs(Math.sin(i*.9+t*6)*Math.sin(i*.5-t*3.500));e.style.height=h+'px';e.style.marginTop=-h/2+'px'});$('#w3').style.transform=`rotateY(${w.ry}deg)`})'''))

# ---------- раскладка и звуки
s = open('reel_cd.py').read()
if 'd_feed2' not in s:
    s = sub(s, "'d_feed.html'", "'d_feed2.html'"); s = sub(s, "'d_flip.html'", "'d_flip2.html'"); s = sub(s, "'d_layers.html'", "'d_layers2.html'")
    s = sub(s, "'d_yt.html',None,[[0,0],[2.2,2.1],[2.9,2.5],[3.5,3.2]", "'d_yt2.html',None,[[0,0],[2.45,2.1],[3.05,2.5],[3.6,3.2]")
    open('reel_cd.py', 'w').write(s)
s = open('sfx_cd.py').read()
if "d_feed2" not in s:
    s = sub(s, "for t in (.12,.5,.92): hit(at('feed',t+.12)", "hit(at('feed',.34),'cf8c',.28) # d_feed2: касание иконки, два свайпа\n    for t in (.76,1.14): hit(at('feed',t+.12)")
    s = sub(s, "hit(at('flip',1.35),'a4855',.16);hit(at('layers',.95),'ee5e',.18);hit(at('layers',1.8),'0fae',.14);hit(at('layers',2.95),'4558',.22)",
               "hit(at('flip',1.62),'a4855',.16);hit(at('layers',.1),'0fae',.13);hit(at('layers',.9),'0fae',.13,.95);hit(at('layers',1.78),'0fae',.13,1.05);hit(at('layers',2.38),'0fae',.13,.9);hit(at('layers',3.05),'4558',.22)")
    open('sfx_cd.py', 'w').write(s)
print('ок')
