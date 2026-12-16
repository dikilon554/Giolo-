"""Рилс №31 «Смотри до конца» (16.12.2026).
Хук: мини-мультик (10 с, свой звук, полоса прогресса). Аватар на весь экран только 0–2,3 с и 31,3–33,2 с
(без окошка на вставках). Вставки: светлые карточки (просмотры 6 144 341, «без камеры/микрофона/монтажа»,
промокоды), «СКОЛЬКО ПЛАТИТ ЮТУБ», ChatGPT (5 идей → сценарий готового ролика), кусок Шукура,
Forge Vision (3D-мультфильм), готовый ролик 7 с со своим звуком (аватар молчит), «СТА ПОД РИЛСЫ».
Без музыки. Итог −14 LUFS. Запуск: /home/user/gigaam-venv/bin/python scripts/reel31.py
"""
import json, os, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-16/рилс31"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r31build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс31_v2")
AV = f"{S}/рилс31/31_аватар.mp4"; ADUR = 41.016
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SR = 48000


# --- монтажный лист: время аватара -> время выхода
HOOK = 10.0; READY = 7.0; PA, PB = 31.10, 31.30          # пауза аватара на готовый ролик
SM = 0.72; TR = 0.6                                       # «Смотри» до мультика, длина перехода
def out(a): return a if a <= SM else (a + HOOK if a <= PA else a - PB + HOOK + PA + READY)
DUR = out(ADUR)
A_CARD1, A_PAY, A_GPT, A_SHU, A_CARD2, A_FV, A_AV2, A_CARD3, A_CTA = 2.30, 5.60, 8.45, 15.30, 17.20, 21.80, PB, 33.20, 38.55
FACE = (540, 740)
def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"
N = "fps=30,format=yuv420p,setsar=1"
INPUTS = [AV, f"{S}/рилс31/drive/мини_мультик.mp4", f"{HF}/cards31.mp4", f"{S}/общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4", f"{HF}/gpt31.mp4",
          f"{S}/общие/рилс_шукура.mp4", f"{HF}/fv31.mp4", f"{S}/рилс31/drive/готовый_ролик.mp4", f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4"]
d = lambda a, b: f"{b - a:.3f}"
segs = [
    (0, f"trim=0:{SM},setpts=PTS-STARTPTS,{N}"),
    ("TR", f"{N}"),
    (1, f"trim={8+TR}:18,setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6,{N}[cv];color=c=0xE2412B:s=1080x10:r=30:d=10[pb];[cv][pb]overlay=x='-1080+1080*(t+{TR})/10':y=1906:shortest=1"),
    (0, f"trim={SM}:{A_CARD1},setpts=PTS-STARTPTS,{N}"),
    (2, f"trim=0:3.30,setpts=PTS-STARTPTS,{N}"),
    (3, f"setpts=(PTS-STARTPTS)/0.94,scale=1080:1920:flags=lanczos,trim=0:{d(A_PAY, A_GPT)},setpts=PTS-STARTPTS,{N}"),
    (4, f"trim=0:{d(A_GPT, A_SHU)},setpts=PTS-STARTPTS,{N}"),
    (5, f"trim=12.4:13.92,setpts=(PTS-STARTPTS)/0.8,split[h0][h1];[h1]crop=720:110:0:945,boxblur=12:2[hb];[h0][hb]overlay=0:945,scale=1080:1920:flags=lanczos,trim=0:{d(A_SHU, A_CARD2)},setpts=PTS-STARTPTS,{N}"),
    (2, f"trim=3.30:7.90,setpts=PTS-STARTPTS,{N}"),
    (6, f"trim=0:{d(A_FV, PA)},setpts=PTS-STARTPTS,{N}"),
    (7, f"trim=0:{READY},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,{N}"),
    (0, f"trim={PB}:{A_CARD3},setpts=PTS-STARTPTS,{zoomcrop(1.12)},{N}"),
    (2, f"trim=7.90:13.25,setpts=PTS-STARTPTS,{N}"),
    (8, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{d(A_CTA, ADUR)},setpts=PTS-STARTPTS,{N}"),
]
# --- переход «Смотри» → мультик (кадры PIL)
TRD = f"{TMP}/tr"; os.makedirs(TRD, exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{SM}", "-i", AV, "-frames:v", "1", f"{TRD}/av.png"], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "8", "-t", f"{TR}", "-i", INPUTS[1], "-vf", "fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.6", f"{TRD}/c%02d.png"], check=True)
avim = Image.open(f"{TRD}/av.png").convert("RGB"); NF = int(round(TR * 30))
def ease(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
for k in range(NF):
    u = (k + 1) / NF; base = Image.open(f"{TRD}/c{k + 1:02d}.png").convert("RGB")
    e = ease(min(u / 0.7, 1))
    sw = 1080 + (720 - 1080) * e; shh = 1920 + (720 - 1920) * e                  # окно в кадре аватара
    cx, cy = 540, 960 + (FACE[1] - 960) * e
    src = avim.crop((int(cx - sw / 2), int(cy - shh / 2), int(cx + sw / 2), int(cy + shh / 2)))
    dw = 1080 + (300 - 1080) * e; dh = 1920 + (300 - 1920) * e
    dx = 540 + (850 - 540) * e; dy = 960 + (1640 - 960) * e
    if u > 0.7:  # улетает вниз-вправо
        v = (u - 0.7) / 0.3; v = v * v; dx += 300 * v; dy += 420 * v; dw *= 1 - 0.4 * v; dh *= 1 - 0.4 * v
    dw, dh = max(int(dw), 2), max(int(dh), 2)
    src = src.resize((dw, dh), Image.LANCZOS)
    m = Image.new("L", (dw, dh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, dw - 1, dh - 1), int(min(dw, dh) / 2 * e), fill=255)
    if e > 0.05: ImageDraw.Draw(m).rounded_rectangle((0, 0, dw - 1, dh - 1), int(min(dw, dh) / 2 * e), outline=255)
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse((dx - dw / 2, dy - dh / 2 + 14, dx + dw / 2, dy + dh / 2 + 14), fill=(0, 0, 0, int(110 * e)))
    base = Image.alpha_composite(base.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(18))).convert("RGB")
    ring = Image.new("RGBA", (dw + 12, dh + 12), (0, 0, 0, 0)); ImageDraw.Draw(ring).rounded_rectangle((0, 0, dw + 11, dh + 11), int(min(dw, dh) / 2 * e) + 6, fill=(255, 255, 255, int(255 * e)))
    base.paste(ring, (int(dx - dw / 2) - 6, int(dy - dh / 2) - 6), ring)
    base.paste(src, (int(dx - dw / 2), int(dy - dh / 2)), m)
    ImageDraw.Draw(base).rectangle((0, 1906, int(1080 * (k + 1) / 30 / 10), 1915), fill=(226, 65, 43))
    base.save(f"{TRD}/o{k:02d}.png")

AVON = [(0, A_CARD1), (A_AV2, A_CARD3)]   # аватар на экране (время аватара)

# --- субтитры
dj = json.load(open(f"{ROOT}/монтаж_слова/31_аватар.words.json", encoding="utf-8")); W = dj if isinstance(dj, list) else dj["words"]
chunks, cur = [], []
for w in W:
    cur.append(w)
    if w["word"][-1] in ".,!?»" or len(cur) == 3: chunks.append(cur); cur = []
if cur: chunks.append(cur)
def sub_png(i, txt, ins):
    size = 58 if ins else 60; f = ImageFont.truetype(FM, size)
    while f.getlength(txt) > 940 and size > 36: size -= 2; f = ImageFont.truetype(FM, size)
    im = Image.new("RGBA", (1080, 160), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.text((540 - f.getlength(txt) / 2, 40), txt, font=f, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    p = f"{TMP}/sub{i:03d}.png"; im.save(p); return p
sub_items = []
for i, c in enumerate(chunks):
    a = c[0]["start"]; b = chunks[i + 1][0]["start"] if i + 1 < len(chunks) else ADUR
    b = min(b - 0.034, c[-1]["end"] + 0.6, PA if a < PA else 99, SM if a < SM else 99)
    txt = " ".join(x["word"] for x in c).replace("«", "").replace("»", "").strip(" ,.")
    ins = not any(x <= a < y for x, y in AVON)
    sub_items.append((sub_png(i, txt, ins), out(a), out(b), 1560 if ins else 1290))

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(31)
def tock(f=520, dur=0.12):
    t = np.arange(int(SR * dur)) / SR; e = np.exp(-t * 45) * (1 - np.exp(-t * 900))
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * e
def whoosh(dur, hi=900):
    n = int(SR * dur); X = np.fft.rfft(rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / (1 + (fr / hi) ** 4) / (1 + (200 / np.maximum(fr, 1)) ** 4); x = np.fft.irfft(X, n); t = np.linspace(0, 1, n)
    return x * np.sin(np.pi * t) ** 2 / np.max(np.abs(x))
sfx = np.zeros(int(SR * DUR) + SR)
def add(t, x, g):
    i = int(t * SR); n = min(len(x), len(sfx) - i); sfx[i:i + n] += g * x[:n]
last = -1
def key(t, g=0.55):
    global last
    k = rng.integers(len(KEYS))
    while k == last: k = rng.integers(len(KEYS))
    last = k; add(t, KEYS[k], g * rng.uniform(0.75, 1.1))

CL = 0.22
def typeTimes(m):
    t, acc = [], 0
    for i, c in enumerate(m): acc += 0.024 + ((i * 53) % 7) * 0.005 + (0.035 if c == " " else 0); t.append(acc)
    return t
# переход
add(SM, whoosh(0.55), 0.10)
# карточки 1
o = out(A_CARD1); add(o, whoosh(0.5), 0.09); add(o + 1.85, tock(700, 0.08), 0.12)
add(out(A_PAY), whoosh(0.45), 0.08)
# ChatGPT
g = out(A_GPT); add(g + 0.24, tock(480), CL)
t1 = typeTimes("Придумай 5 идей для вирусных шортсов")
for i, x in enumerate(t1): key(g + 0.3 + x - 0.012, 0.5)
TS1 = 0.3 + t1[-1] + 0.08; add(g + TS1, tock(620, 0.1), CL); add(g + TS1 + 0.08, whoosh(0.4), 0.07)
add(g + 3.42, tock(540), CL); add(g + 3.6, tock(480), CL)
t2 = typeTimes("Сценарий ко второй идее")
for x in t2: key(g + 3.64 + x - 0.012, 0.5)
TS2 = 3.64 + t2[-1] + 0.06; add(g + TS2, tock(620, 0.1), CL); add(g + TS2 + 0.05, whoosh(0.5), 0.08)
add(g + 5.95, tock(700, 0.06), 0.10); add(g + 6.31, tock(880, 0.08), 0.10)
add(out(A_SHU), whoosh(0.5), 0.08)
# карточки 2: перечёркивания
o = out(A_CARD2); add(o, whoosh(0.5), 0.09)
for t in (2.2, 2.96, 3.8): add(o + t, whoosh(0.22, 1500), 0.10); add(o + t + 0.1, tock(400, 0.1), 0.16)
# Forge Vision
f = out(A_FV); add(f + 0.2, tock(480), CL); key(f + 0.3); key(f + 0.36); add(f + 0.95, whoosh(0.55), 0.08)
add(f + 1.68, tock(520), CL); add(f + 2.18, tock(520), CL); add(f + 2.4, whoosh(1.0), 0.08); add(f + 3.66, tock(560), CL)
add(f + 5.08, tock(620, 0.1), CL + 0.04); add(f + 5.2, whoosh(0.35), 0.07)
# карточки 3
o = out(A_CARD3); add(o, whoosh(0.5), 0.09)
for t in (1.55, 2.35, 3.6): add(o + t, tock(760, 0.07), 0.12)
add(out(A_CTA), whoosh(0.45), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

# --- граф ffmpeg
inp = []
for p in INPUTS: inp += ["-i", p]
ITR = len(INPUTS); inp += ["-framerate", "30", "-i", f"{TRD}/o%02d.png"]
ISFX = ITR + 1; inp += ["-i", f"{TMP}/sfx.wav"]
for p, *_ in sub_items: inp += ["-i", p]
fc = []
for k, (i, flt) in enumerate(segs): fc.append(f"[{ITR if i == 'TR' else i}:v]{flt}[g{k}]")
fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[base]")
last = "base"
for j, (p, a, b, y) in enumerate(sub_items):
    fc.append(f"[{last}][{ISFX + 1 + j}:v]overlay=0:{y - 40}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last = f"t{j}"
fc.append(f"[{last}]format=yuv420p[v]")
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc.append(f"[1:a]atrim=8:18,asetpts=PTS-STARTPTS,{AF},afade=in:d=0.05,afade=out:st=9.6:d=0.4,loudnorm=I=-15:TP=-2[a0]")
fc.append(f"[0:a]atrim=0:{SM},asetpts=PTS-STARTPTS,{AF},afade=out:st={SM-0.05}:d=0.05[a00]")
fc.append(f"[0:a]atrim={SM}:{PA},asetpts=PTS-STARTPTS,{AF}[a1]")
fc.append(f"[7:a]atrim=0:{READY},asetpts=PTS-STARTPTS,{AF},afade=out:st={READY-0.7}:d=0.7,loudnorm=I=-15:TP=-2[a2]")
fc.append(f"[0:a]atrim={PB}:{ADUR},asetpts=PTS-STARTPTS,{AF}[a3]")
fc.append(f"[a00][a0][a1][a2][a3]concat=n=5:v=0:a=1[ac];[{ISFX}:a]{AF}[fx];[ac][fx]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
res = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR:.3f}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(res, f"{DUR:.2f}")
