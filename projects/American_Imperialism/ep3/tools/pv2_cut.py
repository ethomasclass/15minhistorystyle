"""Pilot v2 (Dec 2, 2026): the Ep 2 Hay treatment made in code from REAL archival photographs (no Flow, no AI likeness).

The figure is cut out along its own outline (a hand-traced silhouette per portrait, optionally snapped to the photo's
edges with GrabCut), screened as a 45-degree newspaper halftone, and set on a cream newsprint border that follows the
figure, cut with straight scissor facets (cv2.approxPolyDP), with a straight cut along the bottom: the look of Ep 2's
qc_hay_halftone.jpg (a bust clipped out of a 1900 paper).

  from pv2_cut import cut_png, cut_card
  path, w, h = cut_png('aguinaldo', width=900)       # RGBA PNG (cached in ep3/build/pilot_v2/cuts/)
  card = cut_card('aguinaldo', width=900)            # a desk_kit Card (for the raster desk)

  python -X utf8 pv2_cut.py [names]                  write every cutout + a check sheet (cuts/_check.jpg)

Silhouettes are traced on the grid images made by gridimg (ep3/build/pilot_v2/grid/): each point is (X, Y) on that
image, and (ox, oy, s) turns it back into the photo's pixels: x = ox + X / s, y = oy + Y / s.
"""
import os, sys, math, hashlib, json
import numpy as np
import cv2
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
ARC = lambda f: os.path.join(EP3, 'img', 'archival', f)
CUTS = os.path.join(EP3, 'build', 'pilot_v2', 'cuts')
os.makedirs(CUTS, exist_ok=True)

PAPER = np.array([238, 230, 210], np.float32)
INKC = np.array([30, 26, 22], np.float32)

