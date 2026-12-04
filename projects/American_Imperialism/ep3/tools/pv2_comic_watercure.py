"""Comic: the water cure (ch 8), Dec 2, 2026. Five Flow comic panels in the series sprite style, the act shown ONLY in shadow.

Replaces the cut's ch 8 stretch from "Some soldiers also used torture" through the end of Riley's take (+0.42 s): roughcut v4
shots #96 (ch8_c1_r2), #97 (ch8_c1b_r2), #98 + #99 (qc_riley), cut 8:49.01 -> 9:09.36. The piece's clock t = cut - 529.005.

  * a dark ink-grey comic page; the panels sit on it with thin cream borders and dark gutters. P2 wipes in, then the page
    pans panel to panel (eased 0.5 s slides): P2 can (0-6.25: "torture ... water cure ... waterboarding") > P1 street
    (6.25-10.75: "In 1900, Sergeant Charles Riley ... questioning") > P4 witnesses (10.75-12.75: "a town's mayor on the island
    of Panay") > P3 shadows, which grows to full screen under Riley's take; his words type into cream caption boxes on the
    take's own word times (box 1 top-left, box 2 bottom-right after his pause); P3 dissolves into P5 (same framing, the
    shadows gone) from "a stream", drops still falling; the captions clear in the last 0.3 s
  * every panel has a slow eased push, and living motion layered as masked overlays (flat shapes, no photo particles):
      P1 clouds drifting in the sky band, 3 small birds crossing high, palm crowns and foreground foliage swaying (masked
         displacement), a little dust at the soldiers' feet
      P2 the stream flowing (scrolling streaks inside the stream mask), splash droplets cycling at the rim, drips into the dust
      P3 the shadow-stream flowing, ripples in the puddle, the shadows breathing (opacity toward the empty wall + 1 px drift),
         a cloud shadow sliding over the wall, foreground leaves swaying
      P4 dust motes in the doorway light, the thatch fringe swaying, a faint heat shimmer / flicker on the bright street
      P5 drops falling from the spout with rings in the puddle, a bird crossing, the same leaves and cloud shadow as P3
    every particle system is pre-seeded random births (no loop); sways are sums of incommensurate sines
  * sound: the chapter narration (57.196-70.149 s, as in the cut's ch 8 sync map) + Riley's take (v06) at t 13.094 (cut
    542.099), mixed raw like qv2; a quiet distant trickle (procedural bubbles, low-passed, outdoor reflections, air) under
    P2 / P3, the dawn village very low under P1 / P4, sparse soft drips (faucet_drip_spot, low) on P5's drop impacts.
    The ambience is also written alone as comic_watercure_amb.wav

  python -X utf8 pv2_comic_watercure.py            render -> C:/15minhistory_renders/ep3/renders/2d/v2/comic_watercure/
  python -X utf8 pv2_comic_watercure.py --stills   stills only (build/v2/comic_watercure/)
  python -X utf8 pv2_comic_watercure.py --masks    mask previews (build/v2/comic_watercure/)
"""
import os, sys, json, math, time, subprocess
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
SRC = os.path.join(EP3, 'flow', 'in', 'watercure')
AUDIO = os.path.join(EP3, 'public', 'audio')
SFX = os.path.join(EP3, 'sfx')
FONTDIR = os.path.abspath(os.path.join(EP3, '..', '..', 'Hawaii_Samples', 'fonts'))
OUT = 'C:/15minhistory_renders/ep3/renders/2d/v2/comic_watercure'
BUILD = os.path.join(EP3, 'build', 'v2', 'comic_watercure')
assert not OUT.upper().startswith('D:')
os.makedirs(BUILD, exist_ok=True)

W, H, FPS = 1920, 1080, 24
SW, SH = 1376, 768                 # panel source px
K2 = 2                             # panels are worked at 2x
CUT0 = 529.005                     # cut time of t = 0 (shot #96's in)
NAR0, NAR1 = 57.1961875, 70.1485   # ch 8 narration span laid at t = 0 (contiguous in the cut's sync map)
TAKE_T = 542.219 - 0.12 - CUT0     # t of the take wav's 0 (qc_riley's take: its first word at cut 542.219)
DUR = 20.35                        # cut 549.355: 0.42 s after "mouth." ends; the cut's "The Army's" lands 0.08 s later

PAGE = np.array((34, 33, 31), np.float32)
CREAM = np.array((238, 230, 212), np.float32)
INK = (22, 20, 18)
PW = 1800                          # panel width on the page
PH = PW * SH / SW
PX, PY = (W - PW) / 2, (H - PH) / 2
GUT = 64                           # gutter
BORDER = 5


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def ease5(x):
    x = clamp(x)
    return x * x * x * (x * (6 * x - 15) + 10)


# ---------------------------------------------------------------- the words
NW = json.load(open(os.path.join(AUDIO, 'ch08_the_war_nobody_named.words.json'), encoding='utf-8'))['words']
RW = json.load(open(os.path.join(AUDIO, 'v06_riley.words.json'), encoding='utf-8'))['words']


def nt(word, after=57.9):
    for w in NW:
        if w['s'] >= after and w['w'].strip('".,"').lower().startswith(word.lower()):
            return w['s'] - NAR0
    raise KeyError(word)


TAKE = [(w['w'], TAKE_T + w['s'], TAKE_T + w['e']) for w in RW]
T_THIS, T_AND = TAKE[0][1], TAKE[14][1]
T_STREAM = TAKE[17][1]
T_END = TAKE[-1][2]

# ---------------------------------------------------------------- the page timeline
# strip slots: 0 P2, 1 P1, 2 P4, 3 P3 (P5 dissolves in over P3)
SLIDES = [(6.25, 0.55), (10.75, 0.55), (12.72, 0.55)]   # page pans 0>1, 1>2, 2>3
WIPE = (0.0, 0.38)
FULL = (13.2, 0.85)                # P3 grows to full bleed
DISS = (T_STREAM - 0.05, 1.0)      # P3 > P5
CAPS_OUT = (DUR - 0.32, 0.30)
ZF = max(W / PW, H / PH) * 1.004


def cam(t):
    """page camera x (in slot units)"""
    x = 0.0
    for i, (t0, d) in enumerate(SLIDES):
        x = i + ease5((t - t0) / d) if t >= t0 else x
        if t < t0:
            break
    return x


