"""Генератор рилсов №39, №40, №42 по образцу принятого №38 (19.12.2026).
Шаги:  python scripts/gen_reel.py NN html   → hf_ui_test/compositions/{cardsNN,gptNN,fvNN}.html
       bash: mkidx + render (см. scripts/render_reel.sh NN)
       python scripts/gen_reel.py NN build  → монтаж_2026-12-19/рилсNN/рилсNN_<OUT_NAME>.mp4
Заглушки (пока нет материалов пользователя): скрин канала, готовый ролик, миниатюра.
Когда придут: CHANNEL=<папка со скринами> (вручную), READY=<путь> READY_SS=<с> OUT_NAME=рилсNN_v2.
Звук: apad перед каждым loudnorm (правило 18.12, иначе обрезается CTA).
"""
import json, os, re, sys, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HFD = f"{ROOT}/hf_ui_test"; HF = f"{HFD}/out"; CMP = f"{HFD}/compositions"
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SR = 48000; N = "fps=30,format=yuv420p,setsar=1"

GRID = [("a00", "Свой стиль"), ("a01", "Фотореализм"), ("a02", "Документальный"), ("a10", "Ретро фото: 1900–40-е"), ("a11", "Ретро фото: 60-е"),
        ("a12", "Ретро фото: 70-е"), ("fasol", "Фасолька"), ("b12", "Стикмен цветной"), ("kino", "Кино"), ("c3d", "3D-мультфильм"), ("anime", "Аниме"),
        ("akv", "Акварель"), ("komiks", "Комикс"), ("zhiv", "Живопись"), ("b11", "Человечки-история")]
def grid_pos(i):  # экранная точка клика по карточке стиля после прокрутки к S3=1700
    r, c = divmod(i, 3); return ([200, 560, 880][c], 320 + 1370 + r * 273 + 117 - 1700)

CFG = {
 "39": dict(
    dur=59.09, title="Мне не стоит это рассказывать",
    topic="Зима в Средневековье", style=13,  # Живопись
    q1=None, q2="Сценарий для минутного ролика: зима в Средневековье",
    text="Зима в Средневековье была испытанием на выживание. Окна закрывали промасленной тканью, а в домах жили вместе со скотом: животные грели лучше любого камина. Спали все вместе на одной кровати, не раздеваясь. Еду заготавливали с осени: солёное мясо, сушёный горох и ржаной хлеб, который черствел за неделю. Воду брали из колодца, если он не замёрз. Самым трудным был конец зимы, когда запасы заканчивались, и этот месяц называли голодным. И всё же именно зимой у огня рассказывали больше всего историй.",
    feat=dict(t0=5.8, t1=9.6, label="Только нейросеть", head="Без лица и камеры", rows=[("Без лица", 6.1, "face"), ("Без камеры", 6.9, "cam"), ("Без своего голоса", 7.9, "mic")]),
    av=[(0, 5.8), (9.6, 16.1), (49.8, 53.0)], pills=[("Сохрани видео", 9.7, 13.6, 300)],
    ch=(16.1, 20.2), clickT=18.9, pl=(20.2, 22.9), ch2=(22.9, 28.9), ch2label="Вирусное видео",
    gp=(28.9, 34.0), gq2=1.0, gcopy=4.3,
    fv=(34.0, 43.0), fvt=dict(paste=4.5, s1=5.2, fmt=5.9, sc0=6.1, sc1=6.9, sty=7.0, cre=7.9),
    tm=(43.0, 44.6), rd=(44.6, 47.3), up=(47.3, 49.8), dy=None, pr=(53.0, 56.7), cta=56.7),
 "40": dict(
    dur=66.76, title="Девяносто долларов в час",
    topic="Если исчезнет Луна", style=8,  # Кино
    q1="Придумай 5 идей роликов в духе этого канала", q2="Сценарий по второй идее: что будет, если исчезнет Луна",
    ideas=["Что будет, если Земля перестанет вращаться", "Что будет, если исчезнет Луна", "Почему небо голубое, а закат красный", "Что если Солнце погаснет на минуту", "Как на самом деле звучит космос"],
    text="Представь, что однажды ночью Луна просто исчезла. Первым делом изменятся приливы: они станут примерно втрое слабее, потому что их будет создавать только Солнце. Ночи станут намного темнее, и многие животные, которые ориентируются по лунному свету, собьются с пути. Но главное случится через тысячи лет. Луна удерживает наклон земной оси. Без неё ось начнёт раскачиваться, и климат станет непредсказуемым: ледниковые периоды будут сменяться жарой гораздо быстрее, чем сейчас. Получается, маленький спутник держит в равновесии всю нашу планету.",
    feat=None, av=[(0, 15.4), (57.3, 60.5)], pills=[("Сохрани видео", 9.5, 14.2, 300)],
    ch=(15.4, 20.5), clickT=19.2, pl=(20.5, 22.6), ch2=(22.6, 24.2), ch2label="Такой же сделаем",
    gp=(24.2, 33.7), gq1=1.2, gq2=4.6, gcopy=8.8,
    fv=(33.7, 43.7), fvt=dict(paste=5.6, s1=5.9, fmt=6.5, sc0=6.7, sc1=7.4, sty=7.5, cre=8.5),
    tm=(43.7, 45.2), rd=(45.2, 47.1), up=(47.1, 48.6),
    dy=dict(t0=48.6, t1=57.3, head="По 2 ролика в день", ht=49.3, rows=[("Без лимитов", 51.6), ("Без токенов", 52.2), ("Больше роликов — больше дохода", 54.8)]),
    pr=(60.5, 64.3), cta=64.3),
 "42": dict(
    dur=73.41, title="Самая простая подработка",
    topic="Странные профессии Древнего Рима", style=14,  # Человечки-история
    q1="Предложи 5 тем для роликов, похожих на этот канал", q2="Сценарий по второй теме: странные профессии Древнего Рима",
    ideas=["Как римляне чистили зубы", "Странные профессии Древнего Рима", "Что ели гладиаторы", "Как работали римские бани", "Почему Рим пал на самом деле"],
    text="В Древнем Риме были профессии, о которых сегодня странно даже подумать. Например, номенклатор: раб, который ходил рядом с хозяином и шёпотом подсказывал имена встречных людей. Были профессиональные плакальщицы, которых нанимали на похороны, чтобы громко рыдать. А сукновалы стирали одежду в моче, потому что аммиак отлично отбеливал ткань, и мочу собирали в общественных уборных. Император Веспасиан даже ввёл на неё налог. Отсюда и пошла фраза: деньги не пахнут.",
    feat=dict(t0=15.6, t1=19.9, label="Подработка", head="Без продаж", rows=[("Ничего не продаёшь", 15.7, "no"), ("20–45 минут в день", 16.4, "clock")]),
    av=[(0, 15.6), (19.9, 26.0), (64.0, 67.2)], pills=[("Сохрани видео", 22.2, 25.9, 300)],
    ch=(26.0, 30.5), clickT=29.3, pl=(30.5, 32.8), ch2=(32.8, 34.3), ch2label="Такой же сделаем",
    gp=(34.3, 44.0), gq1=1.0, gq2=5.0, gcopy=8.9,
    fv=(44.0, 52.7), fvt=dict(paste=4.3, s1=4.7, fmt=5.8, sc0=5.95, sc1=6.55, sty=6.65, cre=7.7),
    tm=(52.7, 54.2), rd=(54.2, 56.2), up=(56.2, 57.5),
    dy=dict(t0=57.5, t1=64.0, head="Выкладывай регулярно", ht=60.0, rows=[("Без лимитов", 58.3), ("Больше просмотров и выплат", 61.6)]),
    pr=(67.2, 71.0), cta=71.0),
}

