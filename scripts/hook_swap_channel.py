"""Ролик «Casual Finance» (исходники/подарки_тг_1210b/body4.mp4, 720x1280, 43,2 с): замена хука БЕЗ лица.
Старый хук (аватар + экран канала, 0–6,12 с, «Вот как работает канал… ролики.») вырезан, дальше ролик без изменений.
Новый хук (6,12 с): скриншоты канала (мои, из драйва) медленно прокручиваются вниз; на слове «миллионы» экран
затемняется, и жёлтым выделяются просмотры каждого ролика; затем плавно возвращается яркость.
Музыка: The Kid LAROI — Nights Like This, −13 дБ под голосом (сайдчейн). Громкость хука подогнана к голосу ролика.
Один проход: кадры хука — JPEG в scratchpad, итог собирается ffmpeg за один проход (мало места на диске).
Запуск: /home/user/gigaam-venv/bin/python scripts/hook_swap_channel.py
"""
import json, os, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"
FPS, W, H = 25, 1080, 1920
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
FB = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"
SRC = f"{ROOT}/исходники/хук_1210b"
HOOK = f"{SRC}/newhook.mp4"
WORDS = f"{ROOT}/исходники/монтаж_слова/newhook.words.json"
BODY = f"{ROOT}/исходники/подарки_тг_1210b/body4.mp4"
MUSIC = f"{ROOT}/исходники/рилс23/nights_like_this.mp4"
OUT = f"{ROOT}/монтаж_2026-12-10/канал_без_лица"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/-home-user-Giolo-/ece07aa4-7f3e-5f22-8257-1bb51c76a736/scratchpad/chan"; os.makedirs(TMP, exist_ok=True)
CUT = 6.12                  # в ролике (4) здесь заканчивается старый хук («Они просят…» начинается на 6,12)
HL = CUT
NF = int(round(HL * FPS))
NAME = os.environ.get("OUT_NAME", "канал_без_лица_v1")
YEL = (255, 214, 10); WHITE = (255, 255, 255, 255)
S = 1080 / 2456                          # масштаб скриншота (2456 px) в ширину кадра
CAP_CY = 1640


def fnt(size, p=FM): return ImageFont.truetype(p, size)


def text_layer(lines, size, stroke, gap=1.25):
    f = fnt(size); lh = int(size * gap); h = lh * len(lines) + 40
    sh = Image.new("RGBA", (W, h), (0, 0, 0, 0)); top = Image.new("RGBA", (W, h), (0, 0, 0, 0))
    for i, ln in enumerate(lines):
        segs = ln if isinstance(ln, list) else [(ln, WHITE)]
        tw = sum(f.getlength(t) for t, _ in segs); x = (W - tw) / 2; y = 20 + i * lh
        for t, c in segs:
            ImageDraw.Draw(sh).text((x, y + 5), t, font=f, fill=(0, 0, 0, 255), stroke_width=stroke + 1, stroke_fill=(0, 0, 0, 255))
            ImageDraw.Draw(top).text((x, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(t)
    sh = sh.filter(ImageFilter.GaussianBlur(5)); a = np.array(sh); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(a), top)


def ease(x): x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


# --- слова нового хука (субтитры)
words = json.load(open(WORDS, encoding="utf-8")); words = words if isinstance(words, list) else words.get("words", words)
tok = [((x.get("word") or x.get("w")).strip(" ,.?!"), x.get("start", x.get("s"))) for x in words]
assert len(tok) == 13 and tok[12][0] == "миллионы", tok
groups = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11], [12]]
caps = []
for g in groups:
    caps.append([int(round(tok[g[0]][1] * FPS)), None, " ".join(tok[i][0] for i in g), g == [12]])
for a, b in zip(caps, caps[1:]): a[1] = b[0]
caps[-1][1] = NF
cache = {}
for _, _, t, k in caps:
    cache[(t, k)] = text_layer([[(t, (255, 214, 10, 255) if k else WHITE)]], 80, 8).crop((0, 0, W, 80 + 40 + 24))
T_MIL = tok[12][1]                                      # «миллионы» ~4,15 с

# --- скриншоты: лента канала = shot1 (ряд 1) + shot2 (с ряда 1 — начало ряда совпадает с нижней частью shot1)
sh1 = Image.open(f"{SRC}/shot1.jpg").convert("RGB"); sh2 = Image.open(f"{SRC}/shot2.jpg").convert("RGB")
P1 = (731, 1324)                                        # shot1: ряд 1, оригинальные y
P2 = (242, 1600)                                        # shot2: от начала ряда 1 до низа
part1 = sh1.crop((0, P1[0], 2456, P1[1])).resize((W, round((P1[1] - P1[0]) * S)), Image.LANCZOS)
part2 = sh2.crop((0, P2[0], 2456, P2[1])).resize((W, round((P2[1] - P2[0]) * S)), Image.LANCZOS)
canvas = Image.new("RGB", (W, part1.size[1] + part2.size[1]), (15, 15, 15))
canvas.paste(part1, (0, 0)); canvas.paste(part2, (0, part1.size[1]))
OFF2 = part1.size[1]
CW, CH = canvas.size
# просмотры (x, y) на ленте, в координатах canvas
def y1(o): return (o - P1[0]) * S
def y2(o): return OFF2 + (o - P2[0]) * S
VIEWS = [  # (колонка x, y, текст)
    (31, y1(1261), "2,4 млн"), (839, y1(1261), "2 млн"), (1645, y1(1261), "1,8 млн"),
    (31, y2(768), "1,7 млн"), (839, y2(805), "1,6 млн"), (1645, y2(805), "1,6 млн"),
    (31, y2(1398), "1,4 млн"), (839, y2(1434), "1,4 млн"), (1645, y2(1398), "1,2 млн"),
]
VIEWS = [(x * S, y, t) for x, y, t in VIEWS]
f_v = fnt(44, FB)


