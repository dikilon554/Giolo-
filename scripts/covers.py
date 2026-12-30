"""Обложки Shorts 1080x1920: сгенерированное фото + надписи/плашки (HTML → скрин Chromium).
Запуск: /home/user/gigaam-venv/bin/python scripts/covers.py  → монтаж_<дата>/обложки/*.jpg
Стиль по примерам пользователя (Drive «ОБЛОЖКИ»): узкий жирный шрифт капсом, белые буквы с тенью,
плашки красная / жёлтая / чёрная с лёгким наклоном, иконки YouTube / FV, вырезка Studio с красным кругом.
"""
import os, sys, json, subprocess
ROOT = "/home/user/Giolo-"; G = f"{ROOT}/исходники/обложки/ген"; F = f"{ROOT}/assets/fonts/oswald"
OUT = f"{ROOT}/{os.environ.get('OUT_DIR', 'монтаж_2026-12-21')}/обложки"; os.makedirs(OUT, exist_ok=True)

YT = '<svg viewBox="0 0 68 48" class="yt"><path d="M66.5 7.7A8.5 8.5 0 0 0 60.5 1.6C55.2.2 34 .2 34 .2S12.8.2 7.5 1.6A8.5 8.5 0 0 0 1.5 7.7 89 89 0 0 0 .1 24a89 89 0 0 0 1.4 16.3 8.5 8.5 0 0 0 6 6.1c5.3 1.4 26.5 1.4 26.5 1.4s21.2 0 26.5-1.4a8.5 8.5 0 0 0 6-6.1A89 89 0 0 0 67.9 24a89 89 0 0 0-1.4-16.3z" fill="#f00"/><path d="M27 34.3 44.6 24 27 13.7z" fill="#fff"/></svg>'


def line(t, kind="w", size=150):
    """kind: w — белые буквы с тенью; r/y/k — плашка красная/жёлтая/чёрная."""
    return f'<div class="ln {kind}" style="font-size:{size}px"><span>{t}</span></div>'


def page(photo, top="", bottom="", extra="", align="center", top_y=90, bottom_y=110, shift=0, down=0):
    return f'''<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Osw; src: url("file://{F}/oswald-cyrillic-700-normal.woff2") format("woff2"); unicode-range: U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116; }}
@font-face {{ font-family: Osw; src: url("file://{F}/oswald-latin-700-normal.woff2") format("woff2"); }}
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
body {{ width: 1080px; height: 1920px; overflow: hidden; background: #111; font-family: Osw, sans-serif; }}
.bg {{ position: absolute; inset: 0; background: url("file://{photo}") center {shift + down}px / 1080px auto no-repeat; filter: saturate(1.08) contrast(1.04); }}
.mir {{ position: absolute; left: 0; top: 0; width: 1080px; height: {down}px; overflow: hidden; }} .mir i {{ position: absolute; left: 0; bottom: 0; width: 1080px; height: 1920px; transform: scaleY(-1); background: url("file://{photo}") 0 0 / 1080px auto no-repeat; filter: saturate(1.08) contrast(1.04); }}
.soft {{ position: absolute; left: 0; right: 0; top: 0; height: {down + 20 if down else 0}px; backdrop-filter: blur(26px); -webkit-mask-image: linear-gradient(#000 45%, transparent); }}
.v1 {{ position: absolute; left: 0; right: 0; top: 0; height: {620 + down}px; background: linear-gradient(180deg, rgba(0,0,0,.55), rgba(0,0,0,0)); }}
.v2 {{ position: absolute; left: 0; right: 0; bottom: 0; height: 760px; background: linear-gradient(0deg, rgba(0,0,0,.6), rgba(0,0,0,0)); }}
.blk {{ position: absolute; left: 50px; right: 50px; display: flex; flex-direction: column; align-items: {"flex-start" if align == "left" else "center"}; gap: 6px; }}
.top {{ top: {top_y}px; }} .bot {{ bottom: {bottom_y}px; }}
.ln {{ line-height: 1.02; text-transform: uppercase; letter-spacing: -1px; transform: rotate(-3deg); }}
.ln span {{ white-space: nowrap; display: inline-block; padding: 4px 26px 10px; border-radius: 14px; }}
.ln.w span {{ color: #fff; text-shadow: 0 6px 0 rgba(0,0,0,.55), 0 0 30px rgba(0,0,0,.7), 3px 3px 0 #000; padding: 0 6px; }}
.ln.r span {{ background: linear-gradient(180deg, #ff3b2f, #d41a10); color: #fff; box-shadow: 0 14px 30px rgba(0,0,0,.5), inset 0 -6px 0 rgba(0,0,0,.18); text-shadow: 0 3px 0 rgba(0,0,0,.35); }}
.ln.y span {{ background: linear-gradient(180deg, #ffe14a, #ffc400); color: #111; box-shadow: 0 14px 30px rgba(0,0,0,.5), inset 0 -6px 0 rgba(0,0,0,.12); }}
.ln.k span {{ background: #111; color: #fff; box-shadow: 0 14px 30px rgba(0,0,0,.55); }}
.yt {{ width: 210px; filter: drop-shadow(0 14px 24px rgba(0,0,0,.6)); }}
.card {{ position: absolute; background: #fff; border-radius: 26px; padding: 18px; box-shadow: 0 30px 70px rgba(0,0,0,.6); transform: rotate(-3deg); }}
.card img {{ display: block; border-radius: 14px; }}
.ring {{ position: absolute; border: 9px solid #ff2a1f; border-radius: 50%; }}
.badge {{ position: absolute; font-size: 64px; color: #fff; background: #ff2a1f; padding: 2px 22px 8px; border-radius: 14px; transform: rotate(4deg); box-shadow: 0 10px 24px rgba(0,0,0,.5); }}
.arrow {{ position: absolute; }}
</style></head><body><div class="bg"></div><div class="mir"><i></i></div><div class="soft"></div><div class="v1"></div><div class="v2"></div>
<div class="blk top">{top}</div><div class="blk bot">{bottom}</div>{extra}</body></html>'''


