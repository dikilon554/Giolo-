#!/usr/bin/env python3
"""Сцены рилса 30 (ролик из текста) на HyperFrames. Формат конкурента: чёрный кадр, моушн в полосе 1080×1060 (y 330–1390). Длины/слова из hf_reel23/plan35.json."""
import json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = f"{ROOT}/hf_reel23"
CLI = f"{ROOT}/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
plan = json.load(open(f"{P}/plan35.json")); SC = plan["scenes"]; W = plan["words"]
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


FLAT = """
#root::before { content: ""; position: absolute; inset: 0; background-image: radial-gradient(rgba(190,255,50,.16) 2px, transparent 2.5px); background-size: 44px 44px; -webkit-mask-image: radial-gradient(ellipse at 50% 38%, #000 10%, transparent 70%); mask-image: radial-gradient(ellipse at 50% 38%, #000 10%, transparent 70%); }
#root .fl { position: absolute; opacity: 0; background: #f3f6ea; color: #11200a; border: none; border-radius: 44px; box-shadow: 0 34px 70px rgba(0,0,0,.45), 0 2px 0 rgba(255,255,255,.5) inset; overflow: hidden; }
#root .h1 { position: absolute; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 104px; line-height: 1; color: #fff; letter-spacing: -2px; opacity: 0; white-space: nowrap; }
#root .h1 i { font-style: normal; color: #bdff32; }
#root .tag { position: absolute; left: 0; right: 0; text-align: center; font-weight: 600; font-size: 30px; letter-spacing: 7px; color: #8fc23a; opacity: 0; }
#root .lab { font-weight: 800; color: #fff; }
"""
FA = lambda sel, t, y=36, d=0.4: f'tl.fromTo("{sel}", {{ opacity: 0, y: {y} }}, {{ opacity: 1, y: 0, duration: {d}, ease: "power3.out" }}, {t});'
def wrapf(cid, vars_, body, script):
    return f"""<template>
  <html data-composition-variables='{json.dumps(vars_, ensure_ascii=False)}'></html>
  <style>{CSS}{FLAT}</style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920"><div class="band" style="perspective:none"><div id="{cid}-dots"></div>{body}</div></div>
  <script>
    const V = window.__hyperframes.getVariables(); const tl = gsap.timeline({{ paused: true }});
    {script}
    window.__timelines["{cid}"] = tl;
  </script>
</template>"""
IC = {
 "face": '<svg viewBox="0 0 64 64" width="84" height="84"><circle cx="32" cy="22" r="12" fill="none" stroke="currentColor" stroke-width="5"/><path d="M10 58 C10 40 54 40 54 58" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>',
 "cam": '<svg viewBox="0 0 64 64" width="84" height="84"><rect x="6" y="16" width="38" height="32" rx="8" fill="none" stroke="currentColor" stroke-width="5"/><path d="M44 28 L58 20 L58 44 L44 36 Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/></svg>',
 "cut": '<svg viewBox="0 0 64 64" width="96" height="96"><rect x="8" y="14" width="48" height="36" rx="8" fill="none" stroke="currentColor" stroke-width="5"/><path d="M26 24 L40 32 L26 40 Z" fill="currentColor"/></svg>',
 "anim": '<svg viewBox="0 0 64 64" width="96" height="96"><path d="M32 6 L38 26 L58 32 L38 38 L32 58 L26 38 L6 32 L26 26 Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/></svg>',
 "voice": '<svg viewBox="0 0 64 64" width="96" height="96"><path d="M8 24 H20 L34 12 V52 L20 40 H8 Z" fill="none" stroke="currentColor" stroke-width="5" stroke-linejoin="round"/><path d="M42 22 C48 28 48 36 42 42 M49 14 C60 24 60 40 49 50" fill="none" stroke="currentColor" stroke-width="5" stroke-linecap="round"/></svg>',
 "sub": '<svg viewBox="0 0 64 64" width="96" height="96"><text x="32" y="44" text-anchor="middle" font-family="MnpX" font-weight="800" font-size="40" fill="currentColor">Aa</text></svg>',
}
def grid_html():
    cells = ""; sc = ""
    for n in range(10):
        c, r = n % 2, n // 2
        x = 60 + c * 490; y = 205 + r * 152
        cells += (f'<div class="fl" id="g{n}" style="left:{x}px;top:{y}px;width:470px;height:138px;border-radius:26px;background:#1a2a12;box-shadow:0 14px 30px rgba(0,0,0,.4)">'
                  f'<img id="gi{n}" src="assets/th35_{n}.jpg" style="position:absolute;left:0;top:0;width:176px;height:138px;object-fit:cover;filter:brightness(.35) saturate(.4)"/>'
                  f'<div id="gl{n}" style="position:absolute;left:196px;top:26px;font-weight:800;font-size:36px;color:#9aac85">Ролик {n+1}</div>'
                  f'<div id="gs{n}" style="position:absolute;left:196px;top:80px;font-weight:600;font-size:26px;letter-spacing:3px;color:#6f8060">В ОЧЕРЕДИ</div>'
                  f'<div id="gk{n}" style="position:absolute;right:18px;top:38px;width:62px;height:62px;border-radius:50%;background:#bdff32;color:#0a1006;font-weight:800;font-size:40px;display:flex;align-items:center;justify-content:center;opacity:0">✓</div>'
                  f'<div id="gd{n}" style="position:absolute;right:86px;top:46px;width:46px;height:46px;border-radius:23px;background:#0a1006;color:#bdff32;font-weight:800;font-size:34px;display:flex;align-items:center;justify-content:center;opacity:0">$</div></div>')
        sc += f'tl.fromTo("#g{n}", {{ opacity: 0, y: 30, scale: 0.94 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "power3.out" }}, {round(0.08+0.05*n,2)});'
        sc += (f'tl.to("#gi{n}", {{ filter: "brightness(1) saturate(1)", duration: 0.2 }}, V.t12 + {round(0.15*n,2)});tl.to("#g{n}", {{ backgroundColor: "#f3f6ea", duration: 0.2 }}, V.t12 + {round(0.15*n,2)});'
               f'tl.to("#gl{n}", {{ color: "#11200a", duration: 0.2 }}, V.t12 + {round(0.15*n,2)});tl.to("#gs{n}", {{ color: "#4d8a10", duration: 0.2, onStart() {{ document.getElementById("gs{n}").textContent = "ГОТОВО"; }} }}, V.t12 + {round(0.15*n,2)});'
               f'tl.fromTo("#gk{n}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, V.t12 + {round(0.15*n+0.08,2)});'
               f'tl.fromTo("#gd{n}", {{ opacity: 0, scale: 0.3, x: 20 }}, {{ opacity: 1, scale: 1, x: 0, duration: 0.22, ease: "back.out(3)" }}, V.t19 + {round(0.06*n,2)});')
    head = ('<div class="h1" id="g-h1" style="top:40px;font-size:72px">ВЕЧЕРОМ — <i>очередь</i></div>'
            '<div class="h1" id="g-h2" style="top:40px;font-size:72px"><span style="background:#bdff32;color:#0a1006;padding:0 22px 6px;border-radius:18px;margin-left:6px">ДЕСЯТОК РОЛИКОВ</span></div>'
            '<div id="g-moon" style="position:absolute;right:70px;top:48px;font-size:70px;opacity:0">🌙</div><div id="g-sun" style="position:absolute;right:70px;top:48px;font-size:70px;opacity:0">☀️</div>')
    body = head + cells
    script = (f'{FA("#g-h1", 0.05, 30, 0.35)}tl.fromTo("#g-moon", {{ opacity: 0, scale: 0.4, rotation: -40 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }}, 0.2);{sc}'
              f'tl.to("#g-h1, #g-moon", {{ opacity: 0, y: -24, duration: 0.2 }}, V.t12 - 0.1);{FA("#g-h2", "V.t12 + 0.05", 30, 0.35)}tl.fromTo("#g-sun", {{ opacity: 0, scale: 0.4, rotation: 40 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.4, ease: "back.out(2)" }}, V.t12 + 0.1);')
    return wrapf("grid", [var("dur", 4), var("t12", 0.9), var("t19", 2.9)], body, script)
