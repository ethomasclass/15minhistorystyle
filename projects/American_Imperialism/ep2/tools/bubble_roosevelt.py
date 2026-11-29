"""Ep 2 portrait bubble: Theodore Roosevelt (Navy Dept., 1897), a round head-and-shoulders bubble cut from his Flow card
(c_roosevelt ta1, the front stand), a cream ring, a soft drop shadow, a little pointer tail at the lower left, and a name
tag under it (orange label strip "THEODORE ROOSEVELT", a small dark pill "NAVY DEPT., 1897").
Pops in with a little overshoot (0.35 s), bobs gently while it holds, shrinks out over the last 0.3 s.
  python -X utf8 tools/bubble_roosevelt.py [preview_bg.mp4 [start_s]]
-> D:/.../ep2/renders/brand/bubble_roosevelt.mov (1920x1080 ProRes 4444 with alpha, 30 fps, 4.8 s), centre ~(1350, 260);
   with a clip, also preview_bubble_roosevelt.mp4 (the bubble over that clip from start_s, default 10 s).
make_bubble() also gives the static bubble (RGBA, its circle centre) for the map explainers (ex_why_pacific.py).
"""
import math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.abspath(os.path.join(HERE, '..'))
FONTS = os.path.join(EP, '..', '..', 'Hawaii_Samples', 'fonts')
OUT = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/brand'
TMP = os.path.join(EP, 'build', 'bubble_roosevelt')
SPRITE = ('C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/lookdev/assets/sprites/'
          'c_roosevelt/ta1.png')
W, H, FPS, DUR = 1920, 1080, 30, 4.8
CX, CY = 1350, 260                                  # bubble centre on the frame
TEAL, ORANGE, INK, CREAM = (47, 224, 196), (255, 159, 28), (17, 17, 17), (244, 239, 230)
SS = 2                                              # supersampling of the master bubble
D_OUT = 230                                         # bubble diameter (outer edge of the ring), px at 1080p
RING = 9

clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
ease = lambda t: 1 - (1 - clamp(t)) ** 3


def back(t, s=1.9):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1


def make_bubble(ss=SS):
    """the static bubble at ss x scale: returns (RGBA image, (cx, cy) of the circle centre in it)"""
    k = ss
    cw, ch = 560 * k, 470 * k
    cx, cy = cw // 2, 150 * k
    R = D_OUT / 2 * k
    im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    # name tag geometry
    f1 = ImageFont.truetype(os.path.join(FONTS, 'Inter-800-full.ttf'), int(34 * k))
    f2 = ImageFont.truetype(os.path.join(FONTS, 'Inter-600-full.ttf'), int(26 * k))
    t1, t2 = 'THEODORE ROOSEVELT', 'NAVY DEPT., 1897'
    w1 = f1.getlength(t1) + 2.4 * k * len(t1)
    w2 = f2.getlength(t2) + 3.0 * k * len(t2)
    tag1 = (cx - w1 / 2 - 22 * k, cy + R + 20 * k, cx + w1 / 2 + 22 * k, cy + R + 76 * k)
    tag2 = (cx - w2 / 2 - 18 * k, tag1[3] + 6 * k, cx + w2 / 2 + 18 * k, tag1[3] + 48 * k)
    # pointer tail (lower left), in the ring's cream
    a0 = math.radians(140)
    tip = (cx + math.cos(a0) * (R + 46 * k), cy + math.sin(a0) * (R + 46 * k))
    tail = [(cx + math.cos(a0 - 0.30) * (R - 4 * k), cy + math.sin(a0 - 0.30) * (R - 4 * k)), tip,
            (cx + math.cos(a0 + 0.30) * (R - 4 * k), cy + math.sin(a0 + 0.30) * (R - 4 * k))]
    # soft drop shadow of everything
    sh = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    o = (7 * k, 12 * k)
    sd.ellipse([cx - R + o[0], cy - R + o[1], cx + R + o[0], cy + R + o[1]], fill=(0, 0, 0, 170))
    sd.polygon([(x + o[0], y + o[1]) for x, y in tail], fill=(0, 0, 0, 170))
    for b in (tag1, tag2):
        sd.rounded_rectangle([b[0] + o[0], b[1] + o[1], b[2] + o[0], b[3] + o[1]], radius=10 * k, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11 * k)))
    d = ImageDraw.Draw(im)
    d.polygon(tail, fill=CREAM + (255,))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=CREAM + (255,))
    # portrait disc: a light teal sky (US = teal), the head and shoulders of the card
    r = R - RING * k
    disc = Image.new('RGBA', (int(2 * r), int(2 * r)), (0, 0, 0, 0))
    grad = Image.new('RGBA', disc.size)
    gd = ImageDraw.Draw(grad)
    for y in range(disc.size[1]):
        u = y / disc.size[1]
        c = tuple(int(a + (b - a) * u) for a, b in zip((196, 232, 222), (120, 196, 184)))
        gd.line([(0, y), (disc.size[0], y)], fill=c + (255,))
    disc.alpha_composite(grad)
    spr = Image.open(SPRITE).convert('RGBA')
    crop = spr.crop((22, -6, 280, 252))                 # hat to upper chest, 258 px square
    sc = 2 * r * 1.02 / crop.size[0]
    crop = crop.resize((int(crop.size[0] * sc), int(crop.size[1] * sc)), Image.LANCZOS)
    disc.alpha_composite(crop, (int(r - crop.size[0] / 2), int(0.06 * r)))
    m = Image.new('L', disc.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, disc.size[0] - 1, disc.size[1] - 1], fill=255)
    disc.putalpha(Image.composite(disc.getchannel('A'), Image.new('L', disc.size, 0), m))
    im.alpha_composite(disc, (int(cx - r), int(cy - r)))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 190, 170, 255), width=max(1, int(1.5 * k)))
    # name tag: an orange label strip, a small dark pill under it
    d.rounded_rectangle(tag1, radius=8 * k, fill=ORANGE + (255,))
    x = cx - w1 / 2
    for chh in t1:
        d.text((x, (tag1[1] + tag1[3]) / 2 + 1 * k), chh, font=f1, fill=INK + (255,), anchor='lm')
        x += f1.getlength(chh) + 2.4 * k
    d.rounded_rectangle(tag2, radius=20 * k, fill=(20, 19, 16, 235))
    x = cx - w2 / 2
    for chh in t2:
        d.text((x, (tag2[1] + tag2[3]) / 2), chh, font=f2, fill=CREAM + (255,), anchor='lm')
        x += f2.getlength(chh) + 3.0 * k
    return im, (cx, cy)


