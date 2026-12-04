"""Ep 3 desk kit (port of ep2/tools/desk_kit.py, Dec 2, 2026: Ep 3 narration, ep3/build, renders on C:; Ep 2's file is
untouched). Ep 2 desk kit: real photographs and papers as physical objects on Ep 1's wooden tabletop (raster, numpy + OpenCV).

Built on ep1/tools/photo_desk.py (the tabletop, the true drop: Ellis Nov 26) with Ellis's Ep 2 rule for real images:
every real image is a PRINT, never a flat picture: paper thickness (a darker edge on the shadow side), a slight curl
(lifted edges, a light-to-shade roll across the sheet), a white or cream border on Flow's aged photo-paper surface
(flow/in/tex_photo_paper.jpg), creases, wear and grain, a soft drop shadow that is wide and faint while the print is in
the air and tightens into a contact shadow as it lands, and a little parallax on the push (things on the desk grow a
touch faster than the desk under them). Stamps are ink pressed into the paper or the desk (no white cards).

  from desk_kit import *
  sc = Scene('desk_weyler', stem, a, b, dur)        a, b: narration slot in the chapter (s); dur may run past b
  sc.cam(keys)                                      [(t, cx, cy, view_width_world_px), ...] eased between keys
  p = sc.add(photo(ARC('...jpg'), width=1300, crop=None, seed=3), at=(cx, cy), rot=-3, t=1.2)   drops in at t
  p.decal(stamp('BUTCHER', ...), (x, y), t=4.0)    ink pressed into that paper at t (card px, from its centre)
  sc.add(ink(stamp(...)), at=..., t=...)            ink pressed into the desk
  sc.add(tape('GEN. VALERIANO WEYLER', 54), ...)    the orange label strip, as tape slapped onto the desk
  sc.add(hand('the man at the gate', 60), ..., write=1.2)   the teal hand, written on
  sc.render(stills=[...])                           -> OUT_DESK/<name>.mp4 (1920x1080, 30 fps, narration a..b under it)
"""
import math, os, re, subprocess, sys, shutil, json
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
EP2 = os.path.abspath(os.path.join(EP3, '..', 'ep2'))        # Ep 2: the Flow textures and the cached tabletop only
EP1T = os.path.abspath(os.path.join(EP3, '..', 'ep1', 'tools'))
sys.path.insert(0, HERE)
sys.path.insert(0, EP1T)
from ex_style3 import (Words3, read_time, TEAL, TEAL_D, CORAL, CORAL_D, ORANGE, CREAM, BONE, BONE_D, INK, CHINA,   # noqa: F401
                       CHINA_D, SPAIN, out_dir, no_d, slot3, wav as wav3, duration, contact_sheet)
Words2 = Words3                     # Ep 2 pieces copied over keep working

Image.MAX_IMAGE_PIXELS = None
W, H, FPS = 1920, 1080, 30
BUILD = os.path.join(EP3, 'build', 'desk_kit')
OUT_DESK = out_dir('desk')          # C:/15minhistory_renders/ep3/renders/2d/desk (never D:)
OUT_TERMS = out_dir('term')
FLOW = os.path.join(EP2, 'flow', 'in')
ARC = lambda f: os.path.join(EP3, 'img', 'archival', f)
ARC2 = lambda f: os.path.join(EP2, 'img', 'archival', f)     # Ep 2's real images (reuse, no download)
FONTDIR = os.path.abspath(os.path.join(EP3, '..', '..', 'Hawaii_Samples', 'fonts'))
FONTS = dict(Abril='AbrilFatface-full.ttf', Inter8='Inter-800-full.ttf', Inter='Inter-600-full.ttf', Plex='IBMPlexMono-full.ttf',
             Elite='SpecialElite.ttf', Pen='NanumPenScript-full.ttf', Playfair='PlayfairDisplay-900-full.ttf',
             Fell='IMFellEnglish.ttf', FellSC='IMFellEnglishSC.ttf', Old='OldStandardTT.ttf', Serif='NotoSerif-400.ttf')
os.makedirs(BUILD, exist_ok=True)
INK_CORAL = (205, 74, 62)          # coral stamp ink as it sits in paper (the palette coral, a shade deeper)
INK_TEAL = (19, 140, 121)          # Ep 1's teal hand on paper (#138c79)
TEAL_HAND = (47, 224, 196)         # the teal hand on the dark desk


def hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


_FC = {}


def font(fam, size):
    k = (fam, int(size))
    if k not in _FC:
        _FC[k] = ImageFont.truetype(os.path.join(FONTDIR, FONTS[fam]), int(size))
    return _FC[k]


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ease_out(u, p=3):
    u = clamp(u)
    return 1 - (1 - u) ** p


# ---------------------------------------------------------------- the tabletop (Ep 1's, cached)
WW, WH = 4400, 2600


def tabletop():
    p = os.path.join(BUILD, 'table.png')
    p2 = os.path.join(EP2, 'build', 'desk_kit', 'table.png')    # Ep 2's bake of Ep 1's tabletop (read, not written)
    if not os.path.exists(p) and os.path.exists(p2):
        shutil.copy(p2, p)
    if not os.path.exists(p):
        import photo_desk
        photo_desk.tabletop().save(p)
    return np.asarray(Image.open(p).convert('RGB')).astype(np.float32)


def texture(name, w, h, seed=0, crop=None):
    """a Flow texture cropped/flipped by seed and resized to w x h (float RGB)"""
    im = Image.open(os.path.join(FLOW, name)).convert('RGB')
    if crop:
        im = im.crop(crop)
    rng = np.random.default_rng(seed)
    iw, ih = im.size
    # take the largest piece of the texture with the target's aspect, offset by seed
    ar = w / h
    cw, ch = (iw, int(iw / ar)) if iw / ih < ar else (int(ih * ar), ih)
    cw, ch = min(cw, iw), min(ch, ih)
    k = rng.uniform(0.82, 1.0)
    cw2, ch2 = int(cw * k), int(ch * k)
    x0, y0 = int(rng.uniform(0, iw - cw2)), int(rng.uniform(0, ih - ch2))
    im = im.crop((x0, y0, x0 + cw2, y0 + ch2))
    if rng.random() < 0.5:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if rng.random() < 0.5:
        im = im.transpose(Image.FLIP_TOP_BOTTOM)
    return np.asarray(im.resize((w, h), Image.BICUBIC)).astype(np.float32)


