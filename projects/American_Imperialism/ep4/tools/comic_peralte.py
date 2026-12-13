"""Ep 4 #78 comic_peralte (owner B, Dec 4, 2026): Péralte's death told as a tasteful 2D comic, Ep 3 rule: shadows and
aftermath only, NEVER the body, no weapon fired on screen, no blood. Four panels in flat channel colours, anonymous
figures in silhouette, ambient motion in every panel (mist, fire and smoke, dust, birds, a breeze). Drawn in code (PIL +
numpy), no Flow, no likeness. FOR ELLIS'S REVIEW.

  P1  "In the fall of 1919, two Marines in disguise slipped into Péralte's camp at night"
      night in the hills, a campfire far off between the trees, two silhouettes slipping between trunks, mist moving
  P2  "and shot him."
      the same fire, now out: embers, a thread of smoke going up, the clearing empty; stars (aftermath, nothing shown)
  P3  "The Marines tied his body to a door, photographed it,"
      daylight, a town wall: a plain wooden door leaning on it, EMPTY; the long shadow of a camera on a tripod falls
      across it; a crowd's shadows gather at the frame's edge; dust and birds
  P4  "and spread the picture across Haiti ... Haitians saw a hero ... a symbol of the fight against the occupation."
      dawn over the hills: villagers in silhouette pass a printed sheet hand to hand (we see only its blank back), then
      stand looking out as the sun comes up

Captions (typed boxes): P1 NIGHT, OCT. 31, 1919 (FACTS item 22) · P3 THE NEXT DAY (no town named: VERIFY Cap-Haïtien
before adding it). Narration under it (silent until ch11 is recorded); no ambience bed yet (the edit can lay one).

  python -X utf8 comic_peralte.py [--stills]
"""
import os, sys, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from ex_style4 import Words4, slot4, out_dir, contact_sheet, BUILD, read_time, is_estimated
import desk_kit4 as K

W, H, FPS = 1920, 1080, 24
NAME = 'comic_peralte'
FONTS = 'C:/15minhistorystyle/projects/Hawaii_Samples/fonts'
BORDER = 54                                   # the cream panel border on the dark page (as Ep 3's comics)
PW, PH = W - 2 * BORDER, H - 2 * BORDER
RNG = np.random.default_rng(19)


def rgba(size=(PW, PH)):
    return Image.new('RGBA', size, (0, 0, 0, 0))


def arr(im):
    return np.asarray(im).astype(np.float32) / 255


