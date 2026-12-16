#!/bin/bash
# $1 = composition id, $2 = duration
cat > index.html <<H
<!doctype html>
<html lang="ru"><head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{margin:0;width:1080px;height:1920px;overflow:hidden;background:#000}</style></head><body>
<div id="main" data-composition-id="main" data-start="0" data-duration="$2" data-width="1080" data-height="1920" data-fps="30">
<div id="s" class="clip" data-composition-id="$1" data-composition-src="compositions/$1.html" data-start="0" data-duration="$2" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920"></div>
</div><script>const tl=gsap.timeline({paused:true});window.__timelines["main"]=tl;</script></body></html>
H