ICON = {"face": '<circle cx="12" cy="9" r="4" stroke="#3a3631" stroke-width="1.7" fill="none"/><path d="M4.5 20c1.2-3.6 4-5.2 7.5-5.2s6.3 1.6 7.5 5.2" stroke="#3a3631" stroke-width="1.7" fill="none" stroke-linecap="round"/>',
        "cam": '<rect x="3" y="7" width="13" height="10" rx="2.5" stroke="#3a3631" stroke-width="1.7" fill="none"/><path d="M16 11l5-3v8l-5-3" stroke="#3a3631" stroke-width="1.7" fill="none" stroke-linejoin="round"/>',
        "mic": '<rect x="9" y="3" width="6" height="11" rx="3" stroke="#3a3631" stroke-width="1.7" fill="none"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21" stroke="#3a3631" stroke-width="1.7" fill="none"/>',
        "clock": '<circle cx="12" cy="12" r="8" stroke="#3a3631" stroke-width="1.7" fill="none"/><path d="M12 8v4l3 2" stroke="#3a3631" stroke-width="1.7" fill="none" stroke-linecap="round"/>',
        "no": '<circle cx="12" cy="12" r="8" stroke="#3a3631" stroke-width="1.7" fill="none"/><path d="M6.5 6.5l11 11" stroke="#3a3631" stroke-width="1.7"/>'}
def svg(k): return f'<svg viewBox="0 0 24 24">{ICON[k]}</svg>'

