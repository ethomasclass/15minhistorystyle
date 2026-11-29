"""Ep 2 mid-video like + subscribe reminder graphic, timed to public/audio/sub_mid.wav ("Before the ship goes up: if
you're enjoying this, a like and a subscribe help these videos reach more people.").
A panel slides up at the bottom centre: a LIKE button (teal ring, thumb) and a SUBSCRIBE button (coral pill) with a bell.
A cursor glides in and clicks LIKE on "like" (the thumb fills and pops) and SUBSCRIBE on "subscribe" (the pill turns grey,
SUBSCRIBED, the bell rings). A teal handwritten "it really helps!" writes on, then the panel slides away.
  python -X utf8 tools/sub_button.py [preview_bg.mp4]
-> D:/.../ep2/renders/brand/sub_button.mov (ProRes 4444 with alpha) and preview_subscribe_mid.mp4 over the given clip.
"""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.abspath(os.path.join(HERE, '..'))
FONTS = os.path.join(EP, '..', '..', 'Hawaii_Samples', 'fonts')
OUT = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/brand'
TMP = os.path.join(EP, 'build', 'sub_button')
VO = os.path.join(EP, 'public', 'audio', 'sub_mid.wav')
W, H, FPS = 1920, 1080, 30
TEAL, CORAL, INK, CREAM, GREY = (47, 224, 196), (255, 111, 97), (17, 17, 17), (245, 242, 235), (120, 118, 112)
F_BTN = ImageFont.truetype(os.path.join(FONTS, 'Inter-800-full.ttf'), 46)
F_NOTE = ImageFont.truetype(os.path.join(FONTS, 'NanumPenScript-full.ttf'), 78)

words = json.load(open(VO.replace('.wav', '.words.json'), encoding='utf-8'))
DUR = words['duration'] + 0.6
T = {w['w'].strip('.,:').lower(): w['s'] for w in words['words']}
T_IN, T_LIKE, T_SUB, T_OUT = T['if'] - 0.3, T['like'], T['subscribe'], DUR - 0.9

clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
ease = lambda t: 1 - (1 - clamp(t)) ** 3
def back(t, s=1.7):
    t = clamp(t) - 1
    return t * t * ((s + 1) * t + s) + 1

PANEL = (560, 830, 1360, 980)                     # panel box, bottom centre inside the safe frame
LIKE_C = (690, 905)                               # like button centre
SUB_BOX = (800, 865, 1150, 945)                   # subscribe pill
BELL_C = (1220, 905)


def thumb(d, cx, cy, s, fill, outline):
    """a simple thumbs-up: a rounded fist block and a raised thumb, drawn in polygons"""
    k = s / 40
    fist = [(cx - 14 * k, cy - 4 * k), (cx + 16 * k, cy - 4 * k), (cx + 18 * k, cy + 22 * k), (cx - 14 * k, cy + 22 * k)]
    d.rounded_rectangle([fist[0][0], fist[0][1], fist[2][0], fist[2][1]], radius=6 * k, fill=fill, outline=outline, width=int(4 * k))
    th = [(cx - 6 * k, cy - 4 * k), (cx - 2 * k, cy - 26 * k), (cx + 6 * k, cy - 26 * k), (cx + 8 * k, cy - 4 * k)]
    d.polygon(th, fill=fill, outline=outline)
    d.line(th + [th[0]], fill=outline, width=int(4 * k), joint='curve')
    d.rectangle([cx - 24 * k, cy - 2 * k, cx - 16 * k, cy + 22 * k], fill=fill, outline=outline, width=int(4 * k))


def bell(d, cx, cy, s, col, ang):
    k = s / 40
    def r(x, y):
        a = math.radians(ang)
        x, y = x - cx, y - (cy - 20 * k)
        return (cx + x * math.cos(a) - y * math.sin(a), cy - 20 * k + x * math.sin(a) + y * math.cos(a))
    body = [r(cx - 16 * k, cy + 12 * k), r(cx - 12 * k, cy - 10 * k), r(cx, cy - 20 * k), r(cx + 12 * k, cy - 10 * k), r(cx + 16 * k, cy + 12 * k)]
    d.polygon(body, fill=col)
    d.line([r(cx - 20 * k, cy + 12 * k), r(cx + 20 * k, cy + 12 * k)], fill=col, width=int(5 * k))
    x, y = r(cx, cy + 18 * k)
    d.ellipse([x - 5 * k, y - 5 * k, x + 5 * k, y + 5 * k], fill=col)


def cursor(d, x, y, press):
    s = 1.0 - 0.15 * press
    pts = [(0, 0), (0, 44), (11, 33), (19, 52), (27, 48), (19, 30), (34, 30)]
    pts = [(x + px * s, y + py * s) for px, py in pts]
    d.polygon(pts, fill=(255, 255, 255), outline=INK)
    d.line(pts + [pts[0]], fill=INK, width=3)


