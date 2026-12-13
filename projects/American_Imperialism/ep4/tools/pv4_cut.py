"""Ep 4 halftone portraits (Dec 7, 2026): Ep 3's pv2_cut method on the REAL archival photos.

Each figure is cut along a hand-traced silhouette, CLAHE'd, screened as a 45-degree newspaper halftone and set on a cream
newsprint border cut in straight scissor facets with a straight bottom cut (the Ep 3 look: ep3/tools/pv2_cut.py).

  python -X utf8 pv4_cut.py grid [names]     grid images for tracing -> ep4/build/pv4/grid/<name>.jpg
  python -X utf8 pv4_cut.py [names]          write ep4/img/portraits/<name>_ht.png + portraits_ht_contact.jpg
  from pv4_cut import cut_png; path, w, h = cut_png('roosevelt', 900)   (cached in ep4/build/pv4/cuts/)

Photos are paths relative to ep4/img. `crop` = (fx0, fy0, fx1, fy1) of the photo, fitted into a GW x GH grid image;
traced points (X, Y) are on that grid image (photo px = ox + X / s, oy + Y / s), clockwise from the bottom left, the first
and last on the bottom cut.
"""
import os, sys, math, hashlib, json
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
EP4 = os.path.abspath(os.path.join(HERE, '..'))
IMG = os.path.join(EP4, 'img')
OUTP = os.path.join(IMG, 'portraits')
CUTS = os.path.join(EP4, 'build', 'pv4', 'cuts')
GRID = os.path.join(EP4, 'build', 'pv4', 'grid')
os.makedirs(CUTS, exist_ok=True)
os.makedirs(GRID, exist_ok=True)
GW, GH = 700, 900
HT_WIDTH = 1100

PAPER = np.array([238, 230, 210], np.float32)
INKC = np.array([30, 26, 22], np.float32)

