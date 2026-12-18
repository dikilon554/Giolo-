"""Рилс №38 «Нет свободного времени» (18.12.2026). Собран по расписанию (20:25 МСК), без «ок», по поручению пользователя.
Аватар (HeyGen) — хук 0–22,1 с и CTA 59,6–63 с; голос аватара идёт поверх всего ролика.
Вставки: канал ThinkMan (60 тыс. со скрина), плашка «СКОЛЬКО ПЛАТИТ ЮТУБ» (Drive, без звука), ChatGPT с запросом сценария
(текст = готовый ролик про древних людей), Forge Vision (стиль «Человечки-история», 9:16), таймер 15:00,
готовый ролик (16:9, вписан с размытым фоном, без звука, лучший момент), загрузка в YouTube, «Хоть по два в день»,
промокоды, «СТА ПОД РИЛСЫ». Без музыки.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel38.py
"""
import json, os, subprocess, wave, glob, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-18/рилс38"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r38build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс38_v1")
READY_SS = float(os.environ.get("READY_SS", "6.0"))
AV = f"{S}/рилс38/38_аватар.mp4"; DUR = 69.36
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"
SR = 48000
READY = f"{S}/рилс38/drive/готовый_ролик.mp4"; CLIP = f"{S}/общие/СКОЛЬКО_ПЛАТИТ_ЮТУБ.mp4"; STA = f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4"
N = "fps=30,format=yuv420p,setsar=1"
# границы кусков (время видео, с)
C_END = 22.1; CH = (22.1, 26.6); CL = (26.6, 28.8); GP = (28.8, 40.8); FV = (40.8, 47.6); TM = (47.6, 50.0)
RD = (50.0, 53.0); UP = (53.0, 56.0); DY = (56.0, 59.6); AV2 = (59.6, 63.0); PR = (63.0, 66.9); CTA = 66.9
NOSUB = RD
AVON = [(0, C_END), (AV2[0], AV2[1])]

def cs(i, a, b): return (i, f"trim={a:.3f}:{b:.3f},setpts=PTS-STARTPTS,{N}")
def fit(src_start, src_end, bg="blur"):
    """16:9 → 9:16: кадр по центру по ширине, размытый фон по бокам."""
    return (f"trim={src_start:.3f}:{src_end:.3f},setpts=PTS-STARTPTS,split[rb{{k}}][rf{{k}}];"
            f"[rb{{k}}]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:6,eq=brightness=-0.06[rbb{{k}}];"
            f"[rf{{k}}]scale=1080:-2:flags=lanczos[rff{{k}}];[rbb{{k}}][rff{{k}}]overlay=0:(H-h)/2,{N}")
segs = [
    cs(0, 0, C_END),
    cs(1, 0, CH[1] - CH[0]),
    (4, fit(0, CL[1] - CL[0], "blur")),
    cs(2, 0, GP[1] - GP[0]),
    (7, f"trim=0:2.0,setpts=PTS-STARTPTS,{N}"),
    cs(3, 2.0, FV[1] - FV[0]),
    cs(1, 25.5, 25.5 + (TM[1] - TM[0])),
    (5, f"trim={READY_SS:.3f}:{READY_SS + (RD[1] - RD[0]):.3f},setpts=PTS-STARTPTS,split[rb9][rf9];[rb9]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=24:6,eq=brightness=-0.06[rbb9];[rf9]scale=1080:-2:flags=lanczos[rff9];[rbb9][rff9]overlay=0:(H-h)/2,{N}"),
    cs(1, 30.9, 30.9 + (UP[1] - UP[0])),
    cs(1, 33.9, 33.9 + (DY[1] - DY[0])),
    cs(0, AV2[0], AV2[1]),
    cs(1, 40.9, 40.9 + (PR[1] - PR[0])),
    (6, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR - CTA:.3f},setpts=PTS-STARTPTS,{N}"),
]
# сегменты с лучшим кадром пересчитываем по сумме: проверка в конце
seg_len = [C_END, CH[1]-CH[0], CL[1]-CL[0], GP[1]-GP[0], FV[1]-FV[0], TM[1]-TM[0], RD[1]-RD[0], UP[1]-UP[0], DY[1]-DY[0], AV2[1]-AV2[0], PR[1]-PR[0], DUR-CTA]
assert abs(sum(seg_len) - DUR) < 0.05, sum(seg_len)
INPUTS = [AV, f"{HF}/cards38.mp4", f"{HF}/gpt38.mp4", f"{HF}/fv38.mp4", CLIP, READY, STA, f"{HF}/intro37.mp4"]
# входы: 0 аватар, 1 cards38, 2 gpt38, 3 fv38, 4 готовый ролик, 5 СТА(?), 6 плашка СКОЛЬКО
# (порядок в segs: 4 — плашка? исправляем ниже)

