"""Рилс №36 «Ролик по таймеру» (18.12.2026). Собран без пользователя (правило 14.12).
Как у @kellanhenneberry: секундомер в углу идёт весь ролик. Аватар только в хуке (белый) и после «ждать» (серый = прошла неделя).
Вставки: YouTube («Ушанка Выжил», «День 180» 421 тыс.), ChatGPT и Forge Vision со сценарием готового ролика
(зомби-апокалипсис, стиль «Зомби-выживание»), заставка FV с новым логотипом («целая студия в одной программе»), большой секундомер 02:10→15:00,
готовый ролик (велоцирапторы, без звука) + плашки «Без лимитов/токенов/водяного знака», загрузка в YouTube, ЗАГЛУШКА скрина
Studio за неделю (124,8 тыс., 1 034,67 $), промокоды, «СТА ПОД РИЛСЫ». Музыка DAPHNI — Poly тихо.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel36.py
"""
import json, os, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter



ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-18/рилс36"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r36build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс36_v2")
AW, AG = f"{S}/рилс36/36_аватар_белый.mp4", f"{S}/рилс36/36_аватар_серый.mp4"
WCUT, GDUR = 39.25, 13.087
DUR = WCUT + GDUR
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SR = 48000
FACE = (540, 740)
def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"
N = "fps=30,format=yuv420p,setsar=1"
O = dict(YT=3.48, GPT=13.0, INTRO=17.9, FV=21.9, WAIT=26.3, RDY=32.5, UPL=37.3, G0=39.0, STU=40.45, PROMO=42.9, CTA=49.25)
INPUTS = [AW, AG, f"{HF}/cards36.mp4", f"{HF}/gpt36.mp4", f"{HF}/intro36.mp4", f"{HF}/fv36.mp4", f"{S}/рилс36/drive/готовый_ролик.mp4", f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4", f"{S}/общие/DAPHNI_Poly.mp4"]
def cs(a, b): return f"trim={a}:{b},setpts=PTS-STARTPTS,{N}"
g = lambda t: t - WCUT                       # время серой дорожки
segs = [
    (0, f"trim=0:1.60,setpts=PTS-STARTPTS,{N}"),
    (0, f"trim=1.60:{O['YT']},setpts=PTS-STARTPTS,{zoomcrop(1.15)},{N}"),
    (2, cs(0, 9.52)), (3, cs(0, 4.9)), (4, cs(0, 4.0)), (5, cs(0, 4.4)), (2, cs(9.52, 15.72)),
    (6, f"trim=17.35:21.2,setpts=(PTS-STARTPTS)*1.25,scale=1080:1920:flags=lanczos,{N},trim=0:{O['UPL'] - O['RDY']:.3f},setpts=PTS-STARTPTS"),
    (2, cs(15.72, 17.42)),
    (1, f"trim=0:{g(O['STU']):.3f},setpts=PTS-STARTPTS,tpad=start_duration={WCUT - O['G0']:.2f}:start_mode=clone,{N}"),
    (2, cs(17.42, 19.87)),
    (2, cs(19.87, 26.22)),
    (7, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR - O['CTA']:.3f},setpts=PTS-STARTPTS,{N}"),
]
AVON = [(0, O["YT"]), (O["G0"], O["STU"])]; NOSUB = (O["RDY"], O["UPL"])

# --- секундомер в углу (кадры PIL): 2,74 → 26,3 с: 00:00 → 02:10; после готового ролика 15:00 → дальше 1:1
SW = f"{TMP}/sw"; os.makedirs(SW, exist_ok=True)
fsw = ImageFont.truetype(MX, 50); T0 = 2.74; NF = int((O["G0"] - T0) * 30)
for k in range(NF):
    t = T0 + k / 30
    if t < O["WAIT"]: v = (t - T0) / (O["WAIT"] - T0) * 130
    elif t < O["RDY"]: v = None
    else: v = 900 + (t - O["RDY"])
    im = Image.new("RGBA", (330, 110), (0, 0, 0, 0))
    if v is not None:
        d = ImageDraw.Draw(im); d.rounded_rectangle((4, 8, 326, 102), 47, fill=(17, 17, 17, 225))
        d.ellipse((34, 44, 56, 66), fill=(226, 65, 43))
        txt = f"{int(v // 60):02d}:{int(v % 60):02d}.{int((v * 100) % 100):02d}"
        d.text((74, 26), txt, font=fsw, fill=(255, 255, 255))
    im.save(f"{SW}/{k:04d}.png")

# --- субтитры
def words(p):
    d = json.load(open(p, encoding="utf-8")); return d["words"]
W = [dict(w, s=w["start"], e=w["end"]) for w in words(f"{ROOT}/монтаж_слова/36_аватар_белый.words.json")]
W += [dict(w, s=w["start"] + WCUT, e=w["end"] + WCUT) for w in words(f"{ROOT}/монтаж_слова/36_аватар_серый.words.json")]
chunks, cur = [], []
for w in W:
    cur.append(w)
    if w["word"][-1] in ".,!?»" or len(cur) == 2: chunks.append(cur); cur = []
if cur: chunks.append(cur)
def sub_png(i, txt):
    size = 58; f = ImageFont.truetype(FM, size)
    while f.getlength(txt) > 940 and size > 36: size -= 2; f = ImageFont.truetype(FM, size)
    im = Image.new("RGBA", (1080, 160), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.text((540 - f.getlength(txt) / 2, 40), txt, font=f, fill=(255, 255, 255, 255), stroke_width=6, stroke_fill=(0, 0, 0, 255))
    p = f"{TMP}/sub{i:03d}.png"; im.save(p); return p
sub_items = []
for i, c in enumerate(chunks):
    a = c[0]["s"]; b = chunks[i + 1][0]["s"] if i + 1 < len(chunks) else DUR
    b = min(b - 0.034, c[-1]["e"] + 0.5)
    if NOSUB[0] - 0.05 <= a < NOSUB[1] - 0.05: continue
    if a < NOSUB[0] < b: b = NOSUB[0]
    txt = " ".join(x["word"] for x in c).replace("ForgeVision", "Forge Vision").strip(" ,.?")
    on = any(x <= a < y for x, y in AVON)
    sub_items.append((sub_png(i, txt), a, b, 1290 if on else 1560))

def pill(txt, path):
    f = ImageFont.truetype(MX, 44); w = int(f.getlength(txt)) + 170
    im = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 30, w + 20, 130), 50, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 20, 120), 50, fill=(255, 253, 249, 255))
    dr.ellipse((44, 40, 104, 100), fill=(47, 158, 98)); dr.line((60, 71, 71, 82, 90, 58), fill=(255, 255, 255), width=7, joint="curve")
    dr.text((124, 42), txt, font=f, fill=(36, 34, 31)); im.save(path); return im.size[0]
