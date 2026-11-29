# Ep 2 thumbnails: Flow bases (base_*.jpg) + the Ep 1 title formula (line 1 white on a black strip, the big lines black on
# coral strips from the left edge, Abril) + a hand-drawn arrow. Run from this folder: python thumb_ep2.py
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
# the Ep 1 helpers (thumb_mock.run / grain, thumb_variants.arrow), copied: thumb_mock imports rembg at load
os.chdir(os.path.dirname(os.path.abspath(__file__)))
FONT = '../../../Hawaii_Samples/fonts/AbrilFatface-full.ttf'
W, H = 1280, 720
CORAL, TEAL, INK = (255, 111, 97), (47, 224, 196), (17, 17, 17)


def run(d, x, y, txt, size, fill, measure=False):
    f = ImageFont.truetype(FONT, size)
    if not measure:
        d.text((x, y), txt, font=f, fill=fill, anchor='ls')
    return x + f.getlength(txt)


def grain(img):
    n = np.random.default_rng(1).normal(0, 9, (H, W, 1))
    a = np.clip(np.asarray(img.convert('RGB'), np.float32) + n, 0, 255).astype(np.uint8)
    im = Image.fromarray(a)
    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, W, H), 28, fill=255)
    bg = Image.new('RGB', (W, H), (14, 14, 14)); bg.paste(im, (0, 0), mask)
    return bg


def arrow(img, start, end, col=(255, 255, 255), w=11):
    """a hand-drawn curved arrow: a quadratic bow from start to end, a two-stroke head"""
    S = 3
    lay = Image.new('RGBA', (W * S, H * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    (x0, y0), (x1, y1) = start, end
    cx, cy = (x0 + x1) / 2 + 30, min(y0, y1) - 40
    pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1)
           for t in [i / 60 for i in range(61)]]
    sh = [(x * S + 5 * S, y * S + 6 * S) for x, y in pts]
    d.line(sh, fill=(0, 0, 0, 140), width=w * S, joint='curve')
    d.line([(x * S, y * S) for x, y in pts], fill=col + (255,), width=w * S, joint='curve')
    ang = math.atan2(pts[-1][1] - pts[-5][1], pts[-1][0] - pts[-5][0])
    for da in (2.55, -2.55):
        hx, hy = x1 + 46 * math.cos(ang + da), y1 + 46 * math.sin(ang + da)
        d.line([(hx * S + 5 * S, hy * S + 6 * S), (x1 * S + 5 * S, y1 * S + 6 * S)], fill=(0, 0, 0, 140), width=w * S)
        d.line([(hx * S, hy * S), (x1 * S, y1 * S)], fill=col + (255,), width=w * S)
    img.alpha_composite(lay.resize((W, H), Image.LANCZOS))


PAPER = (245, 242, 235)


def title(img, l1, lines, x=34, y=28, s1=58, s2=112, maxw=0.5):
    d = ImageDraw.Draw(img)
    while max(run(d, x, 0, ln, s2, INK, True) for ln in lines) > W * maxw:
        s2 -= 4
    w1 = run(d, x, 0, l1, s1, INK, True)
    d.rectangle((x - 14, y, w1 + 14, y + int(s1 * 1.28)), fill=INK)
    run(d, x, y + int(s1 * 0.98), l1, s1, PAPER)
    yy = y + int(s1 * 1.28) + 14
    ends = []
    for ln in lines:
        w2 = run(d, x, 0, ln, s2, INK, True)
        d.rectangle((0, yy, w2 + 22, yy + int(s2 * 0.84)), fill=CORAL)
        run(d, x, yy + int(s2 * 0.76), ln, s2, INK)
        ends.append((w2 + 22, yy + int(s2 * 0.42)))
        yy += int(s2 * 0.84) + 10
    return ends, yy


def make(name, l1, lines, arrow_to, y=28, maxw=0.5, s2=112, from_line=-1, centering=(0.5, 0.5)):
    img = ImageOps.fit(Image.open(f'base_{name}.jpg').convert('RGB'), (W, H), Image.LANCZOS, centering=centering).convert('RGBA')
    ends, _ = title(img, l1, lines, y=y, maxw=maxw, s2=s2)
    if arrow_to:
        e = ends[from_line]
        arrow(img, (e[0] + 18, e[1]), arrow_to)
    out = grain(img)
    out.save(f'T_{name}.jpg', quality=92)
    return out


vs = [make('maine', 'REMEMBER THE MAINE?', ['NOBODY', 'KNEW WHY'], (int(W * 0.52), int(H * 0.70)), y=170, s2=124, maxw=0.41),
      make('roosevelt', 'THE WAR THAT', ['MADE', 'ROOSEVELT'], None, y=360, maxw=0.44, s2=120),
      make('garcia', 'AMERICANS', ['LOCKED', 'HIM OUT'], None, s2=118, maxw=0.42)]
sheet = Image.new('RGB', (W // 2 * 3 + 40, H // 2 + 20), (40, 40, 40))
for i, v in enumerate(vs):
    sheet.paste(v.convert('RGB').resize((W // 2, H // 2), Image.LANCZOS), (10 + i * (W // 2 + 10), 10))
sheet.save('T_sheet.jpg', quality=90)
print('ok')