# Ken Burns per panel: (t_in, t_out, z0, z1, focus src px)
KB = {
    'p2': (0.0, 6.8, 1.015, 1.11, (700, 470)),
    'p1': (6.25, 11.3, 1.02, 1.11, (735, 455)),
    'p4': (10.75, 13.27, 1.035, 1.085, (790, 390)),
    'p3': (12.72, DUR, 1.0, 1.06, (760, 400)),
}


def kb_crop(name, t):
    t0, t1, z0, z1, f = KB[name]
    u = ease((t - t0) / (t1 - t0))
    z = z0 + (z1 - z0) * u
    cw, ch = SW / z, SH / z
    cx = SW / 2 + (f[0] - SW / 2) * u * 0.75
    cy = SH / 2 + (f[1] - SH / 2) * u * 0.75
    cx = clamp(cx, cw / 2, SW - cw / 2)
    cy = clamp(cy, ch / 2, SH - ch / 2)
    return cx - cw / 2, cy - ch / 2, cw, ch


# ---------------------------------------------------------------- panels and masks
def load(n):
    im = cv2.imread(os.path.join(SRC, n), cv2.IMREAD_COLOR)[..., ::-1]
    assert im.shape[:2] == (SH, SW), n
    return cv2.resize(im, (SW * K2, SH * K2), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)


IMG = {}
M = {}


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def poly_mask(pts, shape=(SH, SW)):
    m = np.zeros(shape, np.uint8)
    cv2.fillPoly(m, [np.int32(pts)], 255)
    return m > 0


def soft(m, dil=0, blur=0):
    m = m.astype(np.float32)
    if dil:
        m = cv2.dilate(m, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * dil + 1, 2 * dil + 1)))
    if blur:
        m = cv2.GaussianBlur(m, (0, 0), blur)
    return np.clip(m, 0, 1)


