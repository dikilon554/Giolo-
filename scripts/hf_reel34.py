#!/usr/bin/env python3
"""Сцены рилса 30 (ролик из текста) на HyperFrames. Формат конкурента: чёрный кадр, моушн в полосе 1080×1060 (y 330–1390). Длины/слова из hf_reel23/plan34.json."""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = f"{ROOT}/hf_reel23"
CLI = f"{ROOT}/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
plan = json.load(open(f"{P}/plan34.json")); SC = plan["scenes"]; W = plan["words"]
CSS = '''
@font-face { font-family: "MnpX"; src: url("assets/fonts/Manrope_800ExtraBold.ttf"); font-weight: 800; }
@font-face { font-family: "MnpX"; src: url("assets/fonts/Manrope_600SemiBold.ttf"); font-weight: 600; }
#root { position: absolute; inset: 0; overflow: hidden; font-family: "MnpX", sans-serif; background: radial-gradient(circle at 50% 45%, #1d4710 0%, #0e1b0a 58%, #070a06 100%); }
#root .band { position: absolute; left: 0; top: 430px; width: 1080px; height: 1060px; overflow: visible; background: none; perspective: 1500px; }
#root .dot { position: absolute; border-radius: 50%; background: #b6ff3c; filter: blur(1.2px); }
#root .glass { background: linear-gradient(150deg, rgba(52,64,44,.96) 0%, rgba(20,26,18,.98) 60%, rgba(12,16,11,.98) 100%); border: 3px solid rgba(190,255,50,.8); box-shadow: 0 30px 55px rgba(0,0,0,.65), 0 0 45px rgba(170,255,50,.28), inset 0 2px 0 rgba(255,255,255,.28), inset 0 -20px 40px rgba(0,0,0,.45), inset 0 0 34px rgba(170,255,50,.10); }
#root .sheen { position: absolute; top: -40%; bottom: -40%; width: 140px; left: -240px; transform: rotate(18deg); background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.34), rgba(255,255,255,0)); }
#root .abs { position: absolute; opacity: 0; transform-style: preserve-3d; }
#root .chip { position: absolute; left: 0; right: 0; display: flex; justify-content: center; opacity: 0; }
#root .chip b { background: #bdff32; color: #0a1006; padding: 6px 30px 10px; border-radius: 22px; font-weight: 800; font-size: 50px; white-space: nowrap; box-shadow: 0 20px 40px rgba(0,0,0,.35); }
#root .big { font-weight: 800; color: #bdff32; text-shadow: 0 0 50px rgba(170,255,50,.4); white-space: nowrap; }
#root .cap { font-weight: 800; color: #fff; }

#root .glass { background: linear-gradient(155deg, rgba(92,112,72,.98) 0%, rgba(32,42,27,.99) 40%, rgba(14,20,12,.99) 100%); box-shadow: 0 1px 0 #5f8f2c, 0 2px 0 #4f7a25, 0 3px 0 #416620, 0 4px 0 #35541b, 0 5px 0 #2b4516, 0 6px 0 #223711, 0 7px 0 #1a2b0d, 0 8px 0 #121f09, 0 36px 60px rgba(0,0,0,.7), 0 0 54px rgba(170,255,50,.3), inset 0 2px 0 rgba(255,255,255,.42), inset 0 -24px 40px rgba(0,0,0,.45), inset 0 0 40px rgba(170,255,50,.12); }
#root .glass::before { content: ""; position: absolute; inset: 0; border-radius: inherit; background: linear-gradient(115deg, rgba(255,255,255,.24) 0%, rgba(255,255,255,0) 38%); pointer-events: none; z-index: 3; }
#root .chip b { box-shadow: 0 1px 0 #8fcc20, 0 2px 0 #7ab81a, 0 3px 0 #67a015, 0 4px 0 #558811, 0 5px 0 #44700d, 0 6px 0 #355809, 0 22px 36px rgba(0,0,0,.55), 0 0 40px rgba(190,255,50,.42), inset 0 2px 0 rgba(255,255,255,.55); }
'''
DOTS = '''const D = V.dur; const dots = document.getElementById("%(c)s-dots");
for (let i = 0; i < 34; i++) { const d = document.createElement("div"); d.className = "dot"; const s = 2 + ((i * 37) % 5); d.style.cssText = `width:${s}px;height:${s}px;left:${(i * 197) % 1080}px;top:${(i * 311) % 1060}px;opacity:${0.25 + ((i * 13) % 6) / 12}`; dots.appendChild(d); tl.fromTo(d, { y: 0 }, { y: -(120 + (i * 29) % 260), duration: D, ease: "none" }, 0); }'''
def var(i, d): return {"id": i, "type": "number", "label": i, "default": d}
def wrap(cid, vars_, body, script, extra_css=""):
    return f'''<template>
  <html data-composition-variables='{json.dumps(vars_, ensure_ascii=False)}'></html>
  <style>{CSS}{extra_css}</style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920"><div class="band"><div id="{cid}-dots"></div>{body}</div></div>
  <script>
    const V = window.__hyperframes.getVariables(); const tl = gsap.timeline({{ paused: true }});
    {DOTS.replace("%(c)s", cid)}
    {script}
    tl.fromTo(".band", {{ rotationY: -2.5, rotationX: 1.5, transformOrigin: "50% 50%" }}, {{ rotationY: 2.5, rotationX: -1.5, duration: D, ease: "sine.inOut" }}, 0);
    window.__timelines["{cid}"] = tl;
  </script>
</template>'''
DRAW = lambda sel, t, dur: f'(() => {{ const e = document.querySelector("{sel}"); const o = {{ v: 0 }}; tl.fromTo(o, {{ v: 0 }}, {{ v: 1, duration: {dur}, ease: "power2.out", onUpdate() {{ e.style.strokeDashoffset = String(1 - o.v); }} }}, {t}); }})();'
POP = lambda sel, t, extra="": f'tl.fromTo("{sel}", {{ opacity: 0, z: -600, rotationY: 26, rotationX: 10, y: 90 }}, {{ opacity: 1, z: 0, rotationY: -2, rotationX: 2, y: 0, duration: 0.5, ease: "power3.out" }}, {t});'
SHEEN = lambda sel, t: f'tl.fromTo("{sel} .sheen", {{ x: 0 }}, {{ x: 1200, duration: 0.65, ease: "power2.inOut" }}, {t});'
CHIP = lambda sel, t: f'tl.fromTo("{sel}", {{ opacity: 0, scale: 0.6, y: 40 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }}, {t});'