COVERS = {
    # №25 «Ролики для других стран»: указывает на себя, текст снизу
    "25_A": dict(photo="25_A.png", bottom=line("Миллионы", "r", 190) + line("просмотров", "w", 150) + line("по всему миру", "y", 120),
                 extra=f'<div style="position:absolute;right:70px;top:120px;transform:rotate(6deg)">{YT}</div>', bottom_y=120),
    # №25: показывает рукой в левый верх на надпись
    "25_B": dict(photo="25_B.png", align="left", top=line("Один ролик", "w", 120) + line("миллионы", "y", 150) + line("просмотров", "w", 120),
                 bottom=line("за 15 минут", "r", 140) + line("без лица и камеры", "k", 86), bottom_y=120),
    # Форматы: раскрытые ладони «смотри», сверху «формат», снизу вырезка Studio
    "5k_A": dict(photo="5k_A.png", top=line("Формат", "k", 120) + line("на $5000", "r", 170) + line("в месяц", "w", 110), top_y=60,
                 extra=f'<div class="card" style="left:210px;bottom:170px;width:660px"><img src="file://{G}/studio5k.png" style="width:624px"></div>'
                       f'<div class="ring" style="left:250px;bottom:150px;width:600px;height:240px;transform:rotate(-4deg)"></div>'),
    # Форматы: думает, рука у подбородка, текст сверху
    "5k_B": dict(photo="5k_B.png", top=line("Этот формат", "w", 130) + line("приносит", "w", 130) + line("$5000 / мес", "y", 170), top_y=70,
                 bottom=line("3–4 часа в неделю", "k", 92), bottom_y=130),
    # Такие ролики: палец в камеру, снизу обложка вирусного ролика с «7 млн»
    "tr_A": dict(photo="tr_A.png", top=line("Ты точно видел", "w", 116) + line("такие ролики", "r", 136), top_y=70,
                 extra=f'<div class="card" style="left:170px;bottom:150px;width:740px;padding:14px"><img src="file://{ROOT}/hf_ui_test/assets/rtr/cover.jpg" style="width:712px"></div>'
                       f'<div class="badge" style="right:110px;bottom:520px">7 МЛН</div>'),
    # Такие ролики: оба пальца вниз на текст, внизу вырезка Studio
    "tr_B": dict(photo="tr_B.png", bottom=line("Такие ролики", "w", 150) + line("приносят", "w", 120) + line("тысячи $", "y", 170), bottom_y=420,
                 extra=f'<div class="card" style="left:240px;bottom:110px;width:600px;padding:14px"><img src="file://{G}/studiotr.png" style="width:572px"></div>'
                       f'<div class="ring" style="left:260px;bottom:90px;width:560px;height:230px;transform:rotate(-4deg)"></div>'),
}


