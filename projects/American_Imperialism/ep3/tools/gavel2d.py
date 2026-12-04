"""ch67 S4b, round 6 (Dec 3, 2026): the gavel as a 2D card strike over a clean 3D plate.

Ellis on round 5: the gavel "is hitting wrong" (it hung off frame right, then teleported to centre and landed upright).
This replaces clip frames 227-304 of ch67_s3_r4.mp4 with a cut-out strike:

  * plate: one still of the s4b set with the 3D gavel, block, dust, flash and black hidden (senate_r5.py, GAVEL2D=1),
    camera lowered to desk height (0.06 m over the desk top, level) so a side-on card sits on the desk like a stage;
    rendered at 1920x1080 (look v2, 24 samples) so the slow push can be done here without softening; the output is
    960x540 like the rest of the clip
  * sprites: flow/in/sprites/sprite_gavel_r1.jpg (green key): the forearm (sleeve) and the hand+gavel are two pieces of
    one puppet; the sleeve is extended to the left (its own column repeated) so the elbow pivot can sit off frame left;
    the sprite block (side view) replaces the 3D turned block
  * the strike: the forearm swings about the elbow, the hand about the wrist (pivot at the cuff's lower edge, under the
    sleeve end); held raised (handle ~55 deg) with a hand-held drift, a small lift (64 deg) at 259-263, the downswing
    264-270 on an ease-in, forearm and wrist together (the wrist a little later): handle 63 / 60 / 53 / 41 / 24 deg on
    265-269, the wrist dropping 4 / 16 / 27 / 38 / 51 / 71 px (1920) per frame, the head 220 px (~0.85 head-heights) over
    the block on 269; a rotational smear on 267-269 (strongest on 269); contact on frame 270: the forearm still slopes
    down 12 deg from frame left, the wrist bent up 12 deg so the handle is horizontal and the head's flat end sits on
    the block's top face; squash 270-271, rebound
    271-274, settle; dust puffs and impact lines (flat poster style), a warm lamp flash and a 3-frame shake on 270-272;
    black from 276 (the r4 black frames, reused)
  * card treatment as look v2 does for the card people: levels (black -> ink, white -> cream), a warm lit tone, a thin
    rim on the edges facing the lamp (behind, upper left), contact shadow under the block, the head's shadow meeting
    the block on the desk as it comes down

  python -X utf8 gavel2d.py              -> C:/15minhistory_renders/ep3/previews/ch67/ch67_s3_r5.mp4 (+ strip, preview)
  python -X utf8 gavel2d.py --frames 255,270   stills only (C:/15minhistory_renders/ep3/work/ch67_r6/stills)
"""
import os, sys, math, subprocess
import numpy as np
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET = os.path.join(HERE, '..', 'flow', 'in', 'sprites', 'sprite_gavel_r1.jpg')
RND = 'C:/15minhistory_renders/ep3'
PLATE = os.environ.get('GAVEL_PLATE', RND + '/work/ch67_r6/plate_b/ch67_s4b_f250.png')
SRC = RND + '/previews/ch67/ch67_s3_r4.mp4'
OUTD = RND + '/previews/ch67'
WORK = RND + '/work/ch67_r6'
OUT = OUTD + '/ch67_s3_r5.mp4'

W, H = 1920, 1080              # composite size (the plate); written at 960 x 540
OW, OH = 960, 540
FPS = 24
F0, F1 = 227, 304              # S4b in the clip
STRIKE = 270                   # contact: the onset of "needed" (11.250 s), the gavel crack sits here
BLACK_F = 276

S = 1.6                        # sheet px -> composite px
BLOCK_X, BLOCK_BASE = 1237.0, 901.0   # where the 3D block stood (projected from the plate camera)
ELBOW_X = -70.0                # the elbow pivot, off frame left, at contact