# ---------------------------------------------------------------- paper things (RGBA uint8, card px)
def _wear(a, alpha, rng, creases=(3, 5), strength=1.0, stains=True):
    """creases (a light ridge with a dark side), edge wear, rounded corners, a stain or two, scratches; in place"""
    h, w = alpha.shape
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    sh = np.zeros((h, w), np.float32)
    for c in range(rng.integers(*creases)):
        ang = rng.uniform(0, math.pi)
        nx, ny = math.cos(ang), math.sin(ang)
        off = rng.uniform(-0.35, 0.35) * w
        dist = (X - w / 2) * nx + (Y - h / 2) * ny - off + 5 * np.sin((X * ny - Y * nx) / rng.uniform(40, 90))
        ww = rng.uniform(1.6, 3.2)
        sh += strength * rng.uniform(7, 13) * (np.exp(-(dist / ww) ** 2) - 1.3 * np.exp(-((dist + 2.2 * ww) / ww) ** 2))
    a += sh[..., None]
    if stains:
        for s_ in range(rng.integers(0, 2)):
            sx, sy, sr = rng.uniform(0.1, 0.9) * w, rng.uniform(0.1, 0.9) * h, rng.uniform(0.08, 0.18) * w
            wob = 1 + 0.08 * np.sin(np.arctan2(Y - sy, X - sx) * rng.integers(3, 7) + rng.uniform(0, 6))
            rr = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2) / (sr * wob)
            ring = np.exp(-((rr - 1) / 0.06) ** 2) * 0.5 + np.clip(1 - rr, 0, 1) ** 0.5 * 0.18
            a += ring[..., None] * np.array([-8, -18, -34], np.float32) * strength
    for s_ in range(rng.integers(4, 10)):
        x1, y1 = rng.uniform(0, w), rng.uniform(0, h)
        an = rng.uniform(0, math.pi)
        ln = rng.uniform(0.06, 0.3) * w
        dx, dy = ln * math.cos(an), ln * math.sin(an)
        tp = np.clip(((X - x1) * dx + (Y - y1) * dy) / (dx * dx + dy * dy), 0, 1)
        dd = np.sqrt((X - (x1 + tp * dx)) ** 2 + (Y - (y1 + tp * dy)) ** 2)
        a += (np.exp(-(dd / 0.7) ** 2) * rng.uniform(15, 40) * strength)[..., None]
    r = max(3, int(w * 0.012))
    for cx, cy in ((r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)):
        m = ((X - cx) ** 2 + (Y - cy) ** 2 > r * r) & (np.abs(X - cx) <= r) & (np.abs(Y - cy) <= r) & \
            (((X < cx) if cx < w / 2 else (X > cx)) & ((Y < cy) if cy < h / 2 else (Y > cy)))
        alpha[m] = 0
    edge = np.minimum.reduce([X, Y, w - 1 - X, h - 1 - Y])
    # edge wear: the rim is a little darker and grubbier, with a few nicks of fibre
    a *= (1 - 0.13 * np.exp(-edge / 6))[..., None]
    nick = (edge < 2.5) & (rng.random((h, w)) < 0.25)
    alpha[nick] = 0.0


def _tone(img, mode):
    """the picture as a period print: 'sepia' (albumen warm), 'silver' (cool grey), 'news' (ink on newsprint)"""
    p = img.astype(np.float32)
    lum = p.mean(-1, keepdims=True)
    if mode == 'sepia':
        sep = lum * np.array([1.07, 0.96, 0.80]) + np.array([14, 6, -6])
        p = p * 0.25 + sep * 0.75
        p = p * 0.88 + 18
    elif mode == 'silver':
        p = lum * np.array([1.0, 0.99, 0.95]) * 0.9 + 16
    elif mode == 'color':
        p = p * 0.92 + 10
    else:
        p = lum.repeat(3, -1)
    return np.clip(p, 0, 255)


def photo(path, width=1300, crop=None, seed=1, tone='sepia', border=0.055, bottom=0.04, damage=1.0, rot90=0, curl=0.6):
    """a real photograph as an old print: the picture toned and set on Flow's aged photo paper with a cream border"""
    im = Image.open(path).convert('RGB')
    if rot90:
        im = im.rotate(90 * rot90, expand=True)
    if crop:
        W0, H0 = im.size
        im = im.crop(tuple(int(c * (W0 if i % 2 == 0 else H0)) if c <= 1.0 else int(c) for i, c in enumerate(crop)))
    rng = np.random.default_rng(seed)
    bd = int(width * border)
    iw = width - 2 * bd
    ih = int(iw * im.size[1] / im.size[0])
    pic = np.asarray(im.resize((iw, ih), Image.LANCZOS))
    pw, ph = width, ih + 2 * bd + int(width * bottom)
    paper = texture('tex_photo_paper.jpg', pw, ph, seed=seed, crop=(40, 30, 1336, 738))
    paper = paper * 0.55 + np.array([236, 228, 208], np.float32) * 0.45      # the border stays a clean cream
    a = paper.copy()
    p = _tone(pic, tone)
    # the paper's surface shows through the picture a little (silvering, foxing), and the edges of the image fall off
    surf = paper[bd:bd + ih, bd:bd + iw] / np.array([236, 228, 208], np.float32)
    p = p * (0.72 + 0.28 * surf)
    yy, xx = np.mgrid[0:ih, 0:iw].astype(np.float32)
    vg = 1 - 0.14 * (((xx - iw / 2) / (iw / 2)) ** 4 + ((yy - ih / 2) / (ih / 2)) ** 4)
    p *= vg[..., None]
    a[bd:bd + ih, bd:bd + iw] = p
    # a hairline where the print's emulsion stops
    a[bd - 1:bd + 1, bd:bd + iw] *= 0.93
    a[bd + ih - 1:bd + ih + 1, bd:bd + iw] *= 0.93
    alpha = np.ones((ph, pw), np.float32)
    _wear(a, alpha, rng, strength=damage)
    return Card(a, alpha, curl=curl, seed=seed)


