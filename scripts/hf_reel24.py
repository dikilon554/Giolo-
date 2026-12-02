#!/usr/bin/env python3
"""Объёмные сцены рилса 24 (финансовый канал) на HyperFrames; длины и слова из hf_reel23/plan24.json (пишет `PLAN=1 reel24.py`)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = f"{ROOT}/hf_reel23"
CLI = f"{ROOT}/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
plan = json.load(open(f"{P}/plan24.json")); sc = plan["scenes"]; W = plan["words"]
def index(comp, dur, v):
    return f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#080a08}}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1080" data-height="1920" data-fps="25">
<div id="{comp}" data-composition-id="{comp}" data-composition-src="compositions/{comp}.html" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-width="1080" data-height="1920" data-variable-values='{json.dumps(v, ensure_ascii=False)}'></div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
g, s_, t_, l_ = sc["k_donors"], sc["g_studio"], sc["h_timer"], sc["i_limits"]; c_ = sc["j_channel"]
jobs = [
 ("j_channel", "channel", c_["dur"], {"dur": c_["dur"], "v1": max(0.3, W["6"] + 0.2), "v2": max(0.8, W["6"] + 0.9), "v3": max(1.3, W["6"] + 1.5), "circ": max(3.0, W["20"] - 0.1)}),
 ("k_donors", "donors", g["dur"], {"dur": g["dur"], "wm": max(2.0, W["35"] - 0.15), "w1": max(2.6, W["37"] - 0.1), "w2": max(3.2, W["38"] - 0.1), "w3": max(3.8, W["40"] - 0.1)}),
 ("g_studio", "studio", s_["dur"], {"dur": s_["dur"], "t1": W["64"] - 0.1, "t2": W["65"] - 0.1, "t3": W["67"] - 0.1}),
 ("h_timer", "timer", t_["dur"], {"tl": "НА ОДИН РОЛИК", "t1": 9, "t2": 9, "t3": 9, "cards": 0, "ct": max(0.5, t_["dur"] - 0.7), "dur": t_["dur"]}),
 ("i_limits", "chips", l_["dur"], {"tl": "", "tk": "", "c1": "БЕЗ ТОКЕНОВ", "c2": "БЕЗЛИМИТ", "s1": "", "s2": "", "i1": "✕", "i2": "∞", "t1": 0.1, "t2": max(0.9, W["100"] - 0.2), "dur": l_["dur"]}),
]
only = sys.argv[1:]
for name, comp, dur, v in jobs:
    if only and name not in only: continue
    open(f"{P}/index.html", "w", encoding="utf-8").write(index(comp, dur, v))
    r = subprocess.run(["node", CLI, "render", "--output", f"{P}/out/{name}.mp4", "--fps", "25", "--quality", "delivery", "--quiet"], cwd=P, capture_output=True, text=True, timeout=900)
    print(name, "ok" if r.returncode == 0 else "FAIL", (r.stdout + r.stderr)[-400:] if r.returncode else "")