INK = np.array((0.06, 0.06, 0.082), np.float32)
CREAM = np.array((0.955, 0.925, 0.845), np.float32)
WARM = np.array((1.02, 0.975, 0.92), np.float32)
FX_INK = np.array((0.16, 0.11, 0.09), np.float32)
DUST = np.array((0.80, 0.71, 0.58), np.float32)


# ------------------------------------------------------------------ the sheet: key, despill, erode, cut
def key_sheet():
    im = cv2.imread(SHEET, cv2.IMREAD_COLOR)[:, :, ::-1].astype(np.float32) / 255
    im = cv2.resize(im, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)       # key at 2x: a smoother matte
    im = np.clip(im, 0, 1)
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    gn = g - np.maximum(r, b)
    a = np.clip((0.43 - gn) / 0.31, 0, 1)                    # green dominance 0.12 -> opaque, 0.43 -> clear
    a = cv2.erode(a, np.ones((3, 3), np.uint8), iterations=2)  # the halo: 1 px at sheet size = 2 px here
    a = cv2.GaussianBlur(a, (0, 0), 0.6)
    a[a < 0.02] = 0
    im[..., 1] = np.minimum(g, np.maximum(r, b))               # despill
    # card treatment: levels, warm lit tone, a gentle print curve, a touch of saturation (look v2 'levels' / 'grade')
    c = INK + (CREAM - INK) * im
    c = c * WARM
    c = c + 0.18 * (c * c * (3 - 2 * c) - c)
    lum = (c @ np.array((0.299, 0.587, 0.114), np.float32))[..., None]
    c = np.clip(lum + (c - lum) * 1.07, 0, 1)
    return c.astype(np.float32), a.astype(np.float32)


def piece(c, a, x0, x1, y0, y1):
    """premultiplied RGBA of sheet box [x0, x1) x [y0, y1) (sheet px), at 2x; origin (x0, y0)"""
    X0, X1, Y0, Y1 = 2 * x0, 2 * x1, 2 * y0, 2 * y1
    rgba = np.zeros((Y1 - Y0, X1 - X0, 4), np.float32)
    rgba[..., :3] = c[Y0:Y1, X0:X1] * a[Y0:Y1, X0:X1, None]
    rgba[..., 3] = a[Y0:Y1, X0:X1]
    return rgba


def load():
    c, a = key_sheet()
    # measure the contact faces on the matte
    hcols = slice(2 * 458, 2 * 522)
    rows = np.nonzero((a[:, hcols] > 0.5).any(axis=1) & (np.arange(a.shape[0]) < 2 * 480))[0]
    head_bot = (rows.max() + 1) / 2.0                          # the head's flat end (sheet y)
    bcols = slice(2 * 1110, 2 * 1290)
    rows = np.nonzero((a[:, bcols] > 0.5).any(axis=1))[0]
    blk_top, blk_bot = rows.min() / 2.0, (rows.max() + 1) / 2.0
    hc = np.nonzero((a[2 * 425:2 * 470, 2 * 440:2 * 545] > 0.5).any(axis=0))[0]
    head_cx = 440 + (hc.min() + hc.max() + 1) / 4.0
    bc = np.nonzero((a[2 * 350:2 * 415, 2 * 1060:2 * 1345] > 0.5).any(axis=0))[0]
    blk_cx = 1060 + (bc.min() + bc.max() + 1) / 4.0
    print(f'sheet: head end y {head_bot}, head cx {head_cx}, block top {blk_top} bottom {blk_bot} cx {blk_cx}', flush=True)
    # forearm: sleeve to x 248.5 (its end outline), extended left by repeating column 63
    fa = piece(c, a, 63, 249, 295, 475)
    ext = 2 * 470
    fa = np.concatenate([np.repeat(fa[:, :1], ext, axis=1), fa], axis=1)
    forearm = (fa, (63 - ext / 2.0, 295))
    hand = (piece(c, a, 249, 545, 290, 480), (249, 290))
    hand[0][:, :2] *= np.linspace(0.0, 1.0, 2)[None, :, None]      # (the cut edge: under the sleeve anyway)
    block = (piece(c, a, 1060, 1345, 345, 420), (1060, 345))
    return dict(forearm=forearm, hand=hand, block=block, head_bot=head_bot, head_cx=head_cx, blk_top=blk_top,
                blk_bot=blk_bot, blk_cx=blk_cx)