PORTRAITS = {
    'roosevelt': dict(photo='archival/ch02_theodore_roosevelt_pach_1904.jpg', crop=(0.0, 0.08, 1.0, 1.0), clahe=2.0,
                      credit='THEODORE ROOSEVELT, c. 1904 (PACH BROS., LOC)', pts=[(105, 715), (110, 620), (140, 540), (190, 500), (250, 470), (290, 450), (275, 420), (258, 390), (245, 345), (238, 300), (232, 250), (230, 200), (236, 150), (255, 115), (290, 95), (340, 85), (400, 92), (450, 115), (478, 150), (488, 200), (487, 245), (495, 262), (490, 300), (470, 330), (462, 365), (472, 385), (500, 410), (560, 440), (620, 480), (660, 540), (675, 620), (678, 715)]),
    'taft': dict(photo='archival/ch02_william_howard_taft_1909.jpg', crop=(0.0, 0.04, 1.0, 1.0), gamma=0.8,
                 credit='WILLIAM HOWARD TAFT, 1909 (LOC)', pts=[(20, 840), (20, 640), (40, 560), (110, 500), (190, 465), (215, 430), (200, 380), (185, 320), (182, 260), (190, 200), (220, 160), (280, 138), (350, 140), (410, 160), (440, 195), (452, 250), (455, 320), (445, 380), (440, 420), (480, 440), (540, 470), (590, 510), (605, 580), (605, 840)]),
    'wilson': dict(photo='archival/ch02_woodrow_wilson_pach_1912.jpg', crop=(0.03, 0.04, 0.97, 0.97), gamma=0.85,
                   credit='WOODROW WILSON, 1912 (PACH BROS., LOC)', pts=[(5, 845), (5, 540), (60, 505), (150, 480), (220, 455), (245, 440), (225, 400), (212, 350), (205, 300), (200, 240), (205, 180), (215, 130), (250, 95), (310, 70), (380, 68), (440, 90), (480, 130), (495, 180), (497, 230), (515, 240), (518, 280), (500, 330), (470, 350), (450, 400), (445, 430), (500, 460), (580, 490), (650, 520), (690, 560), (692, 845)]),
    'platt': dict(photo='archival/ch03_orville_platt_1902.jpg', crop=(0.08, 0.12, 0.96, 1.0), clahe=2.2, gamma=0.72,
                  credit='ORVILLE H. PLATT, 1902 (LOC)', pts=[(20, 860), (25, 650), (60, 560), (140, 500), (200, 470), (205, 430), (185, 400), (165, 330), (155, 260), (150, 215), (165, 150), (200, 110), (260, 90), (320, 92), (370, 120), (400, 160), (410, 210), (418, 250), (395, 300), (385, 360), (385, 400), (370, 450), (390, 470), (460, 490), (540, 520), (600, 580), (640, 680), (660, 860)]),
    'bunau_varilla': dict(photo='archival/ch04_bunau_varilla_minister_of_panama_1903.jpg', crop=(0.1, 0.1, 0.9, 0.8),
                          credit='PHILIPPE BUNAU-VARILLA, 1903-04 (LOC)', pts=[(20, 870), (30, 700), (70, 560), (110, 480), (170, 440), (240, 410), (255, 385), (240, 355), (222, 325), (212, 285), (208, 240), (212, 190), (235, 160), (280, 145), (340, 145), (380, 160), (400, 195), (402, 250), (398, 290), (385, 325), (375, 345), (380, 370), (420, 395), (500, 440), (560, 470), (600, 520), (620, 620), (630, 700), (630, 870)]),
    'hay': dict(photo='../../ep3/img/archival/ch03_john_hay_c1902.jpg', o=(0, 60, 0.575), credit='JOHN HAY, c. 1902 (LOC)',
                pts=[(15, 745), (20, 640), (50, 580), (110, 535), (180, 495), (235, 465), (240, 430), (225, 380), (215, 340),
                     (205, 300), (210, 260), (215, 210), (230, 160), (255, 120), (300, 98), (360, 95), (410, 110), (450, 150),
                     (465, 200), (470, 260), (475, 300), (460, 340), (450, 390), (445, 420), (480, 445), (540, 475),
                     (600, 510), (650, 545), (685, 600), (690, 745)]),
    'monroe': dict(photo='portrait_refs/monroe/monroe_ref02.jpg', crop=(0.12, 0.08, 1.0, 0.98), clahe=2.0,
                   credit='JAMES MONROE, AFTER A PAINTING (LOC)', pts=[(100, 860), (110, 740), (130, 660), (170, 590), (215, 540), (250, 500), (270, 475), (255, 440), (232, 410), (215, 370), (210, 320), (205, 260), (210, 210), (230, 160), (260, 120), (310, 100), (380, 100), (440, 120), (480, 160), (505, 200), (515, 240), (505, 280), (495, 320), (480, 355), (470, 380), (490, 420), (510, 460), (545, 500), (590, 540), (630, 580), (645, 640), (645, 860)]),
    'zelaya': dict(photo='portrait_refs/zelaya/zelaya_ref01.jpg', crop=(0.0, 0.03, 1.0, 0.92),
                   credit='JOSÉ SANTOS ZELAYA, ENGRAVING, 1895 (LOC)', pts=[(60, 780), (40, 620), (30, 580), (80, 540), (150, 490), (190, 450), (195, 420), (185, 360), (165, 340), (160, 290), (170, 265), (160, 210), (165, 160), (190, 120), (240, 95), (300, 85), (360, 90), (410, 120), (440, 160), (455, 210), (440, 240), (440, 290), (430, 340), (450, 380), (430, 420), (405, 460), (450, 500), (520, 540), (570, 580), (590, 650), (600, 720), (600, 780)]),
    'butler_young': dict(photo='portrait_refs/butler_young/butler_young_ref01.jpg', crop=(0.0, 0.05, 1.0, 1.0),
                         credit='SMEDLEY BUTLER, c. 1898 (USMC)', pts=[(20, 890), (20, 760), (40, 620), (70, 550), (120, 500), (200, 465), (250, 440), (255, 410), (240, 380), (232, 340), (222, 280), (218, 220), (222, 170), (235, 130), (270, 95), (320, 85), (380, 92), (430, 130), (450, 180), (450, 250), (440, 260), (445, 290), (430, 320), (410, 330), (400, 380), (405, 420), (450, 455), (530, 490), (600, 530), (630, 600), (645, 700), (650, 890)]),
    'butler_old': dict(photo='archival/ch10_smedley_butler_brigadier_general_1927.jpg', crop=(0.0, 0.0, 1.0, 1.0),
                       credit='SMEDLEY BUTLER, 1927 (USMC ARCHIVES)', pts=[(95, 890), (95, 800), (120, 700), (140, 600), (160, 520), (185, 465), (235, 445), (265, 430), (270, 400), (260, 370), (240, 330), (220, 280), (210, 230), (205, 180), (210, 130), (230, 80), (270, 45), (330, 35), (400, 45), (450, 80), (470, 120), (478, 170), (480, 200), (495, 205), (500, 250), (485, 290), (465, 305), (455, 330), (470, 365), (500, 410), (560, 450), (620, 500), (660, 560), (668, 700), (668, 890)]),
    'villa': dict(photo='portrait_refs/villa/villa_ref03.jpg', crop=(0.0, 0.0, 1.0, 1.0),
                  credit='PANCHO VILLA, 1915 (BAIN COLL., LOC)', pts=[(20, 870), (20, 560), (60, 500), (140, 470), (200, 450), (225, 420), (220, 390), (175, 375), (150, 350), (150, 300), (165, 240), (180, 200), (185, 150), (210, 100), (260, 70), (330, 55), (400, 65), (450, 95), (480, 130), (510, 150), (530, 180), (525, 210), (495, 230), (490, 260), (480, 300), (490, 350), (495, 380), (470, 420), (450, 450), (460, 500), (520, 540), (560, 600), (590, 700), (600, 870)]),
    'huerta': dict(photo='archival/ch07_victoriano_huerta_1913.jpg', crop=(0.04, 0.1, 0.96, 0.98), clahe=2.0, gamma=1.15,
                   credit='VICTORIANO HUERTA, 1913 (BAIN COLL., LOC)', pts=[(15, 785), (15, 420), (30, 390), (100, 365), (180, 340), (220, 315), (235, 300), (232, 260), (215, 240), (210, 200), (225, 180), (235, 140), (260, 95), (310, 70), (360, 68), (410, 90), (435, 130), (440, 170), (435, 200), (440, 215), (430, 250), (410, 290), (405, 340), (420, 360), (500, 390), (580, 430), (610, 480), (635, 560), (640, 650), (640, 785)]),
    'dartiguenave': dict(photo='archival/ch08_president_dartiguenave_haiti_c1915.jpg', crop=(0.04, 0.08, 1.0, 0.96), clahe=2.0, gamma=1.2,
                         credit='PHILIPPE SUDRÉ DARTIGUENAVE, c. 1915 (BAIN COLL., LOC)', pts=[(10, 880), (20, 720), (50, 620), (110, 580), (160, 560), (220, 520), (255, 480), (265, 460), (240, 440), (210, 400), (185, 350), (175, 300), (178, 250), (185, 200), (190, 150), (200, 110), (240, 60), (300, 40), (380, 40), (440, 60), (490, 110), (510, 170), (525, 200), (520, 240), (500, 270), (495, 340), (500, 370), (520, 410), (560, 450), (620, 480), (670, 500), (672, 880)]),
    'peralte': dict(photo='archival/ch09_charlemagne_peralte_portrait.jpg', crop=(0.0, 0.0, 1.0, 1.0),
                    credit='CHARLEMAGNE PÉRALTE, BEFORE 1919', pts=[(20, 890), (40, 860), (110, 810), (125, 770), (105, 720), (90, 620), (80, 560), (50, 500), (40, 440), (60, 420), (50, 330), (50, 250), (80, 180), (110, 100), (140, 40), (190, 15), (260, 15), (330, 30), (400, 70), (470, 100), (560, 150), (600, 220), (620, 300), (600, 380), (560, 450), (600, 470), (610, 500), (570, 560), (530, 620), (500, 720), (490, 800), (560, 860), (600, 890)]),
}


