"""Обратка 24.12 (вторая): иконки вместо кадров ролика, Instagram по скринам, ролик с начала. python3 mk5.py
Пишет c_world3, c_no3d, d_feed3, d_flip3, d_gpt3, x_fv2 (.html)"""
import re
def sub(s, a, b):
    assert a in s, a[:90]
    return s.replace(a, b, 1)
def between(s, a, b, new):
    i = s.index(a); j = s.index(b, i)
    return s[:i] + new + s[j:]
H = '<!doctype html><html><head><meta charset="utf-8"><script src="gsap.min.js"></script><script src="base.js"></script><style>%s</style></head><body><div id="st">%s</div><script>%s</script></body></html>'
CAM = "#cam{position:absolute;inset:0;perspective:1600px}#w3{position:absolute;inset:0;transform-style:preserve-3d;transform-origin:540px 780px}"
GOLD = 'linear-gradient(135deg,#f8e2a0,#d9a840 55%,#c08f30)'

def play(w, h, wave):
    """иконка «готовый ролик»: чёрная карточка 9:16, золотая кнопка, снизу дорожка или голос"""
    r = int(w * .42); x = (w - r) // 2; y = int(h * .44 - r / 2); b = int(h * .83)
    low = ''.join(f'<div class="iw a" style="left:{int(w*.17+i*w*.66/14)}px;top:{b}px;width:{max(8,int(w*.022))}px;border-radius:8px;background:#ecc66e"></div>' for i in range(15)) if wave else \
        f'<div class="a" style="left:{int(w*.14)}px;top:{b-7}px;width:{int(w*.72)}px;height:14px;border-radius:7px;background:rgba(255,255,255,.2)"><div id="ipg" style="height:14px;width:0;border-radius:7px;background:#ecc66e"></div></div>'
    return f'<div class="a" style="left:{x}px;top:{y}px;width:{r}px;height:{r}px;border-radius:50%;background:{GOLD};box-shadow:0 18px 44px rgba(0,0,0,.5),0 0 70px rgba(236,198,110,.25)"><svg viewBox="0 0 24 24" class="a" style="left:0;top:0;width:{r}px"><path d="M9.200 7.300c0-.9 1-1.400 1.700-.9l6.600 4.700c.6.400.6 1.300 0 1.800l-6.600 4.700c-.7.5-1.700 0-1.700-.9z" fill="#1a1204"/></svg></div>{low}'

# ---------- C: ролик на английском = иконка ролика + флаг
s = open('c_world2.html').read()
s = between(s, '<div id="vc"', '</div></div>\n<canvas id="fl"', f'<div id="vc" class="a bk" style="left:315px;top:320px;width:450px;height:760px;border-radius:64px;opacity:0">{play(450, 760, 1)}</div>')
s = between(s, "if(t>2.4)cover(", 'flag(t);', "$$('.iw').forEach((e,i)=>{const h=16+80*Math.abs(Math.sin(i*.9+t*7)*Math.sin(i*.4-t*4.300));e.style.height=h+'px';e.style.marginTop=-h/2+'px'});")
s = s.replace("},seqN('CE',120))", "})")
open('c_world3.html', 'w').write(s)

# ---------- C: без камеры / микрофона / монтажа — три карточки, у каждой гаснет переключатель
G = 'fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round"'
IC = [('Камера', '<rect x="2" y="6" width="13.500" height="12" rx="3"/><path d="M15.500 10.500L22 7v10l-6.500-3.500z"/>'),
      ('Микрофон', '<rect x="8.700" y="2.500" width="6.600" height="11.500" rx="3.300"/><path d="M5 11.500a7 7 0 0 0 14 0M12 18.500v3M8.500 21.500h7"/>'),
      ('Монтаж', '<circle cx="6" cy="6.200" r="2.700"/><circle cx="6" cy="17.800" r="2.700"/><path d="M8.300 7.800L20.500 17M8.300 16.200L20.500 7"/>')]
