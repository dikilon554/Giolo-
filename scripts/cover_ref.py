#!/usr/bin/env python3
"""Обложка поста Forge Media в стиле баннера «FORGE MEDIA — инструменты для контентмейкеров» (референс 09.12).

Элементы референса: чёрный фон с еле заметной сеткой и тёплыми оранжевыми пятнами света, уголки-рамки по краям,
крестик справа сверху, логотип FM, тонкое белое слово вразрядку + огромное жирное оранжевое слово с градиентом,
подзаголовок вразрядку серым, блок из коротких строк справа сверху с оранжевым росчерком, 3D-предмет из тёмного
металла с оранжевым контурным светом (как микрофон), оранжевые полоски звуковой волны, рукописная подпись со
стрелкой, нижняя строка из 2–3 пунктов с оранжевыми иконками-линиями и тонкими разделителями.

Пример:
  python3 scripts/cover_ref.py --out посты/x.jpg --small FORGE --big RADAR --sub "открыт для всех" \
      --tag "БОЛЬШЕ ЗАЯВОК|МЕНЬШЕ ПОИСКА" --obj radar_dish:1150:330:560 --note "Свежие заказы|каждый день" \
      --feat "bolt:Заказы|каждый день" --feat "target:Только|ваша ниша" --feat "chart:Цены|и сроки"
"""
import argparse
import math
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
A = ROOT / 'assets'
W, H = 1280, 720
F_BLACK = str(A / 'fonts/Montserrat_900Black_full.ttf')
F_THIN = str(A / 'fonts/Montserrat_300.ttf')
F_REG = str(A / 'fonts/Montserrat_400.ttf')
F_HAND = str(A / 'fonts/Caveat_700.ttf')
OR = (255, 140, 30)
OR_TOP, OR_BOT = (255, 196, 80), (255, 104, 0)
GREY = (190, 186, 182)


def font(p, s):
    return ImageFont.truetype(p, s)


def glow(img, box, color=(255, 110, 15), blur=120, k=0.5, shape='ellipse'):
    m = Image.new('L', img.size, 0)
    getattr(ImageDraw.Draw(m), shape)(box, fill=255)
    img.paste(color, (0, 0), m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v: int(v * k)))


def background():
    img = Image.new('RGB', (W, H), (9, 8, 8))
    grid = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(grid)
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=255)
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=255)
    img.paste((60, 52, 46), (0, 0), grid.point(lambda v: int(v * 0.35)))
    noise = Image.effect_noise((W, H), 10).convert('RGB')
    return Image.blend(img, ImageChops.add(img, noise, scale=10), 0.35)


def corners(img):
    d = ImageDraw.Draw(img)
    c, L, m = (150, 140, 130), 26, 44
    for x, y, sx, sy in [(m, H - m, 1, -1), (W - m, H - m, -1, -1)]:
        d.line([(x, y), (x + sx * L, y)], fill=c, width=2)
        d.line([(x, y), (x, y + sy * L)], fill=c, width=2)
    x, y = W - 42, 44                                   # крестик справа сверху
    d.line([(x - 16, y), (x + 16, y)], fill=c, width=2)
    d.line([(x, y - 16), (x, y + 16)], fill=c, width=2)


def logo(img):
    lg = Image.open(A / 'cover/fm_logo.png').convert('RGBA')
    lg = lg.resize((round(lg.width * 50 / lg.height), 50), Image.LANCZOS)
    img.paste(lg, (44, 42), lg)


def spaced(d, xy, text, f, fill, track, anchor='l'):
    """Текст вразрядку. track — доля от кегля. anchor: l — от левого края, r — правый край в xy."""
    x, y = xy
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + track * f.size * (len(text) - 1)
    if anchor == 'r':
        x -= total
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + track * f.size
    return total


def grad(size, top, bot):
    g = Image.new('RGB', (1, size[1]))
    for y in range(size[1]):
        k = y / max(size[1] - 1, 1)
        g.putpixel((0, y), tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3)))
    return g.resize(size)


def big_word(img, text, x, y, max_w, start=170):
    s = start
    while s > 50 and font(F_BLACK, s).getlength(text) > max_w:
        s -= 4
    f = font(F_BLACK, s)
    l, t, r, b = f.getbbox(text)
    m = Image.new('L', (r - l + 4, b - t + 4), 0)
    ImageDraw.Draw(m).text((2 - l, 2 - t), text, font=f, fill=255)
    gl = Image.new('L', img.size, 0)
    gl.paste(m, (x, y))
    img.paste((255, 100, 0), (0, 0), gl.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.28)))
    img.paste(grad(m.size, OR_TOP, OR_BOT), (x, y), m)
    return m.size


