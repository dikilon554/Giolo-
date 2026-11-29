#!/usr/bin/env python3
"""«Земля остановилась на 5 секунд» (22 с, 4 картинки 16:9 → вертикаль 1080×1920, субтитры, без музыки).
Человек — марионетка (голова+торс, руки, ноги вращаются вокруг суставов), фон — чистая плита, склеенная из картинок 1 и 3
(они совпадают попиксельно), поэтому человек и машины двигаются без «дыр». Камера — окно 9:16, ведущее героя.
1) 0–6.9   идёт по улице, машины едут; на «останавливается» всё замирает (толчок), на «пять секунд» наезд на лицо.
2) 6.5–12.5 Земля вращается и разгоняется на «1670 км/ч», звёзды смазываются; космос дополнен сверху/снизу.
3) 12.1–19.8 человека несёт: машет руками/ногами, на «остановится» рывок, дальше камера летит с ним (фон со смазом), мусор.
4) 19.4–конец машина кувыркается на камеру, пассажиры трясутся, обломки асфальта; удар на «снаряды».
Запуск: python scripts/animate_stop5.py SRC.mp4 WORDS.json OUT.mp4 [--preview t1,t2 DIR] [--range a b]"""
import os, sys, json, subprocess
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

SRC, WORDS, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PREVIEW = None; RANGE = None
CUT = "--cut13" in sys.argv          # первые 13.3 с: улица «живой комикс» (без марионетки) + Земля до конца фразы
END13 = 13.32
if "--preview" in sys.argv:
    i = sys.argv.index("--preview"); PREVIEW = [float(x) for x in sys.argv[i + 1].split(",")]; PDIR = sys.argv[i + 2]; os.makedirs(PDIR, exist_ok=True)
if "--range" in sys.argv:
    i = sys.argv.index("--range"); RANGE = (float(sys.argv[i + 1]), float(sys.argv[i + 2]))
OW, OH, FPS = 1080, 1920, 25
SW, SH = 1280, 720
DUR = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC],
                           capture_output=True, text=True).stdout)
N = int(DUR * FPS)
X12, X23, X34 = (6.48, 6.92), (12.08, 12.52), (19.44, 19.84)   # наплывы исходника (замер разницы кадров)
rng = np.random.default_rng(11)


def still(t):
    r = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-ss", str(t), "-i", SRC, "-frames:v", "1", "-vf",
                        "scale=in_color_matrix=bt709:in_range=tv:out_range=pc,format=rgb24", "-f", "rawvideo", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(SH, SW, 3).copy()


def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def ease_out(x): return 1 - (1 - np.clip(x, 0, 1)) ** 3
def ease_in(x): return np.clip(x, 0, 1) ** 2
def ease_io(x): return 0.5 - 0.5 * np.cos(np.pi * np.clip(x, 0, 1))
def A3(M): return np.vstack([M, [0, 0, 1]])
def T(dx, dy): return np.array([[1, 0, dx], [0, 1, dy], [0, 0, 1]], np.float64)
def Rz(deg, cx, cy, s=1.0): return A3(cv2.getRotationMatrix2D((float(cx), float(cy)), float(deg), float(s)))


def cam(cx, cy, z=1.0, base=OH / SH):
    s = base * z
    return np.array([[s, 0, OW / 2 - s * cx], [0, s, OH / 2 - s * cy], [0, 0, 1]], np.float64)


def warp(img, M3, interp=cv2.INTER_CUBIC, border=cv2.BORDER_REFLECT):
    return cv2.warpAffine(img, M3[:2], (OW, OH), flags=interp, borderMode=border)


def over(dst, rgba_out):
    a = rgba_out[..., 3:4]
    dst *= (1 - a); dst += rgba_out[..., :3] * a


def grabcut(img, rect=None, mask=None, it=8):
    if mask is None:
        m = np.zeros((SH, SW), np.uint8); cv2.grabCut(img, m, rect, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_RECT)
    else:
        m = mask.copy(); cv2.grabCut(img, m, None, np.zeros((1, 65)), np.zeros((1, 65)), it, cv2.GC_INIT_WITH_MASK)
    return np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)


def solid(m):
    n, l, s, _ = cv2.connectedComponentsWithStats(m)
    if n < 2: return m
    m = ((l == 1 + np.argmax(s[1:, 4])) * 255).astype(np.uint8)
    cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); f = np.zeros_like(m); cv2.drawContours(f, cs, -1, 255, -1)
    return f


def palette(pix, k):
    _, lab, c = cv2.kmeans(pix.reshape(-1, 3).astype(np.float32), k, None, (3, 20, 1.0), 3, cv2.KMEANS_PP_CENTERS)
    return c[np.argsort(-np.bincount(lab.ravel(), minlength=k))]


def rgba(img, mask, feather=1.3):
    a = cv2.GaussianBlur(mask.astype(np.float32) / 255, (0, 0), feather)
    return np.dstack([img.astype(np.float32), a])


def poly(pts):
    m = np.zeros((SH, SW), np.uint8); cv2.fillPoly(m, [np.int32(pts)], 255); return m


def g2s(pts, x0, y0, k=2.0):          # координаты с крупной сетки (×2) → исходник
    return [(x0 + X / k, y0 + Y / k) for X, Y in pts]


def shake(t, hits, amp, decay=9.0, fx=19, fy=15):
    sx = sy = 0.0
    for th, a in hits:
        te = t - th
        if 0 <= te < 0.7:
            d = np.exp(-te * decay); sx += a * amp * d * np.sin(2 * np.pi * fx * te); sy += a * amp * 0.8 * d * np.sin(2 * np.pi * fy * te + 1)
    return sx, sy


SPR = {}
def blob(r, soft):
    key = (round(r * 2) / 2, soft)
    if key not in SPR:
        k = max(key[0], 0.5); s = int(k * 6) | 1; c = s // 2; yy, xx = np.mgrid[0:s, 0:s]
        d = np.sqrt((xx - c) ** 2 + (yy - c) ** 2) / k
        SPR[key] = (np.exp(-(d ** 2) / (2 * 0.75 ** 2)) if soft else np.clip((1.05 - d) / 0.25, 0, 1)).astype(np.float32)
    return SPR[key]


