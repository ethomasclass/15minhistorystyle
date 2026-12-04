"""Comics: burials (ch 8, comic_otis) and the zones (ch 11, comic_zones), Dec 3, 2026. Built on pv2_comic_watercure's machinery
(the ink page, cream-bordered panels, halftone grain, caption boxes typed to the narrator's words.json, masked ambient motion).
No bodies, nothing graphic: the scale is implied by the trench and the rows of mounds. Flow panels in ep3/flow/in/graves/.

comic_otis   replaces roughcut v4 shots #84 + #85 (desk_otis + its hold), cut 470.2265 -> 474.3128 (4.086 s), then an optional
             0.60 s extra hold (the caption sits). t = cut - 470.2265.
             The trench panel wipes in on the page and pans slowly up the trench toward the horizon; the cable caption types
             "HAVE BURIED SOME 500 / OF THEIR DEAD." on the narrator's word times, the ink tab credit above it.
             Motion: the smoke column sways and new smoke rises from the burned village, the painted birds (inpainted out)
             fly as live flat birds, banana leaves / reeds / foreground grass sway, a faint dusk flicker on the sky and the
             village's embers. Sound: far open wind, the burned village's faint embers, one far crow, one soft far spade.
comic_zones  replaces v4 shot #146 (ch1011_dusk_r2), cut 785.8598 -> 791.8463 (5.987 s), then an optional 1.50 s hold on the
             graves hillside (narration waits). t = cut - 785.8598.
             The zone panel wipes in (a tiny "BATANGAS, 1902" dateline box), slow push; on "and disease" the page slides to the
             graves panel, which pushes in slowly on the mat grave.
             Motion: zone = haze drifting over the stockade and sky, a shimmer down the lane, the thatch fringes and banana
             leaves swaying, the carabao's ears flicking, dust motes in the lane light. graves = mist banks drifting across
             the hill, the painted birds flying, the flowers trembling, the dawn light slowly lifting.
             Sound: the zone's low tired murmur + crickets and a far cicada, one far cough; then wind and a few far birds.

  python -X utf8 pv2_comic_graves.py otis|zones            render -> C:/15minhistory_renders/ep3/renders/2d/v2/comic_<name>/
  python -X utf8 pv2_comic_graves.py otis|zones --stills   stills + contact (build/v2/comic_<name>/)
  python -X utf8 pv2_comic_graves.py otis|zones --at 1.2   single stills
  python -X utf8 pv2_comic_graves.py otis|zones --masks    mask previews
"""
import os, sys, json, math, time, subprocess
import numpy as np
import cv2
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pv2_comic_watercure as wc
from pv2_comic_watercure import (clamp, ease, ease5, sway, blend_layer, Births, put_panel, paste, fnt, contact, dec, lp,
                                 env, db, wav_write, W, H, FPS, SW, SH, K2, PW, PH, PX, PY, GUT, INK, SR)

PIECE = sys.argv[1] if len(sys.argv) > 1 and sys.argv[1] in ('otis', 'zones') else 'otis'
EP3 = wc.EP3
SRC = os.path.join(EP3, 'flow', 'in', 'graves')
AUDIO = wc.AUDIO
SFX = wc.SFX
NAME = 'comic_' + PIECE
OUT = 'C:/15minhistory_renders/ep3/renders/2d/v2/' + NAME
BUILD = os.path.join(EP3, 'build', 'v2', NAME)
assert not OUT.upper().startswith('D:')
os.makedirs(BUILD, exist_ok=True)
SCR = 'C:/Users/ellis/AppData/Local/Temp/claude/be5d10cf06bb63e3/7921d816-135f-4f80-bdc5-d4c3c3cff6c4/scratchpad'

if PIECE == 'otis':
    CH = 'ch08_the_war_nobody_named'
    NAR0, NAR1 = 20.7970625, 24.622625      # the cut's ch 8 sync map span at cut 470.2265
    CUT0 = 470.22651180769236
    SLOT = 474.3127823076924 - CUT0         # 4.086: #84 + #85 (the 0.26 s hold)
    HOLD = 0.60
else:
    CH = 'ch11_the_howling_wilderness'
    NAR0, NAR1 = 36.9895, 42.9760625        # ch 11 span at cut 785.8598
    CUT0 = 785.8597614743588
    SLOT = NAR1 - NAR0                      # 5.987: #146
    HOLD = 1.50
DUR = SLOT + HOLD
NW = json.load(open(os.path.join(AUDIO, CH + '.words.json'), encoding='utf-8'))['words']


def nt(word, after):
    for w in NW:
        if w['s'] >= after and w['w'].strip('".,:"').lower().startswith(word.lower()):
            return w['s'] - NAR0
    raise KeyError(word)


IMG, M, B = {}, {}, {}


def lum(a):
    return a[..., 0] * 0.299 + a[..., 1] * 0.587 + a[..., 2] * 0.114


def poly(pts):
    m = np.zeros((SH, SW), np.uint8)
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


YY, XX = np.mgrid[0:SH, 0:SW].astype(np.float32)


