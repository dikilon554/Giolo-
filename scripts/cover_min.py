#!/usr/bin/env python3
"""Обложка поста в стиле «строгий минимализм» (утверждён Алексеем 09.12.2026, вариант А).

Тёмный тёплый фон без полос и сетки, много воздуха, маленькая золотая метка сверху, короткий заголовок
в 2–4 слова, тонкая золотая линия, маленький логотип и подпись внизу. Правила — знания/обложки.md.

Пример:
  python3 scripts/cover_min.py --out посты/x.jpg --kicker "Новый продукт" --title "Forge Radar открыт" \
      --sub "Проверка ниши до первого ролика" --tag "Forge Radar"
"""
import argparse
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
F = ROOT / 'assets/fonts'
W, H = 1280, 720
BG = (11, 10, 9)
GOLD = (217, 165, 91)
WHITE = (242, 238, 232)
GREY = (138, 130, 120)
PAD = 104


def font(name, size):
    return ImageFont.truetype(str(F / name), size)


def background():
    img = Image.new('RGB', (W, H), BG)
    glow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(glow).ellipse([W * 0.55, -H * 0.55, W * 1.35, H * 0.6], fill=255)  # мягкий тёплый свет справа сверху
    glow = glow.filter(ImageFilter.GaussianBlur(170))
    img.paste((70, 48, 22), (0, 0), glow.point(lambda v: int(v * 0.55)))
    noise = Image.effect_noise((W, H), 10).convert('L').point(lambda v: int(v * 0.05))  # еле заметное зерно
    img.paste((255, 255, 255), (0, 0), noise)
    return img


def spaced(draw, xy, text, fnt, fill, spacing):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
    return x


def make(out, kicker, title, sub='', tag=''):
    img = background()
    d = ImageDraw.Draw(img)
    fk = font('Manrope_600SemiBold.ttf', 24)
    fs = font('Manrope_600SemiBold.ttf', 30)

    def wrap(text, fnt, maxw):
        lines, cur = [], ''
        for w in text.split():
            t = (cur + ' ' + w).strip()
            if d.textlength(t, font=fnt) <= maxw:
                cur = t
            else:
                lines.append(cur); cur = w
        return lines + [cur] if cur else lines

    # заголовок: подбираем размер, чтобы влез в 2 строки (максимум 3 на мелком кегле)
    maxw = W - PAD * 2 - 80
    for size in range(96, 54, -4):
        ft = font('Manrope_800ExtraBold.ttf', size)
        lines = wrap(title, ft, maxw)
        if len(lines) <= 2:
            break
    if len(lines) == 2:  # выровнять строки по длине, чтобы не висело одно слово
        total = d.textlength(title, font=ft)
        for k in (0.52, 0.56, 0.6, 0.65, 0.7):
            alt = wrap(title, ft, total * k)
            if len(alt) == 2:
                lines = alt
                break
    lh = int(size * 1.1)
    block = 34 + 30 + len(lines) * lh + 48 + (60 if sub else 0)  # метка + отступ + строки + линия + подзаголовок
    top, bottom = 70, H - 130
    y0 = top + (bottom - top - block) // 2
    # метка: золотая точка + капсом с разрядкой
    d.ellipse([PAD, y0 + 9, PAD + 10, y0 + 19], fill=GOLD)
    spaced(d, (PAD + 26, y0), kicker.upper(), fk, GOLD, 4)
    y = y0 + 34 + 30
    for l in lines:
        d.text((PAD, y), l, font=ft, fill=WHITE)
        y += lh
    y += 36  # отступ под хвосты букв (у, р, д, g)
    d.line([(PAD, y), (PAD + 72, y)], fill=GOLD, width=3)
    if sub:
        d.text((PAD, y + 24), sub, font=fs, fill=GREY)
    # низ: логотип слева, тег справа
    logo = Image.open(ROOT / 'assets/cover/fm_logo.png').convert('RGBA')
    logo = logo.resize((int(logo.width * 40 / logo.height), 40), Image.LANCZOS)
    img.paste(logo, (PAD, H - 72 - 20), logo)
    fb = font('Manrope_600SemiBold.ttf', 20)
    spaced(d, (PAD + logo.width + 16, H - 72 - 8), 'FORGE MEDIA', fb, GREY, 3)
    if tag and tag.upper() != 'FORGE MEDIA':
        t = tag.upper()
        tw = sum(d.textlength(c, font=fb) + 3 for c in t)
        spaced(d, (W - PAD - tw, H - 72 - 8), t, fb, GREY, 3)
    d.line([(PAD, H - 112), (W - PAD, H - 112)], fill=(38, 34, 30), width=1)  # тонкий разделитель над низом
    img.save(out, quality=94)
    print('Обложка:', out)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', required=True)
    ap.add_argument('--kicker', required=True, help='маленькая метка сверху: «Новый продукт», «Фишка», «Кейс»')
    ap.add_argument('--title', required=True, help='заголовок, 2–4 слова')
    ap.add_argument('--sub', default='', help='короткий подзаголовок (по желанию)')
    ap.add_argument('--tag', default='', help='продукт внизу справа: «Forge Radar», «Forge Vision»')
    a = ap.parse_args()
    make(a.out, a.kicker, a.title, a.sub, a.tag)
