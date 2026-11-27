"""Living plates: the Flow illustrations brought to life in code, in their own flat poster language, so they don't sit on
screen as raw stills. Each plate gets a few small, motivated movements (water, clouds, palms, cane, smoke, a pendulum,
canoes, dust in the light, a glint on the gold), a print grain that "boils" on twos like a screen print, and the slow
camera push of tools/plate_push.py. Everything is drawn from the plate's own pixels or in its palette.

  python tools/plate_anim.py <name> <image> <out.mp4> <seconds> z0 z1 cx0 cy0 cx1 cy1
  (the effects for <name> are set in PLATES below; coordinates are on the plate scaled to 1920x1080)
"""
import math, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

W, H, FPS = 1920, 1080, 30
TAU = 2 * math.pi


# ---------------------------------------------------------------- helpers
def warp(img, box, dx, dy, mask=None):
    """displace a region by per-pixel offsets (arrays the size of the box); mask limits where the result is used"""
    x0, y0, x1, y1 = box
    sub = img[y0:y1, x0:x1]
    yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(np.float32)
    out = np.stack([nd.map_coordinates(sub[..., c], [yy - dy, xx - dx], order=1, mode='nearest') for c in range(3)], -1)
    if mask is not None:
        m = mask[..., None]
        out = out * m + sub * (1 - m)
    img[y0:y1, x0:x1] = out


def fill_hole(sub, hole, sigma=9):
    """paint over a hole with the blurred colour of what surrounds it (normalized convolution)"""
    keep = (~hole).astype(np.float32)
    num = np.stack([nd.gaussian_filter(sub[..., c] * keep, sigma) for c in range(3)], -1)
    den = nd.gaussian_filter(keep, sigma)[..., None] + 1e-4
    out = sub.copy()
    out[hole] = (num / den)[hole]
    return out


def colour_dist(a, col):
    return np.sqrt(((a - np.array(col, np.float32)) ** 2).sum(-1))


def soft_disc(h, w, cx, cy, r):
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
    return np.clip(1 - (d - r * 0.6) / (r * 0.4 + 1e-3), 0, 1)