def stamp(lay, x, y, s, col, a):
    sh, sw = s.shape; xa, ya = int(x) - sw // 2, int(y) - sh // 2
    if xa < 0 or ya < 0 or xa + sw > OW or ya + sh > OH: return
    lay[ya:ya + sh, xa:xa + sw] = lay[ya:ya + sh, xa:xa + sw] * (1 - s[..., None] * a) + s[..., None] * a * col


def chip(sz, ang, col, aspect=0.6):
    s = int(sz * 2.6) | 1; im = np.zeros((s, s), np.float32); c = s / 2
    pts = np.array([[-1, -aspect], [0.7, -aspect * 1.1], [1, aspect * 0.6], [-0.6, aspect]]) * sz
    R = np.array([[np.cos(ang), -np.sin(ang)], [np.sin(ang), np.cos(ang)]]); pts = pts @ R.T + c
    cv2.fillPoly(im, [np.int32(pts * 4)], 1.0, cv2.LINE_AA, shift=2); return im


# ============================================================ материалы и чистая плита
S1, S2, S3, S4 = still(3.0), still(10.0), still(16.0), still(21.5)
# маски людей: грубый контур (по сетке) ∩ цвета человека ∩ «картинки различаются» (1 и 3 совпадают попиксельно)
HULL1 = np.int32(g2s([(330, 36), (440, 86), (446, 200), (366, 300), (384, 330), (424, 368), (494, 388), (572, 370), (610, 420), (552, 474), (506, 478), (424, 532), (384, 600), (422, 750), (428, 924), (484, 952), (484, 1004), (336, 1004), (336, 930), (300, 724), (234, 920), (234, 1004), (90, 1004), (106, 880), (176, 700), (160, 604), (150, 646), (46, 636), (46, 556), (98, 466), (196, 328), (276, 300), (208, 206), (212, 116)], 320, 160))
HULL3 = np.int32(g2s([(60, 60), (210, 26), (236, 128), (372, 196), (436, 186), (446, 104), (520, 44), (646, 64), (696, 110), (696, 244), (646, 312), (822, 300), (862, 236), (946, 256), (924, 344), (882, 380), (830, 386), (604, 414), (526, 612), (474, 604), (414, 772), (296, 926), (300, 1050), (186, 1050), (190, 924), (240, 872), (318, 728), (300, 704), (134, 878), (134, 994), (28, 994), (24, 846), (82, 810), (198, 646), (256, 560), (266, 468), (330, 350), (170, 232), (80, 200)], 460, 100))
h1 = poly(HULL1); h3 = poly(HULL3)
d13 = cv2.GaussianBlur(np.abs(S1.astype(np.float32) - S3.astype(np.float32)).max(2), (0, 0), 1.0); U13 = d13 > 20; strong = d13 > 40


def man_mask(img, hull, other, ylim):
    hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV); Hh, Ss, V = [hsv[..., i].astype(int) for i in range(3)]
    rows = np.arange(SH)[:, None] < ylim
    like = (V < 62) | ((Ss < 45) & (V < 235) & rows) | ((Hh >= 3) & (Hh <= 25) & (Ss > 35) & (V < 140)) | ((V > 190) & (Ss < 35))
    allow = U13 | (other > 0)
    m = ((hull > 0) & like & allow).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    dark = ((V < 62) & (hull > 0) & allow).astype(np.uint8) * 255
    mo = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
    m = mo | (dark & cv2.dilate(mo, np.ones((21, 21), np.uint8))); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
    n, l, s, _ = cv2.connectedComponentsWithStats(m); m = ((l == 1 + np.argmax(s[1:, 4])) * 255).astype(np.uint8)
    inv = (m == 0).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(inv, connectivity=4)
    for i in range(1, n):
        if s[i, 4] < 700 and s[i, 0] > 0 and s[i, 1] > 0: m[l == i] = 255          # глаза и мелкие дырки
    return m & hull


z0 = np.zeros((SH, SW), np.uint8)
p1 = man_mask(S1, h1, z0, 468); p3 = man_mask(S3, h3, z0, 418)
man1 = man_mask(S1, h1, cv2.dilate(p3, np.ones((9, 9), np.uint8)), 468)
man3 = man_mask(S3, h3, cv2.dilate(p1, np.ones((9, 9), np.uint8)), 418)
for _m in (man1, man3): _m[:] = ((cv2.GaussianBlur(_m.astype(np.float32), (0, 0), 1.6) > 127) * 255).astype(np.uint8)   # скруглить края
car3 = solid(grabcut(S3, (690, 410, 290, 115)))
car3[man3 > 0] = 0
L1 = cv2.cvtColor(S1, cv2.COLOR_RGB2LAB)[..., 0].astype(np.float32); L3 = cv2.cvtColor(S3, cv2.COLOR_RGB2LAB)[..., 0].astype(np.float32)
dl = cv2.GaussianBlur(L1 - L3, (0, 0), 2); free = (man1 == 0) & (man3 == 0) & (car3 == 0)
sh1 = ((dl < -14) & free).astype(np.uint8) * 255; sh3 = ((dl > 14) & free).astype(np.uint8) * 255
for m in (sh1, sh3):
    m[:] = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m[:] = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((11, 11), np.uint8)); m[:int(SH * .55)] = 0
# мелкий мусор картинки 3 (бумажка, камешки) — отдельные спрайты
deb = (strong & (cv2.dilate(man1 | man3 | car3 | sh1 | sh3, np.ones((9, 9), np.uint8)) == 0)).astype(np.uint8) * 255
n_, lab_, st_, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(deb, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)))
DEB3 = [i for i in range(1, n_) if 25 < st_[i, 4] < 2500 and st_[i, 1] > 200 and st_[i, 2] < 90 and st_[i, 3] < 90]
deb3 = np.isin(lab_, DEB3).astype(np.uint8) * 255
obj1 = cv2.dilate(man1 | sh1, np.ones((7, 7), np.uint8)); obj3 = cv2.dilate(man3 | car3 | sh3 | deb3, np.ones((7, 7), np.uint8))
obj3[410:458, 316:398] = 255                                                   # бумажка картинки 3 (не в плиту)
P = S1.copy(); take = (obj1 > 0) & (obj3 == 0); P[take] = S3[take]
hole = ((obj1 > 0) & (obj3 > 0)).astype(np.uint8) * 255