PW = [pill(t, f"{TMP}/p{i}.png") for i, t in enumerate(["Без лимитов", "Без токенов", "Без водяного знака"])]
PT = [33.94, 34.48, 36.18]

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(36)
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
add(2.74, tock(1200, 0.05), 0.14); add(2.80, tock(900, 0.08), 0.12)          # щелчок секундомера
o = O["YT"]; add(o, whoosh(0.5), 0.09); add(o + 2.16, whoosh(0.4), 0.07); add(o + 4.0, whoosh(1.0, 1500), 0.05); add(o + 5.2, tock(480), CL); add(o + 9.0, tock(520), CL)
gg = O["GPT"]; add(gg + 0.32, tock(480), CL)
tt = typeTimes("Сценарий для Shorts: первые сутки зомби-апокалипсиса")
for x in tt: key(gg + 0.42 + x - 0.012, 0.5)
TS = 0.42 + tt[-1] + 0.12; add(gg + TS, tock(620, 0.1), CL); add(gg + TS + 0.08, whoosh(0.45), 0.08); add(gg + 4.3, tock(700, 0.06), 0.10); add(gg + 4.68, tock(880, 0.08), 0.10)
i0 = O["INTRO"]; add(i0 + 0.2, whoosh(1.0, 600), 0.14); add(i0 + 0.3, tock(110, 0.5), 0.18); add(i0 + 1.1, tock(1760, 0.25), 0.05)
f = O["FV"]; add(f + 0.5, tock(480), CL); key(f + 0.58); key(f + 0.64); add(f + 1.25, whoosh(0.5), 0.07)
add(f + 2.12, tock(520), CL); add(f + 2.4, tock(520), CL); add(f + 2.45, whoosh(0.4), 0.07); add(f + 2.85, tock(560), CL); add(f + 3.66, tock(620, 0.1), CL + 0.04)
w0 = O["WAIT"]; add(w0, whoosh(0.5), 0.08)
for k in range(40): add(w0 + 0.2 + 5.4 * (k / 40) ** 0.6, tock(1500, 0.02), 0.03)      # тиканье
add(w0 + 5.6, tock(880, 0.12), 0.14); add(w0 + 5.75, tock(1320, 0.12), 0.08)
add(O["RDY"], whoosh(0.5), 0.08)
for t in PT: add(t, tock(760, 0.07), 0.12)
u = O["UPL"]; add(u, whoosh(0.4), 0.07); add(u + 0.52, tock(480), CL); add(u + 1.1, tock(520), CL); add(u + 1.24, tock(880, 0.08), 0.10)
add(O["G0"], whoosh(0.7, 500), 0.10); add(O["STU"], whoosh(0.4), 0.08); add(O["STU"] + 1.5, tock(880, 0.08), 0.10)
p = O["PROMO"]; add(p, whoosh(0.5), 0.08)
for t in (2.3, 3.5, 4.5): add(p + t, tock(760, 0.07), 0.12)
add(O["CTA"], whoosh(0.45), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

inp = []
for pth in INPUTS: inp += ["-i", pth]
ISW = len(INPUTS); inp += ["-framerate", "30", "-i", f"{SW}/%04d.png"]
IP = ISW + 1
for i in range(3): inp += ["-loop", "1", "-t", f"{DUR:.3f}", "-i", f"{TMP}/p{i}.png"]
ISFX = IP + 3; inp += ["-i", f"{TMP}/sfx.wav"]
for pth, *_ in sub_items: inp += ["-i", pth]
fc = []
for k, (i, flt) in enumerate(segs): fc.append(f"[{i}:v]{flt}[g{k}]")
fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[base]")
fc.append(f"[{ISW}:v]setpts=PTS+{T0}/TB[swv];[base][swv]overlay=720:'if(between(t,{O["RDY"]},{O["UPL"]}),660,70)':eof_action=pass[b0]")
last = "b0"
for i, (pw, t) in enumerate(zip(PW, PT)):
    fc.append(f"[{IP + i}:v]format=rgba,fade=in:st={t}:d=0.2:alpha=1[pi{i}];[{last}][pi{i}]overlay=(W-{pw})/2:'{1150 + i * 130}+30*max(0,1-(t-{t})/0.3)':enable='between(t,{t},{O['UPL']})'[pp{i}]"); last = f"pp{i}"
for j, (pth, a, b, y) in enumerate(sub_items):
    fc.append(f"[{last}][{ISFX + 1 + j}:v]overlay=0:{y - 40}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last = f"t{j}"
fc.append(f"[{last}]format=yuv420p[v]")
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc.append(f"[0:a]atrim=0:{WCUT},asetpts=PTS-STARTPTS,{AF},afade=out:st={WCUT-0.05}:d=0.05[a1];[1:a]{AF}[a2];[a1][a2]concat=n=2:v=0:a=1[ac]")
fc.append(f"[ac]loudnorm=I=-16:TP=-2[va];[8:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,{AF},loudnorm=I=-29:TP=-9,afade=in:d=0.5,afade=out:st={DUR-1.5}:d=1.5[mu]")
fc.append(f"[{ISFX}:a]{AF}[fx];[va][mu][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
res = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR:.3f}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(res, f"{DUR:.2f}")