def yt_html():
    body = '''<div class="abs glass" id="yt-win" style="left:70px;top:40px;width:940px;height:150px;border-radius:40px;overflow:hidden"><img src="assets/logo_youtube.jpg" style="position:absolute;left:30px;top:28px;width:94px;height:94px;border-radius:24px"/><div style="position:absolute;left:150px;top:36px;font-weight:800;font-size:64px;color:#fff;line-height:78px">YouTube</div><div style="position:absolute;right:30px;top:35px;width:300px;height:80px;border-radius:40px;background:rgba(255,255,255,.1);border:2px solid rgba(255,255,255,.25)"></div><div class="sheen"></div></div>
<div class="abs glass" id="yt-r0" style="left:70px;top:230px;width:940px;height:220px;border-radius:34px;overflow:hidden"><img src="assets/vir1.jpg" style="position:absolute;left:14px;top:14px;width:330px;height:192px;border-radius:22px;object-fit:cover"/><div class="big" style="position:absolute;left:370px;top:56px;font-size:70px">4,7 МЛН</div><div class="cap" style="position:absolute;left:372px;top:140px;font-size:38px;color:#a8c27d">просмотров</div></div>
<div class="abs glass" id="yt-r1" style="left:70px;top:480px;width:940px;height:220px;border-radius:34px;overflow:hidden"><img src="assets/vir2.jpg" style="position:absolute;left:14px;top:14px;width:330px;height:192px;border-radius:22px;object-fit:cover"/><div class="big" style="position:absolute;left:370px;top:56px;font-size:70px">1,4 МЛН</div><div class="cap" style="position:absolute;left:372px;top:140px;font-size:38px;color:#a8c27d">просмотров</div></div>
<div class="abs glass" id="yt-r2" style="left:70px;top:730px;width:940px;height:220px;border-radius:34px;overflow:hidden"><img src="assets/vir3.jpg" style="position:absolute;left:14px;top:14px;width:330px;height:192px;border-radius:22px;object-fit:cover"/><div class="big" style="position:absolute;left:370px;top:56px;font-size:70px">708 ТЫС</div><div class="cap" style="position:absolute;left:372px;top:140px;font-size:38px;color:#a8c27d">просмотров</div></div>
<div class="abs glass" id="yt-big" style="left:90px;top:30px;width:900px;height:1000px;border-radius:46px;overflow:hidden"><img src="assets/ab_thumb.jpg" style="position:absolute;left:30px;top:30px;width:520px;height:876px;border-radius:30px;object-fit:cover"/><div style="position:absolute;left:570px;top:60px;width:320px"><div class="cap" style="font-size:44px;color:#a8c27d;line-height:1.2">вирусное видео</div></div><div class="big" id="yt-num" style="position:absolute;left:570px;top:380px;font-size:52px;line-height:1.05">0</div><div class="cap" style="position:absolute;left:570px;top:470px;font-size:42px">просмотров</div><div class="sheen"></div></div>'''
    script = f'''{POP("#yt-win", "V.t32")}{SHEEN("#yt-win", "V.t32 + 0.3")}
for (let i = 0; i < 3; i++) tl.fromTo("#yt-r" + i, {{ opacity: 0, y: 700, rotation: i % 2 ? 4 : -4 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.5, ease: "power3.out" }}, V.t36 + i * 0.22);
const tC = Math.max(V.t36 + 1.1, V.t42 - 0.6);
tl.to("#yt-win, #yt-r0, #yt-r1, #yt-r2", {{ opacity: 0, y: -80, duration: 0.3, ease: "power2.in" }}, tC);
tl.fromTo("#yt-big", {{ opacity: 0, z: -600, rotationY: -26, rotationX: 10, y: 80 }}, {{ opacity: 1, z: 0, rotationY: 2, rotationX: 2, y: 0, duration: 0.5, ease: "power3.out" }}, tC + 0.15);
{SHEEN("#yt-big", "tC + 0.5")}
const n = {{ v: 0 }}; tl.to(n, {{ v: 30451911, duration: Math.max(0.6, D - V.t42 - 0.1), ease: "power2.out", onUpdate() {{ document.getElementById("yt-num").textContent = Math.round(n.v).toLocaleString("ru-RU").replace(/\\u00a0| /g, " "); }} }}, V.t42);'''
    return wrap("yt", [var("dur", 6), var("t32", 0.1), var("t36", 1.2), var("t42", 3.4)], body, script)
