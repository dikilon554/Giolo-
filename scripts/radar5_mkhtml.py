s = open("radar2.html", encoding="utf-8").read().replace("radar2", "radar5")
CSS = open("/tmp/claude-0/s/528700751458/r3css.txt", encoding="utf-8").read()
s = s.replace("  </style>", CSS + "  </style>", 1)
s = s.replace('<div class="sweep" id="sweep"></div><div class="core"></div></div>',
 '<div class="sweep" id="sweep"></div><div class="core"></div>'
 '<div class="blip" id="q1" style="left:230px;top:-170px"><i></i><img src="assets/radar/av1.jpg"><b>×114</b></div>'
 '<div class="blip" id="q2" style="left:-280px;top:-60px"><i></i><img src="assets/radar/av2.jpg"><b>×78</b></div>'
 '<div class="blip" id="q3" style="left:-120px;top:250px"><i></i><img src="assets/radar/av3.jpg"><b>×38</b></div>'
 '<div class="blip" id="q4" style="left:190px;top:170px"><i></i><img src="assets/radar/kr_av.jpg"><b>×186</b></div></div>'
 '<div class="hcnt" id="hc">найдено каналов: <b id="hcn">0</b></div>')
s = s.replace('<div class="htitle" id="ht">', '<div class="htitle" id="ht" style="top:745px">')
for i, v in ((1, 114), (2, 78), (3, 38), (4, 186)):
    s = s.replace(f'<b>×{v}</b></div></div>', f'<b id="fx{i}">×{v}</b></div></div>', 1)
s = s.replace('<div class="bigline" id="bl">', '<div class="bigline" id="bl" style="font-size:78px">')
s = s.replace('<div class="tg" id="tg">',
 '<div class="ovc" id="ovc"><span>видео: <b id="ov1">0</b> · каналов: <b id="ov2">0</b></span></div>'
 '<div class="mrad" id="mrad"><div class="ring" style="left:-120px;top:-120px;width:240px;height:240px"></div><div class="ring" style="left:-240px;top:-240px;width:480px;height:480px"></div><div class="ring" style="left:-360px;top:-360px;width:720px;height:720px"></div><div class="sweep" id="msw" style="left:-360px;top:-360px;width:720px;height:720px"></div><div class="core"></div>'
 '<div class="mchip" id="m1" style="left:-230px;top:-140px">Control Shift</div><div class="mchip" id="m2" style="left:230px;top:-40px">@beaniesurvives</div><div class="mchip" id="m3" style="left:-60px;top:220px">@daxterru</div></div>'
 '<div class="tg" id="tg">', 1)
old_lt = '<div class="light" id="lt"><div class="a">×186</div><div class="b">103 подписчика — 42,5 тыс. просмотров</div></div>'
assert old_lt in s
s = s.replace(old_lt, '<div class="light" id="lt" style="opacity:1;clip-path:inset(0 100% 0 0)"><div class="a" id="la">×1</div><div class="b">просмотров больше, чем подписчиков</div><div class="bars2">'
 '<div class="br"><span>103 подписчика</span><i id="lb1" style="background:#c9b893"></i></div>'
 '<div class="br"><span>42,5 тыс. просмотров</span><i id="lb2" style="background:linear-gradient(90deg,#b8862f,#e3b65f)"></i></div></div></div>')
s = s.replace('<div class="sc" id="s9"><div class="fin">',
 '<div class="sc" id="s9"><div class="fin"><div class="frad" id="frad"><div class="ring" style="left:-200px;top:-200px;width:400px;height:400px"></div><div class="ring" style="left:-330px;top:-330px;width:660px;height:660px"></div><div class="sweep" id="fsw" style="left:-330px;top:-330px;width:660px;height:660px"></div></div>')
s = s.replace('<div class="url" id="furl">forgeradar.net</div>', '<div class="url" id="furl" style="position:relative">forgeradar.net<div class="rip" id="rp1"></div><div class="rip" id="rp2"></div></div>')
a = s.index('    <div class="sub" id="u1">'); z = s.index('    <svg class="cur" id="cur"')
s = s[:a] + '''    <div class="sub" id="u1"><span>Пишешь <em>тему ниши</em></span></div>
    <div class="sub" id="u1b"><span>Выбираешь, <em>что искать</em></span></div>
    <div class="sub" id="u1c"><span>Переводишь запросы — и <em>запускаешь поиск</em></span></div>
    <div class="sub" id="u2a"><span>Radar прогоняет <em>52 запроса</em></span></div>
    <div class="sub" id="u2"><span>И находит каналы, которые <em>выстрелили</em></span></div>
    <div class="sub" id="u3"><span>Анализ: <em>стоит ли заходить</em> в нишу</span></div>
    <div class="sub" id="u3b"><span>Конкуренты, медиана, хиты — <em>на одном экране</em></span></div>
    <div class="sub" id="u4"><span>Готовый контент-план по <em>залетевшим роликам</em></span></div>
    <div class="sub" id="u4b"><span>Какой длины снимать и <em>как часто выкладывать</em></span></div>
    <div class="sub" id="u5"><span>Добавляешь каналы конкурентов — <em>и следишь</em></span></div>
    <div class="sub" id="u6"><span>Радары каждый день присылают <em>новые каналы</em></span></div>
''' + s[z:]
a = s.index("  <script>"); z = s.index("</template>")
s = s[:a] + "  <script>\n" + open("/tmp/claude-0/s/528700751458/r5script.js", encoding="utf-8").read() + "  </script>\n" + s[z:]
s = s.replace('#root .flash { position: absolute; inset: 0; background: #f6dfa5;', '#root .flash { position: absolute; inset: 0; background: linear-gradient(100deg, rgba(246,223,165,0), #f6dfa5 50%, rgba(246,223,165,0));')
open("radar5.html", "w", encoding="utf-8").write(s); print("ok", len(s))
