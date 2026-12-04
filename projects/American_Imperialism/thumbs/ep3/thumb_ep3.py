# Ep 3 thumbnails: Flow bases (base_ally / base_bells) + Flow duotone cut-outs of the archival photos on green
# (cut_aguinaldo_duo / cut_bell_duo, made in Flow from the LoC Bain portrait and the 9th Infantry bell photo) + the series
# title formula (line 1 cream on a black strip, the big lines black on coral strips from the left edge, Abril) and the
# Ep 1 teal neon line round the figure. Run from this folder: python thumb_ep3.py
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance

os.chdir(os.path.dirname(os.path.abspath(__file__)))
FONT = '../../../Hawaii_Samples/fonts/AbrilFatface-full.ttf'
W, H = 1280, 720
CORAL, TEAL, INK, PAPER = (255, 111, 97), (47, 224, 196), (17, 17, 17), (245, 242, 235)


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


def title(img, l1, lines, x=34, y=28, s1=58, s2=112, maxw=0.5):
    d = ImageDraw.Draw(img)
    while max(run(d, x, 0, ln, s2, INK, True) for ln in lines) > W * maxw:
        s2 -= 4
    w1 = run(d, x, 0, l1, s1, INK, True)
    d.rectangle((x - 14, y, w1 + 14, y + int(s1 * 1.28)), fill=INK)
    run(d, x, y + int(s1 * 0.98), l1, s1, PAPER)
    yy = y + int(s1 * 1.28) + 14
    for ln in lines:
        w2 = run(d, x, 0, ln, s2, INK, True)
        d.rectangle((0, yy, w2 + 22, yy + int(s2 * 0.84)), fill=CORAL)
        run(d, x, yy + int(s2 * 0.76), ln, s2, INK)
        yy += int(s2 * 0.84) + 10


def key(path):
    """the Flow cut-out on flat green -> RGBA: alpha from green dominance, a 1 px choke, green spill pulled to grey"""
    a = np.asarray(Image.open(path).convert('RGB'), np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    dom = g - np.maximum(r, b)
    alpha = np.clip(1 - (dom - 25) / 60, 0, 1)
    al = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.6))
    g2 = np.minimum(g, np.maximum(r, b) + 6)                       # despill
    rgb = np.stack([r, g2, b], -1).astype(np.uint8)
    im = Image.fromarray(rgb).convert('RGBA'); im.putalpha(al)
    return im.crop(im.getbbox())


def neon(canvas, fig, pos):
    """the Ep 1 teal neon: a soft glow + a hard line round the figure, then the figure"""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(fig, pos)
    al = lay.split()[3]
    glow = al.filter(ImageFilter.MaxFilter(17)).filter(ImageFilter.GaussianBlur(10))
    g_ = Image.new('RGBA', (W, H), TEAL + (0,)); g_.putalpha(glow.point(lambda v: int(v * 0.85))); canvas.alpha_composite(g_)
    line = al.filter(ImageFilter.MaxFilter(9))
    l_ = Image.new('RGBA', (W, H), (120, 255, 232, 0)); l_.putalpha(line); canvas.alpha_composite(l_)
    canvas.alpha_composite(lay)


def base(name, mirror=False):
    im = ImageOps.fit(Image.open(f'base_{name}.jpg').convert('RGB'), (W, H), Image.LANCZOS)
    if mirror:
        im = ImageOps.mirror(im)
    return ImageEnhance.Brightness(im).enhance(0.9).convert('RGBA')


def scaled(fig, h=None, w=None):
    s = (h / fig.height) if h else (w / fig.width)
    return fig.resize((int(fig.width * s), int(fig.height * s)), Image.LANCZOS)


AG, BELL = key('cut_aguinaldo_duo.jpg'), key('cut_bell_duo.jpg')
out = []

# 1. the ally: Aguinaldo in the empty middle, between the allies on the beach (amber) and the burning village (teal)
for tag, l1, lines, FX, FH in [('a', 'THEY FOUGHT TOGETHER.', ['THEN', 'THIS.'], 0.56, 0.86),
                       ('b', "AMERICA'S ALLY", ['BECAME ITS', 'ENEMY'], 0.56, 0.86),
                       ('final', "AMERICA'S ALLY", ['BECAME ITS', 'ENEMY'], 0.63, 0.92)]:
    c = base('ally')
    f = scaled(AG, h=int(H * FH))
    neon(c, f, (int(W * FX - f.width / 2), H - f.height))
    title(c, l1, lines, maxw=0.46)
    o = grain(c); o.save(f'T_ally_{tag}.jpg', quality=92); out.append(o)

# 2. the bells: the base mirrored so the empty belfry stands on the right; the 9th Infantry with the bell, lower left
for tag, l1, lines in [('a', 'THE BELLS', ['AMERICA', 'TOOK']),
                       ('b', 'WHY AMERICA', ['TOOK THE', 'BELLS'])]:
    c = base('bells', mirror=True)
    f = scaled(BELL, w=int(W * 0.66))
    neon(c, f, (-10, H - f.height + 6))
    title(c, l1, lines, maxw=0.44, s2=104)
    o = grain(c); o.save(f'T_bells_{tag}.jpg', quality=92); out.append(o)

sheet = Image.new('RGB', (W + 30, H + 30), (40, 40, 40))
for i, v in enumerate(out):
    sheet.paste(v.convert('RGB').resize((W // 2, H // 2), Image.LANCZOS), (10 + (i % 2) * (W // 2 + 10), 10 + (i // 2) * (H // 2 + 10)))
sheet.save('T_sheet.jpg', quality=90)
print('ok')
