"""Рилс №35 «Не придумывай с нуля» (16.12.2026). Собран без пользователя (по его просьбе, без «ок»).
Аватар только в хуке 0–3,3 с (плашки «✖ Придумывать с нуля» / «✔ Вот так»). Вырезано «Безлимит,» 40,26–41,28.
Светлые сцены cards35 (3 шага, канал Ink Explainer 19 643 861, формула), «СКОЛЬКО ПЛАТИТ ЮТУБ», ChatGPT и Forge Vision
со сценарием «Как жили древние люди» (стиль «Человечки-история»), ГОТОВЫЙ РОЛИК — ЗАГЛУШКА (ждём от пользователя),
доход Studio (кусок cards33), «Сохрани», промокоды, «СТА ПОД РИЛСЫ». Без музыки.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel35.py   (READY=путь к готовому ролику — заменит заглушку)
"""
import json, os, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter



ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-16/рилс35"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r35build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс35_v1_заглушка")
READY = os.environ.get("READY", ""); READY_SS = float(os.environ.get("READY_SS", "0"))
AV = f"{S}/рилс35/35_аватар.mp4"; ADUR = 59.304
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SR = 48000
C1, C2 = 40.26, 41.28                     # вырез «Безлимит,»
def out(a): return a if a < C1 else a - (C2 - C1)
DUR = out(ADUR)
FACE = (540, 740)
def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"
N = "fps=30,format=yuv420p,setsar=1"
O = dict(C1=3.30, YT=9.90, PAY=18.10, FRM=20.35, GPT=22.95, FV=28.52, RDY=38.40, INC=42.58, SAVE=46.20, PROMO=49.16, CTA=55.74)

# заглушка готового ролика
ph = Image.new("RGB", (1080, 1920), (239, 235, 226)); d = ImageDraw.Draw(ph)
d.rounded_rectangle((140, 560, 940, 1220), 40, fill=(255, 253, 249), outline=(214, 178, 84), width=4)
f1 = ImageFont.truetype(MX, 58); f2 = ImageFont.truetype(MS, 36)
for i, (t, f, c) in enumerate([("ГОТОВЫЙ РОЛИК", f1, (36, 34, 31)), ("Forge Vision", f2, (150, 112, 44)), ("стиль «Человечки-история»", f2, (111, 105, 95)), ("будет здесь", f2, (111, 105, 95))]):
    d.text((540 - f.getlength(t) / 2, 700 + i * 110), t, font=f, fill=c)
