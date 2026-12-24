"""Ночь 24→25.12: сцены-шаблоны из утверждённых. python3 mk6.py → n_yt_B.html, n_yt_44.html, n_gpt.html, x_fv3.html (остальные n_*.html — готовые файлы, меняются через PARAMS)"""
import json, re
R = '../исходники/каналы/'
def rep(s, L):
    for a, b in L:
        assert a in s, a[:80]
        s = s.replace(a, b)
    return s
INC = '<script src="base.js"></script>', '<script src="base.js"></script><script src="lib2.js"></script>'
MON = 'янв. фев. мар. апр. мая июн. июл. авг. сен. окт. нояб. дек.'.split()
def ago(d):
    from datetime import date
    n = (date(2026, 12, 24) - date.fromisoformat(d)).days
    return f'{n} дн. назад' if n < 7 else f'{n//7} нед. назад' if n < 31 else f'{n//30} мес. назад'
def yt(out, ch, k, name, handle, subs, dsc):
    d = json.load(open(R + ch + '/данные.json')); v = d.get('ролики') or d['видео_список']
    f = lambda n: f'{n:,}'.replace(',', ' ')
    x = v[0]; m = re.match(r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?', x['длительность']); hh, mm, ss = [int(q or 0) for q in m.groups()]
    s = open('d_yt2.html').read()
    V = [[f'{k}{i+1:02d}', q['название'], q['коротко'], ago(q['дата'])] for i, q in enumerate(v[:8])]
    s = re.sub(r'const V=\[\[.*?\]\];', lambda _: 'const V=' + json.dumps(V, ensure_ascii=False) + ';', s, count=1)
    y, mo, dd = x['дата'].split('-')
    s = rep(s, [INC, ('Правила выживания', name), ('@hosecop', handle), ('20,5 тыс. подписчиков • 26 видео', f"{subs} подписчиков • {d['видео']} видео"), ('20,5 тыс.', subs), ('a/pv05.jpg', f'a/{k}05.jpg'), ('a/pvava.jpg', f'a/{k}ava.jpg'),
                ('a/pv01.jpg', f'a/{k}01.jpg'), ('Я построил тайный бункер внутри ветрогенератора на 365 дней вечной зимы', x['название']), ('1 958 282', f(x['просмотры'])), ('2 нед. назад&nbsp;', ago(x['дата']) + '&nbsp;'),
                ('16 тыс.', f(x['лайки'])), ('Комментарии</b> <span style="color:#aaa">1 тыс.</span>', 'Комментарии</b> <span style="color:#aaa">' + f(x['комментарии']) + '</span>'), (' просмотра&nbsp;', ' просмотров&nbsp;'), ('<b>3 дек.</b>', f'<b>{int(dd)} {MON[int(mo)-1]}</b>'), ('33:33', (f'{hh}:{mm:02d}' if hh else f'{mm}') + f':{ss:02d}'), ('Ролики о выживании: бункеры, вечная зима, ядерная война.', dsc)])
    open(out, 'w').write(s)
yt('n_yt_B.html', 'выживший', 'vj', 'Выживший', '@levsurvives', '2,01 тыс.', 'Истории о выживании: зомби-апокалипсис день за днём.')
yt('n_yt_44.html', 'глубина_вселенной', 'gv', 'Глубина Вселенной', '@kosmoblack', '6,54 тыс.', 'Космос простыми словами: планеты, звёзды и края Вселенной.')

# ---------- ChatGPT: запрос, ответ и заголовок из PARAMS; P.prev — ответ-идеи с прошлого шага; P.pick — выбрать идею
s = open('d_gpt3.html').read()
s = re.sub(r'const L=\[.*?\],Q="[^"]*"', 'const L=P.L,Q=P.Q', s, count=1)
s = rep(s, [INC, ('Напиши вирусный сценарий для YouTube Shorts на 30 секунд', ''), ('Вирусный сценарий · «Пропал интернет»', '<span id="hdt"></span>'), ('Чем могу помочь?</div>', 'Чем могу помочь?</div><div id="pv" class="a" style="left:40px;right:40px;top:330px;background:#202020;border-radius:34px;padding:30px 36px 14px;opacity:0"></div>'),
            ('const SX=944', "$('#bubble').textContent=Q;$('#hdt').textContent=P.hd;if(P.prev){$('#pv').innerHTML=P.prev.map((x,i)=>`<div class=\"ln\" style=\"padding:8px 14px;margin-bottom:8px;border-radius:14px\" id=\"pi${i}\">${x}</div>`).join('');$('#hello').style.display='none';gsap.set('#pv',{opacity:1});tl.to('#pi'+P.sel,{backgroundColor:'rgba(59,130,246,.45)',duration:.12},0).to('#pv',{y:-900,opacity:0,duration:.5,ease:'power3.in'},2.42)}const SX=944")])
i = s.index(" .to('#cur',{x:90,y:470"); j = s.index('.set({},{},8);')
tail = s[i:j]
s = s[:i] + ';if(!P.pick){tl' + tail.strip() + "}else{const p=P.pick;tl.to('#chat',{y:-100,duration:.5,ease:'power2.inOut'},4.35).to('#cur',{x:560,duration:.45,ease:'power3.inOut'},p-.5).to('#cur',{y:()=>{const e=$$('.ln')[P.sel];return 300-100+240+e.offsetTop+e.offsetHeight*.6},duration:.45,ease:'power3.inOut'},p-.5).to('#cur',{scale:.86,duration:.06},p).to('#cur',{scale:1,duration:.1},p+.07).to($$('.ln')[P.sel],{backgroundColor:'rgba(59,130,246,.45)',borderRadius:14,scale:1.03,duration:.14},p+.02)}tl" + s[j:]
s = s.replace(' ;if(!P.pick)', ';if(!P.pick)')
open('n_gpt.html', 'w').write(s)

# ---------- Forge Vision: клик по формату, прокрутка и клик по стилю считаются по DOM, плашки шагов, ролик стоит на 1-м кадре до полного экрана
s = open('x_fv2.html').read()
s = rep(s, [INC, ("if(E.sty){", "const at=e=>{let x=0,y=0;while(e&&e.id!='content'){x+=e.offsetLeft;y+=e.offsetTop;e=e.offsetParent}return[x+48,y+320]};if(E.fmt){const f=$('#f916'),[fx,fy]=at(f);gsap.set(f,{boxShadow:NONE,color:'#e5e5de',backgroundColor:'#1e1f22'});gsap.set('#f169',{boxShadow:GOLD,color:'#e3c16e'});mv(fx+f.offsetWidth*.6,fy+f.offsetHeight*.55-E.fy,E.fmt-.4,.36);ck(E.fmt);pr(f,E.fmt);tl.to(f,{boxShadow:GOLD,color:'#e3c16e',backgroundColor:'#111313',duration:.1},E.fmt+.04).to('#f169',{boxShadow:NONE,color:'#e5e5de',duration:.1},E.fmt+.04)}\nif(E.sty&&E.sf){const [sx,sy]=at(st),H=$('.grid').offsetTop+$('.grid').offsetHeight,y=Math.max(0,Math.min(H-960,sy-320-330));tl.to('#content',{y:-y,duration:E.sf[1],ease:'power3.inOut'},E.sf[0]);E.sp=[sx+st.offsetWidth*.55,sy+110-y]}\nif(E.sty){"),
            ("to('#pbt',{scale:.86,duration:.08},P.f0-.1).to('#pbt',{scale:1.6,opacity:0,duration:.24},P.f0)", "to('#pbt',{scale:.86,duration:.08},P.pb-.1).to('#pbt',{scale:1.6,opacity:0,duration:.24},P.pb)"),
            ("start([],t=>{silk(t);", "if(P.steps){$('#st').insertAdjacentHTML('beforeend',P.steps.map((x,i)=>`<div class=\"a sp\" style=\"left:0;right:0;top:64px;text-align:center;z-index:30;opacity:0\"><span style=\"display:inline-flex;align-items:center;gap:24px;background:#fff;color:#0c0c0c;border-radius:30px;padding:10px 40px 14px 14px;font-size:50px;letter-spacing:-2px\"><b class=\"gold\" style=\"width:70px;height:70px;border-radius:20px;display:inline-flex;align-items:center;justify-content:center;font-size:48px\">${i+1}</b>${x[1]}</span></div>`).join(''));$$('.sp').forEach((e,i)=>{tl.fromTo(e,{opacity:0,y:-130},{opacity:1,y:0,duration:.32,ease:'back.out(1.7)'},P.steps[i][0]).to(e,{opacity:0,y:-130,duration:.2},(P.steps[i+1]||[P.stEnd])[0]-.16)})}\nstart([],t=>{silk(t);")])
s = s.replace("if(P.f0>E.rd+.5)", "if(P.pb)")
s = rep(s, [('if(P.steps){', open('x_fv3_notes.js').read())])
open('x_fv3.html', 'w').write(s)
print('ок')