def nocam_html():
    def row(i, ico, lab, y):
        return (f'<div style="position:absolute;left:40px;right:40px;top:{y}px;height:150px;border-radius:30px;background:#e4ebd4">'
                f'<div style="position:absolute;left:30px;top:33px;color:#11200a">{ico}</div><div class="lab" style="position:absolute;left:150px;top:44px;font-size:56px;color:#11200a">{lab}</div>'
                f'<div id="tg{i}" style="position:absolute;right:36px;top:40px;width:150px;height:70px;border-radius:35px;background:#8be10c"><div id="kn{i}" style="position:absolute;left:84px;top:7px;width:56px;height:56px;border-radius:50%;background:#fff;box-shadow:0 3px 8px rgba(0,0,0,.3)"></div></div></div>')
    body = (f'<div class="tag" id="n-tag" style="top:30px">01 · ФОРМАТ</div><div class="h1" id="n-h1" style="top:84px">Без лица<i>.</i></div><div class="h1" id="n-h2" style="top:204px">Без камеры<i>.</i></div>'
            f'<div class="fl" id="n-c" style="left:90px;top:420px;width:900px;height:380px">{row(0, IC["face"], "Лицо", 30)}{row(1, IC["cam"], "Камера", 200)}</div>')
    off = lambda i, t: f'tl.to("#tg{i}", {{ backgroundColor: "#c3cbb2", duration: 0.2 }}, {t});tl.to("#kn{i}", {{ left: 10, duration: 0.25, ease: "power2.inOut" }}, {t});'
    script = f'{FA("#n-tag", 0.05)}{FA("#n-h1", "Math.max(0.1, V.t24 - 0.05)")}{FA("#n-h2", "Math.max(0.3, V.t27 - 0.05)")}{FA("#n-c", 0.12, 60, 0.5)}{off(0, "Math.max(0.5, V.t25 - 0.05)")}{off(1, "Math.max(0.9, V.t28 - 0.1)")}'
    return wrapf("nocam", [var("dur", 3), var("t24", 0.3), var("t25", 0.6), var("t27", 1.4), var("t28", 1.7)], body, script)