def pay_html(cid="pay"):
    body = '''<div class="abs" id="pay-t" style="left:0;right:0;top:70px;text-align:center"><div class="cap" style="font-size:60px">СКОЛЬКО ПЛАТИТ</div><div style="display:inline-block;margin-top:12px;background:#bdff32;color:#0a1006;font-weight:800;font-size:84px;padding:6px 36px 12px;border-radius:24px">YOUTUBE</div></div>
<div class="abs glass" id="pay-c" style="left:70px;top:380px;width:940px;height:560px;border-radius:56px;overflow:hidden"><div class="cap" style="position:absolute;left:0;right:0;top:44px;text-align:center;font-size:48px;color:#a8c27d">ЗА 1 000 000 ПРОСМОТРОВ</div><div style="position:absolute;left:0;right:0;top:140px;text-align:center"><span class="cap" style="font-size:60px;color:#a8c27d">от </span><span class="big" id="pay-a" style="font-size:150px">$0</span></div><div style="position:absolute;left:0;right:0;top:330px;text-align:center"><span class="cap" style="font-size:60px;color:#a8c27d">до </span><span class="big" id="pay-b" style="font-size:150px">$0</span></div><div class="sheen"></div></div>'''
    script = f'''tl.fromTo("#pay-t", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)" }}, V.t47 - 0.4 > 0 ? 0.05 : 0.05);
{POP("#pay-c", "Math.max(0.2, V.t49 - 0.9)")}{SHEEN("#pay-c", "Math.max(0.5, V.t49 - 0.5)")}
const a = {{ v: 0 }}, b = {{ v: 0 }}; const fa = (x) => "$" + Math.round(x).toLocaleString("ru-RU").replace(/\\u00a0| /g, " ");
tl.to(a, {{ v: 1000, duration: 0.9, ease: "power2.out", onUpdate() {{ document.getElementById("pay-a").textContent = fa(a.v); }} }}, V.t49);
tl.to(b, {{ v: 15000, duration: 1.1, ease: "power2.out", onUpdate() {{ document.getElementById("pay-b").textContent = fa(b.v) + "+"; }} }}, V.t49 + 0.2);'''
    return wrap("pay", [var("dur", 4), var("t47", 0.5), var("t49", 1.8)], body, script)