# v2 (21.12, после обратки): лицо ближе (nano-banana-3 + все фото ген-айди + примеры), руки не закрываем, жест показывает на элемент
CARD = lambda img, l, b, w, rot=-3: f'<div class="card" style="left:{l}px;bottom:{b}px;width:{w}px;padding:12px;transform:rotate({rot}deg)"><img src="file://{img}" style="width:{w - 24}px"></div>'
COVERS.update({
    "v2_25_A": dict(photo="v2_25_A.jpg", top=line("Миллионы", "r", 170) + line("просмотров", "w", 140), top_y=50,
                    bottom=line("по всему миру", "y", 104), bottom_y=40),
    "v2_25_B": dict(photo="v2_25_B.jpg", align="left", top=line("Один ролик", "w", 118) + line("миллионы", "y", 150) + line("просмотров", "w", 118), top_y=40,
                    extra=f'<div class="blk" style="left:30px;right:auto;bottom:170px;align-items:flex-start">{line("за 15 минут", "r", 96)}{line("без лица", "k", 72)}</div>'),
    "v2_5k_A": dict(photo="v2_5k_A.jpg", top=line("Формат", "k", 112) + line("на $5000", "r", 168) + line("в месяц", "w", 108), top_y=36,
                    extra=CARD(f"{G}/studio5k.png", 250, 560, 580) + '<div class="ring" style="left:270px;bottom:540px;width:540px;height:210px;transform:rotate(-4deg)"></div>'),
    "v2_5k_B": dict(photo="v2_5k_B.jpg", top=line("Этот формат", "w", 118) + line("$5000 / мес", "y", 160) + line("3–4 часа в неделю", "k", 78), top_y=40),
    "v2_tr_A": dict(photo="v2_tr_A.jpg", top=line("Ты точно видел", "w", 116) + line("такие ролики", "r", 136), top_y=50,
                    extra=CARD(f"{ROOT}/hf_ui_test/assets/rtr/cover.jpg", 30, 640, 420, -5) + '<div class="badge" style="left:330px;bottom:900px;font-size:54px">7 МЛН</div>'),
    "v2_tr_B": dict(photo="v2_tr_B.jpg", top=line("Такие ролики", "w", 124) + line("приносят тысячи $", "y", 112), top_y=50,
                    extra=CARD(f"{G}/studiotr.png", 20, 800, 400, -5) + '<div class="ring" style="left:22px;bottom:780px;width:380px;height:160px;transform:rotate(-6deg)"></div>'),
})

COVERS.update({
    "v3_38_A": dict(photo="o38_A.jpg", top=line("+$10 000", "r", 176) + line("в месяц", "w", 124) + line("без свободного времени", "k", 70), top_y=40),
    "v3_38_B": dict(photo="o38_B.jpg", top=line("Я ничего", "w", 136) + line("не продаю", "r", 156), top_y=60),
    "v3_39_A": dict(photo="o39_A.jpg", top=line("Мне не стоит", "w", 120) + line("это говорить", "y", 132), top_y=60),
    "v3_39_B": dict(photo="o39_B.jpg", top=line("Ролик без лица", "w", 112) + line("одной нейросетью", "y", 112), top_y=50,
                    extra=CARD(f"{ROOT}/hf_ui_test/assets/r39/v0.jpg", 620, 800, 450, 4)),
    "v3_40_A": dict(photo="o40_A.jpg", top=line("$90 в час", "r", 180) + line("на YouTube", "w", 124), top_y=50),
    "v3_40_B": dict(photo="o40_B.jpg", top=line("По шагам", "y", 160) + line("как я делаю $90 в час", "w", 82), top_y=60),
    "v3_42_A": dict(photo="o42_A.jpg", top=line("Подработка", "w", 130) + line("$300–5000 / мес", "r", 124) + line("ничего не продаю", "k", 70), top_y=40),
    "v3_42_B": dict(photo="o42_B.jpg", top=line("Простая подработка", "w", 104) + line("на YouTube", "y", 136), top_y=50,
                    extra=CARD(f"{G}/studio42.png", 12, 820, 370, -5) + '<div class="ring" style="left:10px;bottom:812px;width:375px;height:170px;transform:rotate(-6deg)"></div>'),
})