def shift_fill(img, hole):
    """дырку закрываем копией соседнего участка той же стены/дороги (подбор сдвига по кольцу вокруг дырки)"""
    out = img.astype(np.float32).copy(); n, l, s, _ = cv2.connectedComponentsWithStats(cv2.dilate(hole, np.ones((5, 5), np.uint8)))
    bad = cv2.dilate(hole, np.ones((5, 5), np.uint8)) > 0
    for i in range(1, n):
        comp = (l == i); x, y, w, h = s[i, :4]
        ring = (cv2.dilate(comp.astype(np.uint8), np.ones((17, 17), np.uint8)) > 0) & ~comp & ~bad
        best = None
        for dy in range(-16, 17, 4):
            for dx in range(-200, 201, 4):
                if abs(dx) < max(8, w // 2) and abs(dy) < max(8, h // 2): continue
                ys_, xs_ = np.where(ring | comp); ys2, xs2 = ys_ + dy, xs_ + dx
                if ys2.min() < 0 or xs2.min() < 0 or ys2.max() >= SH or xs2.max() >= SW: continue
                if bad[ys2, xs2].any(): continue
                ry, rx = np.where(ring); c = np.abs(out[ry, rx] - out[ry + dy, rx + dx]).mean()
                if best is None or c < best[0]: best = (c, dx, dy)
        if best is None:
            out = cv2.inpaint(np.clip(out, 0, 255).astype(np.uint8), comp.astype(np.uint8) * 255, 6, cv2.INPAINT_TELEA).astype(np.float32); continue
        _, dx, dy = best; ys_, xs_ = np.where(comp); print(f'  дырка {w}x{h} у ({x},{y}): сдвиг ({dx},{dy}), ошибка {best[0]:.1f}')
        fe = cv2.GaussianBlur(comp.astype(np.float32), (0, 0), 1.5)
        sh_img = cv2.warpAffine(out, np.float32([[1, 0, -dx], [0, 1, -dy]]), (SW, SH), borderMode=cv2.BORDER_REFLECT)
        out = out * (1 - fe[..., None]) + sh_img * fe[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)


def fsr_fill(img, hole):
    """закраска FSR (частотная реконструкция): держит линии и плоские заливки лучше, чем Telea"""
    m = (cv2.dilate(hole, np.ones((5, 5), np.uint8)) == 0).astype(np.uint8)       # 1 — известные пиксели
    out = np.zeros_like(img); cv2.xphoto.inpaint(img, m, out, cv2.xphoto.INPAINT_FSR_FAST); return out


P = fsr_fill(P, hole) if os.environ.get("FILL", "fsr") == "fsr" else shift_fill(P, hole)
# машины на дальнем бордюре картинки 1 — поедут влево
cars1 = np.zeros((SH, SW), np.uint8)
for r in [(527, 430, 92, 58), (598, 432, 58, 52), (636, 430, 60, 52)]:
    cars1 |= grabcut(S1, r, it=6)
cars1[obj1 > 0] = 0; cars1 = cv2.morphologyEx(cars1, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
cars1[:] = 0                                                                     # дальние машины стоят (их закраска давала пятно)
PLATE = P.astype(np.float32)
if os.environ.get("DEBUG_PLATE"): cv2.imwrite(os.environ["DEBUG_PLATE"], cv2.cvtColor(PLATE.astype(np.uint8), cv2.COLOR_RGB2BGR))
SHR1 = np.clip(cv2.GaussianBlur(np.where(sh1[..., None] > 0, (S1.astype(np.float32) + 1) / (PLATE + 1), 1.0), (0, 0), 1.5), 0.2, 1.0)
SHR3 = np.clip(cv2.GaussianBlur(np.where(sh3[..., None] > 0, (S3.astype(np.float32) + 1) / (PLATE + 1), 1.0), (0, 0), 1.5), 0.2, 1.0)
ASPH = palette(PLATE[560:720, 600:1280][::3, ::3], 4)                       # цвета асфальта — пыль и обломки
DUSTC = ASPH[np.argsort(-ASPH.sum(1))][:2]; CHIPC = palette(S4[540:720, 0:500][::2, ::2], 6); CHIPC = CHIPC[np.argsort(CHIPC.sum(1))][:2]
print("асфальт:", ASPH.astype(int).tolist(), "обломки:", CHIPC.astype(int).tolist())


# ============================================================ марионетки
def rig(img, man, parts, head=None, base_keep_r=30):
    """parts: name -> (polygon_src, pivot, z) ; z<0 — за туловищем. Возвращает базу и части (RGBA, полные кадры исходника)."""
    out = {}; base = man.copy(); names = list(parts)
    # расстояние до каждого полигона; пиксель человека в пределах 14 px от полигона уходит ближайшей части
    dist = np.stack([cv2.distanceTransform(255 - poly(parts[n][0]), cv2.DIST_L2, 5) for n in names])
    near = dist.min(0) < 8; owner = dist.argmin(0)
    if head is not None:
        hd = np.zeros_like(man); cv2.circle(hd, (int(head[0]), int(head[1])), int(head[2]), 255, -1); near &= hd == 0
    for k, name in enumerate(names):
        pts, piv, z = parts[name]
        pm = ((owner == k) & near & (man > 0)).astype(np.uint8) * 255
        keep = np.zeros_like(man); cv2.circle(keep, (int(piv[0]), int(piv[1])), base_keep_r, 255, -1)
        base[(pm > 0) & (keep == 0)] = 0
        out[name] = (rgba(img, pm | (keep & man)), piv, z)
    n_, l_, s_, _ = cv2.connectedComponentsWithStats(base)                    # обрывки в базе — к ближайшей части
    if n_ > 2:
        big = 1 + np.argmax(s_[1:, 4])
        for i in range(1, n_):
            if i == big: continue
            k = int(np.bincount(owner[l_ == i]).argmax()); nm = names[k]
            spr, piv, z = out[nm]; spr = spr.copy(); spr[l_ == i, 3] = 1.0; spr[l_ == i, :3] = img[l_ == i]; out[nm] = (spr, piv, z); base[l_ == i] = 0
    return rgba(img, base), out


# поза 1 (идёт): сетка g1, x0=320, y0=160
P1 = {
    "leg_back": (g2s([(290, 585), (378, 585), (418, 750), (424, 930), (476, 958), (476, 1000), (340, 1000), (342, 930), (298, 720)], 320, 160), (487, 458), -2),
    "leg_front": (g2s([(200, 585), (305, 585), (292, 700), (224, 915), (228, 1000), (96, 1000), (112, 888), (150, 866), (182, 700)], 320, 160), (455, 458), -1),
    "arm_L": (g2s([(214, 326), (262, 356), (180, 560), (146, 646), (50, 616), (88, 540), (146, 420)], 320, 160), (436, 333), 1),
    "arm_R": (g2s([(372, 346), (420, 372), (488, 420), (500, 392), (566, 378), (600, 420), (546, 466), (502, 474), (420, 526), (366, 476)], 320, 160), (512, 334), 1),
}
BASE1, PARTS1 = rig(S1, man1, P1, head=(485, 258, 62))
# поза 3 (летит): сетка g3, x0=460, y0=100
P3 = {
    "leg_A": (g2s([(266, 556), (386, 576), (322, 704), (124, 872), (128, 984), (40, 984), (36, 856), (88, 816), (206, 648)], 460, 100), (625, 396), -2),
    "leg_B": (g2s([(366, 576), (466, 586), (404, 762), (284, 922), (290, 1044), (192, 1044), (198, 928), (248, 878), (326, 728)], 460, 100), (670, 400), -1),
    "arm_up": (g2s([(84, 76), (194, 52), (206, 148), (334, 246), (456, 296), (436, 366), (330, 324), (176, 204), (104, 184)], 460, 100), (668, 266), 1),
    "arm_out": (g2s([(540, 326), (820, 312), (862, 246), (936, 266), (906, 332), (884, 368), (830, 374), (600, 404), (540, 404)], 460, 100), (742, 272), 1),
}
BASE3, PARTS3 = rig(S3, man3, P3, head=(738, 205, 68))


def draw_puppet(dst, M_cam, M_body, base, parts, angles):
    for name, (spr, piv, z) in sorted(parts.items(), key=lambda kv: kv[1][2]):
        if z >= 0: continue
        over(dst, warp(spr, M_cam @ M_body @ Rz(angles.get(name, 0), *piv), border=cv2.BORDER_CONSTANT))
    over(dst, warp(base, M_cam @ M_body, border=cv2.BORDER_CONSTANT))
    for name, (spr, piv, z) in sorted(parts.items(), key=lambda kv: kv[1][2]):
        if z < 0: continue
        over(dst, warp(spr, M_cam @ M_body @ Rz(angles.get(name, 0), *piv), border=cv2.BORDER_CONSTANT))


CARS1 = rgba(S1, cars1)
CAR3 = rgba(S3, car3)
DEB3S = rgba(S3, deb3)

# ============================================================ сцена 1: идёт по улице
T_STOP = 3.81            # «останавливается»
WALK_V = 62.0            # px/с исходника, шаг 1.0 с на два шага


def walk_phase(t):
    """фаза походки (радианы) и смещение: замедление с 2.9 с, замирание на 3.81"""
    tt = min(t, T_STOP)
    # скорость: 1 до 2.9, линейно к 0.55 к 3.81
    def v(x): return 1.0 if x < 2.9 else 1.0 - 0.45 * (x - 2.9) / (T_STOP - 2.9)
    xs = np.linspace(0, tt, 200); vv = np.array([v(x) for x in xs]); dist = float(np.sum((vv[1:] + vv[:-1]) / 2 * np.diff(xs))) if tt > 0 else 0.0
    return 2 * np.pi * dist / 1.0, dist * WALK_V


def frame1(t):
    ph, dx = walk_phase(t)
    stride = 7.5 * np.sin(ph); bob = -6.0 * np.abs(np.cos(ph)) + 3.0
    lean = 1.2 * np.sin(2 * ph)
    look = 4.0 * smooth((t - 2.6) / 0.6)              # «и вдруг» — голова/корпус чуть разворачивается
    angles = {"leg_front": -stride, "leg_back": stride, "arm_L": 6.5 * np.sin(ph), "arm_R": -5.0 * np.sin(ph) + look}
    hx, hy = 485 - dx, 400 + bob
    M_body = T(-dx, bob) @ Rz(lean, 470, 455)
    # камера ведёт героя с небольшим запаздыванием, на «пять секунд» — наезд к лицу
    _, dxl = walk_phase(max(t - 0.25, 0))
    ccx = 485 - dxl * 0.92 + 10; ccy = 360
    z = 1.0 + 0.045 * ease_out((t - T_STOP) / 0.25) * np.exp(-max(t - T_STOP - 0.25, 0) * 3)   # «удар» на остановке
    zf = 0.20 * ease_io((t - 4.75) / 2.0)                                                       # наезд на лицо
    ccy -= 70 * ease_io((t - 4.75) / 2.0); ccx += (hx - ccx) * ease_io((t - 4.75) / 2.0) * 0.6
    half = SH * OW / OH / 2 / (z + zf); ccx = float(np.clip(ccx, half + 2, SW - half - 2))
    sx, sy = shake(t, [(T_STOP, 1.0)], 9, 10)
    M = T(sx, sy) @ cam(ccx, ccy, z + zf)
    f = warp(PLATE, M)
    f *= warp(SHR1, M @ T(-dx, 0), border=cv2.BORDER_REPLICATE)          # тень идёт за героем
    cdx = -38 * smooth(min(t, T_STOP) / T_STOP) - 0.0                     # дальние машины едут влево и замирают
    nose = 1.5 * np.exp(-max(t - T_STOP, 0) * 6) * (t >= T_STOP)
    over(f, warp(CARS1, M @ T(cdx, nose), border=cv2.BORDER_CONSTANT))
    draw_puppet(f, M, M_body, BASE1, PARTS1, angles)
    # пыль из-под ног на внезапной остановке (цвет асфальта)
    te = t - T_STOP
    if 0 <= te < 1.2:
        for i in range(26):
            r_ = np.random.default_rng(100 + i); ang = r_.uniform(np.pi * 0.95, np.pi * 2.05); sp = r_.uniform(30, 120)
            x = 410 - dx + r_.uniform(-50, 90) + np.cos(ang) * sp * ease_out(te / 1.2); y = 655 + np.sin(ang) * sp * 0.35 * ease_out(te / 1.2)
            p = M @ np.array([x, y, 1]); stamp(f, p[0], p[1], blob(r_.uniform(8, 18), 1), DUSTC[i % 2], 0.33 * (1 - te / 1.2))
    return f


# ============================================================ сцена 2: Земля
ECX, ECY, ER = 639.5, 359.5, 247.6
PADY = 220
S2f = S2.astype(np.float32); gn = np.random.default_rng(3)
def pad_band(rows, n, top):
    base = cv2.GaussianBlur(rows.mean(0, keepdims=True), (0, 0), sigmaX=25, sigmaY=0)[0]      # цвет края космоса по столбцам
    k = np.linspace(1, 0, n)[:, None, None] if top else np.linspace(0, 1, n)[:, None, None]  # 1 у края кадра
    band = base[None] * (1 - 0.30 * k) + gn.normal(0, 2.6, (n, SW, 3))                          # темнее к краю + зерно исходника
    return band.astype(np.float32)
S2p = np.vstack([pad_band(S2f[:30], PADY, True), S2f, pad_band(S2f[-30:], PADY, False)])
H2 = S2p.shape[0]; ecy = ECY + PADY
ys, xs = np.mgrid[0:H2, 0:SW].astype(np.float32)
RHO2 = np.sqrt((xs - ECX) ** 2 + (ys - ecy) ** 2) / ER
# фон без шара (для дрейфа туманности)
BG2 = cv2.inpaint(np.clip(S2p, 0, 255).astype(np.uint8), (RHO2 < 1.06).astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
R = ER * 0.995
x1, x2, y1, y2 = int(ECX - R - 6), int(ECX + R + 6), int(ecy - R - 6), int(ecy + R + 6)
gy, gx = np.mgrid[y1:y2, x1:x2].astype(np.float32)
nx, ny = (gx - ECX) / R, (gy - ecy) / R; r2 = nx ** 2 + ny ** 2; inside = r2 < 1
Pn = np.stack([nx, ny, np.sqrt(np.clip(1 - r2, 0, 1))], -1)
Lum = S2p.mean(2); mk = np.zeros((H2, SW), np.float32); mk[y1:y2, x1:x2] = inside
Sh_full = cv2.GaussianBlur(Lum * mk, (0, 0), R * .2) / np.maximum(cv2.GaussianBlur(mk, (0, 0), R * .2), 1e-3)
alb = S2p / np.maximum(Sh_full, 12)[..., None]; albB = cv2.GaussianBlur(alb, (0, 0), R * .035)
Shd = Sh_full[y1:y2, x1:x2]; edge = (np.clip((1 - np.sqrt(r2)) * R / 8, 0, 1) * inside)[..., None]
EARTH_A = np.zeros((H2, SW), np.float32); EARTH_A[RHO2 < 1.075] = 1; EARTH_A = cv2.GaussianBlur(EARTH_A, (0, 0), 4)
GLOW2 = np.median(S2p[(RHO2 > 1.0) & (RHO2 < 1.04)], 0)
print("свечение (сцена 2):", GLOW2.astype(int))


def rotm(th, a=14.0):
    a, t = np.deg2rad(a), np.deg2rad(th); k = np.array([np.sin(a), -np.cos(a), 0.0])
    K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + np.sin(t) * K + (1 - np.cos(t)) * (K @ K)


def sphere(th):
    Pp = Pn @ rotm(th).T; px, py = Pp[..., 0], Pp[..., 1]; rr = np.sqrt(px ** 2 + py ** 2)
    s = np.where(rr > 0.985, 0.985 / np.maximum(rr, 1e-6), 1.0)
    mx, my = (px * s * R + ECX).astype(np.float32), (py * s * R + ecy).astype(np.float32)
    A1 = cv2.remap(alb, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
    A2 = cv2.remap(albB, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    w = smooth((rr - 0.88) / 0.10)[..., None]
    return (A1 * (1 - w) + A2 * w) * Shd[..., None]


T2a, T2b = X12[0], (END13 if CUT else X23[1])
ts2 = np.arange(int(T2a * FPS), int(T2b * FPS) + 2) / FPS
v2 = np.array([2.5 if t < 9.29 else 2.5 + (2.0 if CUT else 3.5) * smooth((t - 9.29) / 1.3) for t in ts2])   # «вращается» → «со скоростью»
th2 = np.cumsum(v2) / FPS; th2 -= th2[-1] / 2
sv = np.array([10 if t < 9.29 else 10 + 150 * smooth((t - 9.6) / 1.4) for t in ts2]); drift2 = np.cumsum(sv) / FPS
NS = 220; ssx, ssy = rng.uniform(0, OW, NS), rng.uniform(0, OH, NS); ssr = rng.uniform(0.8, 1.9, NS)
ssb = rng.uniform(0.25, 0.8, NS); ssf = rng.uniform(1.5, 4, NS); ssp = rng.uniform(0, 6.28, NS); spar = rng.uniform(0.3, 1.0, NS)
_yy, _xx = np.mgrid[0:SH, 0:SW]
_sm = (S2.mean(2) > 150) & (np.hypot(_xx - ECX, _yy - ECY) > ER * 1.15)
STAR = np.clip(np.median(S2[_sm], 0), 180, 255).astype(np.float32) if _sm.sum() > 20 else np.array([225, 230, 250], np.float32)


def frame2(t):
    k = min(max(int(round((t - T2a) * FPS)), 0), len(th2) - 1)
    f = BG2.copy()
    # дрейф туманности: фон чуть смещается, шар неподвижен
    f = cv2.warpAffine(f, np.float32([[1, 0, -0.012 * drift2[k] * 3], [0, 1, 0]]), (SW, H2), borderMode=cv2.BORDER_REFLECT)
    e = S2p.copy(); e[y1:y2, x1:x2] = e[y1:y2, x1:x2] * (1 - edge) + sphere(th2[k]) * edge
    f = f * (1 - EARTH_A[..., None]) + e * EARTH_A[..., None]
    z = 1.0 + 0.10 * ease_io((t - T2a) / (T2b - T2a))
    M = cam(ECX, ecy, z, base=OW / (2 * ER * 1.16))
    out = warp(f, M)
    # звёзды: мерцают, на скорости текут и смазываются
    st = np.zeros((OH, OW, 3), np.float32); o = M @ np.array([ECX, ecy, 1]); rr_e = ER * M[0, 0] * 1.06
    for i in range(NS):
        X = (ssx[i] - spar[i] * drift2[k]) % OW; Y = ssy[i]
        if (X - o[0]) ** 2 + (Y - o[1]) ** 2 < rr_e ** 2: continue
        tw = 0.55 + 0.45 * np.sin(ssp[i] + ssf[i] * t * 2)
        stamp_add = blob(ssr[i], 1); sh, sw = stamp_add.shape; xa, ya = int(X) - sw // 2, int(Y) - sh // 2
        if 0 <= xa and 0 <= ya and xa + sw <= OW and ya + sh <= OH: st[ya:ya + sh, xa:xa + sw] += stamp_add[..., None] * ssb[i] * tw * STAR
    if sv[k] > 25:
        L = int(1 + sv[k] / 6); ker = np.zeros((1, 2 * L + 1), np.float32); ker[0, L:] = 1.0 / (L + 1)
        st = cv2.filter2D(st, -1, ker) * (1 + L * 0.3)
    out += st
    # на «1670 км/ч» атмосфера чуть ярче (в цвете ореола исходника)
    pulse = 0.25 * smooth((t - 10.9) / 0.4) * (1 - smooth((t - 12.3) / 0.4))
    if pulse > 0:
        oy, ox = np.mgrid[0:OH, 0:OW].astype(np.float32); rho = np.hypot(ox - o[0], oy - o[1]) / (ER * M[0, 0])
        out += (np.exp(-((rho - 1.02) / 0.03) ** 2) * pulse)[..., None] * GLOW2
    return out


# ============================================================ сцена 3: человека несёт
T_JERK = 14.94           # «остановится»


def fly_x(t):
    """смещение человека вправо (исходник, px)"""
    jerk = 36 * ease_out((t - T_JERK) / 0.18)
    fly = 470 * ease_in((t - 15.45) / 3.9) if t > 15.45 else 0.0
    drift = 14 * np.sin(2 * np.pi * 0.35 * (t - 12.0))
    return jerk + fly + drift


def frame3(t):
    u = t - 12.0
    flail = 1.0 + 0.5 * smooth((t - T_JERK) / 0.3)
    angles = {"arm_up": 10 * flail * np.sin(2 * np.pi * 2.1 * u), "arm_out": -9 * flail * np.sin(2 * np.pi * 2.4 * u + 1.1),
              "leg_A": 9 * flail * np.sin(2 * np.pi * 2.6 * u + 0.4), "leg_B": -10 * flail * np.sin(2 * np.pi * 2.6 * u + 2.0)}
    dx = fly_x(t); bob = 9 * np.sin(2 * np.pi * 0.8 * u) - 6 * ease_out((t - T_JERK) / 0.2)
    rot = -2.5 * np.sin(2 * np.pi * 0.5 * u) - 8 * smooth((t - T_JERK) / 0.5) - 6 * smooth((t - 16) / 3)
    M_body = T(dx, bob) @ Rz(rot, 700, 360)
    # камера летит за ним с запаздыванием
    cdx = fly_x(t - 0.18) * 0.85; ccx = min(700 + cdx, SW - SW * 0 - 203); ccy = 362
    v_cam = (fly_x(t) - fly_x(t - 1 / FPS)) * 0.85
    sx, sy = shake(t, [(T_JERK, 1.0)], 11, 8)
    M = T(sx, sy) @ cam(ccx, ccy, 1.0 + 0.03 * smooth((t - 12.1) / 7))
    f = warp(PLATE, M)
    f *= warp(SHR3, M @ T(dx * 0.6, 0), border=cv2.BORDER_REPLICATE)
    carx = 26 * smooth((t - 12.2) / 2.5) + 170 * ease_in((t - 15.2) / 4.3); carr = -1.5 * smooth((t - 15.2) / 3)
    over(f, warp(CAR3, M @ T(carx, 0) @ Rz(carr, 830, 470), border=cv2.BORDER_CONSTANT))
    # мусор картинки (бумажка/камешки) срывается и летит
    ddx = 60 * smooth((t - 12.3) / 2) + 520 * ease_in((t - 15.0) / 4.0); ddy = -18 * np.sin(2 * np.pi * 1.4 * u)
    over(f, warp(DEB3S, M @ T(ddx, ddy) @ Rz(25 * u, 350, 432), border=cv2.BORDER_CONSTANT))
    # смаз фона по скорости камеры
    blur = abs(v_cam) * M[0, 0]
    if blur > 2:
        L = int(min(blur * 0.9, 60)) | 1; ker = np.full((1, L), 1.0 / L, np.float32); f = cv2.filter2D(f, -1, ker)
    draw_puppet(f, M, M_body, BASE3, PARTS3, angles)
    # летящий мусор и пыль (цвета асфальта и обломков картинки)
    if t > T_JERK - 0.1:
        for i in range(34):
            r_ = np.random.default_rng(300 + i); t0 = T_JERK + r_.uniform(-0.1, 4.0); tt = t - t0
            if tt < 0: continue
            x = -60 + r_.uniform(900, 1700) * tt; y = r_.uniform(200, 1800) + 120 * np.sin(2 * np.pi * r_.uniform(0.8, 1.6) * tt) - 80 * tt
            if x > OW + 60: continue
            if i % 3 == 0: stamp(f, x, y, blob(r_.uniform(10, 22), 1), DUSTC[i % 2], 0.28)
            else: stamp(f, x, y, chip(r_.uniform(4, 9), r_.uniform(0, 6) + 9 * tt, CHIPC[i % 2]), CHIPC[i % 2], 0.95)
    return f


# ============================================================ сцена 4: машина-снаряд
car4 = solid(grabcut(S4, (270, 185, 605, 440)))
car4 = cv2.morphologyEx(car4, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
PL4 = cv2.inpaint(S4, cv2.dilate(car4, np.ones((11, 11), np.uint8)), 7, cv2.INPAINT_TELEA).astype(np.float32)
CAR4 = rgba(S4, car4)
CCX4, CCY4 = 570, 400
HEADS = [(540, 266, 34), (630, 306, 30)]
YY4, XX4 = np.mgrid[0:SH, 0:SW].astype(np.float32)
T_HIT = 21.36            # «снаряды»


def frame4(t):
    u = t - X34[0]
    # пассажиры трясутся: локальная деформация вокруг голов
    wx = np.zeros((SH, SW), np.float32); wy = np.zeros((SH, SW), np.float32)
    for j, (hx_, hy_, r) in enumerate(HEADS):
        sl = np.s_[hy_ - 3 * r:hy_ + 3 * r, hx_ - 3 * r:hx_ + 3 * r]
        g = np.exp(-(((XX4[sl] - hx_) ** 2 + (YY4[sl] - hy_) ** 2) / (2 * r * r)))
        wx[sl] += g * 5 * np.sin(2 * np.pi * (6.5 + j) * u + j); wy[sl] += g * 4 * np.sin(2 * np.pi * (7.7 - j) * u + 2 * j)
    car = cv2.remap(CAR4, (XX4 - wx), (YY4 - wy), cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
    # кувырок на камеру: рост, поворот носом вниз, лёгкое покачивание; на «снаряды» удар
    hit = ease_out((t - T_HIT) / 0.25)
    sc = 1.0 + 0.30 * ease_in(u / 2.6) + 0.10 * hit
    rot = -9 * ease_io(u / 2.6) - 3 * hit + 1.5 * np.sin(2 * np.pi * 3.1 * u)
    Mc = T(30 * ease_in(u / 2.6), 24 * ease_in(u / 2.6) - 10 * np.sin(np.pi * np.clip(u / 1.2, 0, 1))) @ Rz(rot, CCX4, CCY4, sc)
    sx, sy = shake(t, [(19.86, 0.5), (T_HIT, 1.25)], 10, 8)
    M = T(sx, sy) @ cam(CCX4 + 25 * ease_io(u / 2.6), 372, 1.0 + 0.05 * ease_io(u / 2.6))
    f = warp(PL4, M)
    over(f, warp(car, M @ Mc, border=cv2.BORDER_CONSTANT))
    # обломки асфальта и пыль из-под колёс (две волны: начало и «снаряды»)
    for wave, t0, n in ((0, X34[0] + 0.05, 30), (1, T_HIT, 44)):
        tt = t - t0
        if tt < 0: continue
        for i in range(n):
            r_ = np.random.default_rng(500 + wave * 100 + i)
            src = (760, 590) if i % 2 else (360, 470)
            ang = r_.uniform(-2.9, -0.2); sp = r_.uniform(250, 900) * (1.3 if wave else 1.0)
            x = src[0] + np.cos(ang) * sp * tt; y = src[1] + np.sin(ang) * sp * tt + 520 * tt * tt
            p = M @ np.array([x, y, 1])
            if i % 4 == 0:
                life = np.clip(1 - tt / 1.4, 0, 1); stamp(f, p[0], p[1], blob(r_.uniform(14, 34) * (1 + tt), 1), DUSTC[i % 2], 0.35 * life)
            elif tt < 1.6:
                stamp(f, p[0], p[1], chip(r_.uniform(5, 13), r_.uniform(0, 6) + 10 * tt, CHIPC[i % 2]), CHIPC[i % 2], 0.97)
    if 0 <= t - T_HIT < 0.10: f *= 1 + 0.08 * np.exp(-(t - T_HIT) / 0.04)
    return f


# ============================================================ субтитры (как утверждено: по слову, Montserrat ExtraBold 84, обводка 8, ключевые жёлтые)
FONT = ImageFont.truetype(f"{ROOT}/assets/fonts/Montserrat_800ExtraBold.ttf", 84)
YEL = (255, 214, 10); KEY = {"земля", "останавливается", "пять", "секунд", "проблема", "1670", "км/ч", "остановится", "инерции", "снаряды"}
ws = json.load(open(WORDS))
for w in ws: w["w"] = w["w"].replace("идешь", "идёшь").replace("все", "всё") if w["w"] in ("идешь", "все") else w["w"]
caps = []; i = 0
while i < len(ws):
    w = ws[i]
    if w["w"] == "тысячи":                               # «тысячи шестьсот семидесяти» → 1670, «километров в час» → км/ч
        caps.append([w["t"], "1670"]); i += 3
        caps.append([ws[i]["t"], "км/ч"]); i += 3; continue
    if len(w["w"]) == 1 and i + 1 < len(ws) and w["w"] not in ("и",):
        caps.append([w["t"], w["w"] + " " + ws[i + 1]["w"]]); i += 2; continue
    caps.append([w["t"], w["w"]]); i += 1
SIL = [(0.58, 0.98), (3.55, 3.80), (4.65, 5.01), (6.28, 6.80), (8.42, 8.93), (13.19, 13.46), (18.98, 19.42)]
for j, c in enumerate(caps):
    nxt = caps[j + 1][0] if j + 1 < len(caps) else DUR - 0.05
    end = nxt
    for a, b in SIL:
        if c[0] < a < nxt: end = min(end, a + 0.12)
    c.append(end)
CAPIMG = {}


def cap_img(text):
    if text not in CAPIMG:
        col = YEL if text in KEY or text.split()[-1] in KEY else (255, 255, 255)
        tw = int(FONT.getlength(text)) + 40; th = 84 + 60
        im = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.text((20, 18), text, font=FONT, fill=col + (255,), stroke_width=8, stroke_fill=(0, 0, 0, 255))
        CAPIMG[text] = np.array(im).astype(np.float32) / 255
    return CAPIMG[text]


CAP_Y = 1560


def draw_caption(f, t):
    for a, text, b in caps:
        if a <= t < b:
            e = t - a; sc = 1.0 + 0.18 * (1 - ease_out(e / 0.12))
            im = cap_img(text); h, w = im.shape[:2]; w1, h1 = int(w * sc), int(h * sc)
            if w1 > OW - 20: k = (OW - 20) / w1; w1, h1 = int(w1 * k), int(h1 * k)
            im = cv2.resize(im, (w1, h1), interpolation=cv2.INTER_CUBIC)
            x0, y0 = (OW - w1) // 2, CAP_Y - h1 // 2
            a_ = im[..., 3:4]; f[y0:y0 + h1, x0:x0 + w1] = f[y0:y0 + h1, x0:x0 + w1] * (1 - a_) + im[..., :3] * 255 * a_
            break


# ============================================================ сборка
def mix(fa, fb, t, rng_):
    a = (t - rng_[0]) / (rng_[1] - rng_[0]); return fa(t) * (1 - a) + fb(t) * a


def frame1c(t):
    """«живой комикс»: человек не режется, двигается только камера (проезд → стоп-удар → наезд на лицо)"""
    img = S1.astype(np.float32)
    walk = 1.0 if t < 2.6 else max(0.0, 1 - (t - 2.6) / (T_STOP - 2.6)) ** 1.5
    # проезд вправо (по направлению шага), к «и вдруг» камера замедляется, на «останавливается» встаёт
    def path(x):
        x = min(x, T_STOP); return 95 * (x / T_STOP) if x < 2.6 else 95 * (2.6 / T_STOP) + 95 * (1 / T_STOP) * (T_STOP - 2.6) * (1 - (1 - (x - 2.6) / (T_STOP - 2.6)) ** 2)
    ccx = 470 + path(t); ccy = 360
    bob = 2.2 * np.sin(2 * np.pi * 1.8 * t) * walk                         # лёгкое покачивание шага
    z = 1.02 + 0.04 * smooth(min(t, T_STOP) / T_STOP)
    punch = 0.07 * ease_out((t - T_STOP) / 0.08) * np.exp(-max(t - T_STOP - 0.08, 0) * 4.5)
    f_in = ease_io((t - 4.75) / 2.1)                                         # «всего на пять секунд» — наезд на лицо
    zz = z + punch + 0.32 * f_in
    ccx += (488 - ccx) * f_in; ccy += (285 - ccy) * f_in
    half = SH * OW / OH / 2 / zz; ccx = float(np.clip(ccx, half + 2, SW - half - 2))
    hv = SH / 2 / zz; ccy = float(np.clip(ccy, hv + 2, SH - hv - 2))
    sx, sy = shake(t, [(T_STOP, 1.0)], 10, 10)
    M = T(sx, sy + bob * OH / SH) @ cam(ccx, ccy, zz)
    f = warp(img, M, border=cv2.BORDER_REPLICATE)
    te = t - T_STOP                                                          # радиальный смаз удара 0.25 с
    if 0 <= te < 0.25:
        a = 1 - te / 0.25; acc = f.copy()
        for k, sc in enumerate((1.012, 1.024, 1.036)):
            acc += warp(img, T(sx, sy) @ cam(ccx, ccy, zz * (1 + (sc - 1) * a)), border=cv2.BORDER_REPLICATE)
        f = acc / 4
    return f


def render(t):
    if CUT:
        if t < X12[0]: f = frame1c(t)
        elif t < X12[1]: f = mix(frame1c, frame2, t, X12)
        else: f = frame2(t)
        f = np.clip(f, 0, 255); bl = cv2.GaussianBlur(f, (0, 0), 1.6); f = np.clip(f + 0.35 * (f - bl), 0, 255)
        draw_caption(f, t); return f
    if t < X12[0]: f = frame1(t)
    elif t < X12[1]: f = mix(frame1, frame2, t, X12)
    elif t < X23[0]: f = frame2(t)
    elif t < X23[1]: f = mix(frame2, frame3, t, X23)
    elif t < X34[0]: f = frame3(t)
    elif t < X34[1]: f = mix(frame3, frame4, t, X34)
    else: f = frame4(t)
    f = np.clip(f, 0, 255)
    # лёгкая резкость после растяжения 720p → 1920 (без изменения цвета)
    bl = cv2.GaussianBlur(f, (0, 0), 1.6); f = np.clip(f + 0.35 * (f - bl), 0, 255)
    draw_caption(f, t)
    return f


if PREVIEW:
    for t in PREVIEW:
        cv2.imwrite(f"{PDIR}/f_{t:05.2f}.png", cv2.cvtColor(render(t).astype(np.uint8), cv2.COLOR_RGB2BGR))
    sys.exit()

k0, k1 = (0, N) if not RANGE else (int(RANGE[0] * FPS), int(RANGE[1] * FPS))
if CUT: k0, k1 = 0, int(END13 * FPS)
AF = f",afade=t=out:st={k1 / FPS - 0.12:.2f}:d=0.12" if CUT else ""
enc = subprocess.Popen([
    "ffmpeg", "-nostdin", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
    "-ss", f"{k0 / FPS:.3f}", "-i", SRC, "-filter_complex",
    "[0:v]scale=in_range=pc:out_range=tv:out_color_matrix=bt709:flags=accurate_rnd,format=yuv420p[v];"
    f"[1:a]aresample=48000,atrim=0:{(k1 - k0) / FPS:.3f},loudnorm=I=-14:TP=-1.5:LRA=11{AF}[a]",
    "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-profile:v", "high", "-b:v", "14M", "-maxrate", "18M", "-bufsize", "28M",
    "-preset", "medium", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
    "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", f"{(k1 - k0) / FPS:.3f}", OUT], stdin=subprocess.PIPE)
for k in range(k0, k1):
    enc.stdin.write(render(k / FPS).astype(np.uint8).tobytes())
    if k % 50 == 0: print(f"кадр {k}/{k1}", flush=True)
enc.stdin.close(); enc.wait()
print("ГОТОВО", OUT, f"{os.path.getsize(OUT) / 1e6:.1f} МБ")