def sheet(path=None, width=1200, crop=None, seed=1, tex='tex_newsprint.jpg', mult=0.92, torn=False, damage=0.7, curl=0.5,
          aspect=None, ink_dark=0.0, rot90=0, base=None):
    """a printed or written page (newspaper, letter, book page): the scan multiplied onto a Flow paper texture so the
    page's own paper tone comes through; torn=True gives a ragged torn edge (a newspaper cutting)"""
    rng = np.random.default_rng(seed)
    if path:
        im = Image.open(path).convert('L')
        if rot90:
            im = im.rotate(90 * rot90, expand=True)
        if crop:
            W0, H0 = im.size
            im = im.crop(tuple(int(c * (W0 if i % 2 == 0 else H0)) if c <= 1.0 else int(c) for i, c in enumerate(crop)))
        hgt = int(width * im.size[1] / im.size[0]) if aspect is None else int(width / aspect)
        g = np.asarray(im.resize((width, hgt), Image.LANCZOS)).astype(np.float32) / 255
        # levels: the scan's paper goes to white (the texture supplies the paper), the ink stays ink
        lo, hi = np.percentile(g, 3), np.percentile(g, 75)
        g = np.clip((g - lo) / max(1e-3, hi - lo), 0, 1) ** (1.0 + ink_dark)
    else:
        hgt = int(width / (aspect or 1.4))
        g = np.ones((hgt, width), np.float32)
    paper = texture(tex, width, hgt, seed=seed) if base is None else base
    inkc = np.array([34, 28, 22], np.float32)
    a = inkc + (paper - inkc) * (g[..., None] * mult + (1 - mult))
    alpha = np.ones((hgt, width), np.float32)
    if torn:
        Y, X = np.mgrid[0:hgt, 0:width].astype(np.float32)
        def jag(n, s):
            x = np.arange(n)
            return (np.sin(x / 9.0 + s) * 3 + np.sin(x / 3.1 + 2 * s) * 1.6 + rng.normal(0, 1.1, n)).astype(np.float32) + 7
        top, bot, lef, rig = jag(width, 1), jag(width, 2), jag(hgt, 3), jag(hgt, 4)
        m = (Y < top[None, :]) | (Y > hgt - 1 - bot[None, :]) | (X < lef[:, None]) | (X > width - 1 - rig[:, None])
        alpha[m] = 0
        rim = (Y < top[None, :] + 3) | (Y > hgt - 4 - bot[None, :]) | (X < lef[:, None] + 3) | (X > width - 4 - rig[:, None])
        a[rim & ~m] = a[rim & ~m] * 0.6 + np.array([236, 230, 214], np.float32) * 0.4
    _wear(a, alpha, rng, creases=(2, 4), strength=damage, stains=False)
    return Card(a, alpha, curl=curl, seed=seed)


class Card:
    """a flat thing on the desk, in its own px: rgb float (h, w, 3), alpha (h, w); decals are ink pressed into it"""

    def __init__(self, rgb, alpha, curl=0.5, seed=0, thick=3.0, kind='paper'):
        self.rgb, self.alpha = rgb.astype(np.float32), alpha.astype(np.float32)
        self.h, self.w = alpha.shape
        self.curl, self.seed, self.thick, self.kind = curl, seed, thick, kind
        self.decals = []
        self._cache = (None, None)
        self._bake_curl()

    def _bake_curl(self):
        """a slight curl: the sheet rolls up a little along one edge pair (light side catches the lamp, the far side
        darkens), and the lifted edges sit a hair out from the centre (perspective from above)"""
        rng = np.random.default_rng(self.seed + 99)
        h, w = self.h, self.w
        Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
        u, v = X / w * 2 - 1, Y / h * 2 - 1
        ax = rng.uniform(-0.4, 0.4)
        s = u * math.cos(ax) + v * math.sin(ax)             # across the curl
        lift = self.curl * (s ** 2) * 0.5 + self.curl * 0.15 * (v ** 2)
        slope = np.gradient(lift, axis=1) * w * 0.5 * (-0.7) + np.gradient(lift, axis=0) * h * 0.5 * (-0.55)
        shade = 1 + 0.10 * slope * 6 / max(0.2, self.curl + 0.2)
        self.shade = np.clip(shade, 0.84, 1.10).astype(np.float32)
        # displacement: lifted parts move a little away from the centre
        k = 0.012
        self.mapx = (X - u * lift * w * k).astype(np.float32)
        self.mapy = (Y - v * lift * h * k).astype(np.float32)

    def decal(self, img_rgba, xy, t, color=None, press=0.12, op=0.9, write=None, blend='ink', sweep=None):
        """ink pressed into this card at time t: img_rgba is an RGBA uint8 (its colour is the ink), xy = its centre in
        card px from the card's centre; write = seconds to write it on left to right (handwriting / typing)"""
        self.decals.append(dict(img=img_rgba, xy=xy, t=t, press=press, op=op, write=write, blend=blend, sweep=sweep))
        return self

    def state(self, t):
        key = []
        for d in self.decals:
            if t < d['t']:
                key.append(0)
            else:
                end = d['t'] + (d['write'] or d['press'])
                key.append(1000 if t >= end else int((t - d['t']) * FPS) + 1)
        return tuple(key)

    def image(self, t):
        """the card at time t (decals applied, curl and shade baked): (rgba float premultiplied-ready, alpha)"""
        k = self.state(t)
        if self._cache[0] == k:
            return self._cache[1]
        rgb = self.rgb.copy()
        for d, s in zip(self.decals, k):
            if s == 0:
                continue
            _apply_decal(rgb, self.w, self.h, d, t)
        rgb = cv2.remap(rgb, self.mapx, self.mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) * self.shade[..., None]
        al = cv2.remap(self.alpha, self.mapx, self.mapy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0)
        # paper thickness: a darker rim of the sheet's edge shows on the side away from the lamp (down and right)
        th = self.thick
        M = np.float32([[1, 0, th * 0.8], [0, 1, th]])
        edge = cv2.warpAffine(al, M, (self.w, self.h))
        pad = int(th + 2)
        out_a = np.zeros((self.h + pad, self.w + pad), np.float32)
        out_rgb = np.zeros((self.h + pad, self.w + pad, 3), np.float32)
        ec = np.array([150, 136, 112], np.float32) if self.kind == 'paper' else np.array([120, 70, 30], np.float32)
        out_a[:self.h, :self.w] = np.maximum(al, edge)
        out_rgb[:self.h, :self.w] = ec
        m = al[..., None]
        out_rgb[:self.h, :self.w] = out_rgb[:self.h, :self.w] * (1 - m) + rgb * m
        res = (np.clip(out_rgb, 0, 255), out_a)
        self._cache = (k, res)
        return res


