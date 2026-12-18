"""Рилс №37 «Все говорят про ролики с нейросетями» (18.12.2026). Собран без «ок» по просьбе пользователя («приступай сразу, без спроса»).
Как у @kellanhenneberry: субтитры по одному слову, ключевые зелёным; аватар только в хуке и перед промокодами.
Вставки: «9 лет на YouTube / без лица / без камеры», скрин выплат Studio (28 дней, 5 247,89 $), канал Control Shift
(«Трагедия Галифакса» 940 тыс., самый свежий), ChatGPT и Forge Vision с моим сценарием про взрыв в Галифаксе
(`исходники/рилс37/сценарий_для_FV.txt`, стиль «Фотореализм»), заставка FV (картинка/анимация/озвучка/субтитры/монтаж),
таймер 15:00, ГОТОВЫЙ РОЛИК (пока заглушка) + «Без лимитов/токенов/водяного знака», загрузка в Studio, просмотры за 48 ч
(28 736 — со скрина), промокоды, «СТА ПОД РИЛСЫ». Без музыки.
Когда придёт готовый ролик: READY=<путь> READY_SS=<начало лучшего момента> OUT_NAME=рилс37_v2 python scripts/reel37.py
"""
import json, os, subprocess, wave, glob, re
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"; S = f"{ROOT}/исходники"; HF = f"{ROOT}/hf_ui_test/out"
OUT = f"{ROOT}/монтаж_2026-12-18/рилс37"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/r37build"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "рилс37_v1")
READY = os.environ.get("READY"); RSS = float(os.environ.get("READY_SS", "0"))
AV = f"{S}/рилс37/37_аватар.mp4"; DUR = 53.68
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"; MX = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"; MS = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"
SR = 48000; FACE = (540, 660)
def zoomcrop(z):
    w, h = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2
    x = int(min(max(FACE[0] - w / 2, 0), 1080 - w)); y = int(min(max(FACE[1] - 0.42 * h, 0), 1920 - h))
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos"
N = "fps=30,format=yuv420p,setsar=1"
O = dict(EXP=6.54, PAY=12.30, YT=14.20, GPT=19.90, INTRO=25.40, FV=31.35, WAIT=35.45, RDY=37.55, UPL=41.35, AV2=44.85, PROMO=46.40, CTA=51.20)

# --- заглушка готового ролика
PH = f"{TMP}/placeholder.png"
im = Image.new("RGB", (1080, 1920), (14, 14, 16)); d = ImageDraw.Draw(im)
d.rounded_rectangle((90, 560, 990, 1360), 48, outline=(214, 178, 84), width=5)
f1, f2 = ImageFont.truetype(MX, 64), ImageFont.truetype(MS, 40)
for y, t, f, c in [(700, "ГОТОВЫЙ РОЛИК", f1, (243, 217, 138)), (820, "Галифакс, 1917", f2, (230, 230, 225)), (880, "стиль «Фотореализм»", f2, (180, 180, 175)),
                   (1040, "пришли из Forge Vision —", f2, (180, 180, 175)), (1100, "вставлю лучший момент", f2, (180, 180, 175))]:
    d.text((540 - f.getlength(t) / 2, y), t, font=f, fill=c)
im.save(PH)

INPUTS = [AV, f"{HF}/cards37.mp4", f"{HF}/gpt37.mp4", f"{HF}/intro37.mp4", f"{HF}/fv37.mp4", READY or PH, f"{S}/общие/СТА_ПОД_РИЛСЫ.mp4"]
def cs(i, a, b): return (i, f"trim={a}:{b},setpts=PTS-STARTPTS,{N}")
RLEN = O["UPL"] - O["RDY"]
rseg = (5, f"trim={RSS}:{RSS + RLEN:.3f},setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{N}") if READY \
    else (5, f"loop=-1:1:0,trim=0:{RLEN:.3f},setpts=PTS-STARTPTS,{N}")
segs = [
    (0, f"trim=0:4.38,setpts=PTS-STARTPTS,{N}"),
    (0, f"trim=4.38:{O['EXP']},setpts=PTS-STARTPTS,{zoomcrop(1.18)},{N}"),
    cs(1, 0, 5.76), cs(1, 5.76, 7.66), cs(1, 7.66, 13.36),
    cs(2, 0, 5.5), cs(3, 0, 5.95), cs(4, 0, 4.1),
    cs(1, 13.36, 15.46), rseg, cs(1, 15.46, 18.96),
    (0, f"trim={O['AV2']}:{O['PROMO']},setpts=PTS-STARTPTS,{zoomcrop(1.12)},{N}"),
    cs(1, 18.96, 23.76),
    (6, f"setpts=(PTS-STARTPTS)/0.98,scale=-2:1920:flags=lanczos,crop=1080:1920,trim=0:{DUR - O['CTA']:.3f},setpts=PTS-STARTPTS,{N}"),
]
AVON = [(0, O["EXP"]), (O["AV2"], O["PROMO"])]
NOSUB = (O["RDY"], O["UPL"]) if READY else (0, 0)

# --- субтитры: по одному слову, ключевые зелёным
W = json.load(open(f"{ROOT}/монтаж_слова/37_аватар.words.json", encoding="utf-8"))["words"]
KEY = {"часа", "9", "лет", "лица", "камеры", "выплаты", "вирусного", "свежий", "gpt", "сценарий", "копируешь", "forge", "vision",
       "картинку", "анимацию", "озвучку", "субтитры", "монтаж", "одна", "15", "минут", "готов", "лимитов", "токенов", "водяного", "знака",
       "ютуб", "просмотры", "промокоды", "бесплатный", "доступ", "шапке", "профиля"}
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
    txt = w["word"].strip().strip(",.?!").upper(); k = re.sub(r"[^\wё]", "", w["word"].lower()) in KEY
    on = any(x <= a < y for x, y in AVON)
    sub_items.append((sub_png(i, txt, k), a, b, 1240 if on else 1560))

