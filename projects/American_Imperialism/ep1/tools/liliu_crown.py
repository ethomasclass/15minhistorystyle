"""(Nov 26) "he asked for the Queen to be put back on her throne": Liliʻuokalani's sprite card (queen3 pb1, the
lookdev sprite set) standing on the dark paper, and a teal marker crown drawing itself on above her head, a few
sparkle ticks, a slow push. Fills the black hold at the end of the Cleveland card in ch 6.

  python tools/liliu_crown.py  -> renders/tests/transitions/liliu_crown.mp4
"""
import math, os, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
SPR = r'C:/Imperialism-Video/.claude/worktrees/imperialism-local-sessions-56f1eb/tests/lookdev/assets/sprites/queen3/pb1.png'
OUT = os.path.join(EP, 'renders', 'tests', 'transitions', 'liliu_crown.mp4')
W, H, FPS, DUR = 1920, 1080, 30, 4.2
TEAL, INK = (47, 224, 196), (17, 17, 17)


def paper():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((x - W / 2) / W) ** 2 + ((y - H * 0.45) / H) ** 2) / 0.75
    a, b, c = np.array([42, 38, 32]), np.array([22, 20, 15]), np.array([13, 12, 9])
    t = np.clip(r, 0, 1)[..., None]
    col = np.where(t < 0.6, a + (b - a) * (t / 0.6), b + (c - b) * ((t - 0.6) / 0.4))
    im = Image.fromarray(col.astype(np.uint8), 'RGB')
    d = ImageDraw.Draw(im, 'RGBA')
    for yy in range(32, H, 64):
        d.line([(0, yy), (W, yy)], fill=(255, 255, 255, 6), width=1)
    return im


BG = paper()
sp = Image.open(SPR).convert('RGBA')
sp = sp.crop(sp.getbbox())
SH = 840
sp = sp.resize((int(sp.size[0] * SH / sp.size[1]), SH), Image.LANCZOS)
X0, Y0 = (W - sp.size[0]) // 2, 1010 - SH
al = np.asarray(sp.split()[-1])
rows = np.nonzero(al.max(1) > 128)[0]
top = Y0 + rows[0]
cols = np.nonzero(al[rows[0]:rows[0] + 40].max(0) > 128)[0]
HX = X0 + (cols[0] + cols[-1]) / 2                     # the top of her head
shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).ellipse([HX - 200, 990, HX + 200, 1030], fill=(0, 0, 0, 120))
shadow = shadow.filter(ImageFilter.GaussianBlur(14))
# the crown, as one stroke (base, five points, back to the base) and the band, around her head top
cw, ch, by = 175, 92, top + 50
P = [(-0.5, 0), (-0.55, -1.0), (-0.27, -0.45), (0.0, -1.18), (0.27, -0.45), (0.55, -1.0), (0.5, 0), (-0.5, 0)]
rng = np.random.default_rng(4)
P = [(HX + px * cw + rng.normal(0, 2.5), by + py * ch + rng.normal(0, 2.5)) for px, py in P]
BAND = [(HX - 0.49 * cw, by - 20), (HX + 0.49 * cw, by - 18)]
TIPS = [P[1], P[3], P[5]]


def partial(pts, u):
    L = [math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1)]
    tot, out, acc = sum(L), [pts[0]], 0.0
    for i, l in enumerate(L):
        if acc + l <= u * tot:
            out.append(pts[i + 1]); acc += l
        else:
            f = (u * tot - acc) / l
            out.append((pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f))
            break
    return out


def ease(u):
    u = min(1.0, max(0.0, u))
    return 1 - (1 - u) ** 3


def frame(t):
    im = BG.copy().convert('RGBA')
    im.alpha_composite(shadow)
    im.alpha_composite(sp, (X0, Y0))
    d = ImageDraw.Draw(im)
    u = ease((t - 0.35) / 0.75)
    if u > 0:
        pts = partial(P, u)
        if len(pts) > 1:
            d.line(pts, fill=INK, width=20, joint='curve')
            d.line(pts, fill=TEAL, width=12, joint='curve')
    v = ease((t - 1.0) / 0.3)
    if v > 0:
        b = [BAND[0], (BAND[0][0] + (BAND[1][0] - BAND[0][0]) * v, BAND[0][1] + (BAND[1][1] - BAND[0][1]) * v)]
        d.line(b, fill=INK, width=16); d.line(b, fill=TEAL, width=9)
    for k, (tx, ty) in enumerate(TIPS):                  # a dot on each point, then three sparkle ticks
        s = ease((t - 1.15 - 0.07 * k) / 0.15)
        if s > 0:
            r = 11 * s
            d.ellipse([tx - r - 4, ty - r - 4, tx + r + 4, ty + r + 4], fill=INK)
            d.ellipse([tx - r, ty - r, tx + r, ty + r], fill=TEAL)
    for k, ang in enumerate((-150, -90, -30)):
        s = ease((t - 1.45 - 0.06 * k) / 0.2)
        if s > 0:
            a = math.radians(ang)
            cx, cy = P[3]
            p0 = (cx + math.cos(a) * 34, cy + math.sin(a) * 34)
            p1 = (cx + math.cos(a) * (34 + 26 * s), cy + math.sin(a) * (34 + 26 * s))
            d.line([p0, p1], fill=INK, width=14); d.line([p0, p1], fill=TEAL, width=7)
    z = 1 + 0.05 * (t / DUR)                             # a slow push, toward her head
    cwid, chei = W / z, H / z
    cx, cy = W / 2 + (HX - W / 2) * 0.3 * (z - 1) / 0.05, H / 2 - 60 * (z - 1) / 0.05
    cx = min(max(cx, cwid / 2), W - cwid / 2); cy = min(max(cy, chei / 2), H - chei / 2)   # never past the edges
    im = im.convert('RGB').crop((int(cx - cwid / 2), int(cy - chei / 2), int(cx + cwid / 2), int(cy + chei / 2))).resize((W, H), Image.LANCZOS)
    return im


n = int(DUR * FPS)
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '17', '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
for f in range(n):
    tt = f / FPS
    tt = math.floor(tt * 15) / 15                        # graphics step on twos, like the rest of the kit
    p.stdin.write(frame(tt).tobytes())
p.stdin.close(); p.wait()
frame(2.5).save(os.path.join(EP, 'build', 'liliu_crown_still.png'))
print(OUT, n)
