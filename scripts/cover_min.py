#!/usr/bin/env python3
"""Обложка поста: «строгий минимализм + металлик» (Алексей 09.12.2026; Шукуру нравится металлик).

Графитовый фон с фактурой шлифованного металла, хромированный заголовок, стальная метка-рубрика,
элементы дизайна: металлические концентрические кольца справа, тонкие уголки-разметка по краям.
Логотип FM + «FORGE MEDIA» — слева сверху, продукт — справа сверху. Правила — знания/обложки.md.

Пример:
  python3 scripts/cover_min.py --out посты/x.jpg --kicker "Новый продукт" --title "Forge Radar открыт" \
      --sub "Проверка ниши до первого ролика" --tag "Forge Radar"
"""
import argparse
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parent.parent
F = ROOT / 'assets/fonts'
W, H = 1280, 720
PAD = 96
STEEL = (168, 174, 182)
SILVER = [(0, (250, 251, 253)), (0.45, (206, 210, 216)), (0.55, (150, 155, 163)), (0.8, (214, 218, 224)), (1, (176, 180, 188))]
GOLDM = [(0, (255, 240, 205)), (0.45, (226, 190, 128)), (0.55, (168, 124, 62)), (0.8, (232, 198, 140)), (1, (190, 150, 90))]
CHROME = SILVER
BG_MODE = 'warm'


def font(name, size):
    return ImageFont.truetype(str(F / name), size)


def metal_grad(size, stops):
    """Вертикальный градиент по точкам [(0..1, (r,g,b)), …] — блики «хрома»."""
    w, h = size
    ys = np.linspace(0, 1, h)
    col = np.stack([np.interp(ys, [p for p, _ in stops], [v[c] for _, v in stops]) for c in range(3)], -1)
    return Image.fromarray(np.repeat(col[:, None, :], w, 1).astype('uint8'), 'RGB')


def background_graphite():
    base = metal_grad((W, H), [(0, (26, 28, 32)), (1, (12, 13, 15))])
    rng = np.random.default_rng(7)  # шлифованный металл: горизонтальные волокна
    fib = rng.normal(0, 1, (H, 48))
    fib = Image.fromarray(((fib - fib.min()) / np.ptp(fib) * 255).astype('uint8')).resize((W, H), Image.BICUBIC)
    base = Image.blend(base, ImageOps.colorize(fib, (10, 11, 13), (46, 49, 54)), 0.3)
    glow = Image.new('L', (W, H), 0)  # холодный свет справа сверху
    ImageDraw.Draw(glow).ellipse([W * 0.5, -H * 0.7, W * 1.4, H * 0.55], fill=255)
    base.paste((92, 98, 108), (0, 0), glow.filter(ImageFilter.GaussianBlur(160)).point(lambda v: int(v * 0.4)))
    vig = Image.new('L', (W, H), 0)  # виньетка по краям
    ImageDraw.Draw(vig).ellipse([-W * 0.2, -H * 0.3, W * 1.2, H * 1.3], fill=255)
    base.paste((6, 7, 8), (0, 0), ImageOps.invert(vig.filter(ImageFilter.GaussianBlur(140))).point(lambda v: int(v * 0.6)))
    return base


def background_warm():
    """Тёплый тёмный фон из варианта А (утверждённый): почти чёрный + мягкий тёплый свет справа сверху + зерно."""
    img = Image.new('RGB', (W, H), (11, 10, 9))
    glow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(glow).ellipse([W * 0.55, -H * 0.55, W * 1.35, H * 0.6], fill=255)
    img.paste((70, 48, 22), (0, 0), glow.filter(ImageFilter.GaussianBlur(170)).point(lambda v: int(v * 0.55)))
    img.paste((255, 255, 255), (0, 0), Image.effect_noise((W, H), 10).convert('L').point(lambda v: int(v * 0.05)))
    return img


def background():
    return background_warm() if BG_MODE == 'warm' else background_graphite()


def rings(img, cx, cy):
    """Металлические кольца: тонкие линии, шкала с засечками, одно хромовое кольцо с точкой-бликом."""
    lay = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(lay)
    for i, r in enumerate((95, 145, 195, 245, 290)):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=110 if i % 2 else 70, width=1)
    for k in range(72):
        a = 2 * math.pi * k / 72
        r1, r2 = (290, 279) if k % 6 else (290, 268)
        d.line([(cx + r1 * math.cos(a), cy + r1 * math.sin(a)), (cx + r2 * math.cos(a), cy + r2 * math.sin(a))], fill=130, width=1)
    img.paste(LINE_COL, (0, 0), lay)
    r = 195
    ring = Image.new('L', (W, H), 0)
    ImageDraw.Draw(ring).ellipse([cx - r, cy - r, cx + r, cy + r], outline=255, width=5)
    img.paste(metal_grad((W, H), CHROME), (0, 0), ring)
    a = math.radians(-38)
    px, py = cx + r * math.cos(a), cy + r * math.sin(a)
    g = Image.new('L', (W, H), 0)
    ImageDraw.Draw(g).ellipse([px - 18, py - 18, px + 18, py + 18], fill=255)
    img.paste((220, 226, 235), (0, 0), g.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(v * 0.6)))
    ImageDraw.Draw(img).ellipse([px - 6, py - 6, px + 6, py + 6], fill=(245, 247, 250))