# ------------------------------------------------------------------ affine helpers (2x3, applied to (x, y, 1))
def A(m):
    return np.vstack([np.asarray(m, np.float64), [0, 0, 1]])


def T(dx, dy):
    return A([[1, 0, dx], [0, 1, dy]])


def Sc(sx, sy, cx=0.0, cy=0.0):
    return T(cx, cy) @ A([[sx, 0, 0], [0, sy, 0]]) @ T(-cx, -cy)


def Rot(deg, cx, cy):
    """raise = counter-clockwise on screen (y down)"""
    t = math.radians(deg)
    c, s = math.cos(t), math.sin(t)
    return T(cx, cy) @ A([[c, s, 0], [-s, c, 0]]) @ T(-cx, -cy)


def warp(dst, src, M_sheet, origin):
    """composite premultiplied src (2x px, origin in sheet px) over dst through the sheet->screen matrix M_sheet"""
    M = M_sheet @ T(origin[0], origin[1]) @ Sc(0.5, 0.5)
    lay = cv2.warpAffine(src, M[:2].astype(np.float32), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT,
                         borderValue=(0, 0, 0, 0))
    return lay


def over(dst, lay):
    dst[..., :3] = dst[..., :3] * (1 - lay[..., 3:4]) + lay[..., :3]
    dst[..., 3] = dst[..., 3] * (1 - lay[..., 3]) + lay[..., 3]


# ------------------------------------------------------------------ the motion
def smoother(x):
    x = min(1.0, max(0.0, x))
    return x * x * x * (x * (x * 6 - 15) + 10)


def glide(x):
    x = min(1.0, max(0.0, x))
    return 0.5 * x + 0.5 * x * x * (3 - 2 * x)


REB = [0.0, 5.0, 2.2, 0.7, 0.2, 0.0]


PHI_C, W_C = -12.0, 12.0       # at contact: the forearm slopes down from frame left 12 deg, the wrist bent up 12 deg, so the
                               # handle is horizontal
PHI_H, W_H = -2.0, 57.0        # held raised (handle 55 deg)
PHI_A, W_A = 0.0, 64.0         # the lift (handle 64 deg)
DOWN0, EXP_E, EXP_W = 264, 2.2, 2.6   # the blow starts on 264 (ease-in; the head ~0.85 head-heights up on 269)


def angles(t):
    """(forearm, wrist) degrees at clip time t (frames, float): the forearm's angle about the elbow (0 = as drawn,
    + = wrist up) and the hand's about the wrist; forearm + wrist = the handle's angle above horizontal"""
    calm = 1.0 - smoother((t - 258) / 7.0)
    he = PHI_H + (0.6 * math.sin(t / 9.0) + 0.35 * math.sin(t / 3.7)) * (0.3 + 0.7 * calm)
    hw = W_H + (1.0 * math.sin(t / 7.0 + 1.0) + 0.5 * math.sin(t / 2.9)) * (0.3 + 0.7 * calm)
    if t < 259:
        return he, hw
    if t < 263:
        u = smoother((t - 259) / 4.0)
        return he + (PHI_A - he) * u, hw + (W_A - hw) * u
    if t < DOWN0:
        return PHI_A, W_A
    if t < STRIKE:
        # the blow: an ease-in, every frame covers more than the one before; the elbow leads, the wrist lags a little
        u = (t - DOWN0) / float(STRIKE - DOWN0)
        pe, pw = u ** EXP_E, u ** EXP_W
        return PHI_A + (PHI_C - PHI_A) * pe, W_A + (W_C - W_A) * pw
    k = t - STRIKE
    i = int(math.floor(k))
    if i >= len(REB) - 1:
        return PHI_C, W_C
    r = REB[i] + (REB[i + 1] - REB[i]) * (k - i)
    return PHI_C + 0.15 * r, W_C + 0.85 * r


