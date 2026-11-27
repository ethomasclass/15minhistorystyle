"""The Preacher's pictures as old photographs dropping onto a wooden tabletop (Nov 26).

A new flat, vector-style tabletop in the series' poster look (planks in two or three flat browns, long faceted grain
bands, a few knots, dark seams, light from the upper left), and the Flow plates turned into vintage prints: a warm white
border, a sepia age, crinkled paper (creases with a light and a dark side), worn corners. Each print drops in on its line
(it falls from above the lens, its shadow tightening as it lands, a small settle), the earlier ones stay where they fell,
and the camera glides to each new one and creeps in while it's talked about.

  python tools/photo_desk.py            -> renders/tests/pitch2/photo_desk.mp4
  python tools/photo_desk.py --still N  -> a still of print N landed, in build/photo_desk/
"""
import json, math, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
SRC = os.path.join(EP, 'flow', 'in', 'pitch2')
OUT = os.path.join(EP, 'renders', 'tests', 'pitch2', 'photo_desk.mp4')
B = os.path.join(EP, 'build', 'photo_desk')
os.makedirs(B, exist_ok=True)
W, H, FPS = 1920, 1080, 30
WW, WH = 4400, 2600                                  # the tabletop (world px)
WORDS = json.load(open(os.path.join(EP, 'public', 'audio', 'ch04_the_pitch_meeting.words.json'), encoding='utf-8'))['words']
nm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace('ʻ', ''))


def t_of(phrase):
    p = [nm(x) for x in phrase.split()]
    toks = [nm(w['w']) for w in WORDS]
    for k in range(len(toks) - len(p) + 1):
        if toks[k:k + len(p)] == p:
            return WORDS[k]['s']
    raise KeyError(phrase)


# image, cue phrase, centre on the table (world px), rotation (deg), print width (world px)
PRINTS = [   # (Nov 26) a pile: each one lands on top of the last, a little off and turned
    ('p1_arrival_1820.jpg', 'was already old', (2080, 1260), -4.0, 1500),
    ('p2_kapu_ends_1819.jpg', 'the year after', (2330, 1330), 3.5, 1500),
    ('p3_kaahumanu.jpg', 'Many Hawaiian chiefs', (2140, 1360), -2.5, 1500),
    ('p4_mission_school.jpg', 'The missionaries built', (2300, 1250), 5.0, 1500),
    ('p5_hula_set_aside.jpg', 'They also pushed', (2120, 1300), -6.0, 1500),
    ('p6_adviser.jpg', 'and some of them became', (2290, 1370), 2.0, 1500),
    ('p7_son_plantation.jpg', 'Their children stayed', (2160, 1280), -3.0, 1500),
    ('p8_three_generations.jpg', "There's an old line", (2220, 1320), 1.0, 1600),
]
T0 = t_of('In Hawaiʻi, that pitch') - 0.05
T1 = t_of("We'll meet missionaries") - 0.05 + 1.0
LEAD = 0.3                                           # the print starts falling this long before its cue word
FALL = 0.42