def _apply_decal(rgb, w, h, d, t):
    img = d['img']
    u = clamp((t - d['t']) / (d['write'] or d['press']))
    a = img[..., 3].astype(np.float32) / 255 * d['op']
    col = img[..., :3].astype(np.float32)
    ih, iw = a.shape
    if d['write'] and d.get('sweep') == 'angle':
        # a loop drawn round: revealed by angle from the upper left, clockwise
        yy, xx = np.mgrid[0:ih, 0:iw].astype(np.float32)
        ang = (np.arctan2(yy - ih / 2, xx - iw / 2) + math.pi * 0.75) % (2 * math.pi)
        a = a * np.clip((u * 2 * math.pi * 1.04 - ang) / 0.15, 0, 1)
    elif d['write']:
        # written on left to right with a soft pen edge
        xs = np.arange(iw, dtype=np.float32)
        a = a * np.clip((u * (iw + 30) - xs) / 30, 0, 1)[None, :]
    else:
        a = a * min(1.0, u * 1.6)
    cx, cy = d['xy'][0] + w / 2, d['xy'][1] + h / 2
    x0, y0 = int(round(cx - iw / 2)), int(round(cy - ih / 2))
    sx0, sy0 = max(0, -x0), max(0, -y0)
    x1, y1 = min(w, x0 + iw), min(h, y0 + ih)
    if x1 <= max(0, x0) or y1 <= max(0, y0):
        return
    aa = a[sy0:sy0 + y1 - max(0, y0), sx0:sx0 + x1 - max(0, x0)][..., None]
    cc = col[sy0:sy0 + y1 - max(0, y0), sx0:sx0 + x1 - max(0, x0)]
    reg = rgb[max(0, y0):y1, max(0, x0):x1]
    if d['blend'] == 'ink':          # ink soaks in: multiply toward the ink colour, keeps the paper's grain
        reg[:] = reg * (1 - aa) + (reg * cc / 255.0 * 0.3 + cc * 0.7) * aa
    else:
        reg[:] = reg * (1 - aa) + cc * aa


# ---------------------------------------------------------------- ink, tape, hand, type (RGBA uint8)
def _noise(h, w, seed, scale=2.0):
    rng = np.random.default_rng(seed)
    n = cv2.GaussianBlur(rng.random((h, w)).astype(np.float32), (0, 0), scale)
    n = (n - n.min()) / max(1e-6, n.max() - n.min())
    return n