# --- субтитры: по одному слову, ключевые зелёным
W = json.load(open(f"{ROOT}/монтаж_слова/38_аватар.words.json", encoding="utf-8"))["words"]
KEY = {"10", "тысяч", "свободного", "продаю", "Сохрани", "YouTube", "миллион", "миллионов", "GPT", "Forge", "15", "минут", "два", "лимитов",
       "токенов", "промокоды", "шапке", "ютуб", "просмотров", "сохрани", "ролик", "ролики"}
def sub_png(i, txt, key):
    size = 92; f = ImageFont.truetype(FM, size)
    while f.getlength(txt) > 960 and size > 50: size -= 4; f = ImageFont.truetype(FM, size)
    im = Image.new("RGBA", (1080, 180), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    dr.text((540 - f.getlength(txt) / 2, 30), txt, font=f, fill=(57, 230, 115, 255) if key else (255, 255, 255, 255), stroke_width=8, stroke_fill=(0, 0, 0, 255))
    p = f"{TMP}/sub{i:03d}.png"; im.save(p); return p
sub_items = []
for i, w in enumerate(W):
    a = w["start"]; b = W[i + 1]["start"] if i + 1 < len(W) else DUR
    b = min(b - 0.02, w["end"] + 0.35)
    if NOSUB[0] - 0.05 <= a < NOSUB[1] - 0.05: continue
    if a < NOSUB[0] < b: b = NOSUB[0]
    txt = w["word"].strip().strip(",.?!").upper(); k = re.sub(r"[^\wё]", "", w["word"].lower()) in {x.lower() for x in KEY}
    on = any(x <= a < y for x, y in AVON)
    sub_items.append((sub_png(i, txt, k), a, b, 1240 if on else 1560))

def pill(txt, path):
    f = ImageFont.truetype(MX, 44); w = int(f.getlength(txt)) + 170
    im = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 30, w + 20, 130), 50, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 20, 120), 50, fill=(255, 253, 249, 255))
    dr.ellipse((44, 40, 104, 100), fill=(47, 158, 98)); dr.line((60, 71, 71, 82, 90, 58), fill=(255, 255, 255), width=7, joint="curve")
    dr.text((124, 42), txt, font=f, fill=(36, 34, 31)); im.save(path); return im.size[0]
PILLS = [("Сохрани видео", 16.2, 21.2, 300)]
PW = [pill(t, f"{TMP}/p{i}.png") for i, (t, *_) in enumerate(PILLS)]

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(38)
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
CLK = 0.22
def typeTimes(m):
    t, acc = [], 0
    for i, c in enumerate(m): acc += 0.024 + ((i * 53) % 7) * 0.005 + (0.035 if c == " " else 0); t.append(acc)
    return t
