"""Ep 4 brand beats (owner B, Dec 4, 2026), PIL + ffmpeg only (no Remotion, no headless browser):

  intro.mp4      the Chunk intro + jingle: the channel beat, copied from Ep 3's render (same beat every episode)
  break.mp4      the logo click between chapters: copied from Ep 3's render
  title.mp4      5 s title card on a dimmed plate: the orange torn highlight with the TITLE, the teal SUBTITLE, the dates
                 written on in the teal hand; the stamp click from Ep 3's title track. TITLE is a slot: swap it here or
                   python -X utf8 brand_ep4.py title --title "NEW TITLE" [--subtitle "..."]
                 (writes title.mp4; with --title it also keeps a copy title_<slug>.mp4 for A/B)
  endscreen.mp4  20 s series-finale end screen: logo lockup, THANKS FOR WATCHING, a note, subscribe circle, a coral prop
                 (a small white-fleet battleship), two video frames (WATCH: EPISODE 1 · THE WHOLE SERIES) in the YouTube
                 end-screen slots, over the last image (the Declaration) defocused. VO = ch13 at 1.0 s once recorded
                 (silent until then); music: END_CUE (Ellis picks; None = no music).

  python -X utf8 brand_ep4.py [intro break title end]        (default: all) -> renders/2d/brand/
"""
import os, sys, math, shutil, subprocess, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from ex_style4 import out_dir, contact_sheet, BUILD, wav as wav4, real_stem

W, H, FPS = 1920, 1080, 30
OUT = out_dir('brand')
TMP = os.path.join(BUILD, 'brand')
os.makedirs(TMP, exist_ok=True)
EP3B = 'C:/15minhistory_renders/ep3/renders/2d/brand'
EP3T = 'C:/15minhistory_renders/ep3/renders/2d/title/title.mp4'
FONTS = 'C:/15minhistorystyle/projects/Hawaii_Samples/fonts'
TEAL, CORAL, ORANGE, INK = (47, 224, 196), (255, 111, 97), (255, 159, 28), (17, 17, 17)

# ---- slots Ellis may change
TITLE = "AMERICA'S BACKYARD"
SUBTITLE = 'Big Stick, Dollars, and Morals'
DATES = '1898 - 1917'          # Nanum Pen has no en dash
TITLE_BG, TITLE_BG_AT = 'C:/15minhistory_renders/ep4/previews/set11/set11_s11_13.mp4', 1.0   # SET 11 exterior until SET 2 / a map plate exists
END_BG = 'C:/15minhistory_renders/ep3/renders/2d/decl/decl_consent_11.05.png'   # Ep 3's consent frame until Ep 4's decl_final exists
END_CUE = None
BOX_LABELS = ('watch: episode 1', 'watch: the whole series')
NOTE = "that's the series: all four parts"
SLOTS = {'videoA': (1204, 240, 520, 292), 'videoB': (1204, 640, 520, 292)}


def F(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), int(size))


def ff(*a):
    subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', *a], check=True)


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out(u):
    u = clamp(u)
    return 1 - (1 - u) ** 3


def back_out(u, s=1.7):
    u = clamp(u)
    return 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2


def torn_box(w, h, seed, color):
    import random
    r = random.Random(seed)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    top = [(i / 40 * w, r.random() * h * 0.09) for i in range(41)]
    bot = [(i / 40 * w, h - r.random() * h * 0.09) for i in range(40, -1, -1)]
    ImageDraw.Draw(im).polygon(top + bot, fill=color + (255,))
    return im


def highlight(text, size, seed=3):
    f = F('AbrilFatface-full.ttf', size)
    tw = f.getlength(text)
    w, h = int(tw + size * 0.6), int(size * 1.32)
    im = torn_box(w, h, seed, ORANGE)
    ImageDraw.Draw(im).text((size * 0.3, size * 0.1), text, font=f, fill=INK + (255,))
    return im


def pen_text(text, size, color, rot=-4):
    f = F('NanumPenScript-full.ttf', size)
    w, h = int(f.getlength(text) + 40), int(size * 1.4)
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((20, 0), text, font=f, fill=color + (255,))
    return im.rotate(rot, resample=Image.BICUBIC, expand=True)


def reveal(im, u):
    """write on left to right"""
    if u >= 1:
        return im
    a = np.asarray(im).copy()
    w = a.shape[1]
    xs = np.arange(w)
    m = np.clip((u * (w + 30) - xs) / 30, 0, 1)
    a[..., 3] = (a[..., 3] * m[None, :]).astype(np.uint8)
    return Image.fromarray(a)


def paste(fr, im, x, y, op=1.0, scale=1.0):
    if op <= 0.01:
        return
    if scale != 1.0:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if op < 1:
        a = np.asarray(im).copy()
        a[..., 3] = (a[..., 3] * op).astype(np.uint8)
        im = Image.fromarray(a)
    fr.alpha_composite(im, (int(x), int(y)))