def frame(t):
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    k_in = ease((t - T_IN) / 0.45)
    k_out = ease((t - T_OUT) / 0.5)
    dy = (1 - k_in) * 220 + k_out * 220
    alpha = k_in * (1 - k_out)
    if alpha <= 0:
        return im
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x0, y0, x1, y1 = PANEL
    # shadow + panel
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 8, y0 + 14 + dy, x1 + 8, y1 + 14 + dy], radius=40, fill=(0, 0, 0, 150))
    lay.alpha_composite(sh.filter(ImageFilter.GaussianBlur(14)))
    d.rounded_rectangle([x0, y0 + dy, x1, y1 + dy], radius=40, fill=(20, 19, 16, 235), outline=(255, 255, 255, 40), width=2)
    # like button
    liked = t >= T_LIKE
    pop = back((t - T_LIKE) / 0.35) if liked else 0
    lx, ly = LIKE_C[0], LIKE_C[1] + dy
    rr = 46 + 8 * math.sin(clamp((t - T_LIKE) / 0.35) * math.pi) if liked else 46
    d.ellipse([lx - rr, ly - rr, lx + rr, ly + rr], fill=(TEAL if liked else (20, 19, 16)) + (255,), outline=TEAL + (255,), width=5)
    thumb(d, lx + 2, ly + 2, 40 * (1 + 0.15 * math.sin(clamp((t - T_LIKE) / 0.35) * math.pi)), INK if liked else CREAM, INK if liked else CREAM)
    # subscribe pill
    subbed = t >= T_SUB
    sx0, sy0, sx1, sy1 = SUB_BOX
    squash = 1 - 0.06 * math.sin(clamp((t - T_SUB) / 0.25) * math.pi) if subbed else 1
    cx, cy = (sx0 + sx1) / 2, (sy0 + sy1) / 2 + dy
    hw, hh = (sx1 - sx0) / 2 * squash, (sy1 - sy0) / 2 * squash
    d.rounded_rectangle([cx - hw, cy - hh, cx + hw, cy + hh], radius=40, fill=(GREY if subbed else CORAL) + (255,))
    txt = 'SUBSCRIBED' if subbed else 'SUBSCRIBE'
    f = ImageFont.truetype(os.path.join(FONTS, 'Inter-800-full.ttf'), 40 if subbed else 46)
    d.text((cx, cy), txt, font=f, fill=(CREAM if subbed else INK) + (255,), anchor='mm')
    # bell rings after subscribe
    ang = 18 * math.sin((t - T_SUB) * 22) * math.exp(-(t - T_SUB) * 2.2) if subbed else 0
    bell(d, BELL_C[0], BELL_C[1] + dy, 40, (TEAL if subbed else CREAM) + (255,), ang)
    # note
    nk = clamp((t - (T_SUB + 0.5)) / 0.6)
    if nk > 0:
        note = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(note).text((x1 - 40, y0 - 70 + dy), 'it really helps!', font=F_NOTE, fill=TEAL + (255,), anchor='rs')
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).rectangle([x1 - 520, 0, x1 - 520 + 520 * nk, H], fill=255)
        note.putalpha(Image.composite(note.getchannel('A'), Image.new('L', (W, H), 0), m))
        lay.alpha_composite(note.rotate(-3, center=(x1 - 280, y0 - 90 + dy)))
    # cursor: glides in from the right, to like, then to subscribe
    def lerp(a, b, u):
        return a + (b - a) * u
    p0 = (1500, 1000)
    p1 = (LIKE_C[0] + 6, LIKE_C[1] + 6)
    p2 = ((sx0 + sx1) / 2 + 30, (sy0 + sy1) / 2 + 8)
    if t < T_LIKE:
        u = ease((t - (T_LIKE - 0.7)) / 0.65)
        px, py = lerp(p0[0], p1[0], u), lerp(p0[1], p1[1], u)
    else:
        u = ease((t - (T_LIKE + 0.12)) / max(0.1, T_SUB - T_LIKE - 0.18))
        px, py = lerp(p1[0], p2[0], u), lerp(p1[1], p2[1], u)
    press = max(math.exp(-((t - T_LIKE) / 0.06) ** 2), math.exp(-((t - T_SUB) / 0.06) ** 2))
    cursor(d, px, py + dy, press)
    a = lay.getchannel('A').point(lambda v: int(v * alpha))
    lay.putalpha(a)
    im.alpha_composite(lay)
    return im


def main():
    os.makedirs(TMP, exist_ok=True)
    os.makedirs(OUT, exist_ok=True)
    n = int(round(DUR * FPS))
    for i in range(n):
        frame(i / FPS).save(os.path.join(TMP, f'{i:04d}.png'))
    mov = os.path.join(OUT, 'sub_button.mov')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-i', os.path.join(TMP, '%04d.png'),
                    '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', mov], check=True)
    if len(sys.argv) > 1:
        prev = os.path.join(os.path.dirname(OUT), 'preview_subscribe_mid.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-stream_loop', '-1', '-i', sys.argv[1], '-i', mov, '-i', VO,
                        '-filter_complex', f'[0:v]scale={W}:{H},fps={FPS}[b];[b][1:v]overlay=0:0[v];[2:a]aresample=48000,apad[a]',
                        '-map', '[v]', '-map', '[a]', '-t', f'{DUR:.2f}', '-c:v', 'libx264', '-crf', '20', '-pix_fmt', 'yuv420p',
                        '-c:a', 'aac', prev], check=True)
        print('preview', prev)
    print('wrote', mov, f'{DUR:.2f} s')


if __name__ == '__main__':
    main()
