"""Рилс №33 «Как настроить канал» (16.12.2026). Монтаж как у @matx.ytg: аватар только в хуке (0–4,7 с),
дальше светлые панели YouTube с пометками «от руки» (cards33), доход со скрина Studio (6 041,17 $), новая заставка
Forge Vision с новым логотипом, Forge Vision (Марианская впадина), готовый ролик (медузы, без звука), рост, промокоды,
«СТА ПОД РИЛСЫ». Субтитры как у конкурента: белые слова на чёрной плашке. Музыка: свой синтез scripts/music33.py (124 BPM) тихо.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel33.py
"""
import json, os, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter


ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-16/рилс33"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r33build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс33_v1")
AV = f"{S}/рилс33/33_аватар.mp4"; DUR = 71.136
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
SR = 48000
FACE = (540, 740)
def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"
N = "fps=30,format=yuv420p,setsar=1"
INPUTS = [AV, f"{HF}/cards33.mp4", f"{HF}/intro33.mp4", f"{HF}/fv33.mp4", f"{S}/рилс33/drive/видео_170210.mp4", f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4", f"{S}/рилс33/музыка_синт.wav"]
O = dict(C=4.70, INTRO=45.30, FV=48.85, RDY=54.16, GROW=58.40, PROMO=62.00, CTA=68.70)
def cs(a, b): return f"trim={a}:{b},setpts=PTS-STARTPTS,{N}"
segs = [
    (0, f"trim=0:2.30,setpts=PTS-STARTPTS,{N}"),
    (0, f"trim=2.30:{O['C']},setpts=PTS-STARTPTS,{zoomcrop(1.15)},{N}"),
    (1, cs(0, 40.6)), (2, cs(0, 3.55)), (3, cs(0, 5.31)),
    (4, f"trim=12.0:{12.0 + O['GROW'] - O['RDY']:.3f},setpts=PTS-STARTPTS,{N}"),
    (1, cs(40.6, 44.2)), (1, cs(44.2, 50.9)),
    (5, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR - O['CTA']:.3f},setpts=PTS-STARTPTS,{N}"),
]
NOSUB = (O["RDY"], O["GROW"])

# --- субтитры как у конкурента: 1–2 слова, белым на чёрной плашке
d = json.load(open(f"{ROOT}/монтаж_слова/33_аватар.words.json", encoding="utf-8")); W = [w for w in d["words"] if w["start"] < 70.9]
chunks, cur = [], []
for w in W:
    cur.append(w)
    if w["word"][-1] in ".,!?" or len(cur) == 2 or len(" ".join(x["word"] for x in cur)) > 14: chunks.append(cur); cur = []
if cur: chunks.append(cur)
def sub_png(i, txt):
    f = ImageFont.truetype(FM, 56); tw = f.getlength(txt); bb = f.getbbox(txt)
    im = Image.new("RGBA", (1080, 160), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    x0 = 540 - tw / 2; dr.rounded_rectangle((x0 - 26, 30, x0 + tw + 26, 120), 18, fill=(0, 0, 0, 235))
    dr.text((x0, 75 - (bb[1] + bb[3]) / 2), txt, font=f, fill=(255, 255, 255, 255))
    p = f"{TMP}/sub{i:03d}.png"; im.save(p); return p
sub_items = []
for i, c in enumerate(chunks):
    a = c[0]["start"]; b = chunks[i + 1][0]["start"] if i + 1 < len(chunks) else DUR
    b = min(b - 0.034, c[-1]["end"] + 0.5)
    if NOSUB[0] - 0.05 <= a < NOSUB[1] - 0.05: continue
    if a < NOSUB[0] < b: b = NOSUB[0]
    txt = " ".join(x["word"] for x in c).replace("ForgeVision", "Forge Vision").strip(" ,.?")
    sub_items.append((sub_png(i, txt), a, b, 1290 if a < O["C"] else 1520))

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(33)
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
c = O["C"]
def at(t): return c + t      # время файла cards33 -> время ролика (сцены 1–7)
add(at(0), whoosh(0.5), 0.08); add(at(2.9), whoosh(1.4, 1600), 0.05); add(at(3.5), tock(820, 0.07), 0.10)
for t in (4.5, 10.3, 20.38, 26.55, 32.95): add(at(t), whoosh(0.45), 0.08)
for t in (6.4, 14.7, 25.88, 28.45, 34.85, 39.75): add(at(t), tock(700, 0.08), 0.12)          # шаги прогресса
add(at(7.85), tock(380, 0.12), 0.16); add(at(8.7), tock(760, 0.07), 0.10)                     # заблокирован / безопасность
for t in (10.55, 22.23): pass
for k in range(9): key(at(10.55 + k * 0.075), 0.35)                                            # «Мой канал»
for t in (13.38, 14.12, 17.44, 18.4, 19.44): add(at(t), tock(820, 0.06), 0.10)               # шкала доверия
for k in range(19): key(at(22.23 + k * 0.029), 0.3)                                            # почта
add(at(25.83), tock(380, 0.12), 0.16); add(at(28.45), tock(480), CL)                          # крестик / клик «Нет»
add(at(31.34), whoosh(0.2, 1500), 0.08); add(at(32.08), whoosh(0.2, 1500), 0.08)              # зачёркивания
add(at(34.24), tock(480), CL); add(at(35.75), whoosh(0.4), 0.07); add(at(37.42), tock(760, 0.07), 0.10); add(at(38.72), tock(760, 0.07), 0.10)
add(at(39.75), tock(880, 0.1), 0.14)                                                            # «Канал готов»
i0 = O["INTRO"]; add(i0, whoosh(1.1, 600), 0.14); add(i0 + 0.15, tock(110, 0.5), 0.18); add(i0 + 0.95, tock(1760, 0.25), 0.05); add(i0 + 2.3, whoosh(0.5), 0.06)
f = O["FV"]; add(f + 0.13, tock(480), CL); key(f + 0.22); key(f + 0.29); add(f + 0.7, whoosh(0.5), 0.08)
add(f + 1.4, tock(520), CL); add(f + 1.9, tock(520), CL); add(f + 1.95, whoosh(0.5), 0.08); add(f + 2.5, tock(560), CL); add(f + 3.08, tock(620, 0.1), CL + 0.04)
g = O["GROW"]; add(g, whoosh(0.5), 0.08); add(g + 0.9, whoosh(1.2, 1200), 0.06); add(g + 2.1, tock(820, 0.07), 0.12)
p = O["PROMO"]; add(p, whoosh(0.5), 0.08)
for t in (2.95, 4.15, 5.1): add(p + t, tock(760, 0.07), 0.12)
add(O["CTA"], whoosh(0.45), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

inp = []
for pth in INPUTS: inp += ["-i", pth]
ISFX = len(INPUTS); inp += ["-i", f"{TMP}/sfx.wav"]
for pth, *_ in sub_items: inp += ["-i", pth]
fc = []
for k, (i, flt) in enumerate(segs): fc.append(f"[{i}:v]{flt}[g{k}]")
fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[base]")
last = "base"
for j, (pth, a, b, y) in enumerate(sub_items):
    fc.append(f"[{last}][{ISFX + 1 + j}:v]overlay=0:{y - 40}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last = f"t{j}"
fc.append(f"[{last}]format=yuv420p[v]")
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc.append(f"[0:a]{AF},loudnorm=I=-16:TP=-2[va]")
fc.append(f"[6:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,{AF},loudnorm=I=-28:TP=-8,afade=in:d=0.3,afade=out:st={DUR-1.2}:d=1.2[mu]")
fc.append(f"[{ISFX}:a]{AF}[fx];[va][mu][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
res = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR:.3f}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(res, f"{DUR:.2f}")
