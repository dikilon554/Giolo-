"""Белая карточка статистики для обложки (чёткая, вместо мыльных кадров с экрана).
python stat_card.py cfg.json out.png
cfg: {"mode": "cols", "cols": [[подпись, значение, цвет_значения?], ...], "note": "строка снизу"}
     {"mode": "ba", "before": [подпись, значение], "after": [подпись, значение], "note": "..."}"""
import sys, json
from PIL import Image, ImageDraw, ImageFont
F = '/home/user/Giolo-/assets/fonts/'
cfg = json.load(open(sys.argv[1]))
W, H = 1000, 330
c = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(c)
lab = lambda s: ImageFont.truetype(F + 'Manrope_600SemiBold.ttf', s)
big = lambda s: ImageFont.truetype(F + 'Manrope_800ExtraBold.ttf', s)
GREY, DARK, GREEN, RED = (110, 114, 122), (20, 22, 30), (31, 160, 80), (226, 30, 40)
def fit(text, font_fn, start, maxw):
    for s in range(start, 20, -2):
        if d.textlength(text, font=font_fn(s)) <= maxw: return font_fn(s)
if cfg['mode'] == 'cols':
    n = len(cfg['cols']); cw = (W - 60) / n
    for i, col in enumerate(cfg['cols']):
        x = 30 + i * cw + 14
        if i: d.line((30 + i * cw, 40, 30 + i * cw, 260), fill=(225, 228, 233), width=3)
        d.text((x, 48), col[0], font=fit(col[0], lab, 34, cw - 28), fill=GREY)
        col_c = {'green': GREEN, 'red': RED}.get(col[2] if len(col) > 2 else '', DARK)
        d.text((x, 108), col[1], font=fit(col[1], big, 96 if n <= 2 else 70, cw - 28), fill=col_c)
else:
    b, a = cfg['before'], cfg['after']
    d.text((40, 48), b[0], font=lab(34), fill=GREY); d.text((40, 105), b[1], font=fit(b[1], big, 96, 330), fill=GREY)
    bw = d.textlength(b[1], font=fit(b[1], big, 96, 330))
    d.line((30, 205, 50 + bw, 125), fill=RED, width=10)
    d.line((400, 165, 520, 165), fill=DARK, width=12); d.polygon([(515, 135), (560, 165), (515, 195)], fill=DARK)
    d.text((600, 48), a[0], font=lab(34), fill=GREEN); d.text((600, 105), a[1], font=fit(a[1], big, 96, 380), fill=GREEN)
if cfg.get('note'):
    d.text((44, 268), cfg['note'], font=fit(cfg['note'], lab, 32, W - 88), fill=GREY)
c.save(sys.argv[2])
