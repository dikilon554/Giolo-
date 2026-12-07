#!/usr/bin/env python3
"""Рилс №22 («Хватит платить за токены»: красная плашка, три карточки сервисов с ценами из сценария, счётчик $514, свёртка в Forge Vision, иконки, таймер 15 минут, сетка роликов, доход, подарки; музыка Me and the Devil). Основа reel21.py. Старое: Рилс №21 («YouTube + ИИ = деньги»: аватар, плашка на весь ролик, в центре крупное слово и иконка под ним, как у конкурента; заставка Шукура; готовый ролик 4 с без звука; музыка Grimes). Основа reel20.py. Старое: Рилс №20 («Бросают через 2 недели»: моушн-список роликов, график «ровно и скачок», запись Forge Vision, готовый ролик «Хлеб» 10 с со звуком, без музыки). Основа reel19.py. Старое: Рилс №19 («Первый миллионер»: моушн по скриншотам — камера, курсор macOS, набор промпта буква за буквой; остановка аватара на стикман-ролик 8,2 с; музыка). Основа reel18.py. Старое: Рилс №18 («Досмотрел до конца»: приманка 25 с (готовый ролик на весь экран со звуком), потом аватар, окно «похожего» ролика, запись Forge Vision, моушн-графика «чай» и «загрузка на YouTube», плашка подарков, демо CTA; без музыки). Основа reel17.py. Старое: Рилс №17 («Мультяшные истории»: аватар останавливается на 10 с, пока идёт 3D-мультик со звуком в окне; потом «Хлеб» 10 с со звуком; без музыки). Основа reel16.py. Старое: Рилс №16 («ИИ-ролик за вечер»: аватар в кадре, плашка, вставки на весь экран, заставка Forge Vision, готовый ролик «Джинсы» без звука, окно Studio, демо CTA, музыка). Основа reel14.py. Старое: Рилс №14 («Ниши YouTube от $5K»: аватар в кадре, плашка сверху, вставки на весь экран, окно со Studio, заставка Forge Vision из рилса Шукура, готовый ролик «Рим» без звука с его субтитрами, демо CTA, без музыки). Основа reel13.py. Старое: Рилс №13 («Первый миллионер»-аватар с новым хуком 7 с: хук-аватар + основной аватар без первого предложения, затемнение аватара, окна над головой, вставки на весь экран, готовый ролик «Маяк» со звуком, демо CTA). Основа reel12.py и reel9.py. Старое: Рилс №12 («Такие ролики»: хук с окном-роликом «Sarah» со звуком, плашка на хуке, окна-скриншоты дохода, экраны на весь экран, результат «Mona» со звуком, демо CTA). Основа reel11.py. Старое: Рилс №11 («Тот самый друг, 30 тысяч»: хук-плашка, вставки на весь экран после хука, горизонтальный готовый ролик без вшитых субтитров, музыка с начала, демо CTA). Основа reel10.py. Старое: Рилс №10 («Удалю через сутки»: без музыки; плашки-картинки над головой; вставки на весь экран; демо CTA). Основа reel9.py. Старое: Рилс №9 («Первый миллионер»: аватар одним планом, вставки маленькими окнами над головой, выплаты и демо на весь экран). Основа reel8.py. Старое: Рилс №8 («10 тысяч долларов в месяц, ролики без лица», плашка на хуке, музыка с начала, CTA-демо). Основа reel7.py. Старое: Рилс №7 («Свой кусок», YouTube-миллионеры 2027; плашка с логотипами на хуке, плашка дохода, CTA-демо). Основа reel5.py. Старое: Рилс №5 («Хочешь зарабатывать на YouTube, но не хочешь показывать лицо?»; без таймера, белая футболка → серая), CTA демо + клики. Основа reel4_cta.py. Старое: Рилс №4 (задача «тысяча долларов за минуту»), монтаж по конкуренту: субтитры по одному слову, секундомер, музыка с начала. Основа reel3.py. Старое: Рилс №3 (канал «Записки выжившего»), свой динамичный монтаж без заголовка. База: reel_new.py. Старое описание: аватар (начало/середина/конец) + записи экрана + готовый ролик,
паузы 0.12 с, субтитры как у конкурента (сентенс-кейс, 2–4 слова, белый с обводкой, ~70 % высоты),
заголовок «Подработка ❌ / Forge Vision ✅», панель с цифрами, призыв в конце.
Запуск: /home/user/gigaam-venv/bin/python scripts/reel_new.py
Исходники не трогаются, результат в монтаж_2026-11-19/новый_рилс/."""
import json, os, re, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FPS, W, H = 25, 1080, 1920
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AV = f"{ROOT}/исходники/рилс32/avatar.mp4"
C3 = f"{ROOT}/исходники/рилс32"; C31 = f"{ROOT}/исходники/рилс31"; C30b = f"{ROOT}/исходники/рилс30"; C30 = f"{ROOT}/исходники/рилс30"; C29 = f"{ROOT}/исходники/рилс29"; C28 = f"{ROOT}/исходники/рилс28"; C26 = f"{ROOT}/исходники/рилс26"; C23 = f"{ROOT}/исходники/рилс23"; HFO = f"{ROOT}/hf_reel23/out"
CL = f"{ROOT}/исходники/рилс22"
RESULT = None
GRADE = "null"                                  # аватар без затемнения
OUT = f"{ROOT}/монтаж_2026-12-08/рилс32"; os.makedirs(OUT, exist_ok=True)
FM = f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf"
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit("FAIL:\n" + " ".join(map(str, cmd))[:600] + "\n" + r.stderr[-2500:])
    return r



# ----------------------------------------------------------------------- 1. паузы аватара (оставляем 0.12 с)
TOTAL = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AV]).stdout)
r = run(["ffmpeg", "-nostdin", "-i", AV, "-af", "silencedetect=noise=-35dB:d=0.2", "-f", "null", "-"]).stderr
st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r)]
en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r)]
SIL = list(zip(st, en + [TOTAL] * (len(st) - len(en))))
KEEP = 0.12
fr = lambda t: int(round(t * FPS))
cuts = []
for a, b in SIL:
    d = b - a
    if a < 0.05: cuts.append((0.0, max(b - 0.10, 0.0))); continue
    if b >= TOTAL - 0.05: cuts.append((a + 0.15, TOTAL)); continue
    if d - KEEP >= 0.06: cuts.append((a + KEEP / 2, b - KEEP / 2))
cf = [(fr(a), fr(b)) for a, b in cuts]
total_f = int(TOTAL * FPS)
_wl = json.load(open(f"{ROOT}/монтаж_слова/avatar.words.json", encoding="utf-8"))["words"][-1]["end"]
if cf[-1][1] < total_f - 3:                                   # хвост после последнего слова (тишина до конца файла)
    cf.append((fr(_wl + 0.15), total_f))
else:
    cf[-1] = (cf[-1][0], total_f)
kept, pos = [], 0
for a, b in cf:
    if a > pos: kept.append((pos, a))
    pos = b
if pos < total_f: kept.append((pos, total_f))
NEW_TOTAL = sum(b - a for a, b in kept)
print(f"резок {len(cf)}, снято {(total_f - NEW_TOTAL)/FPS:.2f} с, ролик {NEW_TOTAL} кадр. = {NEW_TOTAL/FPS:.2f} с")


def new_f0(t):
    of, rem = fr(t), 0
    for a, b in cf:
        if of >= b: rem += b - a
        elif of > a: rem += of - a
    return of - rem


# ----------------------------------------------------------------------- 2. аватар без пауз (видео и звук)
base_v, base_a = f"{OUT}/base_avatar.mp4", f"{OUT}/base_audio.wav"
if not os.path.exists(base_v):
    vf = ";".join(f"[0:v]trim=start_frame={a}:end_frame={b},setpts=PTS-STARTPTS[v{i}]" for i, (a, b) in enumerate(kept))
    vf += ";" + "".join(f"[v{i}]" for i in range(len(kept))) + f"concat=n={len(kept)}:v=1:a=0,scale={W}:{H}:flags=lanczos[out]"
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", AV, "-filter_complex", vf, "-map", "[out]", "-r", str(FPS),
         "-c:v", "libx264", "-crf", "8", "-preset", "fast", "-pix_fmt", "yuv420p", base_v])
if not os.path.exists(base_a):
    FD, parts = 0.05, []
    for i, (a, b) in enumerate(kept):
        s, e = a / FPS, b / FPS
        f = f"[0:a]atrim=start={s:.4f}:end={e:.4f},asetpts=PTS-STARTPTS"
        if i > 0: f += f",afade=t=in:st=0:d={FD}"
        if i < len(kept) - 1: f += f",afade=t=out:st={e - s - FD:.4f}:d={FD}"
        parts.append(f + f"[a{i}]")
    af = ";".join(parts) + ";" + "".join(f"[a{i}]" for i in range(len(kept))) + f"concat=n={len(kept)}:v=0:a=1[out]"
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", AV, "-filter_complex", af, "-map", "[out]", "-ar", "48000", "-ac", "2", base_a])

# ----------------------------------------------------------------------- 3. слова: Whisper -> реальное время (по границам тишины)
words = json.load(open(f"{ROOT}/монтаж_слова/avatar.words.json", encoding="utf-8"))["words"]
r2 = run(["ffmpeg", "-nostdin", "-i", AV, "-af", "silencedetect=noise=-32dB:d=0.12", "-f", "null", "-"]).stderr
st2 = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r2)]
en2 = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r2)]
SIL2 = list(zip(st2, en2 + [TOTAL] * (len(st2) - len(en2))))      # мягче, чем для резки: только для привязки слов ко времени
X, Y = [0.0], [0.0]
for a, b in SIL2:
    ends = np.array([w["end"] for w in words])
    k = int(np.argmin(np.abs(ends - a)))
    if abs(ends[k] - a) < 0.8 and k + 1 < len(words) and a > 0.05:
        X += [words[k]["end"], words[k + 1]["start"]]; Y += [a, b]
    elif a < 0.05:
        X += [words[0]["start"], words[0]["start"] + 0.0001]; Y += [0.0, b]
X.append(words[-1]["end"]); Y.append(TOTAL)
pairs = sorted(zip(X, Y)); XX, YY = [], []
for x, y in pairs:                                       # оставляем только монотонные якоря
    if not XX or (x > XX[-1] and y > YY[-1]): XX.append(x); YY.append(y)
warp = lambda t: float(np.interp(t, XX, YY))
for w in words: w["s"], w["e"] = warp(w["start"]), warp(w["end"])
sT, eT = (lambda i: words[i]["s"]), (lambda i: words[i]["e"])
print(f"якорей времени: {len(XX)}")

# ----------------------------------------------------------------------- 4. раскладка блоков (по новому времени)
bd = lambda a, b: (eT(a) + sT(b)) / 2                    # граница между фразами = середина паузы
# аватар останавливается: на этих границах вставлен блок (аватар молчит, идёт вставка со звуком)
HOLDL = []                                   # остановки аватара: готовый мультик с английской озвучкой (ниже, после bd)
NEW_TOTAL += sum(n for _, n in HOLDL)
def new_f(t): return new_f0(t) + sum(n for H, n in HOLDL if H < t - 1e-6)
HOLDL += [(bd(76, 77), 60), (bd(98, 99), 55)]; NEW_TOTAL += 115
LEAD = 3
BOX = "drawbox=x=0:y=1440:w=1080:h=130:color=black:t=fill"
BOX = "drawbox=x=0:y=1440:w=1080:h=130:color=black:t=fill"
BOX = "drawbox=x=0:y=1440:w=1080:h=130:color=black:t=fill"
BOX = "drawbox=x=0:y=1440:w=1080:h=130:color=black:t=fill"
BLUR = "split[ba][bb];[bb]crop=1080:190:0:1215,boxblur=45:3[bl];[ba][bl]overlay=0:1215"          # размываем вшитые субтитры Рима
READY = f"{C3}/v254.mp4"
W0 = lambda i, d=0.08: sT(i) - d
HFB = lambda name, f, ws=(), **k: {"file": f"{HFO}/{f}.mp4", "speed": 1.0, "cy": 1560, "full": True, "hf": 1, "hfname": name, "hfw": list(ws), **k}
BND = lambda f, crop, ss=0.0, minspeed=0.8, **k: dict(file=f, crop=crop, ss=ss, speed="auto", minspeed=minspeed, cy=1560, full=True, band=True, **k)
SHT = "crop=636:832:322:0"
blocks = [  # слова: индексы avatar (Не ходи на работу...)
    ("avatar", 0.0, W0(5, 0.1), {"zoom": 1.0, "name": "a0", "cy": 1560}),
    ("clip", W0(5, 0.1), W0(16, 0.1), HFB("work", "f32_work", (5, 8, 10))),
    ("clip", W0(16, 0.1), W0(26, 0.1), HFB("world", "f32_world")),
    ("clip", W0(26, 0.1), W0(34, 0.1), BND(f"{C3}/../рилс28/platit_utub.mp4", "crop=1620:2880:270:300", ss=0.6)),
    ("clip", W0(34, 0.1), W0(41, 0.1), BND(f"{C30b}/zahod_gpt.mp4", "crop=720:1280:0:0", ss=0.0, minspeed=0.8)),
    ("clip", W0(41, 0.1), W0(50, 0.1), BND(f"{C3}/s827.mp4", "crop=700:240:300:540", ss=0.0, fit=True)),
    ("clip", W0(50, 0.1), W0(51, 0.1), BND(f"{C30b}/ref/VID_20261207_191539_905.mp4", "crop=980:832:300:0", ss=1.3, fit=True)),
    ("clip", W0(51, 0.1), W0(55, 0.1), HFB("logo", "f32_logo", (53,))),
    ("clip", W0(55, 0.1), W0(66, 0.1), BND(f"{C3}/s200.mp4", SHT, ss=0.8, fit=True)),
    ("clip", W0(66, 0.1), W0(69, 0.1), HFB("timer", "f32_timer", (66, 68))),
    ("clip", W0(69, 0.1), bd(76, 77), dict(file=READY, ss=0.0, speed=1.0, cy=1560, full=True, crop="crop=1080:1920:0:0", band=True)),
    ("clip", 0, 0, dict(file=READY, ss=0.0, speed=1.0, cy=1560, full=True, crop="crop=1080:1920:0:0", band=True, hold=2.4, hold_cont=(69, 76), audio=True)),
    ("clip", bd(76, 77), W0(82, 0.05), dict(file="/home/user/Giolo-/исходники/рилс20/рилс_шукура", ss=23.0, end=24.3, speed="auto", minspeed=0.8, cy=1560, full=True, vf_extra="split[ba][bb];[bb]crop=1080:230:0:1420,boxblur=50:3[bl];[ba][bl]overlay=0:1420")),
    ("clip", W0(82, 0.05), W0(90, 0.1), HFB("world2", "f32_world2", (87,))),
    ("clip", W0(90, 0.1), bd(98, 99), HFB("income", "f32_income", (93, 98), hfextra=2.2)),
    ("clip", 0, 0, HFB("income_h", "f32_income", (), hold=2.2, hold_cont=(90, 98), hfhold=1)),
    ("avatar", bd(98, 99), bd(115, 116), {"zoom": 1.0, "name": "gift", "cy": 1560}),
    ("demo", bd(115, 116), TOTAL, {"cy": 1856, "full": True}),
]
WINS = []
B = []
for i, (kind, a, b, p) in enumerate(blocks):
    f0 = 0 if i == 0 else B[-1]["f1"]
    f1 = f0 + int(p["hold"] * FPS) if "hold" in p else (NEW_TOTAL if i == len(blocks) - 1 else new_f(b))
    B.append({"kind": kind, "f0": f0, "f1": f1, **p})
HB = [(bl["f0"], bl["f1"] - bl["f0"]) for bl in B if "hold" in bl]
srcf = lambda f: f - sum(n for h0, n in HB if f >= h0 + n)
for _k, _bl in enumerate(B):
    if _bl.get("hold_cont"):
        _a, _b = _bl["hold_cont"]; _prev = B[_k - 1]; _bl["ss"] = _prev.get("ss", 0.0) + (_prev["f1"] - _prev["f0"]) / FPS * _prev.get("speed", 1.0)
GRPS = {}
for bl in B:
    if bl["kind"] in ("clip", "readyh"):
        d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(CL, bl['file'])]).stdout)
        need = (bl["f1"] - bl["f0"]) / FPS
        if bl.get("ss") == "end": bl["ss"] = max(0.0, d - need - 0.02)
        d_eff = bl.get("end") or d
        avail = d_eff - bl.get("ss", 0.0); ratio = avail / need
        if bl.get("speed") == "auto": bl["speed"] = min(1.0, max(bl.get("minspeed", 0.8), ratio))
        bl["note"] = f"клип {d_eff:.2f} с, с {bl.get('ss', 0.0):.2f}, нужно {need:.2f} с -> x{bl['speed']:.3f}" + (" +стоп-кадр" if ratio / bl["speed"] < 0.995 else "")
    print(f"  {bl['kind']:7} {bl['f0']:4}-{bl['f1']:4} ({bl['f0']/FPS:5.2f}-{bl['f1']/FPS:5.2f} с) {bl.get('note','')} {bl.get('scene','')}{bl.get('file','')[-12:]}")

B = []
for i, (kind, a, b, p) in enumerate(blocks):
    f0 = 0 if i == 0 else B[-1]["f1"]
    f1 = f0 + int(p["hold"] * FPS) if "hold" in p else (NEW_TOTAL if i == len(blocks) - 1 else new_f(b))
    B.append({"kind": kind, "f0": f0, "f1": f1, **p})
HB = [(bl["f0"], bl["f1"] - bl["f0"]) for bl in B if "hold" in bl]
srcf = lambda f: f - sum(n for h0, n in HB if f >= h0 + n)
for _k, _bl in enumerate(B):
    if _bl.get("hold_cont"):
        _a, _b = _bl["hold_cont"]; _prev = B[_k - 1]; _bl["ss"] = _prev.get("ss", 0.0) + (_prev["f1"] - _prev["f0"]) / FPS * _prev.get("speed", 1.0)
GRPS = {}
for bl in B:
    if bl.get("grp"): g = GRPS.setdefault(bl["grp"], [bl["f0"], bl["f1"]]); g[0] = min(g[0], bl["f0"]); g[1] = max(g[1], bl["f1"])
for bl in B:
    if bl["kind"] in ("clip", "readyh"):
        d = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(CL, bl['file'])]).stdout)
        need = (bl["f1"] - bl["f0"]) / FPS
        if bl.get("ss") == "end": bl["ss"] = max(0.0, d - need - 0.02)
        if bl.get("ss") == "end": bl["ss"] = max(0.0, d - need - 0.02)
        d_eff = bl.get("end") or d
        avail = d_eff - bl.get("ss", 0.0); ratio = avail / need
        if bl.get("speed") == "auto": bl["speed"] = min(1.0, max(bl.get("minspeed", 0.8), ratio))
        bl["note"] = f"клип {d_eff:.2f} с, с {bl.get('ss', 0.0):.2f}, нужно {need:.2f} с -> x{bl['speed']:.3f}" + (" +стоп-кадр" if ratio / bl["speed"] < 0.995 else "")
    print(f"  {bl['kind']:7} {bl['f0']:4}-{bl['f1']:4} ({bl['f0']/FPS:5.2f}-{bl['f1']/FPS:5.2f} с) {bl.get('note','')} {bl.get('file','')[-12:]}")

