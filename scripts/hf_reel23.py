#!/usr/bin/env python3
"""Рендер объёмных сцен рилса 23 на HyperFrames (длины и слова из hf_reel23/plan.json, его пишет `PLAN=1 reel23.py`)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = f"{ROOT}/hf_reel23"
CLI = f"{ROOT}/.agents/skills/hyperframes/scripts/plugin-cli.mjs"
plan = json.load(open(f"{P}/plan.json")); sc = plan["scenes"]; wa, wb, wt = plan["words_a"], plan["words_b"], plan["words"]
def index(comp, dur, vars_):
    return f'''<!doctype html><html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{{margin:0;padding:0;box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#080a08}}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="{dur:.3f}" data-width="1080" data-height="1920" data-fps="25">
<div id="{comp}" data-composition-id="{comp}" data-composition-src="compositions/{comp}.html" data-start="0" data-duration="{dur:.3f}" data-track-index="1" data-width="1080" data-height="1920" data-variable-values='{json.dumps(vars_, ensure_ascii=False)}'></div></div>
<script>const tl=gsap.timeline({{paused:true}});window.__timelines["main"]=tl;tl.seek(0);</script></body></html>'''
jobs = [
 ("a_chips", "chips", sc["a_chips"]["dur"], {"tl": "ПОЧТИ БЕЗ ", "tk": "ТВОЕГО УЧАСТИЯ", "c1": "БЕЗ КАМЕРЫ", "c2": "БЕЗ МОНТАЖА", "s1": "снимать не нужно", "s2": "монтировать не нужно", "i1": "✕", "i2": "✕", "t1": 0.15, "t2": max(0.9, wa["18"] - 0.5), "dur": sc["a_chips"]["dur"]}),
 ("b_limits", "chips", sc["b_limits"]["dur"], {"tl": "", "tk": "БЕЗЛИМИТ", "c1": "БЕЗ ЛИМИТОВ", "c2": "БЕЗ ТОКЕНОВ", "s1": "", "s2": "", "i1": "∞", "i2": "✕", "t1": 0.0, "t2": max(0.3, wb["51"] - 0.2), "dur": sc["b_limits"]["dur"]}),
 ("c_timer", "timer", sc["c_timer"]["dur"], {"t1": 9, "t2": 9, "t3": 9, "cards": 0, "ct": max(0.45, sc["c_timer"]["dur"] - 0.55), "dur": sc["c_timer"]["dur"]}),
 ("e_machine", "machine", sc["e_machine"]["dur"], {"dur": sc["e_machine"]["dur"]}),
 ("d_upload", "upload", sc["d_upload"]["dur"], {"dur": sc["d_upload"]["dur"]}),
]
only = sys.argv[1:]
for name, comp, dur, v in jobs:
    if only and name not in only: continue
    open(f"{P}/index.html", "w", encoding="utf-8").write(index(comp, dur, v))
    os.makedirs(f"{P}/out", exist_ok=True)
    r = subprocess.run(["node", CLI, "render", "--output", f"{P}/out/{name}.mp4", "--fps", "25", "--quality", "delivery", "--quiet"], cwd=P, capture_output=True, text=True, timeout=900)
    print(name, "ok" if r.returncode == 0 else "FAIL", (r.stdout + r.stderr)[-400:] if r.returncode else "")