def _o(spec, W0, H0):
    if 'o' in spec:
        return spec['o']
    fx0, fy0, fx1, fy1 = spec['crop']
    cw, chh = (fx1 - fx0) * W0, (fy1 - fy0) * H0
    s = min(GW / cw, GH / chh)
    return fx0 * W0, fy0 * H0, s


def grid(name):
    spec = PORTRAITS[name]
    im = Image.open(os.path.join(IMG, spec['photo'])).convert('RGB')
    ox, oy, s = _o(spec, *im.size)
    W, H = GW, GH
    w, h = int(W / s), int(H / s)
    c = Image.new('RGB', (w, h), (255, 0, 255))
    c.paste(im.crop((int(ox), int(oy), int(ox) + w, int(oy) + h)), (0, 0))
    c = c.resize((W, H), Image.LANCZOS)
    d = ImageDraw.Draw(c)
    fn = ImageFont.load_default()
    for x in range(0, W, 50):
        d.line([(x, 0), (x, H)], fill=(255, 40, 40) if x % 100 == 0 else (60, 200, 255), width=1)
        if x % 100 == 0:
            d.text((x + 2, 2), str(x), fill=(255, 255, 0), font=fn)
    for y in range(0, H, 50):
        d.line([(0, y), (W, y)], fill=(255, 40, 40) if y % 100 == 0 else (60, 200, 255), width=1)
        if y % 100 == 0:
            d.text((2, y + 2), str(y), fill=(255, 255, 0), font=fn)
    if spec.get('pts'):
        d.line([tuple(p) for p in spec['pts']], fill=(0, 255, 0), width=2)
    p = os.path.join(GRID, name + '.jpg')
    c.save(p, quality=85)
    return p


