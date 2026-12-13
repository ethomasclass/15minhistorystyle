"""Comic: Péralte (ch 11), Dec 7, 2026. Five Flow comic panels in the series sprite style, ported from Ep 3's
pv2_comic_watercure (the ink page, cream-bordered panels, halftone grain, caption boxes typed on the narrator's words).
Ellis's rule: tasteful, shadows and aftermath only. No body, no weapon aimed at anyone, no gore. Supersedes the old
code-drawn tools/comic_peralte.py (left alone).

Covers ch11 narration 23.90 -> 41.72 ("In the fall of 1919 ... the fight against the occupation.") + a 0.8 s tail, with a
deliberate 1.2 s breath (ambience only) after "shot him.": the narration is split between "him." and "The" and everything
after is shifted +1.2 s. Piece clock t: narration n < SPLIT -> t = n - 23.90; n >= SPLIT -> t = n - 23.90 + 1.2.

  * a dark ink-grey comic page; the panels sit on it with thin cream borders and 64 px gutters. P1 wipes in, then:
      P1 night camp (0 -> "shot him.") with the dateline box top-left typed on "In the fall ..."
      P1 dissolves into P2 (same framing, grey pre-dawn: fire out, ash ring, one smoke thread, a tin cup) inside the breath
      page pan to P3 (the empty door, the camera's shadow) just before "The Marines tied", box "The next day."
      page pan to P4 (townspeople at the handbills) just before "and spread"
      page pan to P5 (villagers on the ridge at sunrise) just before "Haitians"; P5 grows to full bleed, then the last box
      types on the narrator's own words "a symbol of the fight against the occupation."; captions clear in the last 0.3 s
    caption boxes ride with their panel during the pans
  * every panel has a slow eased push, and living motion layered as masked overlays:
      P1 fire flicker + glow breathing + sparks rising, mist drifting in the low band, stars twinkling, foliage sway, the two
         silhouettes creeping ~1.5 px toward the fire
      P2 a soft smoke thread rising and wavering from the ash, a faint ember pulse, the mist drifting, the last stars fading,
         the same foliage sway (one displacement for P1 and P2, so the dissolve never ghosts)
      P3 dust motes in the sun, low dust blowing across the yard, the left pigeon bobbing, the right one flying off on
         "photographed", a heat shimmer on the ground, the crowd shadows breathing, the palms swaying
      P4 palms and banana leaves swaying, the dog breathing, a handbill corner lifting in the breeze, dust motes in the street
      P5 clouds drifting, mist moving in the valleys, the painted birds (inpainted out) flying as live flat birds, the grass
         and the foreground leaves swaying, the sun glow slowly brightening
    every particle system is pre-seeded random births (no loop); sways are sums of incommensurate sines
  * sound: the narration (split, +1.2 s breath), raw; the comic's own ambience bed, no music: night crickets low-passed,
    far wind and the smoulder's faint crackle under P1; in the breath / P2 the crickets thin out to near silence and a few
    pre-dawn birds come in; the far town (roosters, low murmur) under P3 / P4 with the pigeon's wings on its take-off;
    dawn birds and wind on the ridge under P5. The ambience is written alone as comic_peralte_amb.wav (~ -36 LUFS)

  python -X utf8 pv4_comic_peralte.py            render -> C:/15minhistory_renders/ep4/renders/2d/comic/
  python -X utf8 pv4_comic_peralte.py --stills   stills only (build/v2/comic_peralte/)
  python -X utf8 pv4_comic_peralte.py --at 3.2   single stills
  python -X utf8 pv4_comic_peralte.py --masks    mask previews (build/v2/comic_peralte/)
"""
import os, sys, json, math, time, subprocess
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
EP4 = os.path.abspath(os.path.join(HERE, '..'))
PROJ = os.path.abspath(os.path.join(EP4, '..'))
SRC = os.path.join(EP4, 'flow', 'in', 'comic_peralte')
AUDIO = os.path.join(EP4, 'public', 'audio')
SFX3 = os.path.join(PROJ, 'ep3', 'sfx')
SFX2 = os.path.join(PROJ, 'ep2', 'sfx')
FONTDIR = os.path.abspath(os.path.join(PROJ, '..', 'Hawaii_Samples', 'fonts'))
OUT = 'C:/15minhistory_renders/ep4/renders/2d/comic'
BUILD = os.path.join(EP4, 'build', 'v2', 'comic_peralte')
NAME = 'comic_peralte'
assert not OUT.upper().startswith('D:') and not BUILD.upper().startswith('D:')
os.makedirs(BUILD, exist_ok=True)

W, H, FPS = 1920, 1080, 24
SW, SH = 1376, 768                 # panel coordinates (src px); the Flow JPGs (2752x1536) are the 2x working images
K2 = 2

PAGE = np.array((34, 33, 31), np.float32)
CREAM = np.array((238, 230, 212), np.float32)
INK = (22, 20, 18)
PW = 1800                          # panel width on the page
PH = PW * SH / SW
PX, PY = (W - PW) / 2, (H - PH) / 2
GUT = 64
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
NARF = 'ch11_peralte'
NW = json.load(open(os.path.join(AUDIO, NARF + '.words.json'), encoding='utf-8'))['words']


def nw(word, after):
    """the narration word (dict) starting with `word` at or after narration time `after`"""
    for w in NW:
        if w['s'] >= after - 1e-6 and w['w'].strip('".,"').lower().startswith(word.lower()):
            return w
    raise KeyError(word)


W_IN = nw('In', 24.0)                       # "In the fall of 1919"
W_HIM = nw('him', nw('shot', 28.0)['s'])    # "shot him."
W_THE = nw('The', W_HIM['e'])               # "The Marines tied"
NAR0 = W_IN['s'] - 0.50                     # 23.90
SPLIT = 0.5 * (W_HIM['e'] + W_THE['s'])     # the cut between "him." and "The"
BREATH = 1.2
W_LAST = nw('occupation', 40.5)
NAR1 = W_LAST['e']                          # 41.72


def pt(n):
    """narration time -> piece clock"""
    return n - NAR0 + (BREATH if n >= SPLIT else 0.0)


def nt(word, after):
    return pt(nw(word, after)['s'])


DUR = round(pt(NAR1) + 0.80, 2)             # ~19.82
T_IN = pt(W_IN['s'])
T_SHOT = nt('shot', 28.0)
T_HIM_E = pt(W_HIM['e'])
T_BR0, T_BR1 = pt(SPLIT - 1e-6), pt(SPLIT)  # the breath, piece clock
T_THE = pt(W_THE['s'])
T_PHOTO = nt('photographed', 31.0)
T_AND = nt('and', nw('photographed', 31.0)['e'])   # "and spread"
T_HAIT = nt('Haitians', 35.0)
W_SYM = nw('a', nw('him', 39.0)['e'])        # "a symbol" (after "made him")
T_SYM = pt(W_SYM['s'])