def anim(t, dur=DUR):
    """(scale, dy, alpha) at time t: pop with overshoot, bob, shrink out over the last 0.3 s"""
    s = back(t / 0.35) if t < 0.35 else 1.0
    s *= 1 - ease((t - (dur - 0.3)) / 0.3) * 0.98
    a = clamp(t / 0.08) * (1 - clamp((t - (dur - 0.12)) / 0.12))
    hold = clamp((t - 0.35) / 0.4)
    dy = hold * 5 * math.sin((t - 0.35) * 2 * math.pi / 1.8)
    s *= 1 + hold * 0.012 * math.sin((t - 0.35) * 2 * math.pi / 1.8 + 1.2)
    return s, dy, a


def main():
    os.makedirs(TMP, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    master, (mx, my) = make_bubble()
    master.resize((master.width // SS, master.height // SS), Image.LANCZOS).save(os.path.join(TMP, 'bubble_static.png'))
    n = int(round(DUR * FPS))
    for i in range(n):
        t = i / FPS
        s, dy, a = anim(t)
        fr = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        if s > 0.01 and a > 0:
            k = s / SS
            b = master.resize((max(1, int(master.width * k)), max(1, int(master.height * k))), Image.LANCZOS)
            if a < 1:
                b.putalpha(b.getchannel('A').point(lambda v: int(v * a)))
            fr.alpha_composite(b, (int(round(CX - mx * k)), int(round(CY + dy - my * k))))
        fr.save(os.path.join(TMP, f'{i:04d}.png'))
    mov = os.path.join(OUT, 'bubble_roosevelt.mov')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(TMP, '%04d.png'),
                    '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', mov], check=True)
    print('wrote', mov, f'{DUR:.2f} s')
    if len(sys.argv) > 1:
        st = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
        prev = os.path.join(OUT, 'preview_bubble_roosevelt.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{st}', '-i', sys.argv[1], '-i', mov,
                        '-filter_complex', f'[0:v]scale={W}:{H},fps={FPS}[b];[b][1:v]overlay=0:0:eof_action=pass[v]',
                        '-map', '[v]', '-map', '0:a?', '-t', f'{DUR + 0.5:.2f}', '-c:v', 'libx264', '-crf', '18',
                        '-pix_fmt', 'yuv420p', '-c:a', 'aac', prev], check=True)
        print('preview', prev)


if __name__ == '__main__':
    main()