ph.save(f"{TMP}/placeholder.png")
INPUTS = [AV, f"{HF}/cards35.mp4", f"{S}/общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4", f"{HF}/gpt35.mp4", f"{HF}/fv35.mp4",
          READY if READY else f"{TMP}/placeholder.png", f"{HF}/cards33.mp4", f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4"]
def cs(a, b): return f"trim={a}:{b},setpts=PTS-STARTPTS,{N}"
rdur = O["INC"] - O["RDY"]
segs = [
    (0, f"trim=0:2.30,setpts=PTS-STARTPTS,{N}"),
    (0, f"trim=2.30:{O['C1']},setpts=PTS-STARTPTS,{zoomcrop(1.15)},{N}"),
    (1, cs(0, 6.6)), (1, cs(6.6, 14.8)),
    (2, f"setpts=(PTS-STARTPTS)/0.94,scale=1080:1920:flags=lanczos,trim=0:{O['FRM']-O['PAY']:.3f},setpts=PTS-STARTPTS,{N}"),
    (1, cs(14.8, 14.8 + O['GPT'] - O['FRM'])),
    (3, cs(0, O['FV'] - O['GPT'])), (4, cs(0, O['RDY'] - O['FV'])),
    (5, (f"trim={READY_SS}:{READY_SS + rdur:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,{N}") if READY else f"loop=-1:1:0,trim=0:{rdur:.3f},setpts=PTS-STARTPTS,{N}"),
    (6, cs(0.88, 0.88 + O['SAVE'] - O['INC'])),
    (1, cs(17.4, 17.4 + O['PROMO'] - O['SAVE'])), (1, cs(20.4, 27.06)),
    (7, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR - O['CTA']:.3f},setpts=PTS-STARTPTS,{N}"),
]
AVON = [(0, O["C1"])]; NOSUB = (O["RDY"], O["INC"]) if READY else (99, 99)

dj = json.load(open(f"{ROOT}/монтаж_слова/35_аватар.words.json", encoding="utf-8"))
W = [dict(w, s=out(w["start"]), e=out(w["end"])) for w in dj["words"] if not (C1 <= w["start"] < C2)]
chunks, cur = [], []
for w in W:
    cur.append(w)
    if w["word"][-1] in ".,!?»" or len(cur) == 3: chunks.append(cur); cur = []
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
    b = min(b - 0.034, c[-1]["e"] + 0.6)
    if NOSUB[0] - 0.05 <= a < NOSUB[1] - 0.05: continue
    if a < NOSUB[0] < b: b = NOSUB[0]
    txt = " ".join(x["word"] for x in c).replace("ForgeVision", "Forge Vision").replace("«", "").replace("»", "").strip(" ,.?")
    on = any(x <= a < y for x, y in AVON)
    sub_items.append((sub_png(i, txt), a, b, 1290 if on else 1560))

def pill(txt, path):
    f = ImageFont.truetype(MX, 44); w = int(f.getlength(txt)) + 170
    im = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 30, w + 20, 130), 50, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 20, 120), 50, fill=(255, 253, 249, 255))
    dr.ellipse((44, 40, 104, 100), fill=(47, 158, 98)); dr.line((60, 71, 71, 82, 90, 58), fill=(255, 255, 255), width=7, joint="curve")
    dr.text((124, 42), txt, font=f, fill=(36, 34, 31)); im.save(path); return im.size[0]

def hookpill(txt, col, path, kind):
    f = ImageFont.truetype(MX, 58); w = int(f.getlength(txt)) + 90
    im = Image.new("RGBA", (w + 80, 170), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 34, w + 20, 150), 58, fill=(0, 0, 0, 120)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(14)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 60, 136), 58, fill=col)
    if kind == "x": dr.line((62, 56, 98, 100), fill="white", width=9); dr.line((98, 56, 62, 100), fill="white", width=9)
    else: dr.line((58, 80, 74, 96, 104, 60), fill="white", width=9, joint="curve")
    dr.text((122, 44), txt, font=f, fill=(255, 255, 255)); im.save(path); return im.size[0]