# ---------------------------------------------------------------- the page timeline
# strip slots: 0 P1 (P2 dissolves in over it), 1 P3, 2 P4, 3 P5
WIPE = (0.0, 0.38)
DISS = (T_HIM_E + 0.04, 0.70)                  # P1 > P2, inside the breath
SLIDES = [(T_THE - 0.39, 0.50), (T_AND - 0.33, 0.55), (T_HAIT - 0.42, 0.55)]
FULL = (T_HAIT + 1.35, 0.90)                 # P5 grows to full bleed before the last box
CAPS_OUT = (DUR - 0.32, 0.30)
ZF = max(W / PW, H / PH) * 1.004


def cam(t):
    x = 0.0
    for i, (t0, d) in enumerate(SLIDES):
        if t < t0:
            break
        x = i + ease5((t - t0) / d)
    return x


S1, S2, S3 = [s[0] for s in SLIDES]
KB = {
    'p12': (0.0, S1 + 0.5, 1.02, 1.10, (690, 505)),
    'p3': (S1, S2 + 0.55, 1.02, 1.08, (700, 330)),
    'p4': (S2, S3 + 0.55, 1.015, 1.06, (700, 360)),
    'p5': (S3, DUR, 1.0, 1.06, (820, 330)),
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
NAMES = {'p1': 'cp_panel1_camp_r1.jpg', 'p2': 'cp_panel2_ashes_r1.jpg', 'p3': 'cp_panel3_door_r1.jpg',
         'p4': 'cp_panel4_handbills_r1.jpg', 'p5': 'cp_panel5_dawn_r1.jpg'}
IMG = {}
M = {}
B = {}


def read2x(n):
    im = cv2.imread(os.path.join(SRC, n), cv2.IMREAD_COLOR)
    assert im.shape[:2] == (SH * K2, SW * K2), (n, im.shape)
    return im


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


def fpoly(pts, blur=20):
    """a feathered polygon weight"""
    return soft(poly_mask(pts), 0, blur)


def up(m):
    return cv2.resize(m.astype(np.float32), (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)


def gauss_ell(cx, cy, sx, sy):
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)
    return np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2))


def find_stars(L, region, moon=None):
    bl = cv2.GaussianBlur(L, (0, 0), 3)
    m = (L > bl + 55) & (L > 110) & region
    n, lab, st, cen = cv2.connectedComponentsWithStats(m.astype(np.uint8), 8)
    out = []
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] <= 12:
            x, y = cen[i]
            if moon is not None and math.hypot(x - moon[0], y - moon[1]) < 28:
                continue
            out.append((float(x), float(y)))
    return out