# ---------------------------------------------------------------- the tabletop
def tabletop():
    rng = np.random.default_rng(4)
    im = Image.new('RGB', (WW, WH), '#6b4128')
    d = ImageDraw.Draw(im)
    PL = [(150, 92, 58), (139, 84, 52), (160, 101, 64), (131, 79, 49), (146, 89, 56)]
    ph = 330
    y = 0
    k = 0
    while y < WH:
        base = PL[k % len(PL)]
        d.rectangle([0, y, WW, y + ph], fill=base)
        # grain: long flat bands, a shade lighter or darker, gently waving, faceted (straight segments)
        for g in range(9):
            gy = y + rng.uniform(20, ph - 20)
            amp, per, ph0 = rng.uniform(6, 22), rng.uniform(700, 1600), rng.uniform(0, 6.28)
            thick = rng.uniform(5, 16)
            shade = rng.choice([-14, -9, 8, 12])
            col = tuple(int(np.clip(c + shade, 0, 255)) for c in base)
            xs = np.arange(-100, WW + 200, 120)
            top = [(x, gy + amp * math.sin(x / per * 6.28 + ph0)) for x in xs]
            bot = [(x, yy + thick * (0.6 + 0.4 * math.sin(x / 900 + g))) for x, yy in top][::-1]
            d.polygon(top + bot, fill=col)
        # a knot or two: concentric flat rings
        for _ in range(rng.integers(0, 2) + (1 if k % 3 == 0 else 0)):
            kx, ky = rng.uniform(200, WW - 200), y + rng.uniform(80, ph - 80)
            for r, sh in ((60, -22), (42, -10), (26, -30), (12, -40)):
                col = tuple(int(np.clip(c + sh, 0, 255)) for c in base)
                d.ellipse([kx - r * 2.2, ky - r, kx + r * 2.2, ky + r], fill=col)
        # the seam: a dark line, a light lip under it (the plank edge catching the light)
        d.rectangle([0, y + ph - 6, WW, y + ph], fill=(70, 40, 24))
        d.rectangle([0, y + ph, WW, y + ph + 3], fill=tuple(int(c * 1.12) for c in base))
        # plank ends, staggered
        for ex in np.arange(rng.uniform(300, 1400), WW, rng.uniform(1700, 2600)):
            d.rectangle([ex, y, ex + 5, y + ph - 6], fill=(78, 46, 28))
        y += ph
        k += 1
    a = np.asarray(im).astype(np.float32)
    yy, xx = np.mgrid[0:WH, 0:WW].astype(np.float32)
    light = 1.08 - 0.22 * ((xx / WW) * 0.55 + (yy / WH) * 0.45)        # light from the upper left
    vig = 1 - 0.18 * (((xx - WW / 2) / (WW / 2)) ** 2 + ((yy - WH / 2) / (WH / 2)) ** 2)
    a *= (light * vig)[..., None]
    a += nd.gaussian_filter(rng.normal(0, 1, (WH, WW)), 0.9)[..., None] * 2.5       # a faint print grain
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ---------------------------------------------------------------- a vintage print
def vintage(path, width, seed):
    rng = np.random.default_rng(seed)
    pic = Image.open(path).convert('RGB')
    iw = int(width * 0.9)
    pic = pic.resize((iw, int(iw * pic.size[1] / pic.size[0])), Image.LANCZOS)
    bd = int(width * 0.05)
    pw, phh = iw + 2 * bd, pic.size[1] + 2 * bd + int(width * 0.03)       # a deeper bottom border, like an old print
    a = np.full((phh, pw, 3), (238, 231, 214), np.float32)
    p = np.asarray(pic).astype(np.float32)
    # age: toward sepia, a little faded, warmer in the shadows, darker at the edges
    lum = p.mean(-1, keepdims=True)
    sep = lum * np.array([1.07, 0.97, 0.80]) + np.array([12, 6, -4])
    p = p * 0.62 + sep * 0.38
    p = p * 0.9 + 22
    yy, xx = np.mgrid[0:p.shape[0], 0:p.shape[1]].astype(np.float32)
    vg = 1 - 0.16 * (((xx - p.shape[1] / 2) / (p.shape[1] / 2)) ** 4 + ((yy - p.shape[0] / 2) / (p.shape[0] / 2)) ** 4)
    p *= vg[..., None]
    a[bd:bd + p.shape[0], bd:bd + p.shape[1]] = p
    # crinkles: a few creases across the whole print, each a light ridge with a dark side, and a soft wobble
    sh = np.zeros((phh, pw), np.float32)
    Y, X = np.mgrid[0:phh, 0:pw].astype(np.float32)
    for c in range(rng.integers(4, 7)):
        ang = rng.uniform(0, math.pi)
        nx, ny = math.cos(ang), math.sin(ang)
        off = rng.uniform(-0.35, 0.35) * pw
        dist = (X - pw / 2) * nx + (Y - phh / 2) * ny - off
        dist += 6 * np.sin((X * ny - Y * nx) / rng.uniform(40, 90))           # creases aren't ruler-straight
        w_ = rng.uniform(2.0, 4.5)
        sh += rng.uniform(5, 10) * (np.exp(-(dist / w_) ** 2) - np.exp(-((dist + 2.5 * w_) / w_) ** 2))
    sh += nd.gaussian_filter(rng.normal(0, 1, (phh, pw)), 6) * 9                # a soft unevenness in the paper
    sh += nd.gaussian_filter(rng.normal(0, 1, (phh, pw)), 0.7) * 2.5            # paper tooth
    a += sh[..., None]
    alpha = np.ones((phh, pw), np.float32)
    # worn corners: round them off a little and darken the edge
    r = int(width * 0.012)
    for cx, cy in ((r, r), (pw - r - 1, r), (r, phh - r - 1), (pw - r - 1, phh - r - 1)):
        m = ((X - cx) ** 2 + (Y - cy) ** 2 > r * r) & (np.abs(X - cx) <= r) & (np.abs(Y - cy) <= r) & \
            (((X < cx) if cx < pw / 2 else (X > cx)) & ((Y < cy) if cy < phh / 2 else (Y > cy)))
        alpha[m] = 0
    edge = np.minimum.reduce([X, Y, pw - 1 - X, phh - 1 - Y])
    a *= (1 - 0.12 * np.exp(-edge / 5))[..., None]
    # ---- heavier damage (Nov 26): stronger creases, a dog-eared corner, a torn edge, stains, scratches, foxing, fading
    # deeper creases: two or three long folds that break the print (a hard light/dark pair)
    for c in range(rng.integers(2, 4)):
        ang = rng.uniform(0, math.pi)
        nx, ny = math.cos(ang), math.sin(ang)
        off = rng.uniform(-0.3, 0.3) * pw
        dist = (X - pw / 2) * nx + (Y - phh / 2) * ny - off + 4 * np.sin((X * ny - Y * nx) / 60.0)
        a += (14 * np.exp(-(dist / 2.2) ** 2) - 22 * np.exp(-((dist + 4) / 3.0) ** 2))[..., None]
        a *= (1 - 0.05 * (dist < 0))[..., None]                            # one side of the fold sits a touch darker
    # water and coffee stains: soft rings, a tide line darker than the middle
    for s_ in range(rng.integers(1, 3)):
        sx, sy, sr = rng.uniform(0.1, 0.9) * pw, rng.uniform(0.1, 0.9) * phh, rng.uniform(0.08, 0.2) * pw
        wob = 1 + 0.08 * np.sin(np.arctan2(Y - sy, X - sx) * rng.integers(3, 7) + rng.uniform(0, 6))
        rr = np.sqrt((X - sx) ** 2 + (Y - sy) ** 2) / (sr * wob)
        inside = np.clip(1 - rr, 0, 1) ** 0.5
        ring = np.exp(-((rr - 1) / 0.07) ** 2) * 0.55
        tint = np.array([-10, -22, -40], np.float32)                        # brown
        a += (inside * 0.35 + ring * 1.0)[..., None] * tint
    # foxing: small rusty spots, mostly near the edges
    for f_ in range(rng.integers(25, 60)):
        fx, fy = rng.uniform(0, pw), rng.uniform(0, phh)
        if rng.random() < 0.6:
            fx = rng.choice([rng.uniform(0, pw * 0.15), rng.uniform(pw * 0.85, pw)])
        fr = rng.uniform(1.5, 6)
        spot = np.exp(-((X - fx) ** 2 + (Y - fy) ** 2) / (2 * fr * fr))
        a += spot[..., None] * np.array([-15, -35, -55], np.float32) * rng.uniform(0.4, 1.0)
    # scratches: thin light hairlines across the picture
    for s_ in range(rng.integers(6, 14)):
        x1, y1 = rng.uniform(0, pw), rng.uniform(0, phh)
        ang = rng.uniform(0, math.pi)
        ln = rng.uniform(0.08, 0.35) * pw
        x2, y2 = x1 + ln * math.cos(ang), y1 + ln * math.sin(ang)
        dx_, dy_ = x2 - x1, y2 - y1
        tpar = np.clip(((X - x1) * dx_ + (Y - y1) * dy_) / (dx_ * dx_ + dy_ * dy_), 0, 1)
        dd = np.sqrt((X - (x1 + tpar * dx_)) ** 2 + (Y - (y1 + tpar * dy_)) ** 2)
        a += (np.exp(-(dd / 0.8) ** 2) * rng.uniform(25, 55))[..., None]
    # fading: a patch where the picture has washed out toward the paper
    fx, fy = rng.uniform(0.2, 0.8) * pw, rng.uniform(0.2, 0.8) * phh
    fade = np.exp(-(((X - fx) / (0.35 * pw)) ** 2 + ((Y - fy) / (0.3 * phh)) ** 2)) * rng.uniform(0.15, 0.3)
    a = a * (1 - fade[..., None]) + np.array([232, 222, 200], np.float32) * fade[..., None]
    # a dog-eared corner: folded over (the back of the paper shows, with a shadow under the fold)
    corner = rng.integers(0, 4)
    fs = rng.uniform(0.07, 0.12) * pw
    cxs, cys = (0 if corner in (0, 2) else pw), (0 if corner in (0, 1) else phh)
    sxs, sys_ = (1 if cxs == 0 else -1), (1 if cys == 0 else -1)
    u_ = (X - cxs) * sxs + (Y - cys) * sys_                                  # distance in from the corner along the diagonal
    folded = u_ < fs
    flap = (u_ >= fs) & (u_ < fs * 2) & ((X - cxs) * sxs < fs * 2) & ((Y - cys) * sys_ < fs * 2)
    a[flap] = a[flap] * 0.82                                                 # the flap's shadow on the print
    flapz = (u_ >= fs) & (u_ < fs * 1.6) & ((X - cxs) * sxs < fs) & ((Y - cys) * sys_ < fs)
    a[flapz] = np.array([214, 204, 182], np.float32)                         # the back of the paper, folded over
    alpha[folded] = 0
    # a torn nick out of one edge
    side = rng.integers(0, 4)
    tpos, tlen, tdep = rng.uniform(0.2, 0.8), rng.uniform(0.06, 0.12), rng.uniform(0.02, 0.035)
    along = (X / pw) if side in (0, 1) else (Y / phh)
    depth = (Y / phh) if side == 0 else ((phh - 1 - Y) / phh) if side == 1 else (X / pw) if side == 2 else ((pw - 1 - X) / pw)
    jag = tdep * (1 - ((along - tpos) / (tlen / 2)) ** 2) * (0.75 + 0.25 * np.sin(along * 140 + 1.7) + 0.12 * np.sin(along * 410))
    tear = (np.abs(along - tpos) < tlen / 2) & (depth < jag)
    alpha[tear] = 0
    rim = nd.binary_dilation(tear, iterations=3) & ~tear
    a[rim] = np.array([240, 234, 220], np.float32)                           # the torn paper's white fibre edge
    rgba = np.dstack([np.clip(a, 0, 255), alpha * 255]).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA')