cards = ''.join(f'<div class="cd bk" style="left:{46 + i * 334}px"><svg viewBox="0 0 24 24" class="a ic" style="left:80px;top:56px;width:160px" {G}>{d}</svg><div class="lb">{n}</div><div class="tg"><i></i></div></div>' for i, (n, d) in enumerate(IC))
open('c_no3d.html', 'w').write(H % (CAM + ".cd{position:absolute;top:560px;width:320px;height:460px;border-radius:56px;opacity:0;color:#ecc66e}.lb{position:absolute;left:0;right:0;top:246px;text-align:center;font-size:48px;letter-spacing:-2px;color:#fff}.tg{position:absolute;left:98px;top:348px;width:124px;height:68px;border-radius:34px;background:#ecc66e}.tg i{position:absolute;left:60px;top:5px;width:58px;height:58px;border-radius:50%;background:#fff}",
f'<div id="cam"><div id="w3">{cards}</div></div>',
'''bg('emerald');const w={ry:-4};
$$('.cd').forEach((e,i)=>{const t=[0,.86,1.54][i],dx=(1-i)*334;tl.set(e,{zIndex:10+i},0).fromTo(e,{opacity:0,x:dx,scale:.8,rotation:i==1?0:(i?8:-8)},{opacity:1,scale:1.5,rotation:0,duration:.2,ease:'back.out(1.6)'},t)
 .to(e.querySelector('i'),{left:6,duration:.18,ease:'power3.inOut'},t+.3).to(e.querySelector('.tg'),{backgroundColor:'#4a4a4a',duration:.16},t+.32).to(e,{color:'#7d7d7d',duration:.2},t+.34).to(e.querySelector('.lb'),{color:'#9a9a9a',duration:.2},t+.34)
 .to(e,{x:0,scale:1,duration:.26,ease:'power3.inOut'},t+.46)});
tl.to(w,{ry:4,duration:2.4,ease:'sine.inOut'},0).set({},{},5);
start([],t=>{silk(t);$('#w3').style.transform=`rotateY(${w.ry}deg)`})'''))

# ---------- D: сценарий → стрелка → иконка ролика
s = open('d_flip2.html').read()
s = between(s, '<div id="vc"', '</div></div>', f'<div id="vc" class="a bk" style="left:620px;top:470px;width:390px;height:630px;border-radius:60px;opacity:0">{play(390, 630, 0)}</div>') if s.count('<div id="vc"') == 1 else s
s = re.sub(r"cover\(\$\('#cv'\).*?\)\]\);", '', s, count=1)
s = s.replace("},seqN('DB',120))", "})")
s = sub(s, ".to('#ar',{x:14", ".to('#ipg',{width:'70%',duration:.6,ease:'power2.out'},1.7).to('#ar',{x:14")
open('d_flip3.html', 'w').write(s)

# ---------- D: Instagram по скринам пользователя (24.12): лента Reels
s = open('d_feed2.html').read()
A = 'fill="none" stroke="#fff" stroke-width="1.900" stroke-linejoin="round" stroke-linecap="round"'
RI = ['<path d="M12 20.500C5 15.500 2.500 12 2.500 8.500 2.500 3.500 9 2 12 7c3-5 9.500-3.500 9.500 1.500 0 3.500-2.500 7-9.500 12z"/>',
      '<path d="M20.500 17.500A9.500 9.500 0 1 0 17 20.700l4 .9z"/>',
      '<path d="M4.500 11.500V8.500a3 3 0 0 1 3-3h9.500M14 2.300l3.300 3.200L14 8.700M19.500 12.500v3a3 3 0 0 1-3 3H7M10 21.700l-3.300-3.200L10 15.300"/>',
      '<path d="M3.500 3.500h17c.8 0 1.200.8.8 1.500l-8.500 15c-.5.8-1.700.7-1.900-.3L9 11.500 2.900 5c-.6-.6-.2-1.500.6-1.500zM9 11.500l6.500-3.700"/>',
      '<path d="M5.500 3.500h13a.8.800 0 0 1 .8.800V21L12 14.800 4.700 21V4.300a.8.800 0 0 1 .8-.8z"/>']
SL = [('v3', 'q0', 'dikaya_planeta', ['250 тыс.', '3 854', '2 141', '86 тыс.', '11,1 тыс.']),
      ('m5', 'v3', 'okean.hd', ['41,5 тыс.', '441', '356', '1 683', '2 531']),
      ('e5', 'm5', 'pro_istoriyu', ['9 026', '112', '136', '4 754', '2 639'])]
