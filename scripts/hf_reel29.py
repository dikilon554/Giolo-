#!/usr/bin/env python3
"""Сцены рилса 27 (зомби-канал) на HyperFrames, стиль лайм. Длины/слова из hf_reel23/plan29.json (пишет `PLAN=1 reel27.py`)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = f"{ROOT}/hf_reel23"
CLI = f"{ROOT}/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
plan = json.load(open(f"{P}/plan29.json")); SC = plan["scenes"]; W = plan["words"]
CSS = '''
@font-face { font-family: "MnpX"; src: url("assets/fonts/Manrope_800ExtraBold.ttf"); font-weight: 800; }
@font-face { font-family: "MnpX"; src: url("assets/fonts/Manrope_600SemiBold.ttf"); font-weight: 600; }
#root { position: absolute; inset: 0; overflow: hidden; font-family: "MnpX", sans-serif; background: radial-gradient(circle at 50% 42%, #17380c 0%, #0b140a 46%, #070907 84%); perspective: 1600px; }
#root .dot { position: absolute; border-radius: 50%; background: #b6ff3c; filter: blur(1.2px); }
#root .ttl { position: absolute; left: 0; right: 0; top: 250px; display: flex; flex-direction: column; align-items: center; gap: 14px; font-weight: 800; font-size: 58px; color: #fff; white-space: nowrap; }
#root .ttl b { background: #bdff32; color: #0a1006; padding: 6px 28px 8px; border-radius: 18px; font-size: 70px; }
#root .glass { background: linear-gradient(150deg, rgba(52,64,44,.96) 0%, rgba(20,26,18,.98) 60%, rgba(12,16,11,.98) 100%); border: 3px solid rgba(190,255,50,.8); box-shadow: 0 30px 55px rgba(0,0,0,.65), 0 0 45px rgba(170,255,50,.28), inset 0 2px 0 rgba(255,255,255,.28), inset 0 -20px 40px rgba(0,0,0,.45), inset 0 0 34px rgba(170,255,50,.10); }
#root .sheen { position: absolute; top: -40%; bottom: -40%; width: 140px; left: -240px; transform: rotate(18deg); background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.34), rgba(255,255,255,0)); }
#root .chip { position: absolute; left: 0; right: 0; display: flex; justify-content: center; opacity: 0; }
#root .chip b { background: #bdff32; color: #0a1006; padding: 6px 30px 10px; border-radius: 22px; font-weight: 800; font-size: 64px; white-space: nowrap; box-shadow: 0 20px 40px rgba(0,0,0,.35); }
'''
DOTS = '''const D = V.dur; const dots = document.getElementById("%(c)s-dots");
for (let i = 0; i < 40; i++) { const d = document.createElement("div"); d.className = "dot"; const s = 2 + ((i * 37) % 5); d.style.cssText = `width:${s}px;height:${s}px;left:${(i * 197) % 1080}px;top:${(i * 311) % 1920}px;opacity:${0.25 + ((i * 13) % 6) / 12}`; dots.appendChild(d); tl.fromTo(d, { y: 0 }, { y: -(120 + (i * 29) % 260), duration: D, ease: "none" }, 0); }'''
CHECK = '<svg width="80" height="80" viewBox="0 0 80 80"><path d="M14 42 L33 60 L67 20" fill="none" stroke="#0a1006" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def wrap(cid, vars_, body, script, extra_css=""):
    return f'''<template>
  <html data-composition-variables='{json.dumps(vars_, ensure_ascii=False)}'></html>
  <style>{CSS}{extra_css}</style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920"><div id="{cid}-dots"></div>{body}</div>
  <script>
    const V = window.__hyperframes.getVariables(); const tl = gsap.timeline({{ paused: true }});
    {DOTS.replace("%(c)s", cid)}
    {script}
    window.__timelines["{cid}"] = tl;
  </script>
</template>'''
def var(i, d, lab=None): return {"id": i, "type": "number", "label": lab or i, "default": d}
IMGS = [f"th_{i:02d}" for i in range(27)]
def scroll_html():
    cols = ""
    for c in range(3):
        cards = "".join(f'<div class="card"><img src="assets/{IMGS[(c + 3 * k) % 27]}.jpg"/></div>' for k in list(range(9)) + list(range(9)))
        cols += f'<div class="col" id="sc-c{c}" style="left:{25 + c * 350}px">{cards}</div>'
    body = f'''<div id="sc-wall">{cols}</div><div id="sc-dim"></div>
<div class="glass" id="sc-ch"><img src="assets/ch27.jpg"/><div class="sheen"></div></div>
<div class="numbox glass" id="sc-box"><div class="num" id="sc-num">0</div><div class="lab" id="sc-lab">ВИДЕО</div></div>
<div class="chip" id="sc-plate" style="top:300px"><b>БЕЗ ЛИЦА</b></div>
<div class="chip" id="sc-ser" style="top:300px"><b id="sc-sert"></b></div>'''
    css = '''#root #sc-wall { position: absolute; inset: 0; opacity: 0; } #root .col { position: absolute; top: 0; width: 330px; } #root .card { width: 330px; height: 186px; margin-bottom: 26px; border-radius: 22px; overflow: hidden; border: 3px solid rgba(190,255,50,.7); box-shadow: 0 14px 28px rgba(0,0,0,.55); background: #000; } #root .card img { width: 100%; height: 100%; object-fit: cover; display: block; }
#root #sc-ch { position: absolute; left: 50px; top: 760px; width: 980px; height: 364px; border-radius: 42px; overflow: hidden; opacity: 0; background: #000; } #root #sc-ch img { width: 100%; height: 100%; object-fit: cover; }
#root #sc-dim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(7,9,7,.15) 0%, rgba(7,9,7,.78) 40%, rgba(7,9,7,.15) 100%); opacity: 0; }
#root .numbox { position: absolute; left: 140px; right: 140px; top: 640px; height: 600px; border-radius: 70px; display: none; flex-direction: column; align-items: center; justify-content: center; background: rgba(8,12,7,.82); }
#root .num { font-weight: 800; font-size: 380px; line-height: 1; color: #bdff32; letter-spacing: -10px; text-shadow: 0 0 60px rgba(170,255,50,.45); } #root .lab { font-weight: 800; font-size: 96px; color: #fff; letter-spacing: 6px; }'''
    script = '''const COL = [[470, 0], [610, 300], [540, 120]]; const LOOP = 9 * 212; const ids = ["sc-c0", "sc-c1", "sc-c2"].map(i => document.getElementById(i));
const st = { t: 0 }; const place = () => ids.forEach((e, i) => { const y = -(((COL[i][0] * st.t + COL[i][1]) % LOOP)); e.style.transform = "translateY(" + y + "px)"; }); place();
tl.fromTo("#sc-wall", { opacity: 0 }, { opacity: V.mode === 0 ? 0.3 : 1, duration: 0.2 }, 0);
if (V.mode === 0) {
  tl.fromTo("#sc-ch", { opacity: 0, z: -700, rotationY: 28, rotationX: 10, y: 90 }, { opacity: 1, z: 0, rotationY: -2, rotationX: 2, y: 0, duration: 0.55, ease: "power3.out" }, 0.05);
  tl.fromTo("#sc-ch .sheen", { x: 0 }, { x: 1100, duration: 0.7, ease: "power2.inOut" }, 0.4);
  tl.to("#sc-ch", { opacity: 0, y: -160, scale: 0.9, duration: 0.35, ease: "power2.in" }, V.tN - 0.65);
  tl.to("#sc-wall", { opacity: 1, duration: 0.35 }, V.tN - 0.65);
}
tl.fromTo(st, { t: 0 }, { t: D, duration: D, ease: "none", onUpdate: place }, 0);
if (V.mode === 0) {
  tl.fromTo("#sc-plate", { opacity: 0, scale: 0.6, y: -30 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, V.tP);
  tl.to("#sc-plate", { opacity: 0, y: -40, duration: 0.25 }, V.tP + 1.0);
  tl.fromTo("#sc-dim", { opacity: 0 }, { opacity: 1, duration: 0.3 }, V.tN - 0.3);
  document.getElementById("sc-box").style.display = "flex";
  tl.fromTo("#sc-box", { opacity: 0, scale: 0.7, y: 60 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "back.out(1.8)" }, V.tN - 0.2);
  const n = { v: 0 }; tl.to(n, { v: 35, duration: 0.7, ease: "power2.out", onUpdate() { document.getElementById("sc-num").textContent = String(Math.round(n.v)); } }, V.tN - 0.1);
  tl.fromTo("#sc-num", { scale: 1.15 }, { scale: 1, duration: 0.3, ease: "power2.out" }, V.tN + 0.55);
} else {
  document.getElementById("sc-sert").textContent = "СЕРИИ ПОДРЯД"; tl.fromTo("#sc-ser", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, 0.15);
}'''
    return wrap("scroll", [var("dur", 5.5), var("mode", 0), var("tP", 1.8), var("tN", 3.6)], body, script, css)
def views_html():
    body = '''<div class="ttl" id="vw-ttl"><span>ОДИН ИЗ НИХ НАБРАЛ</span></div>
<div class="glass" id="vw-card"><img src="assets/day_t.jpg"/><div class="sheen"></div></div>
<div class="numrow" id="vw-nr"><div class="num" id="vw-num">0</div><div class="lab">ПРОСМОТРОВ</div></div>'''
    css = '''#root #vw-card { position: absolute; left: 90px; top: 360px; width: 900px; height: 508px; border-radius: 40px; overflow: hidden; opacity: 0; } #root #vw-card img { width: 100%; height: 100%; object-fit: cover; }
#root .numrow { position: absolute; left: 0; right: 0; top: 1000px; text-align: center; opacity: 0; } #root .num { font-weight: 800; font-size: 190px; line-height: 1; color: #bdff32; letter-spacing: -4px; white-space: nowrap; text-shadow: 0 0 60px rgba(170,255,50,.45); } #root .lab { font-weight: 800; font-size: 96px; color: #fff; letter-spacing: 6px; margin-top: 10px; }'''
    script = '''tl.fromTo("#vw-ttl", { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }, 0);
tl.fromTo("#vw-card", { opacity: 0, z: -700, rotationY: 30, rotationX: 12, y: 80 }, { opacity: 1, z: 0, rotationY: -3, rotationX: 2, y: 0, duration: 0.55, ease: "power3.out" }, 0.05);
tl.fromTo("#vw-card .sheen", { x: 0 }, { x: 1100, duration: 0.7, ease: "power2.inOut" }, 0.45);
tl.fromTo("#vw-nr", { opacity: 0, y: 50, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, V.tN - 0.1);
const n = { v: 0 }; tl.to(n, { v: 5000000, duration: Math.max(0.6, D - V.tN - 0.3), ease: "power2.out", onUpdate() { document.getElementById("vw-num").textContent = Math.round(n.v).toLocaleString("ru-RU").replace(/\\u00a0| /g, " "); } }, V.tN);'''
    return wrap("views", [var("dur", 3), var("tN", 0.8)], body, script, css)
def calendar_html():
    cards = [("🍽", "ЗАКОНЧИЛАСЬ ЕДА", "ДЕНЬ 1"), ("🚪", "СЛОМАЛАСЬ ДВЕРЬ", "ДЕНЬ 7"), ("✊", "КТО-ТО СТУЧИТСЯ", "ДЕНЬ 30")]
    svg = ['<svg viewBox="0 0 120 120" width="120" height="120" fill="none" stroke="#bdff32" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><circle cx="60" cy="64" r="38"/><circle cx="60" cy="64" r="20"/><path d="M14 20 L14 52 M22 20 L22 52 M30 20 L30 52 M14 36 L30 36 M14 52 L30 52 M18 52 L18 98 M26 52 L26 98 M104 20 L104 98 M104 20 Q86 40 98 58" /></svg>',
           '<svg viewBox="0 0 120 120" width="120" height="120" fill="none" stroke="#bdff32" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><rect x="28" y="12" width="64" height="98" rx="6"/><path d="M28 12 L60 40 L50 62 L68 80 L56 110"/><circle cx="80" cy="64" r="4" fill="#bdff32"/></svg>',
           '<svg viewBox="0 0 120 120" width="120" height="120" fill="none" stroke="#bdff32" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"><path d="M40 70 L40 34 Q40 24 50 24 Q60 24 60 34 L60 52 L60 28 Q60 18 70 18 Q80 18 80 28 L80 56 L80 38 Q80 30 88 30 Q96 30 96 40 L96 82 Q96 108 66 108 Q46 108 36 90 L22 66 Q18 58 26 56 Q34 54 40 62"/><path d="M8 40 L16 44 M10 22 L20 30 M12 58 L20 56"/></svg>']
    body = '<div class="ttl" id="cal-ttl"><span>КАЖДЫЙ ДЕНЬ —</span><b>НОВАЯ ПРОБЛЕМА</b></div><div id="cal-steps"><div class="stp" id="cal-s0">ДЕНЬ 1</div><div class="arr">→</div><div class="stp" id="cal-s1">ДЕНЬ 7</div><div class="arr">→</div><div class="stp" id="cal-s2">ДЕНЬ 30</div></div>'
    for i, (e, t, d) in enumerate(cards):
        body += f'<div class="cd glass" id="cal-c{i}" style="top:{620 + i * 330}px"><div class="ico">{svg[i]}</div><div class="ct">{t}</div><div class="cs">{d}</div><div class="sheen"></div></div>'
    css = '''#root #cal-steps { position: absolute; left: 0; right: 0; top: 480px; display: flex; justify-content: center; align-items: center; gap: 22px; } #root .stp { padding: 12px 30px 14px; border-radius: 40px; font-weight: 800; font-size: 46px; color: rgba(255,255,255,.55); border: 3px solid rgba(190,255,50,.35); background: rgba(14,20,12,.8); white-space: nowrap; } #root .stp.on { color: #0a1006; background: #bdff32; border-color: #bdff32; } #root .arr { font-weight: 800; font-size: 54px; color: #bdff32; }
#root .cd { position: absolute; left: 90px; width: 900px; height: 280px; border-radius: 52px; overflow: hidden; opacity: 0; transform-style: preserve-3d; } #root .ico { position: absolute; left: 50px; top: 78px; width: 124px; height: 124px; } #root .ct { position: absolute; left: 220px; top: 60px; font-weight: 800; font-size: 62px; color: #fff; white-space: nowrap; } #root .cs { position: absolute; left: 222px; top: 160px; font-weight: 800; font-size: 44px; color: #bdff32; letter-spacing: 3px; }'''
    script = '''tl.fromTo("#cal-ttl", { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }, 0);
tl.fromTo("#cal-steps", { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.3 }, 0.15);
const T = [V.t0, V.t1, V.t2];
T.forEach((t0, k) => {
  tl.fromTo("#cal-c" + k, { opacity: 0, z: -600, rotationY: k % 2 ? -26 : 26, rotationX: 12, y: 80 }, { opacity: 1, z: 0, rotationY: k % 2 ? 3 : -3, rotationX: 3, y: 0, duration: 0.45, ease: "power3.out" }, t0);
  tl.fromTo("#cal-c" + k + " .sheen", { x: 0 }, { x: 1200, duration: 0.65, ease: "power2.inOut" }, t0 + 0.25);
  tl.call(() => document.getElementById("cal-s" + k).classList.add("on"), null, t0);
  tl.call(() => document.getElementById("cal-s" + k).classList.remove("on"), null, k < 2 ? T[k + 1] : D + 5);
});'''
    return wrap("calendar", [var("dur", 6), var("t0", 1.5), var("t1", 2.7), var("t2", 4)], body, script, css)
def split_html():
    body = '''<div class="ttl" id="sp-ttl"><span>НА ПРЕВЬЮ ВСЕГДА</span><b>ОДНО И ТО ЖЕ</b></div>
<div id="sp-wrap"><div class="half glass" id="sp-l"><div class="im" style="background-position: 0 0"></div></div><div class="half glass" id="sp-r"><div class="im" style="background-position: 100% 0"></div></div></div>
<div class="lbl" id="sp-ll"><b>ДЕНЬ 1</b></div><div class="lbl" id="sp-rl"><b>ДЕНЬ 30</b></div>
<div class="chip" id="sp-q" style="top:1480px"><b>ЧТО БЫЛО МЕЖДУ НИМИ?</b></div>'''
    css = '''#root #sp-wrap { position: absolute; left: 60px; top: 480px; width: 960px; height: 541px; } #root .half { position: absolute; top: 0; width: 474px; height: 541px; overflow: hidden; border-radius: 34px; opacity: 0; } #root #sp-l { left: 0; } #root #sp-r { right: 0; } #root .half .im { position: absolute; top: 0; height: 541px; width: 960px; background-image: url(assets/day_t.jpg); background-size: 960px 541px; } #root #sp-r .im { left: -486px; } #root #sp-l .im { left: 0; }
#root .lbl { position: absolute; top: 1090px; width: 480px; text-align: center; opacity: 0; } #root #sp-ll { left: 60px; } #root #sp-rl { right: 60px; } #root .lbl b { display: inline-block; white-space: nowrap; font-weight: 800; font-size: 76px; color: #0a1006; background: #bdff32; padding: 6px 34px 12px; border-radius: 26px; box-shadow: 0 20px 40px rgba(0,0,0,.4); }'''
    script = '''tl.fromTo("#sp-ttl", { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }, 0);
tl.fromTo("#sp-l", { opacity: 0, x: 0 }, { opacity: 1, duration: 0.01 }, 0.1); tl.fromTo("#sp-r", { opacity: 0, x: 0 }, { opacity: 1, duration: 0.01 }, 0.1);
tl.fromTo("#sp-wrap", { opacity: 0, z: -700, rotationX: 14, y: 80 }, { opacity: 1, z: 0, rotationX: 2, y: 0, duration: 0.55, ease: "power3.out" }, 0.1);
tl.to("#sp-l", { x: -12, rotation: -2, duration: 0.4, ease: "power2.out" }, V.tL - 0.2); tl.to("#sp-r", { x: 12, rotation: 2, duration: 0.4, ease: "power2.out" }, V.tL - 0.2);
tl.fromTo("#sp-ll", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, V.tL);
tl.fromTo("#sp-rl", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, V.tR);
tl.to("#sp-l", { x: -60, rotation: -4, duration: 0.5, ease: "power2.inOut" }, V.tQ - 0.2); tl.to("#sp-r", { x: 60, rotation: 4, duration: 0.5, ease: "power2.inOut" }, V.tQ - 0.2);
tl.fromTo("#sp-q", { opacity: 0, scale: 0.7, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.4, ease: "back.out(2)" }, V.tQ);'''
    return wrap("split", [var("dur", 9), var("tL", 2.5), var("tR", 4), var("tQ", 7)], body, script, css)
def channel_html():
    body = '''<div class="ttl" id="ch-ttl"><span>КАНАЛ УЖЕ СОБРАЛ</span></div>
<div class="glass" id="ch-card"><img src="assets/ch27.jpg"/><div class="sheen"></div></div>
<div class="numrow" id="ch-nr"><div class="num" id="ch-num">0</div><div class="lab">ПОДПИСЧИКОВ</div></div>'''
    css = '''#root #ch-card { position: absolute; left: 60px; top: 470px; width: 960px; height: 356px; border-radius: 40px; overflow: hidden; opacity: 0; background: #000; } #root #ch-card img { width: 100%; height: 100%; object-fit: cover; }
#root .numrow { position: absolute; left: 0; right: 0; top: 960px; text-align: center; opacity: 0; } #root .num { font-weight: 800; font-size: 300px; line-height: 1; color: #bdff32; letter-spacing: -8px; text-shadow: 0 0 60px rgba(170,255,50,.45); } #root .lab { font-weight: 800; font-size: 90px; color: #fff; letter-spacing: 6px; }'''
    script = '''tl.fromTo("#ch-ttl", { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }, 0);
tl.fromTo("#ch-card", { opacity: 0, z: -700, rotationY: -26, rotationX: 10, y: 80 }, { opacity: 1, z: 0, rotationY: 2, rotationX: 2, y: 0, duration: 0.55, ease: "power3.out" }, 0.05);
tl.fromTo("#ch-card .sheen", { x: 0 }, { x: 1100, duration: 0.7, ease: "power2.inOut" }, 0.4);
tl.fromTo("#ch-nr", { opacity: 0, y: 50, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, V.tN - 0.1);
const n = { v: 0 }; tl.to(n, { v: 75, duration: Math.max(0.5, D - V.tN - 0.4), ease: "power2.out", onUpdate() { document.getElementById("ch-num").textContent = Math.round(n.v) + " тыс."; } }, V.tN);'''
    return wrap("channel27", [var("dur", 3), var("tN", 0.6)], body, script, css)
def fvlogo_html():
    body = '''<div class="logo" id="fl-logo"><img src="assets/fv_logo.png"/></div><div class="nm" id="fl-nm">Forge Vision</div>
<div class="chip" id="fl-c1" style="top:1010px"><b>ЦЕЛАЯ СТУДИЯ</b></div><div class="chip" id="fl-c2" style="top:1130px"><b>В ОДНОЙ ПРОГРАММЕ</b></div>'''
    css = '''#root .logo { position: absolute; left: 330px; top: 480px; width: 420px; height: 420px; opacity: 0; filter: drop-shadow(0 0 40px rgba(190,255,50,.35)); } #root .logo img { width: 100%; height: 100%; } #root .nm { position: absolute; left: 0; right: 0; top: 870px; text-align: center; font-weight: 800; font-size: 96px; color: #fff; opacity: 0; }'''
    script = '''tl.fromTo("#fl-logo", { opacity: 0, z: -800, rotationY: 60, scale: 0.8 }, { opacity: 1, z: 0, rotationY: 0, scale: 1, duration: 0.7, ease: "power3.out" }, V.tL);
tl.to("#fl-logo", { y: -10, duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: 4 }, V.tL + 0.7);
tl.fromTo("#fl-nm", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }, V.tL + 0.3);
tl.fromTo("#fl-c1", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, V.tC);
tl.fromTo("#fl-c2", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, V.tC + 0.35);'''
    return wrap("fvlogo", [var("dur", 5), var("tL", 0.05), var("tC", 2.5)], body, script, css)
def stepintro_html():
    body = '''<div class="orb" id="si-orb"><div class="ring" id="si-ring"></div><div class="no" id="si-no">1</div></div>
<div class="glass" id="si-card"><div class="icw"><img id="si-i1" src="assets/logo_youtube.jpg"/><img id="si-i2" src="assets/ic_gpt.jpg"/><img id="si-i3" src="assets/fv_logo.png"/></div>
<div class="tx"><div class="st">ШАГ <span id="si-n">1</span></div><div class="tt" data-var-text="title"></div></div><div class="sheen"></div></div>
<div class="chip" id="si-sub" style="top:1350px"><b data-var-text="sub"></b></div>'''
    css = '''#root .orb { position: absolute; left: 330px; top: 330px; width: 420px; height: 420px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #e6ff7a, #8fe010 70%); display: flex; align-items: center; justify-content: center; box-shadow: 0 0 90px rgba(190,255,50,.55), inset 0 -20px 40px rgba(0,0,0,.18); opacity: 0; }
#root .orb .no { font-weight: 800; font-size: 270px; color: #0a1006; line-height: 1; } #root .orb .ring { position: absolute; inset: -14px; border-radius: 50%; border: 6px solid rgba(190,255,50,.8); opacity: 0; }
#root #si-card { position: absolute; left: 90px; top: 870px; width: 900px; height: 360px; border-radius: 56px; overflow: hidden; opacity: 0; transform-style: preserve-3d; }
#root .icw { position: absolute; left: 50px; top: 80px; width: 200px; height: 200px; } #root .icw img { position: absolute; inset: 0; width: 200px; height: 200px; border-radius: 48px; object-fit: cover; display: none; }
#root .tx { position: absolute; left: 300px; top: 0; bottom: 0; right: 30px; display: flex; flex-direction: column; justify-content: center; gap: 12px; } #root .st { font-weight: 800; font-size: 44px; color: #bdff32; letter-spacing: 4px; } #root .tt { font-weight: 800; font-size: 64px; color: #fff; line-height: 1.05; }'''
    script = '''document.getElementById("si-no").textContent = V.n; document.getElementById("si-n").textContent = V.n; document.getElementById("si-i" + V.n).style.display = "block";
tl.fromTo("#si-orb", { opacity: 0, scale: 0.2, rotation: -40 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.55, ease: "back.out(1.8)" }, 0.02);
tl.fromTo("#si-ring", { opacity: 0.9, scale: 0.9 }, { opacity: 0, scale: 1.5, duration: 0.8, ease: "power2.out" }, 0.4);
tl.to("#si-orb", { y: -14, duration: 1.4, ease: "sine.inOut", yoyo: true, repeat: 3 }, 0.6);
tl.fromTo("#si-card", { opacity: 0, z: -600, rotationY: 28, rotationX: 10, y: 90 }, { opacity: 1, z: 0, rotationY: -3, rotationX: 3, y: 0, duration: 0.5, ease: "power3.out" }, 0.3);
tl.fromTo("#si-card .sheen", { x: 0 }, { x: 1100, duration: 0.7, ease: "power2.inOut" }, 0.65);
tl.fromTo("#si-sub", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, 0.9);'''
    return wrap("stepintro", [var("dur", 3), var("n", 1), {"id": "title", "type": "string", "label": "title", "default": ""}, {"id": "sub", "type": "string", "label": "sub", "default": ""}], body, script, css)
def viral_html():
    V6 = ["4,7 МЛН", "1,4 МЛН", "708 ТЫС", "561 ТЫС", "426 ТЫС", "396 ТЫС"]
    body = "".join(f'<div class="vc" id="vc{i}" style="left:{40 + (i % 2) * 510}px;top:{430 + (i // 2) * 410}px"><div class="vim"><img src="assets/vir{i + 1}.jpg"/></div><div class="vb" id="vb{i}">▷ {V6[i]}</div></div>' for i in range(6))
    body += '<div class="ttl2" id="vr-t">ВИРУСНЫЕ РОЛИКИ</div>'
    css = '''#root .ttl2 { position: absolute; left: 0; right: 0; top: 360px; text-align: center; font-weight: 800; font-size: 54px; color: #bdff32; letter-spacing: 4px; opacity: 0; }
#root .vc { position: absolute; width: 500px; opacity: 0; transform-style: preserve-3d; } #root .vim { width: 500px; height: 384px; border-radius: 30px; overflow: hidden; border: 3px solid rgba(190,255,50,.75); box-shadow: 0 26px 50px rgba(0,0,0,.65), 0 0 36px rgba(170,255,50,.25); background: #000; } #root .vim img { width: 100%; height: 100%; object-fit: cover; display: block; }
#root .vb { position: absolute; right: 14px; bottom: -26px; padding: 8px 26px 12px; border-radius: 22px; background: #bdff32; color: #0a1006; font-weight: 800; font-size: 56px; white-space: nowrap; box-shadow: 0 16px 34px rgba(0,0,0,.5), 0 0 30px rgba(190,255,50,.5); transform-origin: 100% 100%; opacity: 0; }'''
    script = '''tl.fromTo("#vr-t", { opacity: 0, y: -20 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }, 0);
for (let i = 0; i < 6; i++) {
  const t0 = 0.05 + i * 0.28;
  tl.fromTo("#vc" + i, { opacity: 0, y: 900, rotation: i % 2 ? 6 : -6, scale: 0.9 }, { opacity: 1, y: 0, rotation: 0, scale: 1, duration: 0.55, ease: "power3.out" }, t0);
  tl.fromTo("#vb" + i, { opacity: 0, scale: 0.3 }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2.4)" }, t0 + 0.5);
  tl.to("#vb" + i, { scale: 1.18, duration: 0.2, yoyo: true, repeat: 1, ease: "sine.inOut" }, V.tA + i * 0.22);
}
'''
    return wrap("viral", [var("dur", 3.6), var("tA", 2.2)], body, script, css)
def income_html():
    body = '''<div class="ttl" id="in-ttl"><span>ТАКИЕ ДЕНЬГИ</span></div>
<div class="glass" id="in-card"><img src="assets/inc28.jpg"/><div class="sheen"></div></div>
<div class="numrow" id="in-nr"><div class="lab">РАСЧЁТНЫЙ ДОХОД</div><div class="num" id="in-num">$0</div></div>'''
    css = '''#root #in-card { position: absolute; left: 50px; top: 400px; width: 980px; height: 405px; border-radius: 40px; overflow: hidden; opacity: 0; background: #000; } #root #in-card img { width: 100%; height: 100%; object-fit: cover; }
#root .numrow { position: absolute; left: 0; right: 0; top: 930px; text-align: center; opacity: 0; } #root .lab { font-weight: 800; font-size: 70px; color: #fff; letter-spacing: 5px; } #root .num { font-weight: 800; font-size: 178px; line-height: 1.1; color: #bdff32; letter-spacing: -4px; white-space: nowrap; text-shadow: 0 0 60px rgba(170,255,50,.45); }'''
    script = '''tl.fromTo("#in-ttl", { opacity: 0, y: -30 }, { opacity: 1, y: 0, duration: 0.3, ease: "back.out(1.6)" }, 0);
tl.fromTo("#in-card", { opacity: 0, z: -700, rotationY: 26, rotationX: 10, y: 80 }, { opacity: 1, z: 0, rotationY: -2, rotationX: 2, y: 0, duration: 0.55, ease: "power3.out" }, 0.05);
tl.fromTo("#in-card .sheen", { x: 0 }, { x: 1100, duration: 0.7, ease: "power2.inOut" }, 0.4);
tl.fromTo("#in-nr", { opacity: 0, y: 50, scale: 0.8 }, { opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }, V.tN - 0.1);
const n = { v: 0 }; tl.to(n, { v: 3428.76, duration: Math.max(0.6, D - V.tN - 0.2), ease: "power2.out", onUpdate() { document.getElementById("in-num").textContent = "$" + n.v.toFixed(2).replace(".", ",").replace(/\\B(?=(\\d{3})+(?!\\d))/g, " "); } }, V.tN);'''
    return wrap("income", [var("dur", 4.3), var("tN", 1.0)], body, script, css)
def feat4_html():
    labs = ["КАРТИНКА", "ОЗВУЧКА", "СУБТИТРЫ", "МОНТАЖ"]
    body = "".join(f'<div class="ft glass" id="ft-{i}" style="left:{70 + (i % 2) * 470}px;top:{690 + (i // 2) * 270}px"><div class="ck"><svg width="60" height="60" viewBox="0 0 80 80"><path d="M14 42 L33 60 L67 20" fill="none" stroke="#0a1006" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></svg></div><div class="lb">{labs[i]}</div><div class="sheen"></div></div>' for i in range(4))
    css = '''#root .ft { position: absolute; width: 440px; height: 220px; border-radius: 44px; overflow: hidden; opacity: 0; transform-style: preserve-3d; } #root .ck { position: absolute; left: 36px; top: 70px; width: 80px; height: 80px; border-radius: 24px; background: #bdff32; display: flex; align-items: center; justify-content: center; } #root .lb { position: absolute; left: 140px; top: 0; bottom: 0; display: flex; align-items: center; font-weight: 800; font-size: 50px; color: #fff; white-space: nowrap; }'''
    script = '''[V.t1, V.t2, V.t3, V.t4].forEach((t0, k) => {
  tl.fromTo("#ft-" + k, { opacity: 0, z: -600, rotationY: k % 2 ? -28 : 28, rotationX: 12, y: 70 }, { opacity: 1, z: 0, rotationY: k % 2 ? 3 : -3, rotationX: 3, y: 0, duration: 0.45, ease: "power3.out" }, t0);
  tl.fromTo("#ft-" + k + " .sheen", { x: 0 }, { x: 800, duration: 0.6, ease: "power2.inOut" }, t0 + 0.25);
});'''
    return wrap("feat4", [var("dur", 4), var("t1", 0.1), var("t2", 0.8), var("t3", 1.5), var("t4", 2.5)], body, script, css)
GEN = {"viral": viral_html, "stepintro": stepintro_html, "income": income_html, "feat4": feat4_html, "scroll": scroll_html, "views": views_html, "calendar": calendar_html, "split": split_html, "channel27": channel_html, "fvlogo": fvlogo_html}
def index(cid, dur, v):
    return f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#080a08}}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1080" data-height="1920" data-fps="25">
<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-width="1080" data-height="1920" data-variable-values='{json.dumps(v, ensure_ascii=False)}'></div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
r_ = lambda n, k: W[n][k]
S3 = {1: ("ЧТО ЗАЛЕТАЕТ", "смотрим, что собирает миллионы"), 2: ("ИДЕЯ И СЦЕНАРИЙ", "нужен текст для ролика"), 3: ("ГОТОВЫЙ РОЛИК", "превращаем сценарий в видео")}
jobs = [
 ("income", "f29_income", "income", {"dur": SC["income"]["dur"], "tN": max(0.6, W["income"]["16"] - 0.15)}),
 ("s1", "f29_s1", "stepintro", {"dur": SC["s1"]["dur"], "n": 1, "title": S3[1][0], "sub": S3[1][1]}),
 ("viral", "f29_viral", "viral", {"dur": SC["viral"]["dur"], "tA": max(1.9, SC["viral"]["dur"] - 1.6)}),
 ("s2", "f29_s2", "stepintro", {"dur": SC["s2"]["dur"], "n": 2, "title": S3[2][0], "sub": S3[2][1]}),
 ("s3", "f29_s3", "stepintro", {"dur": SC["s3"]["dur"], "n": 3, "title": S3[3][0], "sub": S3[3][1]}),
 ("logo", "f29_logo", "fvlogo", {"dur": SC["logo"]["dur"], "tL": max(0.05, W["logo"]["58"] - 0.1), "tC": max(0.5, W["logo"]["61"] - 0.1)}),
 ("feat", "f29_feat", "feat4", {"dur": SC["feat"]["dur"], "t1": max(0.05, W["feat"]["65"] - 0.1), "t2": max(0.4, W["feat"]["66"] - 0.1), "t3": max(0.8, W["feat"]["67"] - 0.1), "t4": max(1.2, W["feat"]["69"] - 0.1)}),
]
only = sys.argv[1:]
for sname, oname, comp, v in jobs:
    if only and sname not in only: continue
    if comp in GEN: open(f"{P}/compositions/{comp}.html", "w", encoding="utf-8").write(GEN[comp]())
    dur = SC[sname]["dur"]
    open(f"{P}/index.html", "w", encoding="utf-8").write(index(comp, dur, v))
    os.makedirs(f"{P}/out", exist_ok=True)
    r = subprocess.run(["node", CLI, "render", "--output", f"{P}/out/{oname}.mp4", "--fps", "25", "--quality", "delivery", "--quiet"], cwd=P, capture_output=True, text=True, timeout=900)
    print(sname, "ok" if r.returncode == 0 else "FAIL", (r.stdout + r.stderr)[-500:] if r.returncode else "")
