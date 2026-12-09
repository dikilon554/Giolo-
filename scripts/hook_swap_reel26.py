"""Рилс 26: замена хука. Новый хук (аватар + 3 вставки) + остальной монтаж v7 без изменений (с 9,68 с).
Вставки: 1) страница ролика «Морозко» (данные только со скриншота shot.jpg), 2) запись «СКОЛЬКО ПЛАТИТ ЮТУБ», 3) круг суток с сектором 20 мин.
Музыка Nights Like This без скачка: в v7 в точке 9,68 с она на 109,68 с трека, значит хук начинается с 98,0 с.
Запуск: /home/user/gigaam-venv/bin/python scripts/hook_swap_reel26.py
"""
import json, os, subprocess, glob, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"
FPS, W, H = 25, 1080, 1920
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
V7 = f"{ROOT}/монтаж_2026-12-03/рилс26/рилс26_v7.mp4"
SRC = f"{ROOT}/исходники/хук_1209б"
HOOK = f"{SRC}/newhook.mp4"; SHOT = f"{SRC}/shot.jpg"
CLIP = f"{ROOT}/исходники/рилс22/СКОЛЬКО ЮТУБ ПЛАТИТ"
MUSIC_SRC = f"{ROOT}/исходники/рилс23/nights_like_this.mp4"
OUT = f"{ROOT}/монтаж_2026-12-09/рилс26_новый_хук"; TMP = f"{OUT}/_tmp"; os.makedirs(TMP, exist_ok=True)
CUT = 9.68; HOOK_LEN = 11.68; NF = int(round(HOOK_LEN * FPS))
NAME = os.environ.get("OUT_NAME", "рилс26_новый_хук_v2")
YEL = (255, 214, 10, 255); WHITE = (255, 255, 255, 255)
# границы сцен в кадрах
F_M1, F_CL, F_A2, F_M2 = 15, 78, 163, 235
CLIP_SS = 0.15


def run(cmd): subprocess.run(cmd, check=True)
def fnt(s, p=FM): return ImageFont.truetype(p, s)
def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3
def bg(): return Image.new("RGBA", (W, H), (13, 13, 15, 255))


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
    m = m.resize(size, Image.LANCZOS); im = Image.new("RGBA", size, fill); im.putalpha(m); return im


# ---------------- вставка 1: интерфейс YouTube (планшет) со страницей «Морозко», весь интерфейс нарисован заново, картинка и текст со скриншота
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
SEMI = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"; XB = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"
sh_full = Image.open(SHOT).convert("RGB")
thumb = sh_full.crop((0, 62, 1722, 1023)).resize((1080, 603), Image.LANCZOS).convert("RGBA")
avatar_ch = sh_full.crop((20, 1166, 86, 1232)).resize((84, 84), Image.LANCZOS).convert("RGBA")
am = Image.new("L", (84, 84), 0); ImageDraw.Draw(am).ellipse((0, 0, 83, 83), fill=255); avatar_ch.putalpha(am)
def emoji(ch, px):
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=ImageFont.truetype(EMO, 109), embedded_color=True)
    return im.crop(im.getbbox()).resize((px, px), Image.LANCZOS)
SNOW, SNOWMAN = emoji("❄", 40), emoji("⛄", 40)
VIEWS = 3878122
f_t = fnt(44, XB); f_m = fnt(30, SEMI); f_ch2 = fnt(34, SEMI); f_c = fnt(30, SEMI)
TOP = 400                                                     # верх миниатюры
Y_STAT = TOP + 603 + 140 + 20


def fmt(n): return f"{n:,}".replace(",", " ")


