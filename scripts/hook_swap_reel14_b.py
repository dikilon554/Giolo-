"""Рилс 14: хук «Хочешь делать ролики для ютуб быстрее?» (аватар + субтитры, без вставок и без музыки).
Хвост рилса 14 v2 с 11,04 с (после «просмотров») остаётся без изменений. Звук: голос хука, громкость подогнана к голосу хвоста.
Один проход ffmpeg: промежуточный видеофайл не пишется (мало места на диске).
Запуск: /home/user/gigaam-venv/bin/python scripts/hook_swap_reel14_b.py
"""
import json, os, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"
FPS, W, H = 25, 1080, 1920
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
HOOK = f"{ROOT}/исходники/хук_1210/newhook.mp4"
WORDS = f"{ROOT}/исходники/хук_1210/монтаж_слова/newhook.words.json"
V2 = f"{ROOT}/монтаж_2026-11-27/рилс14/рилс14_v2.mp4"
OUT = f"{ROOT}/монтаж_2026-12-10/рилс14_хук_шпаргалка"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/-home-user-Giolo-/ece07aa4-7f3e-5f22-8257-1bb51c76a736/scratchpad/hook14b"; os.makedirs(TMP, exist_ok=True)
CUT = 11.04                  # хвост рилса 14 v2 начинается здесь («и главное…»)
HOOK_LEN = 7.72              # хук заканчивается через ~0,35 с после «потерять.»
NF = int(round(HOOK_LEN * FPS))
NAME = os.environ.get("OUT_NAME", "рилс14_хук_шпаргалка_v1")
YEL = (255, 214, 10, 255); WHITE = (255, 255, 255, 255)
CAP_CY = 1100                # субтитры над грудью, как в хуке


def run(cmd): subprocess.run(cmd, check=True)
def fnt(size): return ImageFont.truetype(FM, size)
def paste_center(img, lyr, cx, cy):
    img.alpha_composite(lyr, (cx - lyr.size[0] // 2, cy - lyr.size[1] // 2))


def text_layer(lines, size, stroke, gap=1.25, width=W):
    f = fnt(size); lh = int(size * gap); h = lh * len(lines) + 40
    sh = Image.new("RGBA", (width, h), (0, 0, 0, 0)); top = Image.new("RGBA", (width, h), (0, 0, 0, 0))
    for i, ln in enumerate(lines):
        segs = ln if isinstance(ln, list) else [(ln, WHITE)]
        tw = sum(f.getlength(t) for t, _ in segs); x = (width - tw) / 2; y = 20 + i * lh
        for t, c in segs:
            ImageDraw.Draw(sh).text((x, y + 5), t, font=f, fill=(0, 0, 0, 255), stroke_width=stroke + 1, stroke_fill=(0, 0, 0, 255))
            ImageDraw.Draw(top).text((x, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(t)
    sh = sh.filter(ImageFilter.GaussianBlur(5)); a = np.array(sh); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(a), top)


# --- слова (Whisper): группы по смыслу, жёлтые — «быстрее?» и «Сохрани,»
words = json.load(open(WORDS, encoding="utf-8")); words = words if isinstance(words, list) else words.get("words", words)
tok = [((x.get("word") or x.get("w")).strip(" ,.?!").replace("YouTube", "YouTube"), x.get("start", x.get("s"))) for x in words]
assert len(tok) == 16 and tok[5][0] == "быстрее" and tok[12][0] == "Сохрани", tok
groups = [[0], [1, 2], [3, 4], [5], [6, 7], [8, 9, 10], [11], [12], [13, 14, 15]]
KEY = {3, 7}                                     # индексы групп: «быстрее», «Сохрани»
caps = []
for gi, g in enumerate(groups):
    caps.append([int(round(tok[g[0]][1] * FPS)), None, " ".join(tok[i][0] for i in g), gi in KEY])
for a, b in zip(caps, caps[1:]): a[1] = b[0]
caps[-1][1] = NF
print("субтитры:", [(c[2], round(c[0] / FPS, 2)) for c in caps])
cache = {}
for _, _, t, k in caps:
    cache[(t, k)] = text_layer([[(t, YEL if k else WHITE)]], 84, 8, width=W).crop((0, 0, W, 84 + 40 + 24))


def cap_overlay(f):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    for f0, f1, t, k in caps:
        if f0 <= f < f1:
            e = (f - f0) / FPS; sc = 1 + 0.18 * (1 - min(e / 0.10, 1)) ** 2; lyr = cache[(t, k)]
            if sc > 1.001: lyr = lyr.resize((int(W * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
            paste_center(img, lyr, W // 2, CAP_CY); break
    return img


for p in glob.glob(f"{TMP}/ov_*.png"): os.remove(p)
for f in range(NF): cap_overlay(f).save(f"{TMP}/ov_{f:04d}.png")
print("оверлей готов", NF, "кадров")


# --- громкость хука подгоняем к голосу хвоста рилса
def mean_db(src, ss, t):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", str(ss), "-t", str(t), "-i", src, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("mean_volume:")[1].split("dB")[0])


gain = mean_db(V2, CUT + 0.05, 2.9) - mean_db(HOOK, 0.5, 6.5)
print(f"поправка громкости хука {gain:+.1f} дБ")

# --- один проход: хук с субтитрами + хвост рилса с 11,04 с; звук тоже в одном проходе
out = f"{OUT}/{NAME}.mp4"
fc = (f"[0:v]trim=0:{HOOK_LEN},setpts=PTS-STARTPTS,fps={FPS},setsar=1,format=yuv420p[h0];"
      f"[h0][1:v]overlay=0:0:shortest=1,format=yuv420p[h];"
      f"[2:v]trim=start={CUT},setpts=PTS-STARTPTS,fps={FPS},setsar=1,format=yuv420p[t];"
      f"[h][t]concat=n=2:v=1:a=0[v];"
      f"[0:a]atrim=0:{HOOK_LEN},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,volume={gain}dB,afade=t=out:st={HOOK_LEN - 0.04:.2f}:d=0.04[a0];"
      f"[2:a]atrim=start={CUT},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:st=0:d=0.04[a1];"
      f"[a0][a1]concat=n=2:v=0:a=1,alimiter=limit=0.85:level=disabled[a]")
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", HOOK, "-framerate", str(FPS), "-i", f"{TMP}/ov_%04d.png", "-i", V2,
     "-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out])
print("ГОТОВО:", out)