def up(m):
    return cv2.resize(m.astype(np.float32), (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)


def setup():
    names = {'p1': 'wc_panel1_street_r1.jpg', 'p2': 'wc_panel2_can_r1.jpg', 'p3': 'wc_panel3_shadow_r1.jpg',
             'p4': 'wc_panel4_witness_r1.jpg', 'p5': 'wc_panel5_after_r1.jpg'}
    for k, n in names.items():
        IMG[k] = load(n)
    sm = {k: cv2.imread(os.path.join(SRC, n))[..., ::-1].astype(np.float32) for k, n in names.items()}
    L = {k: lum(v) for k, v in sm.items()}
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    # P1 sky: bluish, light, high
    p1 = sm['p1']
    sky = (L['p1'] > 150) & (p1[..., 2] > p1[..., 0] - 4) & (yy < 250)
    sky = cv2.morphologyEx(sky.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    M['p1_sky'] = up(soft(sky, 0, 2.5) * np.clip((250 - yy) / 90, 0, 1))
    # P1 sways: dark foliage within regions (anchor = where the plant is rooted; tips move more)
    dark1 = L['p1'] < 42
    M['p1_sway'] = [
        # (weight mask 2x, amplitude src px, freq Hz, phase, spatial wave)
        (up(soft(dark1 & poly_mask([(190, 0), (580, 0), (580, 250), (190, 250)]), 4, 4) * np.clip((260 - yy) / 200, 0, 1)), 2.4, 0.23, 0.0),
        (up(soft(dark1 & poly_mask([(905, 0), (1170, 0), (1170, 240), (905, 240)]), 4, 4) * np.clip((250 - yy) / 200, 0, 1)), 2.2, 0.19, 1.7),
        (up(soft(dark1 & poly_mask([(0, 340), (300, 470), (440, 768), (0, 768)]), 5, 5) * np.clip((yy - 340) / 300, 0.15, 1)), 3.0, 0.17, 0.9),
        (up(soft(dark1 & poly_mask([(1140, 600), (1376, 600), (1376, 768), (1100, 768)]), 5, 5)), 2.4, 0.21, 2.6),
        (up(soft(dark1 & poly_mask([(890, 190), (1080, 190), (1060, 420), (895, 420)]), 4, 4)), 1.8, 0.27, 4.1),
    ]
    # P2 stream (bluish, between the spout and the can), the can rim
    p2 = sm['p2']
    blu2 = (p2[..., 2] > p2[..., 0] + 12) & (L['p2'] > 90)
    M['p2_stream'] = up(soft(blu2 & poly_mask([(680, 160), (730, 160), (725, 300), (700, 590), (655, 590), (668, 300)]), 0, 1.0))
    # P3 stream (pale, the shadow-stream) and puddle; the shadows (vs P5)
    p3 = sm['p3']
    st3 = (L['p3'] > 150) & poly_mask([(912, 205), (936, 205), (930, 330), (918, 480), (900, 480), (906, 330)])
    M['p3_stream'] = up(soft(st3, 1, 1.0))
    pud3 = (p3[..., 2] > p3[..., 0] + 10) & (yy > 560)
    M['p3_puddle'] = up(soft(pud3, 0, 1.5))
    p5 = sm['p5']
    pud5 = (p5[..., 2] > p5[..., 0] + 10) & (yy > 560)
    M['p5_puddle'] = up(soft(pud5, 0, 1.5))
    shad = ((L['p5'] - L['p3']) > 40) & (L['p3'] < 120) & poly_mask([(410, 270), (930, 270), (930, 600), (410, 600)])
    shad = cv2.morphologyEx(shad.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8)) > 0
    M['p3_shadow'] = up(soft(shad, 2, 2.0))
    M['p35_wall'] = up(soft((np.maximum(L['p3'], L['p5']) > 175) & (yy < 590), 0, 2.0))
    dark3 = (L['p3'] < 78) & (L['p5'] < 78) & (sm['p3'][..., 0] >= sm['p3'][..., 2] + 6)
    M['p35_sway'] = [
        (up(soft(dark3 & poly_mask([(0, 40), (330, 40), (420, 600), (440, 768), (0, 768)]) & ~poly_mask([(150, 0), (260, 0), (240, 460), (150, 460)]), 5, 5)
            * np.clip((yy - 40) / 500, 0.2, 1)), 2.6, 0.18, 0.4),
        (up(soft(dark3 & poly_mask([(1140, 570), (1376, 570), (1376, 768), (1120, 768)]), 5, 5)), 2.4, 0.22, 2.2),
        (up(soft(dark3 & poly_mask([(380, 630), (620, 630), (640, 768), (360, 768)]), 4, 4) * np.clip((768 - yy) / 90, 0, 1)), 1.8, 0.29, 3.3),
    ]
    # P4: the thatch fringe over the door, the bright street
    p4 = sm['p4']
    fr = poly_mask([(548, 40), (960, 40), (960, 175), (548, 175)])
    M['p4_fringe'] = up(soft(fr, 0, 6) * np.clip((yy - 40) / 120, 0, 1))
    street = (L['p4'] > 170) & poly_mask([(560, 425), (950, 425), (950, 690), (580, 690)])
    M['p4_street'] = up(soft(street, 0, 3))
    M['p4_shaft'] = up(soft(poly_mask([(560, 120), (950, 120), (1030, 768), (470, 768)]), 0, 30))


# ---------------------------------------------------------------- motion layers
def sway(img, regions, t, seed=0):
    """masked displacement: each region's foliage swings a few px (tips more), a slow travelling wave across it"""
    h, w = img.shape[:2]
    gs = 8
    gy, gx = np.mgrid[0:h:gs, 0:w:gs].astype(np.float32)
    dx = np.zeros_like(gx)
    dy = np.zeros_like(gx)
    for i, (wm, amp, f, ph) in enumerate(regions):
        wv = wm[::gs, ::gs]
        s = (0.72 * np.sin(2 * math.pi * f * t + ph + gy * 0.0016 + gx * 0.0009) +
             0.28 * np.sin(2 * math.pi * f * 2.37 * t + ph * 1.9 + gx * 0.0021))
        dx += wv * s * amp * K2
        dy += wv * np.cos(2 * math.pi * f * 1.31 * t + ph) * amp * 0.35 * K2
    if not np.any(np.abs(dx) > 0.05):
        return img
    dx = cv2.resize(dx, (w, h), interpolation=cv2.INTER_LINEAR)
    dy = cv2.resize(dy, (w, h), interpolation=cv2.INTER_LINEAR)
    ys, xs = np.nonzero((np.abs(dx) > 0.05) | (np.abs(dy) > 0.05))
    y0, y1, x0, x1 = max(0, ys.min() - 8), min(h, ys.max() + 9), max(0, xs.min() - 8), min(w, xs.max() + 9)
    my, mx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    out = img.copy()
    out[y0:y1, x0:x1] = cv2.remap(img, mx - dx[y0:y1, x0:x1], my - dy[y0:y1, x0:x1], cv2.INTER_LINEAR,
                                  borderMode=cv2.BORDER_REFLECT)
    return out


def blend_layer(img, layer, col, op=1.0, roi=None):
    """layer: uint8 alpha (same size as img or roi); col: rgb"""
    if roi is None:
        y0, x0 = 0, 0
    else:
        x0, y0 = roi
    h, w = layer.shape
    a = layer.astype(np.float32)[..., None] * (op / 255)
    reg = img[y0:y0 + h, x0:x0 + w]
    reg[:] = reg * (1 - a) + np.asarray(col, np.float32) * a


class Births:
    """pre-seeded random births over [t0, t1] at a mean rate: deterministic per frame, never a loop"""

    def __init__(self, seed, t0, t1, rate, jitter=0.6):
        r = np.random.default_rng(seed)
        self.items = []
        t = t0
        while t < t1:
            self.items.append((t, r.random(8)))
            t += (1 / rate) * (1 - jitter + 2 * jitter * r.random())

    def alive(self, t, life):
        return [(tb, u) for tb, u in self.items if tb <= t < tb + life]


def stream_flow(img, mask, t, speed, amp, seed, tilt=0.0):
    """flowing streaks inside a stream mask: a vertically stretched noise texture scrolled down"""
    ys, xs = np.nonzero(mask > 0.02)
    if len(ys) == 0:
        return
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    h, w = y1 - y0, x1 - x0
    key = ('tex', seed)
    if key not in M:
        r = np.random.default_rng(seed)
        n = r.random((256, 64)).astype(np.float32)
        n = cv2.GaussianBlur(n, (0, 0), sigmaX=1.2, sigmaY=6)
        n = cv2.resize(n, (64 * 2, 256 * 8), interpolation=cv2.INTER_CUBIC)
        n = (n - n.mean()) / (n.std() + 1e-6)
        M[key] = n
    tex = M[key]
    th, tw = tex.shape
    oy = int(-t * speed * K2) % th
    rows = (np.arange(h) + oy) % th
    cols = (np.arange(w) * tw // max(1, w + 30) + 7) % tw
    tt = tex[rows][:, cols]
    sh = np.clip(tt, -2.2, 2.2)
    hi = np.clip(sh - 0.6, 0, None) * 1.0 - np.clip(-sh - 0.9, 0, None) * 0.55
    m = mask[y0:y1, x0:x1]
    img[y0:y1, x0:x1] += (hi * m * amp)[..., None] * np.array((0.92, 0.97, 1.0), np.float32)


def draw_drop(layer, x, y, vx, vy, r):
    """an elongated drop along its velocity"""
    sp = math.hypot(vx, vy)
    ang = math.degrees(math.atan2(vy, vx)) if sp > 1 else 90
    ln = r * (1 + min(2.2, sp / 500))
    cv2.ellipse(layer, (int(round(x * 4)), int(round(y * 4))), (max(1, int(ln * 4)), max(1, int(r * 4))), ang, 0, 360, 255,
                -1, cv2.LINE_AA, 2)


def rings(layer, cx, cy, age, life, rmax, shift=2):
    u = age / life
    r = rmax * (1 - (1 - u) ** 2)
    a = int(255 * (1 - u) ** 1.3)
    if a <= 4:
        return
    cv2.ellipse(layer, (int(cx * 4), int(cy * 4)), (max(1, int(r * 4)), max(1, int(r * 0.28 * 4))), 0, 0, 360, a,
                max(1, int(K2 * 1.2)), cv2.LINE_AA, 2)


def bird(layer, x, y, s, flap):
    """a small flat bird, gull-like: two bent wing strokes, the flap moves elbows and tips"""
    k = s * 4
    f = math.sin(flap)
    el, tp = -2.6 - 2.4 * f, -1.0 + 4.2 * f          # elbow / tip heights (up is negative)
    X, Y = x * 4, y * 4
    pts = np.int32([[X - 13 * k, Y + tp * k], [X - 6 * k, Y + el * k], [X, Y], [X + 6 * k, Y + el * k], [X + 13 * k, Y + tp * k]])
    cv2.polylines(layer, [pts], False, 255, max(1, int(0.9 * k)), cv2.LINE_AA, 2)
    cv2.ellipse(layer, (int(X), int(Y + 0.4 * k)), (int(2.2 * k), int(1.0 * k)), 0, 0, 360, 255, -1, cv2.LINE_AA, 2)


# per-panel births (panel-local t is the piece clock)
B = {}


def births():
    B['p1_dust'] = Births(11, 5.0, 12.0, 5.0)
    B['p2_splash'] = Births(21, -1.0, 7.5, 15.0)
    B['p2_drip'] = Births(22, -1.0, 7.5, 3.2)
    B['p3_ripple'] = Births(31, 11.0, DUR, 2.4)
    B['p5_drop'] = Births(51, 16.5, DUR, 1.9, 0.35)
    B['p4_mote'] = [np.random.default_rng(41 + i).random(6) for i in range(70)]


def fx_p1(img, t):
    img = sway(img, M['p1_sway'], t)
    # clouds: flat pale shapes drifting right in the sky band
    if 'p1_clouds' not in M:
        r = np.random.default_rng(12)
        cl = []
        for i in range(5):
            cx, cy, s = r.uniform(-300, 1300), r.uniform(25, 150), r.uniform(0.7, 1.3)
            blobs = [(r.uniform(-90, 90) * s, r.uniform(-14, 10) * s, r.uniform(22, 44) * s) for _ in range(7)]
            cl.append((cx, cy, s, blobs, r.uniform(9, 15)))
        M['p1_clouds'] = cl
    q = 4
    lay = np.zeros((SH * K2 // q, SW * K2 // q), np.uint8)
    for cx, cy, s, blobs, v in M['p1_clouds']:
        x = (cx + v * t) % 1700 - 200
        for bx, by, br in blobs:
            cv2.ellipse(lay, (int((x + bx) * K2 / q), int((cy + by) * K2 / q)), (int(br * 1.6 * K2 / q), int(br * 0.62 * K2 / q)), 0,
                        0, 360, 255, -1, cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 1.2)
    lay = cv2.resize(lay, (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255 * M['p1_sky'] * 0.34
    img += (np.array((247, 244, 236), np.float32) - img) * lay[..., None]
    # three birds crossing high, left to right
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for (t0, y0, v, s, ph) in ((6.6, 70, 150, 0.95, 0.0), (7.3, 52, 140, 0.8, 1.9), (8.4, 96, 160, 0.85, 3.1)):
        x = 520 + (t - t0) * v
        if 380 < x < 1250:
            yb = y0 + 5 * math.sin((t - t0) * 1.7 + ph)
            bird(lay, x * K2, yb * K2, s * K2 * 0.9, (t - t0) * 2 * math.pi * 3.1 + ph)
    blend_layer(img, lay, (52, 50, 50), 0.85)
    # dust at the soldiers' feet: low tan puffs drifting back
    lay = np.zeros((SH * K2 // 2, SW * K2 // 2), np.uint8)
    feet = (642, 712, 772, 845)
    for tb, u in B['p1_dust'].alive(t, 1.6):
        age = (t - tb) / 1.6
        x = feet[int(u[0] * 4) % 4] + (u[1] - 0.5) * 30 - age * 18
        y = 596 - age * 16 + u[2] * 6
        rr = 6 + 16 * age
        a = int(255 * math.sin(math.pi * age) ** 1.5 * (0.5 + 0.5 * u[3]))
        cv2.ellipse(lay, (int(x * K2 / 2), int(y * K2 / 2)), (int(rr * K2 / 2), int(rr * 0.45 * K2 / 2)), 0, 0, 360, a, -1,
                    cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 3)
    lay = cv2.resize(lay, (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)
    blend_layer(img, lay, (214, 196, 160), 0.30)
    return img


def fx_p2(img, t):
    stream_flow(img, M['p2_stream'], t, 520, 26, 5)
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    edge = np.zeros_like(lay)
    g = 950
    for tb, u in B['p2_splash'].alive(t, 0.7):
        a = t - tb
        side = -1 if u[0] < 0.5 else 1
        x0 = 690 + side * (10 + u[1] * 70)
        y0 = 585 + u[2] * 8
        vx = side * (40 + u[3] * 150)
        vy = -(120 + u[4] * 230)
        x, y = x0 + vx * a, y0 + vy * a + 0.5 * g * a * a
        if y > y0 + 40:
            continue
        r = (1.2 + u[5] * 1.6) * K2
        draw_drop(edge, x * K2, y * K2, vx, vy + g * a, r + 1.1)
        draw_drop(lay, x * K2, y * K2, vx, vy + g * a, r)
    for tb, u in B['p2_drip'].alive(t, 0.6):
        a = t - tb
        x = 805 + u[0] * 40
        y = 640 + u[1] * 25 + 0.5 * 1300 * a * a
        draw_drop(edge, x * K2, y * K2, 0, 1300 * a, (1.8 + u[2]) * K2 + 1.1)
        draw_drop(lay, x * K2, y * K2, 0, 1300 * a, (1.8 + u[2]) * K2)
    blend_layer(img, edge, (88, 116, 136), 0.85)
    blend_layer(img, lay, (196, 220, 234), 0.95)
    return img


def fx_p35(t, kd):
    """P3 and P5 share the framing: each gets its own layer, then the dissolve, then the shared sway / cloud shadow"""
    out = None
    if kd < 1:
        a = IMG['p3'].copy()
        # the shadows breathe: a touch toward the empty wall, a 1 px drift of the light
        br = 0.5 + 0.5 * math.sin(2 * math.pi * t / 3.3 + 0.6) * 0.8 + 0.1 * math.sin(2 * math.pi * t / 1.37)
        ms = M['p3_shadow'][..., None]
        sh = 1.2 * math.sin(2 * math.pi * t / 4.7) * K2
        p3s = np.roll(IMG['p3'], int(round(sh)), axis=1)
        a = a * (1 - ms) + (p3s * (1 - 0.055 * br) + IMG['p5'] * 0.055 * br) * ms
        stream_flow(a, M['p3_stream'], t, 430, 20, 6)
        lay = np.zeros((SH * K2, SW * K2), np.uint8)
        for tb, u in B['p3_ripple'].alive(t, 1.3):
            rings(lay, (900 + u[0] * 160) * K2, (608 + u[1] * 40) * K2, t - tb, 1.3, (22 + u[2] * 24) * K2)
        lay = (lay.astype(np.float32) * M['p3_puddle']).astype(np.uint8)
        blend_layer(a, lay, (176, 198, 214), 0.75)
        out = a
    if kd > 0:
        b = IMG['p5'].copy()
        lay = np.zeros((SH * K2, SW * K2), np.uint8)
        edge = np.zeros_like(lay)
        rl = np.zeros_like(lay)
        for tb, u in B['p5_drop'].alive(t, 2.2):
            a_ = t - tb
            grow = 0.28
            if a_ < grow:                       # the drop swells at the spout lip
                draw_drop(edge, 922 * K2, (212 + 3 * a_ / grow) * K2, 0, 1, (1.0 + 1.6 * a_ / grow) * K2 + 1)
                draw_drop(lay, 922 * K2, (212 + 3 * a_ / grow) * K2, 0, 1, (1.0 + 1.6 * a_ / grow) * K2)
                continue
            f = a_ - grow
            y = 215 + 0.5 * 1500 * f * f
            yimp = 598 + u[0] * 6
            if y < yimp:
                x = 922 - (y - 215) * 0.022
                draw_drop(edge, x * K2, y * K2, 0, 1500 * f, 2.4 * K2 + 1.1)
                draw_drop(lay, x * K2, y * K2, 0, 1500 * f, 2.4 * K2)
            else:
                ti = math.sqrt(2 * (yimp - 215) / 1500)
                age = f - ti
                if age < 1.4:
                    rings(rl, 913 * K2, yimp * K2, age, 1.4, (26 + u[1] * 10) * K2)
                    if age > 0.18:
                        rings(rl, 913 * K2, yimp * K2, age - 0.18, 1.2, (15 + u[1] * 6) * K2)
        rl = (rl.astype(np.float32) * np.clip(M['p5_puddle'] * 1.5, 0, 1)).astype(np.uint8)
        blend_layer(b, rl, (178, 200, 216), 0.8)
        blend_layer(b, edge, (70, 96, 118), 0.85)
        blend_layer(b, lay, (190, 214, 230), 0.95)
        # a bird crosses high, right to left
        lay = np.zeros((SH * K2, SW * K2), np.uint8)
        x = 1330 - (t - 18.75) * 560
        if 300 < x < 1400:
            bird(lay, x * K2, (64 + 10 * math.sin((t - 18.75) * 2.2)) * K2, 0.95 * K2, (t - 18.75) * 2 * math.pi * 3.4 + 1)
        blend_layer(b, lay, (40, 40, 44), 0.9)
        out = b if out is None else out * (1 - kd) + b * kd
    out = sway(out, M['p35_sway'], t)
    # a cloud shadow slides over the wall
    yy = M.setdefault('yy4', np.mgrid[0:SH * K2 // 4, 0:SW * K2 // 4].astype(np.float32) * 4 / K2)
    cx = 200 + (t - 12.7) * 95
    d = ((yy[1] - cx) / 260) ** 2 + ((yy[0] - 230) / 200) ** 2
    cs = np.exp(-d * 1.4) * (0.11 * (0.6 + 0.4 * kd + 0.0))
    cs = cv2.resize(cs.astype(np.float32), (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR) * M['p35_wall']
    out *= (1 - cs[..., None])
    return out


def fx_p4(img, t):
    # thatch fringe: a gentle sway (bottom tips more)
    img = sway(img, [(M['p4_fringe'], 1.8, 0.31, 0.5)], t)
    # heat shimmer on the bright street + a faint light flicker
    ms = M['p4_street']
    ys, xs = np.nonzero(ms > 0.02)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    my, mx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx = 0.55 * K2 * np.sin(my * 0.045 / K2 * 3 + t * 5.3) * np.sin(mx * 0.01 / K2 + t * 1.3)
    dy = 0.35 * K2 * np.sin(mx * 0.03 / K2 + t * 4.1)
    m = ms[y0:y1, x0:x1]
    reg = cv2.remap(img, mx + dx * m, my + dy * m, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    fl = 1 + 0.014 * math.sin(t * 7.1) * math.sin(t * 2.3 + 1)
    img[y0:y1, x0:x1] = reg * (1 + (fl - 1) * m[..., None])
    # dust motes in the doorway light: tiny warm specks drifting, twinkling
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for i, u in enumerate(B['p4_mote']):
        x = 520 + u[0] * 470 + 26 * math.sin(t * (0.21 + u[1] * 0.2) + u[2] * 6) + t * (4 + 6 * u[3])
        y = 160 + u[4] * 560 + 20 * math.sin(t * (0.17 + u[5] * 0.15) + u[0] * 9) - t * (3 + 4 * u[5])
        x = 470 + (x - 470) % 560
        y = 140 + (y - 140) % 600
        tw = 0.45 + 0.55 * (0.5 + 0.5 * math.sin(t * (1.1 + u[1] * 1.7) + u[3] * 7))
        cv2.circle(lay, (int(x * K2 * 4), int(y * K2 * 4)), int((0.8 + 1.1 * u[2]) * K2 * 4), int(255 * tw), -1, cv2.LINE_AA, 2)
    lay = (cv2.GaussianBlur(lay, (0, 0), 0.8).astype(np.float32) * M['p4_shaft']).astype(np.uint8)
    blend_layer(img, lay, (255, 240, 205), 0.7)
    return img


FX = {'p1': fx_p1, 'p2': fx_p2, 'p4': fx_p4}

# ---------------------------------------------------------------- the page
_PAGE = {}


def page_bg():
    if 'bg' not in _PAGE:
        r = np.random.default_rng(3)
        n = r.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
        fib = cv2.GaussianBlur(n, (0, 0), sigmaX=6, sigmaY=1.2) * 3.0 + cv2.GaussianBlur(n, (0, 0), 1.0) * 2.2
        fib = cv2.resize(fib, (W, H))
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        # a faint halftone dot screen (45 deg, 7 px) like the panels' own
        u, v = (xx + yy) / 7.0, (xx - yy) / 7.0
        dots = (np.cos(u * math.pi * 2) * np.cos(v * math.pi * 2)) * 1.6
        vig = 1 - 0.28 * (((xx - W / 2) / (W * 0.65)) ** 2 + ((yy - H / 2) / (H * 0.7)) ** 2)
        bg = (PAGE[None, None, :] + (fib + dots)[..., None]) * vig[..., None]
        _PAGE['bg'] = bg.astype(np.float32)
        _PAGE['grain'] = [cv2.resize(np.random.default_rng(100 + i).normal(0, 1, (H // 2, W // 2)).astype(np.float32), (W, H),
                                     interpolation=cv2.INTER_LINEAR) for i in range(9)]
    return _PAGE['bg'].copy()


def put_panel(fr, src2x, crop, rect, clip=None):
    """warp the crop (src px) of a 2x panel into rect (screen x0, y0, w, h), cream border, page shadow"""
    cx0, cy0, cw, ch = crop
    x0, y0, w, h = rect
    if x0 > W or x0 + w < 0:
        return
    b = BORDER * w / PW
    X0, Y0, X1, Y1 = max(0, int(math.floor(x0 - b - 14))), max(0, int(math.floor(y0 - b - 14))), \
        min(W, int(math.ceil(x0 + w + b + 18))), min(H, int(math.ceil(y0 + h + b + 18)))
    if X1 <= X0:
        return
    sub = fr[Y0:Y1, X0:X1]
    yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float32) + 0.5

    def rmask(a0, b0, a1, b1, feather=0.8):
        return (np.clip((xx - a0) / feather + 0.5, 0, 1) * np.clip((a1 - xx) / feather + 0.5, 0, 1) *
                np.clip((yy - b0) / feather + 0.5, 0, 1) * np.clip((b1 - yy) / feather + 0.5, 0, 1))
    cm = np.ones_like(xx) if clip is None else clip(xx, yy)
    # shadow on the page
    shm = cv2.GaussianBlur(rmask(x0 - b + 7, y0 - b + 9, x0 + w + b + 7, y0 + h + b + 9), (0, 0), 6) * cm
    sub *= (1 - 0.55 * shm)[..., None]
    bm = rmask(x0 - b, y0 - b, x0 + w + b, y0 + h + b) * cm
    sub[:] = sub * (1 - bm[..., None]) + CREAM * bm[..., None]
    s = w / cw / K2
    Mx = np.float32([[s, 0, x0 - cx0 * K2 * s - X0], [0, s, y0 - cy0 * K2 * s - Y0]])
    im = cv2.warpAffine(src2x, Mx, (X1 - X0, Y1 - Y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    pm = rmask(x0, y0, x0 + w, y0 + h) * cm
    sub[:] = sub * (1 - pm[..., None]) + im * pm[..., None]


# ---------------------------------------------------------------- captions
def fnt(name, size):
    return ImageFont.truetype(os.path.join(FONTDIR, name), size)


CAP = {}


def build_caps():
    f = fnt('SpecialElite.ttf', 53)
    fl = fnt('Inter-800-full.ttf', 26)
    words = [w for w, _, _ in TAKE]
    boxes = [(words[:14], TAKE[:14], (66, 66), 820, 'tl'), (words[14:], TAKE[14:], (1854, 1018), 1000, 'br')]
    out = []
    for bi, (ws, tk, anchor, maxw, corner) in enumerate(boxes):
        pad_x, pad_y, lh = 30, 22, 67
        sp = f.getlength(' ')
        lines, cur, cw = [], [], 0
        for wd in ws:
            ww = f.getlength(wd)
            if cur and cw + sp + ww > maxw:
                lines.append(cur)
                cur, cw = [], 0
            cur.append(wd)
            cw += (sp if len(cur) > 1 else 0) + ww
        lines.append(cur)
        lw = [sum(f.getlength(w) for w in l) + sp * (len(l) - 1) for l in lines]
        bw, bh = int(max(lw) + 2 * pad_x), int(len(lines) * lh + 2 * pad_y - 6)
        x0, y0 = anchor if corner == 'tl' else (anchor[0] - bw, anchor[1] - bh)
        # the box: cream, ink rule, a hard comic drop shadow
        im = Image.new('RGBA', (bw + 12, bh + 12), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((9, 9, bw + 8, bh + 8), fill=(10, 10, 10, 150))
        d.rectangle((0, 0, bw, bh), fill=(244, 239, 228, 255), outline=INK + (255,), width=3)
        items = []
        k = 0
        for li, l in enumerate(lines):
            x = pad_x
            for wd in l:
                ww = f.getlength(wd)
                wi = Image.new('RGBA', (int(ww + 8), lh + 10), (0, 0, 0, 0))
                ImageDraw.Draw(wi).text((2, 4), wd, font=f, fill=INK + (255,))
                items.append((tk[k][1], np.asarray(wi).astype(np.float32), int(x0 + x - 2), int(y0 + pad_y + li * lh - 4)))
                x += ww + sp
                k += 1
        lab = None
        if bi == 0:
            txt = 'SGT. CHARLES RILEY, LETTER HOME, 1900'
            tw = int(fl.getlength(txt))
            li_ = Image.new('RGBA', (tw + 24, 40), INK + (255,))
            ImageDraw.Draw(li_).text((12, 5), txt, font=fl, fill=(244, 239, 228, 255))
            lab = (np.asarray(li_).astype(np.float32), x0 + 14, y0 - 34)
        out.append(dict(t=tk[0][1] - 0.08, box=np.asarray(im).astype(np.float32), at=(x0, y0), items=items, lab=lab))
    CAP['boxes'] = out


def paste(fr, rgba, x, y, op=1.0, scale=1.0):
    if scale != 1.0:
        h, w = rgba.shape[:2]
        rgba = cv2.resize(rgba, (max(1, int(w * scale)), max(1, int(h * scale))), interpolation=cv2.INTER_LINEAR)
    h, w = rgba.shape[:2]
    X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0:
        return
    s = rgba[Y0 - y:Y1 - y, X0 - x:X1 - x]
    a = s[..., 3:4] / 255 * op
    fr[Y0:Y1, X0:X1] = fr[Y0:Y1, X0:X1] * (1 - a) + s[..., :3] * a


def draw_caps(fr, t):
    gone = 1 - ease((t - CAPS_OUT[0]) / CAPS_OUT[1])
    if gone <= 0:
        return
    for b in CAP['boxes']:
        if t < b['t']:
            continue
        u = ease((t - b['t']) / 0.16)
        sc = 0.94 + 0.06 * u
        bh, bw = b['box'].shape[:2]
        x0, y0 = b['at']
        # pop from the box's own corner
        if b is CAP['boxes'][0]:
            px, py = x0, y0
        else:
            px, py = x0 + bw - 12, y0 + bh - 12
        bx, by = int(px + (x0 - px) * sc), int(py + (y0 - py) * sc)
        paste(fr, b['box'], bx, by, u * gone, sc)
        if b['lab'] is not None:
            la, lx, ly = b['lab']
            paste(fr, la, lx, ly, ease((t - b['t'] - 0.05) / 0.2) * gone)
        for (tw, im, x, y) in b['items']:
            if t >= tw - 0.02:
                paste(fr, im, x, y, ease((t - tw + 0.02) / 0.07) * gone)


# ---------------------------------------------------------------- frame
ORDER = ['p2', 'p1', 'p4', 'p3']


def frame(t, fi=0):
    fr = page_bg()
    cx = cam(t)
    full = ease5((t - FULL[0]) / FULL[1])
    kd = ease((t - DISS[0]) / DISS[1])
    for i, name in enumerate(ORDER):
        off = i - cx
        if abs(off) >= 1.0:
            continue
        x0 = PX + off * (PW + GUT)
        rect = (x0, PY, PW, PH)
        if name == 'p3' and full > 0:
            z = 1 + (ZF - 1) * full
            rect = (W / 2 + (x0 + PW / 2 - W / 2) - PW * z / 2, H / 2 - PH * z / 2, PW * z, PH * z)
        if name == 'p3':
            src = fx_p35(t, kd)
        else:
            src = FX[name](IMG[name].copy(), t)
        clip = None
        if name == 'p2' and t < WIPE[1] + 0.05:
            e = ease5((t - WIPE[0]) / WIPE[1]) * (W + H * 0.35 + 80) - 40
            clip = lambda xx, yy, e=e: np.clip((e - (xx + yy * 0.35)) / 6, 0, 1)
        put_panel(fr, src, kb_crop(name, t), rect, clip)
    draw_caps(fr, t)
    g = _PAGE['grain'][(fi // 2 * 7 + 3) % 9 if fi % 2 == 0 else (fi // 2 * 7 + 3) % 9]
    fr += g[..., None] * 3.2
    return np.clip(fr, 0, 255).astype(np.uint8)


# ---------------------------------------------------------------- audio
SR = 48000


def dec(path, ss=None, to=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None:
        cmd += ['-ss', f'{ss:.4f}']
    if to is not None:
        cmd += ['-t', f'{to:.4f}']
    cmd += ['-i', path, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def lp(x, fc):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(4, fc, 'low', fs=SR, output='sos'), x, axis=0)


def bp(x, f0, f1):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, [f0, f1], 'band', fs=SR, output='sos'), x, axis=0)


def trickle(n, seed, density=110, f0=700, f1=2300):
    """distant trickle: many tiny damped rising chirps ('bubbles'), low-passed, with air and short outdoor reflections"""
    r = np.random.default_rng(seed)
    out = np.zeros((n, 2), np.float32)
    nb = int(n / SR * density)
    for _ in range(nb):
        i = r.integers(0, n - 2400)
        f = f0 * (f1 / f0) ** r.random()
        dur = r.uniform(0.006, 0.022)
        m = int(dur * SR)
        tt = np.arange(m) / SR
        ph = 2 * np.pi * (f * tt + f * 0.9 * tt * tt / dur)        # rising
        env = np.exp(-tt / (dur * 0.33)) * (1 - np.exp(-tt * 3000))
        b = np.sin(ph) * env * r.uniform(0.2, 1.0) ** 2
        pan = r.uniform(0.35, 0.65)
        out[i:i + m, 0] += b * (1 - pan)
        out[i:i + m, 1] += b * pan
    air = bp(r.normal(0, 1, (n, 2)), 300, 1800).astype(np.float32) * 0.035
    out = lp(out + air, 3400).astype(np.float32)
    for d, g in ((0.037, 0.22), (0.061, 0.14), (0.093, 0.07)):
        k = int(d * SR)
        out[k:] += out[:-k][:, ::-1] * g
    sw = 1 + 0.18 * np.sin(2 * np.pi * np.arange(n) / SR / 6.7)[:, None] + 0.1 * np.sin(2 * np.pi * np.arange(n) / SR / 2.9 + 1)[:, None]
    return out * sw


def db(x):
    return 10 ** (x / 20)


def env(n, pts):
    """piecewise linear gain envelope [(t, dB)]"""
    ts = np.arange(n) / SR
    return np.interp(ts, [p[0] for p in pts], [db(p[1]) if p[1] > -90 else 0.0 for p in pts]).astype(np.float32)[:, None]


def loud(x):
    p = os.path.join(BUILD, '_ll.wav')
    wav_write(p, x)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True,
                       text=True).stderr
    li = [l for l in r.splitlines() if l.strip().startswith('I:')]
    return float(li[-1].split()[1]) if li else None


def wav_write(p, x):
    from scipy.io import wavfile
    wavfile.write(p, SR, np.clip(x, -1, 1).astype(np.float32))


def build_audio():
    n = int(round(DUR * SR))
    nar = dec(os.path.join(AUDIO, 'ch08_the_war_nobody_named.wav'), NAR0, NAR1 - NAR0)
    take = dec(os.path.join(AUDIO, 'v06_riley.wav'))
    voice = np.zeros((n, 2), np.float32)
    voice[:len(nar)] += nar[:n]
    k = int(round(TAKE_T * SR))
    m = min(len(take), n - k)
    voice[k:k + m] += take[:m]
    # ambience
    tr = trickle(n, 7)
    tr /= np.sqrt(np.mean(tr ** 2)) + 1e-9
    vil = dec(os.path.join(SFX, 'bal_dawn_village_loop.wav'), 3.0, DUR + 0.1)[:n]
    vil = lp(vil, 6000).astype(np.float32)
    vil /= np.sqrt(np.mean(vil ** 2)) + 1e-9
    s1, s2, s3 = SLIDES
    # the trickle: P2 (closest of the three, still distant), gone under P1 / P4, back softer under P3, stops with the stream
    e_tr = env(n, [(0, -90), (0.3, -43), (s1[0], -43), (s1[0] + 0.6, -90), (s3[0] + 0.2, -90), (s3[0] + 0.9, -47),
                   (DISS[0] + 0.2, -47), (DISS[0] + 1.0, -90), (DUR, -90)])
    e_vil = env(n, [(0, -90), (s1[0], -90), (s1[0] + 0.5, -41), (s3[0], -42), (s3[0] + 0.7, -50), (DUR, -48)])
    amb = tr * e_tr + vil * e_vil
    # P5's drips: the drip spot, soft, on each drop's impact
    drip = dec(os.path.join(SFX, 'faucet_drip_spot.wav'))
    drip = lp(drip, 4200).astype(np.float32)
    pk = np.max(np.abs(drip)) + 1e-9
    for tb, u in B['p5_drop'].items:
        ti = tb + 0.28 + math.sqrt(2 * (598 + u[0] * 6 - 215) / 1500)
        if DISS[0] + 0.25 < ti < DUR - 0.05:
            kk = int(ti * SR)
            g = db(-30 - 4 * u[2]) / pk * ease((ti - DISS[0]) / DISS[1])
            mm = min(len(drip), n - kk)
            amb[kk:kk + mm] += drip[:mm] * g
    fade = np.clip(np.arange(n) / (0.15 * SR), 0, 1)[:, None] * np.clip((n - np.arange(n)) / (0.12 * SR), 0, 1)[:, None]
    amb *= fade
    mix = voice + amb
    return mix.astype(np.float32), amb.astype(np.float32), voice


# ---------------------------------------------------------------- render
def stills_list():
    return [(1.6, 'P2 can, splash'), (5.2, 'P2 pushed'), (6.52, 'slide P2>P1'), (8.6, 'P1 street, birds'),
            (11.0, 'slide P1>P4'), (12.2, 'P4 witnesses'), (13.0, 'slide P4>P3'), (14.4, 'P3 full, box 1 typing'),
            (17.2, 'box 1 done'), (18.9, 'box 2 typing, dissolve'), (19.7, 'P5 drops'), (DUR - 0.12, 'end')]


def contact(paths, labels, out):
    th = []
    for p, l in zip(paths, labels):
        im = Image.open(p).convert('RGB').resize((480, 270), Image.LANCZOS)
        c = Image.new('RGB', (480, 300), (20, 20, 20))
        c.paste(im, (0, 0))
        ImageDraw.Draw(c).text((8, 276), l, font=fnt('Inter-600-full.ttf', 16), fill=(230, 230, 230))
        th.append(c)
    cols = 4
    rows = math.ceil(len(th) / cols)
    sheet = Image.new('RGB', (cols * 480 + (cols + 1) * 8, rows * 300 + (rows + 1) * 8), (40, 40, 40))
    for i, c in enumerate(th):
        sheet.paste(c, (8 + (i % cols) * 488, 8 + (i // cols) * 308))
    sheet.save(out, quality=90)


def init():
    setup()
    births()
    build_caps()
    page_bg()


def main():
    init()
    if '--masks' in sys.argv:
        for k in ('p1_sky', 'p2_stream', 'p3_stream', 'p3_puddle', 'p5_puddle', 'p3_shadow', 'p35_wall', 'p4_street', 'p4_fringe'):
            cv2.imwrite(os.path.join(BUILD, f'mask_{k}.jpg'), (M[k][::2, ::2] * 255).astype(np.uint8))
        for k in ('p1_sway', 'p35_sway'):
            s = sum(r[0] for r in M[k])
            cv2.imwrite(os.path.join(BUILD, f'mask_{k}.jpg'), (np.clip(s, 0, 1)[::2, ::2] * 255).astype(np.uint8))
        return
    st = stills_list()
    if '--stills' in sys.argv or '--at' in sys.argv:
        ts = st if '--at' not in sys.argv else [(float(x), x) for x in sys.argv[sys.argv.index('--at') + 1:]]
        ps = []
        for t, l in ts:
            p = os.path.join(BUILD, f'still_{t:05.2f}.png')
            Image.fromarray(frame(t, int(t * FPS))).save(p)
            ps.append(p)
            print(p, flush=True)
        if '--stills' in sys.argv:
            contact(ps, [f'{t:.2f}s  {l}' for t, l in ts], os.path.join(BUILD, 'stills_contact.jpg'))
        return
    os.makedirs(OUT, exist_ok=True)
    t0 = time.time()
    nf = int(round(DUR * FPS))
    silent = os.path.join(BUILD, 'comic_watercure_silent.mp4')
    pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent],
                          stdin=subprocess.PIPE)
    for i in range(nf):
        pr.stdin.write(frame(i / FPS, i).tobytes())
        if i % 48 == 0:
            print(f'  frame {i}/{nf}  {time.time() - t0:.0f} s', flush=True)
    pr.stdin.close()
    pr.wait()
    mix, amb, voice = build_audio()
    mp = os.path.join(BUILD, 'comic_watercure_mix.wav')
    wav_write(mp, mix)
    wav_write(os.path.join(OUT, 'comic_watercure_amb.wav'), amb)
    out = os.path.join(OUT, 'comic_watercure.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', mp, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-ar', '48000', '-shortest', out], check=True)
    ps, ls = [], []
    for t, l in st:
        p = os.path.join(OUT, f'comic_watercure_{t:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', out, '-frames:v', '1', p], check=True)
        ps.append(p)
        ls.append(f'{t:.2f}s  {l}')
    contact(ps, ls, os.path.join(OUT, 'comic_watercure_contact.jpg'))
    la, lv = loud(amb), loud(voice)
    msg = (f'comic_watercure\t{DUR:.2f} s\tcut {CUT0:.3f}-{CUT0 + DUR:.3f}\tvoice {lv} LUFS, amb {la} LUFS\t'
           f'render {time.time() - t0:.0f} s -> {out}')
    print(msg, flush=True)
    open(os.path.join(EP3, 'build', 'v2', 'desk_log.txt'), 'a', encoding='utf-8').write(msg + '\n')


if __name__ == '__main__':
    main()
