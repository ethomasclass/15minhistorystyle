"""Ch 4, "Scientists today have shown that skull size doesn't measure intelligence, and that races can't be ranked at all.
Any two people share about 99.9 percent of their DNA.": a modern lab screen, drawn cartoon-style (Nov 26 restyle):
chunky rounded panels with thick ink outlines and a hard offset shadow, flat fills, bold type, in the series' teal,
mustard, coral and cream on a deep teal screen. Panels pop in with a little overshoot; three readouts land on their words:
  "skull size ..."      a traced skull (Commons, public domain), bone-coloured with an ink outline, scanned on; a
                        calliper; NO LINK TO INTELLIGENCE
  "races can't be ..."  three groups' variation curves slide together and overlap; the rank numbers are struck out
  "Any two people ..."  a chunky turning double helix between two genome strips; 99.9% counts up
Out: renders/tests/pitch2/lab_hud.mp4      (the previous, line-art version: tools/lab_hud.py.pre_cartoon)

  python tools/lab_hud.py
"""
import json, math, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
FONTS = os.path.join(EP, '..', '..', 'Hawaii_Samples', 'fonts')
OUT = os.path.join(EP, 'renders', 'tests', 'pitch2', 'lab_hud.mp4')
SK = os.path.join(EP, 'build', 'lab_hud')                # tools/hud_skull_trace.py
W, H, FPS = 1920, 1080, 30
INK = (11, 26, 31)
SCREEN, PANEL, PANEL_LT = (20, 58, 66), (28, 82, 92), (40, 104, 114)
TEAL, TEAL_D, MUST, CREAM, CORAL, BONE = (92, 214, 196), (52, 140, 132), (240, 192, 64), (246, 240, 226), (240, 120, 96), (236, 226, 200)
WORDS = json.load(open(os.path.join(EP, 'public', 'audio', 'ch04_the_pitch_meeting.words.json'), encoding='utf-8'))['words']
nm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())


def t_of(phrase, end=False):
    p = [nm(x) for x in phrase.split()]
    toks = [nm(w['w']) for w in WORDS]
    for k in range(len(toks) - len(p) + 1):
        if toks[k:k + len(p)] == p:
            return WORDS[k + len(p) - 1]['e'] if end else WORDS[k]['s']
    raise KeyError(phrase)


T0 = t_of('Scientists today have') - 0.05
T_SKULL = t_of('skull size') - T0
T_RANK = t_of('races can\'t be') - T0
T_DNA = t_of('Any two people') - T0
T_PCT = t_of('percent of their', end=True) - T0
DUR = t_of('These pitches came') - 0.96 - T0 + 1.0
font = lambda n, s: ImageFont.truetype(os.path.join(FONTS, n), s)
F_S, F_M, F_XL = font('Inter-800-full.ttf', 26), font('Inter-800-full.ttf', 36), font('Inter-800-full.ttf', 160)
F_TILE = font('Inter-800-full.ttf', 24)
ease = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1.0, max(0.0, u)))


def pop(u):
    """0..1 with a little overshoot (a cartoon pop)"""
    u = min(1.0, max(0.0, u))
    return 0.92 + 0.08 * (u * u * (3 - 2 * u))                      # (Nov 26) calmer: a small grow, no overshoot


def col(c, a=1.0):
    return tuple(c) + (int(255 * max(0.0, min(1.0, a))),)


def base_layer():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    v = 1 - 0.35 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
    a = np.empty((H, W, 3), np.float32)
    a[...] = SCREEN
    a *= v[..., None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im)
    for x in range(30, W, 60):                                   # a dot grid
        for y in range(30, H, 60):
            d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(34, 80, 88))
    return im


def panel(d, box, title=None):
    """a chunky rounded screen panel: hard shadow, ink outline, a lighter bevel strip along the top, a title tab"""
    x0, y0, x1, y1 = box
    d.rounded_rectangle([x0 + 12, y0 + 14, x1 + 12, y1 + 14], 30, fill=col(INK, 0.55))
    d.rounded_rectangle(box, 30, fill=col(PANEL), outline=col(INK), width=7)
    d.rounded_rectangle([x0 + 14, y0 + 12, x1 - 14, y0 + 30], 9, fill=col(PANEL_LT))
    if title:
        tw = d.textlength(title, font=F_S)
        d.rounded_rectangle([x0 + 28, y0 - 24, x0 + 28 + tw + 36, y0 + 22], 20, fill=col(MUST), outline=col(INK), width=5)
        d.text((x0 + 46, y0 - 17), title, font=F_S, fill=col(INK))