def encode(name, frames_fn, n, audio=None, afilter=None):
    out = os.path.join(OUT, name + '.mp4')
    silent = os.path.join(TMP, name + '_v.mp4')
    pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                           '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent],
                          stdin=subprocess.PIPE)
    stills = {}
    for f in range(n):
        fr = frames_fn(f / FPS)
        pr.stdin.write(fr.tobytes())
        stills[f] = None
        if f in (int(n * 0.1), int(n * 0.4), n - 2):
            Image.fromarray(fr).save(os.path.join(OUT, f'{name}_{f / FPS:05.2f}.png'))
    pr.stdin.close()
    pr.wait()
    dur = n / FPS
    if audio:
        ff('-i', silent, *audio, '-filter_complex', afilter, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac',
           '-b:a', '192k', '-t', f'{dur:.3f}', out)
    else:
        ff('-i', silent, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
           '-c:a', 'aac', '-t', f'{dur:.3f}', out)
    os.remove(silent)
    ps = sorted(p for p in os.listdir(OUT) if p.startswith(name + '_') and p.endswith('.png') and re.match(rf'{name}_\d', p))
    contact_sheet([os.path.join(OUT, p) for p in ps], os.path.join(OUT, name + '_contact.jpg'), cols=3, w=640, labels=ps)
    print(name, f'{dur:.2f} s ->', out)
    return out


# ================================================================ channel beats (copied)
def make_intro():
    shutil.copy(os.path.join(EP3B, 'intro.mp4'), os.path.join(OUT, 'intro.mp4'))
    print('intro copied (Ep 3 channel beat, 5.53 s)')


def make_break():
    shutil.copy(os.path.join(EP3B, 'break.mp4'), os.path.join(OUT, 'break.mp4'))
    print('break copied (Ep 3 channel beat, 1.50 s)')