def slide(i, x):
    im, av, nick, n = x
    right = ''.join(f'<div class="a" style="right:14px;width:170px;top:{560 + k * 192}px;text-align:center;font:500 31px R;text-shadow:0 1px 8px rgba(0,0,0,.55)"><svg viewBox="0 0 24 24" width="82" style="filter:drop-shadow(0 1px 6px rgba(0,0,0,.45))" {A}>{d}</svg><div style="margin-top:4px">{n[k]}</div></div>' for k, d in enumerate(RI))
    return f'<div class="sl" style="top:{i*1730}px;height:1730px"><img src="a/{im}.jpg" style="height:1730px"><div class="a" style="left:0;right:0;top:1100px;height:630px;background:linear-gradient(transparent,rgba(0,0,0,.6))"></div>{right}<div class="a" style="left:46px;top:1454px;width:104px;height:104px;border-radius:50%;padding:5px;background:linear-gradient(45deg,#fdc13f,#f0435a 50%,#c22fb8)"><img src="a/{av}.jpg" style="width:94px;height:94px;border-radius:50%;border:5px solid #000"></div><div class="a" style="left:174px;top:1482px;font:700 38px R;white-space:nowrap">{nick}<span style="display:inline-block;margin-left:30px;border:3px solid #fff;border-radius:22px;padding:10px 32px 12px;vertical-align:middle;font:700 36px R">Подписаться</span></div></div>'
NV = ['<path d="M4 10.500L12 3.500l8 7V20.500h-5.500v-5.500h-5v5.500H4z"/>', '', RI[3], '<circle cx="10.500" cy="10.500" r="7"/><path d="M15.700 15.700L21 21"/>']
nav = '<div class="a" style="left:0;right:0;top:1730px;height:190px;background:#0b0f14"><div class="a" style="left:258px;top:26px;width:190px;height:120px;border-radius:60px;background:#262b31"></div>' + ''.join(
    f'<svg class="a" style="left:{x}px;top:50px" viewBox="0 0 24 24" width="72" {A}>{d}</svg>' for x, d in zip((128, 0, 503, 690), NV) if d) + \
    '<svg class="a" style="left:317px;top:50px" viewBox="0 0 24 24" width="72"><rect x="2.500" y="2.500" width="19" height="19" rx="6" fill="#fff"/><path d="M9.500 8v8l7-4z" fill="#262b31"/></svg><div class="a" style="left:876px;top:48px;width:78px;height:78px;border-radius:50%;background:#000;box-shadow:0 0 0 3px #3a3f45;overflow:hidden"><img src="a/logo.png" style="position:absolute;left:14px;top:17px;width:50px"></div></div>'
top = f'<div class="a" style="left:40px;top:92px;width:1000px;height:90px;text-shadow:0 1px 10px rgba(0,0,0,.5)"><svg class="a" style="left:0;top:8px" viewBox="0 0 24 24" width="68" {A}><path d="M12 3v18M3 12h18"/></svg><div class="a" style="left:214px;top:8px;font:700 54px R">Reels</div><svg class="a" style="left:372px;top:28px" viewBox="0 0 24 24" width="38" {A}><path d="M4 8l8 8 8-8"/></svg><div class="a" style="left:466px;top:8px;font:700 54px R;color:rgba(255,255,255,.62)">Друзья</div><div class="a" style="left:700px;top:12px;width:62px;height:62px;border-radius:50%;background:rgba(255,255,255,.55)"></div><div class="a" style="left:746px;top:12px;width:62px;height:62px;border-radius:50%;background:rgba(255,255,255,.5)"></div></div>'
s = between(s, "$('#ls').innerHTML=", "$('#us').innerHTML", "$('#ls').innerHTML=" + repr(''.join(slide(i, x) for i, x in enumerate(SL))) + ";\n$('#ui').innerHTML=" + repr(nav + top) + ";\n")
s = sub(s, 'y:(i+1)*1920', 'y:(i+1)*1730')
open('d_feed3.html', 'w').write(s)