def drift(t):
    calm = 1.0 - smoother((t - 258) / 8.0)
    return (calm * (3.0 * math.sin(t / 10.0) + 1.5 * math.sin(t / 4.3)),
            calm * (4.0 * math.sin(t / 8.0 + 0.7) + 1.5 * math.sin(t / 3.1)))


SQUASH = {STRIKE: (1.03, 0.93), STRIKE + 1: (1.01, 0.975)}
BSQUASH = {STRIKE: (1.015, 0.955), STRIKE + 1: (1.005, 0.985)}
SHAKE = {STRIKE: (0.0, 10.0), STRIKE + 1: (-6.0, -7.0), STRIKE + 2: (3.0, 4.0)}
FLASH = {STRIKE: 0.32, STRIKE + 1: 0.16, STRIKE + 2: 0.06}
SMEAR = {STRIKE - 3: 0.3, STRIKE - 2: 0.5, STRIKE - 1: 0.72}     # share of the frame given to the trailing samples


# ------------------------------------------------------------------ drawing: soft shapes (anti-aliased SDFs)
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)


def ellipse_shadow(img, cx, cy, rx, ry, op):
    x0, x1 = int(max(0, cx - 2 * rx)), int(min(W, cx + 2 * rx))
    y0, y1 = int(max(0, cy - 3 * ry)), int(min(H, cy + 3 * ry))
    if x1 <= x0 or y1 <= y0:
        return
    e = np.exp(-(((XX[y0:y1, x0:x1] - cx) / rx) ** 2 + ((YY[y0:y1, x0:x1] - cy) / ry) ** 2) * 1.6) * op
    img[y0:y1, x0:x1, :3] *= 1 - e[..., None] * (1 - np.array((0.03, 0.028, 0.03), np.float32))


def cloud(lay, discs, col, op, edge=2.2):
    """a flat dust cloud: the union of discs [(cx, cy, r)], filled, with a thin darker outline on the union's edge"""
    x0 = int(max(0, min(c[0] - c[2] for c in discs) - 4)); x1 = int(min(W, max(c[0] + c[2] for c in discs) + 5))
    y0 = int(max(0, min(c[1] - c[2] for c in discs) - 4)); y1 = int(min(H, max(c[1] + c[2] for c in discs) + 5))
    if x1 <= x0 or y1 <= y0:
        return
    sd = np.full((y1 - y0, x1 - x0), 1e9, np.float32)                 # signed distance to the union (negative inside)
    for cx, cy, r in discs:
        sd = np.minimum(sd, np.sqrt((XX[y0:y1, x0:x1] - cx) ** 2 + (YY[y0:y1, x0:x1] - cy) ** 2) - r)
    fill = np.clip(0.5 - sd, 0, 1)
    line = fill * np.clip(sd + edge + 0.5, 0, 1)
    shade = np.clip((YY[y0:y1, x0:x1] - (y0 + y1) / 2) / max(1, (y1 - y0)), -0.5, 0.5)[..., None]   # a little darker below
    c = (col[None, None] * (1 - 0.18 * (shade + 0.5))) * (1 - line[..., None]) + FX_INK[None, None] * line[..., None]
    a = fill * op
    reg = lay[y0:y1, x0:x1]
    reg[..., :3] = reg[..., :3] * (1 - a[..., None]) + c * a[..., None]
    reg[..., 3] = reg[..., 3] * (1 - a) + a