def shadow_of(print_rgba, blur):
    al = print_rgba.split()[-1]
    pad = int(blur * 3) + 4
    s = Image.new('L', (print_rgba.size[0] + 2 * pad, print_rgba.size[1] + 2 * pad), 0)
    s.paste(al, (pad, pad))
    return s.filter(ImageFilter.GaussianBlur(blur)), pad


# ---------------------------------------------------------------- the camera and the drops
def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def build():
    table = tabletop()
    prints = []
    for i, (img, cue, (cx, cy), rot, pw) in enumerate(PRINTS):
        pr = vintage(os.path.join(SRC, img), pw, seed=20 + i).rotate(rot, resample=Image.BICUBIC, expand=True)
        sh_land, pad_l = shadow_of(pr, 10)
        sh_fly, pad_f = shadow_of(pr.resize((pr.size[0] // 2, pr.size[1] // 2)), 14)
        prints.append(dict(img=pr, c=(cx, cy), t=t_of(cue) - T0 - LEAD, sh=(sh_land, pad_l), shf=(sh_fly, pad_f)))
    return table, prints


def camera(t, prints):
    """(Nov 26) the view holds wide on the pile with a slow creep in; on the last print it drifts to the grandson and
    the gold. Always kept inside the tabletop so no edge ever shows"""
    T = T1 - T0
    u = ease(t / T)
    cx, cy, w = 2210, 1310, 3300 - 330 * u
    last = prints[-1]
    if t > last['t']:
        v = ease((t - last['t'] - 0.4) / max(0.5, T - last['t'] - 0.4))
        cx += 230 * v
        cy += 20 * v
        w *= 1 - 0.15 * v
    h = w * H / W
    cx = min(max(cx, w / 2 + 2), WW - w / 2 - 2)
    cy = min(max(cy, h / 2 + 2), WH - h / 2 - 2)
    return cx, cy, w


def frame(table, prints, t):
    cx, cy, vw = camera(t, prints)
    vh = vw * H / W
    x0, y0 = cx - vw / 2, cy - vh / 2
    s = W / vw
    view = table.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.BILINEAR).convert('RGBA')
    for k, p in enumerate(prints):
        # (Nov 26, the user's "true drop") each print falls in from above the top of the frame, speeding up, lands on its
        # cue with a small hop and a settling wobble; its shadow gathers on the table under where it will land
        u = (t - p['t']) / FALL
        if u < 0:
            continue
        uu = min(1.0, u)
        fall = uu * uu                                   # it accelerates as it falls
        tl = t - p['t'] - FALL                           # time since it landed
        hop = 0.0
        if 0 <= tl < 0.22:
            hop = math.sin(tl / 0.22 * math.pi) * 22 * s
        tilt = (7.0 if k % 2 else -7.0) * (1 - fall)
        if tl >= 0:
            tilt += (1.6 if k % 2 else -1.6) * math.exp(-tl / 0.12) * math.sin(tl / 0.12 * math.pi)
        scale = (1.0 + 0.05 * (1 - fall)) * s
        img = p['img']
        iw, ih = int(img.size[0] * scale), int(img.size[1] * scale)
        pcx, pcy = (p['c'][0] - x0) * s, (p['c'][1] - y0) * s
        top = -(pcy + ih / 2 + 60)                       # fully above the frame
        dy = top * (1 - fall) - hop
        # shadow on the table at the landing spot: faint and wide while the print is high, tight once it's down
        sh, pad = p['sh']
        off = (10 + 40 * (1 - fall)) * s
        sk = scale * (1 + 0.12 * (1 - fall))
        shw, shh = int(sh.size[0] * sk), int(sh.size[1] * sk)
        shi = sh.resize((max(1, shw), max(1, shh)), Image.BILINEAR)
        shi = shi.point(lambda v: int(v * (0.55 * fall + 0.06)))
        sxy = (int(pcx - shw / 2 + off), int(pcy - shh / 2 + off * 1.3 - hop * 0.3))
        dark = Image.new('RGBA', shi.size, (20, 10, 4, 0))
        dark.putalpha(shi)
        _paste_clip(view, dark, sxy)
        pim = img.resize((max(1, iw), max(1, ih)), Image.BILINEAR)
        if abs(tilt) > 0.05:
            pim = pim.rotate(tilt, resample=Image.BICUBIC, expand=True)
        _paste_clip(view, pim, (int(pcx - pim.size[0] / 2), int(pcy + dy - pim.size[1] / 2)))
    return view.convert('RGB')


def _paste_clip(dst, src, xy):
    x, y = xy
    sx0, sy0 = max(0, -x), max(0, -y)
    x, y = max(0, x), max(0, y)
    w = min(src.size[0] - sx0, dst.size[0] - x)
    h = min(src.size[1] - sy0, dst.size[1] - y)
    if w > 0 and h > 0:
        dst.alpha_composite(src.crop((sx0, sy0, sx0 + w, sy0 + h)), (x, y))


def main():
    table, prints = build()
    if '--still' in sys.argv:
        i = int(sys.argv[sys.argv.index('--still') + 1])
        for tt in (prints[i]['t'] + 0.1, prints[i]['t'] + 0.6):
            frame(table, prints, tt).save(os.path.join(B, f'still_{i}_{tt:.1f}.png'))
        return
    n = int(round((T1 - T0) * FPS))
    grain = [nd.gaussian_filter(np.random.default_rng(k).normal(0, 1, (H, W)), 0.8).astype(np.float32)[..., None] * 2.5 for k in range(4)]
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', OUT],
                         stdin=subprocess.PIPE)
    for f in range(n):
        fr = np.asarray(frame(table, prints, f / FPS)).astype(np.float32) + grain[(f // 3) % 4]   # the grain boils on 3s
        p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close()
    p.wait()
    print(OUT, n, 'frames', round(T1 - T0, 2), 's')


if __name__ == '__main__':
    main()
