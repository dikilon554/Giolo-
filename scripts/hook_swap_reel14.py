"""Рилс 14: замена хука. Новый хук (аватар + плашка «НИША НА 2026» + 2 вставки-интерфейса YouTube) + остальной монтаж v2 без изменений (с 11,04 с).
В рилсе 14 музыки нет (решение пользователя), поэтому в хуке тоже только голос и мягкие звуки вставок.
Данные вставок только со скриншотов пользователя (исходники/хук_1209в/shotA-C.jpg): канал GRENY, названия, просмотры, длительности.
Запуск: /home/user/gigaam-venv/bin/python scripts/hook_swap_reel14.py   (TEST=<папка> — только пробные кадры)
"""
import json, os, subprocess, glob, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"
FPS, W, H = 25, 1080, 1920
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
SEMI = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"; XB = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"
V14 = f"{ROOT}/монтаж_2026-11-27/рилс14/рилс14_v2.mp4"
SRC = f"{ROOT}/исходники/хук_1209в"; HOOK = f"{SRC}/v639.mp4"
OUT = f"{ROOT}/монтаж_2026-12-09/рилс14_новый_хук"; TMP = f"{OUT}/_tmp"; os.makedirs(TMP, exist_ok=True)
CUT = 11.04; HOOK_LEN = 12.00; NF = int(round(HOOK_LEN * FPS))          # старый хук кончается на кадре 276 (после «просмотров»)
NAME = os.environ.get("OUT_NAME", "рилс14_новый_хук_v1")
YEL = (255, 214, 10, 255); WHITE = (255, 255, 255, 255)
F_M1, F_M2 = 125, 227                                         # аватар 0–5,0 | канал 5,0–9,08 | страница ролика 9,08–12,0
M1_LEN = (F_M2 - F_M1) / FPS