# ---------------------------------------------------------------- effects (each: setup(base) once, then apply(img, t))
class Grain:
    """a print grain that changes every 3 frames (12 fps-ish boil), very light"""
    def __init__(s, amp=3.0):
        s.amp = amp
        rng = np.random.default_rng(1)
        s.tiles = [nd.gaussian_filter(rng.normal(0, 1, (H, W)), 0.8).astype(np.float32) for _ in range(4)]

    def apply(s, img, t, f):
        img += s.tiles[(f // 3) % 4][..., None] * s.amp


class Clouds:
    """cloud pixels (light, in the box) drift sideways; the sky closes in behind them"""
    def __init__(s, box, speed=6.0, light=200):
        s.box, s.speed, s.light = box, speed, light

    def setup(s, base):
        x0, y0, x1, y1 = s.box
        sub = base[y0:y1, x0:x1]
        s.m = (sub.mean(-1) > s.light) & ((sub.max(-1) - sub.min(-1)) < 70)
        s.m = nd.binary_closing(nd.binary_opening(s.m, iterations=2), iterations=3)
        s.sky = fill_hole(sub, nd.binary_dilation(s.m, iterations=3), 25)

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        sub = img[y0:y1, x0:x1]
        d = s.speed * t
        sh = nd.shift(sub, (0, d, 0), order=1, mode='nearest')
        mm = nd.shift(s.m.astype(np.float32), (0, d), order=1, mode='constant')[..., None]
        base = np.where(s.m[..., None], s.sky, sub)
        img[y0:y1, x0:x1] = base * (1 - mm) + sh * mm


class Sway:
    """plants bend from a base line: the offset grows with height above the base, a slow travelling wave"""
    def __init__(s, box, amp=3.0, period=3.2, base=None, wave=0.004):
        s.box, s.amp, s.period, s.base, s.wave = box, amp, period, base, wave

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        h = y1 - y0
        yy, xx = np.mgrid[0:h, 0:x1 - x0].astype(np.float32)
        base = (s.base - y0) if s.base else h
        lift = np.clip((base - yy) / max(1, base), 0, 1) ** 1.6
        dx = s.amp * lift * np.sin(TAU * t / s.period - (xx + x0) * s.wave)
        warp(img, s.box, dx, 0 * dx)


class Water:
    """flat-shaded water: a slow horizontal shimmer of its facets and light dashes that come and go"""
    def __init__(s, box, col, tol=45, amp=1.6, dashes=14, dash_col=(225, 228, 214), seed=3):
        s.box, s.col, s.tol, s.amp, s.n, s.dc, s.seed = box, col, tol, amp, dashes, dash_col, seed

    def setup(s, base):
        x0, y0, x1, y1 = s.box
        s.m = (colour_dist(base[y0:y1, x0:x1], s.col) < s.tol).astype(np.float32)
        s.m = nd.gaussian_filter(nd.binary_erosion(s.m > 0.5, iterations=2).astype(np.float32), 1.0)
        rng = np.random.default_rng(s.seed)
        s.d = [(rng.uniform(x0, x1), rng.uniform(y0 + 10, y1 - 10), rng.uniform(25, 70), rng.uniform(0, 1), rng.uniform(3, 6))
               for _ in range(s.n)]

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(np.float32)
        dx = s.amp * np.sin(yy / 7.0 + t * 1.9) * np.sin(xx / 140.0 + t * 0.6)
        warp(img, s.box, dx, 0 * dx, s.m)
        for (cx, cy, ln, ph, per) in s.d:                     # light dashes: fade in, drift, fade out
            u = (t / per + ph) % 1.0
            a = math.sin(math.pi * u) ** 2 * 0.55
            xa, ya = int(cx + 18 * u - x0), int(cy - y0)
            l = int(ln * (0.6 + 0.4 * math.sin(math.pi * u)))
            if 0 <= ya < y1 - y0 - 2:
                xs, xe = max(0, xa - l // 2), min(x1 - x0, xa + l // 2)
                seg = img[y0 + ya:y0 + ya + 3, x0 + xs:x0 + xe]
                mm = s.m[ya:ya + 3, xs:xe][..., None] * a
                img[y0 + ya:y0 + ya + 3, x0 + xs:x0 + xe] = seg * (1 - mm) + np.array(s.dc, np.float32) * mm


class Mover:
    """an element (a canoe, a distant ship) slides along on the water: lifted out of the plate (the hole is painted with
    the water around it) and laid back in at its moving position, with a small bob. The element is the connected shape
    (not water-coloured) under the pick point, inside the search box."""
    def __init__(s, box, bg, pick, tol=48, vx=8.0, bob=1.5, bob_period=2.6, phase=0.0):
        s.box, s.bg, s.pick, s.tol, s.vx, s.bob, s.bp, s.ph = box, bg, pick, tol, vx, bob, bob_period, phase

    def setup(s, base):
        x0, y0, x1, y1 = s.box
        sub = base[y0:y1, x0:x1]
        m = colour_dist(sub, s.bg) > s.tol
        m = nd.binary_closing(m, iterations=5)
        lab, k = nd.label(m)
        want = {lab[py - y0, px - x0] for px, py in s.pick} - {0}
        m = np.isin(lab, list(want))
        s.m = nd.binary_dilation(m, iterations=3)
        s.cut = sub.copy()
        s.alpha = nd.gaussian_filter(s.m.astype(np.float32), 0.8)
        s.hole = fill_hole(sub, nd.binary_dilation(s.m, iterations=3), 11)

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        dx = s.vx * t
        dy = s.bob * math.sin(TAU * t / s.bp + s.ph)
        img[y0:y1, x0:x1] = np.where(s.m[..., None], s.hole, img[y0:y1, x0:x1])
        pad = int(abs(dx)) + 4
        X0, X1 = max(0, x0 - pad), min(W, x1 + pad)
        Y0, Y1 = max(0, y0 - 6), min(H, y1 + 6)
        cut = np.zeros((Y1 - Y0, X1 - X0, 3), np.float32)
        al = np.zeros((Y1 - Y0, X1 - X0), np.float32)
        cut[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = s.cut
        al[y0 - Y0:y1 - Y0, x0 - X0:x1 - X0] = s.alpha
        cut = nd.shift(cut, (dy, dx, 0), order=1)
        al = nd.shift(al, (dy, dx), order=1)[..., None]
        img[Y0:Y1, X0:X1] = img[Y0:Y1, X0:X1] * (1 - al) + cut * al


class Smoke:
    """painted smoke (the light pixels in the box) churns: a rising wavy warp"""
    def __init__(s, box, light=190, amp=4.0):
        s.box, s.light, s.amp = box, light, amp

    def setup(s, base):
        x0, y0, x1, y1 = s.box
        sub = base[y0:y1, x0:x1]
        s.m = nd.gaussian_filter(((sub.mean(-1) > s.light).astype(np.float32)), 3)

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(np.float32)
        h = y1 - y0
        k = 1 - yy / h                                         # more movement higher up
        dx = s.amp * k * np.sin(yy / 22.0 + t * 1.4) + 3 * k * t
        dy = -1.5 * np.sin(xx / 30.0 + t * 1.1) * k
        warp(img, s.box, dx, dy, np.clip(s.m * 1.5, 0, 1))


class Pendulum:
    """a clock pendulum swings: the bob and rod (box) rotate about the pivot"""
    def __init__(s, box, pivot, bg_box, deg=7.0, period=2.0):
        s.box, s.pivot, s.bgb, s.deg, s.period = box, pivot, bg_box, deg, period

    def setup(s, base):
        x0, y0, x1, y1 = s.box
        s.cut = base[y0:y1, x0:x1].copy()
        bx0, by0, bx1, by1 = s.bgb
        wall = base[by0:by1, bx0:bx1].reshape(-1, 3)
        s.wall = np.median(wall, 0)
        s.m = colour_dist(s.cut, s.wall) > 30

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        a = math.radians(s.deg * math.sin(TAU * t / s.period))
        sub = img[y0:y1, x0:x1]
        sub[s.m] = s.wall
        px, py = s.pivot[0] - x0, s.pivot[1] - y0
        yy, xx = np.mgrid[0:y1 - y0, 0:x1 - x0].astype(np.float32)
        ca, sa = math.cos(-a), math.sin(-a)
        sx = px + (xx - px) * ca - (yy - py) * sa
        sy = py + (xx - px) * sa + (yy - py) * ca
        rot = np.stack([nd.map_coordinates(s.cut[..., c], [sy, sx], order=1, mode='constant', cval=-1) for c in range(3)], -1)
        mk = nd.map_coordinates(s.m.astype(np.float32), [sy, sx], order=1, mode='constant')[..., None]
        img[y0:y1, x0:x1] = sub * (1 - mk) + rot * mk


class Motes:
    """dust in a shaft of light: a few soft specks drifting and turning slowly"""
    def __init__(s, box, n=40, col=(255, 240, 205), seed=5, size=(1.2, 3.0)):
        s.box, s.n, s.col = box, n, np.array(col, np.float32)
        rng = np.random.default_rng(seed)
        x0, y0, x1, y1 = box
        s.p = [(rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(*size), rng.uniform(0, TAU), rng.uniform(4, 9),
                rng.uniform(-6, 6), rng.uniform(-9, -3)) for _ in range(n)]

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        for (px, py, r, ph, per, vx, vy) in s.p:
            x = x0 + (px - x0 + vx * t + 8 * math.sin(t / per * TAU + ph)) % (x1 - x0)
            y = y0 + (py - y0 + vy * t) % (y1 - y0)
            a = 0.18 + 0.32 * (0.5 + 0.5 * math.sin(t * 1.3 + ph))
            R = int(r * 2 + 2)
            xi, yi = int(x), int(y)
            if R <= xi < W - R and R <= yi < H - R:
                d = soft_disc(2 * R + 1, 2 * R + 1, R + (x - xi), R + (y - yi), r)[..., None] * a
                img[yi - R:yi + R + 1, xi - R:xi + R + 1] = img[yi - R:yi + R + 1, xi - R:xi + R + 1] * (1 - d) + s.col * d


class Dapple:
    """light through a thatched roof: soft patches of brighter light drift slowly over the box"""
    def __init__(s, box, n=7, gain=0.07, seed=9):
        s.box, s.n, s.g = box, n, gain
        rng = np.random.default_rng(seed)
        x0, y0, x1, y1 = box
        s.b = [(rng.uniform(x0, x1), rng.uniform(y0, y1), rng.uniform(60, 160), rng.uniform(0, TAU)) for _ in range(n)]

    def apply(s, img, t, f):
        x0, y0, x1, y1 = s.box
        h, w = y1 - y0, x1 - x0
        yy, xx = np.mgrid[0:h:4, 0:w:4].astype(np.float32)
        g = np.zeros_like(xx)
        for (bx, by, r, ph) in s.b:
            cx = bx - x0 + 25 * math.sin(t * 0.35 + ph)
            cy = by - y0 + 12 * math.cos(t * 0.27 + ph)
            g += np.exp(-((xx * 4 - cx) ** 2 + (yy * 4 - cy) ** 2) / (2 * r * r))
        g = nd.zoom(g, (h / g.shape[0], w / g.shape[1]), order=1)[:h, :w]
        img[y0:y1, x0:x1] *= (1 + s.g * np.clip(g, 0, 1.5))[..., None]


class Glint:
    """a four-point sparkle on the gold at a moment (seconds), flat-drawn"""
    def __init__(s, points, at, dur=0.7, col=(255, 246, 210)):
        s.pts, s.at, s.dur, s.col = points, at, dur, np.array(col, np.float32)

    def apply(s, img, t, f):
        for i, (x, y, size) in enumerate(s.pts):
            u = (t - s.at - i * 0.18) / s.dur
            if not 0 < u < 1:
                continue
            k = math.sin(math.pi * u)
            L, th = int(size * k) + 1, max(1, int(2 * k))
            for (ddx, ddy) in ((1, 0), (0, 1)):
                for j in range(-L, L + 1):
                    a = (1 - abs(j) / (L + 1)) * k
                    xx, yy = int(x + ddx * j), int(y + ddy * j)
                    img[yy - th // 2:yy + th // 2 + 1, xx - th // 2:xx + th // 2 + 1] = \
                        img[yy - th // 2:yy + th // 2 + 1, xx - th // 2:xx + th // 2 + 1] * (1 - a) + s.col * a


# ---------------------------------------------------------------- the plates
SEA = (111, 153, 151)
PLATES = {
    'p1_arrival': lambda: [
        Clouds((20, 20, 900, 420), 7.0), Clouds((1180, 60, 1900, 300), -5.0),
        Water((40, 640, 1880, 1050), (112, 152, 150), tol=40),
        Mover((60, 818, 1260, 1032), (112, 152, 150), [(300, 880)], vx=7, phase=0.0),
        Mover((60, 818, 1260, 1032), (112, 152, 150), [(560, 975)], vx=9, phase=1.3),
        Mover((60, 818, 1260, 1032), (112, 152, 150), [(1000, 885)], vx=-6, phase=2.1),
        Sway((900, 350, 1900, 720), amp=2.5, base=700)],
    'p2_kapu': lambda: [Sway((0, 300, 1920, 760), amp=2.0, base=760), Dapple((0, 500, 1920, 1080), gain=0.06)],
    'p3_kaahumanu': lambda: [Sway((60, 330, 300, 540), amp=2.5, base=540), Sway((1460, 360, 1760, 560), amp=2.5, base=560),
                             Motes((600, 250, 1320, 900), n=45)],
    'p4_school': lambda: [Clouds((20, 400, 1900, 560), 5.0, light=205), Sway((0, 400, 900, 900), amp=2.0, base=900),
                          Dapple((100, 600, 1900, 1080), gain=0.06), Water((0, 660, 700, 760), (120, 160, 160), tol=40, dashes=5)],
    'p5_hula': lambda: [Clouds((300, 320, 1700, 560), 5.0, light=205), Dapple((0, 600, 1920, 1080), gain=0.08)],
    'p6_adviser': lambda: [Pendulum((500, 200, 580, 340), (538, 205), (440, 120, 640, 200), deg=6, period=2.2),
                           Mover((1000, 500, 1320, 590), (95, 150, 160), [(1095, 545)], vx=3, bob=0.6),
                           Mover((1000, 500, 1320, 590), (95, 150, 160), [(1230, 550)], vx=-2, bob=0.6, phase=1.0),
                           Sway((760, 420, 1040, 760), amp=2.0, base=760), Motes((700, 260, 1600, 900), n=35)],
    'p7_son': lambda: [Smoke((880, 0, 1240, 300), light=200, amp=5), Clouds((1150, 60, 1900, 390), -6.0),
                       Sway((930, 220, 1900, 1010), amp=4.0, base=1010, period=3.6), Clouds((20, 20, 900, 230), 5.0)],
    'p8_generations': lambda: [Motes((80, 80, 1840, 1000), n=50, size=(1.0, 2.4)),
                               Glint([(900, 870, 22), (1010, 862, 18), (1065, 898, 16), (1380, 875, 28)], at=None)],
    'm1_dna': lambda: [Motes((300, 60, 1600, 1020), n=30, col=(240, 225, 170))],
}


def main():
    name, src, out, secs = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
    z0, z1, cx0, cy0, cx1, cy1 = map(float, sys.argv[5:11])
    glint_at = float(sys.argv[11]) if len(sys.argv) > 11 else None
    im = Image.open(src).convert('RGB').resize((W, H), Image.LANCZOS)
    base = np.asarray(im).astype(np.float32)
    fx = PLATES.get(name, lambda: [])()
    for e in fx:
        if isinstance(e, Glint):
            e.at = glint_at if glint_at is not None else 1e9
        if hasattr(e, 'setup'):
            e.setup(base)
    grain = Grain()
    n = int(round(secs * FPS))
    ease = lambda u: u * u * (3 - 2 * u)
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out],
                         stdin=subprocess.PIPE)
    for f in range(n):
        t = f / FPS
        img = base.copy()
        for e in fx:
            e.apply(img, t, f)
        grain.apply(img, t, f)
        fr = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
        u = 0.15 * (f / max(1, n - 1)) + 0.85 * ease(f / max(1, n - 1))
        z = z0 + (z1 - z0) * u
        cx, cy = cx0 + (cx1 - cx0) * u, cy0 + (cy1 - cy0) * u
        vw, vh = W / z, H / z
        x0 = min(max(cx * W - vw / 2, 0), W - vw)
        y0 = min(max(cy * H - vh / 2, 0), H - vh)
        fr = fr.transform((W, H), Image.EXTENT, (x0, y0, x0 + vw, y0 + vh), Image.BICUBIC)
        p.stdin.write(np.asarray(fr).tobytes())
    p.stdin.close()
    p.wait()
    print(out, n, 'frames', name)


if __name__ == '__main__':
    main()