def stroke(lay, p, q, wdt, col, op):
    """a tapered ink stroke p -> q (thick at p's end, round caps)"""
    x0, x1 = int(max(0, min(p[0], q[0]) - wdt - 3)), int(min(W, max(p[0], q[0]) + wdt + 4))
    y0, y1 = int(max(0, min(p[1], q[1]) - wdt - 3)), int(min(H, max(p[1], q[1]) + wdt + 4))
    if x1 <= x0 or y1 <= y0:
        return
    px, py = XX[y0:y1, x0:x1] - p[0], YY[y0:y1, x0:x1] - p[1]
    vx, vy = q[0] - p[0], q[1] - p[1]
    L2 = vx * vx + vy * vy
    u = np.clip((px * vx + py * vy) / L2, 0, 1)
    d = np.sqrt((px - u * vx) ** 2 + (py - u * vy) ** 2)
    hw = wdt * 0.5 * (1 - 0.6 * u)
    a = np.clip(hw - d + 0.5, 0, 1) * op
    reg = lay[y0:y1, x0:x1]
    reg[..., :3] = reg[..., :3] * (1 - a[..., None]) + col[None, None] * a[..., None]
    reg[..., 3] = reg[..., 3] * (1 - a) + a


# ------------------------------------------------------------------ one frame
class Shot:
    def __init__(self):
        P = load()
        self.P = P
        pl = cv2.imread(PLATE, cv2.IMREAD_COLOR)[:, :, ::-1].astype(np.float32) / 255
        assert pl.shape[:2] == (H, W), pl.shape
        self.plate = pl
        # sheet -> screen at contact (angles 0): the head's flat end on the block's top face (1 px into it)
        self.blk_h = (P['blk_bot'] - P['blk_top']) * S
        self.top_y = BLOCK_BASE - self.blk_h
        # the contact pose (forearm PHI_C, wrist W_C) puts the head's flat end on the block's top face (4 px into it), with
        # the elbow off frame left at ELBOW_X: solve the elbow's place on the (extended) sleeve for that
        self.wrist = (254.0, 407.0)                               # the cuff's lower edge, just inside the sleeve end
        hp = np.array([P['head_cx'], P['head_bot'], 1.0])
        target = np.array([BLOCK_X, self.top_y + 4.0])
        xe = -300.0
        for _ in range(30):
            self.elbow = (xe, 373.0)                              # on the sleeve's axis
            pp = (Rot(PHI_C, *self.elbow) @ Rot(W_C, *self.wrist) @ hp)[:2]
            self.M0 = T(*(target - S * pp)) @ Sc(S, S)
            ex = (self.M0 @ np.array([xe, 373.0, 1.0]))[0]
            xe += (ELBOW_X - ex) / S
        print('elbow (screen)', (self.M0 @ np.array([xe, 373.0, 1.0]))[:2].round(1), flush=True)
        self.Mb = T(BLOCK_X - S * P['blk_cx'], BLOCK_BASE - S * P['blk_bot']) @ Sc(S, S)
        print('elbow (sheet)', self.elbow, 'block top y', self.top_y, flush=True)

    def arm_mats(self, t, f):
        e, w = angles(t)
        dx, dy = drift(t)
        sx, sy = SQUASH.get(f, (1.0, 1.0))
        bsy = BSQUASH.get(f, (1.0, 1.0))[1]
        dtop = self.blk_h * (1 - bsy)                              # the squashed block's top drops: follow it
        G = T(0, dtop) @ Sc(sx, sy, BLOCK_X, self.top_y) @ T(dx, dy)
        Mf = G @ self.M0 @ Rot(e, *self.elbow)
        Mh = Mf @ Rot(w, *self.wrist)
        return Mf, Mh, e + w

    def head_pt(self, Mh):
        p = Mh @ np.array([self.P['head_cx'], self.P['head_bot'], 1])
        return p[0], p[1]

    def arm_layer(self, t, f):
        P = self.P
        Mf, Mh, _ = self.arm_mats(t, f)
        lay = np.zeros((H, W, 4), np.float32)
        over(lay, warp(lay, P['hand'][0], Mh, P['hand'][1]))
        over(lay, warp(lay, P['forearm'][0], Mf, P['forearm'][1]))
        return lay

    def frame(self, f):
        P = self.P
        img = np.concatenate([self.plate.copy(), np.ones((H, W, 1), np.float32)], axis=2)
        Mf, Mh, tot = self.arm_mats(float(f), f)
        hx, hy = self.head_pt(Mh)
        h = max(0.0, self.top_y - hy)
        # shadows on the desk: under the block, and the head's own coming in to meet it
        bsx, bsy = BSQUASH.get(f, (1.0, 1.0))
        ellipse_shadow(img, BLOCK_X, BLOCK_BASE + 2, 0.5 * 416 * bsx, 11, 0.5)
        if h < 320:
            k = 1 - h / 320
            ellipse_shadow(img, hx + 0.25 * h, BLOCK_BASE + 4 + 0.07 * h, 95 + 0.35 * h, 9 + 0.03 * h, 0.32 * k * k)
        # the block card (squashed about its base on the blow)
        Mb = Sc(bsx, bsy, BLOCK_X, BLOCK_BASE) @ self.Mb
        blay = warp(img, P['block'][0], Mb, P['block'][1])
        # the arm: crisp, or smeared along its arc on the fastest frames
        lay = self.arm_layer(float(f), f)
        if f in SMEAR:
            acc = np.zeros_like(lay)
            n = 8
            for i in range(n):
                acc += self.arm_layer(f - 1.0 + (i + 0.5) / n * 0.9, f)
            acc /= n
            m = SMEAR[f]
            lay = lay * (1 - m) + acc * m
        cards = np.zeros((H, W, 4), np.float32)
        over(cards, blay)
        if h < 30:                                                 # the head's contact darkens the block's top edge
            k_ = 1 - h / 30.0
            y0_, y1_ = int(self.top_y - 6), int(self.top_y + 18)
            x0_, x1_ = int(hx - 120), int(hx + 120)
            e_ = np.exp(-(((XX[y0_:y1_, x0_:x1_] - hx) / 85.0) ** 2 + ((YY[y0_:y1_, x0_:x1_] - self.top_y) / 6.0) ** 2) * 1.6)
            cards[y0_:y1_, x0_:x1_, :3] *= 1 - (0.5 * k_ * e_)[..., None]
        over(cards, lay)
        # rim: a thin paper highlight on the edges that face the lamp (behind the set, upper left)
        al = cards[..., 3]
        sh = np.zeros_like(al)
        sh[3:, 3:] = al[:-3, :-3]
        rim = cv2.GaussianBlur(np.clip(al - sh, 0, 1), (0, 0), 0.8) * al
        rimc = np.array((1.0, 0.96, 0.84), np.float32)
        cards[..., :3] += (rimc * al[..., None] - cards[..., :3]) * (rim * 0.22)[..., None]
        over(img, cards)
        # impact: dust puffs off the block top and short ink lines, flat poster style
        k = f - STRIKE
        if 0 <= k <= 4:
            fx = np.zeros((H, W, 4), np.float32)
            u = 1 - math.exp(-(k + 0.6) / 1.4)
            op = 1.0 if k <= 1 else max(0.0, 1 - (k - 1) / 3.2)
            cy = self.top_y - 4
            for side in (-1, 1):
                discs = []
                for (ox, oy, r0, sp) in ((74, -10, 20, 1.0), (100, -30, 16, 0.85), (60, -36, 14, 0.6), (122, -8, 13, 1.25),
                                         (88, 4, 12, 1.1)):
                    r = 1.5 * r0 * (0.75 + 1.0 * u) * (1 - 0.12 * k)          # (x1.5 since round 6b: phone size)
                    discs.append((BLOCK_X + side * (1.25 * ox + 112 * sp * u), cy + 1.5 * oy - 36 * u * sp, r))
                cloud(fx, discs, DUST, op * 0.92)
            if k <= 2:
                opl = (1.0, 0.85, 0.45)[k]
                wd = (15.0, 10.5, 7.0)[k]
                r0, r1 = 170 + 36 * k, 305 + 51 * k
                for side in (-1, 1):
                    for (dxx, dyy) in ((1.0, -0.12), (0.83, -0.56), (0.42, -0.91)):
                        n_ = math.hypot(dxx, dyy)
                        vx, vy = side * dxx / n_, dyy / n_
                        stroke(fx, (BLOCK_X + vx * r0, self.top_y - 6 + vy * r0 * 0.8), (BLOCK_X + vx * r1, self.top_y - 6 + vy * r1 * 0.8), wd, FX_INK, opl)
            fx *= 1 - lay[..., 3:4]                                # behind the hand and the gavel, over the block
            over(img, fx)
        out = img[..., :3]
        # the lamp flash
        if f in FLASH:
            g = np.exp(-((XX - BLOCK_X) ** 2 + (YY - (self.top_y - 20)) ** 2) / (2 * 520.0 ** 2))
            out = np.clip(out * (1 + FLASH[f] * g[..., None] * np.array((1.0, 0.88, 0.7), np.float32)), 0, 1)
        # the push (slow, toward the block) and the shake, then down to 960
        z = 1.0 + 0.07 * glide((f - F0) / float(BLACK_F - F0))
        sx_, sy_ = SHAKE.get(f, (0.0, 0.0))
        cx, cy = 1150.0, 760.0
        M = T(cx + sx_, cy + sy_) @ Sc(z, z) @ T(-cx, -cy)
        out = cv2.warpAffine(out, M[:2].astype(np.float32), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        out = cv2.resize(np.clip(out, 0, 1), (OW, OH), interpolation=cv2.INTER_AREA)
        return (out * 255 + 0.5).astype(np.uint8), tot, (hx, hy, h)


# ------------------------------------------------------------------ the clip
def decode(path):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True,
                         check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, OH, OW, 3)