LINE_COL = (150, 156, 165)


def set_style(metal='silver', bg='warm'):
    global CHROME, STEEL, LINE_COL, BG_MODE
    BG_MODE = bg
    if metal == 'gold':
        CHROME, STEEL, LINE_COL = GOLDM, (205, 170, 112), (176, 140, 86)
    else:
        CHROME, STEEL, LINE_COL = SILVER, (168, 174, 182), (150, 156, 165)


def corners(d):
    L, m, c = 22, 36, (78, 72, 64)
    for x, y, sx, sy in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        d.line([(x, y), (x + L * sx, y)], fill=c, width=1)
        d.line([(x, y), (x, y + L * sy)], fill=c, width=1)


def spaced(d, xy, text, fnt, fill, sp):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=fnt, fill=fill)
        x += d.textlength(ch, font=fnt) + sp


def spaced_w(d, text, fnt, sp):
    return sum(d.textlength(ch, font=fnt) + sp for ch in text) - sp


def chrome_text(img, xy, text, fnt):
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).text(xy, text, font=fnt, fill=255)
    img.paste((0, 0, 0), (0, 4), m.filter(ImageFilter.GaussianBlur(6)).point(lambda v: int(v * 0.6)))
    bb = m.getbbox()
    hgt = bb[3] - bb[1] + 2
    img.paste(metal_grad((W, hgt), CHROME), (0, bb[1]), m.crop((0, bb[1], W, bb[1] + hgt)))


def make(out, kicker, title, sub='', tag=''):
    img = background()
    rings(img, 1020, 425)
    d = ImageDraw.Draw(img)
    corners(d)
    # верх: логотип FM в стали + FORGE MEDIA слева, продукт справа
    fb = font('Manrope_600SemiBold.ttf', 19)
    logo = Image.open(ROOT / 'assets/cover/fm_logo.png').convert('RGBA')
    logo = logo.resize((int(logo.width * 34 / logo.height), 34), Image.LANCZOS)
    img.paste(metal_grad(logo.size, CHROME), (PAD, 62), logo.getchannel('A'))
    spaced(d, (PAD + logo.width + 14, 69), 'FORGE MEDIA', fb, STEEL, 3)
    if tag and tag.upper() != 'FORGE MEDIA':
        t = tag.upper()
        spaced(d, (W - PAD - spaced_w(d, t, fb, 3), 69), t, fb, STEEL, 3)
    d.line([(PAD, 118), (W - PAD, 118)], fill=(46, 42, 38), width=1)

    fk = font('Manrope_600SemiBold.ttf', 22)
    fs = font('Manrope_600SemiBold.ttf', 28)

    def wrap(text, fnt, maxw):
        lines, cur = [], ''
        for w in text.split():
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=fnt) <= maxw:
                cur = t
            else:
                lines.append(cur); cur = w
        return lines + [cur] if cur else lines

    maxw = 600  # справа — кольца, текст туда не заходит
    for size in range(92, 50, -4):
        ft = font('Manrope_800ExtraBold.ttf', size)
        lines = wrap(title, ft, maxw)
        if len(lines) <= 2:
            break
    if len(lines) == 2:  # выровнять строки, чтобы не висело одно слово
        total = d.textlength(title, font=ft)
        for k in (0.52, 0.56, 0.6, 0.65, 0.7):
            alt = wrap(title, ft, total * k)
            if len(alt) == 2 and max(d.textlength(x, font=ft) for x in alt) <= maxw:
                lines = alt
                break
    lh = int(size * 1.1)
    block = 30 + 28 + len(lines) * lh + 44 + (56 if sub else 0)
    top, bottom = 140, H - 70
    y0 = top + (bottom - top - block) // 2
    d.line([(PAD, y0 + 13), (PAD + 34, y0 + 13)], fill=STEEL, width=2)  # рубрика: стальная черта + капс
    spaced(d, (PAD + 48, y0), kicker.upper(), fk, STEEL, 4)
    y = y0 + 30 + 28
    for l in lines:
        chrome_text(img, (PAD, y), l, ft)
        y += lh
    y += 30
    line = Image.new('L', (W, H), 0)
    ImageDraw.Draw(line).line([(PAD, y), (PAD + 84, y)], fill=255, width=3)
    img.paste(metal_grad((W, H), CHROME), (0, 0), line)
    if sub:
        ImageDraw.Draw(img).text((PAD, y + 22), sub, font=fs, fill=(150, 155, 163))
    img.save(out, quality=94)
    print('Обложка:', out)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--kicker', required=True, help='рубрика сверху: «Новый продукт», «Фишка», «Кейс»')
    ap.add_argument('--title', required=True, help='заголовок, 2–4 слова')
    ap.add_argument('--sub', default='', help='короткий подзаголовок (по желанию)')
    ap.add_argument('--tag', default='', help='продукт справа сверху: «Forge Radar», «Forge Vision»')
    ap.add_argument('--metal', default='silver', choices=['silver', 'gold'])
    ap.add_argument('--bg', default='warm', choices=['warm', 'graphite'])
    a = ap.parse_args()
    set_style(a.metal, a.bg)
    make(a.out, a.kicker, a.title, a.sub, a.tag)