def nofilm_html():
    def card(i, ico, lab, y):
        return (f'<div class="fl" id="nf{i}" style="left:90px;top:{y}px;width:900px;height:230px"><div style="position:absolute;left:44px;top:62px;color:#11200a" id="nfi{i}">{ico}</div>'
                f'<div class="lab" id="nfl{i}" style="position:absolute;left:170px;top:84px;font-size:54px;color:#11200a;white-space:nowrap">{lab}</div>'
                f'<svg viewBox="0 0 380 20" style="position:absolute;left:166px;top:116px;width:380px;height:20px"><path id="nfs{i}" d="M4 10 L376 8" stroke="#ff3b30" stroke-width="10" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'
                f'<div id="nfp{i}" style="position:absolute;right:36px;top:70px;height:84px;padding:0 28px;border-radius:42px;background:#bdff32;color:#0a1006;font-weight:800;font-size:40px;display:flex;align-items:center;opacity:0">не нужно ✕</div></div>')
    body = (f'<div class="tag" id="f-tag" style="top:30px">02 · ЧТО ОТПАДАЕТ</div><div class="h1" id="f-h" style="top:84px">Не нужно<i>.</i></div>'
            f'{card(0, IC["cam"], "Снимать себя", 260)}{card(1, IC["cut"], "Монтировать", 540)}')
    def kill(i, t):
        return (f'{DRAW("#nfs"+str(i), t, 0.35)}tl.to("#nfi{i}", {{ rotation: -14, scale: 0.8, opacity: 0.35, duration: 0.3, ease: "back.in(2)" }}, {t});tl.to("#nfl{i}", {{ opacity: 0.45, duration: 0.3 }}, {t} + 0.15);'
                f'tl.fromTo("#nfp{i}", {{ opacity: 0, scale: 0.4, x: 40 }}, {{ opacity: 1, scale: 1, x: 0, duration: 0.35, ease: "back.out(2.6)" }}, {t} + 0.2);tl.to("#nf{i}", {{ x: 12, duration: 0.06, yoyo: true, repeat: 3 }}, {t} + 0.3);')
    script = (f'{FA("#f-tag", 0.05)}{FA("#f-h", 0.1)}{FA("#nf0", 0.15, 60, 0.45)}{FA("#nf1", "Math.max(0.5, V.t35 - 0.5)", 60, 0.45)}'
              f'{kill(0, "Math.max(0.6, V.t33 - 0.1)")}{kill(1, "Math.max(1.4, V.t36 - 0.1)")}')
    return wrapf("nofilm", [var("dur", 3), var("t33", 0.9), var("t35", 1.6), var("t36", 1.9)], body, script)
