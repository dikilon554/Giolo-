"""Рилс 22: замена хука. Новый хук (аватар, 5 с) с красной плашкой и субтитрами в стиле рилса 22 + остальной монтаж v4 без изменений (с 2,16 с).
Музыка Me and the Devil идёт без скачка на стыке (в v4 в точке 2,16 с она на 10,16 с трека, значит в хуке с 5,16 с трека).
Запуск: /home/user/gigaam-venv/bin/python scripts/hook_swap_reel22.py
"""
import json, os, subprocess, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"
FPS, W, H = 25, 1080, 1920
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
V4 = f"{ROOT}/монтаж_2026-12-02/рилс22/рилс22_v4.mp4"
HOOK = f"{ROOT}/исходники/хук_0912/hook.mp4"
MUSIC_SRC = f"{ROOT}/исходники/хук_0912/music.mp4"
OUT = f"{ROOT}/монтаж_2026-12-09/рилс22_новый_хук"
TMP = f"{OUT}/_tmp"
os.makedirs(TMP, exist_ok=True)
CUT_V4 = 2.16                 # здесь заканчивается старый хук в v4 (кадр 54)
HOOK_LEN = 5.00               # новый хук: «посчитаем.» кончается на 4,76 с
NAME = os.environ.get("OUT_NAME", "рилс22_новый_хук_v1")
YEL = (255, 214, 10, 255)
RED = (255, 56, 48, 255)
HOOK_Y = 150
CAP_CY = 1700


def run(cmd): subprocess.run(cmd, check=True)
def fnt(size): return ImageFont.truetype(FM, size)


