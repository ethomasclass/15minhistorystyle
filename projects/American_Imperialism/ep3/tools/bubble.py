"""Ep 3 portrait bubbles (owner C, Dec 2, 2026; NEW): Ep 2's bubble_roosevelt.py generalised to any REAL photograph (no AI
likeness, no sprite of a real person): a round head-and-shoulders disc cut from the photo (toned silver, a teal-grey
sky behind), a cream ring, a soft drop shadow, a pointer tail, and a name tag under it (orange strip, dark pill).
Pops in with a little overshoot (0.35 s), bobs while it holds, shrinks out over the last 0.3 s. ProRes 4444 with alpha
-> C:/15minhistory_renders/ep3/renders/2d/overlay/bubble_<name>.mov (1920x1080, 30 fps), centre (CX, CY) on the frame;
the map builder (A) lays it inside the map piece at the narration time printed (and may move it with the pointer).

  #10 bubble_aguinaldo  ch 3   pops on "Aguinaldo's men", out at about 20.5 s
  #62 bubble_bell       ch 11  pops on "General J. Franklin Bell", out by about 28.5 s
  python -X utf8 bubble.py [aguinaldo bell]
"""
import math, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex_style3 as X3
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps

FONTS = os.path.join(X3.PROJ, '..', 'Hawaii_Samples', 'fonts')
OUT = X3.out_dir('overlay')
W, H, FPS = 1920, 1080, 30
TEAL, ORANGE, INK, CREAM = (47, 224, 196), (255, 159, 28), (17, 17, 17), (244, 239, 230)
SS, D_OUT, RING = 2, 230, 9

BUBBLES = {
    'aguinaldo': dict(photo=X3.ARC3('ch04_aguinaldo_portrait_c1901.jpg'), crop=(790, 400, 2190, 1800), stem='ch03_the_ally',
                      on="Aguinaldo's men", off_after='led the whole revolution', name='EMILIO AGUINALDO', sub='KAWIT, 1869–1964',
                      centre=(1350, 300), tail=140),
    'bell': dict(photo=X3.ARC3('ch11_gen_j_franklin_bell_c1900.jpg'), crop=(850, 450, 1950, 1550), stem='ch11_the_howling_wilderness',
                 on='General J. Franklin Bell', off_after='December of 1901', name='GEN. J. FRANKLIN BELL', sub='BATANGAS, 1901',
                 centre=(1350, 300), tail=140),
}
clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
ease = lambda t: 1 - (1 - clamp(t)) ** 3


def back(t, s=1.9):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1


def make_bubble(b, ss=SS):
    k = ss
    cw, ch = 620 * k, 480 * k
    cx, cy = cw // 2, 150 * k
    R = D_OUT / 2 * k
    im = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    f1 = ImageFont.truetype(os.path.join(FONTS, 'Inter-800-full.ttf'), int(34 * k))
    f2 = ImageFont.truetype(os.path.join(FONTS, 'Inter-600-full.ttf'), int(26 * k))
    t1, t2 = b['name'], b['sub']
    w1 = f1.getlength(t1) + 2.4 * k * len(t1)
    w2 = f2.getlength(t2) + 3.0 * k * len(t2)
    tag1 = (cx - w1 / 2 - 22 * k, cy + R + 20 * k, cx + w1 / 2 + 22 * k, cy + R + 76 * k)
    tag2 = (cx - w2 / 2 - 18 * k, tag1[3] + 6 * k, cx + w2 / 2 + 18 * k, tag1[3] + 48 * k)
    a0 = math.radians(b['tail'])
    tip = (cx + math.cos(a0) * (R + 46 * k), cy + math.sin(a0) * (R + 46 * k))
    tail = [(cx + math.cos(a0 - 0.30) * (R - 4 * k), cy + math.sin(a0 - 0.30) * (R - 4 * k)), tip,
            (cx + math.cos(a0 + 0.30) * (R - 4 * k), cy + math.sin(a0 + 0.30) * (R - 4 * k))]
    sh = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    o = (7 * k, 12 * k)
    sd.ellipse([cx - R + o[0], cy - R + o[1], cx + R + o[0], cy + R + o[1]], fill=(0, 0, 0, 170))
    sd.polygon([(x + o[0], y + o[1]) for x, y in tail], fill=(0, 0, 0, 170))
    for bb in (tag1, tag2):
        sd.rounded_rectangle([bb[0] + o[0], bb[1] + o[1], bb[2] + o[0], bb[3] + o[1]], radius=10 * k, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(11 * k)))
    d = ImageDraw.Draw(im)
    d.polygon(tail, fill=CREAM + (255,))
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=CREAM + (255,))
    # the portrait disc: the REAL photograph, levelled and toned silver-warm (a print, not a drawing)
    r = R - RING * k
    ph = Image.open(b['photo']).convert('L').crop(b['crop'])
    ph = ImageOps.autocontrast(ph, cutoff=1).resize((int(2 * r), int(2 * r)), Image.LANCZOS)
    ph = ImageOps.colorize(ph, black=(30, 26, 22), white=(240, 232, 214)).convert('RGBA')
    m = Image.new('L', ph.size, 0)
    ImageDraw.Draw(m).ellipse([0, 0, ph.size[0] - 1, ph.size[1] - 1], fill=255)
    ph.putalpha(m)
    im.alpha_composite(ph, (int(cx - r), int(cy - r)))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(200, 190, 170, 255), width=max(1, int(1.5 * k)))
    d.rounded_rectangle(tag1, radius=8 * k, fill=ORANGE + (255,))
    x = cx - w1 / 2
    for c in t1:
        d.text((x, (tag1[1] + tag1[3]) / 2 + 1 * k), c, font=f1, fill=INK + (255,), anchor='lm')
        x += f1.getlength(c) + 2.4 * k
    d.rounded_rectangle(tag2, radius=20 * k, fill=(20, 19, 16, 235))
    x = cx - w2 / 2
    for c in t2:
        d.text((x, (tag2[1] + tag2[3]) / 2), c, font=f2, fill=CREAM + (255,), anchor='lm')
        x += f2.getlength(c) + 3.0 * k
    return im, (cx, cy)