# name: photo, (ox, oy, s), silhouette points (X, Y) clockwise from the bottom left; the first and last points sit on
# the bottom cut. gc = snap to the photo's edges with GrabCut (only where figure and ground differ in tone).
PORTRAITS = {
    'aguinaldo': dict(photo='ch04_aguinaldo_portrait_c1901.jpg', o=(300, 300, 0.3), gc=False,
                      credit='EMILIO AGUINALDO, c. 1901 (BAIN COLL., LOC)',
                      pts=[(150, 720), (175, 640), (200, 560), (228, 495), (300, 440), (305, 412), (278, 392), (252, 335),
                           (240, 280), (232, 220), (232, 160), (250, 100), (300, 64), (380, 55), (450, 74), (493, 118),
                           (500, 190), (492, 238), (492, 300), (466, 332), (452, 372), (470, 410), (525, 442), (590, 490),
                           (640, 560), (670, 640), (690, 720)]),
    'twain': dict(photo='ch05_mark_twain_1902.jpg', o=(800, 300, 0.45), gc=False,
                  credit='MARK TWAIN, 1902 (LOC)',
                  pts=[(120, 670), (150, 560), (185, 490), (240, 440), (272, 420), (276, 362), (262, 290), (248, 220),
                       (252, 160), (272, 112), (310, 84), (380, 74), (446, 84), (505, 110), (538, 156), (546, 226),
                       (540, 288), (510, 334), (470, 364), (456, 398), (520, 425), (585, 465), (640, 525), (672, 600),
                       (690, 670)]),
    'cixi': dict(photo='ch09_cixi_portrait_c1903.jpg', o=(1150, 1200, 0.643), gc=False,
                 credit='EMPRESS DOWAGER CIXI, BY XUNLING, c. 1903 (FREER|SACKLER, SMITHSONIAN)',
                 pts=[(96, 640), (104, 540), (122, 478), (146, 418), (162, 380), (198, 354), (242, 336), (262, 300),
                      (254, 250), (254, 205), (210, 196), (196, 150), (186, 112), (215, 88), (330, 78), (470, 94),
                      (482, 126), (448, 184), (440, 206), (398, 226), (390, 290), (398, 322), (432, 340), (482, 364),
                      (512, 386), (542, 420), (565, 452), (592, 482), (622, 504), (636, 548), (640, 600), (630, 640)]),
    'taft': dict(photo='ch15_taft_president_1909.jpg', o=(0, 300, 0.27), gc=False,
                 credit='WILLIAM H. TAFT, MARCH 1909 (LOC)',
                 pts=[(32, 700), (42, 618), (82, 540), (150, 490), (232, 452), (258, 422), (240, 352), (212, 282),
                      (200, 202), (214, 132), (250, 86), (330, 62), (420, 70), (480, 110), (505, 170), (512, 232),
                      (504, 300), (494, 332), (522, 352), (544, 398), (584, 430), (642, 470), (680, 522), (692, 640),
                      (692, 700)]),
    'carnegie': dict(photo='ch06_andrew_carnegie_1905.jpg', o=(0, 0, 0.586), gc=False,
                     credit='ANDREW CARNEGIE, 1905 (F. B. JOHNSTON, LOC)',
                     pts=[(70, 700), (90, 560), (130, 420), (170, 360), (232, 330), (236, 300), (212, 250), (196, 190),
                          (196, 140), (222, 100), (270, 82), (330, 86), (366, 118), (380, 170), (384, 240), (378, 298),
                          (390, 322), (460, 340), (530, 372), (570, 430), (590, 560), (600, 700)]),
    'gompers': dict(photo='ch05_samuel_gompers_c1911.jpg', o=(0, 0, 0.586), gc=False,
                    credit='SAMUEL GOMPERS, c. 1911 (LOC)',
                    pts=[(30, 760), (60, 640), (110, 560), (170, 510), (222, 488), (230, 430), (210, 380), (200, 300),
                         (196, 240), (215, 170), (262, 120), (340, 98), (420, 108), (480, 150), (515, 210), (520, 290),
                         (500, 360), (470, 430), (462, 468), (520, 500), (590, 545), (630, 620), (650, 760)]),
    'aguinaldo98': dict(photo='ch03_aguinaldo_seated_1898.jpg', o=(0, 0, 0.8137), gc=False,
                        credit='EMILIO AGUINALDO, c. 1898 (LOC)',
                        pts=[(165, 750), (168, 690), (148, 610), (140, 545), (160, 502), (200, 490), (236, 458),
                             (256, 400), (292, 340), (332, 310), (408, 284), (398, 240), (395, 172), (405, 128),
                             (442, 104), (488, 118), (505, 160), (500, 230), (485, 270), (484, 298), (530, 330),
                             (548, 362), (562, 420), (566, 520), (562, 610), (560, 750)]),
    # ---- roll-out v2 (Dec 2): traced on ep3/build/v2/grid/<photo stem>.jpg (pv2_gridimg.py <photo> ox oy s)
    'tillman': dict(photo='ch06_ben_tillman_c1905.jpg', o=(0, 350, 0.44), gc=False, credit='BEN TILLMAN, c. 1905 (G. V. BUCK, LOC)',
                    pts=[(12, 740), (15, 600), (40, 520), (100, 450), (150, 395), (165, 345), (150, 300), (138, 250), (130, 200),
                         (135, 160), (160, 125), (210, 100), (270, 88), (330, 95), (365, 120), (380, 170), (385, 215), (400, 255),
                         (385, 275), (378, 320), (370, 360), (362, 385), (390, 410), (450, 440), (520, 490), (575, 515),
                         (650, 525), (675, 560), (692, 650), (698, 740)]),
    'waller': dict(photo='ch11_littleton_waller_portrait.jpg', o=(0, 0, 0.25), gc=False, credit='L. W. T. WALLER, LATER PHOTO (LOC)',
                   pts=[(50, 750), (55, 640), (90, 580), (150, 545), (215, 520), (225, 490), (205, 460), (190, 420), (180, 380),
                        (175, 330), (170, 270), (165, 210), (160, 150), (165, 100), (195, 65), (250, 45), (330, 38), (400, 50),
                        (460, 80), (510, 120), (540, 170), (548, 230), (545, 300), (530, 360), (520, 400), (530, 440),
                        (560, 480), (620, 500), (666, 525), (666, 750)]),
    'bell': dict(photo='ch11_gen_j_franklin_bell_c1900.jpg', o=(400, 420, 0.325), gc=False, credit='GEN. J. FRANKLIN BELL, c. 1900 (BAIN, LOC)',
                 pts=[(20, 560), (25, 450), (35, 380), (60, 345), (150, 330), (220, 310), (255, 295), (262, 260), (245, 230),
                      (232, 190), (228, 150), (235, 100), (262, 60), (300, 42), (360, 40), (410, 60), (428, 100), (430, 150),
                      (428, 200), (418, 240), (410, 270), (415, 300), (470, 315), (540, 335), (590, 350), (610, 400),
                      (625, 470), (640, 560)]),
    'wu': dict(photo='ch10_wu_tingfang_washington_1900.jpg', o=(950, 50, 0.483), gc=False, credit='WU TINGFANG, c. 1900 (LOC)',
               pts=[(95, 740), (90, 640), (100, 560), (125, 480), (160, 430), (200, 395), (240, 370), (245, 345), (225, 320),
                    (215, 290), (205, 250), (195, 200), (180, 150), (175, 100), (195, 60), (250, 35), (310, 30), (370, 45),
                    (410, 80), (420, 130), (415, 190), (385, 200), (385, 240), (370, 275), (360, 300), (395, 330), (440, 355),
                    (490, 380), (540, 420), (580, 480), (600, 540), (620, 600), (635, 680), (640, 740)]),
    'hay': dict(photo='ch03_john_hay_c1902.jpg', o=(0, 60, 0.575), gc=False, credit='JOHN HAY, c. 1902 (LOC)',
                pts=[(15, 745), (20, 640), (50, 580), (110, 535), (180, 495), (235, 465), (240, 430), (225, 380), (215, 340),
                     (205, 300), (210, 260), (215, 210), (230, 160), (255, 120), (300, 98), (360, 95), (410, 110), (450, 150),
                     (465, 200), (470, 260), (475, 300), (460, 340), (450, 390), (445, 420), (480, 445), (540, 475),
                     (600, 510), (650, 545), (685, 600), (690, 745)]),
    'cleveland': dict(photo='../../../ep2/img/archival/ch05_grover_cleveland_1893.jpg', o=(850, 650, 0.40), gc=False,
                      credit='GROVER CLEVELAND, 1893 (ENGRAVING, LOC)',
                      pts=[(75, 640), (80, 560), (90, 510), (130, 470), (190, 420), (240, 380), (250, 355), (240, 320), (232, 290),
                           (222, 250), (218, 200), (222, 140), (245, 95), (290, 60), (350, 48), (410, 60), (460, 100), (480, 150),
                           (485, 210), (482, 260), (478, 300), (470, 335), (465, 365), (480, 405), (510, 455), (550, 500),
                           (585, 540), (600, 590), (605, 640)]),
    'kipling': dict(photo='ch05_kipling_portrait_1899.jpg', o=(500, 750, 0.318), gc=False, clahe=2.2,
                    credit='RUDYARD KIPLING, 1899 (LOC)',
                    pts=[(90, 720), (85, 620), (110, 560), (170, 520), (230, 490), (252, 450), (245, 400), (225, 330), (195, 300),
                         (188, 250), (195, 215), (178, 170), (180, 120), (210, 75), (260, 42), (330, 30), (400, 35), (460, 60),
                         (505, 100), (522, 150), (525, 200), (532, 222), (515, 250), (505, 290), (512, 340), (500, 390),
                         (480, 430), (470, 460), (520, 500), (580, 530), (620, 570), (640, 640), (640, 720)]),
    'mckinley': dict(photo='ch05_mckinley_johnston_1897.jpg', o=(60, 230, 1.13), gc=False, clahe=2.0,
                     credit='WILLIAM McKINLEY, 1897 (F. B. JOHNSTON, LOC)',
                     pts=[(35, 750), (40, 640), (60, 560), (110, 515), (180, 480), (235, 450), (245, 410), (240, 370), (245, 330),
                          (265, 295), (310, 275), (360, 275), (400, 295), (420, 330), (425, 380), (420, 430), (410, 470),
                          (400, 510), (430, 530), (470, 560), (488, 600), (480, 660), (470, 750)]),
    'addams': dict(photo='ch06_jane_addams_c1900.jpg', o=(1050, 880, 0.538), gc=False, clahe=2.2, gamma=0.85,
                   credit='JANE ADDAMS (LATER PHOTO, BAIN, LOC)',
                   pts=[(60, 560), (65, 520), (110, 480), (160, 420), (210, 370), (235, 310), (240, 270), (265, 235), (245, 192),
                        (240, 178), (265, 155), (275, 120), (280, 70), (300, 45), (350, 32), (410, 35), (435, 60), (440, 110),
                        (470, 150), (495, 180), (498, 220), (480, 245), (500, 290), (530, 330), (550, 380), (570, 440),
                        (590, 500), (600, 560)]),
    'otis': dict(photo='ch08_gen_elwell_otis_c1899.jpg', o=(500, 780, 0.29), gc=False, clahe=2.0,
                 credit='GEN. ELWELL S. OTIS, 1899 (KURZ & ALLISON, LOC)',
                 pts=[(50, 650), (40, 560), (60, 500), (95, 445), (150, 425), (200, 405), (225, 390), (180, 360), (150, 330),
                      (140, 290), (148, 250), (135, 210), (150, 175), (140, 130), (155, 70), (190, 25), (250, -5), (330, -12),
                      (400, 10), (445, 50), (465, 110), (465, 180), (450, 250), (430, 300), (470, 345), (540, 390), (600, 420),
                      (630, 460), (665, 520), (680, 590), (690, 650)]),
    'smith': dict(photo='ch06_gen_jacob_h_smith_c1902.jpg', o=(350, 500, 0.286), gc=False, clahe=2.0, gamma=1.1,
                  credit='GEN. JACOB H. SMITH, c. 1902 (BAIN, LOC)',
                  pts=[(60, 700), (65, 600), (85, 540), (110, 505), (170, 475), (240, 450), (250, 420), (245, 390), (225, 360),
                       (195, 330), (215, 300), (210, 250), (208, 200), (215, 150), (235, 105), (280, 75), (340, 65), (400, 75),
                       (450, 105), (490, 150), (498, 200), (500, 245), (480, 290), (455, 310), (445, 360), (480, 440),
                       (560, 480), (640, 510), (665, 545), (660, 600), (670, 700)]),
    'roosevelt': dict(photo='ch13_theodore_roosevelt_1902.jpg', o=(900, 500, 0.45), gc=False, clahe=2.0,
                      credit='THEODORE ROOSEVELT, 1902 (LOC)',
                      pts=[(70, 600), (90, 500), (120, 430), (155, 395), (220, 365), (270, 340), (275, 310), (262, 270), (255, 225),
                           (250, 190), (258, 150), (275, 115), (320, 92), (370, 92), (410, 115), (428, 160), (430, 200),
                           (425, 240), (410, 280), (405, 315), (440, 340), (500, 365), (550, 380), (590, 420), (620, 500),
                           (630, 600)]),
}
# Twain's 1902 print is low-contrast with the head bowed: levels + stronger CLAHE and edge boost before the halftone
PORTRAITS['twain'].update(clahe=3.0, gamma=1.18, sharp=0.9, pre=(4, 99.0))