X264 = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS)]


def run():
    os.makedirs(WORK, exist_ok=True)
    src = decode(SRC)
    assert len(src) == 305, len(src)
    sh = Shot()
    tail = os.path.join(WORK, 's4b_r5.mp4')
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS),
                          '-i', '-'] + X264 + ['-g', '250', '-keyint_min', '24', tail], stdin=subprocess.PIPE)
    frames = {}
    for f in range(F0, F1 + 1):
        if f >= BLACK_F:
            fr = src[f]
        else:
            fr, tot, hd = sh.frame(f)
            if 250 <= f <= 276:
                print(f'f{f} handle {tot:5.1f} deg, head end ({hd[0]:.0f}, {hd[1]:.1f}), {hd[2]:.1f} px over the block', flush=True)
        frames[f] = fr
        p.stdin.write(np.ascontiguousarray(fr).tobytes())
    p.stdin.close()
    p.wait()
    # splice: frames 0-226 stream-copied from r4 (227 is an IDR there), then the new S4b
    head = os.path.join(WORK, 's3s4a_r4_copy.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-frames:v', str(F0), '-c', 'copy', '-an', head], check=True)
    lst = os.path.join(WORK, 'concat.txt')
    with open(lst, 'w') as fh:
        fh.write(f"file '{head}'\nfile '{tail}'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', OUT],
                   check=True)
    chk = decode(OUT)
    same = all(np.array_equal(chk[i], src[i]) for i in range(F0))
    print('frames', len(chk), '| 0-226 identical to r4:', same, flush=True)
    if len(chk) != 305 or not same:
        print('splice by stream copy failed: re-encoding the whole clip', flush=True)
        allf = np.concatenate([src[:F0], np.stack([frames[f] for f in range(F0, F1 + 1)])])
        q = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{OW}x{OH}', '-r', str(FPS),
                              '-i', '-'] + X264 + ['-movflags', '+faststart', OUT], stdin=subprocess.PIPE)
        q.stdin.write(allf.tobytes())
        q.stdin.close()
        q.wait()
        chk = decode(OUT)
    proofs(chk)


