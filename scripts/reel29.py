"""Рилс №29 «Начни с нуля» (16.12.2026).
Монтаж как у конкурента @jennymakescontent: говорящая голова на весь экран в начале и в конце,
в середине — записи/моушн на весь экран, а аватар маленьким окном в левом нижнем углу.
Вставки: моушн YouTube (канал Astraway, скрины пользователя), плашка «СКОЛЬКО ПЛАТИТ ЮТУБ»,
моушн ChatGPT (сценарий = текст готового ролика), кусок Шукура (интро Forge Vision, субтитры размыты),
моушн Forge Vision, готовый ролик Forge Vision (свои субтитры, наши выключены), «СТА ПОД РИЛСЫ».
Без музыки. Звуки: реальные удары клавиш + мягкие клики. Итог −14 LUFS.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel29.py
"""
import json, os, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-16/рилс29"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r29build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс29_v1")
AV = f"{S}/рилс29/29_аватар.mp4"; DUR = 50.064
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SR = 48000

# --- монтажный лист (время выхода)
T_YT, T_PAY, T_GPT, T_SHU, T_FV, T_RDY, T_AV2, T_AV3, T_CTA = 3.90, 8.85, 13.55, 19.20, 24.05, 29.00, 38.45, 40.45, 45.90
FACE = (533, 720)  # центр лица в кадре аватара (YuNet)

def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"