def _mask(spec, H0, W0):
    ox, oy, s = _o(spec, W0, H0)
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
    src = os.path.normpath(os.path.join(IMG, spec['photo']))
    sig = hashlib.md5((json.dumps(spec, sort_keys=True) + str(width) + 'c6v4').encode()).hexdigest()[:8]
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
    from desk_kit4 import Card
    path, w, h = cut_png(name, width)
    a = np.asarray(Image.open(path)).astype(np.float32)
    c = Card(a[..., :3], a[..., 3] / 255, curl=curl, seed=seed, thick=2.0)
    return c



def write_all(names, contact=True):
    sheet = []
    for n in names:
        p, w, h = cut_png(n, HT_WIDTH)
        out = os.path.join(OUTP, f'{n}_ht.png')
        Image.open(p).save(out)
        print(n, out, w, h)
        sheet.append((n, out))
    if contact:
        contact_sheet([n for n, _ in sheet] if names == list(PORTRAITS) else list(PORTRAITS))


def contact_sheet(names):
    ims = []
    for n in names:
        f = os.path.join(OUTP, f'{n}_ht.png')
        if not os.path.exists(f):
            continue
        im = Image.open(f)
        bg = Image.new('RGBA', im.size, (40, 120, 108, 255))
        bg.alpha_composite(im)
        t = bg.convert('RGB')
        t = t.resize((int(t.width * 520 / t.height), 520), Image.LANCZOS)
        cell = Image.new('RGB', (440, 560), (24, 24, 24))
        if t.width > 440:
            t = t.resize((440, int(t.height * 440 / t.width)), Image.LANCZOS)
        cell.paste(t, ((440 - t.width) // 2, 520 - t.height))
        ImageDraw.Draw(cell).text((8, 538), n, fill=(255, 230, 120), font=ImageFont.load_default())
        ims.append(cell)
    cols = 5
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (440 * cols, 560 * rows), (24, 24, 24))
    for i, c in enumerate(ims):
        sh.paste(c, ((i % cols) * 440, (i // cols) * 560))
    out = os.path.join(OUTP, 'portraits_ht_contact.jpg')
    sh.save(out, quality=88)
    print(out)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a and a[0] == 'grid':
        for n in a[1:] or list(PORTRAITS):
            print(grid(n))
    else:
        write_all(a or list(PORTRAITS))