def pill(txt, path):
    f = ImageFont.truetype(MX, 44); w = int(f.getlength(txt)) + 170
    im = Image.new("RGBA", (w + 40, 150), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 30, w + 20, 130), 50, fill=(0, 0, 0, 110)); im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(12)))
    dr = ImageDraw.Draw(im); dr.rounded_rectangle((20, 20, w + 20, 120), 50, fill=(255, 253, 249, 255))
    dr.ellipse((44, 40, 104, 100), fill=(47, 158, 98)); dr.line((60, 71, 71, 82, 90, 58), fill=(255, 255, 255), width=7, joint="curve")
    dr.text((124, 42), txt, font=f, fill=(36, 34, 31)); im.save(path); return im.size[0]
PILLS = [("Около часа в день", 4.38, O["EXP"], 300), ("Без лимитов", 38.45, O["UPL"], 1120), ("Без токенов", 38.95, O["UPL"], 1250), ("Без водяного знака", 40.35, O["UPL"], 1380)]
PW = [pill(t, f"{TMP}/p{i}.png") for i, (t, *_) in enumerate(PILLS)]

# --- звуки
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
rng = np.random.default_rng(37)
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
add(4.38, tock(760, 0.07), 0.12)
e = O["EXP"]; add(e, whoosh(0.5), 0.09); add(e + 1.6, whoosh(0.4), 0.06); add(e + 4.3, tock(760, 0.07), 0.12); add(e + 5.2, tock(760, 0.07), 0.12)
p = O["PAY"]; add(p, whoosh(0.4), 0.08); add(p + 0.6, whoosh(0.8, 600), 0.07); add(p + 1.35, tock(880, 0.08), 0.10)
y = O["YT"]; add(y, whoosh(0.5), 0.09); add(y + 1.2, whoosh(0.4), 0.07); add(y + 4.6, tock(520), CL)
gg = O["GPT"]; add(gg, whoosh(0.4), 0.07); add(gg + 0.32, tock(480), CL)
tt = typeTimes("Сценарий для минутного ролика: взрыв в Галифаксе 1917 года")
for x in tt: key(gg + 0.42 + x - 0.012, 0.5)
TS = 0.42 + tt[-1] + 0.12; add(gg + TS, tock(620, 0.1), CL); add(gg + TS + 0.08, whoosh(0.45), 0.08); add(gg + 4.6, tock(700, 0.06), 0.10); add(gg + 4.98, tock(880, 0.08), 0.10)
i0 = O["INTRO"]; add(i0 + 0.2, whoosh(1.0, 600), 0.14); add(i0 + 0.3, tock(110, 0.5), 0.18); add(i0 + 1.1, tock(1760, 0.25), 0.05)
for t in (2.08, 2.76, 3.30, 3.84, 4.38): add(i0 + t + 0.2, tock(880, 0.07), 0.09)
f = O["FV"]; add(f, whoosh(0.4), 0.07); add(f + 0.5, tock(480), CL); key(f + 0.58); key(f + 0.64); add(f + 1.25, whoosh(0.5), 0.07)
add(f + 2.12, tock(520), CL); add(f + 2.4, tock(520), CL); add(f + 2.45, whoosh(0.4), 0.07); add(f + 2.85, tock(560), CL); add(f + 3.66, tock(620, 0.1), CL + 0.04)
w0 = O["WAIT"]; add(w0, whoosh(0.5), 0.08)
for k in range(24): add(w0 + 0.15 + 1.35 * (k / 24) ** 0.6, tock(1500, 0.02), 0.03)
add(w0 + 1.5, tock(880, 0.12), 0.14); add(w0 + 1.65, tock(1320, 0.12), 0.08)
add(O["RDY"], whoosh(0.5), 0.08)
for _, t, *_ in PILLS[1:]: add(t, tock(760, 0.07), 0.12)
u = O["UPL"]; add(u, whoosh(0.4), 0.07); add(u + 0.5, tock(480), CL); add(u + 1.02, tock(520), CL); add(u + 1.14, tock(880, 0.08), 0.10); add(u + 1.6, whoosh(0.4), 0.06)
add(O["AV2"], whoosh(0.5, 500), 0.08)
pr = O["PROMO"]; add(pr, whoosh(0.5), 0.08)
for t in (1.55, 2.25, 3.2): add(pr + t, tock(760, 0.07), 0.12)
add(O["CTA"], whoosh(0.45), 0.08)
w = wave.open(f"{TMP}/sfx.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()

inp = []
for k, pth in enumerate(INPUTS):
    inp += (["-loop", "1", "-framerate", "30", "-t", f"{RLEN + 0.5:.2f}", "-i", pth] if (k == 5 and not READY) else ["-i", pth])
IP = len(INPUTS)
for i in range(len(PILLS)): inp += ["-loop", "1", "-t", f"{DUR:.3f}", "-i", f"{TMP}/p{i}.png"]
ISFX = IP + len(PILLS); inp += ["-i", f"{TMP}/sfx.wav"]
for pth, *_ in sub_items: inp += ["-i", pth]
fc = []
for k, (i, flt) in enumerate(segs):
    if i == 5 and not READY: flt = flt.replace("loop=-1:1:0,", "")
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
fc.append(f"[{ISFX}:a]{AF}[fx];[va][fx]amix=inputs=2:duration=first:normalize=0,apad=pad_dur=4,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
res = f"{OUT}/{NAME}.mp4"
cmd = ["ffmpeg", "-y", *inp, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]", "-t", f"{DUR:.3f}",
       "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-movflags", "+faststart", res]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
print(res, f"{DUR:.2f}")
