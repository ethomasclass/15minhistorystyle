# Ep 4 thumbnails ("America's Backyard"): the Flow battleship plate (src/base_locks_2K, amber left / teal right) + three
# Flow duotone bust cut-outs on green (src/cut_{roosevelt,wilson,taft}_duo_2K, each made in Flow from one public-domain
# portrait, src/th4_*_ref.jpg, "keep the face exactly as in the photo"; Wilson's and Taft's shoulders completed by a
# Flow viewer edit) arranged here: Roosevelt big in front, Wilson and Taft smaller, set back and a shade darker, with
# both shoulders inside the frame + the series title strip (black Abril on a coral bar from the left edge) and the teal
# neon line round each figure. (src/cut_trio_duo_2K and base_harbor_2K are the round-1 sources, no longer used.)
# Run from this folder: python thumb_ep4.py
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance

os.chdir(os.path.dirname(os.path.abspath(__file__)))
FONT = '../../../Hawaii_Samples/fonts/AbrilFatface-full.ttf'
W, H = 1280, 720
CORAL, TEAL, INK, PAPER = (255, 111, 97), (47, 224, 196), (17, 17, 17), (245, 242, 235)
STAMP = (1090, 640, W, H)            # YouTube's timestamp box: keep the title and the faces out of it


def grain(img):
    n = np.random.default_rng(1).normal(0, 7, (H, W, 1))
    a = np.clip(np.asarray(img.convert('RGB'), np.float32) + n, 0, 255).astype(np.uint8)
    im = Image.fromarray(a)
    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, W, H), 28, fill=255)
    bg = Image.new('RGB', (W, H), (14, 14, 14)); bg.paste(im, (0, 0), mask)
    return bg


def strip(img, txt, size, y, x=34, tab=None):
    """one coral bar from the left edge with the title in black Abril; y = top of the bar. Optional small black tab above."""
    d = ImageDraw.Draw(img)
    while x + ImageFont.truetype(FONT, size).getlength(txt) + 24 > STAMP[0] - 20:      # never reach the timestamp box
        size -= 2
    f = ImageFont.truetype(FONT, size)
    w = f.getlength(txt)
    bh = int(size * 0.84)
    if tab:
        f1 = ImageFont.truetype(FONT, int(size * 0.42)); h1 = int(size * 0.42 * 1.28)
        d.rectangle((x - 14, y - h1 - 10, x + f1.getlength(tab) + 14, y - 10), fill=INK)
        d.text((x, y - 10 - int(h1 * 0.22)), tab, font=f1, fill=PAPER, anchor='ls')
    d.rectangle((0, y, x + w + 24, y + bh), fill=CORAL)
    d.text((x, y + int(size * 0.76)), txt, font=f, fill=INK, anchor='ls')
    return x + w + 24, y + bh


def key(path):
    """the Flow cut-out on flat green -> RGBA: alpha from green dominance, a small choke, green spill pulled to grey"""
    a = np.asarray(Image.open(path).convert('RGB'), np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    dom = g - np.maximum(r, b)
    alpha = np.clip(1 - (dom - 25) / 60, 0, 1)
    al = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.0))
    g2 = np.minimum(g, np.maximum(r, b) + 4)                       # despill
    rgb = np.stack([r, g2, b], -1).astype(np.uint8)
    im = Image.fromarray(rgb).convert('RGBA'); im.putalpha(al)
    return im.crop(im.getbbox())


def neon(canvas, fig, pos, k=1.0):
    """the Ep 1 teal neon: a soft glow + a hard line round the figure, then the figure"""
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); lay.alpha_composite(fig, pos)
    al = lay.split()[3]
    glow = al.filter(ImageFilter.MaxFilter(1 + 2 * int(8 * k))).filter(ImageFilter.GaussianBlur(10 * k))
    g_ = Image.new('RGBA', (W, H), TEAL + (0,)); g_.putalpha(glow.point(lambda v: int(v * 0.85))); canvas.alpha_composite(g_)
    line = al.filter(ImageFilter.MaxFilter(1 + 2 * int(4 * k)))
    l_ = Image.new('RGBA', (W, H), (120, 255, 232, 0)); l_.putalpha(line); canvas.alpha_composite(l_)
    canvas.alpha_composite(lay)