def read_src(n):
    im = cv2.imread(os.path.join(SRC, n), cv2.IMREAD_COLOR)
    assert im.shape[:2] == (SH, SW), n
    return im


def to2x(bgr):
    return cv2.resize(bgr[..., ::-1], (SW * K2, SH * K2), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)


def birds_out(bgr, region, thr, maxpx=160):
    """find the painted birds in a sky region (dark specks vs the row median), inpaint them, return their centroids/sizes"""
    L = lum(bgr[..., ::-1].astype(np.float32))
    rowmed = np.median(L, axis=1, keepdims=True)
    m = (L < rowmed - thr) & region
    n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    keep = np.zeros_like(m)
    out = []
    for i in range(1, n):
        if 3 <= st[i, cv2.CC_STAT_AREA] <= maxpx:
            keep |= lab == i
            out.append((float(cen[i][0]), float(cen[i][1]), float(st[i, cv2.CC_STAT_WIDTH])))
    km = cv2.dilate(keep.astype(np.uint8) * 255, np.ones((5, 5), np.uint8))
    clean = cv2.inpaint(bgr, km, 6, cv2.INPAINT_TELEA)
    return clean, out, km


def tile_noise(h, w, sigma, seed, aniso=1.0):
    """periodic smooth noise (FFT low-pass), normalized 0..1"""
    r = np.random.default_rng(seed)
    n = r.normal(0, 1, (h, w))
    fy = np.fft.fftfreq(h)[:, None]
    fx = np.fft.rfftfreq(w)[None, :]
    k = np.exp(-2 * (math.pi * sigma) ** 2 * (fx ** 2 * aniso + fy ** 2 / aniso))
    z = np.fft.irfft2(np.fft.rfft2(n) * k, s=(h, w))
    z = (z - z.min()) / (z.max() - z.min() + 1e-9)
    return z.astype(np.float32)