def anytime_html():
    pills = ""; sc = ""
    for k, (lab, x, w) in enumerate([("утром", 60, 190), ("в обед", 300, 190), ("вечером", 560, 280)]):
        pills += f'<div id="pl{k}" style="position:absolute;left:{x}px;top:150px;width:{w}px;height:110px;border-radius:55px;background:#bdff32;color:#0a1006;font-weight:800;font-size:48px;display:flex;align-items:center;justify-content:center;opacity:0">{lab}</div>'
        sc += f'tl.fromTo("#pl{k}", {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, 0.35 + {0.35*k});'
    body = (f'<div class="tag" id="a-tag" style="top:30px">03 · ВРЕМЯ</div><div class="h1" id="a-h" style="top:84px">В любое время<i>.</i></div>'
            f'<div class="fl" id="a-c" style="left:90px;top:330px;width:900px;height:410px"><div style="position:absolute;left:60px;right:60px;top:70px;height:8px;border-radius:4px;background:#cdd6bb"></div>'
            f'<div style="position:absolute;left:60px;top:26px;font-weight:600;font-size:30px;color:#6c7a58;letter-spacing:4px">0:00</div><div style="position:absolute;right:60px;top:26px;font-weight:600;font-size:30px;color:#6c7a58;letter-spacing:4px">24:00</div>{pills}'
            f'<div style="position:absolute;left:60px;right:60px;top:300px;text-align:center;font-weight:800;font-size:46px;color:#11200a">когда удобно тебе</div></div>')
    script = f'{FA("#a-tag", 0.05)}{FA("#a-h", "Math.max(0.1, V.t42 - 0.2)")}{FA("#a-c", 0.1, 60, 0.5)}{sc}'
    return wrapf("anytime", [var("dur", 3), var("t42", 0.5)], body, script)