add(CH[0], whoosh(0.5), 0.09); add(CH[0] + 3.1, tock(520), CLK)
# ChatGPT: запрос 1 (печать 30,0), ответ 5 идей (32,0), запрос 2 (печать 35,6), сценарий (37,7), «Копируешь» 38,2
add(GP[0], whoosh(0.4), 0.07); add(GP[0] + 0.32, tock(480), CLK)
for x in typeTimes("Придумай 5 идей роликов в стиле этого канала"): key(GP[0] + 1.2 + x - 0.012, 0.5)
add(GP[0] + 3.2, whoosh(0.4), 0.06)
tt2 = typeTimes("Сценарий по второй идее: чем древние люди занимались целыми днями")
for x in tt2: key(GP[0] + 5.6 + x - 0.012, 0.5)
add(GP[0] + 8.1, tock(620, 0.1), CLK); add(GP[0] + 8.9, whoosh(0.45), 0.08); add(GP[0] + 9.4, tock(700, 0.06), 0.10)
# Forge Vision: открытие (40,8), вставка (44,3), 9:16 (45,4), стиль (46,3), «Создать» (47,0)
add(FV[0], whoosh(0.4), 0.07); add(FV[0] + 0.5, tock(480), CLK)
add(FV[0] + 3.5, tock(560, 0.08), 0.10); key(FV[0] + 3.5); key(FV[0] + 3.58); add(FV[0] + 4.4, tock(520), CLK)
add(FV[0] + 4.8, tock(520), CLK); add(FV[0] + 4.9, whoosh(0.4), 0.07); add(FV[0] + 5.5, tock(560), CLK); add(FV[0] + 6.1, tock(620, 0.1), CLK + 0.04)
# таймер 00:00 → 15:00 (47,6–50,0)
add(TM[0], whoosh(0.5), 0.08)
for k in range(24): add(TM[0] + 0.15 + 1.35 * (k / 24) ** 0.6, tock(1500, 0.02), 0.03)
add(TM[0] + 1.5, tock(880, 0.12), 0.14); add(TM[0] + 1.65, tock(1320, 0.12), 0.08)
add(RD[0], whoosh(0.5), 0.08)
u = UP[0]; add(u, whoosh(0.4), 0.07); add(u + 0.52, tock(480), CLK); add(u + 1.02, tock(520), CLK); add(u + 1.14, tock(880, 0.08), 0.10)
add(DY[0], whoosh(0.5), 0.08); add(DY[0] + 0.9, tock(760, 0.07), 0.12); add(DY[0] + 1.6, tock(760, 0.07), 0.12)
add(PR[0], whoosh(0.5), 0.08)
for t in (1.55, 2.25, 3.2): add(PR[0] + t, tock(760, 0.07), 0.12)
add(CTA, whoosh(0.45), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

inp = []
for pth in INPUTS: inp += ["-i", pth]
IP = len(INPUTS)
for i in range(len(PILLS)): inp += ["-loop", "1", "-t", f"{DUR:.3f}", "-i", f"{TMP}/p{i}.png"]
ISFX = IP + len(PILLS); inp += ["-i", f"{TMP}/sfx.wav"]
for pth, *_ in sub_items: inp += ["-i", pth]
fc = []
for k, (i, flt) in enumerate(segs):
    flt = flt.replace("{k}", str(k))
    fc.append(f"[{i}:v]{flt}[g{k}]")
fc.append("".join(f"[g{k}]" for k in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[b0]")
last = "b0"
for i, ((t, a, b, yy), pw) in enumerate(zip(PILLS, PW)):
    fc.append(f"[{IP + i}:v]format=rgba,fade=in:st={a}:d=0.2:alpha=1[pi{i}];[{last}][pi{i}]overlay=(W-{pw})/2:'{yy}+30*max(0,1-(t-{a})/0.3)':enable='between(t,{a},{b})'[pp{i}]"); last = f"pp{i}"
for j, (pth, a, b, yy) in enumerate(sub_items):
    fc.append(f"[{last}][{ISFX + 1 + j}:v]overlay=0:{yy - 30}:enable='between(t,{a:.3f},{b:.3f})'[t{j}]"); last = f"t{j}"
fc.append(f"[{last}]format=yuv420p[v]")
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc.append(f"[0:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,{AF},apad=pad_dur=4,loudnorm=I=-16:TP=-2[va]")
fc.append(f"[{ISFX}:a]{AF}[fx];[va][fx]amix=inputs=2:duration=first:normalize=0,apad=pad_dur=4,loudnorm=I=-14:TP=-2.0:LRA=11[a]")
res = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR:.3f}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(res, f"{DUR:.2f}")