def gpt_html():
    body = '''<div class="abs glass" id="gp-w" style="left:50px;top:30px;width:980px;height:1000px;border-radius:50px;overflow:hidden">
<img src="assets/ic_gpt.jpg" style="position:absolute;left:36px;top:30px;width:96px;height:96px;border-radius:26px"/><div class="cap" style="position:absolute;left:156px;top:40px;font-size:62px">ChatGPT</div>
<div id="gp-u" style="position:absolute;right:36px;top:170px;width:700px;border-radius:36px;background:#2b4f9e;padding:26px 32px"><div class="cap" id="gp-ut" style="font-size:44px;line-height:1.25;min-height:55px"></div></div>
<div id="gp-a" style="position:absolute;left:36px;right:36px;top:430px;height:430px;border-radius:30px;background:rgba(255,255,255,.06);opacity:0;padding:26px 30px;overflow:hidden">
<div class="cap" style="font-size:36px;line-height:1.35;color:#d8e6c4"><span class="ln">Ты можешь увернуться почти от чего угодно.</span><br/><span class="ln">Но твой мозг не умеет выключать эту</span><br/><span class="ln">способность. Представь, обычный разговор</span><br/><span class="ln">превращается в бесконечное ожидание.</span><br/><span class="ln">Ты бы согласился жить с такой реакцией?</span></div></div>
<div id="gp-btn" style="position:absolute;right:50px;top:890px;padding:14px 36px 18px;border-radius:40px;background:#bdff32;color:#0a1006;font-weight:800;font-size:50px;box-shadow:0 20px 40px rgba(0,0,0,.5);opacity:0">Копировать</div><div class="sheen"></div></div>'''
    css = '''#root .ln { background: transparent; padding: 2px 4px; border-radius: 6px; box-decoration-break: clone; }'''
    script = f'''{POP("#gp-w", "V.t52")}{SHEEN("#gp-w", "V.t52 + 0.3")}
const txt = "Напиши сценарий для минутного ролика на эту тему"; const st = {{ n: 0 }}; const tT = V.t55;
tl.to(st, {{ n: txt.length, duration: Math.max(0.8, V.t64 - 0.9 - tT), ease: "none", onUpdate() {{ document.getElementById("gp-ut").textContent = txt.slice(0, Math.round(st.n)); }} }}, tT);
tl.fromTo("#gp-a", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "power3.out" }}, V.t64 - 0.85);
tl.fromTo(".ln", {{ backgroundColor: "rgba(0,0,0,0)" }}, {{ backgroundColor: "rgba(120,170,255,.55)", duration: 0.12, stagger: 0.07, ease: "none" }}, V.t64 - 0.4);
tl.fromTo("#gp-btn", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, V.t64 - 0.3);
tl.to("#gp-btn", {{ scale: 0.88, duration: 0.08, yoyo: true, repeat: 1 }}, V.t64 + 0.15);
tl.call(() => {{ document.getElementById("gp-btn").textContent = "Скопировано ✓"; }}, null, V.t64 + 0.25);'''
    return wrap("gpt", [var("dur", 5), var("t52", 0.1), var("t55", 1.4), var("t57", 2.0), var("t64", 4.5)], body, script, css)
def fvlogo_html():
    body = '''<div class="abs" id="fl-logo" style="left:330px;top:70px;width:420px;height:420px;filter:drop-shadow(0 0 40px rgba(190,255,50,.35))"><img src="assets/fv_logo.png" style="width:100%;height:100%"/></div>
<div class="abs cap" id="fl-nm" style="left:0;right:0;top:520px;text-align:center;font-size:96px">Forge Vision</div>
<div class="chip" id="fl-c1" style="top:700px"><b>МАШИНА ПО ПРОИЗВОДСТВУ</b></div><div class="chip" id="fl-c2" style="top:820px"><b>КАЧЕСТВЕННОГО КОНТЕНТА</b></div>'''
    script = '''tl.fromTo("#fl-logo", { opacity: 0, z: -800, rotationY: 60, scale: 0.8 }, { opacity: 1, z: 0, rotationY: 0, scale: 1, duration: 0.7, ease: "power3.out" }, 0.05);
tl.to("#fl-logo", { y: -10, duration: 1.6, ease: "sine.inOut", yoyo: true, repeat: 6 }, 0.8);
tl.fromTo("#fl-nm", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }, V.t32 - 0.05);
tl.fromTo("#fl-c1", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, Math.max(V.t32 + 1.4, V.t36 - 0.7));
tl.fromTo("#fl-c2", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, V.t36 - 0.1);'''
    return wrap("logo", [var("dur", 6), var("t68", 0.1), var("t78", 4.5)], body, script).replace('<div id="logo-dots"></div>','<div id="logo-dots"></div>')
