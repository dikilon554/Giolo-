"""«Хватит переплачивать» (11.12): замена хука.
Старый хук (аватар «Хватит переплачивать за нейрогенераторы», 0–2,14 с, плашка) вырезан.
Новый хук (HeyGen, 3,84 с → берём 0–3,72 с, 720x1280) + тело ролика с 2,14 с (жёсткий стык аватар → моушн, анимации целы).
Субтитры хука — как в теле: по слову, строчные, Montserrat ExtraBold, чёрная обводка, ключевые слова жёлтые.
Музыка: Me and the Devil одной дорожкой на весь ролик, ~−13 LU под голосом, мягкий сайдчейн. Итог −14 LUFS.
Запуск: /home/user/gigaam-venv/bin/python scripts/hook_swap_pereplachivat.py
"""
import json, os, subprocess, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/home/user/Giolo-"
SRC = f"{ROOT}/исходники/хук_1211"
HOOK, BODY, MUSIC = f"{SRC}/hook_heygen.mp4", f"{SRC}/body_drive.mp4", f"{SRC}/me_and_devil.mp4"
WORDS = f"{ROOT}/монтаж_слова/hook_heygen.words.json"
OUT = f"{ROOT}/монтаж_2026-12-11/хватит_переплачивать"; os.makedirs(OUT, exist_ok=True)
TMP = "/tmp/claude-0/s/528700751458/scratchpad/pereplat"; os.makedirs(TMP, exist_ok=True)
NAME = os.environ.get("OUT_NAME", "хватит_переплачивать_новый_хук_v1")
HL = 3.72           # длина хука
CUT = 2.14          # в теле: здесь аватар сменяется моушном
MUSIC_SS = float(os.environ.get("MUSIC_SS", "10.9"))
W, H = 720, 1280
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
YELLOW, WHITE = (255, 226, 0, 255), (255, 255, 255, 255)
KEY = {"посчитаем", "ролик"}


def run(cmd): subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def lufs(path_args):
    r = subprocess.run(["ffmpeg", "-hide_banner", *path_args, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r.stderr)[-1])


# --- субтитры хука: PNG на каждое слово
d = json.load(open(WORDS, encoding="utf-8")); d = d if isinstance(d, list) else d["words"]
words = [((x.get("word") or x.get("w")).strip(" ,.?!").lower(), x.get("start", x.get("s"))) for x in d]
assert [w for w, _ in words][-1] == "ролик" and len(words) == 8, words
f = ImageFont.truetype(FM, 54)
pngs = []
for i, (t, st) in enumerate(words):
    en = words[i + 1][1] if i + 1 < len(words) else HL
    lay = Image.new("RGBA", (W, 200), (0, 0, 0, 0)); sh = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
    tw = f.getlength(t); x = (W - tw) / 2; y = 70
    ImageDraw.Draw(sh).text((x, y + 4), t, font=f, fill=(0, 0, 0, 255), stroke_width=8, stroke_fill=(0, 0, 0, 255))
    sh = sh.filter(ImageFilter.GaussianBlur(3))
    ImageDraw.Draw(lay).text((x, y), t, font=f, fill=YELLOW if t in KEY else WHITE, stroke_width=6, stroke_fill=(0, 0, 0, 255))
    img = Image.alpha_composite(sh, lay); p = f"{TMP}/w{i}.png"; img.save(p); pngs.append((p, st if i else 0.0, en))

# --- видео: хук (уменьшен) + тело с CUT
inputs = ["-i", HOOK, "-i", BODY] + sum([["-loop", "1", "-i", p] for p, _, _ in pngs], [])
fc = [f"[0:v]trim=0:{HL},setpts=PTS-STARTPTS,scale={W}:{H}:flags=lanczos,fps=25,format=yuv420p[h0]"]
prev = "h0"
for i, (_, st, en) in enumerate(pngs):
    fc.append(f"[{prev}][{i+2}:v]overlay=0:{1135-100}:enable='between(t,{st:.3f},{en:.3f})':shortest=1[h{i+1}]"); prev = f"h{i+1}"
fc.append(f"[1:v]trim={CUT}:45,setpts=PTS-STARTPTS,fps=25,format=yuv420p[b]")
fc.append(f"[{prev}][b]concat=n=2:v=1:a=0[v]")
vid = f"{TMP}/video.mp4"
run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-an", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", vid])
dur_v = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vid], capture_output=True, text=True).stdout)
print("видео", dur_v)

# --- звук: голос (хук + тело) → дорожка музыки → микс → −14 LUFS
voice = f"{TMP}/voice.wav"
run(["ffmpeg", "-y", "-i", HOOK, "-i", BODY, "-filter_complex",
     f"[0:a]atrim=0:{HL},asetpts=PTS-STARTPTS,aresample=48000,volume=1.9dB,afade=t=out:st={HL-0.02}:d=0.02[a0];"
     f"[1:a]atrim={CUT}:45,asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.01[a1];[a0][a1]concat=n=2:v=0:a=1[a]",
     "-map", "[a]", "-ac", "2", voice])
mus = f"{TMP}/music.wav"
run(["ffmpeg", "-y", "-ss", str(MUSIC_SS), "-t", f"{dur_v + 1}", "-i", MUSIC, "-vn", "-ac", "2", "-ar", "48000",
     "-af", f"afade=t=in:d=0.3,afade=t=out:st={dur_v-1.2}:d=1.2", mus])
gain = (lufs(["-i", voice]) - 13.0) - lufs(["-i", mus])
print("громкость голоса/музыки, gain музыки", round(gain, 1), "дБ")
mix = f"{TMP}/mix.wav"
run(["ffmpeg", "-y", "-i", voice, "-i", mus, "-filter_complex",
     f"[1:a]volume={gain}dB[m];[m][0:a]sidechaincompress=threshold=0.04:ratio=3:attack=20:release=400[md];"
     f"[0:a][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]",
     "-map", "[o]", "-ar", "48000", mix])

# --- итог
out = f"{OUT}/{NAME}.mp4"
run(["ffmpeg", "-y", "-i", vid, "-i", mix, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-b:v", "5M", "-maxrate", "5M", "-bufsize", "10M",
     "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out])
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", out, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
print(out); print(re.findall(r"I:\s+-?[\d.]+ LUFS", r)[-1], re.findall(r"Peak:\s+-?[\d.]+ dBFS", r)[-1])