def tiles_html():
    names = [("cut", "Монтаж"), ("anim", "Анимация"), ("voice", "Озвучка"), ("sub", "Субтитры")]
    cells = ""; sc = ""
    for k, (ic, lab) in enumerate(names):
        x = 90 + (k % 2) * 450; y = 300 + (k // 2) * 330
        cells += (f'<div class="fl" id="ti{k}" style="left:{x}px;top:{y}px;width:420px;height:300px;color:#11200a;border-radius:44px"><div style="position:absolute;left:0;right:0;top:50px;text-align:center">{IC[ic]}</div>'
                  f'<div class="lab" style="position:absolute;left:0;right:0;top:185px;text-align:center;font-size:54px;color:#11200a">{lab}</div>'
                  f'<div id="tk{k}" style="position:absolute;right:26px;top:24px;width:56px;height:56px;border-radius:50%;background:#0a1006;color:#bdff32;font-weight:800;font-size:36px;display:flex;align-items:center;justify-content:center;opacity:0">✓</div></div>')
        sc += f'tl.fromTo("#ti{k}", {{ opacity: 0, y: 40, scale: 0.92 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(1.6)" }}, {round(0.1+0.08*k,2)});'
        tt = f'Math.max({round(0.5+0.4*k,2)}, V.t{k}-0.05)'
        sc += f'tl.to("#ti{k}", {{ backgroundColor: "#bdff32", scale: 1.04, duration: 0.18, yoyo: true, repeat: 1 }}, {tt});tl.to("#ti{k}", {{ backgroundColor: "#bdff32", duration: 0.01 }}, {tt} + 0.36);tl.fromTo("#tk{k}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {tt} + 0.1);'
    body = f'<div class="tag" id="t-tag" style="top:30px">04 · СТУДИЯ</div><div class="h1" id="t-h" style="top:84px">Всё делает сама<i>.</i></div>{cells}'
    script = f'{FA("#t-tag", 0.05)}{FA("#t-h", 0.1)}{sc}'
    return wrapf("tiles", [var("dur", 4), var("t0", 1.0), var("t1", 1.7), var("t2", 2.3), var("t3", 3.0)], body, script)
def ten_html():
    dots = ""; sc = ""
    for k in range(10):
        dots += f'<div id="dt{k}" style="position:absolute;left:{60+k*78}px;top:300px;width:60px;height:60px;border-radius:50%;background:#dfe6cf"></div>'
        sc += f'tl.to("#dt{k}", {{ backgroundColor: "#8be10c", scale: 1.15, duration: 0.14, yoyo: true, repeat: 1 }}, Math.max({round(0.3+0.09*k,2)}, V.t80 - 0.1 + {round(0.34*k,2)} * (V.t84 - V.t80) / 3.4));tl.to("#dt{k}", {{ backgroundColor: "#8be10c", duration: 0.01 }}, Math.max({round(0.3+0.09*k,2)}, V.t80 - 0.1 + {round(0.34*k,2)} * (V.t84 - V.t80) / 3.4) + 0.3);'
    body = (f'<div class="tag" id="x-tag" style="top:30px">ИТОГ ЗА ВЕЧЕР</div><div class="h1" id="x-h" style="top:84px">Десяток роликов<i>.</i></div>'
            f'<div class="fl" id="x-c" style="left:90px;top:340px;width:900px;height:420px"><div id="x-n" style="position:absolute;left:0;right:0;top:20px;text-align:center;font-weight:800;font-size:200px;line-height:1;color:#11200a">0</div>'
            f'{dots.replace("left:60px", "left:60px")}'
            f'<div style="position:absolute;left:0;right:0;top:360px;text-align:center;font-weight:600;font-size:36px;letter-spacing:6px;color:#6c7a58">РОЛИКОВ ЗА ВЕЧЕР</div></div>')
    script = (f'{FA("#x-tag", 0.05)}{FA("#x-h", 0.1)}{FA("#x-c", 0.1, 50, 0.5)}{sc}'
              f'(() => {{ const o = {{ v: 0 }}; tl.to(o, {{ v: 10, duration: Math.max(0.8, V.t84 - V.t80 + 0.3), ease: "none", onUpdate() {{ document.getElementById("x-n").textContent = Math.round(o.v); }} }}, Math.max(0.3, V.t80 - 0.1)); }})();')
    return wrapf("ten", [var("dur", 3), var("t80", 0.5), var("t84", 2.2)], body, script)
def inc_html():
    body = (f'<div class="tag" id="i-tag" style="top:30px">YOUTUBE STUDIO · 28 ДНЕЙ</div><div class="h1" id="i-h" style="top:84px">Мой канал<i>.</i></div>'
            f'<div class="fl" id="i-c" style="left:60px;top:260px;width:960px;height:442px;border-radius:36px"><img src="assets/dohod35.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"/>'
            f'<svg viewBox="0 0 1847 851" style="position:absolute;inset:0;width:100%;height:100%"><path id="i-u1" d="M44 222 L206 220" stroke="#ff2b2b" stroke-width="13" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>'
            f'<path id="i-u2" d="M836 803 L1090 800" stroke="#ff2b2b" stroke-width="13" stroke-linecap="round" fill="none" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg></div>')
    script = f'{FA("#i-tag", 0.05)}{FA("#i-h", 0.1)}{FA("#i-c", 0.12, 60, 0.5)}{DRAW("#i-u1", "Math.max(0.6, V.t94 - 0.05)", 0.4)}{DRAW("#i-u2", "Math.max(0.6, V.t91 - 0.05)", 0.4)}'
    return wrapf("inc", [var("dur", 4), var("t91", 1.0), var("t94", 2.2)], body, script)

def fdemo35_html():
    k = 675 / 636
    imgs = "".join(f'<img id="fd{n}" src="assets/fd{n}.jpg" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:{1 if n==1 else 0}"/>' for n in (1, 2, 5))
    hh = round(78 * k); ww = round(697 * k); ft = round(775 * k); fh = round(832 * k)
    body = f'''<div class="h1" id="fd-h1" style="top:-60px;font-size:76px">Вставляешь текст<i>.</i></div><div class="h1" id="fd-h2" style="top:-60px;font-size:76px">Выбираешь стиль<i>.</i></div><div class="h1" id="fd-h3" style="top:-60px;font-size:76px">Создаёшь ролик<i>.</i></div>
<div class="fl" id="fd-a" style="left:202px;top:60px;width:675px;height:{fh}px;border-radius:40px">{imgs}
<div id="fd-sw" style="position:absolute;left:0;top:{hh}px;width:675px;height:{ww}px;overflow:hidden;opacity:0"><img id="fd-tall" src="assets/fd_tall.jpg" style="position:absolute;left:0;top:0;width:675px;height:{round(3714*k)}px"/></div>
<div id="fd-hd" style="position:absolute;left:0;top:0;width:675px;height:{hh}px;overflow:hidden;opacity:0"><img src="assets/fd1.jpg" style="position:absolute;left:0;top:0;width:675px;height:{fh}px"/></div>
<div id="fd-ft" style="position:absolute;left:0;top:{ft}px;width:675px;height:{fh-ft}px;overflow:hidden;opacity:0"><img src="assets/fd1.jpg" style="position:absolute;left:0;top:-{ft}px;width:675px;height:{fh}px"/></div>
<div id="fd-r1" style="position:absolute;left:12px;top:{round(238*k)}px;width:651px;height:{round(192*k)}px;border:5px solid #bdff32;border-radius:20px;opacity:0;box-shadow:0 0 30px rgba(190,255,50,.6)"></div>
<div id="fd-r2" style="position:absolute;left:{round(220*k)-5}px;top:{hh + round(230*k)-5}px;width:{round(197*k)+10}px;height:{round(135*k)+10}px;border:5px solid #bdff32;border-radius:16px;opacity:0;box-shadow:0 0 30px rgba(190,255,50,.7)"></div>
<div id="fd-r3" style="position:absolute;left:0;right:0;bottom:0;height:{round(57*k)}px;opacity:0"></div>
<svg id="fd-cur" viewBox="0 0 24 34" width="58" height="82" style="position:absolute;left:560px;top:690px;opacity:0;filter:drop-shadow(0 6px 8px rgba(0,0,0,.6))"><path d="M2 2 L2 27 L8.5 21 L13 31 L17 29 L12.5 19.5 L21 19.5 Z" fill="#fff" stroke="#111" stroke-width="2" stroke-linejoin="round"/></svg></div>'''
    ty = round(3017 * k); cx = round(318 * k); cy = hh + round(292 * k)
    swap = lambda a_, b_, t: f'tl.to("{a_}", {{ opacity: 0, y: -24, duration: 0.18 }}, {t});tl.fromTo("{b_}", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, {t} + 0.12);'
    script = f'''{FA("#fd-a", 0.05, 60, 0.5)}{FA("#fd-h1", 0.1)}
tl.to("#fd1", {{ opacity: 0, duration: 0.2 }}, V.t66 + 0.25);tl.to("#fd2", {{ opacity: 1, duration: 0.2 }}, V.t66 + 0.25);
tl.fromTo("#fd-r1", {{ opacity: 0, scale: 1.04 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "power2.out" }}, V.t66 + 0.4);tl.to("#fd-r1", {{ opacity: 0, duration: 0.25 }}, V.t68 - 0.2);
{swap("#fd-h1", "#fd-h2", "V.t68 - 0.15")}
tl.set("#fd-sw, #fd-hd, #fd-ft", {{ opacity: 1 }}, V.t68 - 0.05);
tl.fromTo("#fd-tall", {{ y: 0 }}, {{ y: -{ty}, duration: 1.1, ease: "power3.out" }}, V.t68 - 0.05);
tl.fromTo("#fd-sw", {{ filter: "blur(4px)" }}, {{ filter: "blur(0px)", duration: 0.9, ease: "power2.out" }}, V.t68 - 0.05);
tl.fromTo("#fd-cur", {{ opacity: 0, x: 0, y: 0 }}, {{ opacity: 1, duration: 0.15 }}, V.t68 + 0.5);
tl.to("#fd-cur", {{ x: {cx - 560 + 10}, y: {cy - 690 + 10}, duration: 0.4, ease: "power2.inOut" }}, V.t68 + 0.5);
tl.to("#fd-cur", {{ scale: 0.82, duration: 0.09, yoyo: true, repeat: 1, transformOrigin: "0 0" }}, V.t68 + 0.95);
tl.fromTo("#fd-r2", {{ opacity: 0, scale: 1.12 }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "back.out(2.4)" }}, V.t68 + 1.0);
tl.to("#fd-cur", {{ opacity: 0, duration: 0.15 }}, V.t68 + 1.35);
{swap("#fd-h2", "#fd-h3", "V.t70 - 0.15")}
tl.to("#fd-r2", {{ opacity: 0, duration: 0.2 }}, V.t70 + 0.1);
tl.set("#fd5", {{ opacity: 1 }}, V.t70 + 0.3);tl.set("#fd-sw, #fd-hd, #fd-ft", {{ opacity: 0 }}, V.t70 + 0.3);
tl.fromTo("#fd-r3", {{ opacity: 0 }}, {{ opacity: 1, boxShadow: "inset 0 0 0 6px #bdff32", duration: 0.22 }}, V.t70 + 0.4);'''
    return wrapf("fdemo", [var("dur", 5), var("t66", 0.3), var("t68", 1.6), var("t70", 3.6)], body, script)
def index(cid, dur, v):
    return f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:radial-gradient(circle at 50% 45%, #1d4710 0%, #0e1b0a 58%, #070a06 100%)}}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1080" data-height="1920" data-fps="25">
<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-width="1080" data-height="1920" data-variable-values='{json.dumps(v, ensure_ascii=False)}'></div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''

GEN = {"grid": grid_html, "nocam": nocam_html, "nofilm": nofilm_html, "anytime": anytime_html, "tiles": tiles_html, "fdemo": fdemo35_html, "ten": ten_html, "inc": inc_html}
g1 = lambda name, *ks: {f"t{k}": max(0.05, W[name][str(k)] - 0.05) for k in ks}
jobs = [(n, {"dur": SC[n]["dur"], **g1(n, *ks)}) for n, ks in [("grid", (12, 19)), ("nocam", (24, 25, 27, 28)), ("nofilm", (33, 35, 36)), ("anytime", (42,)), ("tiles", (59, 62, 63, 65)), ("fdemo", (66, 68, 70)), ("ten", (80, 84)), ("inc", (91, 94))]]
only = sys.argv[1:]
for name, v in jobs:
    if only and name not in only: continue
    open(f"{P}/compositions/{name}.html", "w", encoding="utf-8").write(GEN[name]())
    open(f"{P}/index.html", "w", encoding="utf-8").write(index(name, 5 if name == "money" else SC[name]["dur"], v))
    os.makedirs(f"{P}/out", exist_ok=True)
    r = subprocess.run(["node", CLI, "render", "--output", f"{P}/out/f35_{name}.mp4", "--fps", "25", "--quality", "delivery", "--quiet"], cwd=P, capture_output=True, text=True, timeout=900)
    print(name, "ok" if r.returncode == 0 else "FAIL", (r.stdout + r.stderr)[-500:] if r.returncode else "")