def flow_html():
    body = '''<div class="abs glass" id="fw-f" style="left:70px;top:30px;width:940px;height:330px;border-radius:44px;overflow:hidden"><div class="cap" style="position:absolute;left:36px;top:24px;font-size:36px;color:#a8c27d">СЦЕНАРИЙ</div><div class="cap" id="fw-tx" style="position:absolute;left:36px;top:84px;right:36px;font-size:40px;line-height:1.3;color:#e8f5d4"></div><div class="sheen"></div></div>
<div class="abs cap" id="fw-fly" style="left:70px;top:130px;width:880px;font-size:40px;line-height:1.3;color:#bdff32;white-space:normal">Ты можешь увернуться почти от чего угодно…</div>
<div id="fw-st"></div><div class="abs" id="fw-btn" style="left:150px;top:880px;width:780px;height:130px;border-radius:65px;background:linear-gradient(90deg,#d4ff5a,#8fe010);color:#0a1006;font-weight:800;font-size:60px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 60px rgba(190,255,50,.5)">Создать ролик</div>'''
    script = f'''{POP("#fw-f", "Math.max(0.05, V.t79 - 0.3)")}
const FT = "Ты можешь увернуться почти от чего угодно, но твой мозг не умеет выключать эту способность."; const sn = {{ n: 0 }};
tl.fromTo("#fw-fly", {{ opacity: 0, x: 700 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, V.t79);
tl.to("#fw-fly", {{ opacity: 0, y: 40, duration: 0.25 }}, V.t79 + 0.45);
tl.to(sn, {{ n: FT.length, duration: 0.7, ease: "none", onUpdate() {{ document.getElementById("fw-tx").textContent = FT.slice(0, Math.round(sn.n)); }} }}, V.t79 + 0.4);
const st = document.getElementById("fw-st"); const POS = [[70, 400], [550, 400], [70, 650], [550, 650]];
for (let i = 0; i < 4; i++) {{ const e = document.createElement("div"); e.className = "abs glass"; e.id = "fw-s" + i; e.style.cssText = `left:${{POS[i][0]}}px;top:${{POS[i][1]}}px;width:460px;height:230px;border-radius:30px;overflow:hidden`; e.innerHTML = `<img src="assets/st${{i + 1}}.jpg" style="width:100%;height:100%;object-fit:cover"/>`; st.appendChild(e);
  tl.fromTo("#fw-s" + i, {{ opacity: 0, y: 600, rotation: i % 2 ? 5 : -5 }}, {{ opacity: 1, y: 0, rotation: 0, duration: 0.5, ease: "power3.out" }}, V.t81 - 0.1 + i * 0.12); }}
tl.to("#fw-s1", {{ scale: 1.06, borderColor: "#d4ff5a", boxShadow: "0 0 60px rgba(190,255,50,.8)", duration: 0.25 }}, V.t81 + 0.7);
tl.fromTo("#fw-btn", {{ opacity: 0, y: 60, scale: 0.8 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(1.8)" }}, V.t81 + 0.75);
tl.to("#fw-btn", {{ scale: 0.93, duration: 0.08, yoyo: true, repeat: 1 }}, V.t83 - 0.05);'''
    return wrap("flow", [var("dur", 6), var("t79", 0.1), var("t81", 1.6), var("t83", 4.2)], body, script)
def timer_html():
    body = '''<div class="abs" id="tm-ring" style="left:240px;top:60px;width:600px;height:600px"><svg viewBox="0 0 600 600" width="600" height="600" style="filter:drop-shadow(0 0 28px rgba(170,255,50,.5))"><defs><linearGradient id="tmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#d4ff5a"/><stop offset="1" stop-color="#62be0e"/></linearGradient></defs><circle cx="300" cy="300" r="252" fill="rgba(10,16,8,.55)" stroke="rgba(60,84,36,.9)" stroke-width="36"/><circle id="tm-arc" cx="300" cy="300" r="252" fill="none" stroke="url(#tmg)" stroke-width="36" stroke-linecap="round" transform="rotate(-90 300 300)" stroke-dasharray="1583" stroke-dashoffset="1583"/></svg><div class="cap" id="tm-num" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:170px">00:00</div></div>
<div class="chip" id="tm-c" style="top:740px"><b>РОЛИК ГОТОВ</b></div>'''
    script = '''tl.fromTo("#tm-ring", { opacity: 0, z: -600, rotationX: 20, scale: 0.9 }, { opacity: 1, z: 0, rotationX: 0, scale: 1, duration: 0.45, ease: "power3.out" }, 0.02);
const st = { v: 0 }; tl.to(st, { v: 900, duration: Math.max(0.5, D - 0.7), ease: "power2.out", onUpdate() { const s = Math.round(st.v); document.getElementById("tm-num").textContent = String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); document.getElementById("tm-arc").setAttribute("stroke-dashoffset", String(1583 * (1 - st.v / 900))); } }, 0.12);
tl.fromTo("#tm-c", { opacity: 0, scale: 0.6, y: 40 }, { opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }, Math.max(0.5, D - 0.5));'''
    return wrap("timer", [var("dur", 2)], body, script)