def placeholder_img(path, w, h, lines, big=64):
    im = Image.new("RGB", (w, h), (20, 20, 22)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((int(w * .08), int(h * .3), int(w * .92), int(h * .7)), 40, outline=(214, 178, 84), width=5)
    y = int(h * .38)
    for i, t in enumerate(lines):
        f = ImageFont.truetype(MX if i == 0 else MS, big if i == 0 else int(big * .62))
        d.text((w / 2 - f.getlength(t) / 2, y), t, font=f, fill=(243, 217, 138) if i == 0 else (200, 200, 195)); y += int(big * 1.3)
    im.save(path)

# ---------------------------------------------------------------- HTML
def gen_html(n, c):
    A = f"{HFD}/assets/r{n}"; os.makedirs(A, exist_ok=True)
    placeholder_img(f"{A}/thumb.jpg", 640, 640, ["ГОТОВЫЙ РОЛИК", "миниатюра — позже"], 52)
    # ---- cards: локальное время = время видео
    s38 = open(f"{CMP}/cards38.html", encoding="utf-8").read()
    head = s38[:s38.index('  <div id="root"')].replace("cards38", f"cards{n}")
    ys = s38[s38.index('      <div class="ys" id="ys">'):s38.index('      <div class="toast"')]
    ys = re.sub(r'<b>[^<]*</b><span>⋮', f'<b>{c["topic"]}</b><span>⋮', ys, count=1).replace("assets/r38/thumb.jpg", f"assets/r{n}/thumb.jpg").replace("древние_люди.mp4", f"rolik_{n}.mp4")
    P = s38[s38.index('<div class="card row" id="p1"'):s38.index('    </div>', s38.index('<div class="card row" id="p3"'))]
    D = c["dur"]
    b = [f'  <div id="root" data-composition-id="cards{n}" data-width="1080" data-height="1920">',
         '    <div class="dots" id="dots"></div><div class="vign"></div>',
         '    <svg class="cur" id="cur" viewBox="0 0 28 40"><path d="M2 2 L2 31 L9 24.5 L13.6 35.5 L18 33.6 L13.5 22.8 L22.6 22.8 Z" fill="#111" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/></svg>']
    js = []
    if c.get("feat"):
        f = c["feat"]
        b.append(f'    <div class="sc" id="sF"><div class="lbl"><span class="pill">{f["label"]}</span></div><div class="h" id="hF">{f["head"]}<i></i></div>')
        for i, (t, tt, ic) in enumerate(f["rows"]):
            b.append(f'      <div class="card row" id="fr{i}" style="top:{620 + i * 230}px"><div class="ic">{svg(ic)}</div><div class="t">{t}</div></div>')
        b.append('    </div>')
        js.append(f'scene("#sF", {f["t0"]}, {f["t1"]}); inHead("#hF", {f["t0"] + .05});')
        for i, (t, tt, ic) in enumerate(f["rows"]): js.append(f'inCard("#fr{i}", {tt - .15});')
    # канал-заглушка (часть 1 и 2 одной сценой; посередине — плашка «Сколько платит»)
    cards6 = "".join(f'<div class="card" id="v{i}" style="left:{90 + (i % 2) * 470}px;top:{640 + (i // 2) * 320}px;width:430px;height:290px;overflow:hidden"><div style="height:200px;background:linear-gradient(135deg,#e9e3d7,#d9d1c2);display:flex;align-items:center;justify-content:center"><svg width="70" height="70" viewBox="0 0 24 24"><circle cx="12" cy="12" r="11" fill="rgba(36,34,31,.18)"/><path d="M10 8v8l6-4z" fill="#fffdf9"/></svg></div><div style="padding:16px 22px;font-weight:800;font-size:28px;color:#6f695f">Вирусное видео {i + 1}</div></div>' for i in range(6))
    b.append(f'''    <div class="sc" id="sC">
      <div class="lbl"><span class="pill">YouTube · популярный канал</span></div>
      <div class="card chc" id="chc" style="top:330px;opacity:0"><div style="position:absolute;left:32px;top:30px;width:160px;height:160px;border-radius:50%;background:#e2dbcc"></div><div class="n">Популярный канал</div><div class="m">миллионы просмотров · скрин пришлёшь</div></div>
      {cards6}
      <div class="note" id="nC" style="left:110px;top:1600px">вот этот!</div>
      <div style="position:absolute;right:40px;top:200px;background:#e0402a;color:#fff;font-weight:800;font-size:26px;padding:8px 18px;border-radius:14px">ЗАГЛУШКА</div>
      <div class="h" id="hC2" style="top:1640px;opacity:0;font-size:64px">{c["ch2label"]}<i></i></div>
    </div>''')
    c0, c1 = c["ch"][0], c["ch2"][1]; k = c["clickT"]
    js.append(f'scene("#sC", {c0}, {c1}); inCard("#chc", {c0 + .05});')
    js.append(f'[0,1,2,3,4,5].forEach(i => inCard("#v" + i, {c0 + .5} + i * .1));')
    js.append(f'tl.fromTo("#cur", {{ x: 760, y: 1700, opacity: 0 }}, {{ opacity: 1, duration: .1 }}, {k - .7}); move(300, 790, {k - .6}, .45); click({k});')
    js.append(f'tl.to("#v0", {{ scale: 1.04, boxShadow: "0 0 0 5px #e0402a, 0 30px 70px rgba(70,55,30,.18)", duration: .3 }}, {k + .03}); note("#nC", {k + .1});')
    js.append(f'tl.to(["#v1","#v2","#v3","#v4","#v5"], {{ opacity: .3, duration: .3 }}, {k + .1}); tl.to("#cur", {{ opacity: 0, duration: .2 }}, {k + .7});')
    js.append(f'tl.to("#v0", {{ x: 215, y: -10, scale: 1.55, duration: .6, ease: "power3.inOut" }}, {c["ch2"][0] + .05}); tl.to(["#v1","#v2","#v3","#v4","#v5","#nC"], {{ opacity: 0, duration: .3 }}, {c["ch2"][0] + .05}); inHead("#hC2", {c["ch2"][0] + .3});')
    # таймер
    t0 = c["tm"][0]; td = c["tm"][1] - t0
    b.append('''    <div class="sc" id="sT"><div class="lbl"><span class="pill">Forge Vision</span></div><div class="h" id="hT">Ролик готов через<i></i></div>
      <div class="card sw" id="sw"><div class="tm" id="tm">00:00</div><div class="pb"><div id="pbar"></div></div>
        <div class="stg"><div class="chip2 good" id="c1">Озвучка ✓</div><div class="chip2 good" id="c2">Картинки ✓</div><div class="chip2 good" id="c3">Монтаж ✓</div></div></div>
      <div class="note" id="nT" style="left:330px;top:1100px">готово!</div></div>''')
    js.append(f'scene("#sT", {t0}, {c["tm"][1]}); inHead("#hT", {t0 + .02}); inCard("#sw", {t0 + .05});')
    cnt = max(.8, td - .45)
    js.append(f'const TM = {{ s: 0 }}; tl.to(TM, {{ s: 900, duration: {cnt:.2f}, ease: "power1.in", onUpdate: () => {{ const m = Math.floor(TM.s / 60), s = Math.floor(TM.s % 60); document.getElementById("tm").textContent = String(m).padStart(2, "0") + ":" + String(s).padStart(2, "0"); }} }}, {t0 + .12});')
    js.append(f'tl.to("#pbar", {{ width: "100%", duration: {cnt:.2f}, ease: "power1.in" }}, {t0 + .12}); ["#c1","#c2","#c3"].forEach((x, i) => tl.to(x, {{ opacity: 1, duration: .1 }}, {t0 + .3} + i * {cnt / 3:.2f}));')
    js.append(f'tl.to("#pbar", {{ backgroundColor: "#2f9e62", duration: .2 }}, {t0 + .12 + cnt}); note("#nT", {t0 + .12 + cnt});')
    # загрузка
    u = c["up"][0]
    b.append(f'    <div class="sc" id="sU"><div class="lbl"><span class="pill">YouTube Studio</span></div>\n{ys}      <div class="toast" id="toast"><i><svg width="22" height="22" viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#fff" stroke-width="3" fill="none"/></svg></i>Видео опубликовано</div></div>')
    js.append(f'scene("#sU", {u}, {c["up"][1]}); inCard("#ys", {u});')
    js.append(f'const UP = {{ v: 60 }}; tl.to(UP, {{ v: 100, duration: .6, ease: "power1.inOut", onUpdate: () => {{ document.getElementById("up1").textContent = UP.v >= 99.5 ? "Загрузка завершена · проверки пройдены" : "Загрузка… " + Math.round(UP.v) + "%"; }} }}, {u + .1});')
    js.append(f'tl.fromTo("#ubar", {{ width: "60%" }}, {{ width: "100%", duration: .6, ease: "power1.inOut" }}, {u + .1}); tl.to("#ubar", {{ backgroundColor: "#2ba640", duration: .1 }}, {u + .7});')
    js.append(f'tl.set("#cur", {{ x: 760, y: 1500 }}, {u}); tl.to("#cur", {{ opacity: 1, duration: .1 }}, {u + .05}); move(168, 912, {u + .08}, .3); click({u + .4});')
    js.append(f'tl.to("#r4", {{ borderColor: "#065fd4", duration: .1 }}, {u + .44}); tl.to("#r4b", {{ scale: 1, duration: .18, ease: "back.out(3)" }}, {u + .44});')
    js.append(f'move(850, 1150, {u + .52}, .3); click({u + .86}); tl.to("#pubb", {{ scale: .94, backgroundColor: "#0b4fb0", duration: .07 }}, {u + .86}); tl.to("#pubb", {{ scale: 1, duration: .15 }}, {u + .94});')
    js.append(f'tl.to("#cur", {{ opacity: 0, duration: .15 }}, {u + 1.05}); tl.fromTo("#toast", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: .22, ease: "power3.out" }}, {u + .96});')
    # «по 2 ролика в день»
    if c.get("dy"):
        dd = c["dy"]
        b.append(f'    <div class="sc" id="sD"><div class="lbl"><span class="pill">Без ограничений</span></div><div class="h" id="hD">{dd["head"]}<i></i></div>')
        for i, (t, tt) in enumerate(dd["rows"]):
            b.append(f'      <div class="card row" id="d{i}" style="top:{620 + i * 230}px"><div class="ic">{svg("clock" if i == 1 else "cam")}</div><div class="t" style="font-size:{44 if len(t) > 16 else 52}px">{t}</div><div class="tag ok" id="dt{i}">✓</div></div>')
        b.append('    </div>')
        js.append(f'scene("#sD", {dd["t0"]}, {dd["t1"]}); inHead("#hD", {dd["ht"] - .2});')
        for i, (t, tt) in enumerate(dd["rows"]): js.append(f'inCard("#d{i}", {tt - .2}); pop("#dt{i}", {tt + .15});')
    # промокоды
    p0 = c["pr"][0]
    b.append(f'    <div class="sc" id="sP"><div class="lbl"><span class="pill">Первым пользователям</span></div><div class="h" id="hP">Сейчас раздают<i></i></div>\n      {P}\n    </div>')
    js.append(f'scene("#sP", {p0}, {c["pr"][1] + .3}); inHead("#hP", {p0 + .05});')
    js.append(f'[["#p1", "#q1p", .5], ["#p2", "#q2p", 1.1], ["#p3", "#q3p", 2.0]].forEach(([p, q, t]) => {{ inCard(p, {p0} + t - .2); tl.fromTo(q, {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .4, ease: "back.out(2.6)" }}, {p0} + t + .35); }});')
    b.append('  </div>')
    script = f'''  <script>
    const tl = gsap.timeline({{ paused: true }});
    tl.fromTo("#dots", {{ x: 0, y: 0 }}, {{ x: -50, y: -80, duration: {D}, ease: "none" }}, 0);
    function inCard(sel, t) {{ tl.fromTo(sel, {{ y: 70, scale: .95, rotationX: 8, opacity: 0 }}, {{ y: 0, scale: 1, rotationX: 0, opacity: 1, duration: .75, ease: "expo.out" }}, t); }}
    function inHead(sel, t) {{ tl.fromTo(sel, {{ y: 24, opacity: 0, filter: "blur(8px)" }}, {{ y: 0, opacity: 1, filter: "blur(0px)", duration: .5, ease: "power3.out" }}, t); }}
    function scene(id, t0, t1) {{ tl.set(id, {{ opacity: 1 }}, t0); tl.to(id, {{ opacity: 0, scale: .96, filter: "blur(6px)", duration: .25, ease: "power2.in" }}, t1 - .25); }}
    function note(sel, t) {{ tl.fromTo(sel, {{ opacity: 0, clipPath: "inset(0 100% 0 0)" }}, {{ opacity: 1, clipPath: "inset(0 0% 0 0)", duration: .45, ease: "power2.out" }}, t); }}
    function pop(sel, t) {{ tl.fromTo(sel, {{ opacity: 0, scale: .6 }}, {{ opacity: 1, scale: 1, duration: .35, ease: "back.out(2.6)" }}, t); }}
    function move(x, y, t, d) {{ tl.to("#cur", {{ x: x, duration: d, ease: "power3.inOut" }}, t); tl.to("#cur", {{ y: y, duration: d, ease: "back.out(1.2)" }}, t); }}
    function click(t) {{ tl.to("#cur", {{ scale: .86, duration: .07, transformOrigin: "0 0" }}, t); tl.to("#cur", {{ scale: 1, duration: .1 }}, t + .08); }}
    {chr(10).join("    " + x for x in js)}
    window.__timelines["cards{n}"] = tl;
  </script>
</template>
'''
    open(f"{CMP}/cards{n}.html", "w", encoding="utf-8").write(head + "\n".join(b) + "\n" + script)

    # ---- ChatGPT: локальное время 0 = начало сцены
    g = open(f"{CMP}/gpt38.html", encoding="utf-8").read().replace("gpt38", f"gpt{n}")
    sents = re.split(r'(?<=[.!?])\s+', c["text"]); k4 = max(1, len(sents) // 4)
    paras = [" ".join(sents[i:i + k4]) for i in range(0, len(sents), k4)]
    g = re.sub(r'    const L = \[.*?\];', '    const L = ' + json.dumps(paras, ensure_ascii=False) + ';', g, count=1, flags=re.S)
    g = g.replace("Сценарий · Древние люди", f"Сценарий · {c['topic']}")
    gd = c["gp"][1] - c["gp"][0]
    g = g.replace('duration: 9.4, ease: "sine.inOut"', f'duration: {gd:.2f}, ease: "sine.inOut"')
    if c.get("q1"):
        ideas = "".join(f'<div class="ln">{i + 1}. {t}</div>' for i, t in enumerate(c["ideas"]))
        g = re.sub(r'(<div class="card" id="card1"[^>]*><div class="hd">)[^<]*(</div>).*?(</div>\s*<div class="bubble" id="bubble2")', lambda m: m.group(1) + "Ответ ChatGPT · 5 идей" + m.group(2) + ideas + m.group(3), g, count=1, flags=re.S)
        g = g.replace("Придумай 5 идей роликов в стиле этого канала", c["q1"])
        g = re.sub(r'(<div class="bubble" id="bubble2"[^>]*>)[^<]*', lambda m: m.group(1) + c["q2"], g, count=1)
        body = f'''    tl.to("#hello", {{ opacity: 0, y: -20, duration: 0.2 }}, {c["gq1"] + 1.2});
    const TS1 = typeMsg({json.dumps(c["q1"], ensure_ascii=False)}, {c["gq1"]});
    tl.fromTo("#bubble", {{ y: 40, opacity: 0, scale: 0.96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }}, TS1 + 0.08);
    thinking(TS1 + 0.3);
    tl.fromTo("#card1", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power2.out" }}, TS1 + 0.6);
    tl.to("#cur", {{ x: 700, y: 1380, duration: 0.5, ease: "power2.inOut" }}, {c["gq2"] - .4});
    const TS2 = typeMsg({json.dumps(c["q2"], ensure_ascii=False)}, {c["gq2"]});
    tl.to("#chat", {{ y: -300, duration: 0.4, ease: "power2.inOut" }}, TS2 + 0.2);
    tl.fromTo("#bubble2", {{ y: 40, opacity: 0, scale: 0.96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }}, TS2 + 0.08);
    thinking(TS2 + 0.3);
    const W0 = TS2 + 0.85;
'''
    else:  # один запрос: сразу сценарий; ответ под первым пузырём
        g = g.replace("Придумай 5 идей роликов в стиле этого канала", c["q2"])
        g = re.sub(r'<div class="card" id="card1".*?</div></div>\s*<div class="bubble" id="bubble2"[^>]*>[^<]*</div>\s*', '', g, count=1, flags=re.S)
        g = g.replace('<div class="card" id="card" style="top:730px">', '<div class="card" id="card" style="top:200px">')
        body = f'''    tl.to("#hello", {{ opacity: 0, y: -20, duration: 0.2 }}, {c["gq2"] + .8});
    const TS2 = typeMsg({json.dumps(c["q2"], ensure_ascii=False)}, {c["gq2"]});
    tl.fromTo("#bubble", {{ y: 40, opacity: 0, scale: 0.96 }}, {{ y: 0, opacity: 1, scale: 1, duration: 0.45, ease: "expo.out" }}, TS2 + 0.08);
    thinking(TS2 + 0.3);
    const W0 = TS2 + 0.6;
'''
    sp = max(0.9, min(1.4, c["gcopy"] - 0.15 - (0)))  # длительность «печати» ответа
    body += f'''    const Wn = words.length, span = Math.max(0.8, Math.min(1.3, {c["gcopy"]} - 0.2 - W0));
    tl.fromTo("#card", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }}, W0 - 0.1);
    tl.fromTo("#card", {{ clipPath: "inset(0px 0px 92% 0px round 34px)" }}, {{ clipPath: "inset(0px 0px 0% 0px round 34px)", duration: span, ease: "none" }}, W0);
    words.forEach((w, i) => {{ tl.to(w, {{ opacity: 1, duration: 0.08 }}, W0 + span * i / Wn); }});
    tl.to("#chat", {{ y: {"-760" if c.get("q1") else "-300"}, duration: 1.3, ease: "power2.inOut" }}, W0 + 0.2);
    const TC = {c["gcopy"]};
    tl.to("#cur", {{ x: 120, y: 760, duration: 0.25, ease: "power2.inOut" }}, TC - 0.3);
    words.forEach((w, i) => {{ tl.set(w, {{ className: "w sel" }}, TC + 0.32 * i / Wn); }});
    tl.to("#cur", {{ x: 900, y: 1000, duration: 0.32, ease: "none" }}, TC);
    tl.fromTo("#toast", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.2, ease: "power2.out" }}, TC + 0.38);
'''
    a = g.index("    // Запрос 1"); z = g.index('    window.__timelines')
    g = g[:a] + body + g[z:]
    open(f"{CMP}/gpt{n}.html", "w", encoding="utf-8").write(g)

    # ---- Forge Vision: локальное 0 = начало заставки (0–2 с заставка, дальше приложение)
    f = open(f"{CMP}/fv38.html", encoding="utf-8").read().replace("fv38", f"fv{n}")
    f = re.sub(r'(<div class="tx" id="tx" style="opacity:0">).*?(</div>)', lambda m: m.group(1) + c["text"] + m.group(2), f, count=1, flags=re.S)
    items = [f'            <div class="st"{" id=\"sPhoto\"" if i == c["style"] else ""}><img src="assets/thumbs/{a_}.png"><span>{t}</span>{"<div class=\"ring\" id=\"sRing\"></div>" if i == c["style"] else ""}</div>' for i, (a_, t) in enumerate(GRID)]
    g0 = f.index('          <div class="grid">') + len('          <div class="grid">\n'); g1 = f.index('          </div>\n        </div>\n      </div>\n      <div class="fade">')
    f = f[:g0] + "\n".join(items) + "\n" + f[g1:]
    T = c["fvt"]; fd = c["fv"][1] - c["fv"][0]; sx, sy_ = grid_pos(c["style"])
    s0 = f.index("    tl.fromTo(\"#cam\""); s1 = f.index("    window.__timelines")
    fj = f'''    tl.fromTo("#cam", {{ scale: 1.0 }}, {{ scale: 1.03, duration: {fd:.2f}, ease: "sine.inOut" }}, 0);
    gsap.set("#kVideo", {{ boxShadow: GOLD, color: "#e3c16e", backgroundColor: "#111313" }}); gsap.set("#kPhoto", {{ boxShadow: NONE, color: "#e5e5de", backgroundColor: "#1e1f22" }});
    tl.fromTo("#cur", {{ x: 600, y: 1000, opacity: 0 }}, {{ opacity: 1, duration: 0.08 }}, 1.9);
    move(470, sy(500, 0), 2.1, 0.3); click(2.5);
    tl.to("#ta", {{ boxShadow: "inset 0 0 0 2px #5b5c5f", duration: 0.1 }}, 2.52);
    tl.to("#ph", {{ opacity: 0, duration: 0.06 }}, {T["paste"] - .05});
    tl.fromTo("#tx", {{ opacity: 0, y: 6 }}, {{ opacity: 1, y: 0, duration: 0.15, ease: "power2.out" }}, {T["paste"]});
    const C = {{ v: 0 }};
    tl.to(C, {{ v: {len(c["text"])}, duration: 0.25, ease: "power2.out", onUpdate: () => {{ document.getElementById("cnt").textContent = Math.round(C.v) + " / 150000"; }} }}, {T["paste"]});
    tl.to("#ta", {{ boxShadow: "inset 0 0 0 2px #26272a", duration: 0.2 }}, {T["paste"] + .3});
    tl.to("#content", {{ y: -S1, duration: 0.35, ease: "power3.inOut" }}, {T["s1"]});
    move(440, sy(832, S1), {T["fmt"] - .3}, 0.25);
    click({T["fmt"]}); press("#f916", {T["fmt"]});
    tl.to("#f169", {{ boxShadow: NONE, color: "#e5e5de", backgroundColor: "#1e1f22", duration: 0.15 }}, {T["fmt"] + .04});
    tl.to("#f916", {{ boxShadow: GOLD, color: "#e3c16e", backgroundColor: "#111313", duration: 0.15 }}, {T["fmt"] + .04});
    // пролистывание сетки стилей (сверху Фотореализм, Документальный → вниз)
    tl.to("#content", {{ y: -S3, duration: {T["sc1"] - T["sc0"]:.2f}, ease: "power1.inOut" }}, {T["sc0"]});
    move({sx}, {sy_}, {T["sty"] - .18}, 0.15);
    click({T["sty"]}); press("#sPhoto", {T["sty"]});
    tl.to("#sRing", {{ opacity: 1, duration: 0.12 }}, {T["sty"] + .04});
    move(600, 1410, {T["cre"] - .3}, 0.2);
    click({T["cre"]}); press("#btn", {T["cre"]});
    tl.to("#bt", {{ opacity: 0, duration: 0.1 }}, {T["cre"] + .05});
    tl.to("#track", {{ opacity: 1, duration: 0.1 }}, {T["cre"] + .05});
    tl.fromTo("#fill", {{ scaleX: 0 }}, {{ scaleX: 0.03, duration: 0.01 }}, {T["cre"] + .05});
    tl.to("#pl1", {{ opacity: 1, duration: 0.12 }}, {T["cre"] + .1});
    tl.to("#cur", {{ opacity: 0, duration: 0.15 }}, {T["cre"] + .2});
    tl.fromTo("#note", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25, ease: "power2.out" }}, {T["cre"] + .2});
'''
    f = f[:s0] + fj + f[s1:]
    open(f"{CMP}/fv{n}.html", "w", encoding="utf-8").write(f)
    print("html ok", n, "durs:", D, f"{gd:.2f}", f"{fd:.2f}")

# ---------------------------------------------------------------- сборка
def build(n, c):
    OUT = f"{ROOT}/монтаж_2026-12-19/рилс{n}"; os.makedirs(OUT, exist_ok=True)
    TMP = f"/tmp/claude-0/s/528700751458/scratchpad/r{n}build"; os.makedirs(TMP, exist_ok=True)
    NAME = os.environ["OUT_NAME"]  # обязателен (правило 18.12: не перезаписывать старые версии)
    READY = os.environ.get("READY"); RSS = float(os.environ.get("READY_SS", "0"))
    D = c["dur"]; AV = f"{S}/рилс{n}/{n}_аватар.mp4"
    PH = f"{TMP}/ready_ph.png"; placeholder_img(PH, 1080, 1920, ["ГОТОВЫЙ РОЛИК", c["topic"], "пришли из Forge Vision —", "вставлю лучший момент"], 64)
    INP = [AV, f"{HF}/cards{n}.mp4", f"{HF}/gpt{n}.mp4", f"{HF}/fv{n}.mp4", f"{S}/общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4", READY or PH, f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4", f"{HF}/intro37.mp4"]
    def cs(i, a, b): return (i, f"trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,{N}")
    FIT = ("trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,split[rb{k}][rf{k}];[rb{k}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:6,eq=brightness=-0.06[rbb{k}];"
           "[rf{k}]scale=1080:-2:flags=lanczos[rff{k}];[rbb{k}][rff{k}]overlay=0:(H-h)/2," + N)
    # раскладка по времени: список (start, end, сегмент)
    plan = []
    for a, b in c["av"]: plan.append((a, b, cs(0, a, b)))
    if c.get("feat"): plan.append((c["feat"]["t0"], c["feat"]["t1"], cs(1, c["feat"]["t0"], c["feat"]["t1"])))
    plan.append((c["ch"][0], c["ch"][1], cs(1, *c["ch"])))
    plan.append((c["pl"][0], c["pl"][1], (4, "FIT0", 0, c["pl"][1] - c["pl"][0])))
    plan.append((c["ch2"][0], c["ch2"][1], cs(1, *c["ch2"])))
    plan.append((c["gp"][0], c["gp"][1], cs(2, 0, c["gp"][1] - c["gp"][0])))
    plan.append((c["fv"][0], c["fv"][0] + 2.0, (7, f"trim=0:2.0,setpts=PTS-STARTPTS,{N}")))
    plan.append((c["fv"][0] + 2.0, c["fv"][1], cs(3, 2.0, c["fv"][1] - c["fv"][0])))
    plan.append((c["tm"][0], c["tm"][1], cs(1, *c["tm"])))
    rlen = c["rd"][1] - c["rd"][0]
    if READY:
        w, h = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", READY], capture_output=True, text=True).stdout.strip().split(","))
        plan.append((c["rd"][0], c["rd"][1], (5, "FIT0", RSS, RSS + rlen) if w > h else (5, f"trim={RSS:.3f}:{RSS + rlen:.3f},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{N}")))
    else:
        plan.append((c["rd"][0], c["rd"][1], (5, f"trim=0:{rlen:.3f},setpts=PTS-STARTPTS,{N}")))
    plan.append((c["up"][0], c["up"][1], cs(1, *c["up"])))
    if c.get("dy"): plan.append((c["dy"]["t0"], c["dy"]["t1"], cs(1, c["dy"]["t0"], c["dy"]["t1"])))
    plan.append((c["pr"][0], c["pr"][1], cs(1, *c["pr"])))
    plan.append((c["cta"], D, (6, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{D - c['cta']:.3f},setpts=PTS-STARTPTS,{N}")))
    plan.sort(key=lambda x: x[0])
    t = 0
    for a, b, _ in plan:
        assert abs(a - t) < 0.02, f"дыра/наложение на {t:.2f} → {a:.2f}"; t = b
    assert abs(t - D) < 0.02, (t, D)
    segs = []
    for k, (a, b, sg) in enumerate(plan):
        if sg[1] == "FIT0": segs.append((sg[0], FIT.format(a=sg[2], b=sg[3], k=k)))
        else: segs.append(sg)
    # субтитры по одному слову, ключевые зелёным; во время готового ролика — без субтитров (если он со своими)
    W = [w for w in json.load(open(f"{ROOT}/монтаж_слова/{n}_аватар.words.json", encoding="utf-8"))["words"] if w["start"] < D - 0.25]
    KEY = {"ютуб", "youtube", "миллион", "миллионы", "миллионов", "gpt", "forge", "vision", "forgevision", "15", "минут", "лимитов", "токенов", "промокоды", "бесплатный",
           "шапке", "профиля", "сохрани", "лица", "камеры", "голоса", "нейросеть", "просмотров", "просмотры", "копируешь", "2", "20", "45", "лайк", "готов", "ролик"}
    AVON = c["av"]; NOSUB = c["rd"] if READY else (0, 0)
    def sub_png(i, txt, key):
        size = 92; f = ImageFont.truetype(FM, size)
        while f.getlength(txt) > 960 and size > 50: size -= 4; f = ImageFont.truetype(FM, size)
        im = Image.new("RGBA", (1080, 180), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
        dr.text((540 - f.getlength(txt) / 2, 30), txt, font=f, fill=(57, 230, 115, 255) if key else (255, 255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0, 255))
        p = f"{TMP}/sub{i:03d}.png"; im.save(p); return p
    subs = []
    for i, w in enumerate(W):
        a = w["start"]; b = W[i + 1]["start"] if i + 1 < len(W) else D
        b = min(b - 0.02, w["end"] + 0.35)
        if NOSUB[0] - 0.05 <= a < NOSUB[1] - 0.05: continue
        if a < NOSUB[0] < b: b = NOSUB[0]
        word = w["word"].replace("ForgeVision", "Forge Vision").strip().strip(",.?!«»").upper()
        k = re.sub(r"[^\wё]", "", w["word"].lower()) in KEY
        subs.append((sub_png(i, word, k), a, b, 1240 if any(x <= a < y for x, y in AVON) else 1560))
    def pill(txt, path):
        f = ImageFont.truetype(MX, 44); w = int(f.getlength(txt)) + 170
        im = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((20, 30, w + 20, 130), 50, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
        dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 20, 120), 50, fill=(255, 253, 249, 255))
        dr.ellipse((44, 40, 104, 100), fill=(47, 158, 98)); dr.line((60, 71, 71, 82, 90, 58), fill=(255, 255, 255), width=7, joint="curve")
        dr.text((124, 42), txt, font=f, fill=(36, 34, 31)); im.save(path); return im.size[0]
    PW = [pill(t, f"{TMP}/p{i}.png") for i, (t, *_) in enumerate(c["pills"])]
    # звуки
    def rd(p):
        w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
    KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
    rng = np.random.default_rng(int(n))
    def tock(f=520, dur=0.12):
        t = np.arange(int(SR * dur)) / SR; e = np.exp(-t * 45) * (1 - np.exp(-t * 900))
        return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * e
    def whoosh(dur, hi=900):
        n_ = int(SR * dur); X = np.fft.rfft(rng.standard_normal(n_)); fr = np.fft.rfftfreq(n_, 1 / SR)
        X *= 1 / (1 + (fr / hi) ** 4) / (1 + (200 / np.maximum(fr, 1)) ** 4); x = np.fft.irfft(X, n_); tt = np.linspace(0, 1, n_)
        return x * np.sin(np.pi * tt) ** 2 / np.max(np.abs(x))
    sfx = np.zeros(int(SR * D) + SR)
    def add(t, x, g):
        i = int(t * SR); m = min(len(x), len(sfx) - i); sfx[i:i + m] += g * x[:m]
    last = [-1]
    def key(t, g=0.5):
        k = rng.integers(len(KEYS))
        while k == last[0]: k = rng.integers(len(KEYS))
        last[0] = k; add(t, KEYS[k], g * rng.uniform(0.75, 1.1))
    def typeTimes(m):
        out, acc = [], 0
        for i, ch in enumerate(m): acc += 0.024 + ((i * 53) % 7) * 0.005 + (0.035 if ch == " " else 0); out.append(acc)
        return out
    CL = 0.22
    for a, b, _ in plan: add(a, whoosh(0.45), 0.07)
    for t_, *_ in [(p[1],) for p in c["pills"]]: add(t_, tock(760, 0.07), 0.12)
    if c.get("feat"):
        for _, tt, _ in c["feat"]["rows"]: add(tt, tock(760, 0.07), 0.11)
    add(c["clickT"], tock(520), CL)
    g0 = c["gp"][0]
    if c.get("q1"):
        for x in typeTimes(c["q1"]): key(g0 + c["gq1"] + x - 0.012)
    for x in typeTimes(c["q2"]): key(g0 + c["gq2"] + x - 0.012)
    add(g0 + c["gcopy"], tock(700, 0.06), 0.10)
    f0 = c["fv"][0]; T = c["fvt"]
    add(f0 + 0.2, whoosh(1.0, 600), 0.12); add(f0 + 0.3, tock(110, 0.5), 0.16)
    add(f0 + 2.5, tock(480), CL); key(f0 + T["paste"]); key(f0 + T["paste"] + .07)
    add(f0 + T["fmt"], tock(520), CL); add(f0 + T["sc0"], whoosh(0.6, 1500), 0.05); add(f0 + T["sty"], tock(560), CL); add(f0 + T["cre"], tock(620, 0.1), CL + 0.04)
    t0, t1 = c["tm"]
    for k in range(20): add(t0 + 0.12 + (t1 - t0 - .5) * (k / 20) ** 0.6, tock(1500, 0.02), 0.03)
    add(t1 - .35, tock(880, 0.12), 0.13)
    u = c["up"][0]; add(u + 0.4, tock(480), CL); add(u + 0.86, tock(520), CL); add(u + 0.96, tock(880, 0.08), 0.10)
    if c.get("dy"):
        for _, tt in c["dy"]["rows"]: add(tt + .15, tock(760, 0.07), 0.12)
    for tt in (.85, 1.45, 2.35): add(c["pr"][0] + tt, tock(760, 0.07), 0.12)
    w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
    inp = []
    for k, p in enumerate(INP):
        inp += (["-loop", "1", "-framerate", "30", "-t", f"{rlen + .5:.2f}", "-i", p] if (k == 5 and not READY) else ["-i", p])
    IP = len(INP)
    for i in range(len(c["pills"])): inp += ["-loop", "1", "-t", f"{D:.3f}", "-i", f"{TMP}/p{i}.png"]
    ISFX = IP + len(c["pills"]); inp += ["-i", f"{TMP}/sfx.wav"]
    for p, *_ in subs: inp += ["-i", p]
    fc = [f"[{i}:v]{flt}[g{k}]" for k, (i, flt) in enumerate(segs)]
    fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[b0]"); last_ = "b0"
    for i, ((t_, a, b, yy), pw) in enumerate(zip(c["pills"], PW)):
        fc.append(f"[{IP + i}:v]format=rgba,fade=in:st={a}:d=0.2:alpha=1[pi{i}];[{last_}][pi{i}]overlay=(W-{pw})/2:'{yy}+30*max(0,1-(t-{a})/0.3)':enable='between(t,{a},{b})'[pp{i}]"); last_ = f"pp{i}"
    for j, (p, a, b, yy) in enumerate(subs):
        fc.append(f"[{last_}][{ISFX + 1 + j}:v]overlay=0:{yy - 30}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last_ = f"t{j}"
    fc.append(f"[{last_}]format=yuv420p[v]")
    AF = f"aresample={SR},aformat=channel_layouts=stereo"
    fc.append(f"[0:a]atrim=0:{D},asetpts=PTS-STARTPTS,{AF},apad=pad_dur=4,loudnorm=I=-16:TP=-2[va]")
    fc.append(f"[{ISFX}:a]{AF}[fx];[va][fx]amix=inputs=2:duration=first:normalize=0,apad=pad_dur=4,loudnorm=I=-14:TP=-2.0:LRA=11[a]")
    res = f"{OUT}/{NAME}.mp4"
    cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{D:.3f}",
           "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
    print(res, D)

if __name__ == "__main__":
    n, what = sys.argv[1], sys.argv[2]
    (gen_html if what == "html" else build)(n, CFG[n])