HW1 = hookpill("Придумывать с нуля", (214, 64, 42, 255), f"{TMP}/h1.png", "x"); HW2 = hookpill("Делай вот так", (47, 158, 98, 255), f"{TMP}/h2.png", "v")
PW1 = pill("Озвучка — сама", f"{TMP}/p1.png"); PW2 = pill("Субтитры — сами", f"{TMP}/p2.png")
P1, P2 = out(41.40), out(42.00)

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(35)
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
add(0.05, tock(380, 0.12), 0.14); add(2.48, tock(760, 0.08), 0.12)
o = O["C1"]; add(o, whoosh(0.5), 0.09)
for t in (0.14, 2.3, 3.95): add(o + t, tock(620, 0.08), 0.12)
o = O["YT"]; add(o, whoosh(0.5), 0.09); add(o + 1.4, tock(480), CL); add(o + 2.0, whoosh(0.5), 0.08); add(o + 3.7, whoosh(1.4, 1600), 0.05); add(o + 5.34, whoosh(0.3, 1500), 0.07); add(o + 6.3, tock(760, 0.07), 0.12)
add(O["PAY"], whoosh(0.45), 0.08); o = O["FRM"]; add(o, whoosh(0.4), 0.08)
for t in (0.15, 0.6, 1.37): add(o + t, tock(700, 0.07), 0.10)
g = O["GPT"]; add(g + 0.32, tock(480), CL)
tt = typeTimes("Сценарий для Shorts: выживание среди динозавров")
for x in tt: key(g + 0.42 + x - 0.012, 0.5)
TS = 0.42 + tt[-1] + 0.12; add(g + TS, tock(620, 0.1), CL); add(g + TS + 0.08, whoosh(0.45), 0.08)
add(g + 4.43, tock(700, 0.06), 0.10); add(g + 4.81, tock(880, 0.08), 0.10)
f = O["FV"]; add(f + 0.22, tock(480), CL); key(f + 0.3); key(f + 0.36); add(f + 1.6, whoosh(0.55), 0.08)
add(f + 2.7, tock(520), CL); add(f + 3.06, tock(520), CL); add(f + 3.15, whoosh(0.7), 0.08); add(f + 3.8, tock(560), CL); add(f + 4.42, tock(620, 0.1), CL + 0.04)
add(O["RDY"], whoosh(0.5), 0.08); add(P1, tock(760, 0.07), 0.12); add(P2, tock(760, 0.07), 0.12)
o = O["INC"]; add(o, whoosh(0.4), 0.07); add(o + 1.7, whoosh(1.4, 1600), 0.05)
o = O["SAVE"]; add(o, whoosh(0.4), 0.08); add(o + 0.43, tock(480), CL); add(o + 0.65, tock(880, 0.07), 0.10)
o = O["PROMO"]; add(o, whoosh(0.5), 0.08)
for t in (2.95, 4.2, 5.15): add(o + t, tock(760, 0.07), 0.12)
add(O["CTA"], whoosh(0.45), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

inp = []
for k, pth in enumerate(INPUTS):
    inp += (["-loop", "1", "-t", f"{rdur:.3f}", "-i", pth] if (k == 5 and not READY) else ["-i", pth])
IP = len(INPUTS)
for pth in ("h1", "h2", "p1", "p2"): inp += ["-loop", "1", "-t", f"{DUR:.3f}", "-i", f"{TMP}/{pth}.png"]
ISFX = IP + 4; inp += ["-i", f"{TMP}/sfx.wav"]
for pth, *_ in sub_items: inp += ["-i", pth]
fc = []
for k, (i, flt) in enumerate(segs): fc.append(f"[{i}:v]{flt.replace('loop=-1:1:0,', '')}[g{k}]")
fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[base]")
def ov(src, idx, w, x, y, t0, t1, lab):
    fc.append(f"[{idx}:v]format=rgba,fade=in:st={t0}:d=0.2:alpha=1[{lab}i];[{src}][{lab}i]overlay={x}:'{y}+30*max(0,1-(t-{t0})/0.3)':enable='between(t,{t0},{t1})'[{lab}]")
ov("base", IP, HW1, f"(W-{HW1})/2", 300, 0.1, 2.3, "o1")
ov("o1", IP + 1, HW2, f"(W-{HW2})/2", 300, 2.48, O["C1"], "o2")
ov("o2", IP + 2, PW1, f"(W-{PW1})/2", 260, P1, O["INC"], "o3")
ov("o3", IP + 3, PW2, f"(W-{PW2})/2", 400, P2, O["INC"], "o4")
last = "o4"
for j, (pth, a, b, y) in enumerate(sub_items):
    fc.append(f"[{last}][{ISFX + 1 + j}:v]overlay=0:{y - 40}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last = f"t{j}"
fc.append(f"[{last}]format=yuv420p[v]")
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc.append(f"[0:a]atrim=0:{C1},asetpts=PTS-STARTPTS,{AF},afade=out:st={C1-0.03}:d=0.03[a1]")
fc.append(f"[0:a]atrim={C2}:{ADUR},asetpts=PTS-STARTPTS,{AF},afade=in:d=0.03[a2]")
fc.append(f"[a1][a2]concat=n=2:v=0:a=1[ac];[{ISFX}:a]{AF}[fx];[ac][fx]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
res = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR:.3f}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(res, f"{DUR:.2f}")