def proofs(chk):
    # contact strip 255-276, one frame per tile (11 x 2), frame numbers burned in
    tiles = []
    for f in range(255, 277):
        t = cv2.resize(chk[f], (480, 270), interpolation=cv2.INTER_AREA).copy()
        lab = f'{f}' + ('  CONTACT' if f == STRIKE else '')
        cv2.putText(t, lab, (10, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (0, 0, 0), 4, cv2.LINE_AA)
        cv2.putText(t, lab, (10, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.75, (255, 255, 255) if f != STRIKE else (255, 210, 60), 2,
                    cv2.LINE_AA)
        tiles.append(t)
    rows = [np.concatenate(tiles[i:i + 6], axis=1) for i in range(0, 18, 6)]
    last = np.concatenate(tiles[18:] + [np.zeros_like(tiles[0])] * 2, axis=1)
    strip = np.concatenate(rows + [last], axis=0)
    cv2.imwrite(OUTD + '/ch67_s4b_r5_strip.jpg', strip[:, :, ::-1], [cv2.IMWRITE_JPEG_QUALITY, 90])
    # phone preview: the last ~6 s (from frame 161: the end of S3, the tally, the gavel, the black)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{161 / FPS:.4f}', '-i', OUT, '-c:v', 'libx264', '-crf', '20', '-preset',
                    'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', OUTD + '/ch67_s4b_r5_preview.mp4'], check=True)
    print('proofs written', flush=True)


