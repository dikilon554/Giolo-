"""Сборка motion-видео Forge Radar: видео HyperFrames + своя музыка + синтез звуков (клики, клавиши, переходы)."""
import numpy as np, wave, glob, subprocess, os, sys
SR = 48000; D = 30.0; S = "/home/user/Giolo-/исходники"
OUT = f"/home/user/Giolo-/монтаж_2026-12-20/forge_radar/{os.environ['OUT_NAME']}.mp4"; assert not os.path.exists(OUT)
rng = np.random.default_rng(5); sfx = np.zeros(int(SR * (D + 1)))
def rd(p):
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(float) / 32768; w.close(); return a
KEYS = [rd(p) for p in sorted(glob.glob(f"{S}/звуки/клавиши/*.wav"))]
def add(t, x, g):
    i = int(t * SR); m = min(len(x), len(sfx) - i); sfx[i:i + m] += g * x[:m]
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
def key(t, g=.45):
    k = rng.integers(len(KEYS))
    while k == last[0]: k = rng.integers(len(KEYS))
    last[0] = k; add(t, KEYS[k], g * rng.uniform(.75, 1.1))
for t in (2.5, 7.0, 11.5, 16.5, 20.0, 23.5, 26.3): add(t - .15, whoosh(.5), .16)
add(0.0, whoosh(1.2, 700), .12)
for t in (.35, .7, 1.05): add(t, tock(880, .1), .12)
for i in range(7): key(3.15 + i * .1)
for i in range(12): key(16.8 + i * .05, .35)
for t in (4.2, 4.9, 5.7, 18.5, 22.0, 28.9): add(t, tock(520), .26)
for i in range(4): add(7.3 + i * .15, tock(760, .07), .10)
add(14.8, ding(1320), .22); add(25.0, ding(1760), .2)
for i in range(5): add(17.5 + i * .16, tock(1100, .05), .07)
for t0 in (20.4, 20.85, 21.3):
    for j in range(8): add(t0 + j * .08, tock(1500, .02), .035)
for i in range(4): add(22.15 + i * .18, tock(900, .05), .06)
for i in range(3): add(23.8 + i * .35, tock(760, .07), .09)
add(26.5, boom(), .45); add(26.55, ding(990), .14); add(27.9, tock(760, .08), .1)
p = "/tmp/claude-0/s/528700751458/scratchpad/radar_sfx.wav"
w = wave.open(p, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(sfx, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
AF = f"aresample={SR},aformat=channel_layouts=stereo"
fc = (f"[1:a]atrim=0:{D},{AF},apad=pad_dur=4,loudnorm=I=-19:TP=-4[mu];[2:a]{AF}[fx];"
      f"[mu][fx]amix=inputs=2:duration=first:normalize=0,afade=out:st={D-1.2}:d=1.2,apad=pad_dur=4,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
r = subprocess.run(["ffmpeg", "-y", "-i", "/home/user/Giolo-/hf_ui_test/out/radar.mp4", "-i", f"{S}/forge_radar/музыка_radar.wav", "-i", p, "-filter_complex", fc,
                    "-map", "0:v", "-map", "[a]", "-t", str(D), "-c:v", "libx264", "-b:v", "8M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", OUT], capture_output=True, text=True)
if r.returncode: print(r.stderr[-2000:]); sys.exit(1)
print(OUT)