def label(d, xy, s, f, c, t, t0, cps=45, stroke=0):
    n = int(max(0, (t - t0) * cps))
    if n > 0:
        d.text(xy, s[:n], font=f, fill=col(c), stroke_width=stroke, stroke_fill=col(INK))


def layer_paste(im, lay, a, box, popu):
    """paste a panel's own layer: faded by a, popped (scaled about its centre) by popu"""
    if a <= 0.01:
        return
    if popu < 0.999:
        x0, y0, x1, y1 = box
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        k = max(0.05, pop(popu))
        crop = lay.crop((int(x0 - 40), int(y0 - 40), int(x1 + 40), int(y1 + 40)))
        cw, ch = crop.size
        crop = crop.resize((max(1, int(cw * k)), max(1, int(ch * k))), Image.BILINEAR)
        lay = Image.new('RGBA', im.size, (0, 0, 0, 0))
        lay.paste(crop, (int(cx - crop.size[0] / 2), int(cy - crop.size[1] / 2)))
    if a < 1:
        lay.putalpha(lay.split()[-1].point(lambda v: int(v * a)))
    im.paste(lay, (0, 0), lay)


# ---------------------------------------------------------------- the skull
def _mask(n, h):
    m = Image.open(os.path.join(SK, n + '.png')).convert('L')
    return np.asarray(m.resize((int(m.size[0] * h / m.size[1]), h), Image.LANCZOS)).astype(np.float32) / 255


SK_H = 400
SK_SOLID, SK_OUT, SK_IN = _mask('skull_solid', SK_H), _mask('skull_outline', SK_H), _mask('skull_inner', SK_H)
_SH = (nd.shift(SK_SOLID, (-14, 10), order=0) < 0.5) & (SK_SOLID > 0.5)     # a flat cartoon shadow, lower right


def skull(lay, d, cx, cy, t, t0):
    hh, ww = SK_SOLID.shape
    x0, y0 = int(cx - ww / 2), int(cy - hh / 2)
    rev = ease((t - t0 + 0.2) / 0.9)                                 # the scan that draws it on, top to bottom
    ys = np.arange(hh)[:, None]
    m = (ys < rev * hh + 0.5).astype(np.float32)
    rgb = np.empty((hh, ww, 3), np.float32)
    rgb[...] = BONE
    rgb[_SH] = (200, 186, 156)
    ink = np.clip(SK_OUT + SK_IN * 0.9, 0, 1)
    rgb = rgb * (1 - ink[..., None]) + np.array(INK, np.float32) * ink[..., None]
    al = np.clip(np.maximum(SK_SOLID, SK_OUT), 0, 1) * m
    edge = np.exp(-((ys - rev * hh) / 5.0) ** 2) * (rev < 1) * SK_SOLID
    rgb = rgb * (1 - edge[..., None]) + np.array(TEAL, np.float32) * edge[..., None]
    L_ = Image.fromarray(np.dstack([rgb, al * 255]).astype(np.uint8), 'RGBA')
    lay.paste(L_, (x0, y0), L_)
    if rev < 1:
        yl = y0 + rev * hh
        d.rounded_rectangle([x0 - 30, yl - 3, x0 + ww + 30, yl + 3], 3, fill=col(TEAL), outline=col(INK), width=2)
    yb = y0 + hh + 26                                                # the calliper: an ink-outlined bar with end stops
    d.rounded_rectangle([x0, yb - 5, x0 + ww, yb + 5], 5, fill=col(MUST), outline=col(INK), width=3)
    for x in (x0, x0 + ww):
        d.rounded_rectangle([x - 6, yb - 18, x + 6, yb + 18], 5, fill=col(MUST), outline=col(INK), width=3)


# ---------------------------------------------------------------- the ranking curves
def curves(d, box, t, t0):
    x0, y0, x1, y1 = box
    base = y1 - 30
    cx, half = (x0 + x1) / 2, (x1 - x0) / 2 - 20
    merge = ease((t - t0 - 1.1) / 1.1)
    tops = []
    for k, c in enumerate((TEAL, MUST, CORAL)):
        mu = cx + (k - 1) * half * (0.62 - 0.52 * merge)
        sg = half * 0.28
        hgt = (y1 - y0 - 110)
        pts = [(x, base - hgt * math.exp(-((x - mu) / sg) ** 2 / 2)) for x in np.linspace(x0 + 10, x1 - 10, 120)]
        d.polygon(pts + [(x1 - 10, base), (x0 + 10, base)], fill=col(c, 0.28))
        d.line(pts, fill=col(INK), width=11, joint='curve')
        d.line(pts, fill=col(c), width=6, joint='curve')
        tops.append((mu, base - hgt))
    d.rounded_rectangle([x0 + 4, base - 4, x1 - 4, base + 5], 4, fill=col(CREAM), outline=col(INK), width=3)
    for k, (mu, ty) in enumerate(tops):
        la = 1 - ease(merge * 1.6)
        if la < 0.02:
            continue
        lab = f'#{k + 1}'
        tw = d.textlength(lab, font=F_M)
        bx = [mu - tw / 2 - 14, ty - 62, mu + tw / 2 + 14, ty - 14]
        d.rounded_rectangle(bx, 14, fill=col(CREAM, la), outline=col(INK, la), width=4)
        if la > 0.6:
            d.text((mu - tw / 2, ty - 58), lab, font=F_M, fill=col(INK))
        st = ease((t - t0 - 0.5 - 0.12 * k) / 0.25)
        if st > 0:
            d.line([(bx[0] - 4, ty - 38), (bx[0] - 4 + (bx[2] - bx[0] + 8) * st, ty - 38)], fill=col(CORAL, la), width=8)