def over(base, layer, dx=0, dy=0, op=1.0):
    """composite a float RGBA layer (h, w, 4) onto float RGB base with a pixel offset"""
    h, w = base.shape[:2]
    if dx or dy:
        M = np.float32([[1, 0, dx], [0, 1, dy]])
        layer = cv2.warpAffine(layer, M, (w, h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    a = layer[..., 3:4] * op
    base[:] = base * (1 - a) + layer[..., :3] * a


def hexc(h, a=255):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (a,)


def hills(d, y0, amp, col, seed, w=PW, h=PH, n=7):
    r = np.random.default_rng(seed)
    xs = np.linspace(-50, w + 50, n * 6)
    base = y0 + amp * np.sin(xs / w * math.pi * r.uniform(1.2, 2.2) + r.uniform(0, 6)) * 0.6
    base += amp * 0.4 * np.sin(xs / w * math.pi * 5 + r.uniform(0, 6))
    pts = [(x, y) for x, y in zip(xs, base)] + [(w + 50, h), (-50, h)]
    d.polygon(pts, fill=col)


def tree(d, x, ybase, hgt, col, seed, kind='palm'):
    r = np.random.default_rng(seed)
    if kind == 'palm':
        top = (x + r.uniform(-30, 30), ybase - hgt)
        d.line([(x, ybase), ((x + top[0]) / 2 + r.uniform(-12, 12), ybase - hgt / 2), top], fill=col, width=int(hgt * 0.035) + 3)
        for k in range(7):
            a = -math.pi / 2 + (k - 3) * 0.5 + r.uniform(-0.1, 0.1)
            L = hgt * r.uniform(0.28, 0.38)
            p1 = (top[0] + L * 0.6 * math.cos(a), top[1] + L * 0.6 * math.sin(a) - 10)
            p2 = (top[0] + L * math.cos(a), top[1] + L * math.sin(a) + L * 0.35)
            d.polygon([top, p1, p2, (p1[0] + 8, p1[1] + 14)], fill=col)
    else:                                       # broadleaf: a trunk and a lumpy crown
        d.rectangle([x - hgt * 0.03, ybase - hgt * 0.55, x + hgt * 0.03, ybase], fill=col)
        for k in range(6):
            cx, cy = x + r.uniform(-0.22, 0.22) * hgt, ybase - hgt * r.uniform(0.55, 0.9)
            rr = hgt * r.uniform(0.14, 0.22)
            d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col)


def person(d, x, yfoot, h, col, pose='stand', lean=0.0, arm=None, hat=False):
    """an anonymous figure in silhouette (no face: a flat shape), about 7.5 heads tall"""
    hd = h / 7.5
    sx = lean * h * 0.12
    top = yfoot - h
    if pose == 'crouch':                        # bent low, moving: a hunched back, one knee forward
        d.ellipse([x + sx - hd * 0.45, top + hd * 1.6, x + sx + hd * 0.55, top + hd * 2.65], fill=col)
        d.polygon([(x + sx - hd * 0.7, top + hd * 2.5), (x + sx + hd * 0.9, top + hd * 2.4), (x + hd * 1.1, yfoot - h * 0.42),
                   (x - hd * 1.0, yfoot - h * 0.40)], fill=col)
        d.polygon([(x - hd * 1.0, yfoot - h * 0.42), (x + hd * 1.1, yfoot - h * 0.44), (x + hd * 1.7, yfoot - h * 0.18),
                   (x + hd * 1.5, yfoot), (x + hd * 1.15, yfoot), (x + hd * 1.0, yfoot - h * 0.2), (x + hd * 0.1, yfoot - h * 0.22),
                   (x - hd * 0.5, yfoot), (x - hd * 0.95, yfoot), (x - hd * 0.75, yfoot - h * 0.25)], fill=col)
        return
    cx = x + sx
    d.ellipse([cx - hd * 0.42, top, cx + hd * 0.42, top + hd * 1.05], fill=col)                    # head
    if hat:
        d.ellipse([cx - hd * 0.9, top + hd * 0.15, cx + hd * 0.9, top + hd * 0.45], fill=col)      # straw-hat brim
        d.rectangle([cx - hd * 0.42, top - hd * 0.15, cx + hd * 0.42, top + hd * 0.3], fill=col)
    d.rectangle([cx - hd * 0.18, top + hd * 0.9, cx + hd * 0.18, top + hd * 1.3], fill=col)       # neck
    sh, wa, hip = top + hd * 1.25, yfoot - h * 0.52, yfoot - h * 0.47
    d.polygon([(cx - hd * 0.95, sh + hd * 0.1), (cx - hd * 0.6, sh), (cx + hd * 0.6, sh), (cx + hd * 0.95, sh + hd * 0.1),
               (x + hd * 0.62, wa), (x + hd * 0.66, hip), (x - hd * 0.66, hip), (x - hd * 0.62, wa)], fill=col)    # torso
    for sgn in (-1, 1):                                                                             # legs
        d.polygon([(x + sgn * hd * 0.04, hip - 2), (x + sgn * hd * 0.66, hip - 2), (x + sgn * hd * 0.42, yfoot),
                   (x + sgn * hd * 0.12, yfoot)], fill=col)
        if not (arm and sgn > 0):                                                                  # arms at the sides
            d.polygon([(cx + sgn * hd * 0.95, sh + hd * 0.1), (cx + sgn * hd * 0.62, sh + hd * 0.3),
                       (x + sgn * hd * 0.72, yfoot - h * 0.42), (x + sgn * hd * 0.98, yfoot - h * 0.43)], fill=col)
    if arm:                                     # an arm raised to (ax, ay)
        d.line([(cx + hd * 0.8, sh + hd * 0.2), arm], fill=col, width=int(hd * 0.38))


def stars(n, seed):
    r = np.random.default_rng(seed)
    return r.uniform(0, PW, n), r.uniform(0, PH * 0.45, n), r.uniform(0, 6.28, n), r.uniform(1.0, 2.6, n)


def noise_field(seed, scale=160, size=(PH, PW)):
    r = np.random.default_rng(seed)
    n = cv2.resize(r.random((size[0] // scale + 3, size[1] // scale + 3)).astype(np.float32), (size[1] + 3 * scale, size[0] + 3 * scale),
                   interpolation=cv2.INTER_CUBIC)
    return cv2.GaussianBlur(n, (0, 0), scale * 0.4)


# ================================================================ panel art (static layers, built once)
def build_p1():
    sky = rgba(); d = ImageDraw.Draw(sky)
    for i in range(PH):                         # night gradient, deep teal to near black
        u = i / PH
        c = (int(10 + 10 * u), int(34 - 10 * u), int(40 - 14 * u), 255)
        d.line([(0, i), (PW, i)], fill=c)
    far = rgba(); d = ImageDraw.Draw(far)
    hills(d, PH * 0.48, 70, hexc('#17423f'), 1)
    hills(d, PH * 0.58, 60, hexc('#10302e'), 2)
    mid = rgba(); d = ImageDraw.Draw(mid)
    for i, x in enumerate(np.linspace(80, PW - 80, 9)):
        tree(d, x + RNG.uniform(-60, 60), PH * 0.8, RNG.uniform(380, 520), hexc('#0b2321'), 10 + i, 'broad' if i % 3 else 'palm')
    d.rectangle([0, PH * 0.78, PW, PH], fill=hexc('#0a1e1c'))
    fg = rgba(); d = ImageDraw.Draw(fg)
    for i, x in enumerate((60, 420, 1300, 1700)):
        tree(d, x, PH + 40, RNG.uniform(900, 1100), hexc('#040c0b'), 30 + i, 'broad')
    return dict(sky=arr(sky), far=arr(far), mid=arr(mid), fg=arr(fg))


def build_p3():
    bg = rgba(); d = ImageDraw.Draw(bg)
    d.rectangle([0, 0, PW, PH * 0.16], fill=hexc('#f3e6c8'))            # a strip of hot sky
    d.rectangle([0, PH * 0.16, PW, PH * 0.78], fill=hexc('#e9cf9c'))     # the town wall, lime-washed
    for i in range(14):                                                  # the wall's courses, faint
        y = PH * 0.16 + i * PH * 0.045
        d.line([(0, y), (PW, y)], fill=hexc('#dcbf88'), width=2)
    d.rectangle([0, PH * 0.78, PW, PH], fill=hexc('#d8b47a'))            # the packed earth of the square
    d.rectangle([0, PH * 0.775, PW, PH * 0.79], fill=hexc('#c49a5e'))
    door = rgba(); d = ImageDraw.Draw(door)                              # the door, leaning, empty
    dx0, dy0 = PW * 0.40, PH * 0.20
    pts = [(dx0 + 40, dy0), (dx0 + 360, dy0 + 10), (dx0 + 330, PH * 0.80), (dx0 - 10, PH * 0.79)]
    d.polygon(pts, fill=hexc('#9a5a3c'))
    for k in range(1, 5):                                                # planks
        x0 = pts[0][0] + (pts[1][0] - pts[0][0]) * k / 5
        x1 = pts[3][0] + (pts[2][0] - pts[3][0]) * k / 5
        d.line([(x0, dy0 + 2 * k), (x1, PH * 0.795)], fill=hexc('#7d4630'), width=4)
    for yy in (0.32, 0.62):                                              # two battens
        y = PH * yy
        d.polygon([(dx0 + 20, y), (dx0 + 345, y + 8), (dx0 + 343, y + 40), (dx0 + 16, y + 32)], fill=hexc('#874d34'))
    d.polygon([(pts[1][0], pts[1][1]), (pts[1][0] + 26, pts[1][1] + 30), (pts[2][0] + 22, pts[2][1]), (pts[2][0], pts[2][1])],
              fill=hexc('#6b3a26'))                                      # its edge
    shad = rgba(); d = ImageDraw.Draw(shad)                              # the shadows that fall on wall and door
    sc = (14, 44, 46, 150)
    d.polygon([(pts[1][0] + 26, pts[1][1] + 30), (pts[1][0] + 140, pts[1][1] + 60), (pts[2][0] + 160, PH * 0.80),
               (pts[2][0] + 22, pts[2][1])], fill=sc)                    # the door's own shadow on the wall
    # the camera on its tripod: only its shadow, long, from the lower right, across the door
    cx, cy = PW * 0.66, PH * 0.98
    for lx in (-120, 0, 110):
        d.line([(cx + lx, cy), (cx - 230, PH * 0.47)], fill=sc, width=14)
    d.polygon([(cx - 330, PH * 0.38), (cx - 150, PH * 0.40), (cx - 160, PH * 0.52), (cx - 335, PH * 0.50)], fill=sc)
    d.polygon([(cx - 330, PH * 0.42), (cx - 420, PH * 0.39), (cx - 425, PH * 0.48), (cx - 335, PH * 0.47)], fill=sc)   # lens
    d.polygon([(cx - 160, PH * 0.40), (cx - 40, PH * 0.30), (cx - 30, PH * 0.42), (cx - 150, PH * 0.50)], fill=sc)      # cloth
    crowd = rgba(); d = ImageDraw.Draw(crowd)                            # people's shadows gathering at the left edge
    for i in range(7):
        x = -40 + i * PW * 0.045 + RNG.uniform(-20, 20)
        h = RNG.uniform(560, 720)
        person(d, x, PH * 0.80 + RNG.uniform(-10, 10), h, (14, 44, 46, 255), lean=RNG.uniform(-0.2, 0.3), hat=i % 2 == 0)
    return dict(bg=arr(bg), door=arr(door), shad=arr(shad), crowd=arr(crowd))


def build_p4():
    sky = rgba(); d = ImageDraw.Draw(sky)
    for i in range(PH):                         # dawn: coral low, cream high
        u = i / PH
        c = (int(250 - 20 * (1 - u)), int(150 + 80 * (1 - u)), int(120 + 90 * (1 - u)), 255)
        d.line([(0, i), (PW, i)], fill=c)
    far = rgba(); d = ImageDraw.Draw(far)
    hills(d, PH * 0.52, 90, hexc('#3fa797'), 4)
    hills(d, PH * 0.62, 80, hexc('#1f7a6c'), 5)
    near = rgba(); d = ImageDraw.Draw(near)
    hills(d, PH * 0.80, 40, hexc('#0d3a33'), 6)
    for i, x in enumerate((130, 1650, 1780)):
        tree(d, x, PH * 0.84, RNG.uniform(420, 560), hexc('#0d3a33'), 50 + i, 'palm')
    for i in range(3):                          # three houses on the ridge
        x = 260 + i * 170
        d.polygon([(x, PH * 0.79), (x + 120, PH * 0.79), (x + 120, PH * 0.72), (x + 60, PH * 0.66), (x, PH * 0.72)],
                  fill=hexc('#0d3a33'))
    return dict(sky=arr(sky), far=arr(far), near=arr(near))


# ================================================================ per-frame drawing
def p1(t, L, T):
    """night camp; the two figures slip from the left trees toward the fire. T = (t_in, t_out) of this panel"""
    img = np.zeros((PH, PW, 3), np.float32)
    over(img, L['sky'])
    sx, sy, sp, sz = L['stars']
    for x, y, p, z in zip(sx, sy, sp, sz):
        b = 0.5 + 0.5 * math.sin(t * 2 + p)
        cv2.circle(img, (int(x), int(y)), int(z), (0.8 * b, 0.85 * b, 0.8 * b), -1)
    over(img, L['far'], dx=-t * 3)
    # the far fire between the trees: a flickering glow
    fx, fy = PW * 0.70, PH * 0.79
    gl = np.zeros((PH, PW), np.float32)
    k = 1 + 0.12 * math.sin(t * 13) + 0.08 * math.sin(t * 29)
    cv2.circle(gl, (int(fx), int(fy)), int(150 * k), 1.0, -1)
    gl = cv2.GaussianBlur(gl, (0, 0), 60) * 0.55
    img[:] = img * (1 - gl[..., None]) + np.array([1.0, 0.55, 0.25]) * gl[..., None]
    over(img, L['mid'], dx=-t * 6)
    fl = rgba(); d = ImageDraw.Draw(fl)
    for j in range(3):
        hh = 46 * k * (1 - j * 0.25)
        d.polygon([(fx - 24 + j * 8, fy), (fx + j * 6 + 6 * math.sin(t * 17 + j), fy - hh), (fx + 24 - j * 8, fy)],
                  fill=(255, 159, 28, 255) if j < 2 else (255, 224, 140, 255))
    # the two figures, crouched, moving right between the trunks
    u = np.clip((t - T[0]) / max(1.0, T[1] - T[0]), 0, 1)
    for n, off in ((0, 0), (1, -150)):
        x = PW * 0.12 + PW * 0.32 * u + off
        bob = 6 * abs(math.sin(t * 5 + n))
        person(d, x, PH * 0.82 - bob, 230, (2, 8, 8, 255), pose='crouch')
    fla = arr(fl)
    over(img, fla, dx=-t * 6)
    # mist drifting
    m = L['mist']
    off = int(t * 40) % 300
    mist = m[off // 2: off // 2 + PH, off: off + PW]
    a = np.clip((mist - 0.45) * 2.4, 0, 1) * 0.35
    a *= np.clip((np.arange(PH)[:, None] - PH * 0.45) / (PH * 0.3), 0, 1)
    img[:] = img * (1 - a[..., None]) + np.array([0.55, 0.7, 0.68]) * a[..., None]
    over(img, L['fg'], dx=-t * 12)
    return img


def p2(t, L, T):
    """the fire out: embers, smoke, the clearing empty"""
    img = np.zeros((PH, PW, 3), np.float32)
    over(img, L['sky'])
    sx, sy, sp, sz = L['stars']
    for x, y, p, z in zip(sx, sy, sp, sz):
        b = 0.5 + 0.5 * math.sin(t * 2 + p)
        cv2.circle(img, (int(x), int(y)), int(z), (0.8 * b, 0.85 * b, 0.8 * b), -1)
    over(img, L['far'], dx=-t * 2)
    over(img, L['mid'], dx=-t * 4 - 180)
    fx, fy = PW * 0.66, PH * 0.80
    u = np.clip((t - T[0]) / 1.2, 0, 1)            # the flames die in the first second
    gl = np.zeros((PH, PW), np.float32)            # what is left of the glow
    cv2.circle(gl, (int(fx), int(fy)), 90, 1.0, -1)
    gl = cv2.GaussianBlur(gl, (0, 0), 50) * (0.5 * (1 - u) + 0.18 + 0.04 * math.sin(t * 5))
    img[:] = img * (1 - gl[..., None]) + np.array([1.0, 0.45, 0.25]) * gl[..., None]
    fl = rgba(); d = ImageDraw.Draw(fl)
    for j in range(5):                             # embers: small coral glints
        b = 0.5 + 0.5 * math.sin(t * 7 + j * 1.7)
        d.ellipse([fx - 48 + j * 22, fy - 9, fx - 36 + j * 22, fy + 3], fill=(255, int(110 + 60 * b), 80, int(140 + 115 * b)))
    if u < 1:
        hh = 60 * (1 - u)
        d.polygon([(fx - 26, fy), (fx, fy - hh), (fx + 26, fy)], fill=(255, 159, 28, 255))
    d.line([(fx - 60, fy + 4), (fx + 60, fy + 6)], fill=(20, 16, 14, 255), width=10)     # the burnt sticks
    d.line([(fx - 50, fy + 10), (fx + 40, fy - 4)], fill=(26, 20, 16, 255), width=8)
    for s in range(14):                            # one thread of smoke going up, swaying
        tt = (t * 0.6 + s / 14) % 1.0
        y = fy - 30 - tt * 520
        x = fx + 40 * math.sin(tt * 6 + t * 0.8) * tt
        r = 14 + 60 * tt
        d.ellipse([x - r, y - r, x + r, y + r], fill=(185, 205, 200, int(110 * (1 - tt))))
    over(img, arr(fl).astype(np.float32))
    m = L['mist']
    off = int(t * 30) % 300
    a = np.clip((m[off // 2: off // 2 + PH, off: off + PW] - 0.45) * 2.4, 0, 1) * 0.4
    a *= np.clip((np.arange(PH)[:, None] - PH * 0.5) / (PH * 0.3), 0, 1)
    img[:] = img * (1 - a[..., None]) + np.array([0.55, 0.7, 0.68]) * a[..., None]
    over(img, L['fg'], dx=-t * 8 - 520)
    return img


def p3(t, L, T):
    img = np.zeros((PH, PW, 3), np.float32)
    over(img, L['bg'])
    over(img, L['door'])
    # the shadows move a hair (the photographer shifting), the crowd's shadows sway in from the edge
    u = np.clip((t - T[0]) / 3.0, 0, 1)
    over(img, L['shad'], dx=4 * math.sin(t * 0.7), dy=0)
    over(img, L['crowd'], dx=-260 * (1 - u) + 6 * math.sin(t * 0.9), op=0.55)
    # dust drifting in the sun, birds crossing high
    dust = rgba(); d = ImageDraw.Draw(dust)
    for i in range(60):
        r = np.random.default_rng(i)
        x = (r.uniform(0, PW) + t * r.uniform(15, 40)) % PW
        y = r.uniform(PH * 0.5, PH * 0.98) - 10 * math.sin(t + i)
        s_ = r.uniform(1.5, 3.5)
        d.ellipse([x - s_, y - s_, x + s_, y + s_], fill=(250, 236, 200, int(r.uniform(60, 140))))
    for i in range(4):
        x = (PW * 1.1 - (t * 120 + i * 260)) % (PW * 1.3) - 100
        y = PH * 0.07 + 18 * i + 8 * math.sin(t * 3 + i)
        w_ = 16 + 6 * math.sin(t * 9 + i)
        d.line([(x - 18, y - w_ * 0.4), (x, y), (x + 18, y - w_ * 0.4)], fill=(60, 52, 44, 220), width=4)
    over(img, arr(dust))
    return img


def p4(t, L, T):
    img = np.zeros((PH, PW, 3), np.float32)
    over(img, L['sky'])
    u = np.clip((t - T[0]) / max(1.0, T[1] - T[0]), 0, 1)
    sun = np.zeros((PH, PW), np.float32)            # the sun coming up behind the far hills
    cy = PH * 0.62 - 120 * u
    cv2.circle(sun, (int(PW * 0.62), int(cy)), 110, 1.0, -1)
    img[:] = img * (1 - sun[..., None]) + np.array([1.0, 0.93, 0.78]) * sun[..., None]
    glow = cv2.GaussianBlur(sun, (0, 0), 80) * 0.5
    img[:] = img * (1 - glow[..., None]) + np.array([1.0, 0.85, 0.6]) * glow[..., None]
    over(img, L['far'], dx=-t * 2)
    over(img, L['near'], dx=-t * 5)
    ppl = rgba(); d = ImageDraw.Draw(ppl)
    col = (8, 34, 30, 255)
    # a line of villagers; a printed sheet (its blank back to us) passes from hand to hand, then all stand facing the sun
    xs = [520, 700, 860, 1030, 1190, 1350]
    hand_pos = u * (len(xs) - 1) * 1.15
    for i, x in enumerate(xs):
        h = 300 + (i % 3) * 18
        sway = 3 * math.sin(t * 1.3 + i)
        holding = abs(hand_pos - i) < 0.6
        person(d, x + sway, PH * 0.86, h, col, arm=(x + 70, PH * 0.86 - h * 0.85) if holding else None, hat=i in (1, 4))
        if holding:
            ax, ay = x + 70, PH * 0.86 - h * 0.85
            d.polygon([(ax - 6, ay - 70), (ax + 62, ay - 76), (ax + 66, ay + 10), (ax - 2, ay + 14)], fill=(248, 240, 222, 255))
    over(img, arr(ppl))
    birds = rgba(); d = ImageDraw.Draw(birds)
    for i in range(5):
        x = (t * 90 + i * 300) % (PW + 200) - 100
        y = PH * 0.2 + 30 * math.sin(i * 1.7) + 6 * math.sin(t * 3 + i)
        w_ = 14 + 5 * math.sin(t * 8 + i)
        d.line([(x - 16, y - w_ * 0.4), (x, y), (x + 16, y - w_ * 0.4)], fill=(40, 30, 30, 200), width=4)
    over(img, arr(birds))
    return img


# ================================================================ assembly
def caption(fr, text, x, y, size=34):
    f = ImageFont.truetype(os.path.join(FONTS, 'SpecialElite.ttf'), size)
    w = int(f.getlength(text) + 36)
    im = Image.new('RGBA', (w, int(size * 1.7)), (246, 238, 220, 240))
    ImageDraw.Draw(im).text((18, size * 0.3), text, font=f, fill=(30, 26, 22, 255))
    a = arr(im)
    h_, w_ = a.shape[:2]
    reg = fr[y:y + h_, x:x + w_]
    reg[:] = reg * (1 - a[..., 3:4]) + a[..., :3] * a[..., 3:4]


def main():
    stem, a, b = slot4('ch11', 'In the fall of 1919', 'against the occupation.')
    Wd = Words4(stem, t0=a)
    t_shot = Wd.at('and shot him')
    t_tied = Wd.at('The Marines tied')
    t_spread = Wd.at('and spread the picture')
    t_hero = Wd.at('Haitians saw a hero')
    BREATH = 1.6                                   # a deliberate breath after "and shot him." (silence; the comic holds P2)
    t_shot_end = Wd.end('and shot him')
    t_tied += BREATH
    t_spread += BREATH
    t_hero += BREATH
    dur = b - a + BREATH
    P1, P3, P4 = build_p1(), build_p3(), build_p4()
    P1['stars'] = stars(120, 3)
    P1['mist'] = noise_field(7)
    panels = [(0.0, t_shot - 0.15, p1, P1, 'NIGHT, OCT. 31, 1919'), (t_shot - 0.15, t_tied - 0.1, p2, P1, None),
              (t_tied - 0.1, t_spread - 0.1, p3, P3, 'THE NEXT DAY'), (t_spread - 0.1, dur + 0.01, p4, P4, None)]
    page = np.ones((H, W, 3), np.float32) * np.array([0.06, 0.055, 0.05])
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = (1 - 0.18 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2))[..., None]

    def frame(t):
        fr = page.copy()
        cv2.rectangle(fr, (BORDER - 8, BORDER - 8), (W - BORDER + 7, H - BORDER + 7), (0.93, 0.89, 0.8), -1)
        for i, (t0, t1, fn, L, cap) in enumerate(panels):
            if not (t0 <= t < t1 + 0.35) or (i < len(panels) - 1 and t >= t1 + 0.35):
                continue
            img = fn(t, L, (t0, t1))
            k = 1 + 0.035 * np.clip((t - t0) / max(1, t1 - t0), 0, 1)       # slow push in each panel
            M = cv2.getRotationMatrix2D((PW / 2, PH / 2), 0, k)
            img = cv2.warpAffine(img, M, (PW, PH), borderMode=cv2.BORDER_REFLECT)
            op = 1.0
            if i > 0 and t < t0 + 0.35:                   # the next panel slides in from the right over the last
                e = 1 - (1 - (t - t0) / 0.35) ** 3
                x_off = int(PW * (1 - e))
                fr[BORDER:BORDER + PH, BORDER + x_off:BORDER + PW] = img[:, :PW - x_off]
                cv2.line(fr, (BORDER + x_off, BORDER), (BORDER + x_off, BORDER + PH), (0.93, 0.89, 0.8), 10)
            else:
                fr[BORDER:BORDER + PH, BORDER:BORDER + PW] = img
            if cap and t0 + 0.4 <= t:
                caption(fr, cap, BORDER + 30, BORDER + 30)
        fr = fr * vig
        return np.clip(fr * 255, 0, 255).astype(np.uint8)

    out_d = out_dir(NAME)
    st_t = [t_shot - 1.0, t_shot + 1.2, t_tied + 1.5, t_tied + 3.0, t_spread + 1.5, t_hero + 2.0, dur - 0.1]
    labels = ['P1 night, two figures', 'P2 fire out, smoke', 'P3 the door, empty', 'P3 camera shadow, crowd',
              'P4 the sheet passed', 'P4 dawn, a hero', 'end']
    if '--stills' in sys.argv:
        ps = []
        for ts in st_t:
            p = os.path.join(BUILD, 'stills', f'{NAME}_{ts:05.2f}.png')
            Image.fromarray(frame(ts)).save(p)
            ps.append(p)
        contact_sheet(ps, os.path.join(BUILD, 'stills', f'{NAME}_contact.jpg'), labels=labels)
        print('stills', dur)
        return
    silent = os.path.join(BUILD, NAME + '_v.mp4')
    n = int(round(dur * FPS))
    pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                           '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent], stdin=subprocess.PIPE)
    want = {int(round(ts * FPS)): ts for ts in st_t}
    for f in range(n):
        fr = frame(f / FPS)
        pr.stdin.write(fr.tobytes())
        if f in want:
            Image.fromarray(fr).save(os.path.join(out_d, f'{NAME}_{want[f]:05.2f}.png'))
    pr.stdin.close(); pr.wait()
    wavp = K._wav_or_silent(stem)
    out = os.path.join(out_d, NAME + '.mp4')
    cut = a + t_shot_end + 0.1
    fl = (f'[1:a]atrim={a:.3f}:{cut:.3f},asetpts=N/SR/TB[x];[1:a]atrim={cut:.3f}:{b + 0.3:.3f},asetpts=N/SR/TB,'
          f'adelay={int(BREATH * 1000)}|{int(BREATH * 1000)}[y];[x][y]concat=n=2:v=0:a=1[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', wavp, '-filter_complex', fl, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-t', f'{dur:.3f}', out], check=True)
    os.remove(silent)
    ps = [os.path.join(out_d, f'{NAME}_{ts:05.2f}.png') for ts in st_t]
    contact_sheet(ps, os.path.join(out_d, f'{NAME}_contact.jpg'), labels=[f'{ts:5.2f}s {l}' for ts, l in zip(st_t, labels)])
    msg = f'{NAME}\t{NAME}\t{dur:.2f} s vs slot {b - a:.2f} s (+{BREATH:.2f}: a planned breath after "shot him")\t{"EST" if is_estimated(stem) else "REAL"}\t{K.ffprobe(out)}'
    print(msg)
    open(K.LOG, 'a', encoding='utf-8').write(msg + '\n')


if __name__ == '__main__':
    main()