COVERS.update({
    "v5_dn": dict(photo="v5_dn.jpg", top=line("0 просмотров?", "r", 146) + line("не бросай", "w", 150), top_y=50),
    "v4_op": dict(photo="v4_op.jpg", top=line("YouTube + ИИ", "w", 140) + line("= деньги", "y", 160) + line("объясняю просто", "k", 72), top_y=40,
                  extra=CARD(f"{ROOT}/hf_ui_test/assets/rop/v0.jpg", 660, 660, 400, 4) + '<div class="badge" style="left:760px;bottom:910px;font-size:54px">4,2 МЛН</div>'),
})


COVERS.update({
    "v6_dA": dict(photo="v6_dA.jpg", top=line("досмотришь", "w", 150) + line("до конца?", "y", 150) + line("ролик за 15 минут", "k", 68), top_y=30,
                  extra=CARD(f"{ROOT}/hf_ui_test/assets/rdA2/card.jpg", 50, 60, 560, -4)),
    "v6_tB": dict(photo="v6_tB.jpg", top=line("без камеры", "w", 150) + line("и без лица", "r", 146) + line("за 15 минут", "k", 72), top_y=30,
                  extra=CARD(f"{ROOT}/hf_ui_test/assets/rtB/card.jpg", 200, 50, 600, -3)),
})