def find_item(name):
    for folder in ('objects', 'emoji'):
        p = A / f'cover/{folder}/{name}.png'
        if p.exists():
            return p
    raise SystemExit(f'Нет предмета {name}')


def hero(img, name, cx, cy, size):
    glow(img, [cx - size * 0.55, cy - size * 0.45, cx + size * 0.45, cy + size * 0.55], blur=size * 0.2, k=0.45)
    e = Image.open(find_item(name)).convert('RGBA')
    bb = e.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
    e = e.crop(bb) if bb else e
    e = e.resize((max(1, round(e.width * size / e.height)), size), Image.LANCZOS)
    e = e.filter(ImageFilter.UnsharpMask(2, 60, 2))
    x, y = int(cx - e.width / 2), int(cy - e.height / 2)
    sh = Image.new('L', img.size, 0)
    sh.paste(e.getchannel('A'), (x + 10, y + 16))
    img.paste((0, 0, 0), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.7)))
    img.paste(e, (x, y), e)
    return x, y, e.width, e.height


def wave_bars(img, x, cy, n=13, step=9, hmax=70):
    """Оранжевые полоски звуковой волны, к краям ниже и прозрачнее."""
    lay = Image.new('L', img.size, 0)
    d = ImageDraw.Draw(lay)
    for i in range(n):
        k = 1 - abs(i - (n - 1) / 2) / ((n - 1) / 2)
        h = max(6, hmax * (0.25 + 0.75 * k) * (0.55 + 0.45 * abs(math.sin(i * 1.7))))
        bx = x + i * step
        d.rounded_rectangle([bx, cy - h / 2, bx + 3, cy + h / 2], 2, fill=int(110 + 145 * k))
    img.paste((255, 135, 30), (0, 0), lay.filter(ImageFilter.GaussianBlur(4)).point(lambda v: int(v * 0.5)))
    img.paste((255, 145, 40), (0, 0), lay)


def hand_note(img, lines, x, y, angle=-8, arrow=None):
    """Рукописная подпись (Caveat) с лёгким наклоном и тонкой стрелкой-дугой к предмету."""
    f = font(F_HAND, 34)
    w = int(max(f.getlength(t) for t in lines)) + 30
    h = len(lines) * 38 + 20
    lay = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    for i, t in enumerate(lines):
        d.text((15 + i * 14, 10 + i * 38), t, font=f, fill=(225, 220, 214, 255))
    lay = lay.rotate(angle, Image.BICUBIC, expand=True)
    img.paste(lay, (x, y), lay)
    if arrow:  # (x0, y0, x1, y1): дуга от подписи к предмету + наконечник
        x0, y0, x1, y1 = arrow
        d = ImageDraw.Draw(img)
        pts = []
        for i in range(21):
            t = i / 20
            mx, my = (x0 + x1) / 2 - (y1 - y0) * 0.35, (y0 + y1) / 2 + (x1 - x0) * 0.35
            pts.append(((1 - t) ** 2 * x0 + 2 * (1 - t) * t * mx + t * t * x1,
                        (1 - t) ** 2 * y0 + 2 * (1 - t) * t * my + t * t * y1))
        d.line(pts, fill=(205, 200, 194), width=2)
        ax, ay = pts[-1]
        bx, by = pts[-3]
        a = math.atan2(ay - by, ax - bx)
        for da in (2.6, -2.6):
            d.line([(ax, ay), (ax + 13 * math.cos(a + da), ay + 13 * math.sin(a + da))], fill=(205, 200, 194), width=2)