# ---------------------------------------------------------------- the helix and the genome strips
def helix(d, cx, top, bot, t, rx=92):
    n = 40
    ph = t * 1.6
    pa, pb = [], []
    for k in range(n + 1):
        y = top + (bot - top) * k / n
        ang = k * 0.45 + ph
        pa.append((cx + rx * math.sin(ang), y, math.cos(ang)))
        pb.append((cx + rx * math.sin(ang + math.pi), y, math.cos(ang + math.pi)))
    segs = []
    for pts, c in ((pa, TEAL), (pb, MUST)):
        for k in range(n):
            (xa, ya, za), (xb, yb, zb) = pts[k], pts[k + 1]
            segs.append(((za + zb) / 2, 'seg', (xa, ya, xb, yb), c))
    for k in range(0, n + 1, 2):
        (xa, y, za), (xb, _, zb) = pa[k], pb[k]
        segs.append(((za + zb) / 2 - 0.3, 'rung', (xa, y, xb, y), CREAM if k % 4 == 0 else CORAL))
    for z, kind, (xa, ya, xb, yb), c in sorted(segs, key=lambda s_: s_[0]):   # far side first
        dim = 0.55 + 0.45 * (z + 1) / 2
        cc = tuple(int(v * dim + PANEL[i] * (1 - dim)) for i, v in enumerate(c))
        w = 14 if kind == 'seg' else 8
        d.line([(xa, ya), (xb, yb)], fill=col(INK), width=w + 7)
        d.line([(xa, ya), (xb, yb)], fill=col(cc), width=w)
        if kind == 'seg':
            for (x, y) in ((xa, ya), (xb, yb)):
                d.ellipse([x - w / 2, y - w / 2, x + w / 2, y + w / 2], fill=col(cc))


BASES = 'ACGT'


