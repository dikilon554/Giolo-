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
NAME = os.environ.get("OUT_NAME", "рилс26_новый_хук_v1")
YEL = (255, 214, 10, 255); WHITE = (255, 255, 255, 255)
# границы сцен в кадрах
F_M1, F_CL, F_A2, F_M2 = 25, 78, 163, 235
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


# ---------------- вставка 1: страница ролика «Морозко» (данные со скриншота)
shot = Image.open(SHOT).convert("RGB").crop((0, 62, 1722, 1023)).resize((984, 549), Image.LANCZOS).convert("RGBA")
mask = Image.new("L", shot.size, 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, 983, 548), 28, fill=255); shot.putalpha(mask)
VIEWS = 3878122
CARD_H = 549 + 30 + 2 * 58 + 20 + 50 + 40 + 100
f_title = fnt(46); f_ch = fnt(34); f_sub = fnt(28); f_v = fnt(64)
card_base = Image.new("RGBA", (984, CARD_H), (0, 0, 0, 0)); card_base.alpha_composite(shot, (0, 0))
d = ImageDraw.Draw(card_base); y = 549 + 30
for ln in ["Морозко | Русская народная зимняя", "сказка | Мультфильм для детей"]:
    d.text((0, y), ln, font=f_title, fill=WHITE); y += 58
y += 20; d.text((0, y), "Rusneuro", font=f_ch, fill=(235, 235, 235, 255)); d.text((0 + f_ch.getlength("Rusneuro") + 22, y + 4), "30,1 тыс. подписчиков", font=f_sub, fill=(150, 150, 155, 255))
Y_PILL = y + 50 + 40


def fmt(n): return f"{n:,}".replace(",", " ")


def page_frame(i):
    t = i / FPS; img = bg(); card = card_base.copy(); dd = ImageDraw.Draw(card)
    n = int(VIEWS * ease((t - 0.1) / 0.8)); label = f"{fmt(n)} просмотра"
    pw = int(f_v.getlength(f"{fmt(VIEWS)} просмотра")) + 60; ph = 100
    pill = rr((pw, ph), 26, (42, 42, 46, 255)); hl = ease((t - 0.72) / 0.25)
    if hl > 0:
        fill = rr((pw, ph), 26, YEL); m = Image.new("L", (pw, ph), 0); ImageDraw.Draw(m).rectangle((0, 0, int(pw * hl), ph), fill=255)
        fill.putalpha(Image.fromarray(np.minimum(np.array(fill.split()[3]), np.array(m)))); pill.alpha_composite(fill)
    ImageDraw.Draw(pill).text((30, 14), label, font=f_v, fill=(13, 13, 15, 255) if hl > 0.6 else WHITE)
    pop = 1 + 0.07 * math.sin(min(max((t - 0.72) / 0.5, 0), 1) * math.pi)
    if pop != 1: pill = pill.resize((int(pw * pop), int(ph * pop)), Image.LANCZOS)
    card.alpha_composite(pill, (-(pill.size[0] - pw) // 2, Y_PILL - (pill.size[1] - ph) // 2))
    dd.text((pw + 24, Y_PILL + 34), "3 нед. назад", font=f_sub, fill=(150, 150, 155, 255))
    s = (0.92 + 0.08 * ease(t / 0.3)) * (1 + 0.03 * t / 2.1); a = ease(t / 0.25)
    c = card.resize((int(984 * s), int(CARD_H * s)), Image.LANCZOS)
    if a < 1: al = np.array(c.split()[3]); c.putalpha(Image.fromarray((al * a).astype(np.uint8)))
    img.alpha_composite(c, ((W - c.size[0]) // 2, int(300 + (CARD_H - c.size[1]) / 2)))
    return img


# ---------------- вставка 3: круг суток, сектор 20 мин
CX, CY, R = 540, 740, 330; SS = 2
f_big = fnt(210); f_24 = fnt(120); f_s = fnt(40)


def ring_frame(i):
    t = i / FPS; im = Image.new("RGBA", (W * SS, 1500 * SS), (13, 13, 15, 255)); d = ImageDraw.Draw(im)
    cx, cy, r = CX * SS, (CY - 0) * SS, R * SS
    appear = ease(t / 0.45); sweep = 360 * appear
    box = (cx - r, cy - r, cx + r, cy + r)
    if sweep > 0.5: d.arc(box, -90, -90 + sweep, fill=(52, 52, 58, 255), width=46 * SS)
    for h in range(24):
        ang = math.radians(h * 15 - 90); big = h % 6 == 0; r0 = r + 36 * SS; r1 = r0 + (30 if big else 16) * SS
        if h * 15 <= sweep: d.line((cx + r0 * math.cos(ang), cy + r0 * math.sin(ang), cx + r1 * math.cos(ang), cy + r1 * math.sin(ang)), fill=(120, 120, 126, 255) if big else (70, 70, 76, 255), width=(5 if big else 3) * SS)
    fill = ease((t - 0.45) / 0.95) * 5.0                        # 20 мин из 1440 = 5°
    if fill > 0.01:
        d.pieslice((cx - r - 38 * SS, cy - r - 38 * SS, cx + r + 38 * SS, cy + r + 38 * SS), -90, -90 + fill, fill=YEL)
        d.ellipse((cx - r + 23 * SS, cy - r + 23 * SS, cx + r - 23 * SS, cy + r - 23 * SS), fill=(13, 13, 15, 255))
        d.arc(box, -90, -90 + fill, fill=YEL, width=46 * SS)
    im = im.resize((W, 1500), Image.LANCZOS); out = bg(); out.alpha_composite(im, (0, 0))
    dd = ImageDraw.Draw(out); a = ease(t / 0.4)
    tx = "24 ч"; dd.text((CX - f_24.getlength(tx) / 2, CY - 95), tx, font=f_24, fill=(255, 255, 255, int(255 * a)))
    s2 = "в сутках"; dd.text((CX - f_s.getlength(s2) / 2, CY + 45), s2, font=f_s, fill=(150, 150, 155, int(255 * a)))
    tl = t - 1.25
    if tl > 0:
        sc = 1 + 0.16 * (1 - min(tl / 0.16, 1)) ** 2; lyr = text_layer([[("20 мин", YEL)]], 210, 12)
        if sc > 1.001: lyr = lyr.resize((int(lyr.size[0] * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
        paste_center(out, lyr, W // 2, 1270)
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
put(swell(0.45, 0.10), 0.95); put(tone(520, 520, 0.5, 0.10), 1.75)            # страница, подсветка просмотров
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