def stamp(word, top=None, bottom=None, size=110, color=INK_CORAL, rot=-6, seed=3, box=True, family='Abril'):
    """a rubber stamp as it prints: double-ruled box, small line over (and under) the word, the ink broken and uneven"""
    f = font(family, size)
    fs = font('Inter8', int(size * 0.42))
    wd = max(f.getlength(word), fs.getlength(top or '') * 1.25, fs.getlength(bottom or '') * 1.25) + size * 0.9
    hh = size * (1.25 + (0.5 if top else 0) + (0.5 if bottom else 0)) + size * 0.4
    pad = 40
    im = Image.new('L', (int(wd + 2 * pad), int(hh + 2 * pad)), 0)
    d = ImageDraw.Draw(im)
    x0, y0, x1, y1 = pad, pad, pad + wd, pad + hh
    if box:
        lw = max(4, int(size * 0.07))
        d.rounded_rectangle([x0, y0, x1, y1], radius=int(size * 0.12), outline=255, width=lw)
        d.rounded_rectangle([x0 + lw * 2.2, y0 + lw * 2.2, x1 - lw * 2.2, y1 - lw * 2.2], radius=int(size * 0.06), outline=255,
                            width=max(2, lw // 2))
    y = y0 + size * 0.28
    if top:
        d.text(((x0 + x1) / 2, y + size * 0.2), top, font=fs, fill=255, anchor='mm')
        y += size * 0.5
    d.text(((x0 + x1) / 2, y + size * 0.62), word, font=f, fill=255, anchor='mm')
    y += size * 1.25
    if bottom:
        d.text(((x0 + x1) / 2, y + size * 0.15), bottom, font=fs, fill=255, anchor='mm')
    im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    a = np.asarray(im).astype(np.float32) / 255
    h_, w_ = a.shape
    n1, n2 = _noise(h_, w_, seed, 1.2), _noise(h_, w_, seed + 1, 18)
    a = a * np.clip(0.7 + 0.8 * n2, 0, 1) * (n1 > 0.12) * np.clip(0.85 + 0.4 * n1, 0, 1)    # uneven pressure, broken ink
    rgba = np.zeros((h_, w_, 4), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = np.clip(a * 255, 0, 255).astype(np.uint8)
    return rgba


def text_img(s, size, family, color, spacing=0, rot=0.0, pad=12, lines=None, lh=1.15, align='left'):
    """plain text as RGBA (for type and hand); lines: a list of lines (s ignored)"""
    f = font(family, size)
    lines = lines or [s]
    wd = max(f.getlength(l) + spacing * len(l) for l in lines)
    asc, desc = f.getmetrics()
    lhp = (asc + desc) * lh
    im = Image.new('L', (int(wd + 2 * pad), int(lhp * len(lines) + 2 * pad)), 0)
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        lw = f.getlength(l) + spacing * len(l)
        x = pad + (wd - lw) / 2 if align == 'center' else pad
        if spacing:
            for ch in l:
                d.text((x, pad + i * lhp), ch, font=f, fill=255)
                x += f.getlength(ch) + spacing
        else:
            d.text((x, pad + i * lhp), l, font=f, fill=255)
    if rot:
        im = im.rotate(rot, resample=Image.BICUBIC, expand=True)
    a = np.asarray(im)
    rgba = np.zeros(a.shape + (4,), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = a
    return rgba


def tape_card(s, size=54, seed=5, fill=ORANGE, ink=INK, family='Abril', sub=None):
    """the channel's orange label strip as a piece of tape: torn ends, a faint sheen, the words in Abril
    (size is about the on-screen px at the desk's usual scale; the world size is 1.5x)"""
    size = int(size * 1.5)
    f = font(family, size)
    pad = size * 0.38
    wd = int(f.getlength(s) + 2 * pad)
    sub_h = 0
    if sub:
        fs = font('Plex', int(size * 0.62))
        wd = max(wd, int(fs.getlength(sub) + 2 * pad))
        sub_h = int(size * 0.78)
    hh = int(size * 1.28) + sub_h
    rng = np.random.default_rng(seed)
    im = Image.new('RGB', (wd, hh), hexrgb(fill))
    d = ImageDraw.Draw(im)
    d.text((pad, size * 0.08), s, font=f, fill=hexrgb(ink))
    if sub:
        d.text((pad, size * 1.18), sub, font=font('Plex', int(size * 0.62)), fill=hexrgb(ink))
    rgb = np.asarray(im).astype(np.float32)
    Y, X = np.mgrid[0:hh, 0:wd].astype(np.float32)
    rgb *= (1.04 - 0.08 * Y / hh)[..., None]
    rgb += (_noise(hh, wd, seed, 1.0)[..., None] - 0.5) * 10
    alpha = np.ones((hh, wd), np.float32)
    lj = 6 + 5 * np.sin(Y[:, 0] / 3.3 + seed) + rng.normal(0, 2, hh)
    rj = 6 + 5 * np.sin(Y[:, 0] / 2.7 + 2 * seed) + rng.normal(0, 2, hh)
    alpha[X < lj[:, None]] = 0
    alpha[X > wd - 1 - rj[:, None]] = 0
    c = Card(rgb, alpha, curl=0.05, seed=seed, thick=1.5)
    c.kind = 'tape'
    return c


def ink_card(rgba):
    """ink lying straight on the desk (a stamp on the wood, chalk-like): no paper, no shadow"""
    c = Card(np.zeros(rgba.shape[:2] + (3,), np.float32), np.zeros(rgba.shape[:2], np.float32), curl=0.0)
    c.kind = 'ink'
    c.ink = rgba
    return c


# ---------------------------------------------------------------- scene
class Item:
    def __init__(self, card, at, rot, t, fall=0.5, depth=1.0, slide=None, enter='drop', hop=1.0, exit=None, z=0):
        self.card, self.at, self.rot, self.t, self.fall = card, at, rot, t, fall
        self.depth, self.slide, self.enter, self.hop, self.exit = depth, slide, enter, hop, exit
        self.blur = None          # (t0, t1, sigma): a rack focus on this item
        self.dim = None           # fn(t) -> 0..1 darkening
        self.write = None
        rng = np.random.default_rng(card.seed + 7)
        self.tilt_dir = rng.uniform(-1, 1, 2)
        self.spin = rng.choice([-1, 1]) * rng.uniform(4, 9)
        self._sh = None

    def decal(self, img, xy, t, **k):
        self.card.decal(img, xy, t, **k)
        return self

    def shadows(self):
        if self._sh is None:
            _, al = self.card.image(-1)
            pad = int(max(self.card.w, self.card.h) * 0.08)
            a = np.pad(al, pad)
            self._sh = (cv2.GaussianBlur(a, (0, 0), max(1.5, self.card.w * 0.004)),
                        cv2.GaussianBlur(a, (0, 0), self.card.w * 0.018),
                        cv2.GaussianBlur(a, (0, 0), self.card.w * 0.05), pad)
        return self._sh

    def pose(self, t):
        """(h height 0..1, dx, dy world offset, rot, extra scale, tilt) at time t; None if not yet on"""
        u = (t - self.t) / self.fall
        if u < 0:
            return None
        tl = t - self.t - self.fall
        hop = 0.0
        if 0 <= tl < 0.24:
            hop = math.sin(tl / 0.24 * math.pi) * 0.05 * self.hop
        rot = self.rot
        if self.enter == 'drop':
            uu = clamp(u)
            fall = uu * uu
            h = (1 - fall) + hop
            rot += self.spin * (1 - fall)
            if tl >= 0:
                rot += 0.8 * self.spin / 6 * math.exp(-tl / 0.14) * math.sin(tl / 0.14 * math.pi)
            dx, dy = 0.0, 0.0
        elif self.enter == 'slide':
            e = ease_out(u, 3)
            h = 0.12 * (1 - e)
            sx, sy = self.slide or (-1400, 0)
            dx, dy = sx * (1 - e), sy * (1 - e)
            rot += 4 * (1 - e)
        else:  # 'press' (ink): no motion
            h, dx, dy = 0.0, 0.0, 0.0
        if self.exit:
            te, ex, ey = self.exit
            v = clamp((t - te) / 0.6)
            if v > 0:
                e = v * v
                dx += ex * e
                dy += ey * e
                h += 0.1 * math.sin(v * math.pi)
        return h, dx, dy, rot


class Scene:
    def __init__(self, name, stem, a, b, dur=None, out=OUT_DESK, dark=0.0):
        self.name, self.stem, self.a, self.b = name, stem, a, b
        self.dur = dur if dur is not None else b - a
        self.out = no_d(out)
        self.items = []
        self.overlays = []           # fn(frame_float, t, cam) -> None (screen-space drawing)
        self.keys = [(0, WW / 2, WH / 2, 2600)]
        self.push = 0.035            # the slow push over every hold (log-zoom over the clip)
        self.shake = []              # (t, amp): a stamp hitting the desk
        self.dark = dark             # the quiet desk: darken the table (0..1)
        self.focus = None            # fn(t) -> (sigma) a whole-frame rack focus blur (rare)
        self.desk_dim = None         # fn(t) -> 0..1 extra darkness on the desk only

    def W(self):
        return Words3(self.stem, t0=self.a)

    def cam(self, keys):
        self.keys = keys

    def add(self, card, at, rot=0.0, t=0.0, **k):
        it = Item(card, at, rot, t, **k)
        if card.kind == 'ink':
            it.enter = 'press'
            it.fall = k.get('fall', 0.12)
        self.items.append(it)
        return it

    # camera: eased between keys (smoothstep per segment), plus the slow push and stamp shakes
    def view(self, t):
        ks = self.keys
        if t <= ks[0][0]:
            c = ks[0][1:]
        elif t >= ks[-1][0]:
            c = ks[-1][1:]
        else:
            for i in range(len(ks) - 1):
                if ks[i][0] <= t <= ks[i + 1][0]:
                    u = ease((t - ks[i][0]) / max(1e-6, ks[i + 1][0] - ks[i][0]))
                    c = tuple(ks[i][j] + (ks[i + 1][j] - ks[i][j]) * u for j in (1, 2, 3))
                    break
        cx, cy, vw = c
        vw *= math.exp(-self.push * t / max(1.0, self.dur) * 3)
        for ts, amp in self.shake:
            dt = t - ts
            if 0 <= dt < 0.3:
                k = amp * math.exp(-dt / 0.07)
                cx += k * math.sin(dt * 90)
                cy += k * math.cos(dt * 70)
        vh = vw * H / W
        cx = min(max(cx, vw / 2 + 2), WW - vw / 2 - 2)
        cy = min(max(cy, vh / 2 + 2), WH - vh / 2 - 2)
        return cx, cy, vw

    def frame(self, t, table):
        cx, cy, vw = self.view(t)
        s = W / vw
        s0 = W / self.view(0)[2]
        # the desk
        M = np.float32([[s, 0, W / 2 - cx * s], [0, s, H / 2 - cy * s]])
        fr = cv2.warpAffine(table, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        if self.dark:
            fr *= (1 - self.dark)
        if self.desk_dim:
            fr *= 1 - self.desk_dim(t)
        light = (math.sin(t * 0.35) * 6, math.cos(t * 0.27) * 4)       # the lamp's slow drift (shadow wander)
        for it in self.items:
            p = it.pose(t)
            if p is None:
                continue
            self._draw(fr, it, p, t, cx, cy, s, s0, light)
        for ov in self.overlays:
            ov(fr, t, (cx, cy, s))
        return fr

    def _draw(self, fr, it, p, t, cx, cy, s, s0, light):
        h, dx, dy, rot = p
        card = it.card
        # parallax: a thing on the desk grows a touch faster than the desk on the push
        si = s * (s / s0) ** (0.5 * (it.depth - 1.0) + 0.12)
        si *= 1 + 0.32 * h                                           # in the air, nearer the lens
        wx, wy = it.at[0] + dx, it.at[1] + dy
        if it.enter == 'drop' and h > 0:                             # falling in from above the frame
            u = clamp((t - it.t) / it.fall)
            fallh = (1 - u * u)
            wy -= fallh * (H / s * 0.9 + card.h * 0.6)
        sx, sy = W / 2 + (wx - cx) * s * (si / s) ** 0.5, H / 2 + (wy - cy) * s * (si / s) ** 0.5
        tilt = h * 0.10
        if card.kind == 'ink':
            rgba = card.ink
            hh, ww = rgba.shape[:2]
            src = np.float32([[0, 0], [ww, 0], [ww, hh], [0, hh]])
            dst = _corners(sx, sy, ww, hh, si * (1 + 0.15 * (1 - clamp((t - it.t) / it.fall))), rot, 0, (0, 0))
            Hm = cv2.getPerspectiveTransform(src, dst)
            x0, y0, x1, y1 = _bbox(dst)
            if x1 <= x0 or y1 <= y0:
                return
            T = np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ Hm
            a = cv2.warpPerspective(rgba[..., 3].astype(np.float32) / 255, T, (x1 - x0, y1 - y0))
            k = clamp((t - it.t) / it.fall) * 0.97
            if it.write:
                xs = np.arange(x1 - x0, dtype=np.float32)
                u = clamp((t - it.t) / it.write)
                a *= np.clip((u * (x1 - x0 + 40) - xs) / 40, 0, 1)[None, :]
                k = 0.95
            if getattr(it, 'fade_out', None) is not None:
                k *= 1 - clamp((t - it.fade_out) / 0.4)
                if k <= 0.005:
                    return
            col = np.array(rgba[0, 0, :3], np.float32)
            reg = fr[y0:y1, x0:x1]
            if getattr(it, 'halo', False):
                sa = cv2.GaussianBlur(a * k, (0, 0), 5)[..., None] * 0.75
                reg *= 1 - sa
            aa = (a * k)[..., None]
            reg[:] = reg * (1 - aa) + (reg * 0.15 + col * 0.85) * aa
            return
        rgb, al = card.image(t)
        hh, ww = al.shape
        src = np.float32([[0, 0], [ww, 0], [ww, hh], [0, hh]])
        tilt_v = (it.tilt_dir[0] * tilt, it.tilt_dir[1] * tilt)
        dst = _corners(sx, sy, ww, hh, si, rot, 0, tilt_v)
        # shadows: the soft one is wide and faint while high, the contact one firms up as it lands
        sh_c, sh_s, sh_w, pad = it.shadows()
        lift = 0.012 + h
        off = ((12 + 160 * h) * si + light[0], (18 + 220 * h) * si + light[1])
        if card.kind == 'tape':
            off = ((4 + 60 * h) * si, (6 + 80 * h) * si)
        for img, op, grow in ((sh_w, (0.30 if card.kind != 'tape' else 0.15) * (0.5 + 0.5 * (1 - min(1, h))), 1.0 + 0.10 * h),
                              (sh_s, 0.42 * (1 - min(1, h)) ** 1.5, 1.0 + 0.04 * h),
                              (sh_c, 0.55 * (1 - min(1, h * 3)) ** 2, 1.0)):
            if op < 0.01:
                continue
            ph_, pw_ = img.shape
            ssrc = np.float32([[0, 0], [pw_, 0], [pw_, ph_], [0, ph_]])
            k = 0.35 if img is sh_c else 1.0
            sdst = _corners(sx + off[0] * k, sy + off[1] * k, pw_, ph_, si * grow, rot, 0, (0, 0))
            self._mul(fr, img, ssrc, sdst, op * (1 - 0.0 * lift))
        Hm = cv2.getPerspectiveTransform(src, dst)
        x0, y0, x1, y1 = _bbox(dst)
        if x1 <= x0 or y1 <= y0:
            return
        T = np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ Hm
        a = cv2.warpPerspective(al, T, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
        c = cv2.warpPerspective(rgb, T, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
        if it.blur:
            sg = it.blur(t)
            if sg > 0.3:
                c = cv2.GaussianBlur(c, (0, 0), sg)
                a = cv2.GaussianBlur(a, (0, 0), sg)
        # lamp light: in the air the print catches more light; on the desk, the pool falls off to the frame edges
        lit = 1.0 + 0.06 * h
        if it.dim:
            lit *= 1 - it.dim(t)
        reg = fr[y0:y1, x0:x1]
        aa = a[..., None]
        reg[:] = reg * (1 - aa) + c * lit * aa

    def _mul(self, fr, img, src, dst, op):
        Hm = cv2.getPerspectiveTransform(src, dst)
        x0, y0, x1, y1 = _bbox(dst)
        if x1 <= x0 or y1 <= y0:
            return
        T = np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ Hm
        a = cv2.warpPerspective(img, T, (x1 - x0, y1 - y0))
        reg = fr[y0:y1, x0:x1]
        reg *= (1 - a * op)[..., None] * np.array([1, 0.985, 0.97], np.float32) + (a * op)[..., None] * np.array([0.10, 0.07, 0.05], np.float32)

    # ------------------------------------------------------------ output
    def render(self, stills=(), still_only=False, scale=1.0, audio_end=None, log=None, splits=None):
        table = tabletop()
        n = int(round(self.dur * FPS))
        os.makedirs(self.out, exist_ok=True)
        rng = np.random.default_rng(0)
        grain = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8)[..., None] * 3.0 for _ in range(4)]
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        vig = (1 - 0.22 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.3)[..., None]
        if still_only:
            outs = []
            for ts in stills:
                fr = self.frame(ts, table) * vig + grain[0]
                p = os.path.join(BUILD, f'{self.name}_{ts:05.2f}.png')
                Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(p)
                outs.append(p)
            return outs
        silent = os.path.join(BUILD, self.name + '_silent.mp4')
        pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                               '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent],
                              stdin=subprocess.PIPE)
        want = {min(n - 1, int(round(ts * FPS))): ts for ts in stills}
        for f in range(n):
            t = f / FPS
            fr = self.frame(t, table) * vig + grain[(f // 3) % 4]      # the grain boils on 3s, like Ep 1's desk
            fr8 = np.clip(fr, 0, 255).astype(np.uint8)
            pr.stdin.write(fr8.tobytes())
            if f in want:
                Image.fromarray(fr8).save(os.path.join(self.out, f'{self.name}_{want[f]:05.2f}.png'))
        pr.stdin.close()
        pr.wait()
        wav = wav3(self.stem)
        if splits:
            # one continuous scene cut into several clips: (name, t0, t1, narration_end_abs)
            outs = []
            for nm, t0, t1, bend in splits:
                out = os.path.join(self.out, nm + '.mp4')
                na = max(0.05, min(t1 - t0, bend - (self.a + t0)))
                fl = f'[1:a]atrim=0:{na:.3f},asetpts=N/SR/TB,afade=t=out:st={max(0, na - 0.12):.3f}:d=0.12,apad[v]'
                subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-i', silent, '-ss', f'{self.a + t0:.3f}', '-i', wav,
                                '-filter_complex', fl, '-map', '0:v', '-map', '[v]', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium',
                                '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-t', f'{t1 - t0:.3f}', out], check=True)
                msg = f'{nm}: {t1 - t0:.2f} s against a {bend - (self.a + t0):.2f} s slot ({(t1 - t0) - (bend - (self.a + t0)):+.2f})'
                print(msg, flush=True)
                if log is not None:
                    log.append(msg)
                outs.append(out)
            return outs
        out = os.path.join(self.out, self.name + '.mp4')
        b = self.b if audio_end is None else audio_end
        na = max(0.05, min(self.dur, b - self.a))
        fl = f'[1:a]atrim=0:{na:.3f},asetpts=N/SR/TB,afade=t=out:st={max(0, na - 0.12):.3f}:d=0.12,apad[v]'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-ss', f'{self.a:.3f}', '-i', wav, '-filter_complex', fl,
                        '-map', '0:v', '-map', '[v]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{self.dur:.3f}', out], check=True)
        msg = f'{self.name}: {self.dur:.2f} s against a {self.b - self.a:.2f} s slot ({self.dur - (self.b - self.a):+.2f})'
        print(msg, flush=True)
        if log is not None:
            log.append(msg)
        return out


def _corners(cx, cy, w, h, s, rot, _unused, tilt):
    """the four corners of a w x h card centred at (cx, cy) at scale s, rotated, with a perspective tilt (tx, ty):
    the corners on the tilted-up side grow (nearer the lens)"""
    c, sn = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    out = []
    for x, y in ((-w / 2, -h / 2), (w / 2, -h / 2), (w / 2, h / 2), (-w / 2, h / 2)):
        z = 1 + tilt[0] * (x / (w / 2)) + tilt[1] * (y / (h / 2))
        X, Y = x * s * z, y * s * z
        out.append((cx + X * c - Y * sn, cy + X * sn + Y * c))
    return np.float32(out)


def _bbox(dst):
    x0 = int(max(0, math.floor(dst[:, 0].min()) - 1))
    y0 = int(max(0, math.floor(dst[:, 1].min()) - 1))
    x1 = int(min(W, math.ceil(dst[:, 0].max()) + 1))
    y1 = int(min(H, math.ceil(dst[:, 1].max()) + 1))
    return x0, y0, x1, y1


# ---------------------------------------------------------------- screen-space type (for a line set beside a paper)
def screen_text(fr, x, y, lines, size, family='Inter8', color=CREAM, op=1.0, anchor='la', shadow=True, lh=1.18, spacing=0):
    """draw lines of type straight onto the frame (screen px) with a soft shadow; op 0..1"""
    if op <= 0.01:
        return
    f = font(family, size)
    asc, desc = f.getmetrics()
    lhp = (asc + desc) * lh
    wd = int(max(f.getlength(l) for l in lines) + 40)
    hh = int(lhp * len(lines) + 40)
    im = Image.new('L', (wd, hh), 0)
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        if anchor == 'ra':
            d.text((wd - 20 - f.getlength(l), 20 + i * lhp), l, font=f, fill=255)
        elif anchor == 'ma':
            d.text(((wd - f.getlength(l)) / 2, 20 + i * lhp), l, font=f, fill=255)
        else:
            d.text((20, 20 + i * lhp), l, font=f, fill=255)
    a = np.asarray(im).astype(np.float32) / 255 * op
    x0 = int(x - 20 - (wd - 40 if anchor == 'ra' else (wd - 40) / 2 if anchor == 'ma' else 0))
    y0 = int(y - 20)
    col = np.array(hexrgb(color) if isinstance(color, str) else color, np.float32)
    if shadow:
        sa = cv2.GaussianBlur(a, (0, 0), 6) * 0.7
        _blend(fr, sa, x0 + 4, y0 + 6, np.zeros(3, np.float32))
    _blend(fr, a, x0, y0, col)


def _blend(fr, a, x0, y0, col):
    h, w = a.shape
    sx0, sy0 = max(0, -x0), max(0, -y0)
    X0, Y0 = max(0, x0), max(0, y0)
    X1, Y1 = min(W, x0 + w), min(H, y0 + h)
    if X1 <= X0 or Y1 <= Y0:
        return
    aa = a[sy0:sy0 + Y1 - Y0, sx0:sx0 + X1 - X0][..., None]
    fr[Y0:Y1, X0:X1] = fr[Y0:Y1, X0:X1] * (1 - aa) + col * aa


def contact(paths, out, cols=3, w=640):
    ims = [Image.open(p).convert('RGB') for p in paths]
    h = int(w * 9 / 16)
    sheet_ = Image.new('RGB', (w * cols, h * ((len(ims) + cols - 1) // cols)))
    for i, im in enumerate(ims):
        sheet_.paste(im.resize((w, h)), ((i % cols) * w, (i // cols) * h))
    sheet_.save(out, quality=82)
    return out


# ---------------------------------------------------------------- the rough cut's slots
def slot(stem, first, last=None, pre=0.15):
    """(stem, a, b) of a narration slot: Ep 3 has no rough cut yet, so slots are word times (ex_style3.slot3): from just
    before `first` to the end of `last` (None = the chapter's end) in that chapter's WAV"""
    return slot3(stem, first, last, pre)


def quote_overlay(sc, x, y, words, size=50, width=760, family='Inter8', color=CREAM, mark=None, quotes=True, op_fn=None, lh=1.2):
    """a quoted line set straight on the frame beside a paper, word by word on the narrator's timing.
    words: [(word, t_shown), ...]; mark: set of word indexes drawn in coral (the key words)"""
    f = font(family, size)
    toks = [w for w, _ in words]
    if quotes:
        toks = ['“' + toks[0]] + toks[1:-1] + [toks[-1] + '”'] if len(toks) > 1 else ['“' + toks[0] + '”']
    lines, cur = [], []
    for i, tk in enumerate(toks):
        trial = ' '.join(toks[j] for j in cur + [i])
        if cur and f.getlength(trial) > width:
            lines.append(cur); cur = [i]
        else:
            cur.append(i)
    lines.append(cur)
    asc, desc = f.getmetrics()
    lhp = (asc + desc) * lh

    def ov(fr, t, cam):
        base = 1.0 if op_fn is None else op_fn(t)
        if base <= 0.01:
            return
        for li, ln in enumerate(lines):
            xx = x
            for i in ln:
                tk = toks[i] + ' '
                k = clamp((t - words[i][1]) / 0.18) * base
                if k > 0:
                    col = hexrgb(CORAL) if (mark and i in mark) else (hexrgb(color) if isinstance(color, str) else color)
                    screen_text(fr, xx, y + li * lhp + 10 * (1 - k), [tk], size, family, col, op=k)
                xx += f.getlength(tk)
    sc.overlays.append(ov)
    return lines


def hand_ring(w, h, color=INK_CORAL, lw=9, seed=2):
    """a hand-drawn loop (RGBA), w x h, a little overshoot"""
    pad = 20
    im = Image.new('L', (w + 2 * pad, h + 2 * pad), 0)
    d = ImageDraw.Draw(im)
    pts = []
    for i in range(0, 211):
        u = i / 180
        a = -math.pi * 0.75 + 2 * math.pi * u
        k = 1 + 0.04 * math.sin(2 * a + seed) + 0.05 * (u - 0.5)
        pts.append((pad + w / 2 + w / 2 * k * math.cos(a), pad + h / 2 + h / 2 * k * math.sin(a)))
    d.line(pts, fill=255, width=lw, joint='curve')
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(0.8)))
    rgba = np.zeros(a.shape + (4,), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = a
    return rgba