def run(cmd): subprocess.run(cmd, check=True)
def fnt(s, p=FM): return ImageFont.truetype(p, s)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def text_layer(lines, size, stroke, gap=1.25, width=W):
    f = fnt(size); lh = int(size * gap); h = lh * len(lines) + 40
    sh = Image.new("RGBA", (width, h), (0, 0, 0, 0)); top = Image.new("RGBA", (width, h), (0, 0, 0, 0))
    for i, ln in enumerate(lines):
        segs = ln if isinstance(ln, list) else [(ln, WHITE)]
        tw = sum(f.getlength(t) for t, _ in segs); x = (width - tw) / 2; y = 20 + i * lh
        for t, c in segs:
            ImageDraw.Draw(sh).text((x, y + 5), t, font=f, fill=(0, 0, 0, 255), stroke_width=stroke + 1, stroke_fill=(0, 0, 0, 255))
            ImageDraw.Draw(top).text((x, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(t)
    sh = sh.filter(ImageFilter.GaussianBlur(5)); a = np.array(sh); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(a), top)


def paste_center(img, lyr, cx, cy):
    if lyr.size[0] > W:
        x0 = (lyr.size[0] - W) // 2; lyr = lyr.crop((x0, 0, x0 + W, lyr.size[1]))
    img.alpha_composite(lyr, (cx - lyr.size[0] // 2, cy - lyr.size[1] // 2))


def rr(size, r, fill):
    m = Image.new("L", (size[0] * 2, size[1] * 2), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, size[0] * 2 - 1, size[1] * 2 - 1), r * 2, fill=255)
    m = m.resize(size, Image.LANCZOS); im = Image.new("RGBA", size, fill); im.putalpha(m.point(lambda v: v * fill[3] // 255)); return im



GRAY = (170, 170, 175, 255)
def fx(s, p=SEMI): return ImageFont.truetype(p, s)
shA, shB, shC = (Image.open(f"{SRC}/shot{n}.jpg").convert("RGB") for n in "ABC")
def th(im, box): return im.crop(box).resize((504, 284), Image.LANCZOS).convert("RGBA")
def th_r(im, x, y): return th(im, (x, y, x + 406, y + 228))
VID = [  # (картинка, название, просмотры и дата, длительность) — всё со скриншотов
    (th_r(shA, 16, 138), "How Ancient Egyptians Survived 122°F Heat Without Air Conditioning", "2,1 млн · 2 мес. назад", "9:12"),
    (th_r(shA, 437, 138), "How Ancient Egypt Cooled Water in 50°C Desert Heat", "22 тыс. · 2 мес. назад", "10:14"),
    (th_r(shA, 858, 138), "Why Ancient Egyptian Food Never Spoiled in the Desert", "21 тыс. · 2 мес. назад", "13:21"),
    (th_r(shA, 16, 466), "Why Ancient Egyptians Wore MORE Clothes in the Desert Heat", "16 тыс. · 2 мес. назад", "8:14"),
    (th_r(shA, 437, 466), "Why This Mongolian Tent Stayed Warmer Than a Castle", "12 тыс. · 2 мес. назад", "10:19"),
    (th_r(shA, 858, 466), "Your Life as an Invisible Millionaire", "8 тыс. · 3 мес. назад", "16:21"),
    (th_r(shB, 16, 140), "How Did Medieval People Sleep in Freezing Stone Castles?", "4,5 тыс. · 1 мес. назад", "12:20"),
    (th_r(shB, 437, 140), "Why Did Old American Factories Build Roofs Like Giant Saw Teeth?", "2,7 тыс. · 1 мес. назад", "11:22"),
    (th_r(shB, 858, 140), "How Did Vikings Survive Freezing Seas Without Fire?", "2,6 тыс. · 1 мес. назад", "12:17"),
    (th_r(shB, 16, 469), "The Dark Side of Early Retirement: What Nobody Warns You About", "2,1 тыс. · 3 мес. назад", "10:39"),
]
ch_av = shC.crop((16, 248, 172, 404)).resize((200, 200), Image.LANCZOS).convert("RGBA")
_m = Image.new("L", (200, 200), 0); ImageDraw.Draw(_m).ellipse((0, 0, 199, 199), fill=255); ch_av.putalpha(_m)
banner = shC.crop((16, 78, 1264, 236)).resize((1080, 137), Image.LANCZOS).convert("RGBA")


def wrap(txt, font, width):
    words_, lines, cur = txt.split(), [], ""
    for w_ in words_:
        t = (cur + " " + w_).strip()
        if font.getlength(t) <= width: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines


def pill(d, L, xy, text, font, fill, tcol, padx=26, h=62):
    w = int(font.getlength(text)) + 2 * padx; L.alpha_composite(rr((w, h), h // 2, fill), (xy[0], xy[1]))
    ImageDraw.Draw(L).text((xy[0] + padx, xy[1] + (h - font.size) // 2 - 3), text, font=font, fill=tcol); return w


# ---------------- вставка 1: страница канала GRENY (интерфейс YouTube, весь нарисован заново)
f_nm = fx(60, XB); f_sm = fx(28); f_ti = fx(29, XB); f_me = fx(25); f_tab = fx(32); f_dur = fx(22, XB)
CARD_W, CARD_H, GAP = 504, 284 + 14 + 29 * 2 + 12 + 32 + 28, 24
CONTENT = Image.new("RGBA", (W, 3200), (15, 15, 15, 255)); cd = ImageDraw.Draw(CONTENT)
CONTENT.alpha_composite(banner, (0, 0))
CONTENT.alpha_composite(ch_av, (40, 170)); cd.text((270, 178), "GRENY", font=f_nm, fill=WHITE)
cd.text((270, 252), "@GRENY18", font=f_sm, fill=GRAY); cd.text((270, 292), "3,26 тыс. подписчиков  •  10 видео", font=f_sm, fill=GRAY)
cd.text((40, 395), "I make videos about topics I think are interesting and fun ...", font=fx(26), fill=GRAY); cd.text((40 + fx(26).getlength("I make videos about topics I think are interesting and fun ..."), 395), "ещё", font=fx(26, XB), fill=WHITE)
pill(cd, CONTENT, (40, 450), "Подписаться", fx(30), (240, 240, 240, 255), (15, 15, 15, 255), padx=44, h=68)
cd.text((40, 575), "Видео", font=f_tab, fill=WHITE); cd.rectangle((40, 624, 40 + int(f_tab.getlength("Видео")), 628), fill=WHITE)
cd.text((190, 575), "Записи", font=f_tab, fill=GRAY); cd.line((0, 636, W, 636), fill=(60, 60, 62, 255), width=2)
x_ = 40
for t, sel in [("Новые", False), ("Популярные", True), ("Старые", False)]:
    x_ += pill(cd, CONTENT, (x_, 664), t, fx(28), (240, 240, 240, 255) if sel else (45, 45, 48, 255), (15, 15, 15, 255) if sel else WHITE, padx=24, h=58) + 14
GRID_Y = 760; CARD_POS = []
for i, (im, ti, me, du) in enumerate(VID):
    cx0 = 24 + (i % 2) * (CARD_W + 24 // 2 * 0 + 24); cy0 = GRID_Y + (i // 2) * (CARD_H + GAP + 20); CARD_POS.append((cx0, cy0))
    t_ = im.copy(); td = ImageDraw.Draw(t_); dw = int(f_dur.getlength(du)) + 18
    td.rounded_rectangle((504 - dw - 10, 284 - 40, 504 - 10, 284 - 10), 8, fill=(0, 0, 0, 200)); td.text((504 - dw - 1, 284 - 36), du, font=f_dur, fill=WHITE)
    mask = Image.new("L", (504, 284), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, 503, 283), 20, fill=255); t_.putalpha(mask)
    CONTENT.alpha_composite(t_, (cx0, cy0)); yy_ = cy0 + 284 + 14
    for ln in wrap(ti, f_ti, 504)[:2]: cd.text((cx0, yy_), ln, font=f_ti, fill=WHITE); yy_ += 36
    cd.text((cx0, cy0 + 284 + 14 + 36 * 2 + 8), "▷ " + me.replace(" · ", "   "), font=f_me, fill=GRAY)
VP_TOP, VP_BOT = 250, 1580                                    # окно приложения
SC_END = CARD_POS[0][1] - 470                                 # карточка №1 встаёт на 470 пикселей ниже верха окна


def cursor_img(sz=64):
    pts = [(0, 0), (0, 0.84), (0.2, 0.67), (0.34, 1.0), (0.46, 0.95), (0.33, 0.63), (0.58, 0.63)]
    im = Image.new("RGBA", (sz * 2, sz * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(6 + x * sz * 1.6, 8 + y * sz * 1.6) for x, y in pts], fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d.polygon([(4 + x * sz * 1.6, 4 + y * sz * 1.6) for x, y in pts], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=4)
    return im
CUR = cursor_img()


def topbar(img):
    d = ImageDraw.Draw(img); d.rectangle((0, 150, W, VP_TOP), fill=(15, 15, 15, 255))
    d.line((46, 200, 90, 200), fill=WHITE, width=5); d.line((46, 200, 64, 182), fill=WHITE, width=5); d.line((46, 200, 64, 218), fill=WHITE, width=5)
    d.text((126, 176), "GRENY", font=fx(44, XB), fill=WHITE)
    d.ellipse((920, 178, 956, 214), outline=WHITE, width=4); d.line((952, 210, 968, 226), fill=WHITE, width=4)
    for k in range(3): d.ellipse((1022, 172 + k * 14, 1030, 180 + k * 14), fill=WHITE)


def channel_frame(i):
    t = i / FPS; img = Image.new("RGBA", (W, H), (15, 15, 15, 255))
    sc = ease((t - 0.35) / 2.55); scroll = int(SC_END * sc)
    view = CONTENT.crop((0, scroll, W, scroll + (VP_BOT - VP_TOP)))
    # нажатие на карточку №1 в конце
    tp = t - 3.55
    if tp > 0:
        cx0, cy0 = CARD_POS[0]; ly = cy0 - scroll
        k = 1 - 0.035 * math.sin(min(tp / 0.35, 1) * math.pi) if tp < 0.35 else 1
        card = CONTENT.crop((cx0, cy0, cx0 + CARD_W, cy0 + 284)); card = card.resize((int(CARD_W * k), int(284 * k)), Image.LANCZOS)
        view.alpha_composite(card, (cx0 + (CARD_W - card.size[0]) // 2, ly + (284 - card.size[1]) // 2))
    img.alpha_composite(view, (0, VP_TOP)); topbar(img)
    # курсор: приходит справа-снизу, нажимает карточку №1
    cx0, cy0 = CARD_POS[0]; tx, ty = cx0 + 250, cy0 - SC_END + VP_TOP + 150
    p = ease((t - 2.3) / 1.2)
    if t > 2.3: cx, cy = 900 + (tx - 900) * p, 1350 + (ty - 1350) * p - 80 * math.sin(math.pi * p)
    else: cx, cy = None, None
    if tp > 0:                                                   # круг-волна от нажатия
        r_ = 30 + 90 * min(tp / 0.5, 1); a_ = int(150 * (1 - min(tp / 0.5, 1)))
        rip = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(rip).ellipse((tx - r_, ty - r_, tx + r_, ty + r_), fill=(255, 255, 255, a_)); img.alpha_composite(rip)
    if cx is not None: img.alpha_composite(CUR, (int(cx) - 6, int(cy) - 6))
    al = ease(t / 0.25); s = 0.95 + 0.05 * ease(t / 0.35)
    if s < 1 or al < 1:
        lay = img.resize((int(W * s), int(H * s)), Image.LANCZOS); bgc = Image.new("RGBA", (W, H), (15, 15, 15, 255))
        if al < 1: lay.putalpha(Image.fromarray((np.array(lay.split()[3]) * al).astype(np.uint8)))
        bgc.alpha_composite(lay, ((W - lay.size[0]) // 2, (H - lay.size[1]) // 2)); return bgc
    return img


# ---------------- вставка 2: страница ролика (рост просмотров и выделение «2,1 млн просмотров»)
PT = 330                                                      # верх плеера
player = VID[0][0].resize((1080, 608), Image.LANCZOS).convert("RGBA")
player.paste(player.crop((800, 548, 940, 602)).transpose(Image.FLIP_LEFT_RIGHT), (940, 548))      # убираем метку «9:12» с миниатюры
f_v = fx(46, XB); f_s2 = fx(32); f_c = fx(32)
TITLE = VID[0][1]; TL = wrap(TITLE, f_v, 1000)
Y_STAT2 = 608 + 28 + 60 * len(TL) + 20


def page_ui(num_txt, sel):
    L = Image.new("RGBA", (W, 1500), (15, 15, 15, 255)); d = ImageDraw.Draw(L)
    L.alpha_composite(player, (0, 0)); d.rectangle((0, 600, 1080, 608), fill=(80, 80, 80, 255)); d.rectangle((0, 600, 150, 608), fill=(255, 0, 0, 255))
    y = 608 + 28
    for ln in TL: d.text((40, y), ln, font=f_v, fill=WHITE); y += 60
    y += 20; lw = f_s2.getlength("2,1 млн просмотров")
    if sel > 0:
        sl = Image.new("RGBA", (int(lw + 16), 46), (0, 0, 0, 0)); ImageDraw.Draw(sl).rounded_rectangle((0, 0, int(lw + 16) - 1, 45), 6, fill=(56, 118, 235, 190))
        L.alpha_composite(sl.crop((0, 0, max(int((lw + 16) * sel), 1), 46)), (32, y - 6))
    d.text((40, y), f"{num_txt} просмотров", font=f_s2, fill=(235, 235, 235, 255) if sel > 0.5 else GRAY)
    d.text((40 + lw + 24, y), "2 мес. назад   Ещё", font=f_s2, fill=GRAY)
    y += 76; L.alpha_composite(ch_av.resize((84, 84), Image.LANCZOS), (40, y)); d.text((144, y + 6), "GRENY", font=fx(36, XB), fill=WHITE); d.text((144, y + 50), "3,26 тыс. подписчиков", font=fx(26), fill=GRAY)
    pill(d, L, (770, y + 12), "Подписаться", fx(30), (240, 240, 240, 255), (15, 15, 15, 255), padx=34, h=62)
    y += 120; x = 40
    for t in ["Нравится", "Поделиться", "Скачать", "Сохранить"]:
        x += pill(d, L, (x, y), t, f_c, (255, 255, 255, 30), WHITE) + 14
    return L


def page_frame(i):
    t = i / FPS; img = Image.new("RGBA", (W, H), (15, 15, 15, 255))
    sel = ease((t - 0.95) / 0.5); n = 2.1 * ease((t - 0.1) / 0.7)
    ui = page_ui(f"{n:.1f}".replace(".", ",") + " млн", sel)
    cx_end = 40 + f_s2.getlength("2,1 млн просмотров"); sy = Y_STAT2 + 17
    p = ease((t - 0.25) / 0.7)
    if t < 0.95: cx, cy = 900 + (40 - 900) * p, 1150 + (sy - 1150) * p - 90 * math.sin(math.pi * p)
    else: cx, cy = 40 + (cx_end - 40) * sel, sy
    ui.alpha_composite(CUR, (int(cx) - 6, int(cy) - 6))
    s = (0.94 + 0.06 * ease(t / 0.35)) * (1 + 0.12 * ease((t - 1.5) / 0.7)); al = ease(t / 0.25)
    c = ui.resize((int(W * s), int(1500 * s)), Image.LANCZOS)
    if al < 1: c.putalpha(Image.fromarray((np.array(c.split()[3]) * al).astype(np.uint8)))
    ox = int(100 * (1 - s)); oy = int(PT + 40 * (1 - ease(t / 0.35)) + Y_STAT2 * (1 - s))
    img.alpha_composite(c, (ox, oy)); return img


# ---------------- слова и субтитры
words = json.load(open(f"{ROOT}/scripts/монтаж_слова/hook14_new.words.json")); words = words if isinstance(words, list) else words.get("words", words)
tok = [((x.get("word") or x.get("w")).strip(" ,.?!").lower().replace("youtube", "YouTube"), x.get("start", x.get("s"))) for x in words]
assert len(tok) == 33 and tok[1][0] == "нишу" and tok[31][0] == "миллионов", tok
groups = [[0], [1], [2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12], [13], [14, 15], [16], [17, 18], [19, 20], [21, 22], [23], [24, 25], [26], [27, 28], [29, 30], [31], [32]]
KEYW = {"нишу", "древности", "миллионов"}
caps = []
for g in groups:
    text = " ".join(tok[i][0] for i in g); caps.append([int(round(tok[g[0]][1] * FPS)), None, text, text in KEYW])
for a, b in zip(caps, caps[1:]): a[1] = b[0]
caps[-1][1] = NF
print("субтитры:", [(c[2], c[0] / FPS) for c in caps])
cache = {}
for _, _, t, k in caps:
    lyr = text_layer([[(t, YEL if k else WHITE)]], 84, 8, width=W); cache[(t, k)] = lyr.crop((0, 0, W, 84 + 40 + 24))
PLATE = text_layer([[("НИША НА 2026", WHITE)]], 92, 9)


def cap_overlay(f):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); on_av = f < F_M1; cy = 1100 if on_av else 1700
    if on_av:
        e = f / FPS; sc = 1 + 0.12 * (1 - min(e / 0.16, 1)) ** 2
        pl = PLATE if sc <= 1.001 else PLATE.resize((int(PLATE.size[0] * sc), int(PLATE.size[1] * sc)), Image.LANCZOS)
        img.alpha_composite(pl, ((W - pl.size[0]) // 2, 70))
    for f0, f1, t, k in caps:
        if f0 <= f < f1:
            e = (f - f0) / FPS; sc = 1 + 0.18 * (1 - min(e / 0.10, 1)) ** 2; lyr = cache[(t, k)]
            if sc > 1.001: lyr = lyr.resize((int(W * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
            paste_center(img, lyr, W // 2, cy); break
    return img


if os.environ.get("TEST"):
    S = os.environ["TEST"]
    for k in (4, 20, 45, 70, 98): channel_frame(k).convert("RGB").resize((360, 640)).save(f"{S}/u1_{k}.png")
    for k in (4, 15, 28, 45, 70): page_frame(k).convert("RGB").resize((360, 640)).save(f"{S}/u2_{k}.png")
    raise SystemExit
for p in glob.glob(f"{TMP}/*.png"): os.remove(p)
for f in range(NF): cap_overlay(f).save(f"{TMP}/ov_{f:04d}.png")
for i in range(F_M2 - F_M1): channel_frame(i).convert("RGB").save(f"{TMP}/m1_{i:04d}.jpg", quality=95)
for i in range(NF - F_M2): page_frame(i).convert("RGB").save(f"{TMP}/m2_{i:04d}.jpg", quality=95)
print("кадры готовы")

# ---------------- видео
fc = (f"[0:v]fps={FPS},scale={W}:{H}:flags=lanczos,setsar=1,format=yuv420p,trim=0:{F_M1 / FPS},setpts=PTS-STARTPTS[a1];"
      f"[1:v]fps={FPS},setsar=1,format=yuv420p[m1];[2:v]fps={FPS},setsar=1,format=yuv420p[m2];[a1][m1][m2]concat=n=3:v=1:a=0[b];"
      f"[b][3:v]overlay=0:0:shortest=1,format=yuv420p[h];[4:v]trim=start={CUT},setpts=PTS-STARTPTS,fps={FPS},setsar=1,format=yuv420p[r];[h][r]concat=n=2:v=1:a=0[v]")
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", HOOK, "-framerate", str(FPS), "-i", f"{TMP}/m1_%04d.jpg", "-framerate", str(FPS), "-i", f"{TMP}/m2_%04d.jpg",
     "-framerate", str(FPS), "-i", f"{TMP}/ov_%04d.png", "-i", V14, "-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "12", "-preset", "medium", f"{TMP}/video.mp4"])

# ---------------- мягкие звуки вставок
SR = 48000
def tone(f0, f1, dur, vol, att=0.02):
    n = int(SR * dur); t = np.arange(n) / SR; fr = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(fr) / SR
    return np.sin(ph) * np.minimum(t / att, 1) * np.exp(-t * 5 / dur) * vol
def swell(dur, vol):
    n = int(SR * dur); t = np.arange(n) / SR; x = np.random.RandomState(1).randn(n)
    k = np.exp(-np.arange(400) / 90.0); x = np.convolve(x, k / k.sum(), "same"); x = np.convolve(x, k / k.sum(), "same")
    return x / np.abs(x).max() * np.sin(np.pi * t / dur) ** 2 * vol
sfx = np.zeros(int(SR * HOOK_LEN) + SR)
def put(sig, at): i = int(at * SR); sfx[i:i + len(sig)] += sig
put(swell(0.5, 0.10), 4.95); put(swell(0.9, 0.06), 5.35)                       # канал, прокрутка
put(tone(440, 440, 0.35, 0.08, 0.01), 5.0 + 3.55)                                # нажатие
put(swell(0.45, 0.10), 9.05); put(tone(380, 520, 0.5, 0.06, 0.2), 9.08 + 0.95); put(tone(520, 520, 0.5, 0.10), 10.75)   # страница, выделение, «миллионов»
st = np.stack([sfx, sfx], 1).astype(np.float32)
with wave.open(f"{TMP}/sfx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype("<i2").tobytes())

# ---------------- звук: голос хука + мягкие звуки + звук v2 с 11,04 с (музыки в рилсе 14 нет)
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", HOOK, "-af", f"atrim=0:{HOOK_LEN},asetpts=PTS-STARTPTS,aresample=48000,apad=whole_dur={HOOK_LEN},aformat=channel_layouts=stereo", f"{TMP}/hook_voice.wav"])
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{CUT}", "-i", V14, "-vn", "-ac", "2", "-ar", "48000", f"{TMP}/v14_rest.wav"])


def mean_db(path, ss, t):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", str(ss), "-t", str(t), "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("mean_volume:")[1].split("dB")[0])


gain = mean_db(f"{TMP}/v14_rest.wav", 0.1, 3.0) - mean_db(f"{TMP}/hook_voice.wav", 0.5, 11.4)
print(f"поправка громкости хука {gain:+.1f} дБ")
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", f"{TMP}/hook_voice.wav", "-i", f"{TMP}/sfx.wav", "-i", f"{TMP}/v14_rest.wav", "-filter_complex",
     f"[0:a]volume={gain}dB[h];[1:a]atrim=0:{HOOK_LEN},asetpts=PTS-STARTPTS[s];[h][s]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={HOOK_LEN - 0.04}:d=0.04[a0];"
     "[2:a]afade=t=in:st=0:d=0.04[a1];[a0][a1]concat=n=2:v=0:a=1,alimiter=limit=0.85:level=disabled[a]", "-map", "[a]", f"{TMP}/audio.wav"])
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", f"{TMP}/video.mp4", "-i", f"{TMP}/audio.wav", "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", f"{OUT}/{NAME}.mp4"])
print("ГОТОВО:", f"{OUT}/{NAME}.mp4")