def stills(fs):
    d = os.path.join(WORK, 'stills')
    os.makedirs(d, exist_ok=True)
    sh = Shot()
    for f in fs:
        fr, tot, hd = sh.frame(f)
        cv2.imwrite(os.path.join(d, f'g{f}.png'), fr[:, :, ::-1])
        print(f'f{f} handle {tot:.1f} deg head end ({hd[0]:.0f}, {hd[1]:.1f}) {hd[2]:.1f} px over', flush=True)


def final_frames():
    """FINAL (Dec 3): the strike at 1920x1080 for the 100 % re-render of the clip (finals3d.py): frames 227-275 composited
    over the 1920 plate (GAVEL_PLATE) and written full size, no downscale; 276-304 = r4's black frames (near black, a
    faint lamp falloff), upscaled. PNGs into $GAVEL_FINAL_DIR/NNNN.png (the clip's frame numbers)."""
    global OW, OH
    OW, OH = W, H
    d = os.environ['GAVEL_FINAL_DIR']
    os.makedirs(d, exist_ok=True)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', SRC, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True,
                         check=True).stdout
    src = np.frombuffer(raw, np.uint8).reshape(-1, 540, 960, 3)
    assert len(src) == 305, len(src)
    sh = Shot()
    for f in range(F0, F1 + 1):
        if f >= BLACK_F:
            fr = cv2.resize(src[f], (W, H), interpolation=cv2.INTER_LANCZOS4)
        else:
            fr, tot, hd = sh.frame(f)
        assert fr.shape == (H, W, 3), fr.shape
        cv2.imwrite(os.path.join(d, f'{f:04d}.png'), np.ascontiguousarray(fr[:, :, ::-1]))
    print('final frames', F0, '-', F1, 'at', W, 'x', H, '->', d, flush=True)


if __name__ == '__main__':
    if '--final' in sys.argv:
        final_frames()
    elif '--frames' in sys.argv:
        stills([int(v) for v in sys.argv[sys.argv.index('--frames') + 1].split(',')])
    else:
        run()
