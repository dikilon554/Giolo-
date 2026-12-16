"""Рилс №32 «Видео попало к тебе не случайно» (16.12.2026).
Аватар на весь экран только 0–3, 7,5–9,4 и 54,8–56,2 с. Фраза «десятки миллионов» заменена вставкой HeyGen
«…сотни тысяч просмотров» (17,62→20,92 по аватару). Светлые карточки (лента, шаги, «Сохрани», канал Patrick History,
неделя, график, промокоды), «СКОЛЬКО ПЛАТИТ ЮТУБ», ChatGPT (сценарий Помпей), НОВАЯ заставка Forge Vision + «машина»,
Forge Vision, готовый ролик Помпеи (извержение 11–14 с, без звука, аватар говорит), «СТА ПОД РИЛСЫ». Без музыки.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel32.py
"""
import json, os, subprocess, wave, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter


ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-16/рилс32"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r32build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс32_v1")
AV = f"{S}/рилс32/32_аватар.mp4"; ADUR = 62.70; INS = f"{S}/рилс32/32_вставка_сотни_тысяч.mp4"
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SR = 48000
C1, C2, ILEN = 17.62, 20.92, 4.40            # вырез «десятки миллионов» и длина вставки
def out(a): return a if a < C1 else a - C2 + C1 + ILEN
DUR = out(ADUR)
FACE = (540, 740)
def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"
N = "fps=30,format=yuv420p,setsar=1"
INPUTS = [AV, f"{HF}/cards32.mp4", f"{S}/общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4", f"{HF}/gpt32.mp4", f"{HF}/intro32.mp4", f"{HF}/fv32.mp4",
          f"{S}/рилс29/готовый_ролик.mp4", f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4", INS]
O = dict(L1=3.00, AV2=7.50, L2=9.40, L3=14.15, L4=15.75, PAY=22.12, GPT=24.42, INTRO=30.44, FV=39.78, RDY=45.10, L5=48.12, L6=49.92, AV3=54.82, L7=56.20, CTA=61.48)
def cs(a, b): return f"trim={a}:{b},setpts=PTS-STARTPTS,{N}"
segs = [
    (0, f"trim=0:1.55,setpts=PTS-STARTPTS,{N}"),
    (0, f"trim=1.55:3.00,setpts=PTS-STARTPTS,{zoomcrop(1.15)},{N}"),
    (1, cs(0, 4.5)),
    (0, f"trim=7.50:9.40,setpts=PTS-STARTPTS,{zoomcrop(1.12)},{N}"),
    (1, cs(4.5, 9.25)), (1, cs(9.25, 10.85)), (1, cs(10.85, 17.22)),
    (2, f"setpts=(PTS-STARTPTS)/0.94,scale=1080:1920:flags=lanczos,trim=0:{O['GPT']-O['PAY']:.3f},setpts=PTS-STARTPTS,{N}"),
    (3, cs(0, 6.02)), (4, cs(0, 9.34)), (5, cs(0, 5.32)),
    (6, f"trim=11.0:{11.0 + O['L5'] - O['RDY']:.3f},setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,{N}"),
    (1, cs(17.22, 19.02)), (1, cs(19.02, 23.92)),
    (0, f"trim=53.72:55.10,setpts=PTS-STARTPTS,{zoomcrop(1.12)},{N}"),
    (1, cs(23.92, 29.20)),
    (7, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR - O['CTA']:.3f},setpts=PTS-STARTPTS,{N}"),
]
AVON = [(0, 3.0), (7.5, 9.4), (54.82, 56.2)]; NOSUB = (O["RDY"], O["L5"])

# --- субтитры: слова аватара + вставки, во времени выхода
def words(p):
    d = json.load(open(p, encoding="utf-8")); return d if isinstance(d, list) else d["words"]
W = [dict(w, s=out(w["start"]), e=out(w["end"])) for w in words(f"{ROOT}/монтаж_слова/32_аватар.words.json") if not (C1 <= w["start"] < C2)]
W += [dict(w, s=w["start"] + C1, e=w["end"] + C1) for w in words(f"{ROOT}/монтаж_слова/32_вставка_сотни_тысяч.words.json")]
W.sort(key=lambda w: w["s"])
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
    txt = " ".join(x["word"] for x in c).replace("«", "").replace("»", "").strip(" ,.?")
    on = any(x <= a < y for x, y in AVON)
    sub_items.append((sub_png(i, txt), a, b, 1290 if on else 1560))

# --- плашки над готовым роликом
def pill(txt, path):
    f = ImageFont.truetype(MX, 44); w = int(f.getlength(txt)) + 170
    im = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 30, w + 20, 130), 50, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 20, 120), 50, fill=(255, 253, 249, 255))
    dr.ellipse((44, 40, 104, 100), fill=(47, 158, 98)); dr.line((60, 71, 71, 82, 90, 58), fill=(255, 255, 255), width=7, joint="curve")
    dr.text((124, 42), txt, font=f, fill=(36, 34, 31)); im.save(path); return im.size[0]