def badge(txt):
    w = int(f_v.getlength(txt)) + 44; h = 72
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=(255, 214, 10, 255))
    d.text((22, 10), txt, font=f_v, fill=(14, 14, 14, 255))
    return im


BADGES = [badge(t) for _, _, t in VIEWS]
SCROLL_A, SCROLL_B = 560, 300                          # лента ползёт вниз: от 560 до 300 px за хук
DARK_IN, DARK_FULL, DARK_OUT_START, DARK_OUT_END = T_MIL - 0.05, T_MIL + 0.30, T_MIL + 1.30, CUT - 0.08


def frame(i):
    t = i / FPS
    img = Image.new("RGB", (W, H), (12, 12, 14))
    top = 540 - (SCROLL_A - SCROLL_B) * t / HL * 0 - (SCROLL_A - SCROLL_B) * (t / HL)
    img.paste(canvas, (0, int(round(540 + 0 - (560 - 300) * (t / HL) - 0))))
    base = img.convert("RGBA")
    # затемнение на «миллионы»
    if t >= DARK_IN:
        a = ease((t - DARK_IN) / (DARK_FULL - DARK_IN)) * 0.82
        if t > DARK_OUT_START: a *= max(0.0, 1 - (t - DARK_OUT_START) / (DARK_OUT_END - DARK_OUT_START))
        dk = Image.new("RGBA", (W, H), (0, 0, 0, int(255 * a))); base.alpha_composite(dk)
    # выделение просмотров (появляются по очереди)
    if t >= T_MIL + 0.05:
        for k, ((x, y, _), b) in enumerate(zip(VIEWS, BADGES)):
            tk = t - (T_MIL + 0.05 + 0.07 * k); p = ease(tk / 0.18)
            if p <= 0: continue
            sc = 1 + 0.14 * (1 - p)
            bb = b if sc < 1.001 else b.resize((int(b.size[0] * sc), int(b.size[1] * sc)), Image.LANCZOS)
            al = Image.new("RGBA", bb.size, (0, 0, 0, 0)); al.paste(bb, (0, 0)); al.putalpha(bb.split()[3].point(lambda v: int(v * p)))
            px = int(x - 10 + (1 - p) * 0); py = int(y + 540 - (560 - 300) * (t / HL) - 36 + 0)
            base.alpha_composite(al, (px, py))
    # субтитры
    for f0, f1, tx, k in caps:
        if f0 <= i < f1:
            e = (i - f0) / FPS; sc = 1 + 0.18 * (1 - min(e / 0.10, 1)) ** 2; lyr = cache[(tx, k)]
            if sc > 1.001: lyr = lyr.resize((int(W * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
            base.alpha_composite(lyr, (W // 2 - lyr.size[0] // 2, CAP_CY - lyr.size[1] // 2)); break
    return base.convert("RGB")


for p in glob.glob(f"{TMP}/f_*.jpg"): os.remove(p)
for i in range(NF): frame(i).save(f"{TMP}/f_{i:04d}.jpg", quality=92)
print("кадры готовы", NF, "CH", CH, "OFF2", OFF2)


def mean_db(src, ss, t):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", str(ss), "-t", str(t), "-i", src, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("mean_volume:")[1].split("dB")[0])


gain = mean_db(BODY, CUT + 0.1, 3.0) - mean_db(HOOK, 0.5, 4.2)
print(f"поправка громкости хука {gain:+.1f} дБ")
out = f"{OUT}/{NAME}.mp4"
fc = (f"[0:v]fps={FPS},setsar=1,format=yuv420p,trim=end_frame={NF},setpts=PTS-STARTPTS[h];"
      f"[1:v]trim=start={CUT},setpts=PTS-STARTPTS,fps={FPS},scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[t];"
      f"[h][t]concat=n=2:v=1:a=0[v];"
      f"[3:a]atrim=0:{HL},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={gain}dB,apad=whole_dur={HL}[a0];"
      f"[1:a]atrim=start={CUT},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo[a1];"
      f"[a0][a1]concat=n=2:v=0:a=1,asplit=2[vo][vs];"
      f"[2:a]atrim=0:44,asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,highpass=f=55,afade=t=in:st=0:d=0.5,afade=t=out:st=42.8:d=1.2,volume=-13dB[m];"
      f"[m][vs]sidechaincompress=threshold=0.02:ratio=8:attack=8:release=300[md];"
      f"[vo][md]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=disabled[a]")
run = lambda c: subprocess.run(c, check=True)
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-framerate", str(FPS), "-i", f"{TMP}/f_%04d.jpg", "-i", BODY, "-i", MUSIC, "-i", HOOK,
     "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
print("ГОТОВО:", out)