N = "fps=30,format=yuv420p,setsar=1"
segs = [  # (input, filter)
    (0, f"trim=0:2.62,setpts=PTS-STARTPTS,{N}"),
    (0, f"trim=2.62:{T_YT},setpts=PTS-STARTPTS,{zoomcrop(1.15)},{N}"),
    (1, f"trim=0:{T_PAY-T_YT:.3f},setpts=PTS-STARTPTS,{N}"),
    (4, f"setpts=(PTS-STARTPTS)/0.94,scale=1080:1920:flags=lanczos,trim=0:{T_GPT-T_PAY:.3f},setpts=PTS-STARTPTS,{N}"),
    (2, f"trim=0:{T_SHU-T_GPT:.3f},setpts=PTS-STARTPTS,{N}"),
    (5, f"trim=12.4:16.28,setpts=(PTS-STARTPTS)/0.8,split[s0][s1];[s1]crop=720:110:0:945,boxblur=12:2[sb];[s0][sb]overlay=0:945,scale=1080:1920:flags=lanczos,trim=0:{T_FV-T_SHU:.3f},setpts=PTS-STARTPTS,{N}"),
    (3, f"trim=0:{T_RDY-T_FV:.3f},setpts=PTS-STARTPTS,{N}"),
    (6, f"trim=0:{T_AV2-T_RDY:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,{N}"),
    (0, f"trim={T_AV2}:{T_AV3},setpts=PTS-STARTPTS,{zoomcrop(1.18)},{N}"),
    (0, f"trim={T_AV3}:{T_CTA},setpts=PTS-STARTPTS,{N}"),
    (7, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR-T_CTA:.3f},setpts=PTS-STARTPTS,{N}"),
]
INPUTS = [AV, f"{HF}/yt29.mp4", f"{HF}/gpt29.mp4", f"{HF}/fv29.mp4", f"{S}/общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4",
          f"{S}/общие/рилс_шукура.mp4", f"{S}/рилс29/готовый_ролик.mp4", f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4"]

# --- окно аватара (как у конкурента): скруглённый прямоугольник слева внизу
PW, PH, PX, PY = 300, 400, 36, 1490
m = Image.new("L", (PW, PH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, PW - 1, PH - 1), 34, fill=255); m.save(f"{TMP}/pipmask.png")
sh = Image.new("RGBA", (PW + 80, PH + 80), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((40, 48, 40 + PW, 48 + PH), 34, fill=(0, 0, 0, 150))
sh.filter(ImageFilter.GaussianBlur(18)).save(f"{TMP}/pipshadow.png")
PIP_ON = f"between(t,{T_YT},{T_AV2})+between(t,{T_CTA},{DUR})"

# --- субтитры (короткие белые фразы, как у конкурента)
d = json.load(open(f"{ROOT}/монтаж_слова/29_аватар.words.json", encoding="utf-8")); W = d if isinstance(d, list) else d["words"]
chunks, cur = [], []
for w in W:
    cur.append(w)
    t = w["word"]
    if t[-1] in ".,!?»" or len(cur) == 3:
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
subs = []
for i, c in enumerate(chunks):
    a = c[0]["start"]; b = chunks[i + 1][0]["start"] if i + 1 < len(chunks) else DUR
    b = min(b, c[-1]["end"] + 0.6)
    if T_RDY - 0.05 <= a < T_AV2 - 0.05: continue   # готовый ролик — его субтитры
    txt = " ".join(x["word"] for x in c).replace("«", "").replace("»", "").strip(" ,.")
    subs.append((a, b, txt))

def sub_png(i, txt, ins):
    size = 50 if ins else 60; f = ImageFont.truetype(FM, size)
    maxw = 640 if ins else 960
    while f.getlength(txt) > maxw and size > 34: size -= 2; f = ImageFont.truetype(FM, size)
    im = Image.new("RGBA", (1080, 160), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    cx = 715 if ins else 540; x = cx - f.getlength(txt) / 2
    dr.text((x, 40), txt, font=f, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    p = f"{TMP}/sub{i:03d}.png"; im.save(p); return p

sub_items = []
for i, (a, b, txt) in enumerate(subs):
    ins = (T_YT <= a < T_AV2) or a >= T_CTA
    sub_items.append((sub_png(i, txt, ins), a, b, 1600 if ins else 1290))

# --- плашка про промокоды (светлая карточка, наш стиль)
pl = Image.new("RGBA", (920, 230), (0, 0, 0, 0)); dr = ImageDraw.Draw(pl)
shd = Image.new("RGBA", pl.size, (0, 0, 0, 0)); ImageDraw.Draw(shd).rounded_rectangle((20, 28, 900, 214), 40, fill=(0, 0, 0, 90))
pl = Image.alpha_composite(pl, shd.filter(ImageFilter.GaussianBlur(14))); dr = ImageDraw.Draw(pl)
dr.rounded_rectangle((20, 14, 900, 200), 40, fill=(255, 253, 249, 255))
dr.text((70, 44), "Промокоды и бесплатный доступ", font=ImageFont.truetype(MX, 48), fill=(36, 34, 31))
dr.ellipse((70, 132, 88, 150), fill=(212, 82, 42)); dr.text((104, 122), "ссылка в шапке профиля", font=ImageFont.truetype(MS, 38), fill=(95, 90, 82))
pl.save(f"{TMP}/promo.png"); PROMO = (43.05, T_CTA)

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(29)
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
# YouTube
add(T_YT, whoosh(0.5), 0.10); add(T_YT + 1.45, whoosh(0.8), 0.08); add(T_YT + 2.75, tock(500), CL); add(T_YT + 2.95, whoosh(0.5), 0.10); add(T_YT + 4.1, tock(760, 0.06), 0.10)
# ChatGPT: печать по тем же таймингам, что в сцене
msg = "Придумай идею и напиши сценарий на минуту"; acc = 0
for i, c in enumerate(msg):
    acc += 0.03 + ((i * 53) % 7) * 0.006 + (0.045 if c == " " else 0)
    key(T_GPT + 0.42 + acc - 0.012, 0.6 if c == " " else 0.5)
TE = 0.42 + acc; TS = TE + 0.12
add(T_GPT + 0.32, tock(480), CL); add(T_GPT + TS, tock(620, 0.1), CL); add(T_GPT + TS + 0.08, whoosh(0.45), 0.08)
add(T_GPT + 4.75, tock(700, 0.06), 0.10); add(T_GPT + 5.13, tock(880, 0.08), 0.10)
# Forge Vision
add(T_FV + 0.13, tock(480), CL); key(T_FV + 0.22); key(T_FV + 0.29); add(T_FV + 0.7, whoosh(0.5), 0.08)
add(T_FV + 1.4, tock(520), CL); add(T_FV + 1.9, tock(520), CL); add(T_FV + 2.1, whoosh(0.5), 0.08); add(T_FV + 2.75, tock(560), CL)
add(T_FV + 3.55, tock(620, 0.1), CL + 0.04); add(T_FV + 3.68, whoosh(0.35), 0.07)
# плашка
add(PROMO[0], whoosh(0.45), 0.08); add(PROMO[0] + 0.25, tock(760, 0.06), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

# --- граф ffmpeg
inp = []
for p in INPUTS: inp += ["-i", p]
extra = [f"{TMP}/pipmask.png", f"{TMP}/pipshadow.png", f"{TMP}/promo.png", f"{TMP}/sfx.wav"] + [p for p, *_ in sub_items]
for p in extra: inp += ["-i", p]
IM, ISH, IPR, ISFX = len(INPUTS), len(INPUTS) + 1, len(INPUTS) + 2, len(INPUTS) + 3
fc = []
for k, (i, f) in enumerate(segs):
    src = f"[{i}:v]" if "[s0]" not in f else f"[{i}:v]"
    fc.append(f"{src}{f}[g{k}]")
fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[base]")
fc.append(f"[0:v]crop=600:800:{FACE[0]-300}:{FACE[1]-330},scale={PW}:{PH}:flags=lanczos,format=rgba[pv];[{IM}:v]format=gray,scale={PW}:{PH}[pm];[pv][pm]alphamerge[pip]")
fc.append(f"[base][{ISH}:v]overlay={PX-40}:{PY-40}:enable='{PIP_ON}'[b1];[b1][pip]overlay={PX}:{PY}:enable='{PIP_ON}'[b2]")
fc.append(f"[{IPR}:v]format=rgba,fade=in:st={PROMO[0]}:d=0.3:alpha=1[pr];[b2][pr]overlay=80:'if(lt(t,{PROMO[0]+0.45}),330+40*(1-(t-{PROMO[0]})/0.45),330)':enable='between(t,{PROMO[0]},{PROMO[1]})'[b3]")
last = "b3"
for j, (p, a, b, y) in enumerate(sub_items):
    fc.append(f"[{last}][{ISFX+1+j}:v]overlay=0:{y-40}:enable='between(t,{a:.3f},{b:.3f})'[s{j}]"); last = f"s{j}"
fc.append(f"[{last}]format=yuv420p[v]")
fc.append(f"[0:a]aresample={SR},volume=1.0[va];[{ISFX}:a]aresample={SR}[fx];[va][fx]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
out = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", out]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(out)