# ================================================================ title
def make_title(title=TITLE, subtitle=SUBTITLE, dates=DATES, tag=None):
    plate = os.path.join(TMP, 'title_plate.png')
    ff('-ss', str(TITLE_BG_AT), '-i', TITLE_BG, '-frames:v', '1', '-vf', f'scale={W + 80}:{H + 45}', plate)
    bg = Image.open(plate).convert('RGB')
    bg = Image.fromarray((np.asarray(bg).astype(np.float32) * 0.42).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
    size = 150 if len(title) <= 20 else 120
    hl = highlight(title, size)
    while hl.width > W - 240:
        size -= 8
        hl = highlight(title, size)
    sub_f = F('PlayfairDisplay-700-full.ttf', 54)
    sw = int(sub_f.getlength(subtitle) + 20)
    sub = Image.new('RGBA', (sw, 80), (0, 0, 0, 0))
    ImageDraw.Draw(sub).text((10, 0), subtitle, font=sub_f, fill=TEAL + (255,))
    dt = pen_text(dates, 76, TEAL, rot=-3)
    hx, hy = (W - hl.width) / 2, 330

    def frame(t):
        k = 1 + 0.02 * t / 5                      # slow push on the plate
        bw, bh = int((W + 80) / k * 1.0), int((H + 45) / k)
        x0, y0 = (W + 80 - bw) // 2, (H + 45 - bh) // 2
        b = bg.crop((x0, y0, x0 + bw, y0 + bh)).resize((W, H), Image.LANCZOS)
        fr = b.convert('RGBA')
        u = ease_out((t - 0.12) / 0.3)
        if u > 0:
            box = hl.crop((0, 0, max(1, int(hl.width * u)), hl.height))
            paste(fr, box, hx, hy)
        paste(fr, sub, (W - sw) / 2, hy + hl.height + 30, op=clamp((t - 0.55) / 0.4))
        paste(fr, reveal(dt, clamp((t - 0.95) / 1.0)), W / 2 + sw / 2 - dt.width + 40, hy + hl.height + 120)
        return np.asarray(fr.convert('RGB'))
    name = 'title' if not tag else f'title_{tag}'
    return encode(name, frame, 5 * FPS, audio=['-i', EP3T], afilter='[1:a]atrim=0:5,asetpts=N/SR/TB[a]')


# ================================================================ end screen
def _key_crop(fr, box, bg_level=30):
    """a crop of Ep 3's end frame keyed off its dark ground (logo lockup, subscribe circle)"""
    a = np.asarray(fr.crop(box)).astype(np.float32)
    lum = a.max(-1)
    al = np.clip((lum - bg_level) / 50, 0, 1)
    rgba = np.dstack([a, al * 255]).astype(np.uint8)
    return Image.fromarray(rgba)


def ship_icon(w=300):
    h = int(w * 0.6)
    im = Image.new('RGBA', (w * 2, h * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    S = 2
    hull = [(10, 120), (590, 120), (540, 200), (60, 200)]
    d.polygon([(x * w / 300, y * w / 300) for x, y in hull], fill=CORAL + (255,), outline=TEAL + (255,))
    d.polygon([(x * w / 300, y * w / 300) for x, y in [(60, 200), (540, 200), (560, 170), (40, 170)]], fill=(214, 84, 72, 255))
    for x0, x1, y0 in ((180, 420, 80), (250, 350, 40)):
        d.rectangle([x0 * w / 300, y0 * w / 300, x1 * w / 300, 120 * w / 300], fill=(250, 240, 228, 255))
    for x in (270, 330):
        d.rectangle([x * w / 300, 0, (x + 22) * w / 300, 45 * w / 300], fill=(250, 200, 190, 255))
    d.line([(110 * w / 300, 120 * w / 300), (110 * w / 300, 10 * w / 300)], fill=(120, 40, 34, 255), width=6)
    d.line([(490 * w / 300, 120 * w / 300), (490 * w / 300, 10 * w / 300)], fill=(120, 40, 34, 255), width=6)
    return im.resize((w, h), Image.LANCZOS)


def make_end():
    ref = os.path.join(TMP, 'ep3_end.png')
    ff('-ss', '19.8', '-i', os.path.join(EP3B, 'endscreen.mp4'), '-frames:v', '1', ref)
    e3 = Image.open(ref).convert('RGB')
    logo = _key_crop(e3, (120, 90, 720, 205))
    circ = _key_crop(e3, (205, 585, 555, 935))
    bg = Image.open(END_BG).convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
    bg = Image.fromarray((np.asarray(bg).astype(np.float32) * 0.16 + 6).astype(np.uint8))
    hl = highlight('THANKS FOR WATCHING', 70, seed=5)
    note = pen_text(NOTE, 66, (244, 239, 230), rot=-4)
    subn = pen_text('subscribe', 80, TEAL, rot=-3)
    labs = [pen_text(l, 66, (244, 239, 230), rot=-1) for l in BOX_LABELS]
    ship = ship_icon(300)
    fpl = F('IBMPlexMono-full.ttf', 22)

    def frame(t):
        fr = bg.convert('RGBA')
        paste(fr, logo, 120, 90, op=clamp(t / 0.4))
        u = ease_out((t - 0.3) / 0.35)
        if u > 0:
            paste(fr, hl.crop((0, 0, max(1, int(hl.width * u)), hl.height)), 120, 235)
        paste(fr, reveal(note, clamp((t - 0.8) / 1.0)), 130, 350)
        paste(fr, reveal(subn, clamp((t - 1.6) / 0.7)), 240, 480)
        ua = clamp((t - 2.2) / 0.3)
        if ua > 0:                                    # the hand-drawn arrow down to the circle
            da = ImageDraw.Draw(fr)
            da.line([(610, 495), (612, 495 + 80 * ua)], fill=TEAL + (255,), width=6)
            if ua >= 1:
                da.line([(590, 550), (612, 578), (632, 548)], fill=TEAL + (255,), width=6, joint='curve')
        s = back_out((t - 1.4) / 0.4) if t > 1.4 else 0
        if s > 0.01:
            sc = 0.9 + 0.1 * s
            paste(fr, circ, 205 + 175 * (1 - sc), 585 + 175 * (1 - sc), scale=sc)
        bob = math.sin(t * 2.2) * 6
        paste(fr, ship, 640, 700 + bob, op=clamp((t - 1.8) / 0.4))
        d = ImageDraw.Draw(fr)
        for i, (k, lab) in enumerate(zip(('videoA', 'videoB'), labs)):
            x, y, w, h = SLOTS[k]
            v = ease_out((t - 0.5 - i * 0.25) / 0.5)
            if v > 0:
                d.rounded_rectangle([x, y, x + w, y + h], radius=10, outline=TEAL + (int(255 * v),), width=5)
                paste(fr, lab, x + 10, y - 82, op=v)
        d.text((110, 1000), 'IMAGE CREDITS IN THE DESCRIPTION', font=fpl, fill=(160, 152, 140, 255))
        return np.asarray(fr.convert('RGB'))
    n = 20 * FPS
    vo = wav4('ch13')
    if vo:
        audio, afl = ['-i', vo], '[1:a]adelay=1000|1000,apad[a]'
        if END_CUE:
            audio += ['-i', END_CUE]
            afl = '[1:a]adelay=1000|1000,apad[v];[2:a]volume=0.5[m];[v][m]amix=inputs=2:duration=first[a]'
    else:
        audio, afl = None, None
    return encode('endscreen', frame, n, audio=audio, afilter=afl)


if __name__ == '__main__':
    args = sys.argv[1:]
    if '--title' in args:
        t = args[args.index('--title') + 1]
        s = args[args.index('--subtitle') + 1] if '--subtitle' in args else SUBTITLE
        make_title(t.upper(), s, tag=re.sub(r'[^a-z0-9]+', '_', t.lower()).strip('_'))
        shutil.copy(os.path.join(OUT, f"title_{re.sub(r'[^a-z0-9]+', '_', t.lower()).strip('_')}.mp4"), os.path.join(OUT, 'title.mp4'))
        sys.exit()
    todo = [a for a in args if not a.startswith('--')] or ['intro', 'break', 'title', 'end']
    for k in todo:
        dict(intro=make_intro, brk=make_break, title=make_title, end=make_end)['brk' if k == 'break' else k]()