# ---------- D: ChatGPT сам выбирает тему
s = open('d_gpt.html').read()
Q = 'Напиши вирусный сценарий для YouTube Shorts на 30 секунд'
s = s.replace('Напиши сценарий: что если пропадёт интернет?', Q)
s = sub(s, 'top: 1110px; height: 196px', 'top: 1086px; height: 220px')
s = sub(s, 'Сценарий · Если пропадёт интернет', 'Вирусный сценарий · «Пропал интернет»')
s = sub(s, 'id="card" style="top:200px"', 'id="card" style="top:240px"')
s = sub(s, "to('#chat',{y:-184", "to('#chat',{y:-224")
open('d_gpt3.html', 'w').write(s)

# ---------- Forge Vision: ролик в карточке стоит на первом кадре с кнопкой и запускается с начала
s = open('x_fv.html').read()
s = sub(s, '<div class="in" id="rim"', f'<div id="pbt" class="a" style="left:50%;top:50%;width:190px;height:190px;margin:-95px;border-radius:50%;background:{GOLD};opacity:0;box-shadow:0 18px 44px rgba(0,0,0,.5)"><svg viewBox="0 0 24 24" width="190"><path d="M9.200 7.300c0-.9 1-1.400 1.700-.9l6.600 4.700c.6.400.6 1.300 0 1.800l-6.600 4.700c-.7.5-1.700 0-1.700-.9z" fill="#1a1204"/></svg></div><div class="in" id="rim"')
s = sub(s, "tl.to(w,{ry:0,duration:.35},E.fl)", "if(P.f0>E.rd+.5)tl.fromTo('#pbt',{opacity:0,scale:.4},{opacity:1,scale:1,duration:.3,ease:'back.out(1.8)'},E.rd+.25).to('#pbt',{scale:.86,duration:.08},P.f0-.1).to('#pbt',{scale:1.6,opacity:0,duration:.24},P.f0);\ntl.to(w,{ry:0,duration:.35},E.fl)")
open('x_fv2.html', 'w').write(s)

# ---------- кадры, раскладка, звуки
s = open('frames_2412.py').read()
s = sub(s, "(C, 18.85, 'CB')", "(C, 0, 'CB')") if "(C, 18.85, 'CB')" in s else s
s = sub(s, "(D, 28.27, 'DB')", "(D, 0, 'DB')") if "(D, 28.27, 'DB')" in s else s
open('frames_2412.py', 'w').write(s)
s = open('reel_cd.py').read()
if 'x_fv2' not in s:
    s = s.replace("'x_fv.html'", "'x_fv2.html'")
    for a, b in (("'c_world2.html'", "'c_world3.html'"), ("'d_feed2.html'", "'d_feed3.html'"), ("'d_flip2.html'", "'d_flip3.html'"), ("'d_gpt.html'", "'d_gpt3.html'"),
                 ("'c_no3c.html',None,[[0,1.27],[.24,1.5],[.62,2.1],[1.4,2.92],[2.35,3.85]]", "'c_no3d.html'"), ("k=['CA010','q3','q6','CB060']", "k=['q0','q1','q2','q3']"),
                 ('fd=.55),f0=8.98)', 'fd=.55),f0=11.75)'), ('RD=4.3', 'RD=3.9'), ('RD=3.6', 'RD=3.9')): s = sub(s, a, b)
    s = between(s, "RV={'C':", "[K]", """RV={'C':(0,.1,3.45,[(.05,1.04,'Медвежонок Тим'),(1.04,2.22,'Нашёл в лесу'),(2.22,3.4,'Крошечную звёздочку')]),'D':(0,.1,3.38,[(.1,.7,'Представь'),(.78,1.65,'Ты проснулся'),(1.7,3.3,'А на Земле пропал весь интернет')])}""")
    open('reel_cd.py', 'w').write(s)
s = open('sfx_cd.py').read()
for a in ("hit(at('fv',8.9),'5e1a',.3);", ";hit(at('yt',4.14),'5e1a',.32)", "    hit(at('fv',2.16),'5e1a',.3)\n"):
    if a in s: s = s.replace(a, '')
if "at('no3',1.42)" in s:
    s = sub(s, "hit(at('no3',1.42),'618e',.26,a=.05,b=.12);hit(at('no3',2.6),'ee5e',.26);hit(at('no3',3.45),'8639',.18)", "hit(at('no3',.36),'ee5e',.24);hit(at('no3',1.22),'ee5e',.24,.94);hit(at('no3',1.9),'ee5e',.24,.88)")
assert '5e1a' not in s
open('sfx_cd.py', 'w').write(s)
print('ок')