def scroll(tex, dx, dy=0.0):
    Mx = np.float32([[1, 0, dx], [0, 1, dy]])
    return cv2.warpAffine(tex, Mx, (tex.shape[1], tex.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)


def bird2(layer, x, y, s, flap, amp=1.0):
    """wc.bird with a flap amplitude (0 = gliding)"""
    k = s * 4
    f = math.sin(flap) * amp
    el, tp = -2.6 - 2.4 * f, -1.0 + 4.2 * f
    X, Y = x * 4, y * 4
    pts = np.int32([[X - 13 * k, Y + tp * k], [X - 6 * k, Y + el * k], [X, Y], [X + 6 * k, Y + el * k], [X + 13 * k, Y + tp * k]])
    cv2.polylines(layer, [pts], False, 255, max(1, int(0.9 * k)), cv2.LINE_AA, 2)
    cv2.ellipse(layer, (int(X), int(Y + 0.4 * k)), (max(1, int(2.2 * k)), max(1, int(1.0 * k))), 0, 0, 360, 255, -1, cv2.LINE_AA, 2)


def fly_birds(img, t, flock, col, op=0.9):
    """flock: list of (x0, y0, size src px span, vx, vy, flap Hz, phase, glide duty)"""
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for (x0, y0, span, vx, vy, fh, ph, duty) in flock:
        x = x0 + vx * t + 2.0 * math.sin(t * 0.7 + ph)
        y = y0 + vy * t + 1.6 * math.sin(t * 1.3 + ph * 2)
        gate = 0.5 + 0.5 * math.sin(t * 2 * math.pi * 0.23 + ph * 3)       # flap bursts, then glides
        amp = clamp((gate - duty) / 0.15)
        bird2(lay, x * K2, y * K2, span / 26 * K2, t * 2 * math.pi * fh + ph, amp)
    blend_layer(img, lay, col, op)


def local_rot(img, base, ang, wm, roi):
    """rotate the masked region (an ear) about base by ang radians: remap inside roi (src px)"""
    if abs(ang) < 1e-4:
        return img
    x0, y0, x1, y1 = [int(v * K2) for v in roi]
    my, mx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    bx, by = base[0] * K2, base[1] * K2
    c, s = math.cos(-ang), math.sin(-ang)
    rx = bx + c * (mx - bx) - s * (my - by)
    ry = by + s * (mx - bx) + c * (my - by)
    w = wm[y0:y1, x0:x1]
    sx = mx + (rx - mx) * w
    sy = my + (ry - my) * w
    img[y0:y1, x0:x1] = cv2.remap(img, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    return img


# ================================================================ comic_otis: the trench
def setup_otis():
    bgr = read_src('mg_otis_trench_r1.jpg')
    L0 = lum(bgr[..., ::-1].astype(np.float32))
    rowmed = np.median(L0, axis=1, keepdims=True)
    smoke_box = poly([(430, 0), (660, 0), (660, 226), (430, 226)])
    clean, birds, km = birds_out(bgr, (YY < 200) & (XX > 280) & (XX < 1180) & ~smoke_box, 22)
    M['tr_birdmask'] = km
    IMG['tr'] = to2x(clean)
    sm = clean[..., ::-1].astype(np.float32)
    L = lum(sm)
    # sky (the warm glow band) for the flicker
    M['tr_sky'] = up(soft((YY < 245) & (L > 60), 0, 3) * np.clip((YY - 20) / 160, 0, 1))
    # the smoke column (darker than its row's sky) and its per-row centre
    smk = (L < rowmed - 10) & smoke_box
    smk = cv2.morphologyEx(smk.astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)) > 0
    M['tr_smoke'] = smk
    cen = np.full(SH, np.nan, np.float32)
    for y in range(0, 226):
        xs = np.nonzero(smk[y])[0]
        if len(xs) > 2:
            cen[y] = xs.mean()
    ok = ~np.isnan(cen[:226])
    yv = np.arange(226)[ok]
    cfit = np.poly1d(np.polyfit(yv, cen[:226][ok], 3))
    M['tr_cen'] = cfit
    wsm = soft(smk, 9, 6) * (YY < 228) * np.clip((228 - YY) / 12, 0, 1)
    M['tr_smoke_w'] = up(wsm)
    M['tr_skyclip'] = up(soft((YY < 236), 0, 2))
    # foliage sways (dark shapes inside regions; tips move more)
    trench = soft(poly([(290, 500), (560, 465), (1000, 325), (1265, 245), (1300, 262), (1060, 425), (800, 565), (560, 655),
                        (370, 665)]), 10, 6)
    dk = (L < 62) & (trench < 0.05)
    M['tr_sway'] = [
        (up(soft(dk & poly([(0, 30), (330, 30), (330, 330), (0, 360)]), 4, 4) * np.clip((370 - YY) / 300, 0.1, 1)), 2.3, 0.21, 0.0),
        (up(soft(dk & poly([(0, 330), (230, 420), (300, 560), (330, 640), (460, 768), (0, 768)]), 5, 5)
            * np.clip((768 - YY) / 380, 0.15, 1)), 2.4, 0.17, 1.3),
        (up(soft(((L < 75) & (trench < 0.05) & poly([(430, 662), (800, 645), (1000, 565), (1376, 560), (1376, 768), (430, 768)]))
                 | poly([(760, 585), (950, 585), (950, 700), (760, 700)]) & (L < 150), 4, 4) * np.clip((768 - YY) / 190, 0.05, 1)),
         1.9, 0.26, 2.2),
        (up(soft(dk & poly([(1200, 160), (1376, 160), (1376, 430), (1200, 430)]), 4, 4) * np.clip((440 - YY) / 260, 0.05, 1)), 2.0, 0.19, 3.4),
        (up(soft(dk & poly([(1085, 380), (1376, 380), (1376, 600), (1085, 600)]), 4, 4) * np.clip((610 - YY) / 220, 0.1, 1)), 1.5, 0.23, 4.6),
    ]
    # live birds where the painted ones were, gliding the same way the flock faces (slowly)
    r = np.random.default_rng(81)
    fl = []
    for (x, y, wdt) in birds:
        vx = (6 if x < 600 else 9 if x < 900 else -5) + r.uniform(-3, 3)
        fl.append((x, y, max(9.0, wdt * 1.15), vx, r.uniform(-2.5, 1.0), r.uniform(2.6, 3.4), r.uniform(0, 6.3), r.uniform(0.15, 0.55)))
    M['tr_birds'] = fl
    B['tr_puff'] = Births(91, -7.0, DUR, 1.6, 0.5)
    print(f'otis: {len(birds)} birds found, smoke rows {ok.sum()}', flush=True)


def fx_otis(img, t):
    img = sway(img, M['tr_sway'], t)
    # the smoke column: an upward-travelling sway, more at the top
    w = M['tr_smoke_w']
    ys, xs = np.nonzero(w > 0.01)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    my, mx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    ysrc = my / K2
    A = (0.5 + 3.2 * np.clip((226 - ysrc) / 226, 0, 1)) * K2
    dx = A * (0.75 * np.sin(ysrc * 0.040 + t * 2 * math.pi * 0.30) + 0.25 * np.sin(ysrc * 0.093 + t * 2 * math.pi * 0.53 + 1.1))
    ww = w[y0:y1, x0:x1]
    img[y0:y1, x0:x1] = cv2.remap(img, mx - dx * ww, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # new smoke rising from the village: soft dark puffs following the column, widening, fading
    q = 2
    lay = np.zeros((SH * K2 // q, SW * K2 // q), np.uint8)
    cf = M['tr_cen']
    for tb, u in B['tr_puff'].alive(t, 6.5):
        age = (t - tb) / 6.5
        y = 222 - age * 232
        if y < -30:
            continue
        x = float(cf(max(0.0, min(225.0, y)))) + (u[0] - 0.5) * 8 + age * 14 + 3 * math.sin(t * 0.8 + u[1] * 6)
        rr = 4 + 15 * age
        a = int(255 * (math.sin(math.pi * min(1, age * 1.15)) ** 0.9) * (0.55 + 0.45 * u[2]))
        cv2.ellipse(lay, (int(x * K2 / q), int(y * K2 / q)), (int(rr * 1.1 * K2 / q), int(rr * 0.8 * K2 / q)), 0, 0, 360, a, -1,
                    cv2.LINE_AA)
    lay = cv2.GaussianBlur(lay, (0, 0), 4)
    lay = cv2.resize(lay, (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR).astype(np.float32) * M['tr_skyclip']
    blend_layer(img, lay.astype(np.uint8), (78, 68, 64), 0.20)
    # dusk flicker: the glow breathes a touch; the burned village's embers pulse faintly on the horizon
    fl = 0.010 * (math.sin(t * 2 * math.pi * 0.43) + 0.6 * math.sin(t * 2 * math.pi * 1.13 + 1.0) + 0.3 * math.sin(t * 2 * math.pi * 2.9))
    img *= (1 + fl * M['tr_sky'])[..., None]
    if 'tr_glow' not in M:
        g = np.exp(-(((XX - 488) / 85) ** 2 + ((YY - 240) / 9) ** 2)).astype(np.float32)
        M['tr_glow'] = up(g)
    ga = 0.07 + 0.035 * math.sin(t * 2 * math.pi * 0.9) + 0.02 * math.sin(t * 2 * math.pi * 2.3 + 2)
    img += (np.array((236, 120, 62), np.float32) - img) * (M['tr_glow'] * ga)[..., None]
    fly_birds(img, t, M['tr_birds'], (46, 34, 30), 0.92)
    return img


# ================================================================ comic_zones: the zone, then the graves
def setup_zones():
    bgr = read_src('mg_zone_crowd_r1.jpg')
    IMG['zn'] = to2x(bgr)
    sm = bgr[..., ::-1].astype(np.float32)
    L = lum(sm)
    yel = (sm[..., 0] > sm[..., 2] + 15) & (L > 160) & (YY < 300)
    M['zn_haze'] = up(soft(yel, 0, 3) * 0.7 + np.clip((360 - YY) / 220, 0, 1) * 0.3)
    M['zn_shim'] = up(soft(poly([(560, 235), (900, 235), (900, 350), (560, 350)]), 0, 18))
    dk = L < 66
    dk = cv2.morphologyEx(dk.astype(np.uint8), cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (13, 13))) > 0
    M['zn_sway'] = [
        # thatch fringes (the ragged eaves; the bottom edge moves, the roof does not)
        (up(soft(poly([(30, 290), (470, 235), (480, 440), (30, 470)]), 0, 6) * np.clip((YY - 280) / 140, 0, 1)), 1.15, 0.33, 0.4),
        (up(soft(poly([(830, 300), (1110, 305), (1110, 410), (840, 400)]), 0, 6) * np.clip((YY - 300) / 90, 0, 1)), 1.0, 0.29, 2.1),
        (up(soft(dk & poly([(0, 40), (330, 40), (340, 350), (0, 420)]), 4, 4) * np.clip((430 - YY) / 360, 0.1, 1)), 2.0, 0.20, 1.0),
        (up(soft((L < 70) & poly([(0, 480), (300, 520), (400, 640), (380, 768), (0, 768)]), 4, 4) * np.clip((768 - YY) / 280, 0.1, 1)), 1.8, 0.18, 3.0),
        (up(soft((L < 70) & poly([(400, 662), (560, 662), (560, 768), (400, 768)]), 3, 3) * np.clip((768 - YY) / 110, 0, 1)), 1.5, 0.25, 4.2),
        (up(soft((L < 70) & poly([(1150, 632), (1376, 632), (1376, 768), (1150, 768)]), 3, 3) * np.clip((768 - YY) / 140, 0, 1)), 1.6, 0.22, 5.1),
    ]
    # the carabao's ears
    M['ear_r'] = up(soft(poly([(1198, 474), (1215, 467), (1238, 475), (1229, 489), (1204, 487)]), 2, 2.2))
    M['ear_l'] = up(soft(poly([(1158, 469), (1140, 467), (1128, 480), (1145, 487), (1159, 484)]), 2, 2.2))
    M['zn_motes'] = [np.random.default_rng(300 + i).random(6) for i in range(34)]
    M['zn_lane'] = up(soft(poly([(520, 330), (880, 330), (980, 650), (480, 650)]), 0, 30))
    M['zn_hz1'] = tile_noise(SH // 4, SW // 2, 22, 5, aniso=3.0)
    # ---- graves
    bgr = read_src('mg_graves_hill_r1.jpg')
    clean, birds, km = birds_out(bgr, poly([(760, 90), (980, 90), (980, 185), (760, 185)]), 28)
    M['gv_birdmask'] = km
    IMG['gv'] = to2x(clean)
    sm = clean[..., ::-1].astype(np.float32)
    L = lum(sm)
    far = np.clip((560 - YY) / 330, 0, 1) ** 1.2
    valley = soft(poly([(0, 170), (860, 200), (900, 300), (700, 420), (0, 470)]), 0, 40)
    woman = soft(poly([(225, 305), (375, 305), (380, 735), (220, 735)]), 0, 14)
    prof = np.clip(0.55 * far + 0.65 * valley, 0, 1) * (1 - 0.75 * woman) + 0.06
    M['gv_mist'] = up(prof)
    M['gv_t1'] = tile_noise(SH // 4, SW // 2, 34, 11, aniso=4.0)
    M['gv_t2'] = tile_noise(SH // 4, SW // 2, 14, 12, aniso=3.0)
    fl = (L > 172) & poly([(520, 530), (790, 530), (790, 648), (520, 648)])
    M['gv_flowers'] = up(soft(fl, 3, 2))
    g = np.exp(-(((XX - 1130) / 420) ** 2 + ((YY - 60) / 260) ** 2)).astype(np.float32)
    M['gv_light'] = up(g)
    r = np.random.default_rng(82)
    M['gv_birds'] = [(x, y, max(10.0, wdt * 1.15), 10 + r.uniform(-3, 4), -2.5 + r.uniform(-1.5, 1), r.uniform(2.4, 3.2),
                      r.uniform(0, 6.3), r.uniform(0.1, 0.5)) for (x, y, wdt) in birds]
    print(f'zones: {len(birds)} graves birds found', flush=True)


def fx_zone(img, t):
    img = sway(img, M['zn_sway'], t)
    # the carabao's ears: two quick flicks of the right ear, one of the left
    def flick(t0, d, a):
        u = (t - t0) / d
        if u <= 0 or u >= 1:
            return 0.0
        return a * math.sin(math.pi * u) * (1 - 0.35 * u) + a * 0.25 * math.sin(2 * math.pi * u)
    img = local_rot(img, (1201, 479), flick(1.55, 0.36, -0.20) + flick(3.85, 0.30, -0.13), M['ear_r'], (1180, 450, 1260, 505))
    img = local_rot(img, (1157, 477), flick(2.75, 0.34, 0.18), M['ear_l'], (1112, 450, 1172, 500))
    # heat shimmer down the far lane
    ms = M['zn_shim']
    ys, xs = np.nonzero(ms > 0.02)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    my, mx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx = 0.45 * K2 * np.sin(my * 0.07 / K2 + t * 4.7) * np.sin(mx * 0.012 / K2 + t * 1.1)
    dy = 0.25 * K2 * np.sin(mx * 0.035 / K2 + t * 3.6)
    m = ms[y0:y1, x0:x1]
    img[y0:y1, x0:x1] = cv2.remap(img, mx + dx * m, my + dy * m, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # haze drifting over the sky and the stockade
    hz = scroll(M['zn_hz1'], t * 7.0 / 2, 0)
    hz = cv2.resize(hz, (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)
    a = np.clip((hz - 0.35) / 0.5, 0, 1) * M['zn_haze'] * 0.16
    img += (np.array((236, 228, 184), np.float32) - img) * a[..., None]
    # dust motes in the lane light
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for u in M['zn_motes']:
        x = 500 + u[0] * 440 + 22 * math.sin(t * (0.2 + u[1] * 0.2) + u[2] * 6) + t * (3 + 5 * u[3])
        y = 330 + u[4] * 300 + 16 * math.sin(t * (0.17 + u[5] * 0.15) + u[0] * 9) - t * (2 + 3 * u[5])
        tw = 0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * (1.1 + u[1] * 1.7) + u[3] * 7))
        cv2.circle(lay, (int(x * K2 * 4), int(y * K2 * 4)), int((0.7 + 0.9 * u[2]) * K2 * 4), int(255 * tw), -1, cv2.LINE_AA, 2)
    lay = (cv2.GaussianBlur(lay, (0, 0), 0.8).astype(np.float32) * M['zn_lane']).astype(np.uint8)
    blend_layer(img, lay, (250, 240, 214), 0.55)
    return img


def fx_graves(img, t):
    tl = t - S_SLIDE[0]                      # panel-local time (it arrives with the slide)
    # flowers tremble
    img = sway(img, [(M['gv_flowers'], 0.55, 1.15, 0.3), (M['gv_flowers'], 0.3, 2.7, 1.9)], t)
    # mist banks drifting right across the hill (two scales, two speeds)
    a1 = cv2.resize(scroll(M['gv_t1'], tl * 9.0 / 2 + 40), (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)
    a2 = cv2.resize(scroll(M['gv_t2'], tl * 17.0 / 2 + 90, tl * 0.6 / 4), (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)
    a = (np.clip((a1 - 0.30) / 0.55, 0, 1) * 0.34 + np.clip((a2 - 0.40) / 0.45, 0, 1) * 0.16) * M['gv_mist']
    img += (np.array((214, 221, 219), np.float32) - img) * a[..., None]
    # the dawn light slowly lifting (top right most), a touch warmer
    u = ease(tl / max(1.0, DUR - S_SLIDE[0]))
    g = 1 + (0.012 + 0.05 * M['gv_light']) * u
    img *= g[..., None]
    img[..., 0] += 3.0 * u * M['gv_light']
    fly_birds(img, tl + 0.5, M['gv_birds'], (58, 62, 64), 0.85)
    return img


# ================================================================ timelines
if PIECE == 'otis':
    T_HAVE = nt('Have', 21.5)
    WORDS = [('HAVE', 'Have'), ('BURIED', 'buried'), ('SOME', 'some'), ('500', '500'), ('OF', 'of'), ('THEIR', 'their'),
             ('DEAD.', 'dead')]
    WT = []
    a = 21.5
    for disp, key in WORDS:
        tt = nt(key, a)
        WT.append((disp, tt))
        a = tt + NAR0 + 0.01
    LINES = [[0, 1, 2, 3], [4, 5, 6]]
    S_SLIDE = (99.0, 1.0)
else:
    T_AND = nt('and', 41.7)                  # "and disease spread."
    S_SLIDE = (T_AND - 0.12, 0.72)           # the page slides zone > graves
WIPE = (0.0, 0.38)
CAPS_OUT = (DUR - 0.30, 0.28)


def cam_otis(t):
    u = clamp(t / DUR)
    u = 0.4 * u + 0.6 * ease(u)
    z = 1.045 + 0.085 * u
    cx = 610 + (805 - 610) * u
    cy = 432 + (366 - 432) * u
    return z, cx, cy


def crop_of(z, cx, cy):
    cw, ch = SW / z, SH / z
    cx = clamp(cx, cw / 2, SW - cw / 2)
    cy = clamp(cy, ch / 2, SH - ch / 2)
    return cx - cw / 2, cy - ch / 2, cw, ch


def cam_zone(t):
    u = ease(t / (S_SLIDE[0] + S_SLIDE[1]))
    return 1.02 + 0.06 * u, 688 + (705 - 688) * u, 384 + (430 - 384) * u


def cam_graves(t):
    u = clamp((t - S_SLIDE[0]) / (DUR - S_SLIDE[0]))
    u = 0.5 * u + 0.5 * ease(u)
    return 1.0 + 0.065 * u, 688 + (560 - 688) * u, 384 + (520 - 384) * u


# ================================================================ captions
CAP = {}


def build_caps():
    if PIECE == 'otis':
        f = fnt('SpecialElite.ttf', 53)
        fl = fnt('Inter-800-full.ttf', 24)
        pad_x, pad_y, lh = 30, 22, 67
        sp = f.getlength(' ')
        lw = [sum(f.getlength(WT[i][0]) for i in l) + sp * (len(l) - 1) for l in LINES]
        bw, bh = int(max(lw) + 2 * pad_x), int(len(LINES) * lh + 2 * pad_y - 6)
        x0, y0 = 1828 - bw, 1000 - bh
        im = Image.new('RGBA', (bw + 12, bh + 12), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((9, 9, bw + 8, bh + 8), fill=(10, 10, 10, 150))
        d.rectangle((0, 0, bw, bh), fill=(244, 239, 228, 255), outline=INK + (255,), width=3)
        items = []
        for li, l in enumerate(LINES):
            x = pad_x
            for i in l:
                wd, tw_ = WT[i]
                ww = f.getlength(wd)
                wi = Image.new('RGBA', (int(ww + 8), lh + 10), (0, 0, 0, 0))
                ImageDraw.Draw(wi).text((2, 4), wd, font=f, fill=INK + (255,))
                items.append((tw_, np.asarray(wi).astype(np.float32), int(x0 + x - 2), int(y0 + pad_y + li * lh - 4)))
                x += ww + sp
        txt = '\u2014 GEN. OTIS TO WASHINGTON, FEB. 1899'
        tw = int(fl.getlength(txt))
        li_ = Image.new('RGBA', (tw + 24, 38), INK + (255,))
        ImageDraw.Draw(li_).text((12, 5), txt, font=fl, fill=(244, 239, 228, 255))
        lab = (np.asarray(li_).astype(np.float32), x0 + 14, y0 - 32)
        CAP['box'] = dict(t=WT[0][1] - 0.08, box=np.asarray(im).astype(np.float32), at=(x0, y0), items=items, lab=lab)
    else:
        f = fnt('SpecialElite.ttf', 33)
        txt = 'BATANGAS, 1902'
        tw = int(f.getlength(txt))
        bw, bh = tw + 32, 52
        im = Image.new('RGBA', (bw + 9, bh + 9), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rectangle((6, 6, bw + 5, bh + 5), fill=(10, 10, 10, 150))
        d.rectangle((0, 0, bw, bh), fill=(244, 239, 228, 255), outline=INK + (255,), width=3)
        d.text((16, 9), txt, font=f, fill=INK + (255,))
        CAP['date'] = np.asarray(im).astype(np.float32)


def draw_caps(fr, t, panel_x0=0.0):
    gone = 1 - ease((t - CAPS_OUT[0]) / CAPS_OUT[1])
    if PIECE == 'otis':
        b = CAP['box']
        if t < b['t'] or gone <= 0:
            return
        u = ease((t - b['t']) / 0.16)
        sc = 0.94 + 0.06 * u
        bh, bw = b['box'].shape[:2]
        x0, y0 = b['at']
        px, py = x0 + bw - 12, y0 + bh - 12
        paste(fr, b['box'], int(px + (x0 - px) * sc), int(py + (y0 - py) * sc), u * gone, sc)
        la, lx, ly = b['lab']
        paste(fr, la, lx, ly, ease((t - b['t'] - 0.05) / 0.2) * gone)
        for (tw, im, x, y) in b['items']:
            if t >= tw - 0.02:
                paste(fr, im, x, y, ease((t - tw + 0.02) / 0.07) * gone)
    else:
        u = ease((t - 0.42) / 0.22)
        if u > 0:
            paste(fr, CAP['date'], int(round(panel_x0 + 30)), int(round(PY + 30)), u)


# ================================================================ frame
def frame(t, fi=0):
    fr = wc.page_bg()
    clip = None
    if t < WIPE[1] + 0.05:
        e = ease5((t - WIPE[0]) / WIPE[1]) * (W + H * 0.35 + 80) - 40
        clip = lambda xx, yy, e=e: np.clip((e - (xx + yy * 0.35)) / 6, 0, 1)
    if PIECE == 'otis':
        put_panel(fr, fx_otis(IMG['tr'].copy(), t), crop_of(*cam_otis(t)), (PX, PY, PW, PH), clip)
        draw_caps(fr, t)
    else:
        cx = ease5((t - S_SLIDE[0]) / S_SLIDE[1])
        x_zone = PX - cx * (PW + GUT)
        if cx < 1:
            put_panel(fr, fx_zone(IMG['zn'].copy(), t), crop_of(*cam_zone(t)), (x_zone, PY, PW, PH), clip)
            draw_caps(fr, t, x_zone)
        if cx > 0:
            put_panel(fr, fx_graves(IMG['gv'].copy(), t), crop_of(*cam_graves(t)), (x_zone + PW + GUT, PY, PW, PH))
    g = wc._PAGE['grain'][(fi // 2 * 7 + 3) % 9]
    fr += g[..., None] * 3.2
    return np.clip(fr, 0, 255).astype(np.uint8)


# ================================================================ audio
AMB_LUFS = -37.5


def norm(x):
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)


def loop_dec(name, ss, n):
    x = dec(os.path.join(SFX, name + '.wav'), ss, n / SR + 0.1)[:n]
    if len(x) < n:
        x = np.concatenate([x, np.zeros((n - len(x), 2), np.float32)])
    return x


def outdoor(x, g=(0.2, 0.12)):
    y = x.copy()
    for d, gg in zip((0.041, 0.067), g):
        k = int(d * SR)
        y[k:] += x[:-k][:, ::-1] * gg
    return y


def place(amb, spot, t0, gain):
    k = int(round(t0 * SR))
    m = min(len(spot), len(amb) - k)
    if m > 0:
        amb[k:k + m] += spot[:m] * gain


def build_audio():
    n = int(round(DUR * SR))
    nar = dec(os.path.join(AUDIO, CH + '.wav'), NAR0, NAR1 - NAR0)
    voice = np.zeros((n, 2), np.float32)
    voice[:min(n, len(nar))] += nar[:n]
    if PIECE == 'otis':
        wind = norm(lp(loop_dec('open_wind_loop', 4.0, n), 5200).astype(np.float32))
        emb = norm(lp(loop_dec('embers_smoulder_loop', 7.0, n), 4500).astype(np.float32))
        amb = wind * db(-40) + emb * db(-49)
        crow = dec(os.path.join(SFX, 'crow_far_spot.wav'), 0.0, 2.2)          # the first two caws only
        crow = outdoor(lp(crow, 3200).astype(np.float32), (0.25, 0.15))
        crow *= np.clip((2.2 * SR - np.arange(len(crow))) / (0.3 * SR), 0, 1)[:, None]
        place(amb, crow / (np.max(np.abs(crow)) + 1e-9), 0.30, db(-38))
        sh = dec(os.path.join(SFX, 'shovel_earth_spot.wav'), 0.35, 1.2)
        sh = outdoor(lp(sh, 2600).astype(np.float32))
        sh /= np.max(np.abs(sh)) + 1e-9
        place(amb, sh, 2.55, db(-44))                                          # under "500" (a long word), very low
        place(amb, sh, SLOT - 0.05, db(-41))                                   # in the hold after "dead."
    else:
        e_z = env(n, [(0, -1), (S_SLIDE[0], -1), (S_SLIDE[0] + S_SLIDE[1] + 0.25, -90), (DUR, -90)])
        e_g = env(n, [(0, -90), (S_SLIDE[0] - 0.05, -90), (S_SLIDE[0] + S_SLIDE[1] + 0.35, 0), (DUR, 0)])
        mur = norm(lp(loop_dec('zone_dusk_loop', 3.0, n), 6000).astype(np.float32))
        crowd = norm(lp(loop_dec('crowd_guarded_town_loop', 9.0, n), 4500).astype(np.float32))
        cic = norm(lp(loop_dec('paddy_cicadas_loop', 11.0, n), 5500).astype(np.float32))
        zone = mur * db(-40) + crowd * db(-48) + cic * db(-52)
        cough = dec(os.path.join(SFX, 'cough_spot.wav'), 1.0, 0.7)
        cough = outdoor(lp(cough, 2800).astype(np.float32), (0.3, 0.18))
        cough *= np.clip((0.7 * SR - np.arange(len(cough))) / (0.12 * SR), 0, 1)[:, None]
        place(zone, cough / (np.max(np.abs(cough)) + 1e-9), 2.35, db(-36))
        wind = norm(lp(loop_dec('open_wind_loop', 12.0, n), 4800).astype(np.float32))
        brd = norm(lp(loop_dec('dawn_birds_loop', 6.0, n), 4200).astype(np.float32))
        gr = wind * db(-37) + outdoor(brd) * db(-49)
        amb = zone * e_z + gr * e_g
    fade = np.clip(np.arange(n) / (0.15 * SR), 0, 1)[:, None] * np.clip((n - np.arange(n)) / (0.12 * SR), 0, 1)[:, None]
    amb = (amb * fade).astype(np.float32)
    amb *= db(AMB_LUFS - wc.loud(amb))          # the water-cure bed sat at -36.6 LUFS; these sit a touch under it
    return (voice + amb).astype(np.float32), amb, voice


# ================================================================ render
def stills_list():
    if PIECE == 'otis':
        return [(0.2, 'wipe in'), (0.9, 'trench, smoke'), (1.25, 'box pops: HAVE'), (2.0, 'BURIED SOME'),
                (2.6, '500'), (3.25, 'OF THEIR'), (3.6, 'DEAD.'), (SLOT - 0.04, 'slot end (4.09)'), (DUR - 0.36, 'hold'),
                (DUR - 0.10, 'end')]
    s0, sd = S_SLIDE
    return [(0.2, 'wipe in'), (0.8, '"Inside" + dateline'), (1.6, 'ear flick'), (2.4, 'crowded / cough'),
            (3.9, '"too little food"'), (s0 + sd * 0.45, 'slide zone > graves'), (s0 + sd + 0.1, 'graves lands'),
            (SLOT - 0.04, 'slot end (5.99)'), (DUR - 0.6, 'hold'), (DUR - 0.10, 'end')]


def init():
    (setup_otis if PIECE == 'otis' else setup_zones)()
    build_caps()
    wc.page_bg()


def main():
    init()
    print(f'{NAME}: DUR {DUR:.3f} (slot {SLOT:.3f} + hold {HOLD:.2f}), cut {CUT0:.3f}', flush=True)
    if PIECE == 'otis':
        print('  words: ' + ', '.join(f'{w} {t:.3f}' for w, t in WT), flush=True)
    else:
        print(f'  slide {S_SLIDE}', flush=True)
    if '--masks' in sys.argv:
        for k, v in M.items():
            if isinstance(v, np.ndarray) and v.ndim == 2 and v.shape[0] in (SH, SH * K2) and v.dtype != np.uint8 or k.endswith('birdmask'):
                a = v if v.shape[0] == SH else v[::2, ::2]
                cv2.imwrite(os.path.join(BUILD, f'mask_{k}.jpg'), (np.clip(a.astype(np.float32) / (255 if a.dtype == np.uint8 else 1), 0, 1) * 255).astype(np.uint8))
            elif isinstance(v, list) and v and isinstance(v[0], tuple) and isinstance(v[0][0], np.ndarray):
                s = sum(r[0] for r in v)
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
    silent = os.path.join(BUILD, NAME + '_silent.mp4')
    if '--audio' not in sys.argv or not os.path.exists(silent):        # --audio: re-mix only, reuse the rendered picture
        pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                               '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent],
                              stdin=subprocess.PIPE)
        for i in range(nf):
            pr.stdin.write(frame(i / FPS, i).tobytes())
            if i % 24 == 0:
                print(f'  frame {i}/{nf}  {time.time() - t0:.0f} s', flush=True)
        pr.stdin.close()
        pr.wait()
    mix, amb, voice = build_audio()
    mp = os.path.join(BUILD, NAME + '_mix.wav')
    wav_write(mp, mix)
    wav_write(os.path.join(OUT, NAME + '_amb.wav'), amb)
    out = os.path.join(OUT, NAME + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', mp, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-ar', '48000', '-shortest', out], check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out, '-vf', 'scale=1280:720:flags=lanczos', '-c:v', 'libx264', '-crf', '23',
                    '-preset', 'slow', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '112k', '-movflags', '+faststart',
                    os.path.join(OUT, NAME + '_phone.mp4')], check=True)
    ps, ls = [], []
    for t, l in st:
        p = os.path.join(OUT, f'{NAME}_{t:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', out, '-frames:v', '1', p], check=True)
        ps.append(p)
        ls.append(f'{t:.2f}s  {l}')
    contact(ps, ls, os.path.join(OUT, NAME + '_contact.jpg'))
    la, lv = wc.loud(amb), wc.loud(voice)
    msg = (f'{NAME}\t{DUR:.2f} s (slot {SLOT:.3f} + hold {HOLD:.2f})\tcut {CUT0:.3f}-{CUT0 + SLOT:.3f}\tvoice {lv} LUFS, amb {la} LUFS\t'
           f'render {time.time() - t0:.0f} s -> {out}')
    print(msg, flush=True)
    open(os.path.join(EP3, 'build', 'v2', 'desk_log.txt'), 'a', encoding='utf-8').write(msg + '\n')


if __name__ == '__main__':
    main()