COVERS.update({
    # v8 (24.12): сетка Instagram показывает только y 240–1680, правый верх (x>860, y<460) закрыт значком → текст ниже
    "v8_D": dict(photo="v7_D.jpg", down=290, align="left", top=line("листаешь", "w", 146) + line("бесплатно?", "r", 140) + line("а мог бы зарабатывать", "k", 70), top_y=300,
                 extra=f'<img src="file://{G}/feed_screen.jpg" style="position:absolute;left:770px;top:1402px;width:182px;height:395px;object-fit:cover;object-position:100% 0;border-radius:20px;filter:brightness(1.05)">'),
    "v8_C": dict(photo="v7_C.jpg", down=260, align="left", top=line("на мультиках", "w", 117) + line("зарабатывают", "y", 116) + line("делаю за 15 минут", "k", 74), top_y=310,
                 extra=CARD(f"{G}/bear.jpg", 745, 365, 310, 4)),
    # 25.12: «Три новые темы» (№57)
    "v9_57": dict(photo="v9_57.jpg", down=270, align="left", top=line("три новые темы", "w", 105) + line("для YouTube", "r", 122) + line("о них почти молчат", "k", 72), top_y=300),
    "v9_A": dict(photo="v9_A.jpg", down=270, align="left", top=line("хватит", "w", 132) + line("переплачивать", "r", 112) + line("$500 в месяц за нейросети", "k", 62), top_y=300),
    "v9_B": dict(photo="v9_B.jpg", down=180, align="left", top=line("звучит глупо", "w", 112) + line("но YouTube платит", "r", 90) + line("ролик за 15 минут", "k", 60), top_y=280),
    "v9_C": dict(photo="v9_C.jpg", down=180, align="left", top=line("повтори", "w", 112) + line("эти 3 шага", "r", 108) + line("ролик за 15 минут", "k", 60), top_y=280),
    "v9_44": dict(photo="v10_44.jpg", down=180, align="left", top=line("всего 2 часа", "w", 112) + line("в день", "r", 108) + line("после работы или школы", "k", 58), top_y=280),
    "v9_45": dict(photo="v10_45.jpg", down=180, align="left", top=line("раньше: 2 секунды", "w", 84) + line("сейчас: целый ролик", "r", 75) + line("из одного текста", "k", 62), top_y=280),
    # 26.12: новогодние
    "v11_1": dict(photo="v11_1.jpg", down=180, align="left", top=line("загадал деньги?", "w", 106) + line("не сбылось", "r", 108) + line("попробуй вот это", "k", 64), top_y=280,
                  extra=f'<style>@font-face{{font-family:CV;src:url("file://{ROOT}/assets/fonts/Caveat_700.ttf")}}</style><div style="position:absolute;left:655px;top:1122px;width:390px;text-align:center;font:112px/96px CV;color:#1d2c5c;transform:rotate(-1deg)">Больше<br>денег</div>'),
    "v11_2": dict(photo="v11_2.jpg", down=180, align="left", top=line("через год", "w", 118) + line("всё так же?", "r", 108) + line("или начни сейчас", "k", 64), top_y=280),
    # 27.12
    # 30.12: №69 — палец на зрителя, карта «30 минут в день»; №71 — на ладонях YouTube и ChatGPT
    "v14_69": dict(photo="v2_tr_A.jpg", down=150, align="left", top=line("ищешь подработку", "w", 88) + line("на вечер?", "r", 128), top_y=272,
        extra="""<div style="position:absolute;left:44px;top:1330px;width:580px;height:230px;border-radius:60px;background:radial-gradient(120% 140% at 15% 0%,#2a2a2a 0,#0b0b0b 45%,#000 100%);box-shadow:0 30px 60px rgba(0,0,0,.65),inset 0 0 0 4px #e3c16e;transform:rotate(-3deg);display:flex;align-items:center;gap:26px;padding:0 32px"><svg width="150" height="150" viewBox="0 0 150 150"><circle cx="75" cy="75" r="62" fill="none" stroke="#3a3322" stroke-width="15"/><path d="M75 13a62 62 0 0 1 0 124" fill="none" stroke="#ecc66e" stroke-width="15" stroke-linecap="round"/><path d="M75 42v33l22 14" fill="none" stroke="#fff4cf" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg><div style="color:#fff;font-size:78px;line-height:1.02;text-transform:uppercase"><span style="color:#ecc66e">30 минут</span><br>в день</div></div>"""),
    "v14_71": dict(photo="v9_B.jpg", down=100, align="left", top=line("YouTube + ИИ", "w", 136) + line("15 минут в день", "r", 100), top_y=268,
        extra="""<div style="position:absolute;left:70px;top:1085px;width:300px;height:230px;border-radius:56px;background:radial-gradient(120% 140% at 15% 0%,#2a2a2a 0,#0b0b0b 45%,#000 100%);box-shadow:0 30px 60px rgba(0,0,0,.65),inset 0 0 0 4px #e3c16e;transform:rotate(-6deg);display:flex;align-items:center;justify-content:center">""" + YT + """</div><div style="position:absolute;right:70px;top:1085px;width:240px;height:240px;border-radius:58px;background:#fff;box-shadow:0 30px 60px rgba(0,0,0,.6);transform:rotate(6deg);display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="170" height="170"><path fill="#0d0d0d" d="M22.2819 9.8211a5.9847 5.9847 0 0 0-.5157-4.9108 6.0462 6.0462 0 0 0-6.5098-2.9A6.0651 6.0651 0 0 0 4.9807 4.1818a5.9847 5.9847 0 0 0-3.9977 2.9 6.0462 6.0462 0 0 0 .7427 7.0966 5.98 5.98 0 0 0 .511 4.9107 6.051 6.051 0 0 0 6.5146 2.9001A5.9847 5.9847 0 0 0 13.2599 24a6.0557 6.0557 0 0 0 5.7718-4.2058 5.9894 5.9894 0 0 0 3.9977-2.9001 6.0557 6.0557 0 0 0-.7475-7.0729zm-9.022 12.6081a4.4755 4.4755 0 0 1-2.8764-1.0408l.1419-.0804 4.7783-2.7582a.7948.7948 0 0 0 .3927-.6813v-6.7369l2.02 1.1686a.071.071 0 0 1 .038.052v5.5826a4.504 4.504 0 0 1-4.4945 4.4944zm-9.6607-4.1254a4.4708 4.4708 0 0 1-.5346-3.0137l.142.0852 4.783 2.7582a.7712.7712 0 0 0 .7806 0l5.8428-3.3685v2.3324a.0804.0804 0 0 1-.0332.0615L9.74 19.9502a4.4992 4.4992 0 0 1-6.1408-1.6464zM2.3408 7.8956a4.485 4.485 0 0 1 2.3655-1.9728V11.6a.7664.7664 0 0 0 .3879.6765l5.8144 3.3543-2.0201 1.1685a.0757.0757 0 0 1-.071 0l-4.8303-2.7865A4.504 4.504 0 0 1 2.3408 7.872zm16.5963 3.8558L13.1038 8.364 15.1192 7.2a.0757.0757 0 0 1 .071 0l4.8303 2.7913a4.4944 4.4944 0 0 1-.6765 8.1042v-5.6772a.79.79 0 0 0-.407-.667zm2.0107-3.0231l-.142-.0852-4.7735-2.7818a.7759.7759 0 0 0-.7854 0L9.409 9.2297V6.8974a.0662.0662 0 0 1 .0284-.0615l4.8303-2.7866a4.4992 4.4992 0 0 1 6.6802 4.66zM8.3065 12.863l-2.02-1.1638a.0804.0804 0 0 1-.038-.0567V6.0742a4.4992 4.4992 0 0 1 7.3757-3.4537l-.142.0805L8.704 5.459a.7948.7948 0 0 0-.3927.6813zm1.0976-2.3654l2.602-1.4998 2.6069 1.4998v2.9994l-2.5974 1.4997-2.6067-1.4997Z"/></svg></div>"""),
    "v13_74": dict(photo="o39_B.jpg", down=180, align="left", top=line("карта желаний", "w", 114) + line("не принесёт денег", "r", 88) + line("а ролики могут", "k", 64), top_y=280,
        extra='<style>@font-face{font-family:CVx;src:url("file:///home/user/Giolo-/motion_morph/a/Caveat_700.ttf")}</style><div style="position:absolute;left:712px;top:800px;width:346px;height:470px;transform:scale(.88) rotate(3deg);transform-origin:100% 50%;background:url(file:///home/user/Giolo-/motion_morph/a/cork.jpg);border:14px solid #4a2c16;border-radius:14px;box-shadow:0 30px 60px rgba(0,0,0,.65),0 0 0 2px #7a4d29"><div style="position:absolute;left:14px;top:22px;width:140px;height:158px;transform:rotate(-5deg);background:#fbf8f0;padding:9px;box-shadow:0 8px 14px rgba(20,8,0,.45)"><img src="file:///home/user/Giolo-/motion_morph/a/wb1.jpg" style="width:122px;height:118px;object-fit:cover"><div style="position:absolute;left:50%;top:-10px;margin-left:-12px;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#ff9d8d,#d2231d 45%,#7d0d0b)"></div></div><div style="position:absolute;left:168px;top:30px;width:140px;height:158px;transform:rotate(4deg);background:#fbf8f0;padding:9px;box-shadow:0 8px 14px rgba(20,8,0,.45)"><img src="file:///home/user/Giolo-/motion_morph/a/wb2.jpg" style="width:122px;height:118px;object-fit:cover"><div style="position:absolute;left:50%;top:-10px;margin-left:-12px;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#ff9d8d,#d2231d 45%,#7d0d0b)"></div></div><div style="position:absolute;left:16px;top:206px;width:136px;height:92px;transform:rotate(-3deg);background:#fff3b8;box-shadow:0 8px 14px rgba(20,8,0,.45);font:700 48px CVx;color:#24303c;display:flex;align-items:center;justify-content:center">Дом<div style="position:absolute;left:50%;top:-10px;margin-left:-12px;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#ff9d8d,#d2231d 45%,#7d0d0b)"></div></div><div style="position:absolute;left:166px;top:212px;width:138px;height:88px;transform:rotate(4deg);background:#dff0ff;box-shadow:0 8px 14px rgba(20,8,0,.45);font:700 40px CVx;color:#24303c;display:flex;align-items:center;justify-content:center">Машина<div style="position:absolute;left:50%;top:-10px;margin-left:-12px;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#ff9d8d,#d2231d 45%,#7d0d0b)"></div></div><div style="position:absolute;left:34px;top:330px;width:250px;height:84px;transform:rotate(-2deg);background:#ffe1d6;box-shadow:0 8px 14px rgba(20,8,0,.45);font:700 46px CVx;color:#24303c;display:flex;align-items:center;justify-content:center">Много денег<div style="position:absolute;left:50%;top:-10px;margin-left:-12px;width:24px;height:24px;border-radius:50%;background:radial-gradient(circle at 34% 30%,#ff9d8d,#d2231d 45%,#7d0d0b)"></div></div><svg style="position:absolute;left:-14px;top:-14px" width="346" height="470" viewBox="0 0 346 470"><path d="M52 70L296 402M298 66L50 408" stroke="#7a0f08" stroke-opacity=".5" stroke-width="26" stroke-linecap="round" transform="translate(4 8)"/><path d="M52 70L296 402M298 66L50 408" stroke="#ff2a1f" stroke-width="20" stroke-linecap="round"/></svg></div>'),
    "v13_73": dict(photo="v2_5k_A.jpg", down=60, align="left", top=line("нет денег", "w", 128) + line("после праздников?", "r", 86), top_y=262,
        extra='<style>@font-face{font-family:MB;src:url("file:///home/user/Giolo-/motion_morph/a/Manrope_800ExtraBold.ttf")}</style><div style="position:absolute;left:200px;top:1165px;width:680px;height:330px;border-radius:48px;transform:rotate(-4deg);background:radial-gradient(120% 140% at 15% 0%,#2a2a2a 0,#0b0b0b 45%,#000 100%);box-shadow:0 44px 80px rgba(0,0,0,.6),0 0 70px rgba(236,198,110,.35),inset 0 0 0 4px #e3c16e;font-family:MB;color:#fff"><div style="position:absolute;left:50px;top:40px;font-size:38px;color:#d9c89c">На счёте после праздников</div><div style="position:absolute;left:46px;top:92px;font-size:136px;letter-spacing:-6px;background:linear-gradient(180deg,#fbe7a8,#e3bd5c 55%,#b08a35);-webkit-background-clip:text;color:transparent">1 200 ₽</div><div style="position:absolute;left:50px;right:50px;bottom:38px;height:18px;border-radius:9px;background:#2c2820"><div style="width:5%;height:100%;border-radius:9px;background:#ecc66e"></div></div></div>'),
    "v12_65": dict(photo="v12_65.jpg", down=55, align="left", top=line("ролик на YouTube", "w", 92) + line("за 15 минут", "r", 104), top_y=262),
    "v12_66": dict(photo="v12_66.jpg", down=180, align="left", top=line("канал без лица", "w", 108) + line("5 шагов", "r", 120) + line("ещё до Нового года", "k", 64), top_y=280),
    "v12_63": dict(photo="v12_63.jpg", down=180, align="left", top=line("YouTube 2027", "w", 114) + line("вдвое сложнее", "r", 108) + line("что делать новичкам", "k", 64), top_y=280),
    "v12_68b": dict(photo="v12_68b.jpg", down=180, align="left", top=line("это мой год", "w", 116) + line("каждый январь", "r", 104) + line("в этот раз иначе", "k", 64), top_y=280),
})


def main(names):
    jobs = []
    for n in names:
        c = dict(COVERS[n]); photo = f"{G}/{c.pop('photo')}"
        html = f"/tmp/claude-0/s/528700751458/scratchpad/cover_{n}.html"
        open(html, "w", encoding="utf-8").write(page(photo, **c)); jobs.append([html, f"{OUT}/обложка_{n}.jpg"])
    js = """const { chromium } = require('playwright'); const jobs = %s;
(async () => { const b = await chromium.launch(); const pg = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const [h, o] of jobs) { await pg.goto('file://' + h); await pg.waitForTimeout(500); await pg.screenshot({ path: o, type: 'jpeg', quality: 93 }); console.log(o); }
  await b.close(); })();""" % json.dumps(jobs, ensure_ascii=False)
    jf = "/tmp/claude-0/s/528700751458/scratchpad/covers_shot.js"; open(jf, "w", encoding="utf-8").write(js)
    subprocess.run(["node", jf], check=True)


if __name__ == "__main__":
    main(sys.argv[1:] or list(COVERS))