def ui_layer(n, sel):
    """Страница ролика в стиле YouTube; n — число просмотров на экране, sel — доля выделения 0..1"""
    L = Image.new("RGBA", (W, 1500), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    L.alpha_composite(thumb, (0, 0)); d.rectangle((0, 595, 120, 603), fill=(255, 0, 0, 255))
    d = ImageDraw.Draw(L); y = 603 + 28
    x = 24
    for part in ["Морозко", None, "| Русская народная зимняя"]:
        if part is None: L.alpha_composite(SNOW, (int(x), y + 3)); x += 50
        else: d.text((x, y), part, font=f_t, fill=WHITE); x += f_t.getlength(part) + 12
    x = 24; y += 60
    d.text((x, y), "сказка", font=f_t, fill=WHITE); x += f_t.getlength("сказка") + 12; L.alpha_composite(SNOWMAN, (int(x), y + 3)); x += 52
    d.text((x, y), "| Мультфильм для детей", font=f_t, fill=WHITE)
    y += 78; label = f"{fmt(n)} просмотра"; lw = f_m.getlength(f"{fmt(VIEWS)} просмотра")
    if sel > 0:
        sw = int((lw + 16) * sel); sl = Image.new("RGBA", (int(lw + 16), 46), (0, 0, 0, 0))
        ImageDraw.Draw(sl).rounded_rectangle((0, 0, int(lw + 16) - 1, 45), 6, fill=(56, 118, 235, 190))
        L.alpha_composite(sl.crop((0, 0, max(sw, 1), 46)), (16, y - 8))
    d.text((24, y), label, font=f_m, fill=(235, 235, 235, 255) if sel > 0.5 else (175, 175, 180, 255))
    d.text((24 + lw + 22, y), "3 нед. назад   #Морозко", font=f_m, fill=(175, 175, 180, 255)); d.text((24 + lw + 22 + f_m.getlength("3 нед. назад   #Морозко  "), y), "Ещё", font=f_m, fill=WHITE)
    y += 78; L.alpha_composite(avatar_ch, (24, y)); d.text((126, y + 20), "Rusneuro", font=f_ch2, fill=WHITE); d.text((126 + f_ch2.getlength("Rusneuro") + 16, y + 26), "30,1 тыс.", font=f_m, fill=(175, 175, 180, 255))
    d.rounded_rectangle((820, y + 10, 1056, y + 74), 32, fill=(240, 240, 240, 255)); d.text((850, y + 26), "Подписаться", font=f_c, fill=(20, 20, 20, 255))
    y += 118; xx = 24
    for t in ["👍 8,7 тыс.", "Поделиться", "0", "Пожаловаться"]:
        t = t.replace("👍 ", ""); w = int(f_c.getlength(t)) + 52
        d.rounded_rectangle((xx, y, xx + w, y + 62), 31, fill=(255, 255, 255, 30)); d.text((xx + 26, y + 15), t, font=f_c, fill=WHITE); xx += w + 16
    return L


def cursor_img(sz=64):
    pts = [(0, 0), (0, 0.84), (0.2, 0.67), (0.34, 1.0), (0.46, 0.95), (0.33, 0.63), (0.58, 0.63)]
    im = Image.new("RGBA", (sz * 2, sz * 2), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(6 + x * sz * 1.6, 8 + y * sz * 1.6) for x, y in pts], fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d.polygon([(4 + x * sz * 1.6, 4 + y * sz * 1.6) for x, y in pts], fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=4)
    return im
CUR = cursor_img()
M1_LEN = (F_CL - F_M1) / FPS


def page_frame(i):
    t = i / FPS; img = Image.new("RGBA", (W, H), (0, 0, 0, 255))
    g = Image.new("RGBA", (W, H)); a = np.zeros((H, W, 4), np.uint8); yy = np.linspace(0, 1, H)[:, None]
    a[..., 0] = (74 * np.clip(1 - yy * 1.25, 0, 1)); a[..., 1] = (38 * np.clip(1 - yy * 1.25, 0, 1)); a[..., 2] = (30 * np.clip(1 - yy * 1.25, 0, 1)); a[..., 3] = 255
    img = Image.fromarray(a)
    n = int(VIEWS * ease((t - 0.1) / 0.75)); sel = ease((t - 0.85) / 0.5)
    ui = ui_layer(n, sel)
    cx_end = 24 + f_m.getlength(f"{fmt(VIEWS)} просмотра"); sy = 603 + 28 + 60 + 78 + 17
    # курсор: заходит справа-снизу к началу текста, ведёт выделение до конца
    p = ease((t - 0.2) / 0.65)
    if t < 0.85: cx, cy = 900 + (24 - 900) * p, 1250 + (sy - 1250) * p - 90 * math.sin(math.pi * p)
    else: cx, cy = 24 + (cx_end - 24) * sel, sy
    ui.alpha_composite(CUR, (int(cx) - 6, int(cy) - 6))
    s = (0.94 + 0.06 * ease(t / 0.35)) * (1 + 0.13 * ease((t - 1.5) / 0.7))
    al = ease(t / 0.25); c = ui.resize((int(W * s), int(1500 * s)), Image.LANCZOS)
    if al < 1: c.putalpha(Image.fromarray((np.array(c.split()[3]) * al).astype(np.uint8)))
    ox = int(100 * (1 - s)); oy = int(TOP + 40 * (1 - ease(t / 0.35)) + 769 * (1 - s))
    img.alpha_composite(c, (ox, oy + 0)); return img


# ---------------- вставка 3: сутки → сектор 20 минут (камера наезжает на кольцо)
R0 = 300; ZMAX = 2.8
f_big = fnt(230); f_sm = fnt(40); f_lbl = fnt(34)


def ring_frame(i):
    t = i / FPS; im = Image.new("RGBA", (W, 1920), (12, 12, 14, 255))
    d0 = ImageDraw.Draw(im)
    for gx in range(30, W, 60):                                   # тихая точечная сетка
        for gy in range(30, 1700, 60): d0.ellipse((gx - 2, gy - 2, gx + 2, gy + 2), fill=(30, 30, 34, 255))
    zt = ease((t - 0.55) / 1.0); z = 1 + (ZMAX - 1) * zt
    ytop = 500 + 140 * zt; cx, cy = 540, ytop + R0 * z; r = R0 * z
    S = 2; big = Image.new("RGBA", (W * S, 1920 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(big)
    ap = ease(t / 0.5); sweep = 360 * ap; wd = (46 * z ** 0.55)
    box = tuple(v * S for v in (cx - r, cy - r, cx + r, cy + r))
    if sweep > 0.5: d.arc(box, -90, -90 + sweep, fill=(48, 48, 54, 255), width=int(wd * S))
    for h in range(24):
        if h * 15 > sweep: continue
        ang = math.radians(h * 15 - 90); r0 = r + wd * 0.9; r1 = r0 + (30 if h % 6 == 0 else 16) * z ** 0.5
        c = (150, 150, 156, 255) if h % 6 == 0 else (80, 80, 86, 255)
        d.line([(cx + r0 * math.cos(ang)) * S, (cy + r0 * math.sin(ang)) * S, (cx + r1 * math.cos(ang)) * S, (cy + r1 * math.sin(ang)) * S], fill=c, width=int((5 if h % 6 == 0 else 3) * S))
    fa = max(0.0, min(1.0, (z - 1.4) / 0.8))                      # метки по 5 минут первого часа проявляются при наезде
    if fa > 0:
        for k in range(1, 12):
            ang = math.radians(k * 1.25 - 90); r0 = r + wd * 0.9; r1 = r0 + 14 * z ** 0.5
            d.line([(cx + r0 * math.cos(ang)) * S, (cy + r0 * math.sin(ang)) * S, (cx + r1 * math.cos(ang)) * S, (cy + r1 * math.sin(ang)) * S], fill=(int(110 * fa) + 20, int(110 * fa) + 20, int(116 * fa) + 20, 255), width=3 * S)
    fill = ease((t - 0.55) / 0.8) * 5.0
    if fill > 0.02:
        glow = Image.new("RGBA", big.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        gd.arc(tuple(v * S for v in (cx - r, cy - r, cx + r, cy + r)), -90, -90 + fill, fill=(255, 214, 10, 160), width=int((wd + 40) * S))
        big.alpha_composite(glow.filter(ImageFilter.GaussianBlur(18 * S)))
        d = ImageDraw.Draw(big); d.arc(box, -90, -90 + fill, fill=YEL, width=int((wd + 12) * S))
    big = big.resize((W, 1920), Image.LANCZOS); out = im; out.alpha_composite(big)
    dd = ImageDraw.Draw(out)
    lab = ease(1 - (z - 1) / 0.6) if z < 1.6 else 0
    if lab > 0.02:
        for hh, tx in [(0, "0"), (6, "6"), (12, "12"), (18, "18")]:
            ang = math.radians(hh * 15 - 90); rr_ = r + wd + 70; lx, ly = cx + rr_ * math.cos(ang), cy + rr_ * math.sin(ang)
            dd.text((lx - f_lbl.getlength(tx) / 2, ly - 20), tx, font=f_lbl, fill=(150, 150, 156, int(255 * lab)))
        t24 = "24 ч"; dd.text((540 - fnt(120).getlength(t24) / 2, cy - 80), t24, font=fnt(120), fill=(255, 255, 255, int(255 * lab)))
    n = int(round(20 * ease((t - 0.7) / 0.7))); tl = t - 0.7
    if tl > 0:
        lyr = text_layer([[(f"{n}", YEL), (" мин", YEL)]], 230, 12)
        sc = 1 + 0.12 * (1 - min(max(t - 1.4, 0) / 0.16, 1)) ** 2 if t > 1.4 else 1.0
        if sc > 1.001: lyr = lyr.resize((int(lyr.size[0] * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
        paste_center(out, lyr, W // 2, 1150)
        if t > 1.4:
            s2 = "из 24 часов в сутках"; a2 = int(255 * ease((t - 1.4) / 0.3)); dd.text((540 - f_sm.getlength(s2) / 2, 1290), s2, font=f_sm, fill=(150, 150, 156, a2))
    return out


# ---------------- слова и субтитры
words = json.load(open(f"{ROOT}/scripts/монтаж_слова/newhook.words.json")); words = words if isinstance(words, list) else words.get("words", words)
tok = [((x.get("word") or x.get("w")).strip(" ,.?!").lower().replace("youtube", "YouTube"), x.get("start", x.get("s"))) for x in words]
print("слова:", [(t, round(s, 2)) for t, s in tok])
groups = [[0, 1], [2], [3], [4], [5, 6], [7], [8, 9], [10, 11, 12], [13], [14, 15, 16], [17, 18, 19], [20], [21, 22], [23, 24], [25, 26, 27], [28, 29], [30, 31]]
KEY = {3, 5, 15}
# индексы: 3 «миллионы», 5 «сколько», 15 «20 минут» (группа [28,29]) — проверка ниже
assert tok[3][0] == "миллионы" and tok[7][0] == "сколько" and tok[28][0] == "20"
groups = [[0, 1], [2], [3], [4], [5, 6], [7], [8, 9], [10, 11, 12], [13], [14, 15], [16, 17], [18], [19, 20], [21, 22], [23, 24], [25, 26, 27], [28, 29], [30, 31]]
KEY = {2, 5, 16}
caps = []
for gi, g in enumerate(groups):
    caps.append([int(round(tok[g[0]][1] * FPS)), None, " ".join(tok[i][0] for i in g), gi in KEY])
for a, b in zip(caps, caps[1:]): a[1] = b[0]
caps[-1][1] = NF
print("субтитры:", [(c[2], c[0] / FPS) for c in caps])
cache = {}
for _, _, t, k in caps:
    lyr = text_layer([[(t, YEL if k else WHITE)]], 84, 8, width=W); cache[(t, k)] = lyr.crop((0, 0, W, 84 + 40 + 24))


def cap_overlay(f):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cy = 1700 if (f < F_M1 or F_A2 <= f < F_M2) else 1760
    for f0, f1, t, k in caps:
        if f0 <= f < f1:
            e = (f - f0) / FPS; sc = 1 + 0.18 * (1 - min(e / 0.10, 1)) ** 2; lyr = cache[(t, k)]
            if sc > 1.001: lyr = lyr.resize((int(W * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
            paste_center(img, lyr, W // 2, cy); break
    return img


if os.environ.get("TEST"):
    S = os.environ["TEST"]
    for k in (5, 18, 28, 40, 60): page_frame(k).convert("RGB").resize((360, 640)).save(f"{S}/t1_{k}.png")
    for k in (5, 20, 33, 42, 55): ring_frame(k).convert("RGB").resize((360, 640)).save(f"{S}/t2_{k}.png")
    raise SystemExit
for p in glob.glob(f"{TMP}/*.png"): os.remove(p)
for f in range(NF): cap_overlay(f).save(f"{TMP}/ov_{f:04d}.png")
for i in range(F_CL - F_M1): page_frame(i).convert("RGB").save(f"{TMP}/m1_{i:04d}.png")
for i in range(NF - F_M2): ring_frame(i).convert("RGB").save(f"{TMP}/m2_{i:04d}.png")
print("кадры готовы")

# ---------------- видео
n1, nc, na, n2 = F_CL - F_M1, F_A2 - F_CL, F_M2 - F_A2, NF - F_M2
fc = (f"[0:v]fps={FPS},setsar=1,format=yuv420p,split=2[h1][h2];[h1]trim=0:{F_M1 / FPS},setpts=PTS-STARTPTS[a1];"
      f"[h2]trim={F_A2 / FPS}:{F_M2 / FPS},setpts=PTS-STARTPTS[a2];"
      f"[1:v]fps={FPS},setsar=1,format=yuv420p[m1];[2:v]fps={FPS},setsar=1,format=yuv420p[m2];"
      f"[3:v]trim=start={CLIP_SS},setpts=PTS-STARTPTS,fps={FPS},scale={W}:{H},setsar=1,format=yuv420p,trim=end_frame={nc},setpts=PTS-STARTPTS[c];"
      f"[a1][m1][c][a2][m2]concat=n=5:v=1:a=0[b];[b][4:v]overlay=0:0:shortest=1,format=yuv420p[h];"
      f"[5:v]trim=start={CUT},setpts=PTS-STARTPTS,fps={FPS},setsar=1,format=yuv420p[r];[h][r]concat=n=2:v=1:a=0[v]")
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", HOOK, "-framerate", str(FPS), "-i", f"{TMP}/m1_%04d.png", "-framerate", str(FPS), "-i", f"{TMP}/m2_%04d.png",
     "-i", CLIP, "-framerate", str(FPS), "-i", f"{TMP}/ov_%04d.png", "-i", V7, "-filter_complex", fc, "-map", "[v]", "-c:v", "libx264", "-crf", "12", "-preset", "medium", f"{TMP}/video.mp4"])

# ---------------- мягкие звуки вставок (синтез)
SR = 48000
def tone(f0, f1, dur, vol, att=0.02):
    n = int(SR * dur); t = np.arange(n) / SR; fr = np.linspace(f0, f1, n); ph = 2 * np.pi * np.cumsum(fr) / SR
    env = np.minimum(t / att, 1) * np.exp(-t * 5 / dur); return np.sin(ph) * env * vol
def swell(dur, vol, lo=300):
    n = int(SR * dur); t = np.arange(n) / SR; x = np.random.RandomState(1).randn(n)
    k = np.exp(-np.arange(400) / 90.0); x = np.convolve(x, k / k.sum(), "same"); x = np.convolve(x, k / k.sum(), "same")
    env = np.sin(np.pi * t / dur) ** 2; return x / np.abs(x).max() * env * vol
sfx = np.zeros(int(SR * HOOK_LEN) + SR)
def put(sig, at): i = int(at * SR); sfx[i:i + len(sig)] += sig
put(swell(0.45, 0.10), 0.5); put(tone(380, 520, 0.5, 0.06, 0.2), 1.5); put(tone(520, 520, 0.5, 0.10), 1.75)            # страница, подсветка просмотров
put(swell(0.4, 0.08), 3.05); put(swell(0.45, 0.10), 9.35)                       # запись, круг
put(tone(280, 420, 1.1, 0.07, 0.3), 9.85); put(tone(660, 660, 0.9, 0.10), 10.7); put(tone(990, 990, 0.8, 0.05), 10.7)   # сектор, «20 мин»
st = np.stack([sfx, sfx], 1).astype(np.float32); import wave
with wave.open(f"{TMP}/sfx.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(st, -1, 1) * 32767).astype("<i2").tobytes())

# ---------------- звук: голос хука + музыка с 98,0 с + звук v7 с 9,68 с
M0 = 100 + CUT - HOOK_LEN
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{M0:.2f}", "-i", MUSIC_SRC, "-t", f"{HOOK_LEN + 0.1:.2f}", "-vn", "-ac", "2", "-ar", "48000", f"{TMP}/music_hook.wav"])
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", HOOK, "-i", f"{TMP}/music_hook.wav", "-filter_complex",
     f"[0:a]atrim=0:{HOOK_LEN},asetpts=PTS-STARTPTS,aresample=48000,apad=whole_dur={HOOK_LEN},aformat=channel_layouts=stereo,asplit=2[v][vs];"
     f"[1:a]atrim=0:{HOOK_LEN},highpass=f=55,afade=t=in:st=0:d=0.06,volume=-13dB[m];"
     "[m][vs]sidechaincompress=threshold=0.02:ratio=8:attack=8:release=300[md];[v][md]amix=inputs=2:normalize=0:duration=first[a]",
     "-map", "[a]", "-ac", "2", "-ar", "48000", f"{TMP}/hook_mix.wav"])
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{CUT}", "-i", V7, "-vn", "-ac", "2", "-ar", "48000", f"{TMP}/v7_rest.wav"])


def mean_db(path, ss, t):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", str(ss), "-t", str(t), "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("mean_volume:")[1].split("dB")[0])


gain = mean_db(f"{TMP}/v7_rest.wav", 0.1, 2.4) - mean_db(f"{TMP}/hook_mix.wav", 0.6, 10.8)
print(f"поправка громкости хука {gain:+.1f} дБ")
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", f"{TMP}/hook_mix.wav", "-i", f"{TMP}/sfx.wav", "-i", f"{TMP}/v7_rest.wav", "-filter_complex",
     f"[0:a]volume={gain}dB[h];[1:a]atrim=0:{HOOK_LEN},asetpts=PTS-STARTPTS[s];[h][s]amix=inputs=2:normalize=0:duration=first,afade=t=out:st={HOOK_LEN - 0.04}:d=0.04[a0];"
     "[2:a]afade=t=in:st=0:d=0.04[a1];[a0][a1]concat=n=2:v=0:a=1,alimiter=limit=0.88:level=disabled[a]", "-map", "[a]", f"{TMP}/audio.wav"])
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", f"{TMP}/video.mp4", "-i", f"{TMP}/audio.wav", "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", f"{OUT}/{NAME}.mp4"])
print("ГОТОВО:", f"{OUT}/{NAME}.mp4")