def birds_out(bgr2, region, thr, maxpx=40):
    """painted birds in a sky region (dark specks vs the row median, src px): inpaint them at 2x, return centroids"""
    sm = cv2.resize(bgr2, (SW, SH), interpolation=cv2.INTER_AREA)
    L = lum(sm[..., ::-1].astype(np.float32))
    bl = cv2.GaussianBlur(L, (0, 0), 4)
    m = (L < bl - thr) & region
    md = cv2.dilate(m.astype(np.uint8), np.ones((3, 3), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(md, 8)
    keep = np.zeros_like(m)
    out = []
    for i in range(1, n):
        comp = lab == i
        if 3 <= int(np.sum(m & comp)) <= maxpx:
            keep |= comp
            out.append((float(cen[i][0]), float(cen[i][1]), float(st[i, cv2.CC_STAT_WIDTH])))
    km = cv2.resize(cv2.dilate(keep.astype(np.uint8) * 255, np.ones((3, 3), np.uint8)), (SW * K2, SH * K2),
                    interpolation=cv2.INTER_NEAREST)
    km = cv2.dilate(km, np.ones((5, 5), np.uint8))
    clean = cv2.inpaint(bgr2, km, 6, cv2.INPAINT_TELEA)
    return clean, out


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


def setup():
    raw = {k: read2x(n) for k, n in NAMES.items()}
    # P5: the painted birds come out (they fly live instead)
    sky5 = poly_mask([(560, 120), (1150, 120), (1150, 275), (560, 275)])
    raw['p5'], M['p5_birds'] = birds_out(raw['p5'], sky5, 40)
    # P3: the right pigeon comes out of a clean copy (it flies off)
    sm3 = cv2.resize(raw['p3'], (SW, SH), interpolation=cv2.INTER_AREA)
    L3 = lum(sm3[..., ::-1].astype(np.float32))
    pg = (L3 < 170) & poly_mask([(733, 20), (770, 20), (770, 56), (733, 56)])
    pg = cv2.dilate(pg.astype(np.uint8) * 255, np.ones((3, 3), np.uint8))
    M['p3_pigeon_px'] = sm3[..., ::-1][pg > 0].mean(axis=0) if np.any(pg) else np.array((110, 106, 110))
    km = cv2.dilate(cv2.resize(pg, (SW * K2, SH * K2), interpolation=cv2.INTER_NEAREST), np.ones((7, 7), np.uint8))
    IMG['p3_clean'] = cv2.inpaint(raw['p3'], km, 7, cv2.INPAINT_TELEA)[..., ::-1].astype(np.float32)
    M['p3_pigeon'] = soft(km > 0, 0, 1.5)
    for k, v in raw.items():
        IMG[k] = v[..., ::-1].astype(np.float32)
    sm = {k: cv2.resize(v, (SW, SH), interpolation=cv2.INTER_AREA).astype(np.float32) for k, v in IMG.items()
          if k in NAMES}
    L = {k: lum(v) for k, v in sm.items()}
    yy, xx = np.mgrid[0:SH, 0:SW].astype(np.float32)

    # ---- P1 / P2 (one framing)
    sil = poly_mask([(803, 768), (803, 540), (833, 510), (876, 512), (908, 535), (940, 590), (1012, 566), (1025, 482),
                     (1063, 470), (1095, 502), (1132, 566), (1207, 641), (1230, 768)])
    M['p1_sil'] = up(soft(sil, 3, 2.5))
    dark12 = (L['p1'] < 48) & (L['p2'] < 70)
    tipsL = np.clip((560 - yy) / 380, 0.25, 1)
    d12 = soft(dark12, 4, 4)
    M['p12_sway'] = [
        # (weight mask 2x, amplitude src px, freq Hz, phase); polygons feathered so no region has a hard edge
        (up(d12 * fpoly([(0, 20), (350, 20), (400, 300), (320, 560), (0, 560)]) * tipsL), 2.2, 0.19, 0.0),
        (up(d12 * fpoly([(1060, 250), (1376, 250), (1376, 560), (1110, 560)])), 2.0, 0.23, 1.7),
        (up(d12 * fpoly([(0, 590), (790, 620), (790, 768), (0, 768)]) * (1 - soft(sil, 22, 10))
            * np.clip((yy - 560) / 160, 0.3, 1)), 1.6, 0.27, 0.9),
        (up(d12 * fpoly([(1245, 580), (1376, 580), (1376, 768), (1245, 768)])), 1.8, 0.21, 2.6),
        (up(soft((L['p1'] < 70), 3, 4) * fpoly([(890, 90), (1220, 90), (1220, 300), (890, 300)])
            * np.clip((300 - yy) / 200, 0, 1)), 1.4, 0.31, 4.1),
    ]
    # mist: the pale low band behind the clearing
    band = soft(poly_mask([(220, 300), (1300, 300), (1300, 500), (220, 500)]), 0, 28)
    M['p1_mist'] = up(band * soft(np.clip((L['p1'] - 40) / 45, 0, 1), 0, 3) * (1 - soft(sil, 10, 8)))
    M['p2_mist'] = up(band * soft(np.clip((L['p2'] - 55) / 45, 0, 1), 0, 3))
    M['mist_tex'] = tile_noise(SH * K2 // 4, SW * K2 // 4, 22, 5, aniso=0.25)
    M['mist_tex2'] = tile_noise(SH * K2 // 4, SW * K2 // 4, 12, 6, aniso=0.35)
    # fire
    M['p1_flame'] = up(soft((L['p1'] > 135) & poly_mask([(655, 468), (722, 468), (722, 546), (655, 546)]), 2, 1.5))
    M['p1_glow'] = up(gauss_ell(688, 545, 240, 80) * 0.75 + gauss_ell(688, 520, 110, 70) * 0.5)
    M['p2_ember'] = up(gauss_ell(690, 538, 38, 11))
    skyr = poly_mask([(470, 0), (800, 0), (800, 250), (470, 250)])
    M['p1_stars'] = find_stars(L['p1'], skyr, moon=(753, 115))
    bl2 = cv2.GaussianBlur(L['p2'], (0, 0), 3)
    M['p2_stars'] = [(x, y) for x, y in M['p1_stars'] if L['p2'][int(round(y)), int(round(x))] > bl2[int(round(y)), int(round(x))] + 15]
    M['p1_skyblur'] = cv2.GaussianBlur(IMG['p1'], (0, 0), 8)
    M['p2_skyblur'] = cv2.GaussianBlur(IMG['p2'], (0, 0), 8)

    # ---- P3
    crowd = (L['p3'] < 80) & poly_mask([(0, 500), (690, 500), (690, 768), (0, 768)])
    M['p3_sway'] = [
        (up(soft(crowd, 2, 2.5) * np.clip((yy - 500) / 220, 0.3, 1)), 0.9, 0.17, 0.3),
        (up(soft((L['p3'] < 175) & poly_mask([(0, 0), (150, 0), (150, 200), (0, 200)]), 3, 3)
            * np.clip((200 - yy) / 150, 0, 1)), 1.8, 0.22, 1.2),
        (up(soft((L['p3'] < 175) & poly_mask([(1228, 0), (1376, 0), (1376, 230), (1228, 230)]), 3, 3)
            * np.clip((230 - yy) / 170, 0, 1)), 1.8, 0.19, 2.9),
    ]
    M['p3_ground'] = up(soft(poly_mask([(140, 492), (1376, 492), (1376, 560), (140, 560)]), 0, 8))
    M['p3_sunair'] = up(soft(poly_mask([(150, 60), (1230, 60), (1376, 768), (0, 768)]), 0, 40))

    # ---- P4
    roof = poly_mask([(0, 90), (36, 90), (210, 228), (180, 240), (0, 180)]) | poly_mask([(180, 215), (450, 215), (450, 330), (180, 330)])
    palms = (L['p4'] < 195) & poly_mask([(0, 0), (410, 0), (410, 215), (0, 215)]) & ~roof
    p4 = sm['p4']
    green = (p4[..., 1] > p4[..., 2] + 4) & (p4[..., 1] >= p4[..., 0] - 6) & (L['p4'] < 205)
    woman = poly_mask([(405, 235), (560, 235), (600, 768), (340, 768), (360, 420)])
    banana = green & poly_mask([(400, 45), (645, 45), (645, 510), (575, 510), (560, 235), (405, 235)]) & ~woman
    bush = green & poly_mask([(110, 240), (340, 240), (340, 500), (110, 500)]) & ~roof & ~woman
    M['p4_sway'] = [
        (up(soft(palms, 2, 3) * np.clip((205 - yy) / 140, 0, 1) * fpoly([(0, 0), (410, 0), (410, 215), (0, 215)], 12)), 2.0, 0.21, 0.4),
        (up(soft(banana, 3, 4) * np.clip((520 - yy) / 400, 0.15, 1)), 2.4, 0.18, 1.9),
        (up(soft(bush, 3, 4)), 1.4, 0.26, 3.4),
    ]
    M['p4_dog'] = up(gauss_ell(108, 588, 70, 26))
    M['p4_street'] = up(soft(poly_mask([(0, 470), (380, 470), (430, 768), (0, 768)]), 0, 30))

    # ---- P5
    sky = (L['p5'] > 140) & (yy < 275)
    sky = cv2.morphologyEx(sky.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)) > 0
    M['p5_sky'] = up(soft(sky, 0, 2.5) * np.clip((262 - yy) / 40, 0, 1))
    p5 = sm['p5']
    sat = p5.max(axis=2) - p5.min(axis=2)
    mist = (L['p5'] > 150) & (sat < 40) & (yy > 300) & poly_mask([(620, 300), (1376, 300), (1376, 768), (620, 768)])
    M['p5_mist'] = up(soft(mist, 6, 10) * np.clip((yy - 300) / 60, 0, 1))
    vill = poly_mask([(245, 335), (610, 335), (610, 610), (245, 610)])
    fg = (L['p5'] < 150) & (yy > 470) & ~soft(vill, 8, 0).astype(bool)
    fgs = soft(fg, 3, 4)
    M['p5_sway'] = [
        (up(fgs * fpoly([(0, 480), (640, 480), (760, 768), (0, 768)], 24) * np.clip((yy - 470) / 200, 0.3, 1)), 1.4, 0.24, 0.7),
        (up(fgs * fpoly([(1110, 570), (1376, 570), (1376, 768), (1110, 768)], 24)), 1.8, 0.2, 2.2),
        (up(soft((L['p5'] < 140) & ~vill, 3, 4) * fpoly([(0, 170), (200, 170), (240, 470), (0, 470)], 22)
            * np.clip((470 - yy) / 250, 0.2, 1)), 1.6, 0.17, 3.6),
    ]
    M['p5_sun'] = up(gauss_ell(918, 280, 260, 150) * 0.6 + gauss_ell(918, 280, 70, 50) * 0.4)


# ---------------------------------------------------------------- motion layers
def sway(img, regions, t):
    """masked displacement: each region swings a few px, a slow travelling wave across it"""
    h, w = img.shape[:2]
    gs = 8
    gy, gx = np.mgrid[0:h:gs, 0:w:gs].astype(np.float32)
    dx = np.zeros_like(gx)
    dy = np.zeros_like(gx)
    for (wm, amp, f, ph) in regions:
        wv = wm[::gs, ::gs]
        s = (0.72 * np.sin(2 * math.pi * f * t + ph + gy * 0.0016 + gx * 0.0009) +
             0.28 * np.sin(2 * math.pi * f * 2.37 * t + ph * 1.9 + gx * 0.0021))
        dx += wv * s * amp * K2
        dy += wv * np.cos(2 * math.pi * f * 1.31 * t + ph) * amp * 0.35 * K2
    return warp(img, dx, dy, gs)


def warp(img, dx, dy, gs=1):
    h, w = img.shape[:2]
    dx, dy = np.asarray(dx, np.float32), np.asarray(dy, np.float32)
    if not (np.any(np.abs(dx) > 0.05) or np.any(np.abs(dy) > 0.05)):
        return img
    if gs > 1:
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
    x0, y0 = (0, 0) if roi is None else roi
    h, w = layer.shape
    a = layer.astype(np.float32)[..., None] * (op / 255)
    reg = img[y0:y0 + h, x0:x0 + w]
    reg[:] = reg * (1 - a) + np.asarray(col, np.float32) * a


def add_layer(img, layer, col, op=1.0):
    """additive light"""
    img += layer.astype(np.float32)[..., None] * (op / 255) * np.asarray(col, np.float32)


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


def bird(layer, x, y, s, flap, amp=1.0):
    """a small flat bird: two bent wing strokes; the flap moves elbows and tips (amp 0 = gliding)"""
    k = s * 4
    f = math.sin(flap) * amp
    el, tp = -2.6 - 2.4 * f, -1.0 + 4.2 * f
    X, Y = x * 4, y * 4
    pts = np.int32([[X - 13 * k, Y + tp * k], [X - 6 * k, Y + el * k], [X, Y], [X + 6 * k, Y + el * k], [X + 13 * k, Y + tp * k]])
    cv2.polylines(layer, [pts], False, 255, max(1, int(0.9 * k)), cv2.LINE_AA, 2)
    cv2.ellipse(layer, (int(X), int(Y + 0.4 * k)), (max(1, int(2.2 * k)), max(1, int(1.0 * k))), 0, 0, 360, 255, -1,
                cv2.LINE_AA, 2)


def births():
    B['p1_spark'] = Births(11, -2.0, 8.0, 6.0)
    B['p2_smoke'] = Births(21, 3.0, 9.0, 11.0, 0.4)
    B['p3_mote'] = [np.random.default_rng(31 + i).random(6) for i in range(46)]
    B['p3_dust'] = Births(32, 4.0, 11.5, 1.6, 0.5)
    B['p3_peck'] = Births(33, 6.0, 11.5, 0.7, 0.5)
    B['p4_mote'] = [np.random.default_rng(41 + i).random(6) for i in range(34)]
    B['p4_gust'] = Births(42, 8.0, 15.0, 0.45, 0.4)


def flick(t):
    return (0.5 * math.sin(2 * math.pi * 7.3 * t) + 0.3 * math.sin(2 * math.pi * 11.7 * t + 1.1)
            + 0.25 * math.sin(2 * math.pi * 3.1 * t + 2.3) + 0.15 * math.sin(2 * math.pi * 17.9 * t + 0.4))


def mist(img, mask, t, v, col, op):
    q = 4
    a = scroll(M['mist_tex'], v * t * K2 / q, 0)
    b = scroll(M['mist_tex2'], v * 1.7 * t * K2 / q, 0.15 * math.sin(t * 0.4) * K2)
    n = np.clip((0.6 * a + 0.4 * b - 0.42) * 2.4, 0, 1)
    n = cv2.resize(n, (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR) * mask * op
    img += (np.asarray(col, np.float32) - img) * n[..., None]


def stars(img, lst, blur, t, fade=0.0, seed=0):
    lay_b = np.zeros((SH * K2, SW * K2), np.uint8)
    r = np.random.default_rng(seed)
    for i, (x, y) in enumerate(lst):
        f, ph = r.uniform(0.35, 1.1), r.uniform(0, 6.3)
        s = 0.65 * math.sin(2 * math.pi * f * t + ph) + 0.35 * math.sin(2 * math.pi * f * 2.9 * t + ph * 2)
        X, Y = int(x * K2), int(y * K2)
        d = clamp(fade + max(0.0, -s) * 0.75 * (1 - fade))
        if d > 0.02:
            rr = 3 * K2
            reg = img[Y - rr:Y + rr + 1, X - rr:X + rr + 1]
            yy, xx = np.mgrid[-rr:rr + 1, -rr:rr + 1]
            w = np.clip(1 - np.hypot(xx, yy) / rr, 0, 1)[..., None] * d
            if reg.shape[:2] == w.shape[:2]:
                reg[:] = reg * (1 - w) + blur[Y - rr:Y + rr + 1, X - rr:X + rr + 1] * w
        if s > 0 and fade < 0.6:
            cv2.circle(lay_b, (X * 4, Y * 4), int(1.3 * K2 * 4), int(255 * s * (1 - fade)), -1, cv2.LINE_AA, 2)
    add_layer(img, cv2.GaussianBlur(lay_b, (0, 0), 1.2), (120, 120, 110), 0.9)


def fx_p1(img, t):
    fl = flick(t)
    # the flame: flicker in brightness, licks upward (vertical stretch from the base), sideways wobble
    m = M['p1_flame']
    y0, y1, x0, x1 = 462 * K2, 552 * K2, 650 * K2, 728 * K2
    my, mx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    base = 540 * K2
    lift = np.clip((base - my) / (70 * K2), 0, 1)
    dy = -(base - my) * 0.07 * fl * lift
    dx = 1.4 * K2 * np.sin(my * 0.11 / K2 + t * 13.0) * lift + 0.8 * K2 * math.sin(t * 5.1) * lift
    mm = m[y0:y1, x0:x1]
    reg = cv2.remap(img, mx - dx * mm, my - dy * mm, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    img[y0:y1, x0:x1] = reg * (1 + 0.10 * fl * mm[..., None])
    # the glow breathes on the clearing, trunks and leaves
    g = 0.075 + 0.028 * flick(t * 0.37 + 3) + 0.012 * fl
    img += M['p1_glow'][..., None] * g * np.array((255, 132, 52), np.float32)
    # sparks rising
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for tb, u in B['p1_spark'].alive(t, 2.0):
        life = 1.1 + 0.9 * u[0]
        a = t - tb
        if a > life:
            continue
        x = 686 + (u[1] - 0.5) * 18 + 9 * math.sin(a * (2 + 2 * u[2]) + u[3] * 6) * a + (u[4] - 0.4) * 14 * a
        y = 508 - (50 + 70 * u[5]) * a + 8 * a * a
        al = (1 - a / life) ** 1.2 * min(1, a / 0.08) * (0.7 + 0.3 * math.sin(a * 30 + u[6] * 9))
        cv2.circle(lay, (int(x * K2 * 4), int(y * K2 * 4)), int((0.55 + 0.6 * u[7]) * K2 * 4), int(255 * clamp(al)), -1,
                   cv2.LINE_AA, 2)
    add_layer(img, cv2.GaussianBlur(lay, (0, 0), 0.9), (255, 178, 80), 1.0)
    mist(img, M['p1_mist'], t, 7.0, (128, 140, 162), 0.30)
    stars(img, M['p1_stars'], M['p1_skyblur'], t, 0.0, 1)
    return img


def fx_p2(img, t):
    # a faint ember pulse in the ash
    pu = 0.5 + 0.5 * math.sin(2 * math.pi * t / 2.3) * 0.8 + 0.1 * math.sin(t * 5.3)
    img += M['p2_ember'][..., None] * (0.05 + 0.05 * pu) * np.array((255, 110, 50), np.float32)
    # the smoke thread: soft wisps rising, the column wavers with a slow wind (coherent per height)
    q = 2
    lay = np.zeros((SH * K2 // q, SW * K2 // q), np.uint8)
    for tb, u in B['p2_smoke'].alive(t, 3.4):
        life = 2.6 + 0.8 * u[0]
        a = t - tb
        if a > life:
            continue
        y = 528 - 34 * a - 9 * a * a
        hgt = 528 - y
        x = 691 + (u[1] - 0.5) * 3 + 6 * math.sin(0.9 * t + y * 0.021) * hgt / 160 + 0.0009 * hgt * hgt
        r = 1.6 + 4.2 * a / life + u[2]
        al = min(1, a / 0.35) * (1 - a / life) ** 1.4 * (0.55 + 0.45 * u[3])
        cv2.ellipse(lay, (int(x * K2 / q * 4), int(y * K2 / q * 4)), (int(r * K2 / q * 4), int(r * 1.8 * K2 / q * 4)),
                    0, 0, 360, int(255 * clamp(al)), -1, cv2.LINE_AA, 2)
    lay = cv2.GaussianBlur(lay, (0, 0), 2.0)
    lay = cv2.resize(lay, (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)
    blend_layer(img, lay, (196, 202, 212), 0.42)
    mist(img, M['p2_mist'], t, 6.0, (150, 158, 172), 0.26)
    stars(img, M['p2_stars'], M['p2_skyblur'], t, ease((t - DISS[0] - 0.3) / 1.5) * 0.95, 2)
    return img


def fx_p12(t, kd):
    """P1 and P2 share the framing: each its own layer, then the dissolve, then one sway / creep for both"""
    out = None
    if kd < 1:
        a = fx_p1(IMG['p1'].copy(), t)
        # the two silhouettes creep in ~1.5 px toward the fire (and a hair of breathing)
        u = ease(t / 6.5)
        br = 0.25 * math.sin(2 * math.pi * t / 3.1)
        ms = M['p1_sil']
        a = warp(a, (-1.5 * u + 0.15 * br) * K2 * ms, (-0.5 * u + br * 0.3) * K2 * ms)
        out = a
    if kd > 0:
        b = fx_p2(IMG['p2'].copy(), t)
        out = b if out is None else out * (1 - kd) + b * kd
    return sway(out, M['p12_sway'], t)


def fx_p3(img, t):
    t_off = T_PHOTO            # the right pigeon takes off on "photographed"
    if t >= t_off:
        k = clamp((t - t_off) / 0.06)
        img = img * (1 - k * M['p3_pigeon'][..., None]) + IMG['p3_clean'] * (k * M['p3_pigeon'][..., None])
    img = sway(img, M['p3_sway'], t)
    # the left pigeon pecks / bobs its head (head at ~(721, 33))
    bob = 0.0
    for tb, u in B['p3_peck'].alive(t, 0.5):
        bob = max(bob, math.sin(math.pi * (t - tb) / 0.5) * (1.2 + 0.8 * u[0]))
    if bob > 0.02:
        wm = up(gauss_ell(719, 34, 7, 6))
        y0, y1, x0, x1 = 20 * K2, 50 * K2, 704 * K2, 736 * K2
        sub = np.zeros_like(wm)
        sub[y0:y1, x0:x1] = wm[y0:y1, x0:x1]
        img = warp(img, sub * 0.6 * bob * K2, sub * bob * K2)
    # the flying pigeon: up and away to the right
    if t >= t_off:
        a = t - t_off
        x = 750 + 260 * a + 40 * a * a
        y = 40 - 70 * a + 12 * math.sin(a * 6)
        if x < SW + 40 and y > -30:
            lay = np.zeros((SH * K2, SW * K2), np.uint8)
            bird(lay, x * K2, y * K2, (1.05 + 0.25 * min(1, a * 2)) * K2, a * 2 * math.pi * 6.5, 1.0)
            blend_layer(img, lay, tuple(M['p3_pigeon_px'] * 0.85), 0.95)
    # a heat shimmer on the ground at the wall's foot
    ms = M['p3_ground']
    ys, xs = np.nonzero(ms > 0.02)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    my, mx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    dx = 0.5 * K2 * np.sin(my * 0.14 / K2 + t * 5.3) * np.sin(mx * 0.01 / K2 + t * 1.3)
    dy = 0.3 * K2 * np.sin(mx * 0.03 / K2 + t * 4.1)
    m = ms[y0:y1, x0:x1]
    img[y0:y1, x0:x1] = cv2.remap(img, mx + dx * m, my + dy * m, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # low dust blowing across the yard
    q = 4
    lay = np.zeros((SH * K2 // q, SW * K2 // q), np.uint8)
    for tb, u in B['p3_dust'].alive(t, 3.2):
        age = (t - tb) / 3.2
        x = 150 + u[0] * 900 + age * (120 + 80 * u[1])
        y = 560 + u[2] * 170 - age * 14
        rr = 16 + 40 * age
        a = int(255 * math.sin(math.pi * age) ** 1.6 * (0.4 + 0.6 * u[3]))
        cv2.ellipse(lay, (int(x * K2 / q), int(y * K2 / q)), (int(rr * K2 / q), int(rr * 0.32 * K2 / q)), 0, 0, 360, a, -1,
                    cv2.LINE_AA)
    lay = cv2.resize(cv2.GaussianBlur(lay, (0, 0), 4), (SW * K2, SH * K2), interpolation=cv2.INTER_LINEAR)
    blend_layer(img, lay, (232, 210, 170), 0.22)
    # dust motes in the sun
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for u in B['p3_mote']:
        x = 160 + u[0] * 1100 + 26 * math.sin(t * (0.21 + u[1] * 0.2) + u[2] * 6) + t * (5 + 6 * u[3])
        y = 80 + u[4] * 620 + 18 * math.sin(t * (0.17 + u[5] * 0.15) + u[0] * 9) - t * (2 + 3 * u[5])
        x = 150 + (x - 150) % 1150
        y = 60 + (y - 60) % 680
        tw = 0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * (1.1 + u[1] * 1.7) + u[3] * 7))
        cv2.circle(lay, (int(x * K2 * 4), int(y * K2 * 4)), int((0.7 + 0.9 * u[2]) * K2 * 4), int(255 * tw), -1, cv2.LINE_AA, 2)
    lay = (cv2.GaussianBlur(lay, (0, 0), 0.8).astype(np.float32) * M['p3_sunair']).astype(np.uint8)
    blend_layer(img, lay, (255, 244, 214), 0.55)
    return img


def fx_p4(img, t):
    img = sway(img, M['p4_sway'], t)
    # the dog breathes: a slow rise of its flank about the ground line
    br = 0.5 + 0.5 * math.sin(2 * math.pi * t / 2.6 + 0.4)
    wm = M['p4_dog']
    y0, y1, x0, x1 = 548 * K2, 630 * K2, 30 * K2, 200 * K2
    my = np.mgrid[y0:y1, x0:x1][0].astype(np.float32)
    dy = np.zeros((SH * K2, SW * K2), np.float32)
    dy[y0:y1, x0:x1] = -(622 * K2 - my) * 0.022 * br * wm[y0:y1, x0:x1]
    img = warp(img, np.zeros_like(dy), dy)
    # a handbill corner lifts in the breeze (the lower right corner of the third bill, ~(1172, 443))
    g = 0.0
    for tb, u in B['p4_gust'].alive(t, 1.8):
        a = (t - tb) / 1.8
        g = max(g, math.sin(math.pi * a) ** 2 * (0.6 + 0.4 * u[0]) * (1 + 0.12 * math.sin((t - tb) * 19)))
    g = max(g, 0.18 + 0.1 * math.sin(t * 1.7))
    cx, cy, rr = 1172, 443, 30
    yy, xx = np.mgrid[(cy - rr) * K2:(cy + 6) * K2, (cx - rr) * K2:(cx + 6) * K2].astype(np.float32) / K2
    d = np.hypot(xx - cx, yy - cy)
    w = np.clip(1 - d / rr, 0, 1) ** 2 * np.clip((xx - (cx - rr)) / 6, 0, 1)
    ys, xs = (cy - rr) * K2, (cx - rr) * K2
    dxf = np.zeros((SH * K2, SW * K2), np.float32)
    dyf = np.zeros_like(dxf)
    dxf[ys:ys + w.shape[0], xs:xs + w.shape[1]] = -w * 2.6 * g * K2
    dyf[ys:ys + w.shape[0], xs:xs + w.shape[1]] = -w * 4.0 * g * K2
    img = warp(img, dxf, dyf)
    reg = img[ys:ys + w.shape[0], xs:xs + w.shape[1]]
    reg *= (1 + 0.06 * g * w)[..., None]
    # dust motes in the street light
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for u in B['p4_mote']:
        x = 10 + u[0] * 400 + 20 * math.sin(t * (0.21 + u[1] * 0.2) + u[2] * 6) + t * (4 + 5 * u[3])
        y = 380 + u[4] * 380 + 14 * math.sin(t * (0.17 + u[5] * 0.15) + u[0] * 9) - t * (2 + 3 * u[5])
        x = 0 + x % 430
        y = 360 + (y - 360) % 400
        tw = 0.4 + 0.6 * (0.5 + 0.5 * math.sin(t * (1.1 + u[1] * 1.7) + u[3] * 7))
        cv2.circle(lay, (int(x * K2 * 4), int(y * K2 * 4)), int((0.7 + 0.9 * u[2]) * K2 * 4), int(255 * tw), -1, cv2.LINE_AA, 2)
    lay = (cv2.GaussianBlur(lay, (0, 0), 0.8).astype(np.float32) * M['p4_street']).astype(np.uint8)
    blend_layer(img, lay, (255, 244, 220), 0.55)
    return img


def fx_p5(img, t):
    tl = t - S3
    # clouds drift left (higher bands a touch faster): masked horizontal shift of the sky
    ys, xs = np.nonzero(M['p5_sky'] > 0.01)
    y0, y1 = ys.min(), ys.max() + 1
    my, mx = np.mgrid[y0:y1, 0:SW * K2].astype(np.float32)
    v = (2.2 + 2.0 * np.clip((270 * K2 - my) / (270 * K2), 0, 1)) * K2
    m = M['p5_sky'][y0:y1]
    img[y0:y1] = cv2.remap(img, mx + v * tl * m, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    # the sun glow slowly brightens
    sg = 0.03 + 0.10 * ease(tl / (DUR - S3))
    img += (np.array((255, 236, 200), np.float32) - img) * (M['p5_sun'] * sg)[..., None]
    mist(img, M['p5_mist'], t, -9.0, (222, 226, 232), 0.34)
    img = sway(img, M['p5_sway'], t)
    # the painted birds, now flying: a loose flock drifting right and up, flapping in bursts
    lay = np.zeros((SH * K2, SW * K2), np.uint8)
    for i, (bx, by, bw) in enumerate(M['p5_birds']):
        ph = i * 1.37
        x = bx + (9 + 3 * math.sin(ph)) * tl + 2.0 * math.sin(tl * 0.7 + ph)
        y = by - (1.5 + math.cos(ph)) * tl + 1.4 * math.sin(tl * 1.3 + ph * 2)
        gate = 0.5 + 0.5 * math.sin(tl * 2 * math.pi * 0.23 + ph * 3)
        amp = clamp((gate - 0.35) / 0.15)
        bird(lay, x * K2, y * K2, max(5.0, bw * 1.1) / 26 * K2, tl * 2 * math.pi * (3.0 + 0.4 * math.sin(ph)) + ph, amp)
    blend_layer(img, lay, (92, 84, 96), 0.85)
    return img


# ---------------------------------------------------------------- the page
_PAGE = {}


def page_bg():
    if 'bg' not in _PAGE:
        r = np.random.default_rng(3)
        n = r.normal(0, 1, (H // 2, W // 2)).astype(np.float32)
        fib = cv2.GaussianBlur(n, (0, 0), sigmaX=6, sigmaY=1.2) * 3.0 + cv2.GaussianBlur(n, (0, 0), 1.0) * 2.2
        fib = cv2.resize(fib, (W, H))
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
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
    shm = cv2.GaussianBlur(rmask(x0 - b + 7, y0 - b + 9, x0 + w + b + 7, y0 + h + b + 9), (0, 0), 6) * cm
    sub *= (1 - 0.55 * shm)[..., None]
    bm = rmask(x0 - b, y0 - b, x0 + w + b, y0 + h + b) * cm
    sub[:] = sub * (1 - bm[..., None]) + CREAM * bm[..., None]
    s = w / cw / K2
    Mx = np.float32([[s, 0, x0 - cx0 * K2 * s - X0], [0, s, y0 - cy0 * K2 * s - Y0]])
    im = cv2.warpAffine(src2x, Mx, (X1 - X0, Y1 - Y0), flags=cv2.INTER_AREA if s < 0.8 else cv2.INTER_LINEAR,
                        borderMode=cv2.BORDER_REFLECT)
    pm = rmask(x0, y0, x0 + w, y0 + h) * cm
    sub[:] = sub * (1 - pm[..., None]) + im * pm[..., None]


# ---------------------------------------------------------------- captions
def fnt(name, size):
    return ImageFont.truetype(os.path.join(FONTDIR, name), size)


CAP = {}
SAFE = (96, 54, W - 96, H - 54)        # title-safe box


def build_caps():
    f = fnt('SpecialElite.ttf', 53)
    # box 1: the dateline, typed from "In the fall" over ~1.5 s
    d1 = 'Northern Haiti, / the night of / October 31, 1919.'.split()     # '/' = a line break
    nwd = len([w for w in d1 if w != '/'])
    t1 = [T_IN + 1.5 * i / (nwd - 1) for i in range(nwd)]
    # box 2: "The next day." on "The Marines tied"
    d2 = 'The next day.'.split()
    w2 = [W_THE, nw('Marines', W_THE['s']), nw('tied', W_THE['s'])]
    t2 = [pt(w['s']) for w in w2]
    # box 3: the narrator's own words
    d3 = 'A symbol of the fight against the occupation.'.split()
    t3, after = [], W_SYM['s']
    for wd in d3:
        w = nw(wd.strip('.').lower(), after)
        t3.append(pt(w['s']))
        after = w['e']
    boxes = [(d1, t1, (SAFE[0] + 14, SAFE[1] + 26), 640, 'tl', 0),
             (d2, t2, (SAFE[0] + 14, SAFE[1] + 26), 700, 'tl', 1),
             (d3, t3, (SAFE[2] - 14, SAFE[3] - 20), 760, 'br', 3)]
    out = []
    for ws, tk, anchor, maxw, corner, slot in boxes:
        pad_x, pad_y, lh = 30, 22, 67
        sp = f.getlength(' ')
        lines, cur, cw = [], [], 0
        for wd in ws:
            if wd == '/':
                lines.append(cur)
                cur, cw = [], 0
                continue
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
                items.append((tk[k], np.asarray(wi).astype(np.float32), int(x + 0 - 2), int(pad_y + li * lh - 4)))
                x += ww + sp
                k += 1
        out.append(dict(t=tk[0] - 0.08, box=np.asarray(im).astype(np.float32), at=(x0, y0), items=items, corner=corner,
                        slot=slot, words=list(zip([w for w in ws if w != '/'], tk))))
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
    cx = cam(t)
    for b in CAP['boxes']:
        if t < b['t']:
            continue
        off = (b['slot'] - cx) * (PW + GUT)          # the box rides with its panel
        if abs(off) > W:
            continue
        u = ease((t - b['t']) / 0.16)
        sc = 0.94 + 0.06 * u
        bh, bw = b['box'].shape[:2]
        x0, y0 = b['at']
        x0 = x0 + off
        px, py = (x0, y0) if b['corner'] == 'tl' else (x0 + bw - 12, y0 + bh - 12)
        bx, by = int(round(px + (x0 - px) * sc)), int(round(py + (y0 - py) * sc))
        paste(fr, b['box'], bx, by, u * gone, sc)
        for (tw, im, x, y) in b['items']:
            if t >= tw - 0.02:
                paste(fr, im, int(round(x0 + x)), int(round(y0 + y)), ease((t - tw + 0.02) / 0.07) * gone)


# ---------------------------------------------------------------- frame
ORDER = ['p12', 'p3', 'p4', 'p5']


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
        if name == 'p5' and full > 0:
            z = 1 + (ZF - 1) * full
            rect = (W / 2 + (x0 + PW / 2 - W / 2) - PW * z / 2, H / 2 - PH * z / 2, PW * z, PH * z)
        if name == 'p12':
            src = fx_p12(t, kd)
        else:
            src = {'p3': fx_p3, 'p4': fx_p4, 'p5': fx_p5}[name](IMG[name].copy(), t)
        clip = None
        if name == 'p12' and t < WIPE[1] + 0.05:
            e = ease5((t - WIPE[0]) / WIPE[1]) * (W + H * 0.35 + 80) - 40
            clip = lambda xx, yy, e=e: np.clip((e - (xx + yy * 0.35)) / 6, 0, 1)
        put_panel(fr, src, kb_crop(name, t), rect, clip)
    draw_caps(fr, t)
    g = _PAGE['grain'][(fi // 2 * 7 + 3) % 9]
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
    return sosfilt(butter(4, fc, 'low', fs=SR, output='sos'), x, axis=0).astype(np.float32)


def hp(x, fc):
    from scipy.signal import butter, sosfilt
    return sosfilt(butter(2, fc, 'high', fs=SR, output='sos'), x, axis=0).astype(np.float32)


def db(x):
    return 10 ** (x / 20)


def env(n, pts):
    """piecewise linear gain envelope [(t, dB)]"""
    ts = np.arange(n) / SR
    return np.interp(ts, [p[0] for p in pts], [db(p[1]) if p[1] > -90 else 0.0 for p in pts]).astype(np.float32)[:, None]


def norm(x):
    return x / (np.sqrt(np.mean(x ** 2)) + 1e-9)


def loop_dec(path, ss, n):
    x = dec(path, ss, n / SR + 0.1)[:n]
    while len(x) < n:                       # wrap a short loop with a 50 ms crossfade
        y = dec(path, 0.0, (n - len(x)) / SR + 0.2)
        k = min(int(0.05 * SR), len(x), len(y))
        r = np.linspace(0, 1, k)[:, None]
        x[-k:] = x[-k:] * (1 - r) + y[:k] * r
        x = np.concatenate([x, y[k:]])[:n]
    return x


def outdoor(x, g=(0.2, 0.12)):
    y = x.copy()
    for d, gg in zip((0.041, 0.067), g):
        k = int(d * SR)
        y[k:] += x[:-k][:, ::-1] * gg
    return y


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


AMB_TARGET = -36.5


def build_audio():
    n = int(round(DUR * SR))
    nar_path = os.path.join(AUDIO, NARF + '.wav')
    a = dec(nar_path, NAR0, SPLIT - NAR0)
    b = dec(nar_path, SPLIT, NAR1 + 0.80 - SPLIT)
    fd = int(0.012 * SR)                   # short fades at the split (it falls in a gap)
    a[-fd:] *= np.linspace(1, 0, fd)[:, None]
    b[:fd] *= np.linspace(0, 1, fd)[:, None]
    voice = np.zeros((n, 2), np.float32)
    voice[:min(len(a), n)] += a[:n]
    k = int(round(T_BR1 * SR))
    m = min(len(b), n - k)
    voice[k:k + m] += b[:m]
    # ---- the ambience stems (RMS-normalised, then shaped)
    crick = norm(lp(hp(loop_dec(os.path.join(SFX3, 'night_tent_crickets_loop.wav'), 2.0, n), 900), 6500))
    smoul = norm(lp(loop_dec(os.path.join(SFX3, 'embers_smoulder_loop.wav'), 4.0, n), 5000))
    wind = norm(lp(loop_dec(os.path.join(SFX3, 'open_wind_loop.wav'), 1.0, n), 3500))
    preb = norm(lp(hp(loop_dec(os.path.join(SFX3, 'dawn_birds_loop.wav'), 11.0, n), 1200), 7000))
    vil = norm(lp(loop_dec(os.path.join(SFX3, 'village_morning_loop.wav'), 2.0, n), 5500))
    mur = norm(lp(loop_dec(os.path.join(SFX3, 'crowd_guarded_town_loop.wav'), 3.0, n), 3000))
    dawn = norm(lp(loop_dec(os.path.join(SFX3, 'dawn_birds_loop.wav'), 0.5, n), 7500))
    wind2 = norm(lp(loop_dec(os.path.join(SFX3, 'open_wind_loop.wav'), 9.0, n), 3800))
    s1, s2, s3 = S1, S2, S3
    D = DUR
    e = {
        'crick': [(0, -90), (0.3, -40), (T_HIM_E, -41), (DISS[0] + 0.7, -50), (s1 + 0.4, -90), (D, -90)],
        'smoul': [(0, -90), (0.3, -47), (T_HIM_E, -47), (s1, -53), (s1 + 0.5, -90), (D, -90)],
        'wind': [(0, -90), (0.3, -46), (s1, -47), (s1 + 0.5, -90), (D, -90)],
        'preb': [(0, -90), (DISS[0], -90), (DISS[0] + 0.5, -50), (s1 + 0.2, -50), (s1 + 0.7, -90), (D, -90)],
        'vil': [(0, -90), (s1, -90), (s1 + 0.6, -43), (s3, -43), (s3 + 0.6, -90), (D, -90)],
        'mur': [(0, -90), (s1, -90), (s1 + 0.6, -49), (s2 + 0.3, -46), (s3, -46), (s3 + 0.6, -90), (D, -90)],
        'dawn': [(0, -90), (s3 - 0.1, -90), (s3 + 0.6, -42), (D, -41)],
        'wind2': [(0, -90), (s3 - 0.1, -90), (s3 + 0.6, -46), (D, -45)],
    }
    stems = dict(crick=crick, smoul=smoul, wind=wind, preb=preb, vil=vil, mur=mur, dawn=dawn, wind2=wind2)
    amb = np.zeros((n, 2), np.float32)
    for kk, x in stems.items():
        amb += x * env(n, e[kk])
    # the pigeon's wings as it takes off ("photographed"), far and soft
    pig = lp(dec(os.path.join(SFX3, 'pigeons_takeoff_spot.wav'), 0.0, 1.6), 5000)
    pig *= np.clip((len(pig) - np.arange(len(pig))) / (0.6 * SR), 0, 1)[:, None]
    pig = norm(pig)
    kk = int(T_PHOTO * SR)
    mm = min(len(pig), n - kk)
    amb[kk:kk + mm] += pig[:mm] * db(-44)
    amb = outdoor(amb)
    fade = np.clip(np.arange(n) / (0.15 * SR), 0, 1)[:, None] * np.clip((n - np.arange(n)) / (0.12 * SR), 0, 1)[:, None]
    amb *= fade
    la = loud(amb)
    if la is not None:
        amb *= db(AMB_TARGET - la)
    mix = voice + amb
    return mix.astype(np.float32), amb.astype(np.float32), voice


# ---------------------------------------------------------------- render
def stills_list():
    return [(1.6, 'P1 camp, box 1 typing'), (4.4, 'P1 fire, sparks'), (round(DISS[0] + 0.35, 2), 'breath: P1 > P2'),
            (round(S1 - 0.05, 2), 'P2 ashes held'), (round(S1 + 0.25, 2), 'pan P2 > P3'), (round(T_THE + 0.9, 2), 'P3 door, box 2'),
            (round(T_PHOTO + 0.3, 2), 'P3 pigeon off'), (round(S2 + 0.3, 2), 'pan P3 > P4'), (12.4, 'P4 handbills'),
            (round(FULL[0] + 0.45, 2), 'P5 growing'), (round(T_SYM + 1.4, 2), 'P5 box 3 typing'), (round(DUR - 0.12, 2), 'end')]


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


def timeline_text():
    s = [f'narration {NARF}.wav {NAR0:.2f} -> {NAR1:.2f} (+0.80 tail); split at {SPLIT:.2f} (between "him." and "The"), '
         f'+{BREATH:.1f} s breath -> piece {T_BR0:.2f}-{T_BR1:.2f}; DUR {DUR:.2f}',
         f'  "In the fall" {T_IN:.2f} | "shot" {T_SHOT:.2f} | "him." ends {T_HIM_E:.2f} | "The Marines tied" {T_THE:.2f} | '
         f'"photographed" {T_PHOTO:.2f} | "and spread" {T_AND:.2f} | "Haitians" {T_HAIT:.2f} | "a symbol" {T_SYM:.2f} | '
         f'"occupation." ends {pt(NAR1):.2f}',
         f'  wipe {WIPE[0]:.2f}-{WIPE[1]:.2f} | dissolve P1>P2 {DISS[0]:.2f}-{DISS[0] + DISS[1]:.2f} | '
         + ' | '.join(f'pan {a}>{b} {t0:.2f}-{t0 + d:.2f}' for (t0, d), (a, b) in zip(SLIDES, (('P2', 'P3'), ('P3', 'P4'), ('P4', 'P5'))))
         + f' | P5 full bleed {FULL[0]:.2f}-{FULL[0] + FULL[1]:.2f} | captions out {CAPS_OUT[0]:.2f}-{CAPS_OUT[0] + CAPS_OUT[1]:.2f}']
    for i, b in enumerate(CAP['boxes']):
        s.append(f'  box {i + 1}: ' + ' '.join(f'{w}@{t:.2f}' for w, t in b['words']))
    return '\n'.join(s)


def init():
    setup()
    births()
    build_caps()
    page_bg()
    print(timeline_text(), flush=True)


def main():
    init()
    if '--masks' in sys.argv:
        for k in ('p1_sil', 'p1_mist', 'p2_mist', 'p1_flame', 'p1_glow', 'p3_ground', 'p3_pigeon', 'p4_dog', 'p4_street',
                  'p5_sky', 'p5_mist', 'p5_sun'):
            cv2.imwrite(os.path.join(BUILD, f'mask_{k}.jpg'), (np.clip(M[k], 0, 1)[::2, ::2] * 255).astype(np.uint8))
        for k in ('p12_sway', 'p3_sway', 'p4_sway', 'p5_sway'):
            s = sum(r[0] for r in M[k])
            cv2.imwrite(os.path.join(BUILD, f'mask_{k}.jpg'), (np.clip(s, 0, 1)[::2, ::2] * 255).astype(np.uint8))
        print('stars p1', len(M['p1_stars']), 'p2', len(M['p2_stars']), 'p5 birds', len(M['p5_birds']))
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
    mp = os.path.join(BUILD, NAME + '_mix.wav')
    wav_write(mp, mix)
    wav_write(os.path.join(OUT, NAME + '_amb.wav'), amb)
    out = os.path.join(OUT, NAME + '.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-i', mp, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
                    '-b:a', '192k', '-ar', '48000', '-shortest', out], check=True)
    ps, ls = [], []
    for t, l in st:
        p = os.path.join(OUT, f'{NAME}_{t:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', out, '-frames:v', '1', p], check=True)
        ps.append(p)
        ls.append(f'{t:.2f}s  {l}')
    contact(ps, ls, os.path.join(OUT, NAME + '_contact.jpg'))
    la, lv, lm = loud(amb), loud(voice), loud(mix)
    msg = (f'{NAME}\t{DUR:.2f} s\tvoice {lv} LUFS, amb {la} LUFS, mix {lm} LUFS\trender {time.time() - t0:.0f} s -> {out}')
    print(msg, flush=True)
    open(os.path.join(BUILD, 'render_log.txt'), 'a', encoding='utf-8').write(timeline_text() + '\n' + msg + '\n')


if __name__ == '__main__':
    main()