def anim(t, dur):
    s = back(t / 0.35) if t < 0.35 else 1.0
    s *= 1 - ease((t - (dur - 0.3)) / 0.3) * 0.98
    a = clamp(t / 0.08) * (1 - clamp((t - (dur - 0.12)) / 0.12))
    hold = clamp((t - 0.35) / 0.4)
    dy = hold * 5 * math.sin((t - 0.35) * 2 * math.pi / 1.8)
    s *= 1 + hold * 0.012 * math.sin((t - 0.35) * 2 * math.pi / 1.8 + 1.2)
    return s, dy, a


def render(key):
    b = BUBBLES[key]
    W0 = X3.Words3(b['stem'])
    t_on = W0.at(b['on']) - 0.1
    dur = round(max(4.5, X3.read_time(b['name'] + ' ' + b['sub']) + 0.7), 2)      # the plan: 4.5 s on the map
    tmp = os.path.join(X3.BUILD, 'bubble_' + key)
    os.makedirs(tmp, exist_ok=True)
    master, (mx, my) = make_bubble(b)
    CX, CY = b['centre']
    n = int(round(dur * FPS))
    for i in range(n):
        t = i / FPS
        s, dy, a = anim(t, dur)
        fr = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        if s > 0.01 and a > 0:
            k = s / SS
            bb = master.resize((max(1, int(master.width * k)), max(1, int(master.height * k))), Image.LANCZOS)
            if a < 1:
                bb.putalpha(bb.getchannel('A').point(lambda v: int(v * a)))
            fr.alpha_composite(bb, (int(round(CX - mx * k)), int(round(CY + dy - my * k))))
        fr.save(os.path.join(tmp, f'{i:04d}.png'))
    mov = os.path.join(OUT, f'bubble_{key}.mov')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(tmp, '%04d.png'),
                    '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', mov], check=True)
    paths = []
    for ts in (0.2, 1.5, dur - 0.15):
        im = Image.new('RGBA', (W, H), (96, 96, 92, 255))
        im.alpha_composite(Image.open(os.path.join(tmp, f'{min(n - 1, int(ts * FPS)):04d}.png')))
        p = os.path.join(tmp, f'still_{ts:05.2f}.png')
        im.convert('RGB').save(p)
        paths.append(p)
    X3.contact_sheet(paths, os.path.join(OUT, f'bubble_{key}_contact.jpg'), cols=3, labels=[f'{x:.2f}s (over grey)' for x in (0.2, 1.5, dur - 0.15)])
    msg = f'bubble_{key}: {dur:.2f} s, lay at {b["stem"]} {t_on:.2f} s, centre {CX},{CY}'
    print(mov, '\n' + msg, flush=True)
    return msg


if __name__ == '__main__':
    print('\n'.join(render(k) for k in (sys.argv[1:] or list(BUBBLES))))