def text_layer(lines, size, stroke, gap=1.25, width=W):      # копия из reel22.py (без эмодзи)
    f = fnt(size); lh = int(size * gap); h = lh * len(lines) + 40
    sh = Image.new("RGBA", (width, h), (0, 0, 0, 0)); top = Image.new("RGBA", (width, h), (0, 0, 0, 0))
    for i, ln in enumerate(lines):
        segs = ln if isinstance(ln, list) else [(ln, (255, 255, 255, 255))]
        tw = sum(f.getlength(t) for t, _ in segs); x = (width - tw) / 2; y = 20 + i * lh
        for t, c in segs:
            ImageDraw.Draw(sh).text((x, y + 5), t, font=f, fill=(0, 0, 0, 255), stroke_width=stroke + 1, stroke_fill=(0, 0, 0, 255))
            ImageDraw.Draw(top).text((x, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(t)
    sh = sh.filter(ImageFilter.GaussianBlur(5)); a = np.array(sh); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(a), top)


def paste_center(img, lyr, cx, cy):
    if lyr.size[0] > W:
        x0 = (lyr.size[0] - W) // 2; lyr = lyr.crop((x0, 0, x0 + W, lyr.size[1]))
    img.alpha_composite(lyr, (cx - lyr.size[0] // 2, cy - lyr.size[1] // 2))


# --- слова нового хука (Whisper), «плачешь» исправлено на «платишь»
words = json.load(open(f"{ROOT}/scripts/монтаж_слова/hook.words.json"))
words = words if isinstance(words, list) else words.get("words", words)
W_ = [((x.get("word") or x.get("w")), x.get("start", x.get("s")), x.get("end", x.get("e"))) for x in words]
fix = {"плачешь": "платишь"}
tok = [(fix.get(w.strip(" ,.?!").lower(), w.strip(" ,.?!").lower()), s, e) for w, s, e in W_]
print("слова:", [(t, round(s, 2)) for t, s, e in tok])
# группы по смыслу: короткие слова клеим со следующим
groups = [[0], [1, 2], [3, 4], [5, 6], [7, 8], [9], [10]]
KEY = {0, 10}                                             # жёлтые: «сколько», «посчитаем»
caps = []
for gi, g in enumerate(groups):
    text = " ".join(tok[i][0] for i in g)
    f0 = int(round(tok[g[0]][1] * FPS))
    caps.append([f0, None, text, gi in KEY])
caps[0][0] = int(round(tok[0][1] * FPS))              # первое слово вместе с голосом
for a, b in zip(caps, caps[1:]): a[1] = b[0]
caps[-1][1] = int(HOOK_LEN * FPS)
cache = {}
for _, _, t, k in caps:
    lyr = text_layer([[(t, YEL if k else (255, 255, 255, 255))]], 84, 8, width=W)
    cache[(t, k)] = lyr.crop((0, 0, W, 84 + 40 + 24))
red_plate = text_layer([[("СКОЛЬКО", RED)], [("ТЫ ПЛАТИШЬ?", RED)]], 100, 10, gap=1.05)
assert max(fnt(100).getlength("ТЫ ПЛАТИШЬ?"), 1) < 1000


def overlay(f):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    e = f / FPS; sc = 1 + 0.12 * (1 - min(e / 0.16, 1)) ** 2
    hh = red_plate if sc <= 1.001 else red_plate.resize((int(red_plate.size[0] * sc), int(red_plate.size[1] * sc)), Image.LANCZOS)
    img.alpha_composite(hh, ((W - hh.size[0]) // 2, HOOK_Y))
    for f0, f1, t, k in caps:
        if f0 <= f < f1:
            e = (f - f0) / FPS; sc = 1 + 0.18 * (1 - min(e / 0.10, 1)) ** 2
            lyr = cache[(t, k)]
            if sc > 1.001: lyr = lyr.resize((int(W * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
            paste_center(img, lyr, W // 2, CAP_CY)
            break
    return img


NF = int(HOOK_LEN * FPS)
for f in glob.glob(f"{TMP}/ov_*.png"): os.remove(f)
for f in range(NF):
    overlay(f).save(f"{TMP}/ov_{f:04d}.png")
print("оверлей готов", NF, "кадров")

# --- видео: хук с оверлеем + v4 с 2,16 с
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", HOOK, "-framerate", str(FPS), "-i", f"{TMP}/ov_%04d.png", "-i", V4,
     "-filter_complex", f"[0:v]trim=0:{HOOK_LEN},setpts=PTS-STARTPTS,fps={FPS},setsar=1[a];[a][1:v]overlay=0:0:shortest=1,format=yuv420p[h];"
                        f"[2:v]trim=start={CUT_V4},setpts=PTS-STARTPTS,fps={FPS},setsar=1,format=yuv420p[r];[h][r]concat=n=2:v=1:a=0[v]",
     "-map", "[v]", "-c:v", "libx264", "-crf", "12", "-preset", "medium", f"{TMP}/video.mp4"])

# --- звук: хук (голос + музыка с 5,16 с трека, -13 дБ, прижимается голосом) + звук v4 с 2,16 с
M0 = 8 + CUT_V4 - HOOK_LEN                                 # 5,16 с трека
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{M0:.2f}", "-i", MUSIC_SRC, "-t", f"{HOOK_LEN + 0.1:.2f}", "-vn", "-ac", "2", "-ar", "48000", f"{TMP}/music_hook.wav"])
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", HOOK, "-i", f"{TMP}/music_hook.wav", "-filter_complex",
     f"[0:a]atrim=0:{HOOK_LEN},asetpts=PTS-STARTPTS,aresample=48000,apad=whole_dur={HOOK_LEN},aformat=channel_layouts=stereo,asplit=2[v][vs];"
     f"[1:a]atrim=0:{HOOK_LEN},highpass=f=55,afade=t=in:st=0:d=0.06,volume=-13dB[m];"
     "[m][vs]sidechaincompress=threshold=0.02:ratio=8:attack=8:release=300[md];[v][md]amix=inputs=2:normalize=0:duration=first[a]",
     "-map", "[a]", "-ac", "2", "-ar", "48000", f"{TMP}/hook_mix.wav"])
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", f"{CUT_V4}", "-i", V4, "-vn", "-ac", "2", "-ar", "48000", f"{TMP}/v4_rest.wav"])


def mean_db(path, ss, t):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", str(ss), "-t", str(t), "-i", path, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("mean_volume:")[1].split("dB")[0])


# громкость хука подгоняем к голосу v4 (окно речи 0,3–2,8 с после стыка)
vo_v4 = mean_db(f"{TMP}/v4_rest.wav", 0.1, 2.6)
vo_h = mean_db(f"{TMP}/hook_mix.wav", 0.6, 4.2)
gain = vo_v4 - vo_h
print(f"громкость v4 {vo_v4:.1f} дБ, хук {vo_h:.1f} дБ, поправка {gain:+.1f} дБ")
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", f"{TMP}/hook_mix.wav", "-i", f"{TMP}/v4_rest.wav", "-filter_complex",
     f"[0:a]volume={gain}dB,afade=t=out:st={HOOK_LEN - 0.04}:d=0.04[a0];[1:a]afade=t=in:st=0:d=0.04[a1];[a0][a1]concat=n=2:v=0:a=1,alimiter=limit=0.88:level=disabled[a]",
     "-map", "[a]", f"{TMP}/audio.wav"])

os.makedirs(OUT, exist_ok=True)
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", f"{TMP}/video.mp4", "-i", f"{TMP}/audio.wav", "-map", "0:v", "-map", "1:a",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", f"{OUT}/{NAME}.mp4"])
print("ГОТОВО:", f"{OUT}/{NAME}.mp4")