def icon(d, kind, cx, cy, s=17, c=OR, w=3):
    if kind == 'bolt':
        d.line([(cx + 4, cy - s), (cx - 7, cy + 2), (cx + 5, cy + 1), (cx - 4, cy + s)], fill=c, width=w, joint='curve')
    elif kind == 'globe':
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=c, width=w)
        d.ellipse([cx - s * 0.45, cy - s, cx + s * 0.45, cy + s], outline=c, width=w - 1)
        d.line([(cx - s, cy), (cx + s, cy)], fill=c, width=w - 1)
    elif kind == 'target':
        for r in (s, s * 0.6, s * 0.2):
            d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=c, width=w)
    elif kind == 'chart':
        for i, hh in enumerate((0.5, 0.9, 1.4)):
            x = cx - s + i * s * 0.8
            d.rounded_rectangle([x, cy + s - hh * s, x + s * 0.45, cy + s], 2, outline=c, width=w)
    elif kind == 'clock':
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=c, width=w)
        d.line([(cx, cy - s * 0.6), (cx, cy), (cx + s * 0.45, cy + s * 0.3)], fill=c, width=w)
    elif kind == 'check':
        d.ellipse([cx - s, cy - s, cx + s, cy + s], outline=c, width=w)
        d.line([(cx - s * 0.45, cy), (cx - s * 0.1, cy + s * 0.38), (cx + s * 0.5, cy - s * 0.35)], fill=c, width=w)
    elif kind == 'grid':
        for dx in (-1, 1):
            for dy in (-1, 1):
                x, y = cx + dx * s * 0.5, cy + dy * s * 0.5
                d.rounded_rectangle([x - s * 0.38, y - s * 0.38, x + s * 0.38, y + s * 0.38], 3, outline=c, width=w - 1)


def features(img, feats, x0, x1, y):
    d = ImageDraw.Draw(img)
    f = font(F_REG, 19)
    n = len(feats)
    colw = (x1 - x0) / n
    for i, (kind, lines) in enumerate(feats):
        cx = x0 + colw * i
        icon(d, kind, cx + 22, y)
        for j, t in enumerate(lines):
            d.text((cx + 58, y - 12 * len(lines) + j * 24), t, font=f, fill=GREY)
        if i:
            d.line([(cx - 22, y - 22), (cx - 22, y + 22)], fill=(90, 84, 78), width=1)


def make(a):
    img = background()
    # тёплые пятна света, как за карточками в референсе
    glow(img, [-200, 460, 420, 900], blur=150, k=0.16)
    glow(img, [420, -300, 960, 80], blur=150, k=0.10)
    obj = None
    if a.obj:
        n, x, y, s = a.obj.split(':')
        obj = hero(img, n, int(x), int(y), int(s))
    corners(img)
    logo(img)
    d = ImageDraw.Draw(img)
    X, Y = 90, a.y
    if a.small:
        spaced(d, (X + 6, Y), a.small.upper(), font(F_THIN, 46), (240, 236, 232), 0.42)
    bw, bh = big_word(img, a.big.upper(), X, Y + 62, a.maxw)
    if a.sub:
        spaced(d, (X + 6, Y + 62 + bh + 22), a.sub.upper(), font(F_REG, 22), GREY, 0.32)
    if a.tag:
        f = font(F_THIN, 17)
        lines = a.tag.split('|')
        ty = 66
        for t in lines:
            spaced(d, (W - 92, ty), t.upper(), f, (225, 220, 214), 0.28, anchor='r')
            ty += 25
        d.arc([W - 330, ty - 8, W - 92, ty + 26], 195, 345, fill=OR, width=2)
    if a.waves:
        wx, wy = map(int, a.waves.split(':'))
        wave_bars(img, wx, wy)
    if a.note:
        nx, ny = map(int, a.note_at.split(':'))
        arrow = tuple(map(int, a.arrow.split(':'))) if a.arrow else None
        hand_note(img, a.note.split('|'), nx, ny, arrow=arrow)
    if a.feat:
        feats = []
        for s in a.feat:
            k, t = s.split(':', 1)
            feats.append((k, t.split('|')))
        features(img, feats, 110, a.feat_x1, 628)
    img.save(a.out, quality=93)
    print('Обложка:', a.out)


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True)
    p.add_argument('--small', default='FORGE', help='тонкое слово вразрядку над большим')
    p.add_argument('--big', required=True, help='большое оранжевое слово')
    p.add_argument('--sub', default='', help='подзаголовок вразрядку')
    p.add_argument('--tag', default='', help='строки справа сверху через |')
    p.add_argument('--obj', default='', help='имя:x:y:высота')
    p.add_argument('--waves', default='', help='x:y полосок волны')
    p.add_argument('--note', default='', help='рукописная подпись, строки через |')
    p.add_argument('--note-at', default='900:560')
    p.add_argument('--arrow', default='', help='x0:y0:x1:y1')
    p.add_argument('--feat', action='append', help='иконка:строка1|строка2 (bolt, globe, target, chart, clock, check, grid)')
    p.add_argument('--feat-x1', type=int, default=820)
    p.add_argument('--maxw', type=int, default=700)
    p.add_argument('--y', type=int, default=150)
    make(p.parse_args())