def strip(d, x, y0, y1, t, seed, diff_rows):
    rng = np.random.default_rng(seed)
    seq = rng.integers(0, 4, 400)
    step = 38
    off = (t * 60) % step
    first = int(t * 60 // step)
    for i in range(int((y1 - y0) / step) + 2):
        y = y0 + i * step - off
        if y < y0 - 2 or y > y1 - step + 2:
            continue
        idx = (first + i) % 400
        diff = idx in diff_rows
        d.rounded_rectangle([x, y, x + 52, y + step - 7], 9, fill=col(CORAL if diff else TEAL_D), outline=col(INK), width=3)
        b = BASES[seq[idx]]
        tw = d.textlength(b, font=F_TILE)
        d.text((x + 26 - tw / 2, y + 1), b, font=F_TILE, fill=col(CREAM))


# ---------------------------------------------------------------- the frames
B1, B2, B3 = (110, 190, 700, 870), (1220, 190, 1810, 870), (725, 150, 1195, 880)


def main():
    base = base_layer()
    n = int(round(DUR * FPS))
    diff = {37, 151, 288}                                           # the 0.1%
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', OUT],
                         stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        im = base.copy()
        d = ImageDraw.Draw(im, 'RGBA')
        # the header bar drops in
        hp = ease(t / 0.4)
        dy = -120 * (1 - hp)
        d.rounded_rectangle([60, 40 + dy, W - 60, 116 + dy], 26, fill=col(PANEL), outline=col(INK), width=6)
        d.ellipse([88, 60 + dy, 124, 96 + dy], fill=col(CORAL), outline=col(INK), width=4)
        if int(t * 2) % 2 == 0:
            d.ellipse([99, 71 + dy, 113, 85 + dy], fill=col(CREAM))
        label(d, (146, 56 + dy), 'GENETICS LAB  //  TODAY', F_M, MUST, t, 0.15, stroke=3)
        label(d, (W - 470, 63 + dy), 'HUMAN VARIATION STUDY', F_S, TEAL, t, 0.35)
        dim = 1 - 0.55 * ease((t - T_DNA + 0.3) / 0.5)
        # panel 1: skull size
        u1 = (t - T_SKULL + 0.25) / 0.35
        if u1 > 0:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay, 'RGBA')
            panel(ld, B1, 'SKULL VOLUME')
            skull(lay, ld, 405, 450, t, T_SKULL)
            label(ld, (150, 712), 'VOL  1,350 cm³  (AVG)', F_S, TEAL, t, T_SKULL + 1.0)
            if t > T_SKULL + 0.6:
                ld.rounded_rectangle([140, 770, 670, 840], 22, fill=col(CREAM), outline=col(INK), width=5)
            label(ld, (162, 784), 'NO LINK TO INTELLIGENCE', F_M, INK, t, T_SKULL + 0.6)
            layer_paste(im, lay, dim, B1, u1)
        # panel 2: the ranking
        u2 = (t - T_RANK + 0.25) / 0.35
        if u2 > 0:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay, 'RGBA')
            panel(ld, B2, 'VARIATION BY GROUP')
            curves(ld, (1255, 290, 1775, 690), t, T_RANK)
            label(ld, (1260, 712), 'RANKING BY RACE:', F_S, TEAL, t, T_RANK + 0.4)
            if t > T_RANK + 0.7:
                ld.rounded_rectangle([1250, 770, 1520, 840], 22, fill=col(CORAL), outline=col(INK), width=5)
            label(ld, (1274, 784), 'NOT VALID', F_M, INK, t, T_RANK + 0.7)
            layer_paste(im, lay, dim, B2, u2)
        # panel 3: the helix between two genomes, and the match
        u3 = (t - T_DNA + 0.3) / 0.35
        if u3 > 0:
            lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(lay, 'RGBA')
            panel(ld, B3)
            for x_, s_ in ((760, 'PERSON A'), (1110, 'PERSON B')):
                tw = ld.textlength(s_, font=F_S)
                ld.rounded_rectangle([x_ + 26 - tw / 2 - 14, 168, x_ + 26 + tw / 2 + 14, 206], 16, fill=col(MUST), outline=col(INK), width=4)
                ld.text((x_ + 26 - tw / 2, 172), s_, font=F_S, fill=col(INK))
            strip(ld, 760, 225, 860, t, 1, diff)
            strip(ld, 1110, 225, 860, t, 1, diff)
            helix(ld, 960, 230, 855, t)
            layer_paste(im, lay, 1.0, B3, u3)
            uu = ease((t - T_DNA) / max(0.4, T_PCT - T_DNA))
            val = 99.9 * (1 - (1 - uu) ** 3)
            s = f'{val:.1f}%'
            tw = d.textlength('99.9%', font=F_XL)
            pa_ = ease(u3)
            d.rounded_rectangle([960 - tw / 2 - 44 + 12, 898 + 12, 960 + tw / 2 + 44 + 12, 1050 + 12], 40, fill=col(INK, 0.55 * pa_))
            d.rounded_rectangle([960 - tw / 2 - 44, 898, 960 + tw / 2 + 44, 1050], 40, fill=col(CREAM, pa_), outline=col(INK, pa_), width=7)
            if pa_ > 0.5:
                sw = d.textlength(s, font=F_XL)
                d.text((960 - sw / 2, 880), s, font=F_XL, fill=col(INK))
            if uu >= 1:
                la = ease((t - T_PCT) / 0.3)
                if la > 0.02:
                    d.rounded_rectangle([1310, 930, 1850, 1030], 24, fill=col(TEAL, la), outline=col(INK, la), width=5)
                    m_ = Image.new('L', (W, H), 0)
                    md = ImageDraw.Draw(m_)
                    md.text((1336, 942), 'OF DNA SHARED', font=F_M, fill=int(255 * la))
                    md.text((1336, 984), 'BY ANY TWO PEOPLE', font=F_M, fill=int(255 * la))
                    im.paste(Image.new('RGB', (W, H), INK), (0, 0), m_)
        # a soft scan band over the screen
        sy = int((t * 260) % (H + 300)) - 150
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rectangle([0, sy, W, sy + 40], fill=(120, 230, 215, 10))
        im.paste(ov, (0, 0), ov)
        p.stdin.write(np.asarray(im.convert('RGB')).tobytes())
    p.stdin.close()
    p.wait()
    print(OUT, n, 'frames', round(DUR, 2), 's')


if __name__ == '__main__':
    main()