PW1 = pill("Субтитры — сам", f"{TMP}/p1.png"); PW2 = pill("Без водяного знака", f"{TMP}/p2.png")
P1, P2 = out(44.64), out(46.02)

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(32)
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
# светлые сцены
o = O["L1"]; add(o, whoosh(0.5), 0.09); add(o + 0.3, whoosh(2.4, 1400), 0.05); add(o + 2.95, tock(620, 0.1), 0.14); add(o + 3.4, tock(820, 0.07), 0.10)
o = O["L2"]; add(o, whoosh(0.5), 0.09)
for t in (0.5, 1.95, 3.85): add(o + t, tock(560, 0.09), 0.12)
o = O["L3"]; add(o + 0.38, tock(480), CL); add(o + 0.6, tock(880, 0.07), 0.10)
o = O["L4"]; add(o, whoosh(0.5), 0.09)
for t in (0.3, 1.9, 2.2, 2.5): add(o + t, tock(600, 0.08), 0.10)
for k in range(10): add(o + 4.0 + k * 0.11, tock(1200, 0.03), 0.035)
add(O["PAY"], whoosh(0.45), 0.08)
g = O["GPT"]; add(g + 0.32, tock(480), CL)
tt = typeTimes("Напиши сценарий на минуту про гибель Помпей")
for x in tt: key(g + 0.42 + x - 0.012, 0.5)
TS = 0.42 + tt[-1] + 0.12; add(g + TS, tock(620, 0.1), CL); add(g + TS + 0.08, whoosh(0.45), 0.08)
add(g + 4.34, tock(700, 0.06), 0.10); add(g + 4.72, tock(880, 0.08), 0.10)
# заставка
i0 = O["INTRO"]; add(i0, whoosh(1.1, 600), 0.16); add(i0 + 0.15, tock(110, 0.5), 0.20); add(i0 + 0.95, tock(1760, 0.25), 0.05); add(i0 + 1.0, tock(2640, 0.3), 0.03)
add(i0 + 1.96, whoosh(0.7), 0.09); add(i0 + 2.25, tock(220, 0.4), 0.10); add(i0 + 4.2, whoosh(0.6), 0.08); add(i0 + 5.35, tock(140, 0.4), 0.16)
add(i0 + 5.84, whoosh(0.8, 700), 0.10)
for t in (7.18, 7.96, 8.68): add(i0 + t, tock(760, 0.07), 0.12)
f = O["FV"]; add(f + 0.13, tock(480), CL); key(f + 0.22); key(f + 0.29); add(f + 0.7, whoosh(0.5), 0.08)
add(f + 1.4, tock(520), CL); add(f + 1.9, tock(520), CL); add(f + 1.95, whoosh(0.5), 0.08); add(f + 2.5, tock(560), CL); add(f + 3.08, tock(620, 0.1), CL + 0.04)
add(P1, tock(760, 0.07), 0.12); add(P2, tock(760, 0.07), 0.12)
o = O["L5"]; add(o, whoosh(0.4), 0.08)
for k in range(14): add(o + 0.3 + k * 0.07, tock(900 + 40 * (k % 4), 0.04), 0.05)
o = O["L6"]; add(o, whoosh(0.5), 0.08); add(o + 3.1, whoosh(1.4, 1200), 0.07); add(o + 4.45, tock(820, 0.07), 0.12)
o = O["L7"]; add(o, whoosh(0.5), 0.09)
for t in (1.8, 2.71, 3.65): add(o + t, tock(760, 0.07), 0.12)
add(O["CTA"], whoosh(0.45), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

# --- граф ffmpeg
inp = []
for p in INPUTS: inp += ["-i", p]
IP = len(INPUTS); inp += ["-loop", "1", "-t", f"{DUR:.3f}", "-i", f"{TMP}/p1.png", "-loop", "1", "-t", f"{DUR:.3f}", "-i", f"{TMP}/p2.png"]
ISFX = IP + 2; inp += ["-i", f"{TMP}/sfx.wav"]
for p, *_ in sub_items: inp += ["-i", p]
fc = []
for k, (i, flt) in enumerate(segs): fc.append(f"[{i}:v]{flt}[g{k}]")
fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[base]")
fc.append(f"[{IP}:v]format=rgba,fade=in:st={P1}:d=0.25:alpha=1[q1];[{IP+1}:v]format=rgba,fade=in:st={P2}:d=0.25:alpha=1[q2]")
fc.append(f"[base][q1]overlay=(W-{PW1})/2:'260+30*max(0,1-(t-{P1})/0.35)':enable='between(t,{P1},{O['L5']})'[b1]")
fc.append(f"[b1][q2]overlay=(W-{PW2})/2:'400+30*max(0,1-(t-{P2})/0.35)':enable='between(t,{P2},{O['L5']})'[b2]")
last = "b2"
for j, (p, a, b, y) in enumerate(sub_items):
    fc.append(f"[{last}][{ISFX + 1 + j}:v]overlay=0:{y - 40}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last = f"t{j}"
fc.append(f"[{last}]format=yuv420p[v]")
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc.append(f"[0:a]atrim=0:{C1},asetpts=PTS-STARTPTS,{AF},afade=out:st={C1-0.03}:d=0.03[a1]")
fc.append(f"[8:a]atrim=0:{ILEN},asetpts=PTS-STARTPTS,{AF},afade=in:d=0.03,afade=out:st={ILEN-0.05}:d=0.05[a2]")
fc.append(f"[0:a]atrim={C2}:{ADUR},asetpts=PTS-STARTPTS,{AF},afade=in:d=0.03[a3]")
fc.append(f"[a1][a2][a3]concat=n=3:v=0:a=1[ac];[{ISFX}:a]{AF}[fx];[ac][fx]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
res = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR:.3f}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(res, f"{DUR:.2f}")
