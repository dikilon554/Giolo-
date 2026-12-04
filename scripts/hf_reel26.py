#!/usr/bin/env python3
"""Объёмные сцены рилса 26 (мультики) на HyperFrames; длины и слова из hf_reel23/plan26.json (пишет `PLAN=1 reel26.py`)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = f"{ROOT}/hf_reel23"
CLI = f"{ROOT}/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
plan = json.load(open(f"{P}/plan26.json")); sc = plan["scenes"]; W = plan["words"]
def index(comp, dur, v):
    return f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#080a08}}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1080" data-height="1920" data-fps="25">
<div id="{comp}" data-composition-id="{comp}" data-composition-src="compositions/{comp}.html" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-width="1080" data-height="1920" data-variable-values='{json.dumps(v, ensure_ascii=False)}'></div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
m, n, o, t = sc["m_map"], sc["n_nocam"], sc["o_nodraw"], sc["p_timer"]
jobs = [
 ("m_map", "globe", m["dur"], {"dur": m["dur"], "wEn": max(2.4, W["27"] - 0.1)}),
 ("n_nocam", "nocam", n["dur"], {"dur": n["dur"], "t1": max(1.0, W["44"] - 0.1), "t2": max(1.5, W["46"] - 0.1), "t3": max(2.0, W["48"] - 0.1)}),
 ("o_nodraw", "chips", o["dur"], {"tl": "", "tk": "", "c1": "НЕ РИСОВАТЬ", "c2": "НЕ МОНТИРОВАТЬ", "s1": "", "s2": "", "i1": "✕", "i2": "✕", "t1": 0.05, "t2": max(0.7, W["64"] - 0.15), "dur": o["dur"]}),
 ("p_timer", "timer", t["dur"], {"tl": "ЧЕРЕЗ", "t1": 9, "t2": 9, "t3": 9, "cards": 0, "ct": max(0.4, t["dur"] - 0.6), "dur": t["dur"]}),
]
only = sys.argv[1:]
for name, comp, dur, v in jobs:
    if only and name not in only: continue
    open(f"{P}/index.html", "w", encoding="utf-8").write(index(comp, dur, v))
    r = subprocess.run(["node", CLI, "render", "--output", f"{P}/out/{name}.mp4", "--fps", "25", "--quality", "delivery", "--quiet"], cwd=P, capture_output=True, text=True, timeout=900)
    print(name, "ok" if r.returncode == 0 else "FAIL", (r.stdout + r.stderr)[-400:] if r.returncode else "")
