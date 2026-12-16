"""Рилс №34 «Первые 48 часов» (16.12.2026). Монтаж как у @matx.ytg: аватар только в хуке (0–7,75 с),
дальше панели (cards34): «Поделиться» (друзья/семья ✗), «не пересматриваю», 48 ч + CTR, рамка трёх ситуаций,
«половина дела», заставка FV (новый логотип), Forge Vision, готовый ролик Рим на «15 минут» (без звука), «Сохрани»,
промокоды, «СТА ПОД РИЛСЫ». Музыка: бит «к 34 рилс» без голоса (бока + низ), петля 40,2–67,1 с, тихо.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel34.py
"""
import json, os, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter


ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-16/рилс34"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r34build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс34_v1")
AV = f"{S}/рилс34/34_аватар.mp4"; DUR = 62.018
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
SR = 48000
FACE = (540, 740)
def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"
N = "fps=30,format=yuv420p,setsar=1"
INPUTS = [AV, f"{HF}/cards34.mp4", f"{HF}/intro34.mp4", f"{HF}/fv34.mp4", f"{S}/рилс34/drive/видео_170523.mp4", f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4", f"{S}/рилс34/34_музыка_без_голоса.wav"]
O = dict(C=7.75, INTRO=44.20, FV=46.90, RDY=48.40, SAVE=50.50, CTA=59.60)
def cs(a, b): return f"trim={a}:{b},setpts=PTS-STARTPTS,{N}"
segs = [
    (0, f"trim=0:3.50,setpts=PTS-STARTPTS,{N}"),
    (0, f"trim=3.50:{O['C']},setpts=PTS-STARTPTS,{zoomcrop(1.15)},{N}"),
    (1, cs(0, 36.45)), (2, cs(0, 2.7)), (3, cs(0, 1.5)),
    (4, f"trim=46.0:{46.0 + O['SAVE'] - O['RDY']:.3f},setpts=PTS-STARTPTS,{N}"),
    (1, cs(36.45, 45.55)),
    (5, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR - O['CTA']:.3f},setpts=PTS-STARTPTS,{N}"),
]
NOSUB = (O["RDY"], O["SAVE"])

# --- субтитры как у конкурента: 1–2 слова, белым на чёрной плашке
d = json.load(open(f"{ROOT}/монтаж_слова/34_аватар.words.json", encoding="utf-8")); W = [w for w in d["words"] if w["start"] < 61.8]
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
rng = np.random.default_rng(34)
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
def at(t): return c + t
for t in (0, 6.7, 9.15, 14.9, 29.6): add(at(t), whoosh(0.45), 0.08)
add(at(1.82), tock(380, 0.12), 0.16); add(at(2.44), tock(380, 0.12), 0.16)
for t in (7.15, 7.5, 7.8): add(at(t), tock(900, 0.05), 0.08)
add(at(7.95), tock(380, 0.12), 0.16)
add(at(9.25), whoosh(0.6, 1400), 0.06); add(at(10.35), whoosh(0.4), 0.07)
for t in (15.75, 18.8, 25.2): add(at(t), whoosh(0.3, 1500), 0.07)
for t in (17.18, 23.0, 26.44, 26.9): add(at(t), tock(760, 0.07), 0.12)
add(at(30.6), tock(760, 0.07), 0.12); add(at(33.9), tock(620, 0.08), 0.12); add(at(34.98), whoosh(0.2, 1500), 0.08); add(at(35.1), tock(380, 0.12), 0.14)
i0 = O["INTRO"]; add(i0, whoosh(0.9, 600), 0.14); add(i0 + 0.05, tock(110, 0.5), 0.18); add(i0 + 0.8, tock(1760, 0.25), 0.05)
f = O["FV"]; add(f + 0.08, tock(480), CL); key(f + 0.12); key(f + 0.18); add(f + 0.82, tock(620, 0.1), CL + 0.04)
sv = O["SAVE"]; add(sv, whoosh(0.4), 0.08); add(sv + 0.38, tock(480), CL); add(sv + 0.6, tock(880, 0.07), 0.10)
p = O["SAVE"] + 1.85; add(p, whoosh(0.5), 0.08)
for t in (3.25, 4.55, 5.6): add(p + t, tock(760, 0.07), 0.12)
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
