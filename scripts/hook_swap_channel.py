"""Ролик «Casual Finance» (исходники/подарки_тг_1210b/body4.mp4, 720x1280, 43,2 с): хук БЕЗ лица.
Старый хук (аватар, 0–6,12 с) вырезан. Новый хук (7,12 с):
  • лента роликов — два мои скриншота канала, сшитые в одну ленту; ВНУТРИ неподвижного окна листается лента вниз (ролики едут вверх), окно не двигается;
  • на «миллионы» экран затемняется, жёлтым выделяются просмотры каждого ролика; затем яркость возвращается;
  • голос: «На этом канале нет ни одного человека в кадре, а его смотрят миллионы.» (новый хук) +
    «И самое интересное, как они делают ролики.» (голос из исходного ролика, те же слова 3,88–5,58 с);
  • с 6,12 с исходный ролик без изменений (там «Они просят…»).
Музыка: The Kid LAROI — Nights Like This, −13 дБ под голосом (сайдчейн). Громкость хука подогнана к голосу ролика.
Один проход: кадры — JPEG в scratchpad, итог собирается ffmpeg за один проход (мало места на диске).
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
WORDS_HOOK = f"{ROOT}/исходники/монтаж_слова/newhook.words.json"
BODY = f"{ROOT}/исходники/подарки_тг_1210b/body4.mp4"
WORDS_BODY = f"{ROOT}/исходники/монтаж_слова/body4.words.json"
MUSIC = f"{ROOT}/исходники/рилс23/nights_like_this.mp4"
OUT = f"{ROOT}/монтаж_2026-12-10/канал_без_лица"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/-home-user-Giolo-/ece07aa4-7f3e-5f22-8257-1bb51c76a736/scratchpad/chan"; os.makedirs(TMP, exist_ok=True)
CUT = 6.12                  # в ролике (4) здесь начинается «Они просят…»
OLD_A, OLD_B = 3.88, 6.08   # в ролике (4): «И самое интересное, как они делают ролики.»
SHIFT = 1.00                # этот кусок голоса ставим на 1,00 с позже
HL = CUT + SHIFT            # длина хука: 7,12 с
NF = int(round(HL * FPS))
NAME = os.environ.get("OUT_NAME", "канал_без_лица_v2")
WHITE = (255, 255, 255, 255)
S = 1080 / 2456             # масштаб скриншота (2456 px) в ширину кадра
VX, VY, VW, VH = 0, 640, W, 600   # окно ленты (неподвижное)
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


# --- субтитры: новый хук (0–4,67 с) + фраза из исходного ролика (сдвинута на SHIFT)
wh = json.load(open(WORDS_HOOK, encoding="utf-8")); wh = wh if isinstance(wh, list) else wh.get("words", wh)
wb = json.load(open(WORDS_BODY, encoding="utf-8")); wb = wb if isinstance(wb, list) else wb.get("words", wb)
tok = [((x.get("word") or x.get("w")).strip(" ,.?!"), x.get("start", x.get("s"))) for x in wh]
assert len(tok) == 13 and tok[12][0] == "миллионы", tok
tail = [((x.get("word") or x.get("w")).strip(" ,.?!"), x.get("start", x.get("s")) + SHIFT) for x in wb if OLD_A - 0.01 <= x.get("start", x.get("s")) <= OLD_B]
assert [t for t, _ in tail] == ["И", "самое", "интересное", "как", "они", "делают", "ролики"], tail
caps_spec = [([0, 1, 2], "h"), ([3, 4, 5], "h"), ([6, 7, 8], "h"), ([9, 10, 11], "h"), ([12], "k")]
caps = []
for g, _ in caps_spec:
    caps.append([int(round(tok[g[0]][1] * FPS)), None, " ".join(tok[i][0] for i in g), g == [12]])
caps.append([int(round(tail[0][1] * FPS)), None, "И самое интересное,", False])
caps.append([int(round(tail[3][1] * FPS)), None, "как они делают ролики.", False])
caps.sort(key=lambda c: c[0])
for a, b in zip(caps, caps[1:]): a[1] = b[0]
caps[-1][1] = int(round(6.90 * FPS))
cache = {}
def fit_size(t, start=80):
    sz = start
    while sz > 40 and fnt(sz).getlength(t) > W - 140: sz -= 2
    return sz
for _, _, t, k in caps:
    sz = fit_size(t)
    cache[(t, k)] = text_layer([[(t, (255, 214, 10, 255) if k else WHITE)]], sz, 8).crop((0, 0, W, sz + 40 + 24))
T_MIL = tok[12][1]          # «миллионы» ~4,15 с

# --- лента: скриншоты shot1 (ряд 1) и shot2 (от ряда 1), сшиты вертикально
sh1 = Image.open(f"{SRC}/shot1.jpg").convert("RGB"); sh2 = Image.open(f"{SRC}/shot2.jpg").convert("RGB")
P1 = (731, 1324); P2 = (242, 1600)
part1 = sh1.crop((0, P1[0], 2456, P1[1])).resize((W, round((P1[1] - P1[0]) * S)), Image.LANCZOS)
part2 = sh2.crop((0, P2[0], 2456, P2[1])).resize((W, round((P2[1] - P2[0]) * S)), Image.LANCZOS)
canvas = Image.new("RGB", (W, part1.size[1] + part2.size[1]), (15, 15, 15))
canvas.paste(part1, (0, 0)); canvas.paste(part2, (0, part1.size[1]))
OFF2 = part1.size[1]
CH = canvas.size[1]
SCROLL_MAX = CH - VH        # ленту прокручиваем внутри окна на эту величину


def y1(o): return (o - P1[0]) * S
def y2(o): return OFF2 + (o - P2[0]) * S
VIEWS = [  # (x, y на ленте, текст просмотров)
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
DARK_IN, DARK_FULL, DARK_OUT0, DARK_OUT1 = T_MIL - 0.05, T_MIL + 0.25, 5.00, 5.60
BADGE_OUT0, BADGE_OUT1 = 5.60, 5.95


def scroll(t):            # лента едет вниз от 0 до SCROLL_MAX за весь хук
    return SCROLL_MAX * min(max(t / HL, 0.0), 1.0)


def frame(i):
    t = i / FPS
    base = Image.new("RGBA", (W, H), (12, 12, 14, 255))
    sc = int(round(scroll(t)))
    vp = canvas.crop((0, sc, W, sc + VH)).convert("RGBA")          # окно: видно только VH пикселей ленты
    base.alpha_composite(vp, (VX, VY))
    # затемнение на «миллионы», потом возвращаем
    a = 0.0
    if t >= DARK_IN:
        a = ease((t - DARK_IN) / (DARK_FULL - DARK_IN)) * 0.82
    if t > DARK_OUT0:
        a *= max(0.0, 1 - (t - DARK_OUT0) / (DARK_OUT1 - DARK_OUT0))
    if a > 0: base.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * a))))
    # значки просмотров (внутри окна)
    lay = Image.new("RGBA", (W, VH), (0, 0, 0, 0))
    bal = 1.0 if t < BADGE_OUT0 else max(0.0, 1 - (t - BADGE_OUT0) / (BADGE_OUT1 - BADGE_OUT0))
    if t >= T_MIL + 0.05 and bal > 0:
        for k, ((x, y, _), b) in enumerate(zip(VIEWS, BADGES)):
            p = ease((t - (T_MIL + 0.05 + 0.07 * k)) / 0.18)
            if p <= 0: continue
            sc2 = 1 + 0.14 * (1 - p)
            bb = b if sc2 < 1.001 else b.resize((int(b.size[0] * sc2), int(b.size[1] * sc2)), Image.LANCZOS)
            bb = bb.copy(); bb.putalpha(bb.split()[3].point(lambda v: int(v * p * bal)))
            lay.alpha_composite(bb, (int(x - 10), int(y - sc - 36)))
    base.alpha_composite(lay, (VX, VY))
    # субтитры
    for f0, f1, tx, k in caps:
        if f0 <= i < f1:
            e = (i - f0) / FPS; s = 1 + 0.18 * (1 - min(e / 0.10, 1)) ** 2; lyr = cache[(tx, k)]
            if s > 1.001: lyr = lyr.resize((int(W * s), int(lyr.size[1] * s)), Image.LANCZOS)
            base.alpha_composite(lyr, (W // 2 - lyr.size[0] // 2, CAP_CY - lyr.size[1] // 2)); break
    return base.convert("RGB")


print("лента", CH, "окно", VH, "прокрутка", SCROLL_MAX, "кадров", NF)


def mean_db(src, ss, t):
    r = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-ss", str(ss), "-t", str(t), "-i", src, "-af", "volumedetect", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(r.split("mean_volume:")[1].split("dB")[0])


gain = mean_db(BODY, CUT + 0.1, 3.0) - mean_db(HOOK, 0.5, 4.2)
print(f"поправка громкости хука {gain:+.1f} дБ")
import wave
SR = 48000
ALL_FRAMES = NF                       # кадров хука (7,12 с)
HOOK_END = tail[0][1]                 # 4,88 с: конец голоса нового хука, дальше фраза из ролика (4)


def pcm(src, ss, dur):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", f"{ss:.3f}", "-t", f"{dur:.3f}", "-i", src,
                        "-vn", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"], capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.int16).reshape(-1, 2).astype(np.float32) / 32768


hook_v = pcm(HOOK, 0, HOOK_END) * 10 ** (gain / 20)          # голос нового хука, 0 … 4,88 с
phrase = pcm(BODY, OLD_A, OLD_B - OLD_A)                      # «И самое интересное, как они делают ролики.» из ролика (4)
body = pcm(BODY, CUT, 60)                                     # ролик (4) с 6,12 с до конца
music = pcm(MUSIC, 0, 44) * 10 ** (-13 / 20)                  # Nights Like This, −13 дБ
B0 = ALL_FRAMES * SR // FPS                                   # начало тела ролика: 7,12 с
total = B0 + len(body)
voice = np.zeros((total, 2), np.float32)
voice[:len(hook_v)] += hook_v
p0 = int(round(HOOK_END * SR)); voice[p0:p0 + len(phrase)] += phrase
voice[B0:B0 + len(body)] += body
# музыка: под голосом (сайдчейн), вступление и затухание
env = np.abs(voice).mean(axis=1)
win = int(0.10 * SR)
env_s = np.convolve(env, np.ones(win, np.float32) / win, mode="same")
duck = 1 - 0.8 * np.clip(env_s / 0.02, 0, 1)
m = np.zeros((total, 2), np.float32); mm = music[:total]; m[:len(mm)] = mm
m *= duck[:, None]
fin = np.minimum(1, np.arange(total) / (0.5 * SR)); fout = np.clip((total - np.arange(total)) / (1.2 * SR), 0, 1)
m *= (fin * fout)[:, None]
mix = np.clip(voice + m, -1, 1)
WAV = f"{TMP}/{NAME}_audio.wav"
with wave.open(WAV, "wb") as wf:
    wf.setnchannels(2); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes((mix * 32767).astype(np.int16).tobytes())
out = f"{OUT}/{NAME}.mp4"
fc = (f"[0:v]fps={FPS},setsar=1,format=yuv420p,trim=end_frame={NF},setpts=PTS-STARTPTS[h];"
      f"[1:v]trim=start={CUT},setpts=PTS-STARTPTS,fps={FPS},scale=1080:1920:flags=lanczos,setsar=1,format=yuv420p[t];"
      f"[h][t]concat=n=2:v=1:a=0[v]")
proc = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                         "-framerate", str(FPS), "-i", "-", "-i", BODY, "-i", WAV,
                         "-filter_complex", fc, "-map", "[v]", "-map", "2:a",
                         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=disabled",
                         "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p",
                         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
for i in range(NF): proc.stdin.write(frame(i).tobytes())
proc.stdin.close()
assert proc.wait() == 0
print("ГОТОВО:", out)