def upload_html():
    body = '''<div class="abs glass" id="up-h" style="left:70px;top:30px;width:940px;height:150px;border-radius:40px;overflow:hidden"><img src="assets/logo_youtube.jpg" style="position:absolute;left:30px;top:28px;width:94px;height:94px;border-radius:24px"/><div class="cap" style="position:absolute;left:150px;top:36px;font-size:60px;line-height:78px">YouTube</div><div id="up-cr" style="position:absolute;right:30px;top:32px;padding:14px 34px 16px;border-radius:44px;background:rgba(255,255,255,.14);color:#fff;font-weight:800;font-size:46px;border:2px solid rgba(255,255,255,.3)">＋ Создать</div></div>
<div class="abs glass" id="up-m" style="right:90px;top:200px;width:560px;height:260px;border-radius:36px;overflow:hidden"><div class="cap" id="up-m1" style="position:absolute;left:30px;right:30px;top:26px;padding:20px 24px;border-radius:24px;font-size:42px;white-space:nowrap;background:transparent">▶ Загрузить видео</div><div class="cap" style="position:absolute;left:54px;top:160px;font-size:38px;color:#7f9a64;white-space:nowrap">Начать трансляцию</div></div>
<div class="abs glass" id="up-p" style="left:70px;top:520px;width:940px;height:300px;border-radius:44px;overflow:hidden"><div class="cap" style="position:absolute;left:40px;top:34px;font-size:46px">Загрузка ролика…</div><div style="position:absolute;left:40px;right:40px;top:130px;height:30px;border-radius:15px;background:rgba(60,84,36,.7);overflow:hidden"><div id="up-f" style="width:0;height:100%;border-radius:15px;background:linear-gradient(90deg,#62be0e,#d4ff5a)"></div></div><div class="big" id="up-ok" style="position:absolute;left:40px;top:190px;font-size:60px;opacity:0">✓ ОПУБЛИКОВАНО</div></div>
<div class="abs" id="up-g" style="left:70px;top:620px;width:940px;height:400px"><svg viewBox="0 0 940 400" width="940" height="400"><g id="up-bars"></g></svg></div>
<div class="chip" id="up-vw" style="top:1000px"><b>ПРОСМОТРЫ РАСТУТ</b></div>'''
    script = f'''{POP("#up-h", "0.05")}
tl.to("#up-cr", {{ scale: 0.92, backgroundColor: "rgba(190,255,50,.9)", color: "#0a1006", duration: 0.12, yoyo: true, repeat: 1 }}, V.t90 + 0.15);
tl.fromTo("#up-m", {{ opacity: 0, y: -20, scale: 0.9 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "back.out(1.8)" }}, V.t90 + 0.3);
tl.to("#up-m1", {{ backgroundColor: "rgba(190,255,50,.9)", color: "#0a1006", duration: 0.2 }}, V.t90 + 0.75);
tl.to("#up-m", {{ opacity: 0, duration: 0.25 }}, V.t93 - 0.2);
tl.fromTo("#up-p", {{ opacity: 0, z: -500, rotationY: 22, y: 80 }}, {{ opacity: 1, z: 0, rotationY: -2, y: 0, duration: 0.5, ease: "power3.out" }}, V.t93 - 0.2);
tl.to("#up-f", {{ width: "100%", duration: Math.max(0.5, V.t99 - V.t93 - 0.4), ease: "power1.inOut" }}, V.t93 + 0.2);
tl.fromTo("#up-ok", {{ opacity: 0, scale: 0.7 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, V.t99 - 0.55);
const bars = document.getElementById("up-bars"); const H = [60, 85, 110, 100, 150, 190, 170, 240, 300, 360];
for (let i = 0; i < 10; i++) {{ const r = document.createElementNS("http://www.w3.org/2000/svg", "rect"); r.setAttribute("x", 20 + i * 92); r.setAttribute("width", 70); r.setAttribute("rx", 14); r.setAttribute("y", 400); r.setAttribute("height", 0); r.setAttribute("fill", "#bdff32"); r.id = "ub" + i; bars.appendChild(r);
  tl.to(r, {{ attr: {{ y: 400 - H[i], height: H[i] }}, duration: 0.4, ease: "back.out(1.6)" }}, V.t99 - 0.1 + i * 0.07); }}
tl.to("#up-p", {{ y: -480, opacity: 0.0, duration: 0.4, ease: "power2.in" }}, V.t99 - 0.15);
tl.fromTo("#up-g", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, V.t99 - 0.1);
{CHIP("#up-vw", "V.t99 + 0.4")}'''
    return wrap("upload", [var("dur", 5), var("t90", 0.1), var("t93", 1.6), var("t99", 3.8)], body, script)
def money_html():
    return open(f"{P}/compositions/money30.html", encoding="utf-8").read().replace("money30", "money")
def pay_html(cid="pay"):
    body = f'''<div class="abs glass" id="{cid}-a" style="left:210px;top:30px;width:660px;height:940px;border-radius:44px;overflow:hidden"><img src="assets/pay34.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/>
<svg viewBox="0 0 609 867" style="position:absolute;inset:0;width:100%;height:100%"><ellipse id="{cid}-o" cx="213" cy="333" rx="112" ry="34" fill="none" stroke="#ff2b2b" stroke-width="6" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-3 213 333)"/></svg><div class="sheen"></div></div>'''
    script = f'''{POP("#"+cid+"-a", "0.05")}{SHEEN("#"+cid+"-a", "0.4")}
{DRAW("#"+cid+"-o", "Math.max(0.4, V.t6)", 0.45)}'''
    return wrap(cid, [var("dur", 3), var("t6", 0.8)], body, script)
def stats_html(cid="stats", d="M26 150 L138 148"):
    body = f'''<div class="abs glass" id="st-a" style="left:40px;top:250px;width:1000px;height:461px;border-radius:36px;overflow:hidden"><img src="assets/stat34.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/>
<svg viewBox="0 0 1280 590" style="position:absolute;inset:0;width:100%;height:100%"><path id="st-u" d="{d}" stroke="#ff2b2b" stroke-width="8" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>'''
    script = f'''{POP("#st-a", "0.05")}
{DRAW("#st-u", "Math.max(0.3, V.t1)", 0.35)}'''
    return wrap(cid, [var("dur", 3), var("t1", 0.6), var("t2", 1.6)], body, script)