def base(name, zoom=1.0, cx=0.5, cy=0.5, sat=1.15, bright=0.92):
    """the plate, optionally zoomed toward its top (cy < 0.5) so the ships and hills stay above the heads"""
    im = Image.open(f'src/base_{name}_2K.jpg').convert('RGB')
    cw, ch = im.width / zoom, im.height / zoom
    x0, y0 = (im.width - cw) * cx, (im.height - ch) * cy
    im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))).resize((W, H), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(sat)
    return ImageEnhance.Brightness(im).enhance(bright).convert('RGBA')


def scaled(fig, h=None, w=None):
    s = (h / fig.height) if h else (w / fig.width)
    return fig.resize((int(fig.width * s), int(fig.height * s)), Image.LANCZOS)


def extend(fig, extra, part=0.3):
    """lengthen a bust downward by stretching its lowest part (plain suit), so its lower edge can leave the frame"""
    cut = int(fig.height * (1 - part))
    low = fig.crop((0, cut, fig.width, fig.height)).resize((fig.width, fig.height - cut + extra), Image.LANCZOS)
    o = Image.new('RGBA', (fig.width, fig.height + extra), (0, 0, 0, 0))
    o.paste(fig.crop((0, 0, fig.width, cut)), (0, 0)); o.paste(low, (0, cut))
    return o


def tone(fig, contrast=1.0, dark=0.0, tint=(10, 30, 34)):
    """contrast for the print look; dark > 0 sets a figure back (mixed toward a deep teal-black)"""
    a = fig.split()[3]
    rgb = ImageEnhance.Contrast(fig.convert('RGB')).enhance(contrast)
    if dark:
        rgb = Image.blend(rgb, Image.new('RGB', fig.size, tint), dark)
    rgb.putalpha(a)
    return rgb


def bust(c, fig, head_px, head_frac, x, top, k=1.0):
    """place a bust so its head (head_frac of the cut-out's height) is head_px tall, left edge at x, head top at top;
    the body is lengthened if it would end above the bottom edge"""
    f = scaled(fig, h=int(head_px / head_frac))
    if top + f.height < H + 8:
        f = extend(f, H + 8 - top - f.height)
    neon(c, f, (int(x), int(top)), k)
    return f.width


TR = tone(key('src/cut_roosevelt_duo_2K.jpg'), 1.35)
WW = tone(key('src/cut_wilson_duo_2K.jpg'), 1.05, dark=0.16)
WT = tone(key('src/cut_taft_duo_2K.jpg'), 1.0, dark=0.16)
HF = dict(tr=0.61, ww=0.66, wt=0.72)                 # head height (hair top to chin) as a fraction of each cut-out
out = []

# name, plate crop (zoom, cx), heads top y, TR head px, TR centre x, others' head px, title size, title bar top
for name, zoom, pcx, top, trh, trx, oh, ts, ty in [
        ('T_unamerican_locks', 1.45, 0.77, 40, 440, 0.475, 304, 124, 600),        # title at the bottom
        ('T_unamerican_locks_big', 1.45, 0.77, 34, 462, 0.485, 290, 124, 606),     # TR larger still (1.6x), the others smaller
        ('T_unamerican_locks_top', 1.45, 0.77, 150, 430, 0.48, 296, 124, 22)]:     # title at the top, the trio lower
    c = base('locks', zoom, cx=pcx, cy=0.0)
    wf = scaled(WW, h=int(oh / HF['ww'])); tf = scaled(WT, h=int(oh * 1.06 / HF['wt']))
    bust(c, WW, oh, HF['ww'], 12, top, 0.7)                                    # Wilson: both shoulders inside the left edge
    bust(c, WT, oh * 1.06, HF['wt'], W - 12 - tf.width, top + 6, 0.7)          # Taft: inside the right edge
    trw = scaled(TR, h=int(trh / HF['tr'])).width
    bust(c, TR, trh, HF['tr'], W * trx - trw / 2, top + 30)
    x1, y1 = strip(c, 'UN-AMERICAN?', ts, ty)
    assert not (x1 > STAMP[0] and y1 > STAMP[1]), 'title runs under the timestamp box'
    o = grain(c); o.save(f'{name}.jpg', quality=93); out.append((name, o))

# sheet: the variants at half size, then a 320x180 phone row
n = len(out); pad = 10
sheet = Image.new('RGB', (pad + n * (W // 2 + pad), pad + H // 2 + pad + 180 + pad + 24), (40, 40, 40))
d = ImageDraw.Draw(sheet)
for i, (name, v) in enumerate(out):
    x = pad + i * (W // 2 + pad)
    sheet.paste(v.resize((W // 2, H // 2), Image.LANCZOS), (x, pad))
    ph = v.resize((320, 180), Image.LANCZOS); px = x + (W // 2 - 320) // 2
    sheet.paste(ph, (px, pad + H // 2 + pad))
    d.rectangle((px + 320 - 46, pad + H // 2 + pad + 180 - 22, px + 320 - 4, pad + H // 2 + pad + 180 - 4), fill=(0, 0, 0))   # timestamp box
    d.text((px + 320 - 42, pad + H // 2 + pad + 180 - 20), '15:02', fill=(255, 255, 255))
    d.text((x, pad + H // 2 + pad + 184), name + '.jpg   (below: 320x180 with the timestamp box)', fill=(220, 220, 220))
sheet.save('T_sheet.jpg', quality=90)
print('ok', [n for n, _ in out])