_wo = lambda bi, ks: {str(k): (new_f(sT(k)) - B[bi]["f0"]) / FPS for k in ks}
_plan = {"fps": FPS, "scenes": {bl["hfname"]: {"dur": (bl["f1"] - bl["f0"]) / FPS + bl.get("hfextra", 0), "t0": bl["f0"] / FPS} for bl in B if bl.get("hfname") and not bl.get("hold")},
         "words": {bl["hfname"]: _wo(i_, bl["hfw"]) for i_, bl in enumerate(B) if bl.get("hfname") and not bl.get("hold")}}
json.dump(_plan, open(f"{ROOT}/hf_reel23/plan32.json", "w"), ensure_ascii=False, indent=1)
if os.environ.get("PLAN"): sys.exit("план записан")
DEMO = f"{CL}/СТА ПОД РИЛСЫ"; DEMO_D = 4.082
CLICKS_T = [2.18, 3.52]                       # моменты тапов в демо (с): тап по ссылке и «Продолжить»/START BOT
for bl in B:
    if bl["kind"] == "demo":
        bl["speed"] = DEMO_D / ((bl["f1"] - bl["f0"]) / FPS)          # демо ложится на CTA ровно
        print(f"  демо {bl['f0']/FPS:.2f}-{bl['f1']/FPS:.2f} с, скорость x{bl['speed']:.3f}")

# ----------------------------------------------------------------------- 5. склейка видео (аватар / записи экрана / результат)
stage2 = f"{OUT}/stage2.mp4"
inputs, parts = ["-i", base_v], []
for i, bl in enumerate(B):
    n = bl["f1"] - bl["f0"]
    if bl["kind"] == "avatar":
        parts.append(f"[0:v]trim=start_frame={srcf(bl['f0'])}:end_frame={srcf(bl['f1'])},setpts=PTS-STARTPTS,{GRADE},setsar=1[v{i}]")
    elif bl["kind"] == "motion":
        parts.append(f"color=c=0xf0f4fb:s={W}x{H}:r={FPS}:d={n / FPS + 0.2:.3f},trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p,setsar=1[v{i}]")
    elif bl["kind"] == "hold3d":                     # аватар остановлен: замороженный последний кадр
        _ix = srcf(bl["f0"]) - 1
        parts.append(f"[0:v]trim=start_frame={_ix}:end_frame={_ix + 1},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={n / FPS + 1:.2f},trim=end_frame={n},setpts=PTS-STARTPTS,{GRADE},setsar=1[v{i}]")
    elif bl["kind"] == "demo":
        k = len(inputs) // 2; inputs += ["-i", DEMO]
        parts.append(f"[{k}:v]setpts=(PTS-STARTPTS)/{bl['speed']:.5f},fps={FPS},trim=end_frame={n},setpts=PTS-STARTPTS,"
                     f"scale={W}:-2:flags=lanczos,pad={W}:{H}:0:(oh-ih)/2:color=0x0b0b0b,format=yuv420p,setsar=1[v{i}]")
    elif bl["kind"] == "readyh":
        k = len(inputs) // 2; _rp = os.path.join(CL, bl['file']); inputs += ["-i", _rp]
        _cs = run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=color_space", "-of", "csv=p=0", _rp]).stdout.strip()
        _mi = "709" if _cs in ("bt709", "", "unknown") else "470bg"
        parts.append(f"[{k}:v]trim=start={bl.get('ss', 0.0)},setpts=PTS-STARTPTS,setpts=PTS/{bl.get('speed', 1.0)},fps={FPS},trim=end_frame={n},setpts=PTS-STARTPTS,"
                     f"zscale=filter=lanczos:matrixin={_mi}:matrix=709:rangein=tv:range=tv,{bl.get('crop', 'crop=1280:612:0:0')},format=yuv420p,split[ra][rb];"
                     f"[rb]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=40,eq=brightness=-0.28[rbg];"
                     f"[ra]scale={W}:-2:flags=lanczos[rfg];[rbg][rfg]overlay=(W-w)/2:(H-h)/2,format=yuv420p,setsar=1[v{i}]")
    elif bl["kind"] == "result":
        k = len(inputs) // 2; inputs += ["-i", RESULT]
        parts.append(f"[{k}:v]trim=start={bl.get('ss', 0.0)},setpts=PTS-STARTPTS,setpts=PTS/{bl.get('speed', 1.0)},fps={FPS},trim=end_frame={n},setpts=PTS-STARTPTS,"
                     f"scale=-2:{H}:flags=lanczos,crop={W}:{H}:x='(in_w-{W})*(0.27+0.30*(3*pow(min(t/{n / FPS:.3f},1),2)-2*pow(min(t/{n / FPS:.3f},1),3)))':y=0,format=yuv420p,setsar=1[v{i}]")
    elif bl.get("band"):
        k = len(inputs) // 2; inputs += ["-i", bl["file"]]
        _fit = (f"split[fa][fb];[fa]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},gblur=sigma=45,eq=brightness=-0.3[fbg];[fb]scale=1080:-2:flags=lanczos[ffg];[fbg][ffg]overlay=0:(H-h)/2," if bl.get("fit") else f"scale={W}:{H}:flags=lanczos,")
        parts.append(f"[{k}:v]trim=start={bl.get('ss', 0)},setpts=(PTS-STARTPTS)/{bl.get('speed', 1.0)},fps={FPS},tpad=stop_mode=clone:stop_duration=3,trim=end_frame={n},setpts=PTS-STARTPTS,{bl['crop']},eq=contrast=1.06:saturation=1.08,unsharp=5:5:0.8,{_fit}format=yuv420p,setsar=1[v{i}]")
    else:
        k = len(inputs) // 2; inputs += ["-i", os.path.join(CL, bl['file'])]
        _cs = run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=color_space", "-of", "csv=p=0", os.path.join(CL, bl['file'])]).stdout.strip()
        _mi = "709" if _cs in ("bt709", "", "unknown") else "470bg"
        ss_ = (f"trim=start={bl.get('ss', 0)}" + (f":end={bl['end']}" if bl.get("end") else "") + ",setpts=PTS-STARTPTS,") if (bl.get("ss") or bl.get("end")) else ""
        parts.append(f"[{k}:v]{ss_}setpts=(PTS-STARTPTS)/{bl['speed']:.5f},fps={FPS},tpad=stop_mode=clone:stop_duration=3,trim=end_frame={n},"
                     f"setpts=PTS-STARTPTS,zscale=filter=lanczos:matrixin={_mi}:matrix=709:rangein=tv:range=tv," + (bl["crop"] + "," if bl.get("crop") else "") + (f"scale={W}:850:force_original_aspect_ratio=decrease:flags=lanczos," if bl.get("top") else f"scale=w='if(gt(a,{W}/{H}),{W},-2)':h='if(gt(a,{W}/{H}),-2,{H})':flags=lanczos,")
                     + (f"pad={W}:{H}:(ow-iw)/2:140:color=0x0b140a," if bl.get("top") else f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x0b0b0b,") + (bl["vf_extra"] + "," if bl.get("vf_extra") else "") + f"format=yuv420p,setsar=1[v{i}]")
fc = ";".join(parts) + ";" + "".join(f"[v{i}]" for i in range(len(B))) + f"concat=n={len(B)}:v=1:a=0[out]"
run(["ffmpeg", "-nostdin", "-y", "-v", "error", *inputs, "-filter_complex", fc, "-map", "[out]", "-r", str(FPS),
     "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p", stage2])
print("склейка готова")

# ----------------------------------------------------------------------- 6. графика: заголовок, цифры, субтитры, призыв
def cy_for(frame):
    for bl in B:
        if bl["f0"] <= frame < bl["f1"]:
            return bl.get("cy", 1100)                           # ~57 % высоты, как у конкурента (одно слово над грудью)
    return 1100


def fnt(size): return ImageFont.truetype(FM, size)


def emoji_img(ch, px):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (160 * max(1, len(ch)), 140), (0, 0, 0, 0)); ImageDraw.Draw(im).text((8, 4), ch, font=f, embedded_color=True)
    bb = im.getbbox(); im = im.crop(bb)
    return im.resize((int(im.size[0] * px / im.size[1]), px), Image.LANCZOS)


def text_layer(lines, size, stroke, shadow=True, colors=None, emojis=None, gap=1.25, width=W):
    """строки по центру: [(текст, цвет)], эмодзи справа от строки"""
    f = fnt(size); lh = int(size * gap); h = lh * len(lines) + 40
    base = Image.new("RGBA", (width, h), (0, 0, 0, 0))
    sh = Image.new("RGBA", (width, h), (0, 0, 0, 0)); top = Image.new("RGBA", (width, h), (0, 0, 0, 0))
    for i, ln in enumerate(lines):
        segs = ln if isinstance(ln, list) else [(ln, (255, 255, 255, 255))]
        em = emojis[i] if emojis else None
        e_im = emoji_img(em, int(size * 0.92)) if em else None
        tw = sum(f.getlength(t) for t, _ in segs) + (e_im.size[0] + size * 0.22 if e_im else 0)
        x = (width - tw) / 2; y = 20 + i * lh
        for t, c in segs:
            ImageDraw.Draw(sh).text((x, y + 5), t, font=f, fill=(0, 0, 0, 255), stroke_width=stroke + 1, stroke_fill=(0, 0, 0, 255))
            ImageDraw.Draw(top).text((x, y), t, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0, 255))
            x += f.getlength(t)
        if e_im:
            ex, ey = int(x + size * 0.22), int(y + size * 0.1)
            for L in (sh, top):
                L.paste(e_im, (ex, ey), e_im)
    sh = sh.filter(ImageFilter.GaussianBlur(5)); a = np.array(sh); a[..., 3] = (a[..., 3] * 0.55).astype(np.uint8)
    return Image.alpha_composite(Image.fromarray(a), top)


WHITE, GREEN = (255, 255, 255, 255), (60, 220, 110, 255)


# субтитры: (слова от, до, текст)
KEYS = {"глупо", "текста", "9", "сохрани", "вирусное", "просмотров", "миллион", "сценарий", "копируешь", "пачками", "15", "готов", "промокоды", "бесплатный", "доступ", "просмотры"}
EXCL = set(range(69, 77))                    # на готовом ролике его субтитры, наши выключены
PROPER = {"YouTube", "Forge Vision", "GPT", "Reels"}
REPL = {"ютуб": "YouTube", "gpt": "GPT", "forgevision": "Forge Vision", "reels": "Reels"}
MERGE = {53: (53, 54, "Forge Vision")}
cap_img = {}
YEL = (255, 214, 10, 255)
caps = []                                              # [f0, f1, текст, False]: фразы по 2-3 слова, белые, как у конкурента
_ph, _ph_f0, _ph_last = [], None, None
def _flush():
    global _ph, _ph_f0, _ph_last
    if _ph:
        caps.append([_ph_f0, max(new_f(eT(_ph_last)), _ph_f0 + 3), " ".join(_ph), False])
    _ph, _ph_f0, _ph_last = [], None, None
i = 0
while i < len(words):
    i1, raw = i, words[i]["word"]; txt = re.sub(r"[.,?!«»]", "", raw).strip()
    if i in MERGE: _, i1, txt = MERGE[i]
    if not txt or i in EXCL: i += 1; continue
    show = txt if txt in PROPER else REPL.get(txt.lower(), txt.lower())
    if _ph and (sT(i) - eT(_ph_last) > 0.45 or len(_ph) >= 3): _flush()
    if not _ph: _ph_f0 = new_f(sT(i))
    _ph.append(show); _ph_last = i1
    if re.search(r"[.?!,]$", words[i1]["word"].strip()): _flush()
    i = i1 + 1
_flush()
for a_, b_ in zip(caps, caps[1:]):
    if a_[1] > b_[0]: a_[1] = b_[0]
caps.sort(key=lambda c: c[0])
text_layer_cache = {}
for _, _, t, k in caps:
    if (t, k) not in text_layer_cache:
        lyr = text_layer([[(t, (255, 255, 255, 255))]], 54, 6, width=W); text_layer_cache[(t, k)] = lyr.crop((0, 0, W, 54 + 40 + 24))
cta_txt = "Демо-доступ — ссылка в шапке профиля"
_fz = 52
while fnt(_fz).getlength(cta_txt) > 960: _fz -= 2
cta = text_layer([[(cta_txt, YEL)]], _fz, 6)
cta_f0 = 10 ** 9; CTA_Y = 300; CTA_Y_DEMO = 70      # плашки «Демо-доступ» нет: по решению пользователя
def rcard(path, size, r=22):
    im = Image.open(path).convert("RGB").resize(size, Image.LANCZOS)
    m = Image.new("L", size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); ImageDraw.Draw(o).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, outline=(244, 238, 228, 90), width=2)
    return o


def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.size[0] - 1, im.size[1] - 1], r, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); return o


_pt = "Сидишь без работы? Есть способ"
_pz = 60
while fnt(_pz).getlength(_pt) > 960: _pz -= 2
hook_full = text_layer([[("YouTube + ИИ = ", WHITE)], [("(объясняю просто)", (255, 214, 10, 255))]], 64, 7, emojis=["\U0001F4B0", None], gap=1.15)
_gz = 54
while max(fnt(_gz).getlength("Промокоды и бесплатный доступ") + _gz * 1.2, fnt(_gz).getlength("ссылка в шапке профиля")) > 980: _gz -= 2
gift_plate = text_layer([[("Промокоды и бесплатный доступ", WHITE)], [("ссылка в шапке профиля", YEL)]], _gz, 7, emojis=["\U0001F381", None], gap=1.2)
HOOK_Y = 150
_rp = 100
while max(fnt(_rp).getlength("И БЕЗ МОНТАЖА"), 1) > 1000: _rp -= 4
red_plate = text_layer([[("БЕЗ КАМЕРЫ", (255, 56, 48, 255))], [("И БЕЗ МОНТАЖА", (255, 56, 48, 255))]], _rp, 10, gap=1.05)
unlim_plate = text_layer([[("БЕЗЛИМИТ · БЕЗ ТОКЕНОВ", YEL)]], 54, 8)
CNT0 = CNT1 = 10 ** 9                               # счётчик 1 000 000 убран по просьбе
IND0 = IND1 = 10 ** 9; B_YT = B_GPT = B_FORGE = 0
OVL = []   # центральные слова: (f0, f1, функция)
def OVL_ACTIVE(f):
    for fn, a, b in OVL:
        if a <= f < b: return (fn, a, b)
    return None                # индикатора «1·2·3» в этом рилсе нет
_hb = B[0]
bl_hook = {"f0": 0, "f1": _hb["f1"]}              # плашка на аватаре до вставок; на время окон прячется (как в рилсе 9)
HOOK_POS = (0, 70)



def decode_win(spec):
    fname, ss, spd, crop, (ww, wh), t0, t1 = spec
    f0, f1 = new_f(t0), new_f(t1); n = f1 - f0
    src = f"{CL}/{fname}"
    cs = run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=color_space", "-of", "csv=p=0", src]).stdout.strip()
    mi = "709" if cs in ("bt709", "", "unknown") else "470bg"
    cr = f"crop={crop[2]}:{crop[3]}:{crop[0]}:{crop[1]}"
    vf = (f"trim=start={ss},setpts=PTS-STARTPTS,setpts=PTS/{spd},fps={FPS},tpad=stop_mode=clone:stop_duration=2,trim=end_frame={n},setpts=PTS-STARTPTS,"
          f"zscale=filter=lanczos:matrixin={mi}:matrix=709:rangein=tv:range=tv,{cr},scale={ww}:{wh}:flags=lanczos,"
          "scale=in_range=tv:out_range=pc:in_color_matrix=bt709,format=rgb24")
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", src, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    arr = np.frombuffer(raw[: n * ww * wh * 3], np.uint8).reshape(-1, wh, ww, 3)
    return f0, f1, arr


win_data = [decode_win(sp) for sp in WINS]


def static_win(path, crop, size, t0, t1):
    im = Image.open(f"{CL}/{path}").convert("RGB").crop((crop[0], crop[1], crop[0] + crop[2], crop[1] + crop[3])).resize(size, Image.LANCZOS)
    return new_f(t0), new_f(t1), np.asarray(im, np.uint8)[None]


for sp, (f0, f1, arr) in zip(WINS, win_data):
    print(f"  окно {sp[0][-14:]:14} {f0/FPS:5.2f}-{f1/FPS:5.2f} с, кадров {len(arr)}/{f1-f0}, скорость x{sp[2]}")
WIN_BOTTOM = 445
_masks = {}


def win_mask(ww, wh, r=18):
    k = (ww, wh)
    if k not in _masks:
        m = Image.new("L", (ww, wh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, ww - 1, wh - 1], r, fill=255)
        b = Image.new("L", (ww, wh), 0); ImageDraw.Draw(b).rounded_rectangle([0, 0, ww - 1, wh - 1], r, outline=255, width=3)
        _masks[k] = (np.asarray(m, np.float32)[..., None] / 255.0, np.asarray(b, np.float32)[..., None] / 255.0)
    return _masks[k]


def active_win(f):
    for (f0, f1, arr) in win_data:
        if f0 <= f < f1: return f0, f1, arr
    return None


def draw_win(base, f):
    aw = active_win(f)
    if aw is None: return
    f0, f1, arr = aw
    i = min(f - f0, len(arr) - 1)
    ww, wh = arr.shape[2], arr.shape[1]
    al = max(0.0, min(1.0, (f - f0 + 1) / (0.12 * FPS), (f1 - f) / (0.10 * FPS)))
    m, bd_ = win_mask(ww, wh)
    x0, y0 = (W - ww) // 2, max(6, WIN_BOTTOM - wh)
    reg = base[y0:y0 + wh, x0:x0 + ww].astype(np.float32)
    win = arr[i].astype(np.float32)
    win = win * (1 - bd_ * 0.45) + 255 * bd_ * 0.45
    base[y0:y0 + wh, x0:x0 + ww] = (reg * (1 - m * al) + win * (m * al)).astype(np.uint8)


def card_alpha(f, f0, f1):
    return min(1.0, (f - f0 + 1) / (0.14 * FPS), (f1 - f) / (0.12 * FPS))


bl_watch = None
T_RUN0 = new_f(sT(7))                       # секундомер запускается на «Сначала я зайду на YouTube»
T_WAIT0 = new_f(sT(53))                     # «Немного жду»: счётчик разгоняется
T_STOP = new_f(eT(57))                      # на «И вот он» замирает ровно на 01:00.00
HUD_END = new_f(eT(63)) + 6
fw_big, fw_small = fnt(104), fnt(46)


def card_alpha(f, f0, f1):
    return min(1.0, (f - f0 + 1) / (0.14 * FPS), (f1 - f) / (0.12 * FPS))


def watch_value(f):
    if f < T_WAIT0: return max(0.0, (f - T_RUN0) / FPS)
    base = (T_WAIT0 - T_RUN0) / FPS
    if f >= T_STOP: return 60.0
    u = (f - T_WAIT0) / (T_STOP - T_WAIT0)
    return base + (60.0 - base) * u * u                      # ускорение: «немного подождали до минуты»