def fdemo_html():
    k = 750 / 636
    imgs = "".join(f'<img id="fd{n}" src="assets/fd{n}.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:{1 if n==1 else 0}"/>' for n in (1, 2, 5))
    body = f'''<div class="abs glass" id="fd-a" style="left:165px;top:30px;width:750px;height:981px;border-radius:44px;overflow:hidden">{imgs}
<div id="fd-sw" style="position:absolute;left:0;top:92px;width:750px;height:822px;overflow:hidden;opacity:0"><img id="fd-tall" src="assets/fd_tall.jpg" style="position:absolute;left:0;top:0;width:750px;height:{round(3714*k)}px"/></div>
<div id="fd-hd" style="position:absolute;left:0;top:0;width:750px;height:92px;overflow:hidden;opacity:0"><img src="assets/fd1.jpg" style="position:absolute;left:0;top:0;width:750px;height:981px"/></div>
<div id="fd-ft" style="position:absolute;left:0;top:914px;width:750px;height:67px;overflow:hidden;opacity:0"><img src="assets/fd1.jpg" style="position:absolute;left:0;top:-914px;width:750px;height:981px"/></div>
<div id="fd-r1" style="position:absolute;left:14px;top:275px;width:722px;height:236px;border:6px solid #bdff32;border-radius:22px;opacity:0;box-shadow:0 0 40px rgba(190,255,50,.7)"></div>
<div id="fd-r2" style="position:absolute;left:{round(220*k)-6}px;top:{round(92+230*k)-6}px;width:{round(197*k)+12}px;height:{round(135*k)+12}px;border:6px solid #bdff32;border-radius:18px;opacity:0;box-shadow:0 0 40px rgba(190,255,50,.8)"></div>
<div id="fd-r3" style="position:absolute;left:0;right:0;bottom:0;height:104px;opacity:0"></div>
<svg id="fd-cur" viewBox="0 0 24 34" width="64" height="90" style="position:absolute;left:640px;top:760px;opacity:0;filter:drop-shadow(0 6px 8px rgba(0,0,0,.6))"><path d="M2 2 L2 27 L8.5 21 L13 31 L17 29 L12.5 19.5 L21 19.5 Z" fill="#fff" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg>
<div class="sheen"></div></div>
<div class="chip" id="fd-c1" style="top:-95px"><b>1 · ВСТАВЛЯЕШЬ ТЕКСТ</b></div>
<div class="chip" id="fd-c2" style="top:-95px"><b>2 · ВЫБИРАЕШЬ СТИЛЬ</b></div>
<div class="chip" id="fd-c3" style="top:-95px"><b>3 · НАЖИМАЕШЬ «СОЗДАТЬ»</b></div>'''
    HIDE = lambda c, t: f'tl.to("{c}", {{ opacity: 0, y: -30, duration: 0.2 }}, {t});'
    ty = round(3017 * k); cx = round(318 * k); cy = round(92 + 300 * k)
    script = f'''{POP("#fd-a", "0.05")}{SHEEN("#fd-a", "0.4")}
{CHIP("#fd-c1", "0.5")}
tl.to("#fd1", {{ opacity: 0, duration: 0.25 }}, 1.0);tl.to("#fd2", {{ opacity: 1, duration: 0.25 }}, 1.0);
tl.fromTo("#fd-r1", {{ opacity: 0, scale: 1.04 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "power2.out" }}, 1.15);tl.to("#fd-r1", {{ opacity: 0, duration: 0.3 }}, 2.3);
{HIDE("#fd-c1", 2.4)}{CHIP("#fd-c2", 2.6)}
tl.set("#fd-sw, #fd-hd, #fd-ft", {{ opacity: 1 }}, 2.5);
tl.fromTo("#fd-tall", {{ y: 0 }}, {{ y: -{ty}, duration: 2.0, ease: "power3.out" }}, 2.5);
tl.fromTo("#fd-sw", {{ filter: "blur(4px)" }}, {{ filter: "blur(0px)", duration: 1.4, ease: "power2.out" }}, 2.5);
tl.fromTo("#fd-cur", {{ opacity: 0, x: 0, y: 0 }}, {{ opacity: 1, duration: 0.2 }}, 4.3);
tl.to("#fd-cur", {{ x: {cx - 640 + 20}, y: {cy - 760 + 10}, duration: 0.5, ease: "power2.inOut" }}, 4.3);
tl.to("#fd-cur", {{ scale: 0.82, duration: 0.1, yoyo: true, repeat: 1, transformOrigin: "0 0" }}, 4.85);
tl.fromTo("#fd-r2", {{ opacity: 0, scale: 1.12 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(2.4)" }}, 4.9);
tl.to("#fd-cur", {{ opacity: 0, duration: 0.2 }}, 5.5);
tl.to("#fd-r2", {{ opacity: 0, duration: 0.3 }}, 5.8);
{HIDE("#fd-c2", 5.7)}{CHIP("#fd-c3", 5.9)}
tl.set("#fd5", {{ opacity: 1 }}, 6.0);tl.set("#fd-sw, #fd-hd, #fd-ft", {{ opacity: 0 }}, 6.0);
tl.fromTo("#fd-r3", {{ opacity: 0 }}, {{ opacity: 1, boxShadow: "inset 0 0 0 8px #bdff32", duration: 0.25 }}, 6.1);'''
    return wrap("fdemo", [var("dur", 7.5)], body, script)