def _mask(spec, H0, W0):
    ox, oy, s = spec['o']
    P = np.array([(ox + X / s, oy + Y / s) for X, Y in spec['pts']], np.float32)
    # a smooth outline: Catmull-Rom through the traced points, except the straight bottom cut
    n = len(P)
    pts = [P[0]]
    for i in range(n - 1):
        p0, p1, p2, p3 = P[max(0, i - 1)], P[i], P[i + 1], P[min(n - 1, i + 2)]
        for t in np.linspace(0, 1, 12, endpoint=False)[1:]:
            t2, t3 = t * t, t * t * t
            pts.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
        pts.append(p2)
    poly = np.array(pts, np.float32)
    m = np.zeros((H0, W0), np.uint8)
    cv2.fillPoly(m, [np.round(poly).astype(np.int32)], 1)
    return m, P


def cut_png(name, width=900):
    """the cutout as an RGBA PNG `width` px wide (incl. the paper border); returns (path, w, h). Cached."""
    spec = PORTRAITS[name]
    src = os.path.normpath(ARC(spec['photo']))
    sig = hashlib.md5((json.dumps(spec, sort_keys=True) + str(width) + 'c6').encode()).hexdigest()[:8]
    out = os.path.join(CUTS, f'{name}_{width}_{sig}.png')
    if os.path.exists(out):
        im = Image.open(out)
        return out, im.width, im.height
    im = Image.open(src)
    rgb0 = np.asarray(im.convert('RGB'))
    H0, W0 = rgb0.shape[:2]
    m, P = _mask(spec, H0, W0)
    x0, y0 = int(max(0, P[:, 0].min())), int(max(0, P[:, 1].min()))
    x1, y1 = int(min(W0, P[:, 0].max() + 1)), int(min(H0, P[:, 1].max() + 1))
    if spec.get('gc'):
        # snap the traced outline to the photo's own edges: inside the eroded trace = figure, outside the dilated = ground
        ss = 700 / max(x1 - x0, y1 - y0)
        sub = cv2.resize(rgb0[y0:y1, x0:x1], None, fx=ss, fy=ss, interpolation=cv2.INTER_AREA)
        mm = cv2.resize(m[y0:y1, x0:x1], (sub.shape[1], sub.shape[0]), interpolation=cv2.INTER_NEAREST)
        k = int(18 * 700 / 700)
        gcm = np.full(mm.shape, cv2.GC_BGD, np.uint8)
        dil = cv2.dilate(mm, np.ones((k, k), np.uint8))
        ero = cv2.erode(mm, np.ones((k, k), np.uint8))
        gcm[dil > 0] = cv2.GC_PR_BGD
        gcm[mm > 0] = cv2.GC_PR_FGD
        gcm[ero > 0] = cv2.GC_FGD
        bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
        cv2.grabCut(sub[..., ::-1].copy(), gcm, None, bg, fg, 5, cv2.GC_INIT_WITH_MASK)
        r = ((gcm == cv2.GC_FGD) | (gcm == cv2.GC_PR_FGD)).astype(np.uint8)
        r = cv2.morphologyEx(r, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
        r = cv2.resize(r, (x1 - x0, y1 - y0), interpolation=cv2.INTER_NEAREST)
        m[y0:y1, x0:x1] = r
    # crop to the figure + room for the border, then scale to the output size
    border_f = 0.026
    bw = (x1 - x0)
    pad = int(bw * (border_f + 0.02))
    X0, Y0, X1, Y1 = max(0, x0 - pad), max(0, y0 - pad), min(W0, x1 + pad), y1
    k = (width - 0) / (X1 - X0)
    Wt, Ht = width, int(round((Y1 - Y0) * k))
    g = cv2.resize(cv2.cvtColor(rgb0[Y0:Y1, X0:X1], cv2.COLOR_RGB2GRAY), (Wt, Ht), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    fig = cv2.resize(m[Y0:Y1, X0:X1].astype(np.float32), (Wt, Ht), interpolation=cv2.INTER_LINEAR)
    fig = cv2.GaussianBlur(fig, (0, 0), Wt * 0.002 + 0.5)
    # the halftone (as qcard.halftone_cut, no oval: the figure's outline is the frame)
    inside = fig > 0.5
    if spec.get('pre'):                                     # levels first (a flat print): stretch the figure's tones
        plo, phi = np.percentile(g[inside], spec['pre'][0]), np.percentile(g[inside], spec['pre'][1])
        g = np.clip((g - plo) / max(0.05, phi - plo), 0, 1)
    g8 = (np.clip(g, 0, 1) * 255).astype(np.uint8)
    g = cv2.createCLAHE(clipLimit=spec.get('clahe', 1.6), tileGridSize=(6, 6)).apply(g8).astype(np.float32) / 255
    vals = g[inside]
    lo, hi = np.percentile(vals, 1.5), np.percentile(vals, 98.5)
    gq = np.clip((g - lo) / max(0.05, hi - lo), 0, 1) ** spec.get('gamma', 0.95)
    dark = 1 - gq
    dark = np.clip(dark + spec.get('sharp', 0.55) * (dark - nd.gaussian_filter(dark, 2.5 * Wt / 900)), 0, 1)
    p = 5.2 * Wt / 900 + 1.4                                # dot pitch: ~6.5 px at the 900 px desk size
    yy, xx = np.mgrid[0:Ht, 0:Wt].astype(np.float32)
    ca = sa = math.cos(math.pi / 4)
    u, v = (xx * ca + yy * sa) / p, (-xx * sa + yy * ca) / p
    ui, vi = np.round(u), np.round(v)
    cx, cy = (ui * ca - vi * sa) * p, (ui * sa + vi * ca) * p
    blur = nd.gaussian_filter(dark, p * 0.45)
    cov = np.clip(nd.map_coordinates(blur, [np.clip(cy, 0, Ht - 1), np.clip(cx, 0, Wt - 1)], order=1) * 0.97, 0, 0.93)
    r = p * np.sqrt(cov / math.pi) * 1.1
    ink = np.clip(r - np.hypot(xx - cx, yy - cy) + 0.5, 0, 1) * np.clip((fig - 0.35) / 0.3, 0, 1)
    # the paper border: the figure grown by border_f, cut in straight scissor facets, straight along the bottom
    B = int(Wt * border_f)
    figb = (fig > 0.5).astype(np.uint8)
    grown = cv2.dilate(figb, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * B + 1, 2 * B + 1)))
    cs, _ = cv2.findContours(grown, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    c = max(cs, key=cv2.contourArea)
    ap = cv2.approxPolyDP(c, Wt * 0.007, True)
    rng = np.random.default_rng(len(name) * 7 + width)
    ap = ap.astype(np.float32) + rng.normal(0, Wt * 0.0012, ap.shape).astype(np.float32)
    al = np.zeros((Ht, Wt), np.uint8)
    cv2.fillPoly(al, [np.round(ap * 4).astype(np.int32)], 255, lineType=cv2.LINE_AA, shift=2)
    al[Ht - max(2, int(Wt * 0.004)):] = 0                     # the bottom cut, a hair inside the frame edge
    al = al.astype(np.float32) / 255
    # newsprint: cream with fibre grain and a little foxing; a touch of age along the cut
    paper = PAPER + nd.gaussian_filter(rng.normal(0, 5, (Ht, Wt)), 1.1)[..., None]
    paper -= 9 * nd.gaussian_filter(rng.random((Ht, Wt)), 20 * Wt / 900)[..., None]
    edge = nd.distance_transform_edt(al > 0.5)
    paper *= (0.92 + 0.08 * np.clip(edge / (Wt * 0.02), 0, 1))[..., None]
    rgb = paper * (1 - ink[..., None] * 0.95) + INKC * ink[..., None] * 0.95
    Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al * 255]).astype(np.uint8), 'RGBA').save(out)
    return out, Wt, Ht


def cut_card(name, width=900, seed=1, curl=0.25):
    """the cutout as a desk_kit Card (raster desk): newsprint is thin, so a small curl and a thin edge"""
    from desk_kit import Card
    path, w, h = cut_png(name, width)
    a = np.asarray(Image.open(path)).astype(np.float32)
    c = Card(a[..., :3], a[..., 3] / 255, curl=curl, seed=seed, thick=2.0)
    return c


if __name__ == '__main__':
    names = sys.argv[1:] or list(PORTRAITS)
    ims = []
    for n in names:
        p, w, h = cut_png(n, 700)
        print(n, p, w, h)
        im = Image.open(p)
        bg = Image.new('RGBA', im.size, (40, 120, 108, 255))
        bg.alpha_composite(im)
        ims.append(bg.convert('RGB'))
    H = 600
    ims = [i.resize((int(i.width * H / i.height), H)) for i in ims]
    sh = Image.new('RGB', (sum(i.width for i in ims) + 10 * len(ims), H), (20, 20, 20))
    x = 0
    for i in ims:
        sh.paste(i, (x, 0)); x += i.width + 10
    sh.save(os.path.join(CUTS, '_check.jpg'), quality=88)
    print(os.path.join(CUTS, '_check.jpg'))
