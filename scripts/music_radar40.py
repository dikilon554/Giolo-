"""Синтез музыки для motion-видео Forge Radar (30 с, 124 BPM, свой синтез — разрешённая музыка).
Структура подогнана под монтаж: 0–4.7 хук (тихо: пэд+хэты), 4.7 вход полностью, 44.3–45.3 подъём перед
заставкой Forge Vision, 45.3 удар, дальше полный бит, затухание в конце.
Запуск: /home/user/gigaam-venv/bin/python scripts/music33.py  ->  исходники/forge_radar/музыка_radar40.wav
"""
import numpy as np, wave
SR = 48000; DUR = 40.0; BPM = 124; B = 60 / BPM; N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)
def put(x, t, g=1.0, pan=0.0):
    i = int(t * SR); n = min(len(x), N - i)
    if n <= 0: return
    L[i:i + n] += x[:n] * g * (1 - max(pan, 0)); R[i:i + n] += x[:n] * g * (1 + min(pan, 0))
def env(n, a, d):
    t = np.arange(n) / SR; return (1 - np.exp(-t / max(a, 1e-4))) * np.exp(-t / d)
def lp(x, fc):  # простой однополюсный ФНЧ
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def kick():
    n = int(0.45 * SR); t = np.arange(n) / SR
    f = 48 + 110 * np.exp(-t * 32); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.tanh(1.6 * np.sin(ph) * np.exp(-t * 7.5)) + 0.25 * rng.standard_normal(n) * np.exp(-t * 300)
def clap():
    n = int(0.3 * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X *= np.exp(-((fr - 1500) / 900) ** 2); x = np.fft.irfft(X, n)
    e = np.exp(-t * 22) + 0.6 * np.exp(-((t - 0.012) * 400) ** 2) + 0.5 * np.exp(-((t - 0.024) * 400) ** 2)
    return x / np.max(np.abs(x)) * e
def hat(open_=False):
    n = int((0.22 if open_ else 0.05) * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X *= (fr > 7000); x = np.fft.irfft(X, n)
    return x / np.max(np.abs(x)) * np.exp(-t * (14 if open_ else 70))
def saw(f, n, det=0.0):
    t = np.arange(n) / SR; y = 0
    for d in (-det, 0, det): y = y + 2 * ((t * f * (1 + d)) % 1) - 1
    return y / 3
K, C, H, HO = kick(), clap(), hat(), hat(True)
# аккорды: Am F C G (корни и трезвучия)
prog = [(57, [57, 60, 64]), (53, [53, 57, 60]), (48, [55, 60, 64]), (55, [55, 59, 62])]
mf = lambda m: 440 * 2 ** ((m - 69) / 12)
bar = 4 * B; nbars = int(DUR / bar) + 1
HOOK, RISE, IMPACT, OUTRO = 0.5, 35.45, 36.55, 38.8
duck = np.ones(N)
for b in range(nbars):
    t0 = b * bar; root, chord = prog[b % 4]
    full = t0 + bar > HOOK and not (RISE <= t0 < IMPACT)
    for q in range(4):
        tq = t0 + q * B
        if tq >= DUR: break
        if tq >= HOOK and not (RISE <= tq < IMPACT):
            put(K, tq, 0.9)
            i = int(tq * SR); n = min(int(0.22 * SR), N - i)
            duck[i:i + n] = np.minimum(duck[i:i + n], 0.35 + 0.65 * (np.arange(n) / n) ** 0.6)
            if q in (1, 3): put(C, tq, 0.35, 0.05)
        for s in range(4):  # шестнадцатые хэты
            ts = tq + s * B / 4; v = (0.22 if s == 2 else 0.11) * (0.8 + 0.4 * rng.random())
            if ts < DUR: put(HO if (s == 2 and q == 3) else H, ts, v * (0.6 if tq < HOOK else 1), 0.25 if s % 2 else -0.2)
        # бас: восьмые с октавой
        if tq >= HOOK:
            for e in range(2):
                te = tq + e * B / 2; n = int(B / 2 * SR * 0.9)
                m = root - 24 + (12 if (e == 1 and q % 2 == 1) else 0)
                x = lp(saw(mf(m), n, 0.003), 420) * env(n, 0.004, 0.18) * 1.4
                put(np.tanh(x * 1.5), te, 0.55)
    # пэд на весь такт (тише в хуке)
    n = int(bar * SR)
    pad = sum(lp(saw(mf(mm), n, 0.006), 1200) for mm in chord) / 3
    a = np.minimum(np.arange(n) / (0.25 * SR), 1) * np.minimum((n - np.arange(n)) / (0.2 * SR), 1)
    put(pad * a, t0, 0.20 if t0 + bar > HOOK else 0.28, 0.0)
    # арпеджио-«пиклы» шестнадцатыми (с хука)
    if t0 + bar > HOOK:
        notes = chord + [chord[0] + 12, chord[1] + 12]
        for s in range(16):
            ts = t0 + s * B / 4
            if ts < HOOK or RISE <= ts < IMPACT or ts >= DUR: continue
            m = notes[(s * 3 + b) % len(notes)] + 12; nn = int(0.16 * SR)
            x = lp(saw(mf(m), nn, 0.004), 2600) * env(nn, 0.002, 0.07)
            put(x, ts, 0.16, -0.35 if s % 2 else 0.35)
# подъём перед заставкой: шум с растущим фильтром + удар
n = int((IMPACT - RISE) * SR); t = np.arange(n) / SR; x = rng.standard_normal(n)
x = lp(x, 300) * 0 + np.diff(np.concatenate([[0], lp(x, 4000)])) * 0
sw = np.zeros(n); s = 0.0
for i in range(n):
    fc = 200 + 7000 * (i / n) ** 2; a = np.exp(-2 * np.pi * fc / SR); s = (1 - a) * rng.standard_normal() + a * s; sw[i] = s
put(sw / np.max(np.abs(sw)) * (t / t[-1]) ** 2, RISE, 0.35)
imp = kick() * 1.2; put(imp, IMPACT, 1.0); put(lp(rng.standard_normal(int(1.2 * SR)), 900) * env(int(1.2 * SR), 0.002, 0.35) * 3, IMPACT, 0.5)
# сайдчейн на всё, кроме бочки: применяем к сумме, затем добавляем бочку отдельно — упрощённо: мягкое приседание
L *= 0.6 + 0.4 * duck; R *= 0.6 + 0.4 * duck
# общий фейд и нормализация
fade = np.ones(N); fi = int(0.4 * SR); fo = int((DUR - OUTRO) * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo)
L *= fade; R *= fade
m = max(np.max(np.abs(L)), np.max(np.abs(R))); L, R = L / m * 0.9, R / m * 0.9
st = (np.clip(np.stack([L, R], 1), -1, 1) * 32767).astype(np.int16)
w = wave.open("/home/user/Giolo-/исходники/forge_radar/музыка_radar40.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes()); w.close()
print("ok")