def cal_html():
    cells = ""; sc = ""
    for k in range(7):
        x = 40 + k * 125
        cells += f'<div class="abs" id="cd{k}" style="left:{x}px;top:140px;width:110px;height:110px;border-radius:50%;background:rgba(10,16,8,.7);border:4px solid rgba(190,255,50,.35);display:flex;align-items:center;justify-content:center;font-size:48px;font-weight:800;color:#a8c27d">{k+1}</div>'
        sc += f'tl.fromTo("#cd{k}", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(2.4)" }}, {round(0.08+0.12*k,2)});tl.to("#cd{k}", {{ backgroundColor: "#bdff32", color: "#0a1006", borderColor: "#e6ff9a", duration: 0.12 }}, {round(0.2+0.12*k,2)});'
    body = f'''<div class="abs glass" id="cal-a" style="left:30px;top:60px;width:1020px;height:330px;border-radius:50px;overflow:hidden"><div class="sheen"></div></div>{cells}
<div class="chip" id="cal-c" style="top:450px"><b>КАЖДЫЙ ДЕНЬ — НОВЫЙ РОЛИК</b></div>'''
    script = f'''{POP("#cal-a", "0.02")}{sc}
{CHIP("#cal-c", "Math.max(0.4, V.t1)")}'''
    return wrap("cal", [var("dur", 3), var("t1", 0.5)], body, script)
def income_html():
    body = '''<div class="abs glass" id="in-c" style="left:40px;top:250px;width:1000px;height:461px;border-radius:36px;overflow:hidden"><img src="assets/dohod32.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/>
<svg viewBox="0 0 1280 590" style="position:absolute;inset:0;width:100%;height:100%"><ellipse id="in-o" cx="650" cy="522" rx="112" ry="42" fill="none" stroke="#ff2b2b" stroke-width="7" stroke-linecap="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" transform="rotate(-3 650 522)"/></svg></div>'''
    script = f'''{POP("#in-c", "0.1")}
{DRAW("#in-o", "Math.max(0.3, V.tC)", 0.45)}'''
    return wrap("income", [var("dur", 4), var("tC", 0.6)], body, script)
GEN = {"pay": pay_html, "pay2": lambda: pay_html("pay2"), "fdemo": fdemo_html, "stats0": lambda: stats_html("stats0", "M566 549 L728 547"), "stats": stats_html, "cal": cal_html}
def index(cid, dur, v):
    return f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 50% 45%, #1d4710 0%, #0e1b0a 58%, #070a06 100%)}}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1080" data-height="1920" data-fps="25">
<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-width="1080" data-height="1920" data-variable-values='{json.dumps(v, ensure_ascii=False)}'></div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
g = lambda name, *ks: {f"t{k}": max(0.05, W[name][str(k)] - 0.05) for k in ks}
def g1(name, *ks): return {f"t{n}": max(0.05, W[name][str(k)] - 0.05) for n, k in enumerate(ks, 1)}
jobs = [
 ("stats0", {"dur": SC["stats0"]["dur"], "t1": max(0.4, W["stats0"]["6"] - 0.1)}),
 ("fdemo", {"dur": 7.5}),
 ("cal", {"dur": SC["cal"]["dur"], "t1": max(0.3, W["cal"]["75"] - 0.05)}),
 ("pay2", {"dur": SC["pay2"]["dur"], "t6": max(0.3, W["pay2"]["81"] - 0.1)}),
]
only = sys.argv[1:]
for name, v in jobs:
    if only and name not in only: continue
    open(f"{P}/compositions/{name}.html", "w", encoding="utf-8").write(GEN[name]())
    open(f"{P}/index.html", "w", encoding="utf-8").write(index(name, 5 if name == "money" else (7.5 if name == "fdemo" else SC[name]["dur"]), v))
    os.makedirs(f"{P}/out", exist_ok=True)
    r = subprocess.run(["node", CLI, "render", "--output", f"{P}/out/f34_{name}.mp4", "--fps", "25", "--quality", "delivery", "--quiet"], cwd=P, capture_output=True, text=True, timeout=900)
    print(name, "ok" if r.returncode == 0 else "FAIL", (r.stdout + r.stderr)[-500:] if r.returncode else "")
