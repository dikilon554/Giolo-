"""Сборка motion-видео Forge Radar: видео HyperFrames + своя музыка + синтез звуков (клики, клавиши, переходы)."""
import numpy as np, wave, glob, subprocess, os, sys
SR = 48000; D = 60.0; S = "/home/user/Giolo-/исходники"
OUT = f"/home/user/Giolo-/монтаж_2026-12-20/forge_radar/{os.environ['OUT_NAME']}.mp4"; assert not os.path.exists(OUT)
rng = np.random.default_rng(5); sfx = np.zeros(int(SR * (D + 1)))
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
SEG = [(0,0),(3.05,5),(5.5,9),(11.8,19),(14.2,24),(16.95,30),(20.0,34),(25.2,42),(31.0,50.5),(34.0,54),(36.4,56.4),(40,60)]
def M(t):
    for (a0, a1), (b0, b1) in zip(SEG, SEG[1:]):
        if t <= b0: return a1 + (t - a0) * (b1 - a1) / (b0 - a0)
    return t + 20
def add(t, x, g, raw=False):
    i = int((t if raw else M(t)) * SR); m = min(len(x), len(sfx) - i); sfx[i:i + m] += g * x[:m]
def tock(f=520, dur=0.12, dec=45):
    t = np.arange(int(SR * dur)) / SR; e = np.exp(-t * dec) * (1 - np.exp(-t * 900))
    return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)) * e
def ding(f=1320):
    t = np.arange(int(SR * .9)) / SR; return (np.sin(2*np.pi*f*t) + .5*np.sin(2*np.pi*f*1.5*t) + .3*np.sin(2*np.pi*f*2.01*t)) * np.exp(-t * 5) * (1 - np.exp(-t * 600)) / 1.8
def whoosh(dur, hi=1200):
    n = int(SR * dur); X = np.fft.rfft(rng.standard_normal(n)); fr = np.fft.rfftfreq(n, 1 / SR)
    X *= 1 / (1 + (fr / hi) ** 4) / (1 + (250 / np.maximum(fr, 1)) ** 4); x = np.fft.irfft(X, n); tt = np.linspace(0, 1, n)
    return x * np.sin(np.pi * tt) ** 2 / np.max(np.abs(x))
def boom():
    t = np.arange(int(SR * 1.2)) / SR; f = 40 + 70 * np.exp(-t * 9); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
last = [-1]
def key(t, g=.45, raw=False):
    k = rng.integers(len(KEYS))
    while k == last[0]: k = rng.integers(len(KEYS))
    last[0] = k; add(t, KEYS[k], g * rng.uniform(.75, 1.1), raw)
# переходы
for t in (3.05, 5.5, 11.8, 16.95, 19.7, 20.0, 25.2, 31.0, 32.6, 34.0, 36.4): add(t - .12, whoosh(.5), .16)
for t in (5.75, 8.9, 9.95, 13.3, 20.0, 21.8, 25.2, 26.15): add(t - .05, whoosh(.35, 2000), .07)
add(0.0, whoosh(1.4, 700), .12); add(0.15, boom(), .3)
# хук: радар находит каналы (пинги)
for t in (.45, .8, 1.15, 1.5): add(t, ding(1760), .10); add(t, tock(660, .1), .12)
add(2.75, whoosh(.45, 2500), .14)
# карточки вылетают + счётчики
for i in range(4): add(3.1 + i * .08, tock(520 + i * 120, .1), .14)
for j in range(10): add(3.3 + j * .09, tock(1500, .02), .035)
add(3.6, boom(), .18)
# печать
for i in range(13): key(M(6.0) + i * .077, raw=True)
for i in range(12): key(M(20.2) + i * .045, .35, raw=True)
for i in range(11): key(M(25.4) + i * .045, .35, raw=True)
for i in range(10): key(M(31.2) + i * .05, .35, raw=True)
# клики
for t in (7.65, 9.55, 10.95, 21.45, 27.2, 38.55): add(t, tock(520), .26)
for t in (7.7, 20.85, 25.95, 31.75, 31.95, 32.15): add(t, tock(1100, .05), .09)
# результаты: счётчик, карточка, ×186
for j in range(12): add(12.0 + j * .11, tock(1500, .02), .035)
add(12.0, ding(1320), .16); add(14.2, whoosh(.5, 1500), .12); add(15.9, boom(), .3); add(15.9, ding(990), .14)
# светлый слайд
for j in range(10): add(17.3 + j * .11, tock(1500, .02), .04)
add(18.4, ding(1320), .2); add(18.2, whoosh(.8, 1800), .08)
# анализ: плитки
for i in range(4): add(22.8 + i * .15, tock(760, .07), .09)
for t in (26.4, 26.75):
    for j in range(7): add(t + j * .08, tock(1500, .02), .035)
for i in range(3): add(27.7 + i * .3, tock(760, .07), .09)
# слежка: мини-радар
add(32.7, boom(), .2)
for i in range(3): add(32.85 + i * .12, ding(1320 + i * 220), .08)
# лента + уведомление
for i in range(3): add(34.3 + i * .22, tock(760, .06), .08)
add(34.9, ding(1760), .18)
# финал
add(36.55, boom(), .45); add(36.6, ding(990), .14); add(37.3, tock(760, .08), .1)
p = "/tmp/claude-0/s/528700751458/scratchpad/radar5_sfx.wav"
w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc = (f"[1:a]atrim=0:{D},{AF},apad=pad_dur=4,loudnorm=I=-19:TP=-4[mu];[2:a]{AF}[fx];"
      f"[mu][fx]amix=inputs=2:duration=first:normalize=0,afade=out:st={D-1.2}:d=1.2,apad=pad_dur=4,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
r = subprocess.run(["ffmpeg", "-y", "-i", "/home/user/Giolo-/hf_ui_test/out/radar5.mp4", "-i", f"{S}/forge_radar/музыка_radar60.wav", "-i", p, "-filter_complex", fc,
                    "-map", "0:v", "-map", "[a]", "-t", str(D), "-c:v", "libx264", "-b:v", "8M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], capture_output=True, text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
print(OUT)