def draw_watch(img, f):
    return                                      # таймера в этом рилсе нет (хук другой)
    """секундомер как у конкурента: карточка над головой -> крупный счётчик в правом верхнем углу; на «И вот он» ровно 01:00.00"""
    if f >= HUD_END: return
    t = watch_value(f)
    txt = f"{int(t // 60):02d}:{int(t % 60):02d}.{int((t * 100) % 100):02d}"
    frozen = f >= T_STOP
    u = min(1.0, max(0.0, (f - T_RUN0 + 4) / (0.35 * FPS)))
    u = u * u * (3 - 2 * u)
    big, small = (440, 150), (390, 124)
    pop = 1.0 + (0.16 * max(0.0, 1 - (f - T_STOP) / (0.3 * FPS)) if frozen else 0.0)
    w_, h_ = int((big[0] + (small[0] - big[0]) * u) * pop), int((big[1] + (small[1] - big[1]) * u) * pop)
    cx_ = int(540 + (835 - 540) * u); cy_ = int(290 + (100 - 290) * u)
    al = min(1.0, (f + 1) / (0.14 * FPS)) * (1.0 if f < HUD_END - 6 else (HUD_END - f) / 6.0)
    layer = Image.new("RGBA", (w_, h_), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    col = (28, 28, 30, 238); edge = (60, 220, 110, 255) if frozen else (255, 255, 255, 90)
    d.rounded_rectangle([0, 0, w_ - 1, h_ - 1], int(h_ * 0.28), fill=col, outline=edge, width=5 if frozen else 3)
    d.text((w_ / 2, h_ / 2 + 2), txt, font=fnt(int(h_ * 0.54)), fill=(60, 220, 110, 255) if frozen else (255, 255, 255, 255), anchor="mm")
    if al < 1:
        arr = np.array(layer); arr[..., 3] = (arr[..., 3] * max(al, 0)).astype(np.uint8); layer = Image.fromarray(arr)
    img.alpha_composite(layer, (cx_ - w_ // 2, cy_ - h_ // 2))


_lpc = {}
def lime_plate(t):
    if t not in _lpc:
        _fs = 50
        while fnt(_fs).getlength(t) > 800: _fs -= 4
        f = fnt(_fs); w_ = int(f.getlength(t)) + 56; h_ = 86; im = Image.new("RGBA", (w_ + 40, h_ + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 30, w_ + 20, h_ + 30], 43, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
        d.rounded_rectangle([20, 20, w_ + 20, h_ + 20], 43, fill=(190, 255, 50, 255)); d.text((20 + w_ / 2, 20 + h_ / 2 + 3), t, font=f, fill=(10, 16, 6, 255), anchor="mm")
        _lpc[t] = im
    return _lpc[t]
_tp = {}
def top_pill():
    if "k" not in _tp:
        f = fnt(40); t = "Шпаргалка по ИИ для YouTube · Сохрани"; em = emoji_img("\U0001F516", 44); w_ = int(f.getlength(t)) + em.width + 90; h_ = 84
        im = Image.new("RGBA", (w_ + 20, h_ + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle([10, 10, w_ + 10, h_ + 10], 42, fill=(190, 255, 50, 255)); d.text((10 + 40, 10 + h_ / 2 + 2), t, font=f, fill=(10, 16, 6, 255), anchor="lm"); im.alpha_composite(em, (10 + 40 + int(f.getlength(t)) + 14, 10 + (h_ - em.height) // 2))
        _tp["k"] = im
    return _tp["k"]
_sb = {}
def step_bar(n, pop):
    k = (n, pop)
    if k not in _sb:
        S = 3; R = 46; gap = 190; x0 = (W - gap * 4) // 2; im = Image.new("RGBA", (W * S, 150 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = 75 * S
        for i in range(4):
            xa, xb = (x0 + gap * i + R) * S, (x0 + gap * (i + 1) - R) * S
            d.line([(xa, cy), (xb, cy)], fill=(190, 255, 50, 255) if (i + 1) < n or n > 5 else (70, 90, 50, 255), width=8 * S)
        for i in range(5):
            cx = (x0 + gap * i) * S; num = i + 1; r = int(R * S * (pop if num == n else 1.0))
            if num < n or n > 5: col, ring = (190, 255, 50, 255), None
            elif num == n: col, ring = (190, 255, 50, 255), (190, 255, 50, 90)
            else: col, ring = (16, 22, 14, 235), None
            if ring: d.ellipse([cx - r - 12 * S, cy - r - 12 * S, cx + r + 12 * S, cy + r + 12 * S], fill=ring)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(190, 255, 50, 255) if num <= n or n > 5 else (90, 110, 70, 255), width=5 * S)
            if num < n or n > 5:
                d.line([(cx - 20 * S, cy + 2 * S), (cx - 6 * S, cy + 16 * S), (cx + 22 * S, cy - 16 * S)], fill=(10, 16, 6, 255), width=10 * S, joint="curve")
            else:
                d.text((cx, cy + 2 * S), str(num), font=fnt(int(54 * S * (pop if num == n else 1.0))), fill=(10, 16, 6, 255) if num == n else (130, 150, 110, 255), anchor="mm")
        _sb[k] = im.resize((W, 150), Image.LANCZOS)
    return _sb[k]
_shc = {}
_ICO29 = {}
def _ico29(k):
    if k not in _ICO29:
        sz = 112
        if k == 1: im = Image.open(f"{ROOT}/исходники/рилс7/logo_youtube.jpg").convert("RGB").resize((sz, sz), Image.LANCZOS)
        elif k == 2: im = Image.open(f"{CL}/chatgpt_logo.png").convert("RGB").crop((90, 200, 420, 520)).resize((sz, sz), Image.LANCZOS)
        else: im = Image.open(f"{CL}/ИКОНКА FV").convert("RGB").crop((70, 40, 1190, 1210)).resize((sz, sz), Image.LANCZOS)
        m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sz - 1, sz - 1], 26, fill=255); o = im.convert("RGBA"); o.putalpha(m); _ICO29[k] = o
    return _ICO29[k]
ROWS = [("ЧТО ЗАЛЕТАЕТ", "YouTube"), ("ИДЕЯ И СЦЕНАРИЙ", "ChatGPT"), ("ГОТОВЫЙ РОЛИК", "Forge Vision")]
def shp_card(n, pop):
    k = (n, pop)
    if k in _shc: return _shc[k]
    w_, h_ = 960, 640; S = 1; im = Image.new("RGBA", (w_ + 40, h_ + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 40, w_ + 20, h_ + 40], 56, fill=(0, 0, 0, 170)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d.rounded_rectangle([20, 20, w_ + 20, h_ + 20], 56, fill=(14, 20, 12, 240), outline=(190, 255, 50, 255), width=4)
    d.text((70, 66), "ШПАРГАЛКА ПО ИИ", font=fnt(44), fill=(255, 255, 255, 255), anchor="lm"); d.text((w_ - 10, 66), f"{min(n, 3)}/3", font=fnt(40), fill=(190, 255, 50, 255), anchor="rm")
    for i, (lab, tool) in enumerate(ROWS):
        y0 = 120 + i * 160; act = (i + 1 == n); done = (i + 1 < n); on = (i + 1 <= n)
        sc = pop if act else 1.0
        row = Image.new("RGBA", (w_ - 60, 140), (0, 0, 0, 0)); rd = ImageDraw.Draw(row)
        rd.rounded_rectangle([0, 0, w_ - 61, 139], 34, fill=(190, 255, 50, 235) if act else ((38, 52, 28, 255) if on else (24, 30, 22, 200)), outline=(190, 255, 50, 255) if on else (70, 90, 56, 255), width=3)
        fg = (10, 16, 6, 255) if act else ((255, 255, 255, 255) if on else (120, 138, 104, 255))
        rd.text((38, 36), lab, font=fnt(34), fill=fg if act else (190, 255, 50, 255) if on else (120, 138, 104, 255), anchor="lm")
        if on:
            rd.text((38, 94), tool, font=fnt(58), fill=fg, anchor="lm"); row.alpha_composite(_ico29(i + 1), (w_ - 60 - 130, 14))
        else:
            rd.text((38, 94), "···", font=fnt(58), fill=(90, 108, 76, 255), anchor="lm")
        if sc > 1.001: row = row.resize((int(row.width * sc), int(row.height * sc)), Image.LANCZOS)
        im.alpha_composite(row, (50 - (row.width - (w_ - 60)) // 2, y0 + 10 - (row.height - 140) // 2))
        if on and done: pass
    _shc[k] = im; return im
_sb3 = {}
def step_bar3(n, pop):
    k = (n, pop)
    if k not in _sb3:
        S = 3; R = 46; gap = 270; x0 = (W - gap * 2) // 2; im = Image.new("RGBA", (W * S, 150 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); cy = 75 * S
        for i in range(2):
            xa, xb = (x0 + gap * i + R) * S, (x0 + gap * (i + 1) - R) * S
            d.line([(xa, cy), (xb, cy)], fill=(190, 255, 50, 255) if (i + 1) < n or n > 3 else (70, 90, 50, 255), width=8 * S)
        for i in range(3):
            cx = (x0 + gap * i) * S; num = i + 1; r = int(R * S * (pop if num == n else 1.0))
            if num < n or n > 3: col, ring = (190, 255, 50, 255), None
            elif num == n: col, ring = (190, 255, 50, 255), (190, 255, 50, 90)
            else: col, ring = (16, 22, 14, 235), None
            if ring: d.ellipse([cx - r - 12 * S, cy - r - 12 * S, cx + r + 12 * S, cy + r + 12 * S], fill=ring)
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=(190, 255, 50, 255) if num <= n or n > 3 else (90, 110, 70, 255), width=5 * S)
            if num < n or n > 3: d.line([(cx - 20 * S, cy + 2 * S), (cx - 6 * S, cy + 16 * S), (cx + 22 * S, cy - 16 * S)], fill=(10, 16, 6, 255), width=10 * S, joint="curve")
            else: d.text((cx, cy + 2 * S), str(num), font=fnt(int(54 * S * (pop if num == n else 1.0))), fill=(10, 16, 6, 255) if num == n else (130, 150, 110, 255), anchor="mm")
        _sb3[k] = im.resize((W, 150), Image.LANCZOS)
    return _sb3[k]
_tpl = {}
def top_plate(k):
    if k not in _tpl:
        f = fnt(44); t = "Ролик для YouTube из текста" if k == 0 else "Ролик для YouTube из текста"; em = emoji_img("\U0001F516", 46) if k else None
        w_ = int(f.getlength(t)) + 70 + (em.width + 12 if em else 0); h_ = 76
        im = Image.new("RGBA", (w_ + 30, h_ + 30), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([15, 22, w_ + 15, h_ + 22], 38, fill=(0, 0, 0, 150)); im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
        d = ImageDraw.Draw(im); d.rounded_rectangle([15, 15, w_ + 15, h_ + 15], 38, fill=(190, 255, 50, 255)); d.text((15 + 35, 15 + h_ / 2 + 2), t, font=f, fill=(10, 16, 6, 255), anchor="lm")
        if em: im.alpha_composite(em, (15 + 35 + int(f.getlength(t)) + 12, 15 + (h_ - em.height) // 2))
        _tpl[k] = im
    return _tpl[k]
def faded(im, al):
    a = np.array(im); a[..., 3] = (a[..., 3] * al).astype(np.uint8); return Image.fromarray(a)


def paste_center(img, lyr, cx, cy):
    """вставка с центром в (cx, cy); если слой шире кадра — обрезаем по бокам"""
    if lyr.size[0] > W:
        x0 = (lyr.size[0] - W) // 2; lyr = lyr.crop((x0, 0, x0 + W, lyr.size[1]))
    img.alpha_composite(lyr, (cx - lyr.size[0] // 2, cy - lyr.size[1] // 2))


GIFT_F = new_f(sT(105)) - 2          # плашка «Промокоды…» только со слова «раздают промокоды»
_hb = next(bl for bl in B if bl.get("hfname") == "income" and bl.get("hold") or (bl.get("hold") and bl.get("hfhold")))
for _c in caps:
    if _c[2] == "вот такие выплаты": _c[1] = _hb["f1"]          # субтитр держим на паузе аватара

def frame_overlay(f):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cur = next((bl for bl in B if bl["f0"] <= f < bl["f1"]), None)
    if cur is not None and cur.get("name") == "gift" and f >= GIFT_F:          # плашка подарков на аватаре
        e = (f - GIFT_F) / FPS; sc = 1 + 0.12 * (1 - min(e / 0.16, 1)) ** 2
        hh = gift_plate if sc <= 1.001 else gift_plate.resize((int(gift_plate.size[0] * sc), int(gift_plate.size[1] * sc)), Image.LANCZOS)
        img.alpha_composite(faded(hh, max(0.0, card_alpha(f, cur["f0"], cur["f1"]))), ((W - hh.size[0]) // 2, HOOK_Y))
    if cur is not None and cur.get("name") == "a1":                      # красная плашка на хуке
        e = f / FPS; sc = 1 + 0.12 * (1 - min(e / 0.16, 1)) ** 2
        hh = red_plate if sc <= 1.001 else red_plate.resize((int(red_plate.size[0] * sc), int(red_plate.size[1] * sc)), Image.LANCZOS)
        img.alpha_composite(hh, ((W - hh.size[0]) // 2, HOOK_Y))
    if cur is not None and cur.get("band") and not cur.get("hf"):
        _e0 = (f - cur["f0"]) / FPS
        
        if cur.get("lab") and _e0 >= 0.05:
            _lyr = lime_plate(cur["lab"]); _sc = 1 + 0.15 * (1 - min((_e0 - 0.05) / 0.18, 1)) ** 2
            if _sc > 1.001: _lyr = _lyr.resize((int(_lyr.size[0] * _sc), int(_lyr.size[1] * _sc)), Image.LANCZOS)
            img.alpha_composite(_lyr, ((W - _lyr.size[0]) // 2, 230))
        if cur.get("cnt"):
            _v, _wi, _lb = cur["cnt"]; _t0 = (new_f(sT(_wi)) - cur["f0"]) / FPS - 0.6; _u = min(1.0, max(0.0, (_e0 - max(_t0, 0.2)) / 0.9))
            if _e0 >= max(_t0, 0.2) - 0.05:
                _num = f"{int(_v * (1 - (1 - _u) ** 3)):,}".replace(",", " "); _ly = text_layer([[(_num, (190, 255, 50, 255))]], 120, 10, width=W); img.alpha_composite(_ly.crop((0, 0, W, 120 + 40 + 24)), (0, 1180))
                _l2 = text_layer([[(_lb.upper(), (255, 255, 255, 255))]], 56, 7, width=W); img.alpha_composite(_l2.crop((0, 0, W, 56 + 40 + 24)), (0, 1310))
        if cur.get("pill"):
            _tx, _wi, _sub = cur["pill"]; _t0 = (new_f(sT(_wi)) - cur["f0"]) / FPS - 0.2
            if _e0 >= max(_t0, 0.3):
                _lyr = lime_plate(_tx); _sc = 1 + 0.15 * (1 - min((_e0 - max(_t0, 0.3)) / 0.18, 1)) ** 2
                if _sc > 1.001: _lyr = _lyr.resize((int(_lyr.size[0] * _sc), int(_lyr.size[1] * _sc)), Image.LANCZOS)
                img.alpha_composite(_lyr, ((W - _lyr.size[0]) // 2, 1190))
                if _sub: _l2 = text_layer([[(_sub, (255, 255, 255, 255))]], 50, 7, width=W); img.alpha_composite(_l2.crop((0, 0, W, 50 + 40 + 24)), (0, 1340))
    if not (cur is not None and cur.get("name") == "gift" and f >= GIFT_F) and not (cur is not None and cur["kind"] == "demo"):
        _tp2 = top_plate(1 if f >= new_f(sT(17)) - 2 else 0); img.alpha_composite(_tp2, ((W - _tp2.size[0]) // 2, 90))
    if cur is not None and cur.get("ptext"):
        _pt, _wi = cur["ptext"][:2]; _py = cur["ptext"][2] if len(cur["ptext"]) > 2 else 300; _t0 = new_f(sT(_wi)) - 4; e = (f - _t0) / FPS
        if e >= 0 and f < cur["f1"] - 3:
            _lyr = lime_plate(_pt); _sc = 1 + 0.15 * (1 - min(e / 0.18, 1)) ** 2
            if _sc > 1.001: _lyr = _lyr.resize((int(_lyr.size[0] * _sc), int(_lyr.size[1] * _sc)), Image.LANCZOS)
            img.alpha_composite(_lyr, ((W - _lyr.size[0]) // 2, _py))
    if cur is not None and cur.get("circle"):
        c = cur["circle"]; e = (f - cur["f0"]) / FPS - c["t0"]; u = min(1.0, max(0.0, e / c["dur"]))
        if u > 0.01:
            S4 = 3; cw, ch = (c["rx"] + 14) * 2 * S4, (c["ry"] + 14) * 2 * S4; lay = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
            ImageDraw.Draw(lay).arc([14 * S4, 14 * S4, cw - 14 * S4, ch - 14 * S4], -110, -110 + 380 * u, fill=(255, 42, 34, 255), width=10 * S4)
            lay = lay.resize((cw // S4, ch // S4), Image.LANCZOS); img.alpha_composite(lay, (int(c["x"] - lay.width / 2), int(c["y"] - lay.height / 2)))
    if cur is not None and cur.get("plate"):
        img.alpha_composite(unlim_plate, ((W - unlim_plate.size[0]) // 2, 150))
    ovl = OVL_ACTIVE(f)
    if ovl is not None and cur is not None and not cur.get("full"): ovl[0](img, (f - ovl[1]) / FPS, (ovl[2] - ovl[1]) / FPS)
    if CNT0 <= f < CNT1 + 14:                                    # счётчик 0 → 1 000 000 на «миллионером»
        u = min(1.0, (f - CNT0) / max(CNT1 - CNT0, 1)); u = 1 - (1 - u) ** 3; num = f"{int(1_000_000 * u):,}".replace(",", " ")
        lay = text_layer([[(num, GREEN if u >= 0.999 else WHITE)]], 150, 12, width=W); paste_center(img, lay.crop((0, 0, W, 150 + 40 + 24)), W // 2, 400)
    if IND0 <= f < IND1:
        stage = 0 if f < B_YT else (1 if f < B_GPT else (2 if f < B_FORGE else 3)); ov = Image.new("RGBA", (330, 84), (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
        for i, xx in enumerate([58, 165, 272]):
            lit = stage > i
            dd.ellipse([xx - 36, 6, xx + 36, 78], fill=(255, 214, 10, 255) if lit else (40, 40, 44, 200), outline=(255, 255, 255, 230 if lit else 120), width=4)
            dd.text((xx, 43), str(i + 1), font=fnt(44), fill=(20, 20, 20, 255) if lit else (200, 200, 200, 255), anchor="mm")
        img.alpha_composite(ov, ((W - 330) // 2, 22))
    draw_watch(img, f)
    for f0, f1, t, k in caps:
        if f0 <= f < f1:
            e = (f - f0) / FPS; sc = 1 + 0.06 * (1 - min(e / 0.10, 1)) ** 2
            lyr = text_layer_cache[(t, k)]
            if sc > 1.001: lyr = lyr.resize((int(W * sc), int(lyr.size[1] * sc)), Image.LANCZOS)
            paste_center(img, lyr, W // 2, cy_for(f))
            break
    if f >= cta_f0:
        e = (f - cta_f0) / FPS; sc = 1 + 0.20 * (1 - min(e / 0.13, 1)) ** 2
        c = cta if sc <= 1.001 else cta.resize((int(W * sc), int(cta.size[1] * sc)), Image.LANCZOS)
        paste_center(img, c, W // 2, CTA_Y if f < next(bl for bl in B if bl["kind"] == "demo")["f0"] else CTA_Y_DEMO)
    return img


# ----------------------------------------------------------------------- 6б. моушн-графика (рисуем сами, светлый стиль)
NAVY, RED, BLUE, GRAYC, GREEN2 = (18, 28, 64, 255), (232, 49, 46, 255), (26, 92, 214, 255), (120, 130, 150, 255), (40, 170, 90, 255)
_eo = lambda u: 1 - (1 - min(max(u, 0), 1)) ** 3
def _eb(u):
    u = min(max(u, 0), 1); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2
_tc = {}
def mtext(t, sz, fill, stroke=0, sfill=(255, 255, 255, 255)):
    k = (t, sz, fill, stroke)
    if k not in _tc:
        f = fnt(sz); w = int(f.getlength(t)) + 2 * stroke + 20; h = int(sz * 1.4) + 2 * stroke
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((w // 2, h // 2), t, font=f, fill=fill, anchor="mm", stroke_width=stroke, stroke_fill=sfill)
        _tc[k] = im.crop(im.getbbox())
    return _tc[k]
def mput(img, lyr, cx, cy, sc=1.0, al=1.0):
    if al <= 0 or sc <= 0.01: return
    if abs(sc - 1) > 0.004: lyr = lyr.resize((max(1, int(lyr.size[0] * sc)), max(1, int(lyr.size[1] * sc))), Image.BICUBIC if sc > 1 else Image.LANCZOS)
    if al < 0.999:
        a = np.array(lyr); a[..., 3] = (a[..., 3] * al).astype(np.uint8); lyr = Image.fromarray(a)
    img.alpha_composite(lyr, (int(cx - lyr.size[0] / 2), int(cy - lyr.size[1] / 2)))
def mpill(t, sz, bg, fg=(255, 255, 255, 255), px=36, py=20):
    k = ("pill", t, sz, bg, px, py)
    if k not in _tc:
        f = fnt(sz); w = int(f.getlength(t)) + 2 * px; h = int(sz) + 2 * py
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle([0, 0, w - 1, h - 1], h // 2, fill=bg); d.text((w // 2, h // 2 + 2), t, font=f, fill=fg, anchor="mm")
        _tc[k] = im
    return _tc[k]
_rng = np.random.default_rng(18)
_bgb = np.zeros((H, W, 3), np.float32); _yy = np.linspace(0, 1, H)[:, None]
_bgb[:] = (np.array([243, 246, 251]) * (1 - _yy[..., None]) + np.array([232, 238, 248]) * _yy[..., None])
_bub = Image.new("RGBA", (W, H * 2), (0, 0, 0, 0)); _bd2 = ImageDraw.Draw(_bub)
for _ in range(34):
    x, y, r = _rng.uniform(0, W), _rng.uniform(0, H * 2), _rng.uniform(14, 70); c = (120, 160, 235) if _rng.random() < .7 else (235, 120, 120)
    _bd2.ellipse([x - r, y - r, x + r, y + r], fill=c + (26,), outline=c + (55,), width=2)
_bub = _bub.filter(ImageFilter.GaussianBlur(1.2)); _bg0 = Image.fromarray(_bgb.astype(np.uint8)).convert("RGBA")
def light_bg(f):
    im = _bg0.copy(); off = int((f * 1.6) % H); im.alpha_composite(_bub.crop((0, off, W, off + H))); return im
def mug(t):
    im = Image.new("RGBA", (520, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([60, 210, 380, 520], 70, fill=(255, 255, 255, 255), outline=NAVY, width=14)
    d.arc([330, 270, 480, 440], 270, 90, fill=NAVY, width=14)
    d.rounded_rectangle([60, 210, 380, 250], 20, fill=(120, 70, 40, 255))
    for k in range(3):                                                  # пар
        x0 = 130 + k * 85
        pts = [(x0 + 22 * np.sin(t * 4 + k + yy * 0.045), 190 - yy) for yy in range(0, 150, 6)]
        a = int(190 * min(1.0, 0.5 + 0.5 * np.sin(t * 2 + k)))
        d.line(pts, fill=(120, 140, 190, a), width=12, joint="curve")
    return im
def scene_tea(img, t, d):
    mput(img, mtext("ПОКА ТЫ ПЬЁШЬ ЧАЙ", 84, NAVY), 540, 330, _eb(t / 0.35))
    mput(img, mug(t), 540, 800, _eb((t - 0.1) / 0.4))
    prog = _eo(t / max(d * 0.9, 0.1)); box = Image.new("RGBA", (820, 150), (0, 0, 0, 0)); bd_ = ImageDraw.Draw(box)
    bd_.rounded_rectangle([0, 0, 819, 149], 40, fill=(255, 255, 255, 255), outline=NAVY, width=6)
    bd_.rounded_rectangle([30, 90, 790, 118], 14, fill=(215, 222, 238, 255)); bd_.rounded_rectangle([30, 90, 30 + max(24, int(760 * prog)), 118], 14, fill=BLUE)
    bd_.text((410, 45), f"Ролик собирается · {int(prog * 100)}%", font=fnt(40), fill=NAVY, anchor="mm")
    mput(img, box, 540, 1250, _eb((t - 0.35) / 0.4))
    mput(img, mtext("СОФТ СОБИРАЕТ САМ", 70, RED), 540, 1470, _eb((t - 0.6) / 0.4))
def scene_upload(img, t, d):
    s_ = d / 2.4
    mput(img, mpill("YouTube", 70, RED, px=60, py=26), 540, 300, _eb(t / 0.3))
    btn = mpill("+  Создать", 64, NAVY, px=56, py=26); mput(img, btn, 540, 560, _eb((t - 0.1) / 0.3) * (1 + 0.06 * max(0, 1 - abs(t - 0.5 * s_) / 0.12)))
    u = _eb((t - 0.5 * s_) / 0.35)
    if t > 0.5 * s_:
        card = Image.new("RGBA", (760, 500), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
        cd.rounded_rectangle([0, 0, 759, 499], 40, fill=(255, 255, 255, 255), outline=(200, 208, 225, 255), width=4)
        items = ["Загрузить видео", "Создать Short", "Прямой эфир"]
        for k, tx in enumerate(items):
            sel = k == 0 and t > 0.8 * s_
            if sel: cd.rounded_rectangle([20, 24 + k * 150, 740, 24 + k * 150 + 120], 28, fill=(255, 236, 235, 255))
            cd.text((70, 84 + k * 150), tx, font=fnt(50), fill=RED if sel else NAVY, anchor="lm")
        mput(img, card, 540, 960, u)
    if t > 1.0 * s_:
        p = _eo((t - 1.0 * s_) / max(0.9 * s_, 0.1)); w_ = int(760 * p)
        bar = Image.new("RGBA", (760, 40), (0, 0, 0, 0)); bdd = ImageDraw.Draw(bar)
        bdd.rounded_rectangle([0, 0, 759, 39], 20, fill=(215, 222, 238, 255)); bdd.rounded_rectangle([0, 0, max(30, w_), 39], 20, fill=GREEN2 if p >= 1 else BLUE)
        mput(img, bar, 540, 1390, _eb((t - 1.0 * s_) / 0.3))
        mput(img, mtext("Готово — видео на канале" if p >= 1 else f"Загрузка {int(p * 100)}%", 62, GREEN2 if p >= 1 else NAVY), 540, 1480, 1.0)
# ----------------------------------------------------------------------- 6в. экранные сцены по скриншотам (камера, курсор macOS, набор текста)
import glob as _g19
def _sm(u): u = min(max(u, 0.0), 1.0); return u * u * (3 - 2 * u)
def _lerp(a, b, u): return a + (b - a) * u
def keyval(keys, t):
    """keys: [(t, v1, v2, ...)] -> значения со сглаживанием между ключами"""
    if t <= keys[0][0]: return keys[0][1:]
    for k0, k1 in zip(keys, keys[1:]):
        if t <= k1[0]:
            u = _sm((t - k0[0]) / max(k1[0] - k0[0], 1e-6)); return tuple(_lerp(a, b, u) for a, b in zip(k0[1:], k1[1:]))
    return keys[-1][1:]
def load19(n): return Image.open(f"{CL}/{n}").convert("RGB")
class Src:
    def __init__(self, im):
        self.w, self.h = im.size; self.bs = 1080 / self.w; self.k = self.bs * 1.6
        self.big = np.asarray(im.resize((max(1, int(self.w * self.k)), max(1, int(self.h * self.k))), Image.LANCZOS))
        sc = max(W / self.w, H / self.h); bg = im.resize((int(self.w * sc) + 2, int(self.h * sc) + 2))
        x0, y0 = (bg.width - W) // 2, (bg.height - H) // 2
        self.bg = (np.asarray(bg.crop((x0, y0, x0 + W, y0 + H)).filter(ImageFilter.GaussianBlur(40))).astype(np.float32) * 0.35)
        self.mask = np.full(self.big.shape[:2], 255, np.uint8)
    def T(self, sx, sy, cx, cy, Z): return 540 + (sx - cx) * self.bs * Z, 960 + (sy - cy) * self.bs * Z
    def render(self, cx, cy, Z):
        zz = Z / 1.6; M = np.float32([[zz, 0, 540 - cx * self.k * zz], [0, zz, 960 - cy * self.k * zz]])
        fg = cv2.warpAffine(self.big, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        a = cv2.warpAffine(self.mask, M, (W, H), flags=cv2.INTER_LINEAR)[..., None].astype(np.float32) / 255.0
        return Image.fromarray((fg * a + self.bg * (1 - a)).astype(np.uint8)).convert("RGBA")
def _mk_cursor():
    s = 4; im = Image.new("RGBA", (70 * s, 70 * s), (0, 0, 0, 0))
    pts = [(6, 3), (6, 43), (16, 34), (23, 49), (31, 45), (24, 31), (38, 31)]
    pts = [(x * s, y * s) for x, y in pts]; sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).polygon([(x + 5 * s, y + 6 * s) for x, y in pts], fill=(0, 0, 0, 110)); sh = sh.filter(ImageFilter.GaussianBlur(5 * s)); im.alpha_composite(sh)
    d = ImageDraw.Draw(im); d.polygon(pts, fill=(255, 255, 255, 255)); d.line(pts + [pts[0]], fill=(0, 0, 0, 255), width=3 * s, joint="curve")
    return im.resize((int(70 * 1.4), int(70 * 1.4)), Image.LANCZOS)
CURSOR = _mk_cursor()
def draw_cursor(img, x, y, press=0.0):
    c = CURSOR if press < 0.01 else CURSOR.resize((int(CURSOR.width * (1 - 0.12 * press)), int(CURSOR.height * (1 - 0.12 * press))), Image.LANCZOS)
    img.alpha_composite(c, (int(x - 6 * 1.4), int(y - 3 * 1.4)))
def click_ring(img, x, y, dt, col=(255, 255, 255)):
    if dt < 0 or dt > 0.5: return
    u = dt / 0.5; r = int(18 + 70 * _sm(u)); a = int(200 * (1 - u))
    ov = Image.new("RGBA", (r * 2 + 8, r * 2 + 8), (0, 0, 0, 0)); ImageDraw.Draw(ov).ellipse([4, 4, r * 2 + 4, r * 2 + 4], outline=col + (a,), width=7)
    img.alpha_composite(ov, (int(x - r - 4), int(y - r - 4)))
def hl_rect(img, S, rect, cx, cy, Z, col=(255, 70, 60), al=1.0, pad=8, width=7, fill=None):
    x0, y0 = S.T(rect[0] - pad, rect[1] - pad, cx, cy, Z); x1, y1 = S.T(rect[2] + pad, rect[3] + pad, cx, cy, Z)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    if fill: d.rounded_rectangle([x0, y0, x1, y1], 22, fill=fill + (int(70 * al),))
    d.rounded_rectangle([x0, y0, x1, y1], 22, outline=col + (int(255 * al),), width=width); img.alpha_composite(ov)
FM2 = f"{ROOT}/assets/fonts/Manrope_600SemiBold.ttf"; FM3 = f"{ROOT}/assets/fonts/Manrope_800ExtraBold.ttf"
def f2(sz): return ImageFont.truetype(FM2, sz)
def wrap(text, font, width):
    out = []
    for para in text.split("\n"):
        line = ""
        for wd in para.split(" "):
            tt = (line + " " + wd).strip()
            if font.getlength(tt) <= width: line = tt
            else: out.append(line); line = wd
        out.append(line)
    return out

# --- YouTube: наезд на число просмотров
S_YT = Src(load19("Screenshot_20261129_195651_com.google.android.youtube.jpg").crop((0, 60, 1720, 1560)))
YT_VIEWS = (10, 1038, 285, 1082)
def scene_yt(img, t, d):
    cx, cy, Z = keyval([(0, 860, 740, 1.0), (0.5, 860, 740, 1.0), (1.9, 150, 1062, 3.3)], t)
    img.paste(S_YT.render(cx, cy, Z), (0, 0))
    px, py = keyval([(0, 1600, 520), (0.25, 1600, 520), (1.8, 150, 1062)], t); px, py = S_YT.T(px, py, cx, cy, Z)
    th = 0.62 * d
    if t > th: hl_rect(img, S_YT, YT_VIEWS, cx, cy, Z, al=min(1, (t - th) / 0.18) * (0.75 + 0.25 * np.sin(t * 9)), fill=(255, 70, 60))
    click_ring(img, px, py, t - th)
    draw_cursor(img, px, py, press=1.0 if 0 < t - th < 0.15 else 0.0)
# --- старая запись: сколько платит YouTube за миллион (кадр)
subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "1.5", "-i", f"{CL}/СКОЛЬКО ЮТУБ ПЛАТИТ", "-frames:v", "1", f"{OUT}/_payout.png"], check=True)
S_PAY = Src(Image.open(f"{OUT}/_payout.png").convert("RGB"))
PAY_LINE = (212, 476, 720, 520)
def scene_pay(img, t, d):
    cx, cy, Z = keyval([(0, 360, 640, 1.0), (0.4, 360, 640, 1.0), (1.4, 470, 505, 1.5)], t)
    img.paste(S_PAY.render(cx, cy, Z), (0, 0))
    th = 0.45 * d; px, py = keyval([(0, 640, 280), (0.3, 640, 280), (1.3, 340, 505)], t); px, py = S_PAY.T(px, py, cx, cy, Z)
    if t > th: hl_rect(img, S_PAY, PAY_LINE, cx, cy, Z, col=(255, 200, 40), al=min(1, (t - th) / 0.2), fill=(255, 200, 40))
    click_ring(img, px, py, t - th); draw_cursor(img, px, py, 1.0 if 0 < t - th < 0.15 else 0.0)

# --- ChatGPT: ввод промпта и ответ
GPT = load19("Screenshot_20261129_195801_com.openai.chatgpt.jpg"); S_GPT = Src(GPT)
GPT_FIELD = (952, 1489, 2103, 1573)
PROMPT = "Напиши сценарий для вирусного минутного шортса на ютуб\nтема шортса: что если Земля внезапно остановится (мульт)\nсделай ролик динамичным"
REPLY = ("Представь: ты спокойно идёшь по улице, и вдруг Земля останавливается. Всего на пять секунд.\n"
         "Но есть одна проблема…\n"
         "Земля вращается со скоростью около 1670 километров в час. И если она внезапно остановится, всё, что не прикреплено к поверхности, продолжит двигаться по инерции.\n"
         "Машины превратятся в неуправляемые снаряды. Здания начнут разрушаться, а океаны обрушатся на сушу гигантскими волнами.")
def scene_gpt(img, t, d):
    ts = 4.9 / d if d < 4.9 else 1.0; t = t * ts
    TYPE0, TYPE1, SEND, ANS0, ANS1, SEL, COPY = 0.9, 2.3, 2.5, 2.7, 3.7, 3.85, 4.35
    if t < SEND + 0.25:
        cx, cy, Z = 1600, 1470, 2.1
        img.paste(S_GPT.render(cx, cy, Z), (0, 0))
        px, py = keyval([(0, 1900, 900), (0.35, 1900, 900), (0.8, 1500, 1531), (TYPE1, 1500, 1531), (SEND - 0.05, 2120, 1531)], t); fx, fy = S_GPT.T(px, py, cx, cy, Z)
        fcx, fcy = S_GPT.T(1527, 1531, cx, cy, Z)
        if t > TYPE0:
            n = int(len(PROMPT) * min(1, (t - TYPE0) / (TYPE1 - TYPE0))); txt = PROMPT[:n]
            font = f2(36); lines = wrap(txt + "▏", font, 880); hh = 70 + 50 * len(lines)
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(ov); by = fcy + 55
            dd.rounded_rectangle([40, by - hh, 1040, by], 44, fill=(48, 48, 48, 255))
            for i, ln in enumerate(lines): dd.text((90, by - hh + 38 + 50 * i), ln, font=font, fill=(240, 240, 240, 255))
            dd.ellipse([930, by - 78, 1010, by - 6], fill=(255, 255, 255, 255) if t > TYPE1 - 0.1 else (90, 90, 90, 255))
            img.alpha_composite(ov)
        click_ring(img, fx, fy, t - 0.8); click_ring(img, fx, fy, t - SEND)
        draw_cursor(img, fx, fy, 1.0 if (0 < t - 0.8 < 0.15 or 0 < t - SEND < 0.15) else 0.0)
    else:
        img.paste(Image.new("RGB", (W, H), (13, 13, 13)), (0, 0)); dd = ImageDraw.Draw(img)
        dd.text((540, 120), "ChatGPT", font=f2(46), fill=(235, 235, 235, 255), anchor="mm")
        fp = f2(34); pl = wrap(PROMPT, fp, 780); bh = 60 + 46 * len(pl)
        dd.rounded_rectangle([140, 220, 1030, 220 + bh], 40, fill=(48, 48, 48, 255))
        for i, ln in enumerate(pl): dd.text((180, 220 + 34 + 46 * i), ln, font=fp, fill=(240, 240, 240, 255))
        fa = f2(36); al = wrap(REPLY, fa, 900); n = int(len(REPLY) * min(1, max(0, (t - ANS0) / (ANS1 - ANS0)))); shown = REPLY[:n]
        y0 = 220 + bh + 70; cnt = 0; ys = []
        for i, ln in enumerate(al):
            if cnt >= n: break
            part = ln[:max(0, n - cnt)]; cnt += len(ln) + 1
            if t >= SEL: dd.rounded_rectangle([60, y0 + 54 * i - 4, 60 + fa.getlength(ln) + 10, y0 + 54 * i + 46], 8, fill=(37, 99, 235, 255))
            dd.text((64, y0 + 54 * i), part, font=fa, fill=(245, 245, 245, 255)); ys.append(y0 + 54 * i)
        yb = (ys[-1] + 90) if ys else y0
        if t > ANS1:
            for k, xx in enumerate([80, 190, 300]):
                dd.rounded_rectangle([xx, yb, xx + 80, yb + 70], 18, outline=(120, 120, 120, 255), width=4)
            dd.rounded_rectangle([96, yb + 14, 128, yb + 46], 6, outline=(235, 235, 235, 255), width=4); dd.rounded_rectangle([108, yb + 24, 140, yb + 56], 6, outline=(235, 235, 235, 255), width=4)
            px, py = keyval([(ANS1, 900, yb + 400), (COPY - 0.1, 120, yb + 35)], t)
            click_ring(img, 120, yb + 35, t - COPY); draw_cursor(img, px, py, 1.0 if 0 < t - COPY < 0.15 else 0.0)
            if t > COPY: 
                tp = mpill("Скопировано", 44, (34, 160, 90, 255), px=44, py=18); img.alpha_composite(tp, (540 - tp.width // 2, 1250))

# --- Forge Vision: вставка текста, формат, стиль, создание, прогресс
def crop_sheet(path, box): return load19(path).crop(box)
TG1 = load19("Screenshot_20261129_200025_org.telegram.messenger.jpg")
SX0 = 635   # сдвиг колонки Telegram (ширина 1190 = вся форма)
FORGE_TEXT = open(f"{CL}/forge_text.txt", encoding="utf-8").read().strip()
FIELD_BG = tuple(int(v) for v in np.asarray(TG1)[760:770, 700:710].reshape(-1, 3).mean(0))
def tg_variant(paste=False, fmt=False):
    im = TG1.copy(); d = ImageDraw.Draw(im)
    if paste:
        d.rectangle([660, 722, 1800, 940], fill=FIELD_BG)
        ft = f2(30); lines = wrap(FORGE_TEXT, ft, 1090)[:5]
        for i, ln in enumerate(lines): d.text((665, 730 + 44 * i), ln, font=ft, fill=(230, 230, 230))
        d.rectangle([1150, 968, 1819, 1006], fill=tuple(int(v) for v in np.asarray(TG1)[1010:1015, 700:705].reshape(-1, 3).mean(0)))
        cf = f2(26); s = f"{len(FORGE_TEXT)} / 8000 · сценарий на 100 фото ≈ ролик на 7–8 минут"; d.text((1819, 986), s, font=cf, fill=(165, 165, 165), anchor="rm")
    if fmt:
        bgc = tuple(int(v) for v in np.asarray(TG1)[1120:1125, 700:705].reshape(-1, 3).mean(0))
        d.rectangle([630, 1090, 860, 1165], fill=FIELD_BG); d.rounded_rectangle([637, 1097, 855, 1158], 22, fill=(36, 36, 40), outline=(60, 60, 64), width=2)
        d.text((746, 1128), "16:9 YouTube", font=f2(30), fill=(200, 200, 200), anchor="mm")
        d.rounded_rectangle([871, 1097, 1060, 1158], 22, fill=(36, 36, 40), outline=(232, 190, 90), width=3); d.text((965, 1128), "9:16 Shorts", font=f2(30), fill=(240, 200, 100), anchor="mm")
    return im.crop((SX0, 0, 1825, 1600))
S_F0, S_F1, S_F2 = Src(tg_variant()), Src(tg_variant(paste=True)), Src(tg_variant(paste=True, fmt=True))
def scene_forge(img, t, d):
    ts = 3.6 / d if d < 3.6 else 1.0; t = t * ts
    PASTE, FMT = 1.2, 2.3
    S = S_F2 if t > FMT + 0.12 else (S_F1 if t > PASTE + 0.15 else S_F0)
    cx, cy, Z = keyval([(0, 595, 800, 1.0), (3.6, 595, 800, 1.0)], t)
    img.paste(S.render(cx, cy, Z), (0, 0))
    px, py = keyval([(0, 1100, 1300), (0.2, 1100, 1300), (0.8, 700, 820), (PASTE + 0.3, 700, 820), (FMT - 0.1, 345, 1128)], t); px, py = S.T(px, py, cx, cy, Z)
    if 0.7 < t < PASTE + 0.3:
        tp = mpill("Вставить", 36, (60, 60, 64, 255), px=34, py=14); img.alpha_composite(tp, (int(px - 40), int(py - 110)))
    click_ring(img, px, py, t - 0.85); click_ring(img, px, py, t - FMT)
    draw_cursor(img, px, py, 1.0 if (0 < t - 0.85 < 0.15 or 0 < t - FMT < 0.15) else 0.0)
SG = load19("style_grid.jpg").crop((SX0, 0, 1825, 1600)); S_SG = Src(SG)
STYLE_TILE = (1039 - SX0, 794, 1419 - SX0, 1061); BTN = (639 - SX0, 1478, 1819 - SX0, 1576)
def scene_style(img, t, d):
    ts = 2.9 / d if d < 2.9 else 1.0; t = t * ts
    cx, cy, Z = keyval([(0, 595, 800, 1.0), (2.9, 595, 800, 1.0)], t)
    img.paste(S_SG.render(cx, cy, Z), (0, 0))
    px, py = keyval([(0, 1100, 500), (0.2, 1100, 500), (0.9, 610, 920), (1.6, 610, 920), (2.0, 610, 1530)], t); px, py = S_SG.T(px, py, cx, cy, Z)
    if t > 1.0: hl_rect(img, S_SG, STYLE_TILE, cx, cy, Z, col=(232, 190, 90), al=min(1, (t - 1.0) / 0.2), pad=6, width=9)
    if t > 2.15:
        x0, y0 = S_SG.T(BTN[0], BTN[1], cx, cy, Z); x1, y1 = S_SG.T(BTN[2], BTN[3], cx, cy, Z)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).rounded_rectangle([x0, y0, x1, y1], 30, fill=(255, 255, 255, int(120 * max(0, 1 - (t - 2.15) / 0.3)))); img.alpha_composite(ov)
    click_ring(img, px, py, t - 0.95); click_ring(img, px, py, t - 2.1)
    draw_cursor(img, px, py, 1.0 if (0 < t - 0.95 < 0.15 or 0 < t - 2.1 < 0.15) else 0.0)
TG2 = load19("Screenshot_20261129_200047_org.telegram.messenger.jpg")
S_PRG = Src(TG2.crop((SX0, 880, 1825, 1600)))
PRG_BAR = (639 - SX0, 1483 - 880, 1819 - SX0, 1576 - 880)
def scene_progress(img, t, d):
    cx, cy, Z = keyval([(0, 595, 360, 1.0), (2.0, 595, 360, 1.0)], t)
    img.paste(S_PRG.render(cx, cy, Z), (0, 0))
    x0, y0 = S_PRG.T(PRG_BAR[0], PRG_BAR[1], cx, cy, Z); x1, y1 = S_PRG.T(PRG_BAR[2], PRG_BAR[3], cx, cy, Z)
    pc = 4 + 12 * _sm(t / max(d, 0.1)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
    dd.rounded_rectangle([x0, y0, x1, y1], int((y1 - y0) * 0.3), fill=(40, 40, 44, 255))
    dd.rounded_rectangle([x0, y0, x0 + max(26, (x1 - x0) * pc / 100), y1], int((y1 - y0) * 0.3), fill=(220, 175, 80, 255))
    dd.text(((x0 + x1) / 2, (y0 + y1) / 2), f"Разбиваю текст на сцены · {int(pc)}%", font=f2(int(30 * Z * S_PRG.bs * 1.1)), fill=(245, 245, 245, 255), anchor="mm"); img.alpha_composite(ov)

# --- команда: иконки профессий
def icon_img(kind, size=240):
    s = 4; im = Image.new("RGBA", (size * s, size * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = size * s // 2; R = size * s * 0.46
    d.ellipse([c - R, c - R, c + R, c + R], fill=(255, 255, 255, 255), outline=(26, 92, 214, 255), width=10 * s // 2)
    N, B_, RD = (18, 28, 64, 255), (26, 92, 214, 255), (232, 49, 46, 255)
    if kind == "artist":
        d.ellipse([c - R * .55, c - R * .45, c + R * .55, c + R * .5], fill=(250, 235, 210, 255), outline=N, width=6 * s // 2)
        for (dx, dy, col) in [(-.25, -.1, RD), (0, -.25, B_), (.25, -.05, (240, 190, 40, 255)), (-.05, .15, (40, 170, 90, 255))]:
            d.ellipse([c + R * dx - R * .09, c + R * dy - R * .09, c + R * dx + R * .09, c + R * dy + R * .09], fill=col)
    elif kind == "anim":
        d.rectangle([c - R * .5, c - R * .2, c + R * .5, c + R * .45], fill=N); d.polygon([(c - R * .5, c - R * .2), (c - R * .35, c - R * .5), (c + R * .5, c - R * .3), (c + R * .5, c - R * .2)], fill=RD)
        d.polygon([(c - R * .1, c + R * .0), (c - R * .1, c + R * .3), (c + R * .2, c + R * .15)], fill=(255, 255, 255, 255))
    elif kind == "voice":
        d.rounded_rectangle([c - R * .17, c - R * .5, c + R * .17, c + R * .1], 30 * s // 2, fill=N); d.arc([c - R * .35, c - R * .25, c + R * .35, c + R * .35], 0, 180, fill=N, width=10 * s // 2)
        d.line([c, c + R * .35, c, c + R * .5], fill=N, width=10 * s // 2); d.line([c - R * .2, c + R * .5, c + R * .2, c + R * .5], fill=N, width=10 * s // 2)
    else:
        d.ellipse([c - R * .5, c + R * .05, c - R * .15, c + R * .4], outline=N, width=10 * s // 2); d.ellipse([c + R * .15, c + R * .05, c + R * .5, c + R * .4], outline=N, width=10 * s // 2)
        d.line([c - R * .3, c + R * .05, c + R * .35, c - R * .45], fill=RD, width=10 * s // 2); d.line([c + R * .3, c + R * .05, c - R * .35, c - R * .45], fill=B_, width=10 * s // 2)
    return im.resize((size, size), Image.LANCZOS)
TEAM = [("художник", "artist"), ("аниматор", "anim"), ("диктор", "voice"), ("монтажёр", "edit")]
TEAM_IMG = [icon_img(k) for _, k in TEAM]
TEAM_T = [0.2, 1.1, 2.0, 2.9]
def scene_team(img, t, d):
    mput(img, mtext("ВМЕСТО ТЕБЯ РАБОТАЕТ", 70, NAVY), 540, 260, _eb(t / 0.3)); mput(img, mtext("ЦЕЛАЯ КОМАНДА", 96, RED), 540, 390, _eb((t - 0.1) / 0.3))
    pos = [(300, 800), (780, 800), (300, 1250), (780, 1250)]
    for i, ((lab, _), (px, py)) in enumerate(zip(TEAM, pos)):
        u = _eb((t - TEAM_T[i]) / 0.4)
        if t > TEAM_T[i]: mput(img, TEAM_IMG[i], px, py, u * 1.2); mput(img, mtext(lab.upper(), 52, NAVY), px, py + 210, u)

# --- загрузка на YouTube и график просмотров
def scene_up(img, t, d):
    split = 0.5 * d
    if t < split: scene_upload(img, t, split); return
    t2 = t - split; d2 = d - split
    mput(img, mtext("ПРОСМОТРЫ", 90, NAVY), 540, 330, _eb(t2 / 0.3)); card = Image.new("RGBA", (900, 760), (0, 0, 0, 0)); cd = ImageDraw.Draw(card)
    cd.rounded_rectangle([0, 0, 899, 759], 44, fill=(255, 255, 255, 255), outline=(200, 208, 225, 255), width=4)
    for k in range(4): cd.line([60, 120 + k * 150, 840, 120 + k * 150], fill=(230, 234, 244, 255), width=3)
    pts = [(60 + i * 62, 650 - (30 + 480 * (i / 12) ** 1.5 + 22 * np.sin(i * 1.7))) for i in range(13)]
    u = _sm(t2 / max(d2 * 0.85, 0.1)); n = max(2, int(len(pts) * u)); seg = pts[:n]
    cd.line(seg, fill=BLUE, width=12, joint="curve")
    for (x, y) in seg[-1:]: cd.ellipse([x - 20, y - 20, x + 20, y + 20], fill=RED, outline=(255, 255, 255, 255), width=6)
    mput(img, card, 540, 880, _eb((t2 - 0.1) / 0.35))
    if u >= 0.95: mput(img, mtext("РАСТУТ КАЖДЫЙ ДЕНЬ", 64, RED), 540, 1420, _eb((t2 - d2 * 0.85) / 0.3))
MOTION = {"yt": scene_yt, "pay": scene_pay, "gpt": scene_gpt, "forge": scene_forge, "style": scene_style, "progress": scene_progress, "team": scene_team, "up": scene_up, "tea": scene_tea, "upload": scene_upload}



# --- YouTube Studio целиком: общий вид, наезд на доход / просмотры, подсветка, курсор по графику
S_ST = Src(Image.open(f"{CL}/file_0000000068108210922338a6a987a773.png").convert("RGB"))
ST_REV = (1090, 372, 1380, 495); ST_VIEWS = (283, 372, 560, 495); ST_GRAPH = (300, 560, 1290, 760)
def scene_studio(img, t, d, mode):
    cx, cy, Z = 836, 470, 1.0; img.paste(S_ST.render(cx, cy, Z), (0, 0))
    if mode == "rev":
        ex, ey, rx, ry = 1235, 433, 200, 90; a0, a1 = 0.18 * d, 0.85 * d; u = _sm((t - a0) / max(a1 - a0, 1e-6))
        ang = -np.pi / 2 + 2.05 * np.pi * u; pts = [S_ST.T(ex + rx * np.cos(th), ey + ry * np.sin(th), cx, cy, Z) for th in np.linspace(-np.pi / 2, ang, max(2, int(60 * u) + 2))]
        if u > 0.01:
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).line(pts, fill=(255, 70, 60, 235), width=9, joint="curve"); img.alpha_composite(ov)
        sx, sy = keyval([(0, 1500, 900), (a0, 1500, 900)], t); px, py = (S_ST.T(sx, sy, cx, cy, Z) if t < a0 else pts[-1])
        if t < a0: px, py = S_ST.T(*keyval([(0, 1500, 900), (a0, ex, ey - ry)], t), cx, cy, Z)
    else:
        u = _sm((t - 0.15 * d) / max(0.7 * d, 0.1)); xs = [330 + 900 * k / 40 for k in range(41)]; n = max(2, int(41 * u))
        pts = [S_ST.T(x, 700 - 150 * (k / 40) + 18 * np.sin(k * 0.9), cx, cy, Z) for k, x in enumerate(xs[:n])]
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).line(pts, fill=(255, 70, 60, 235), width=8, joint="curve"); img.alpha_composite(ov); px, py = pts[-1]
    draw_cursor(img, px, py)
def scene_studio_rev(img, t, d): scene_studio(img, t, d, "rev")
def scene_studio_views(img, t, d): scene_studio(img, t, d, "views")
MOTION.update({"studio_rev": scene_studio_rev, "studio_views": scene_studio_views})

# --- «Команда»: дорогой тёмный моушн с золотом, анимированные линейные иконки, звуковые эффекты
GOLD_A, GOLD_B = (190, 255, 50), (98, 190, 14)
_tb = _lb if "_lb" in globals() else B[0]
T2 = [0.5, 1.0, 1.5, 2.0]
def _gradimg(w, h, c0=GOLD_A, c1=GOLD_B):
    g = np.linspace(0, 1, h)[:, None, None]; a = (np.array(c0) * (1 - g) + np.array(c1) * g).astype(np.uint8)
    return Image.fromarray(np.repeat(a, w, axis=1)).convert("RGBA")
def icon_gold(kind, t, size=250):
    s = 3; N = size * s; im = Image.new("L", (N, N), 0); d = ImageDraw.Draw(im); w = 9 * s; k = N / 240.0
    P = lambda *xy: [v * k for v in xy]
    if kind == "artist":
        d.ellipse(P(26, 48, 200, 192), outline=255, width=w); d.ellipse(P(138, 128, 186, 178), fill=0)
        d.arc(P(138, 128, 186, 178), 0, 360, fill=255, width=w // 2)
        for i, (x, y) in enumerate([(70, 104), (104, 76), (142, 86), (66, 150)]):
            if t * 5 > i: d.ellipse(P(x - 13, y - 13, x + 13, y + 13), fill=255)
        d.line(P(160, 172, 222, 38), fill=255, width=int(13 * k)); d.polygon(P(150, 190, 160, 172, 176, 180, 164, 200), fill=255)
    elif kind == "anim":
        d.rounded_rectangle(P(24, 46, 216, 194), int(18 * k), outline=255, width=w)
        for yy in range(66, 180, 30):
            d.rectangle(P(36, yy, 52, yy + 14), fill=255); d.rectangle(P(188, yy, 204, yy + 14), fill=255)
        p = 1 + 0.10 * np.sin(t * 7); cx, cy = 120, 120
        d.polygon(P(cx - 24 * p, cy - 34 * p, cx - 24 * p, cy + 34 * p, cx + 34 * p, cy), fill=255)
    elif kind == "voice":
        d.rounded_rectangle(P(92, 28, 148, 128), int(28 * k), outline=255, width=w)
        d.arc(P(66, 78, 174, 176), 20, 160, fill=255, width=w); d.line(P(120, 176, 120, 208), fill=255, width=w); d.line(P(88, 208, 152, 208), fill=255, width=w)
        for j in range(2):
            R = 104 + 26 * j + 8 * np.sin(t * 8 + j); a = int(255 * (0.9 - 0.3 * j))
            d.arc(P(120 - R, 80 - R, 120 + R, 80 + R), 155, 205, fill=a, width=w // 2 + 2); d.arc(P(120 - R, 80 - R, 120 + R, 80 + R), -25, 25, fill=a, width=w // 2 + 2)
    elif kind == "eye":
        d.arc(P(20, 40, 220, 200), 200, 340, fill=255, width=w); d.arc(P(20, 40, 220, 200), 20, 160, fill=255, width=w)
        r = 34 + 6 * np.sin(t * 6); d.ellipse(P(120 - r, 120 - r, 120 + r, 120 + r), outline=255, width=w); d.ellipse(P(108, 108, 132, 132), fill=255)
    else:
        for (x0, x1, y0) in [(26, 104, 56), (112, 214, 56), (46, 140, 112), (148, 206, 112)]:
            d.rounded_rectangle(P(x0, y0, x1, y0 + 42), int(10 * k), outline=255, width=int(7 * k))
        d.line(P(26, 176, 214, 176), fill=255, width=int(5 * k))
        x = 40 + 160 * ((t * 0.55) % 1); d.line(P(x, 34, x, 190), fill=255, width=int(7 * k)); d.polygon(P(x - 11, 28, x + 11, 28, x, 46), fill=255)
    m = im.resize((size, size), Image.LANCZOS); g = _gradimg(size, size); g.putalpha(m); return g
CW, CH = 470, 520
def _card_body(label):
    pad = 70; W_, H_ = CW + 2 * pad, CH + 2 * pad
    glow = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); ImageDraw.Draw(glow).rounded_rectangle([pad - 6, pad - 6, pad + CW + 6, pad + CH + 6], 56, fill=(232, 180, 70, 120)); glow = glow.filter(ImageFilter.GaussianBlur(26))
    body = Image.new("RGBA", (CW, CH), (0, 0, 0, 0)); m = Image.new("L", (CW, CH), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, CW - 1, CH - 1], 48, fill=255)
    fill = _gradimg(CW, CH, (34, 34, 40), (14, 14, 17)); body.paste(fill, (0, 0), m)
    bm = Image.new("L", (CW, CH), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, CW - 1, CH - 1], 48, outline=255, width=4)
    bg = _gradimg(CW, CH); body.paste(bg, (0, 0), bm)
    tl = Image.new("L", (CW, CH), 0); ImageDraw.Draw(tl).rounded_rectangle([14, 10, CW - 15, 120], 40, fill=26); body.paste(Image.new("RGBA", (CW, CH), (255, 255, 255, 255)), (0, 0), tl)
    tx = mtext(label, 50, (236, 255, 205, 255)); body.alpha_composite(tx, ((CW - tx.width) // 2, 420))
    out = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); out.alpha_composite(glow); out.alpha_composite(body, (pad, pad)); return out, m, pad
TEAM2 = [("artist", "ХУДОЖНИК"), ("anim", "АНИМАТОР"), ("voice", "ДИКТОР"), ("edit", "МОНТАЖЁР")]
_CB = [_card_body(lbl) for _, lbl in TEAM2]
_dk = np.zeros((H, W, 3), np.float32); _yy_, _xx_ = np.mgrid[0:H, 0:W]
_r2 = ((_xx_ - 540) ** 2 + (_yy_ - 760) ** 2) / (760.0 ** 2); _dk[:] = np.array([8, 10, 8]) + np.array([14, 36, 4]) * np.exp(-_r2 * 1.6)[..., None]
_vig = 1 - 0.35 * (((_xx_ - 540) / 540.0) ** 2 + ((_yy_ - 960) / 960.0) ** 2); _dk *= _vig[..., None]
DARKBG = Image.fromarray(np.clip(_dk, 0, 255).astype(np.uint8)).convert("RGBA")
_prt = np.random.default_rng(7); PART = [(float(_prt.uniform(0, W)), float(_prt.uniform(0, H)), float(_prt.uniform(2, 6)), float(_prt.uniform(18, 50)), float(_prt.uniform(0, 6.28))) for _ in range(46)]
POS2 = [(300, 760), (780, 760), (300, 1300), (780, 1300)]
def scene_team2(img, t, d):
    img.paste(DARKBG, (0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, sp, ph) in PART:
        yy = (y - sp * t) % H; a = int(90 + 70 * np.sin(t * 2 + ph)); od.ellipse([x - r, yy - r, x + r, yy + r], fill=(170, 255, 60, a))
    ov = ov.filter(ImageFilter.GaussianBlur(1.2)); img.alpha_composite(ov)
    ta = mtext("ВМЕСТО ТЕБЯ РАБОТАЕТ", 56, (232, 190, 90, 255)); mput(img, ta, 540, 250, _eb(t / 0.35), min(1, t / 0.25))
    tb = mtext("ЦЕЛАЯ КОМАНДА", 90, (255, 255, 255, 255)); mput(img, tb, 540, 370, _eb((t - 0.12) / 0.4), min(1, max(0, (t - 0.12) / 0.25)))
    for i, (kind, lbl) in enumerate(TEAM2):
        tl = t - T2[i]
        if tl < 0: continue
        body, m, pad = _CB[i]; u = _eb(tl / 0.55); al = min(1.0, tl / 0.18)
        lay = body.copy(); ic = icon_gold(kind, tl); lay.alpha_composite(ic, (pad + (CW - 250) // 2, pad + 70))
        sh = Image.new("L", (CW, CH), 0)
        if tl < 0.75:
            xs = int(-200 + 900 * (tl / 0.75)); sd = ImageDraw.Draw(sh); sd.polygon([(xs, 0), (xs + 90, 0), (xs - 60, CH), (xs - 150, CH)], fill=70)
            sh = Image.composite(sh, Image.new("L", (CW, CH), 0), m); lay.alpha_composite(Image.merge("RGBA", (Image.new("L", (CW, CH), 255),) * 3 + (sh,)), (pad, pad))
        cx, cy = POS2[i]; fy = 5 * np.sin(t * 2.0 + i)
        mput(img, lay, cx, cy + (1 - min(u, 1.0)) * 150 + fy, 0.80 + 0.20 * u, al)
MOTION.update({"team2": scene_team2})

def scene_views2(img, t, d):
    img.paste(DARKBG, (0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, sp, ph) in PART:
        yy = (y - sp * t) % H; a = int(90 + 70 * np.sin(t * 2 + ph)); od.ellipse([x - r, yy - r, x + r, yy + r], fill=(170, 255, 60, a))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.2)))
    mput(img, mtext("ПРОСМОТРЫ", 56, (232, 190, 90, 255)), 540, 250, _eb(t / 0.3), min(1, t / 0.2)); mput(img, mtext("РАСТУТ КАЖДЫЙ ДЕНЬ", 68, (255, 255, 255, 255)), 540, 365, _eb((t - 0.1) / 0.35), min(1, max(0, (t - 0.1) / 0.2)))
    cw, ch = 900, 720; u = _sm(t / max(d * 0.82, 0.1)); ss = 2
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], 52, fill=255)
    card.paste(_gradimg(cw, ch, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (cw, ch), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, cw - 1, ch - 1], 52, outline=255, width=4); card.paste(_gradimg(cw, ch), (0, 0), bm)
    gd = ImageDraw.Draw(card)
    for k in range(4): gd.line([60, 150 + k * 125, cw - 60, 150 + k * 125], fill=(70, 62, 44, 120), width=2)
    n = 15; xs = [70 + (cw - 140) * i / (n - 1) for i in range(n)]; ys = [ch - 90 - (480 * ((i / (n - 1)) ** 1.55) + 26 * np.sin(i * 1.9)) for i in range(n)]
    k_ = min(n - 1, u * (n - 1)); i0 = int(k_); fr = k_ - i0
    pts = [(xs[i], ys[i]) for i in range(i0 + 1)] + ([(xs[i0] + (xs[i0 + 1] - xs[i0]) * fr, ys[i0] + (ys[i0 + 1] - ys[i0]) * fr)] if i0 < n - 1 else [])
    if len(pts) >= 2:
        fill = Image.new("L", (cw, ch), 0); ImageDraw.Draw(fill).polygon(pts + [(pts[-1][0], ch - 90), (pts[0][0], ch - 90)], fill=70); fg = _gradimg(cw, ch, GOLD_A, GOLD_B); fg.putalpha(fill); card.alpha_composite(fg)
        glow = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); ImageDraw.Draw(glow).line(pts, fill=(255, 190, 70, 200), width=26, joint="curve"); card.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
        ln = Image.new("L", (cw * ss, ch * ss), 0); ImageDraw.Draw(ln).line([(x * ss, y * ss) for x, y in pts], fill=255, width=13 * ss, joint="curve"); ln = ln.resize((cw, ch), Image.LANCZOS)
        lg = _gradimg(cw, ch); lg.putalpha(ln); card.alpha_composite(lg)
        ex, ey = pts[-1]; pr = 22 + 6 * np.sin(t * 9); gd.ellipse([ex - pr - 14, ey - pr - 14, ex + pr + 14, ey + pr + 14], fill=(255, 200, 90, 60)); gd.ellipse([ex - 16, ey - 16, ex + 16, ey + 16], fill=(255, 245, 210, 255), outline=(232, 190, 90, 255), width=5)
    eye = icon_gold("eye", t, 130); card.alpha_composite(eye, (36, 30))
    cy_ = 1010; mput(img, card, 540, cy_ + (1 - min(_eb((t - 0.15) / 0.5), 1.0)) * 140, 0.85 + 0.15 * min(_eb((t - 0.15) / 0.5), 1.0), min(1.0, max(0, (t - 0.15) / 0.2)))
MOTION.update({"views2": scene_views2})

# --- рилс 20: список роликов, «ровно и скачок», выплаты растут
TH20 = {n: Image.open(f"{CL}/th_{n}.png").convert("RGB") for n in ("hades", "zeus", "medusa")}
LIST20 = [("hades", "Hades Took Persephone. Her Mother Nearly Starved the World.", 22, 8), ("zeus", "Zeus Overthrew His Father. Then He Feared His Own Son.", 113, 12), ("medusa", "Medusa: She Paid for Poseidon's Crime", 36, 17)]
_lb = next((b_ for b_ in B if b_.get("scene") == "list2"), B[0])
LT = [0.3, 1.0, 1.7]
def _row_card(name, title, n, tl):
    cw_, ch_ = 960, 250; card = Image.new("RGBA", (cw_, ch_), (0, 0, 0, 0)); m = Image.new("L", (cw_, ch_), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw_ - 1, ch_ - 1], 40, fill=255)
    card.paste(_gradimg(cw_, ch_, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (cw_, ch_), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, cw_ - 1, ch_ - 1], 40, outline=255, width=4); card.paste(_gradimg(cw_, ch_), (0, 0), bm)
    th = TH20[name].resize((360, 202), Image.LANCZOS); tm = Image.new("L", (360, 202), 0); ImageDraw.Draw(tm).rounded_rectangle([0, 0, 359, 201], 22, fill=255); card.paste(th, (24, 24), tm)
    d = ImageDraw.Draw(card); ft = fnt(30)
    lines = []; line = ""
    for wd in title.split(" "):
        tt = (line + " " + wd).strip()
        if ft.getlength(tt) <= 520: line = tt
        else: lines.append(line); line = wd
    lines.append(line)
    for k, ln in enumerate(lines[:3]): d.text((410, 34 + 38 * k), ln, font=ft, fill=(235, 235, 235, 255))
    v = int(round(n * _eo(tl / 0.9))); num = mtext(str(v), 74, (214, 255, 90, 255)); card.alpha_composite(num, (410, 160 - num.height // 2 + 20)); card.alpha_composite(mtext("просмотров", 34, (190, 170, 120, 255)), (410 + num.width + 16, 178))
    return card
def scene_list2(img, t, d):
    img.paste(DARKBG, (0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, sp, ph) in PART:
        yy = (y - sp * t) % H; a = int(90 + 70 * np.sin(t * 2 + ph)); od.ellipse([x - r, yy - r, x + r, yy + r], fill=(170, 255, 60, a))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.2)))
    mput(img, mtext("ПЕРВЫЕ РОЛИКИ", 56, (232, 190, 90, 255)), 540, 250, _eb(t / 0.3), min(1, t / 0.2)); mput(img, mtext("ПОЧТИ БЕЗ ПРОСМОТРОВ", 58, (255, 255, 255, 255)), 540, 365, _eb((t - 0.1) / 0.35), min(1, max(0, (t - 0.1) / 0.2)))
    for i, ((name, title, n, _), t0) in enumerate(zip(LIST20, LT)):
        tl = t - t0
        if tl < 0: continue
        u = min(_eb(tl / 0.5), 1.15); card = _row_card(name, title, n, tl); mput(img, card, 540 + (1 - min(u, 1)) * 600, 650 + i * 300, 1.0, min(1.0, tl / 0.18))
def scene_jump2(img, t, d):
    img.paste(DARKBG, (0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, sp, ph) in PART:
        yy = (y - sp * t) % H; a = int(90 + 70 * np.sin(t * 2 + ph)); od.ellipse([x - r, yy - r, x + r, yy + r], fill=(170, 255, 60, a))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.2)))
    mput(img, mtext("ЕСЛИ ВЫКЛАДЫВАТЬ КАЖДЫЙ ДЕНЬ", 40, (232, 190, 90, 255)), 540, 250, _eb(t / 0.3), min(1, t / 0.2)); mput(img, mtext("КАНАЛ ВЫСТРЕЛИТ", 84, (255, 255, 255, 255)), 540, 365, _eb((t - 0.1) / 0.35), min(1, max(0, (t - 0.1) / 0.2)))
    cw, ch = 900, 720; u = _sm(t / max(d * 0.85, 0.1)); ss = 2
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], 52, fill=255)
    card.paste(_gradimg(cw, ch, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (cw, ch), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, cw - 1, ch - 1], 52, outline=255, width=4); card.paste(_gradimg(cw, ch), (0, 0), bm)
    gd = ImageDraw.Draw(card)
    for k in range(4): gd.line([60, 150 + k * 125, cw - 60, 150 + k * 125], fill=(70, 62, 44, 120), width=2)
    n = 25; xs = [70 + (cw - 140) * i / (n - 1) for i in range(n)]
    ys = [ch - 90 - (10 + 8 * np.sin(i * 1.9) + (480 * _sm((i - 17) / 4.0) if i >= 17 else 0)) for i in range(n)]
    k_ = min(n - 1, u * (n - 1)); i0 = int(k_); fr = k_ - i0
    pts = [(xs[i], ys[i]) for i in range(i0 + 1)] + ([(xs[i0] + (xs[i0 + 1] - xs[i0]) * fr, ys[i0] + (ys[i0 + 1] - ys[i0]) * fr)] if i0 < n - 1 else [])
    if len(pts) >= 2:
        fill = Image.new("L", (cw, ch), 0); ImageDraw.Draw(fill).polygon(pts + [(pts[-1][0], ch - 90), (pts[0][0], ch - 90)], fill=70); fg = _gradimg(cw, ch, GOLD_A, GOLD_B); fg.putalpha(fill); card.alpha_composite(fg)
        glow = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); ImageDraw.Draw(glow).line(pts, fill=(255, 190, 70, 200), width=26, joint="curve"); card.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
        ln = Image.new("L", (cw * ss, ch * ss), 0); ImageDraw.Draw(ln).line([(x * ss, y * ss) for x, y in pts], fill=255, width=13 * ss, joint="curve"); ln = ln.resize((cw, ch), Image.LANCZOS)
        lg = _gradimg(cw, ch); lg.putalpha(ln); card.alpha_composite(lg)
        ex, ey = pts[-1]; pr = 22 + 6 * np.sin(t * 9); gd.ellipse([ex - pr - 14, ey - pr - 14, ex + pr + 14, ey + pr + 14], fill=(255, 200, 90, 60)); gd.ellipse([ex - 16, ey - 16, ex + 16, ey + 16], fill=(255, 245, 210, 255), outline=(232, 190, 90, 255), width=5)
    gd.text((70, ch - 55), "ДЕНЬ 1", font=fnt(30), fill=(200, 180, 130, 255)); gd.text((cw - 70, ch - 55), "ДЕНЬ 14", font=fnt(30), fill=(200, 180, 130, 255), anchor="ra")
    mput(img, card, 540, 1010 + (1 - min(_eb((t - 0.15) / 0.5), 1.0)) * 140, 0.85 + 0.15 * min(_eb((t - 0.15) / 0.5), 1.0), min(1.0, max(0, (t - 0.15) / 0.2)))
def scene_income2(img, t, d):
    img.paste(DARKBG, (0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, sp, ph) in PART:
        yy = (y - sp * t) % H; a = int(90 + 70 * np.sin(t * 2 + ph)); od.ellipse([x - r, yy - r, x + r, yy + r], fill=(170, 255, 60, a))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.2)))
    mput(img, mtext("ВЫКЛАДЫВАЕШЬ КАЖДЫЙ ДЕНЬ", 44, (232, 190, 90, 255)), 540, 250, _eb(t / 0.3), min(1, t / 0.2)); mput(img, mtext("ВЫПЛАТЫ РАСТУТ", 84, (255, 255, 255, 255)), 540, 365, _eb((t - 0.1) / 0.35), min(1, max(0, (t - 0.1) / 0.2)))
    cw, ch = 900, 720; u = _sm(t / max(d * 0.85, 0.1)); ss = 2
    card = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], 52, fill=255)
    card.paste(_gradimg(cw, ch, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (cw, ch), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, cw - 1, ch - 1], 52, outline=255, width=4); card.paste(_gradimg(cw, ch), (0, 0), bm)
    gd = ImageDraw.Draw(card)
    for k in range(4): gd.line([60, 150 + k * 125, cw - 60, 150 + k * 125], fill=(70, 62, 44, 120), width=2)
    n = 15; xs = [70 + (cw - 140) * i / (n - 1) for i in range(n)]; ys = [ch - 90 - (480 * ((i / (n - 1)) ** 1.7) + 24 * np.sin(i * 1.8)) for i in range(n)]
    k_ = min(n - 1, u * (n - 1)); i0 = int(k_); fr = k_ - i0
    pts = [(xs[i], ys[i]) for i in range(i0 + 1)] + ([(xs[i0] + (xs[i0 + 1] - xs[i0]) * fr, ys[i0] + (ys[i0 + 1] - ys[i0]) * fr)] if i0 < n - 1 else [])
    if len(pts) >= 2:
        fill = Image.new("L", (cw, ch), 0); ImageDraw.Draw(fill).polygon(pts + [(pts[-1][0], ch - 90), (pts[0][0], ch - 90)], fill=70); fg = _gradimg(cw, ch, GOLD_A, GOLD_B); fg.putalpha(fill); card.alpha_composite(fg)
        glow = Image.new("RGBA", (cw, ch), (0, 0, 0, 0)); ImageDraw.Draw(glow).line(pts, fill=(255, 190, 70, 200), width=26, joint="curve"); card.alpha_composite(glow.filter(ImageFilter.GaussianBlur(14)))
        ln = Image.new("L", (cw * ss, ch * ss), 0); ImageDraw.Draw(ln).line([(x * ss, y * ss) for x, y in pts], fill=255, width=13 * ss, joint="curve"); ln = ln.resize((cw, ch), Image.LANCZOS)
        lg = _gradimg(cw, ch); lg.putalpha(ln); card.alpha_composite(lg)
        ex, ey = pts[-1]; pr = 22 + 6 * np.sin(t * 9); gd.ellipse([ex - pr - 14, ey - pr - 14, ex + pr + 14, ey + pr + 14], fill=(255, 200, 90, 60)); gd.ellipse([ex - 16, ey - 16, ex + 16, ey + 16], fill=(255, 245, 210, 255), outline=(232, 190, 90, 255), width=5)
    gd.ellipse([40, 30, 150, 140], outline=(232, 190, 90, 255), width=7); gd.text((95, 87), "$", font=fnt(70), fill=(214, 255, 90, 255), anchor="mm")
    mput(img, card, 540, 1010 + (1 - min(_eb((t - 0.15) / 0.5), 1.0)) * 140, 0.85 + 0.15 * min(_eb((t - 0.15) / 0.5), 1.0), min(1.0, max(0, (t - 0.15) / 0.2)))
MOTION.update({"list2": scene_list2, "jump2": scene_jump2, "income2": scene_income2})

def scene_two2(img, t, d):
    img.paste(DARKBG, (0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, sp, ph) in PART:
        yy = (y - sp * t) % H; a = int(90 + 70 * np.sin(t * 2 + ph)); od.ellipse([x - r, yy - r, x + r, yy + r], fill=(170, 255, 60, a))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.2)))
    f0 = _two["f0"]; T_two = (new_f(sT(42)) - f0) / FPS - 0.05; T_real = (new_f(sT(48)) - f0) / FPS - 0.05; T_old = (new_f(sT(54)) - f0) / FPS - 0.05
    GOLD = (232, 190, 90, 255); WH = (255, 255, 255, 255)
    def panel(w, h):
        c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 48, fill=255)
        c.paste(_gradimg(w, h, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (w, h), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, w - 1, h - 1], 48, outline=255, width=4); c.paste(_gradimg(w, h), (0, 0), bm); return c
    def head(a, b, tt):
        mput(img, mtext(a, 52, GOLD), 540, 230, _eb(tt / 0.3), min(1, tt / 0.2)); mput(img, mtext(b, 82, WH), 540, 340, _eb((tt - 0.1) / 0.35), min(1, max(0, (tt - 0.1) / 0.2)))
    if t < T_real:
        tt = t - max(T_two, 0.0) if T_two > 0 else t; head("ВАЖЕН НЕ ОДИН ИДЕАЛЬНЫЙ", "ДВА РОЛИКА В ДЕНЬ", max(tt, 0.0))
        for k in range(2):
            tk = tt - 0.15 - 0.35 * k
            if tk > 0:
                c = panel(400, 430); ic = icon_gold("anim", tk, 230); c.alpha_composite(ic, (85, 40)); c.alpha_composite(mtext("РОЛИК", 54, (236, 255, 205, 255)), (200 - mtext("РОЛИК", 54, (236, 255, 205, 255)).width // 2, 305)); c.alpha_composite(mtext(f"{k + 1}", 70, GOLD), (170, 345)) if False else None
                mput(img, c, 330 + 420 * k, 880, 0.8 + 0.2 * min(_eb(tk / 0.5), 1.0), min(1.0, tk / 0.18))
        if tt > 1.0: mput(img, mtext("× 2", 150, GOLD), 540, 1250, _eb((tt - 1.0) / 0.4))
    elif t < T_old:
        tt = t - T_real; head("И ЭТО", "ВПОЛНЕ РЕАЛЬНО", tt)
        c = panel(760, 520); cd = ImageDraw.Draw(c); u = _sm((tt - 0.2) / 0.6); pts = [(180, 270), (330, 400), (590, 140)]
        n = max(2, int(2 + 40 * u)); xs = np.linspace(0, 1, 42)
        seg1 = [(180 + 150 * x, 270 + 130 * x) for x in np.linspace(0, 1, 20)]; seg2 = [(330 + 260 * x, 400 - 260 * x) for x in np.linspace(0, 1, 28)]; allp = seg1 + seg2; k = max(2, int(len(allp) * u))
        if u > 0.01: cd.line(allp[:k], fill=GOLD_A, width=34, joint="curve")
        c.alpha_composite(mtext("БЕЗ ТВОЕГО ВОВЛЕЧЕНИЯ", 44, (230, 230, 230, 255)), (380 - mtext("БЕЗ ТВОЕГО ВОВЛЕЧЕНИЯ", 44, (230, 230, 230, 255)).width // 2, 440))
        mput(img, c, 540, 960, 0.85 + 0.15 * min(_eb((tt - 0.1) / 0.5), 1.0), min(1.0, max(0, (tt - 0.1) / 0.2)))
    else:
        tt = t - T_old; head("РАНЬШЕ", "НЕДЕЛЯ И КОМАНДА", tt)
        c = panel(760, 560); cd = ImageDraw.Draw(c)
        cd.rounded_rectangle([80, 70, 680, 400], 28, outline=(232, 190, 90, 255), width=8); cd.rectangle([80, 70, 680, 150], fill=(232, 190, 90, 255))
        for k in range(7): cd.text((120 + 80 * k, 215 + (k // 7) * 70), str(k + 1), font=fnt(40), fill=(230, 230, 230, 255))
        for k in range(7): cd.text((120 + 80 * k, 300), "•", font=fnt(40), fill=(150, 130, 90, 255))
        cd.text((380, 110), "7 ДНЕЙ", font=fnt(48), fill=(20, 20, 20, 255), anchor="mm")
        c.alpha_composite(mtext("ЦЕЛАЯ КОМАНДА", 44, (230, 230, 230, 255)), (380 - mtext("ЦЕЛАЯ КОМАНДА", 44, (230, 230, 230, 255)).width // 2, 470))
        if tt > 1.0:
            u = _sm((tt - 1.0) / 0.35); ln = Image.new("RGBA", (760, 560), (0, 0, 0, 0)); ImageDraw.Draw(ln).line([(60, 60), (60 + 640 * u, 60 + 380 * u)], fill=(232, 49, 46, 255), width=16); c.alpha_composite(ln)
        mput(img, c, 540, 960, 0.85 + 0.15 * min(_eb((tt - 0.1) / 0.5), 1.0), min(1.0, max(0, (tt - 0.1) / 0.2)))
_two = next((b_ for b_ in B if b_.get("scene") == "two2"), B[0])
MOTION.update({"two2": scene_two2})
# звуковые эффекты: заголовок и появление карточек
def _whoosh(dur, f0, f1, rng):
    n = int(dur * 44100); t = np.arange(n) / 44100; x = rng.standard_normal(n); y = np.zeros(n); lp = 0.0
    fc = f0 * (f1 / f0) ** (t / dur)
    for i in range(n):
        a = 1 - np.exp(-2 * np.pi * fc[i] / 44100); lp += a * (x[i] - lp); y[i] = lp
    env = np.minimum(1, t / (dur * 0.35)) * np.exp(-3.0 * np.maximum(0, t - dur * 0.35) / dur); y = y / (np.abs(y).max() + 1e-9) * env; return y.astype(np.float32)
def _tick(freq=1318.0, dur=0.28):
    n = int(dur * 44100); t = np.arange(n) / 44100
    y = 0.5 * np.sin(2 * np.pi * freq * t) * np.exp(-t * 22) + 0.3 * np.sin(2 * np.pi * freq * 1.5 * t) * np.exp(-t * 30) + 0.7 * np.sin(2 * np.pi * 78 * t) * np.exp(-t * 16); return y.astype(np.float32)
SFX = f"{OUT}/sfx.wav"; _fx = np.zeros(int((NEW_TOTAL / FPS + 1.0) * 44100), np.float32); _rg = np.random.default_rng(3)
def _put(arr, at, g=1.0):
    i = int(at * 44100)
    if i >= 0 and i + len(arr) < len(_fx): _fx[i:i + len(arr)] += arr * g
for _n, (_fn, _a, _b) in enumerate(OVL): _put(_whoosh(0.3, 500 + 40 * _n, 4200, _rg), _a / FPS - 0.04, 0.35); _put(_tick(1318.0 * (1.0 + 0.04 * (_n % 4)), 0.22), _a / FPS + 0.1, 0.4)
for _bb in B:
    if _bb["kind"] == "motion": _put(_whoosh(0.35, 400, 4000, _rg), _bb["f0"] / FPS - 0.02, 0.4); _put(_tick(1318.0, 0.22), _bb["f0"] / FPS + 0.25, 0.45)
# звуки вылета карточек/плашек/цифр на сценах HyperFrames (моменты те же, что в hf_reel27.py)
_pl = json.load(open(f"{ROOT}/hf_reel23/plan32.json")); _PW = _pl["words"]
def _ev(name, evs):
    _t0 = _pl["scenes"][name]["t0"]
    for _k, (_dt, _kind) in enumerate(evs):
        _at = _t0 + max(_dt, 0.0)
        if _kind == "card": _put(_whoosh(0.34, 450 + 30 * _k, 4200, _rg), _at - 0.03, 0.5); _put(_tick(1318.0 * (1 + 0.05 * (_k % 4)), 0.22), _at + 0.28, 0.45)
        elif _kind == "chip": _put(_whoosh(0.22, 700, 5200, _rg), _at - 0.02, 0.4); _put(_tick(1568.0, 0.18), _at + 0.12, 0.4)
        else: _put(_tick(1760.0, 0.35), _at, 0.5); _put(_tick(880.0, 0.3), _at + 0.07, 0.3)
_w = _PW
_w = _PW
_put(_whoosh(0.4, 400, 4500, _rg), (new_f(sT(79)) - 3) / FPS - 0.05, 0.55); _put(_tick(1568.0, 0.3), (new_f(sT(79)) - 3) / FPS + 0.25, 0.5)
_ev("work", [(0.05, "card"), (max(0.5, _w["work"]["5"] + 0.1), "chip"), (max(1.0, _w["work"]["8"] - 0.05), "card")])
_ev("world", [(0.05, "card"), (1.0, "chip"), (1.7, "chip")])
_ev("logo", [(max(0.05, _w["logo"]["53"] - 0.1), "card"), (max(0.4, _w["logo"]["53"] + 0.6), "chip")])
_ev("timer", [(0.05, "card"), (0.9, "num")])
_ev("world2", [(0.05, "card"), (0.9, "chip")])
_ev("income", [(0.05, "card"), (max(0.8, _w["income"]["98"] - 0.2), "num")])
for _bb in B:
    if _bb.get("ptext"): _put(_whoosh(0.22, 700, 5200, _rg), (new_f(sT(_bb["ptext"][1])) - 4) / FPS - 0.02, 0.4); _put(_tick(1568.0, 0.18), (new_f(sT(_bb["ptext"][1])) - 4) / FPS + 0.12, 0.4)
import wave as _wf
with _wf.open(SFX, "wb") as _f_:
    _f_.setnchannels(2); _f_.setsampwidth(2); _f_.setframerate(44100); _f_.writeframes((np.stack([_fx, _fx], 1) * 0.6 * 32767).clip(-32767, 32767).astype("<i2").tobytes())


# --- рилс 21: крупное слово в центре и иконка под ним (как у конкурента)
def _gm(sz, kind):
    s_ = 3; N = sz * s_; im = Image.new("L", (N, N), 0); d = ImageDraw.Draw(im); w = 11 * s_; k = N / 240.0; P = lambda *xy: [v * k for v in xy]
    if kind == "play":
        d.rounded_rectangle(P(20, 52, 220, 188), int(34 * k), outline=255, width=w); d.polygon(P(98, 88, 98, 152, 156, 120), fill=255)
    elif kind == "eye":
        d.arc(P(18, 40, 222, 200), 200, 340, fill=255, width=w); d.arc(P(18, 40, 222, 200), 20, 160, fill=255, width=w); d.ellipse(P(86, 86, 154, 154), outline=255, width=w); d.ellipse(P(108, 108, 132, 132), fill=255)
    elif kind == "text":
        for i, ww in enumerate([170, 140, 170, 100]): d.rounded_rectangle(P(35, 50 + i * 40, 35 + ww, 66 + i * 40), int(8 * k), fill=255)
    elif kind == "copy":
        d.rounded_rectangle(P(70, 24, 214, 170), int(20 * k), outline=255, width=w); d.rounded_rectangle(P(26, 70, 170, 216), int(20 * k), fill=0, outline=255, width=w)
    elif kind == "grid":
        for (x0, y0) in [(26, 26), (128, 26), (26, 128), (128, 128)]: d.rounded_rectangle(P(x0, y0, x0 + 86, y0 + 86), int(14 * k), outline=255, width=w)
    elif kind == "button":
        d.rounded_rectangle(P(14, 76, 226, 164), int(44 * k), outline=255, width=w); d.polygon(P(100, 100, 100, 140, 142, 120), fill=255)
    elif kind == "timer":
        d.ellipse(P(30, 46, 210, 226), outline=255, width=w); d.line(P(120, 136, 120, 90), fill=255, width=w); d.line(P(120, 136, 156, 150), fill=255, width=w); d.rectangle(P(96, 14, 144, 32), fill=255)
    elif kind == "check":
        d.line(P(36, 128, 96, 188), fill=255, width=int(24 * k), joint="curve"); d.line(P(96, 188, 206, 56), fill=255, width=int(24 * k), joint="curve")
    m = im.resize((sz, sz), Image.LANCZOS); g = _gradimg(sz, sz); g.putalpha(m); return g
def _round_logo(path, box, size, r):
    im = Image.open(path).convert("RGB").crop(box).resize((size, size), Image.LANCZOS); m = Image.new("L", (size, size), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size - 1, size - 1], r, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); return o
LOGO_GPT = _round_logo(f"{CL}/chatgpt_logo.png", (90, 200, 420, 520), 300, 70)
LOGO_FV = _round_logo(f"{CL}/ИКОНКА FV", (70, 40, 1190, 1210), 300, 80)
def mk_ov(word, icon, wsz=130, ykw=980, yic=1290, small=None):
    def fn(img, t, d):
        al = min(1.0, t / 0.14, max(0.0, (d - t) / 0.14 + 0.2)); u = _eb(t / 0.32)
        w_ = mtext(word, wsz, (255, 255, 255, 255), 10, (0, 0, 0, 255)); sh = Image.new("RGBA", (w_.width + 40, w_.height + 40), (0, 0, 0, 0)); sh.alpha_composite(w_.filter(ImageFilter.GaussianBlur(5)) if False else w_, (20, 20))
        mput(img, w_, 540, ykw, 0.75 + 0.25 * u, al)
        ic = icon(t) if callable(icon) else icon
        mput(img, ic, 540, yic + (1 - min(u, 1.0)) * 80, 0.7 + 0.3 * min(u, 1.0), al)
    return fn
def _ico(kind, sz=300): return lambda t: _gm(sz, kind)
def _frame_icon(kind, sz=300):
    def f(t):
        c = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); m = Image.new("L", (sz, sz), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sz - 1, sz - 1], 70, fill=255)
        c.paste(_gradimg(sz, sz, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (sz, sz), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, sz - 1, sz - 1], 70, outline=255, width=5); c.paste(_gradimg(sz, sz), (0, 0), bm)
        ic = _gm(190, kind); c.alpha_composite(ic, (55, 55)); return c
    return f
def _typing(sz=300):
    def f(t):
        c = Image.new("RGBA", (860, 150), (0, 0, 0, 0)); m = Image.new("L", (860, 150), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 859, 149], 60, fill=255)
        c.paste(_gradimg(860, 150, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (860, 150), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, 859, 149], 60, outline=255, width=5); c.paste(_gradimg(860, 150), (0, 0), bm)
        txt = "напиши сценарий"; n = int(len(txt) * min(1, t / 0.9)); d = ImageDraw.Draw(c); d.text((50, 75), txt[:n] + ("|" if int(t * 3) % 2 == 0 else ""), font=fnt(56), fill=(236, 255, 205, 255), anchor="lm")
        return c
    return f
def _styles(sz=300):
    def f(t):
        c = Image.new("RGBA", (sz + 100, sz), (0, 0, 0, 0)); sg = Image.open(f"{CL}/style_grid.jpg").convert("RGB")
        tiles = [sg.crop((x0, y0, x0 + 380, y0 + 267)).resize((150, 105)) for (x0, y0) in [(644, 494), (1039, 494), (644, 794), (1039, 794)]]
        for i, tl in enumerate(tiles):
            tm = Image.new("L", tl.size, 0); ImageDraw.Draw(tm).rounded_rectangle([0, 0, tl.width - 1, tl.height - 1], 16, fill=255); c.paste(tl, (10 + (i % 2) * 190, 20 + (i // 2) * 135), tm)
        sel = int(t * 3) % 4; x0 = 10 + (sel % 2) * 190; y0 = 20 + (sel // 2) * 135; ImageDraw.Draw(c).rounded_rectangle([x0 - 4, y0 - 4, x0 + 154, y0 + 109], 20, outline=(190, 255, 50, 255), width=7); return c
    return f
def _eye_count(t):
    c = Image.new("RGBA", (520, 300), (0, 0, 0, 0)); ic = _gm(190, "eye"); c.alpha_composite(ic, (0, 55))
    n = int(900 * min(1, t / 1.0) ** 1.5); c.alpha_composite(mtext(f"{n}", 120, (214, 255, 90, 255), 4, (0, 0, 0, 255)), (220, 75)); return c
def _setup_ov(): pass          # центральные слова и иконки убраны по просьбе
_setup_ov()
INC = Image.open(f"{CL}/skrin_dohoda").convert("RGB"); S_INC = Src(INC)
def scene_income_s(img, t, d):
    cx, cy, Z = keyval([(0, 353, 235, 1.0), (d, 353, 245, 1.06)], t)
    img.paste(S_INC.render(cx, cy, Z), (0, 0))
    a0, a1 = 0.3 * d, 0.7 * d; u = _sm((t - a0) / max(a1 - a0, 1e-6))
    if u > 0.01:
        x0, y0 = S_INC.T(392, 238, cx, cy, Z); x1, y1 = S_INC.T(392 + 100 * u, 238, cx, cy, Z)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).line([(x0, y0), (x1, y1)], fill=(255, 70, 60, 240), width=9); img.alpha_composite(ov)
MOTION.update({"income_s": scene_income_s})


S_INP = Src(Image.open(f"{CL}/income_phone.jpg").convert("RGB"))
def scene_income_p(img, t, d):
    cx, cy, Z = keyval([(0, 293, 431, 1.0), (d, 293, 431, 1.05)], t)
    img.paste(S_INP.render(cx, cy, Z), (0, 0))
    a0, a1 = 0.3 * d, 0.7 * d; u = _sm((t - a0) / max(a1 - a0, 1e-6))
    if u > 0.01:
        x0, y0 = S_INP.T(108, 354, cx, cy, Z); x1, y1 = S_INP.T(108 + 182 * u, 354, cx, cy, Z)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).line([(x0, y0), (x1, y1)], fill=(255, 70, 60, 240), width=9); img.alpha_composite(ov)
MOTION.update({"income_p": scene_income_p})

# --- рилс 22: сервисы, цены, сумма, свёртка, иконки, таймер и сетка
SVC = [("Midjourney", "Mega", 120, "КАРТИНКИ"), ("Runway", "Max", 95, "ВИДЕО"), ("ElevenLabs", "Scale", 299, "ОЗВУЧКА")]
GOLDT = (190, 255, 50, 255); CREAM = (236, 255, 205, 255)
def _dark(img, t):
    img.paste(DARKBG, (0, 0)); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for (x, y, r, sp, ph) in PART:
        yy = (y - sp * t) % H; a = int(90 + 70 * np.sin(t * 2 + ph)); od.ellipse([x - r, yy - r, x + r, yy + r], fill=(170, 255, 60, a))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(1.2)))
def _panel(w, h, r=46):
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], r, fill=255)
    c.paste(_gradimg(w, h, (34, 34, 40), (14, 14, 17)), (0, 0), m); bm = Image.new("L", (w, h), 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, w - 1, h - 1], r, outline=255, width=4); c.paste(_gradimg(w, h), (0, 0), bm); return c
def svc_card(i, price_val, gauge, w=900, h=300):
    name, plan, price, label = SVC[i]; c = _panel(w, h); d = ImageDraw.Draw(c)
    ls = int(h * 0.50); lg = Image.open(f"{CL}/logos/{name.lower()}.png").convert("RGBA").resize((ls, ls), Image.LANCZOS); c.alpha_composite(lg, (36, (h - 54 - ls) // 2 + 8)); tx = 36 + ls + 28
    c.alpha_composite(mtext(label, 28, GOLDT), (tx, 30)); c.alpha_composite(mtext(name, 54, (255, 255, 255, 255)), (tx, 76)); c.alpha_composite(mtext(plan + " · кредиты", 30, (165, 195, 125, 255)), (tx, 160))
    pr = mtext("— $" if price_val is None else f"${int(price_val)}", 96, (214, 255, 90, 255)); c.alpha_composite(pr, (w - 60 - pr.width, 52))
    sm = mtext("/мес", 36, (165, 195, 125, 255)); c.alpha_composite(sm, (w - 60 - sm.width, 52 + pr.height + 10))
    d.rounded_rectangle([40, h - 54, w - 40, h - 30], 12, fill=(38, 52, 28, 255))
    if gauge > 0.01: d.rounded_rectangle([40, h - 54, 40 + int((w - 80) * gauge), h - 30], 12, fill=GOLDT)
    return c
def mk_prices(upto):
    def fn(img, t, d):
        _dark(img, t); title2(img, "ТРИ СЕРВИСА НА ", "ОДИН РОЛИК", 250, t, 46)
        for i in range(3):
            y = 560 + i * 390
            if upto < 0:
                tl = t - (0.5 + 0.9 * i)
                if tl < 0: continue
                pv = None; sc = 0.85 + 0.15 * min(_eb(tl / 0.4), 1.0); al = min(1.0, tl / 0.15)
            else:
                al = 1.0; sc = 1.0
                if i < upto: pv = SVC[i][2]
                elif i == upto: pv = SVC[i][2] * _eo(t / 0.8); sc = 1.0 + 0.05 * max(0.0, 1 - t / 0.4)
                else: pv = None
            mput(img, svc_card(i, pv, 1.0), 540, y, sc, al)
    return fn
def scene_sum(img, t, d):
    _dark(img, t); title2(img, "ВСЕГО ", "В МЕСЯЦ", 230, t, 52)
    gauge = max(0.0, 1 - _sm((t - 0.3) / max(d * 0.65, 0.1)))
    for i in range(3): mput(img, svc_card(i, SVC[i][2], gauge, 880, 270), 540, 500 + i * 320, 0.92)
    tot = int(514 * _eo(t / max(d * 0.6, 0.1))); mput(img, mtext(f"${tot}/мес", 140, (214, 255, 90, 255), 8, (0, 0, 0, 255)), 540, 1560, _eb((t - 0.2) / 0.4))
_cb = next((b_ for b_ in B if b_.get("scene") == "checks"), B[0])
CK = [max(1.0, (new_f(sT(i)) - _cb["f0"]) / FPS - 0.05) for i in (51, 52, 53, 54, 56)]
CKL = ["КАРТИНКА", "АНИМАЦИЯ", "ОЗВУЧКА", "СУБТИТРЫ", "МОНТАЖ"]
def scene_checks(img, t, d):
    _dark(img, t)
    if t < 1.0:
        u = _sm(t / 0.9)
        for i in range(3): mput(img, svc_card(i, SVC[i][2], 0.0, 880, 270), 540, (500 + i * 320) + (620 - (500 + i * 320)) * u, 0.92 - 0.5 * u, 1 - u)
    u = _eb((t - 0.55) / 0.5); mput(img, LOGO_FV, 540, 400, 0.8 * min(u, 1.1), min(1.0, max(0, (t - 0.55) / 0.2)))
    mput(img, mtext("Forge Vision", 84, CREAM), 540, 640, _eb((t - 0.7) / 0.4), min(1.0, max(0, (t - 0.7) / 0.2)))
    for k, lab in enumerate(CKL):
        tl = t - CK[k]
        if tl < 0: continue
        row = Image.new("RGBA", (700, 120), (0, 0, 0, 0)); row.alpha_composite(_gm(96, "check"), (0, 12)); row.alpha_composite(mtext(lab, 72, (255, 255, 255, 255)), (130, 28))
        mput(img, row, 540, 830 + k * 150, 0.85 + 0.15 * min(_eb(tl / 0.35), 1.0), min(1.0, tl / 0.15))
def _globe(sz):
    s_ = 3; N = sz * s_; im = Image.new("L", (N, N), 0); d = ImageDraw.Draw(im); w = 10 * s_; k = N / 240.0; P = lambda *xy: [v * k for v in xy]
    d.ellipse(P(30, 30, 210, 210), outline=255, width=w); d.ellipse(P(80, 30, 160, 210), outline=255, width=int(w * 0.7)); d.line(P(30, 120, 210, 120), fill=255, width=int(w * 0.7)); d.arc(P(30, 60, 210, 180), 0, 180, fill=255, width=int(w * 0.6))
    m = im.resize((sz, sz), Image.LANCZOS); g = _gradimg(sz, sz); g.putalpha(m); return g
FEAT = [("SHORTS И ДЛИННЫЕ РОЛИКИ", "play", 65), ("РАЗНЫЕ ГОЛОСА ДИКТОРА", "voice", 69), ("ОЗВУЧКА НА РАЗНЫХ ЯЗЫКАХ", "globe", 72)]
_fb = next((b_ for b_ in B if b_.get("scene") == "features"), B[0])
FT = [max(0.3, (new_f(sT(i)) - _fb["f0"]) / FPS - 0.05) for (_, _, i) in FEAT]
def scene_features(img, t, d):
    _dark(img, t); title2(img, "ВСЁ В ", "ОДНОЙ ПРОГРАММЕ", 250, t, 50)
    for k, (lab, kind, _) in enumerate(FEAT):
        tl = t - FT[k]
        if tl < 0: continue
        c = _panel(900, 280); ic = _gm(190, "play") if kind == "play" else (icon_gold("voice", tl, 190) if kind == "voice" else _globe(190)); c.alpha_composite(ic, (40, 45))
        words = lab.split(" "); half = (len(words) + 1) // 2; l1 = " ".join(words[:half]); l2 = " ".join(words[half:])
        c.alpha_composite(mtext(l1, 48, (255, 255, 255, 255)), (270, 78)); c.alpha_composite(mtext(l2, 48, (236, 255, 205, 255)), (270, 150))
        mput(img, c, 540, 620 + k * 360, 0.85 + 0.15 * min(_eb(tl / 0.4), 1.0), min(1.0, tl / 0.18))
GRID = []
for _k in ["e1", "e2", "e3", "r1", "r2", "r3", "h1", "h2", "h3"]:
    _im = Image.open(f"{CL}/grid/{_k}.png").convert("RGB"); _w0, _h0 = _im.size; _im = _im.crop((0, 0, _w0, int(_h0 * 0.62))).resize((250, int(250 * int(_h0 * 0.62) / _w0)), Image.LANCZOS)
    _m = Image.new("L", _im.size, 0); ImageDraw.Draw(_m).rounded_rectangle([0, 0, _im.width - 1, _im.height - 1], 22, fill=255); _o = _im.convert("RGBA"); _o.putalpha(_m); GRID.append(_o)
def _ring(frac, label, sz=520):
    s_ = 2; N = sz * s_; im = Image.new("RGBA", (N, N), (0, 0, 0, 0)); d = ImageDraw.Draw(im); b = 24 * s_
    d.ellipse([b, b, N - b, N - b], outline=(40, 56, 26, 255), width=26 * s_); g = _gradimg(N, N); mk = Image.new("L", (N, N), 0)
    if frac > 0.003: ImageDraw.Draw(mk).arc([b, b, N - b, N - b], -90, -90 + 360 * frac, fill=255, width=26 * s_)
    g.putalpha(mk); im.alpha_composite(g); im = im.resize((sz, sz), Image.LANCZOS); im.alpha_composite(mtext(label, 110, (236, 255, 205, 255)), ((sz - mtext(label, 110, (236, 255, 205, 255)).width) // 2, sz // 2 - 55)); return im
def scene_timer(img, t, d):
    _dark(img, t); T1 = 0.45 * d; v = 15 * _eo(t / max(T1 * 0.9, 0.1)); mm = int(v); ss = int((v - mm) * 60)
    u = _sm((t - T1) / 0.3); ring = _ring(min(1.0, v / 15), f"{mm:02d}:{ss:02d}")
    title2(img, "НА ", "ОДИН РОЛИК", 250, t, 50)
    mput(img, ring, 540, 900 + (390 - 900) * u, 1.0 - 0.58 * u)
    if v >= 14.9: mput(img, mtext("15 МИНУТ", 80, (255, 255, 255, 255)), 540, 1250 - 650 * u, _eb((t - T1 * 0.9) / 0.3))
    if t > T1:
        for k, tl_ in enumerate(GRID):
            tk = t - T1 - 0.15 * k
            if tk < 0: continue
            x = 540 + (k % 3 - 1) * 280; y = 850 + (k // 3) * 300
            mput(img, tl_, x, y, 0.7 + 0.3 * min(_eb(tk / 0.3), 1.0), min(1.0, tk / 0.12))
        title2(img, "ЗА ВЕЧЕР — ", "ДО ДЕСЯТКА", 1640, t - T1 - 0.9, 52)
def title2(img, left, key, y, t, sz=52):
    LI = (10, 16, 6, 255); WH = (255, 255, 255, 255)
    a = mtext(left, sz, WH); b = mtext(key, sz, LI); pad = 22; bw = b.width + 2 * pad; bh = int(sz * 1.5)
    tot = a.width + 18 + bw
    k = min(1.0, 1000.0 / tot)
    c = Image.new("RGBA", (tot + 10, bh + 10), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
    c.alpha_composite(a, (0, (bh - a.height) // 2 + 5)); x0 = a.width + 18
    cd.rounded_rectangle([x0, 5, x0 + bw, 5 + bh], 14, fill=(190, 255, 50, 255)); c.alpha_composite(b, (x0 + pad, (bh - b.height) // 2 + 5))
    mput(img, c, 540, y, k * (0.9 + 0.1 * min(_eb(max(t, 0) / 0.3), 1.0)), min(1.0, max(0.0, t / 0.2)))
def _inf(sz, col=(190, 255, 50, 255), wd=0.11):
    s_ = 3; N = sz * s_; im = Image.new("RGBA", (N, N // 2 + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im); a = N * 0.46
    pts = [(N / 2 + a * np.cos(u) / (1 + np.sin(u) ** 2), (N // 2 + 20) / 2 + a * np.sin(u) * np.cos(u) / (1 + np.sin(u) ** 2)) for u in np.linspace(0, 2 * np.pi, 240)]
    d.line(pts + [pts[0]], fill=col, width=int(N * wd), joint="curve")
    return im.resize((sz, (N // 2 + 20) // s_), Image.LANCZOS)
def tcard(kind, t, w=880, h=300):
    c = _panel(w, h); d = ImageDraw.Draw(c); LI = (10, 16, 6, 255); WH = (255, 255, 255, 255)
    if kind == "max":
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], 46, fill=255); c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); c.paste(_gradimg(w, h, (206, 255, 70), (150, 225, 30)), (0, 0), m); fg, sub = LI, LI
    else: fg, sub = WH, (165, 195, 125, 255)
    nm = {"starter": "STARTER", "pro": "PRO", "max": "MAX"}[kind]
    c.alpha_composite(mtext(nm, 52, fg), (50, 34))
    if kind == "starter":
        c.alpha_composite(mtext("50 фото / час", 60, WH), (50, 118))
        c.alpha_composite(mtext("1 200+", 96, (190, 255, 50, 255)), (w - 70 - mtext("1 200+", 96, GOLDT).width, 70)); c.alpha_composite(mtext("фото в сутки", 34, sub), (w - 70 - mtext("фото в сутки", 34, sub).width, 190))
    else:
        c.alpha_composite(mtext("фото без счётчиков", 40, sub), (50, 210))
        ic = _inf(230, LI if kind == "max" else (190, 255, 50, 255)); c.alpha_composite(ic, (w - 80 - ic.width, (h - ic.height) // 2 - 10))
    return c
def scene_tariffs(img, t, d):
    _dark(img, t); title2(img, "БЕЗЛИМИТ ", "НА ВСЁ", 330, t, 66)
    for i, kind in enumerate(["starter", "pro", "max"]):
        tl = t - (0.10 + 0.40 * i)
        if tl < 0: continue
        mput(img, tcard(kind, tl), 540, 700 + i * 360, 0.88 + 0.12 * min(_eb(tl / 0.3), 1.0), min(1.0, tl / 0.12))
MOTION.update({"tariffs": scene_tariffs})
S_CH = None
LIME = (190, 255, 50, 245)
def _uline(img, S, x0, x1, y, cx, cy, Z, u):
    if u <= 0.01: return
    a, b = S.T(x0, y, cx, cy, Z), S.T(x0 + (x1 - x0) * u, y, cx, cy, Z)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(ov).line([a, b], fill=LIME, width=10); img.alpha_composite(ov)
def scene_fin1(img, t, d):
    cx, cy, Z = keyval([(0, 1228, 800, 1.0), (0.45 * d, 560, 330, 1.9), (d, 600, 330, 2.0)], t)
    img.paste(S_CH.render(cx, cy, Z), (0, 0))
    u = _sm((t - 0.5 * d) / max(0.3 * d, 1e-6)); _uline(img, S_CH, 360, 602, 236, cx, cy, Z, u)
    px, py = keyval([(0, 1500, 900), (0.4 * d, 700, 260), (0.6 * d, 602, 244), (d, 602, 244)], t); x, y = S_CH.T(px, py, cx, cy, Z); draw_cursor(img, x, y)
def scene_fin2(img, t, d):
    cx, cy, Z = keyval([(0, 560, 380, 1.9), (0.25 * d, 420, 900, 1.5), (0.55 * d, 400, 1130, 2.4), (d, 400, 1150, 2.5)], t)
    img.paste(S_CH.render(cx, cy, Z), (0, 0))
    u = _sm((t - 0.62 * d) / max(0.2 * d, 1e-6)); _uline(img, S_CH, 34, 134, 1205, cx, cy, Z, u)
    px, py = keyval([(0, 602, 244), (0.35 * d, 380, 900), (0.6 * d, 134, 1200), (d, 134, 1200)], t); x, y = S_CH.T(px, py, cx, cy, Z); draw_cursor(img, x, y)
MOTION.update({"fin1": scene_fin1, "fin2": scene_fin2})
MOTION.update({"p_none": mk_prices(-1), "p0": mk_prices(0), "p1": mk_prices(1), "p2": mk_prices(2), "sum": scene_sum, "checks": scene_checks, "features": scene_features, "timer": scene_timer})

# ----------------------------------------------------------------------- 7. наложение, динамика, звук, экспорт
vid = f"{OUT}/video_noaudio.mp4"
dur = NEW_TOTAL / FPS
BEAT, START = 1.0, 0.0
PULSE = float(os.environ.get("PULSE", "0"))                      # зумы по битам убраны по просьбе                  # «пульс» картинки на каждый удар (доля масштаба)

# смена крупности на аватаре: чётные фразы 1.0x, нечётные 1.10x (мгновенно, без анимированного зума)
punch = np.ones(NEW_TOTAL)
for bl in B:
    if bl["kind"] == "avatar": punch[bl["f0"]:bl["f1"]] = bl.get("zoom", 1.0)


def zoom(img, z):
    if z <= 1.0005: return img
    return cv2.warpAffine(img, np.float32([[z, 0, (1 - z) * W / 2], [0, z, (1 - z) * 930]]), (W, H), flags=cv2.INTER_LINEAR)


dec = subprocess.Popen(["ffmpeg", "-nostdin", "-v", "error", "-i", stage2, "-vf",
                        "scale=in_range=tv:out_range=pc:in_color_matrix=bt709,format=rgb24", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-vf", "scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd,format=yuv420p",
                        "-r", str(FPS), "-c:v", "libx264", "-profile:v", "high", "-b:v", "20M", "-maxrate", "24M", "-bufsize", "40M",
                        "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                        "-t", f"{dur:.3f}", vid], stdin=subprocess.PIPE)
fsz = W * H * 3
for f in range(NEW_TOTAL):
    buf = dec.stdout.read(fsz)
    if len(buf) < fsz: break
    base = np.frombuffer(buf, np.uint8).reshape(H, W, 3)
    t = f / FPS; dt = t % BEAT
    z = punch[f] * (1 + PULSE * np.exp(-dt / 0.11))              # удар -> резкий «прыжок» масштаба, затухает за ~0.2 с
    _mb = next((bl for bl in B if bl["kind"] == "motion" and bl["f0"] <= f < bl["f1"]), None)
    if _mb is not None:
        _mi = light_bg(f); MOTION[_mb["scene"]](_mi, (f - _mb["f0"]) / FPS, (_mb["f1"] - _mb["f0"]) / FPS); base = np.asarray(_mi.convert("RGB"), np.uint8).copy()
    base = zoom(base, z).copy()
    draw_win(base, f)
    ov = frame_overlay(f); bb = ov.getbbox()
    if bb:
        a_ = np.asarray(ov.crop(bb)); al = a_[..., 3:4].astype(np.float32) / 255.0
        reg = base[bb[1]:bb[3], bb[0]:bb[2]].astype(np.float32)
        base[bb[1]:bb[3], bb[0]:bb[2]] = (reg * (1 - al) + a_[..., :3].astype(np.float32) * al).astype(np.uint8)
    enc.stdin.write(base.tobytes())
enc.stdin.close(); enc.wait(); dec.stdout.close(); dec.wait()
print("наложение готово")

_d = next(bl for bl in B if bl["kind"] == "demo"); SR_ = 44100
CLICKS = f"{OUT}/clicks.wav"
_tr = np.zeros(int((dur + 0.5) * SR_), np.float32); _rng = np.random.default_rng(4)
for _tc in CLICKS_T:
    _p = int((_d["f0"] / FPS + _tc / _d["speed"]) * SR_); _t = np.arange(int(0.12 * SR_)) / SR_
    _c = (np.sin(2 * np.pi * 1600 * _t) * np.exp(-_t * 110) + 0.7 * np.sin(2 * np.pi * 420 * _t) * np.exp(-_t * 60) + 0.5 * _rng.standard_normal(len(_t)) * np.exp(-_t * 500))
    _tr[_p:_p + len(_c)] += (_c / np.abs(_c).max() * 0.55).astype(np.float32)
import wave as _w
with _w.open(CLICKS, "wb") as _f:
    _f.setnchannels(2); _f.setsampwidth(2); _f.setframerate(SR_); _f.writeframes((np.stack([_tr, _tr], 1) * 32767).astype("<i2").tobytes())
print("клики на", [round(_d["f0"] / FPS + t / _d["speed"], 2) for t in CLICKS_T], "с")

# музыка: трек пользователя (тот же, что в рилсах 7 и 9) с самого начала, чуть тише голоса, сайдчейн на речи
TRACK = f"{C30}/napryag_raw"                 # «музыка напряг» (по просьбе пользователя)
MIX_DB = float(os.environ.get("MIX_DB", "-90"))        # музыки в этом рилсе нет по решению пользователя
music = f"{OUT}/music_track.wav"
TRACK = f"{C30}/napryag_raw"                 # «музыка напряг» (по просьбе пользователя)
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-ss", "40", "-i", TRACK, "-t", f"{dur + 0.5:.2f}", "-vn", "-ac", "2", "-ar", "44100", music])        # Grimes — Oblivion, с 12 с (припев)
import wave as _wv
with _wv.open(base_a) as _w0:
    _sr0 = _w0.getframerate(); _a0 = np.frombuffer(_w0.readframes(_w0.getnframes()), np.int16).reshape(-1, 2)
_parts, _pos, _acc = [], 0, 0
for _h0, _n in sorted(HB):
    _p = int(round((_h0 - _acc) / FPS * _sr0)); _parts += [_a0[_pos:_p], np.zeros((int(_n / FPS * _sr0), 2), np.int16)]; _pos = _p; _acc += _n
_parts.append(_a0[_pos:])
base_a = f"{OUT}/base_audio_hold.wav"
with _wv.open(base_a, "wb") as _w1:
    _w1.setnchannels(2); _w1.setsampwidth(2); _w1.setframerate(_sr0); _w1.writeframes(np.concatenate(_parts).astype("<i2").tobytes())
final = f"{OUT}/рилс32_v2.mp4"
# звук роликов: «Маяк» на весь экран (со своей дорожкой), ниже голоса аватара; запись YouTube Studio без звука
CLIP_DB = float(os.environ.get("CLIP_DB", "-3"))
segs = [(os.path.join(CL, bl.get('afile', bl['file'])), bl.get("ass", bl["ss"]), bl["f0"] / FPS, (bl["f1"] - bl["f0"]) / FPS, bl["speed"]) for bl in B if bl.get("audio")]
cin, cf_ = [], []
for k_, (pth, ss_, t0_, d_, sp_) in enumerate(segs):
    cin += ["-i", pth]
    cf_.append(f"[{k_}:a]atrim=start={ss_:.3f}:duration={d_ * sp_:.3f},asetpts=PTS-STARTPTS,atempo={sp_:.4f},aformat=sample_rates=48000:channel_layouts=stereo,"
               f"afade=t=in:st=0:d=0.08,afade=t=out:st={max(d_ - 0.18, 0):.3f}:d=0.18,adelay={int(t0_ * 1000)}|{int(t0_ * 1000)}[s{k_}]")
cf_.append("".join(f"[s{k}]" for k in range(len(segs))) + f"amix=inputs={max(len(segs), 1)}:normalize=0:duration=longest,apad=whole_dur={dur + 0.5:.2f}[o]")
clipaud = f"{OUT}/clip_audio.wav"
if segs:
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", *cin, "-filter_complex", ";".join(cf_), "-map", "[o]", "-ar", "48000", "-ac", "2", clipaud])
else:                                                # роликов со звуком нет: тихая дорожка нужной длины
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{dur + 0.5:.2f}", clipaud])
af = (f"[1:a]highpass=f=55,afade=t=in:st=0:d=0.06,afade=t=out:st={dur - 1.4:.2f}:d=1.4,volume={MIX_DB}dB[m];[3:a]volume=-4dB[c];"
      f"[4:a]volume={CLIP_DB}dB[ca0];[2:a]asplit=2[v][vs];"
      "[ca0]asplit=2[ca][cak];"
      "[vs][cak]amix=inputs=2:normalize=0:duration=first[key];"
      "[m][key]sidechaincompress=threshold=0.02:ratio=8:attack=8:release=300[md];"
      "[5:a]volume=-5dB[fx];[v][md][c][ca][fx]amix=inputs=5:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,alimiter=limit=0.89:level=disabled[a]")
run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", vid, "-i", music, "-i", base_a, "-i", CLICKS, "-i", clipaud, "-i", SFX, "-filter_complex", af, "-map", "0:v", "-map", "[a]",
     "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{dur:.3f}", final])
json.dump({"caps": [[a / FPS, b / FPS, t] for a, b, t, k in caps], "blocks": B},
          open(f"{OUT}/timeline.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ГОТОВО:", final, f"{os.path.getsize(final)/1e6:.1f} МБ, {dur:.2f} с")
