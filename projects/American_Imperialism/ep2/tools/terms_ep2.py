"""Ep 2 term cards: RECONCENTRATION (ch 3), YELLOW JOURNALISM (ch 4), JINGOISM (ch 6).

Ep 1's vocabulary-card grammar (vocab.py: a small flat vignette acts the word out, the term wipes on on the orange strip
with how to say it in teal Plex, the definition in the series type), now on a worn card-stock card (Flow
tex_card_stock.jpg) that drops onto the Ep 1 desk with desk_kit's paper treatment: thickness, curl, a shadow that tightens
as it lands, a slow push with parallax. In Ep 2 the narrator says the term and not the definition, so the definition
(the script's own wording) writes on after the term and holds for its reading time, at least 4 s; a card that needs more
than its slot runs long (the narration stops at the slot end) and the overrun is reported.

  python terms_ep2.py [reconcentration yellow jingoism] [--stills]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit import *   # noqa: F401,F403
from desk_kit import _wear

INKC = (40, 33, 26)
CORAL_P = (214, 92, 78)        # flat coral as printed on card
TEAL_P = (24, 150, 132)
OCHRE_P = (190, 150, 66)       # Spain (faded ochre)
YELLOW_P = (232, 184, 62)      # the yellow press (newsprint yellow, Ep 2 badge colour)
CW, CH = 1500, 900             # the card, world px


def card_base(seed):
    base = texture('tex_card_stock.jpg', CW, CH, seed=seed, crop=(30, 30, 1346, 738))
    a = base * 0.9 + np.array([246, 238, 220], np.float32) * 0.1
    al = np.ones((CH, CW), np.float32)
    _wear(a, al, np.random.default_rng(seed), creases=(1, 3), strength=0.5, stains=False)
    return Card(a, al, curl=0.35, seed=seed, thick=4)


def rgba_from(draw_fn, w, h):
    """a flat vignette piece: draw_fn(ImageDraw, w, h) paints on an RGBA canvas"""
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    draw_fn(ImageDraw.Draw(im), w, h)
    return np.asarray(im)


# ---------------------------------------------------------------- vignettes (each a list of (rgba, (x, y) from card centre))
def house(d, x, y, s, col):
    d.polygon([(x - s, y), (x, y - s * 0.8), (x + s, y)], fill=col)
    d.rectangle([x - s * 0.8, y, x + s * 0.8, y + s * 0.9], fill=col)
    d.rectangle([x - s * 0.18, y + s * 0.35, x + s * 0.18, y + s * 0.9], fill=(246, 238, 220, 255))


def vig_recon():
    pieces = []
    # three farmhouses (coral) on the left, an arrow, the guarded town (ochre wall, wire) on the right
    for i, (dx, dy) in enumerate([(-470, -250), (-560, -150), (-400, -120)]):
        pieces.append((rgba_from(lambda d, w, h: house(d, w / 2, h / 2, 46, CORAL_P + (255,)), 140, 140), (dx, dy)))
    def arrow(d, w, h):
        d.line([(20, h / 2), (w - 50, h / 2)], fill=INKC + (255,), width=12)
        d.polygon([(w - 60, h / 2 - 30), (w - 10, h / 2), (w - 60, h / 2 + 30)], fill=INKC + (255,))
    pieces.append((rgba_from(arrow, 300, 80), (-150, -180)))
    def town(d, w, h):
        d.rectangle([10, 10, w - 10, h - 10], outline=OCHRE_P + (255,), width=16)
        for k in range(3):
            for j in range(4):
                x0, y0 = 46 + j * 62, 46 + k * 52
                d.polygon([(x0, y0 + 30), (x0 + 24, y0), (x0 + 48, y0 + 30)], fill=CORAL_P + (255,))
        for x in range(10, w - 10, 22):                          # barbed wire along the top
            d.line([(x, 0), (x + 11, 14)], fill=INKC + (255,), width=3)
            d.line([(x + 11, 0), (x, 14)], fill=INKC + (255,), width=3)
    pieces.append((rgba_from(town, 300, 220), (190, -180)))
    return pieces


def vig_yellow():
    pieces = []
    def page(d, w, h):
        d.rectangle([0, 0, w, h], fill=(238, 228, 204, 255), outline=INKC + (255,), width=4)
        d.rectangle([16, 16, w - 16, 52], fill=INKC + (255,))
        for k in range(4):
            d.rectangle([16, 150 + k * 20, 16 + (w - 32) * (0.9 - 0.08 * (k % 3)), 158 + k * 20], fill=(150, 140, 120, 255))
    pieces.append((rgba_from(page, 300, 300), (-80, -230)))
    def headline(d, w, h):
        d.rectangle([0, 0, w, h], fill=INKC + (255,))
    pieces.append((rgba_from(headline, 268, 30), (-80, -300)))
    pieces.append((rgba_from(headline, 268, 30), (-80, -258)))
    def burst(d, w, h):
        pts = []
        for i in range(24):
            r = (w / 2) * (1.0 if i % 2 == 0 else 0.62)
            a = i / 24 * 2 * math.pi
            pts.append((w / 2 + r * math.cos(a), h / 2 + r * math.sin(a)))
        d.polygon(pts, fill=YELLOW_P + (255,))
        d.text((w / 2, h / 2), '!', font=font('Abril', int(h * 0.5)), fill=INKC + (255,), anchor='mm')
    pieces.append((rgba_from(burst, 220, 220), (140, -250)))
    def stretch(d, w, h):                                       # "the facts stretched": a fact bar pulled long, with ticks
        d.rectangle([0, h / 2 - 9, w, h / 2 + 9], fill=CORAL_P + (255,))
        d.polygon([(0, h / 2), (24, h / 2 - 22), (24, h / 2 + 22)], fill=CORAL_P + (255,))
        d.polygon([(w, h / 2), (w - 24, h / 2 - 22), (w - 24, h / 2 + 22)], fill=CORAL_P + (255,))
    pieces.append((rgba_from(stretch, 300, 50), (-80, -140)))
    return pieces


def vig_jingo():
    pieces = []
    def horn(d, w, h):                                          # a shouting megaphone
        d.polygon([(20, h / 2 - 30), (w * 0.55, h / 2 - 30), (w - 20, 20), (w - 20, h - 20), (w * 0.55, h / 2 + 30), (20, h / 2 + 30)],
                  fill=TEAL_P + (255,))
        d.rectangle([20, h / 2 - 30, 70, h / 2 + 30], fill=(16, 110, 96, 255))
    pieces.append((rgba_from(horn, 300, 220), (-260, -190)))
    def notehead(d, w, h):                                      # a quaver, drawn
        d.ellipse([20, h - 60, 70, h - 22], fill=INKC + (255,))
        d.rectangle([62, 20, 70, h - 40], fill=INKC + (255,))
        d.polygon([(70, 20), (110, 50), (104, 62), (70, 40)], fill=INKC + (255,))
    for i, (dx, dy) in enumerate([(-30, -260), (60, -175), (150, -275)]):
        pieces.append((rgba_from(notehead, 130, 150), (dx, dy)))
    def flag(d, w, h):                                          # a waving flag on a pole: the patriotism, pushed
        d.rectangle([14, 10, 24, h - 6], fill=INKC + (255,))
        for k in range(5):
            col = CORAL_P if k % 2 == 0 else (246, 238, 220)
            y0 = 18 + k * 24
            pts = [(24 + x, y0 + 10 * math.sin(x / 30)) for x in range(0, w - 30, 6)]
            pts += [(24 + x, y0 + 24 + 10 * math.sin(x / 30)) for x in range(w - 36, -1, -6)]
            d.polygon(pts, fill=col + (255,))
        d.rectangle([24, 14, 24 + (w - 30) * 0.42, 70], fill=TEAL_P + (255,))
    pieces.append((rgba_from(flag, 210, 250), (320, -190)))
    return pieces


TERMS = dict(
    reconcentration=dict(ch=3, first='Spain called it', term='RECONCENTRATION', at='reconcentration', pron='/ ree-kon-sen-TRAY-shun /',
                         defn='forcing country people into guarded towns so they can’t help the fighters', vig=vig_recon, seed=3),
    yellow=dict(ch=4, phrase='People called it', term='YELLOW JOURNALISM', at='yellow journalism', pron='/ YEL-oh JUR-nul-iz-um /',
                defn='news written to shock and sell, with the facts stretched to fit', vig=vig_yellow, seed=5, slot_to='The most famous'),
    jingoism=dict(ch=6, first="It's called jingoism", term='JINGOISM', at='jingoism', pron='/ JING-goh-iz-um /',
                  defn='patriotism so loud that it demands a fight', vig=vig_jingo, seed=7),
)


def build(key):
    c = TERMS[key]
    if 'first' in c:
        stem, a, b = slot(c['ch'], c['first'])
    else:                                          # no slate for it in the rough cut: from its line to the next line
        import rough_cut_v2 as rc
        ws, dur, wav = rc.words(c['ch'])
        stem = os.path.basename(wav)[:-4]
        a = rc.at(ws, c['phrase'], 0) - 0.15
        b = rc.at(ws, c['slot_to'], a) if c.get('slot_to') else dur
    sc = Scene('term_' + key, stem, a, b, out=OUT_TERMS)
    Wd = sc.W()
    t_term = Wd.at(c['at'])
    card = card_base(c['seed'])
    # the vignette pops in piece by piece from the start; the term strip wipes on the word; the definition writes on after
    for i, (img, xy) in enumerate(c['vig']()):
        card.decal(img, xy, t=0.25 + i * 0.14, press=0.12, op=1.0, blend='paint')
    strip = tape_card(c['term'], 74, seed=c['seed'] + 1)
    # the term strip and pronunciation sit on the card as part of it: render the strip as a decal (wipe = write)
    srgb, sal = strip.rgb, strip.alpha
    simg = np.dstack([np.clip(srgb, 0, 255), sal * 255]).astype(np.uint8)
    simg = np.asarray(Image.fromarray(simg).rotate(1.5, resample=Image.BICUBIC, expand=True))
    card.decal(simg, (0, 40), t=t_term - 0.05, write=0.3, op=1.0, blend='paint')
    card.decal(text_img(c['pron'], 44, 'Plex', TEAL_P), (0, 150), t=t_term + 0.35, press=0.25, op=1.0, blend='paint')
    # the definition: ink type, word by word (unspoken: 0.11 s a word), balanced lines, 52 world px (>= 40 on screen)
    f = font('Inter8', 58)
    words = c['defn'].split()
    lines, cur = [], ''
    for w_ in words:
        tr = (cur + ' ' + w_).strip()
        if cur and f.getlength(tr) > 1180:
            lines.append(cur); cur = w_
        else:
            cur = tr
    lines.append(cur)
    t_def = t_term + 0.75
    per = 0.11
    k = 0
    for li, ln in enumerate(lines):
        n = len(ln.split())
        img = text_img(ln, 58, 'Inter8', INKC)
        card.decal(img, (0, 250 + li * 78), t=t_def + k * per, write=n * per, op=1.0, blend='paint')
        k += n
    t_def_done = t_def + k * per
    hold = max(4.0, read_time(c['defn']))
    sc.dur = max(b - a, t_def_done + hold + 0.3)
    it = sc.add(card, at=(2200, 1300), rot=-1.5, t=-0.35)
    it.depth = 1.0
    sc.cam([(0, 2200, 1300, 2050), (sc.dur, 2200, 1305, 1930)])
    sc.push = 0.03
    print(f'{key}: definition on screen {sc.dur - t_def_done:.2f} s (needs {hold:.2f}); term from {t_term:.2f} s')
    return sc, [t_term + 0.5, t_def_done + 0.5, sc.dur - 0.1]


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    log = []
    for k in args or list(TERMS):
        sc, st = build(k)
        if '--stills' in sys.argv:
            print(sc.render(stills=st, still_only=True))
        else:
            sc.render(stills=st, log=log)
    if log:
        open(os.path.join(BUILD, 'render_log.txt'), 'a').write('\n'.join(log) + '\n')
