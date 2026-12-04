#!/usr/bin/env python3
"""Два демо-варианта первых 5 с рилса 27: A — светлый как у конкурента, B — тёмный лайм (HyperFrames)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = f"{ROOT}/hf_reel23"
CLI = f"{ROOT}/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
DUR = 5.3
WORDS = [("Один", .15, 0), ("парень", .75, 0), ("запустил", .95, 0), ("ютуб-канал", 1.45, 0), ("без", 2.05, 0), ("лица", 2.15, 1), ("и", 2.6, 0), ("выложил", 2.75, 0), ("всего", 3.15, 0), ("35", 3.45, 1), ("видео", 3.95, 0)]
THEMES = {
 "demoa": dict(bg="radial-gradient(circle at 50% 38%, #ffffff 0%, #eef1f8 52%, #e2e7f2 100%)", ink="#10131c", red="#f0372a", blue="#1d4fd8", card="#ffffff", cardbd="rgba(16,19,28,.10)", shadow="0 30px 60px rgba(20,30,60,.28), 0 4px 10px rgba(20,30,60,.18)", cap="#10131c", capstroke="#ffffff", dot="rgba(240,55,42,.10)", plate="#f0372a", plateink="#fff"),
 "demob": dict(bg="radial-gradient(circle at 50% 42%, #17380c 0%, #0b140a 46%, #070907 84%)", ink="#ffffff", red="#bdff32", blue="#bdff32", card="#10140e", cardbd="rgba(190,255,50,.85)", shadow="0 30px 60px rgba(0,0,0,.65), 0 0 40px rgba(170,255,50,.30)", cap="#ffffff", capstroke="#000000", dot="rgba(190,255,50,.30)", plate="#bdff32", plateink="#0a1006"),
}
def comp(cid, t):
    words = json.dumps(WORDS, ensure_ascii=False)
    return f'''<template>
  <style>
    @font-face {{ font-family: "MnpX"; src: url("assets/fonts/Manrope_800ExtraBold.ttf"); font-weight: 800; }}
    #root {{ position: absolute; inset: 0; overflow: hidden; font-family: "MnpX", sans-serif; background: {t["bg"]}; perspective: 1600px; }}
    #root .dot {{ position: absolute; border-radius: 50%; background: {t["dot"]}; }}
    #root .th {{ position: absolute; width: 520px; height: 292px; border-radius: 26px; overflow: hidden; background: {t["card"]}; border: 3px solid {t["cardbd"]}; box-shadow: {t["shadow"]}; opacity: 0; transform-style: preserve-3d; }}
    #root .th img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
    #root .big {{ position: absolute; left: 0; right: 0; top: 270px; text-align: center; font-weight: 800; font-size: 420px; line-height: 1; color: {t["red"]}; opacity: 0; letter-spacing: -12px; }}
    #root .sub {{ position: absolute; left: 0; right: 0; top: 700px; text-align: center; font-weight: 800; font-size: 96px; color: {t["blue"]}; opacity: 0; letter-spacing: 4px; }}
    #root .plate {{ position: absolute; left: 0; right: 0; top: 330px; display: flex; justify-content: center; opacity: 0; }}
    #root .plate b {{ background: {t["plate"]}; color: {t["plateink"]}; font-size: 92px; padding: 8px 40px 14px; border-radius: 26px; font-weight: 800; box-shadow: 0 20px 40px rgba(0,0,0,.25); }}
    #root .cap {{ position: absolute; left: 0; right: 0; top: 1640px; text-align: center; font-weight: 800; font-size: 86px; color: {t["cap"]}; -webkit-text-stroke: 0; text-shadow: 0 0 0 {t["capstroke"]}; opacity: 0; }}
    #root .cap.k {{ color: {t["red"]}; }}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
    <div id="{cid}-dots"></div>
    <div class="plate" id="{cid}-plate"><b>БЕЗ ЛИЦА</b></div>
    <div id="{cid}-ths"></div>
    <div class="big" id="{cid}-big">0</div>
    <div class="sub" id="{cid}-sub">ВИДЕО</div>
    <div id="{cid}-caps"></div>
  </div>
  <script>
    const WORDS = {words};
    const IM = ["z1","z2","z3","z4","z5","z6","z10","z11","z12"];
    const tl = gsap.timeline({{ paused: true }});
    const dots = document.getElementById("{cid}-dots");
    for (let i = 0; i < 36; i++) {{ const d = document.createElement("div"); d.className = "dot"; const s = 10 + ((i * 53) % 34); d.style.cssText = `width:${{s}}px;height:${{s}}px;left:${{(i * 211) % 1080}}px;top:${{(i * 347) % 1920}}px`; dots.appendChild(d); tl.fromTo(d, {{ y: 0 }}, {{ y: -(100 + (i * 37) % 240), duration: {DUR}, ease: "none" }}, 0); }}
    const ths = document.getElementById("{cid}-ths");
    // веер: 5 карточек
    const FAN = [[-250, 50, -14], [-125, -5, -7], [0, -40, 0], [125, -5, 7], [250, 50, 14]];
    for (let i = 0; i < 9; i++) {{ const e = document.createElement("div"); e.className = "th"; e.id = "{cid}-t" + i; e.innerHTML = `<img src="assets/${{IM[i]}}.jpg"/>`; e.style.left = "280px"; e.style.top = "820px"; ths.appendChild(e); }}
    const GRID = []; for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) GRID.push([(c - 1) * 340, 1080 + r * 190 - 966]);
    for (let i = 0; i < 9; i++) {{
      const id = "#{cid}-t" + i;
      if (i < 5) {{
        const [fx, fy, fr] = FAN[i];
        tl.fromTo(id, {{ opacity: 0, x: 0, y: 700, rotation: 0, scale: 0.6 }}, {{ opacity: 1, x: fx, y: fy, rotation: fr, scale: 1, duration: 0.7, ease: "back.out(1.4)" }}, 0.1 + i * 0.16);
        tl.to(id, {{ x: GRID[i][0], y: GRID[i][1], rotation: 0, scale: 0.6, duration: 0.55, ease: "power3.inOut" }}, 3.2);
      }} else {{
        tl.fromTo(id, {{ opacity: 0, x: GRID[i][0], y: GRID[i][1] + 300, rotation: 0, scale: 0.4 }}, {{ opacity: 1, y: GRID[i][1], scale: 0.6, duration: 0.5, ease: "back.out(1.6)" }}, 3.35 + (i - 5) * 0.08);
      }}
    }}
    tl.fromTo("#{cid}-plate", {{ opacity: 0, scale: 0.6, y: -30 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.35, ease: "back.out(2)" }}, 2.1);
    tl.to("#{cid}-plate", {{ opacity: 0, y: -40, duration: 0.25 }}, 3.1);
    tl.fromTo("#{cid}-big", {{ opacity: 0, scale: 1.4 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.6)" }}, 3.4);
    const st = {{ v: 0 }}; const bigEl = document.getElementById("{cid}-big");
    tl.to(st, {{ v: 35, duration: 0.6, ease: "power2.out", onUpdate() {{ bigEl.textContent = String(Math.round(st.v)); }} }}, 3.4);
    tl.fromTo("#{cid}-sub", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, 3.95);
    const caps = document.getElementById("{cid}-caps");
    WORDS.forEach(([w, t0, k], i) => {{ const e = document.createElement("div"); e.className = "cap" + (k ? " k" : ""); e.textContent = w; caps.appendChild(e); const t1 = i + 1 < WORDS.length ? WORDS[i + 1][1] : {DUR};
      tl.set(e, {{ opacity: 1 }}, t0); tl.set(e, {{ opacity: 0 }}, t1 - 0.001); }});
    window.__timelines["{cid}"] = tl;
  </script>
</template>'''
def index(cid):
    return f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#fff}}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920" data-fps="25">
<div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="0" data-duration="{DUR}" data-track-index="1" data-width="1080" data-height="1920"></div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
for cid, t in THEMES.items():
    open(f"{P}/compositions/{cid}.html", "w", encoding="utf-8").write(comp(cid, t))
    open(f"{P}/index.html", "w", encoding="utf-8").write(index(cid))
    r = subprocess.run(["node", CLI, "render", "--output", f"{P}/out/{cid}_v.mp4", "--fps", "25", "--quality", "delivery", "--quiet"], cwd=P, capture_output=True, text=True, timeout=900)
    print(cid, "ok" if r.returncode == 0 else "FAIL", (r.stdout + r.stderr)[-500:] if r.returncode else "")
