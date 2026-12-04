"""Ep 3 term cards (port of ep2/tools/terms_ep2.py, Dec 2, 2026; Ep 2's file untouched): on the Ep 3 desk_kit (Ep 3
narration, renders to C:/15minhistory_renders/ep3/renders/2d/term/). Slots are word times (desk_kit.slot).
Ep 3 terms: KATIPUNAN (#8, ch 3), SPHERE OF INFLUENCE (#20, ch 4), GUERRILLA WARFARE (#43, ch 8) and Ep 2's
RECONCENTRATION card returning (#65, ch 11). The three new ones still need their vignettes (vig=None: the card plays
without one); RECONCENTRATION keeps Ep 2's.

Ep 2 notes: RECONCENTRATION (ch 3), YELLOW JOURNALISM (ch 4), JINGOISM (ch 6).

Ep 1's vocabulary-card grammar (vocab.py: a small flat vignette acts the word out, the term wipes on on the orange strip
with how to say it in teal Plex, the definition in the series type), now on a worn card-stock card (Flow
tex_card_stock.jpg) that drops onto the Ep 1 desk with desk_kit's paper treatment: thickness, curl, a shadow that tightens
as it lands, a slow push with parallax. In Ep 2 the narrator says the term and not the definition, so the definition
(the script's own wording) writes on after the term and holds for its reading time, at least 4 s; a card that needs more
than its slot runs long (the narration stops at the slot end) and the overrun is reported.

  python -X utf8 terms_ep3.py [katipunan sphere guerrilla reconcentration] [--stills]
"""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit import *   # noqa: F401,F403
from desk_kit import _wear
from desk_ep3 import credit
from ex_style3 import out_dir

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


# ---------------------------------------------------------------- owner C, Dec 2 (added): the two new Ep 3 vignettes
def vig_katipunan():
    """a flat Katipunan flag card (red field, one white K, no face), a small folded primer sheet with a wax-style seal
    (a generic paper: the real Kartilya is still on the to-find list)"""
    pieces = []
    def flag(d, w, h):
        d.rectangle([10, 10, w - 10, h - 10], fill=CORAL_P + (255,))
        # one K (as on several Katipunan flags): three K's in a row would read as something else to a U.S. viewer
        d.text((w / 2, h / 2), 'K', font=font('Abril', int(h * 0.62)), fill=(246, 238, 220, 255), anchor='mm')
        d.rectangle([10, 10, w - 10, h - 10], outline=INKC + (255,), width=4)
    pieces.append((rgba_from(flag, 330, 200), (-330, -210)))
    def primer(d, w, h):
        d.rectangle([0, 0, w, h], fill=(238, 228, 204, 255), outline=INKC + (255,), width=3)
        for k in range(7):
            d.rectangle([24, 30 + k * 26, 24 + (w - 48) * (0.92 - 0.1 * (k % 3)), 38 + k * 26], fill=(150, 140, 120, 255))
    pieces.append((rgba_from(primer, 240, 230), (120, -220)))
    def seal(d, w, h):
        d.ellipse([6, 6, w - 6, h - 6], fill=(168, 52, 44, 255))
        d.ellipse([22, 22, w - 22, h - 22], outline=(214, 120, 104, 255), width=4)
        d.text((w / 2, h / 2), 'K', font=font('Abril', int(h * 0.42)), fill=(214, 120, 104, 255), anchor='mm')
    pieces.append((rgba_from(seal, 110, 110), (210, -130)))
    return pieces


def vig_guerrilla():
    """one coral ARMY card, then small coral cards scattered among village roofs and tree clumps (flat; no weapons)"""
    pieces = []
    def big(d, w, h):
        d.rectangle([0, 0, w, h], fill=CORAL_P + (255,))
        d.text((w / 2, h / 2), 'ARMY', font=font('Abril', 44), fill=(246, 238, 220, 255), anchor='mm')
    pieces.append((rgba_from(big, 200, 90), (-470, -210)))
    def arrow(d, w, h):
        for x in range(10, w - 50, 26):
            d.rectangle([x, h / 2 - 4, x + 14, h / 2 + 4], fill=INKC + (255,))
        d.polygon([(w - 50, h / 2 - 22), (w - 10, h / 2), (w - 50, h / 2 + 22)], fill=INKC + (255,))
    pieces.append((rgba_from(arrow, 200, 60), (-250, -210)))
    def tree(d, x, y, s):
        d.ellipse([x - s, y - s * 1.3, x + s, y + s * 0.3], fill=(70, 120, 80, 255))
        d.rectangle([x - s * 0.15, y, x + s * 0.15, y + s * 0.8], fill=(90, 70, 50, 255))
    def scene(d, w, h):
        house(d, 70, 120, 44, OCHRE_P + (255,))
        house(d, 190, 140, 36, OCHRE_P + (255,))
        tree(d, 330, 120, 46); tree(d, 410, 140, 38); tree(d, 480, 115, 44)
        for (x, y) in [(40, 30), (130, 60), (250, 40), (360, 30), (450, 60), (520, 25), (300, 200)]:
            d.rectangle([x, y, x + 34, y + 22], fill=CORAL_P + (255,))
    pieces.append((rgba_from(scene, 580, 240), (230, -200)))
    return pieces


# ---------------------------------------------------------------- finishing pass (Dec 2): #20's vignette and Puck
CHINA_P = (93, 127, 214)        # porcelain blue (approved Dec 2)
GREY_P = [(120, 116, 108), (150, 146, 138), (98, 94, 88)]


def vig_sphere():
    """China as a porcelain-blue round, three grey hatched wedges eating its coast (the powers' zones), and one small
    teal U.S. trader card left outside with nothing to stand on"""
    pieces = []
    def china(d, w, h):
        cx, cy, r = w / 2, h / 2, h / 2 - 8
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CHINA_P + (255,))
        for k, (a0, a1) in enumerate([(-40, 5), (25, 60), (80, 115)]):
            d.pieslice([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=GREY_P[k] + (255,))
        # hatches over the wedges (cream lines), then cut back the round's middle in blue so they read as coast zones
        r2 = r * 0.55
        d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=CHINA_P + (255,))
        d.text((cx, cy), 'CHINA', font=font('Abril', 34), fill=(246, 238, 220, 255), anchor='mm')
    im = rgba_from(china, 300, 300)
    # keep the hatching inside the round only
    yy, xx = np.mgrid[0:300, 0:300]
    im = im.copy()
    im[..., 3] = np.where((xx - 150) ** 2 + (yy - 150) ** 2 <= 142 ** 2, im[..., 3], 0)
    pieces.append((im, (-150, -255)))
    def trader(d, w, h):
        d.rectangle([0, 0, w, h], fill=TEAL_P + (255,))
        d.text((w / 2, h / 2), 'U.S.', font=font('Abril', 40), fill=(246, 238, 220, 255), anchor='mm')
    pieces.append((rgba_from(trader, 130, 74), (230, -215)))
    def q(d, w, h):
        d.text((w / 2, h / 2), '?', font=font('Abril', 70), fill=INKC + (255,), anchor='mm')
    pieces.append((rgba_from(q, 80, 90), (340, -290)))
    return pieces


TERMS = dict(
    katipunan=dict(stem='ch03_the_ally', first='In 1895 he secretly', last='out of the islands', term='KATIPUNAN',
                   at='Katipunan', pron='/ kah-tee-POO-nahn /', defn='a secret society sworn to drive Spain out of the islands',
                   vig=vig_katipunan, seed=11),
    sphere=dict(stem='ch04_stepping_stones', first='A zone like that', last="didn't have one", term='SPHERE OF INFLUENCE',
                at='sphere of influence', pron='/ SFEER uv IN-floo-ence /',
                defn='a zone where one foreign country’s businesses get the best deals', vig=vig_sphere, seed=13,
                pron_y=172, defn_y=282, out='term_sphere', def_at=0.4,   # "A zone like that" = the definition, then its name
                # Ellis (Dec 2): keep Puck. On "and the United States didn't have one" the centrefold slides in beside the card
                puck=dict(file='ch03_puck_no_chance_to_criticize_1898.jpg', crop=(0.295, 0.115, 0.95, 0.92),
                          at_word="and the United States didn't",
                          credit='PUCK, “NO CHANCE TO CRITICIZE,” MAY 25, 1898 (LOC P&P, LC-DIG-PPMSCA-28704)')),
    guerrilla=dict(stem='ch08_the_war_nobody_named', first='Fighting like that', last='guerrilla warfare', term='GUERRILLA WARFARE',
                   at='guerrilla warfare', pron='/ guh-RIL-uh /', defn='small bands strike, then vanish into villages and forests',
                   vig=vig_guerrilla, seed=15, def_at=0.35),
    reconcentration=dict(stem='ch11_the_howling_wilderness', first='Moving country people', last='partly to stop it',
                         term='RECONCENTRATION', at='reconcentration', pron='/ ree-kon-sen-TRAY-shun /',
                         defn='forcing country people into guarded towns so they can’t help the fighters', vig=vig_recon, seed=3),
)


def build(key):
    c = TERMS[key]
    stem, a, b = slot(c['stem'], c['first'], c['last'])
    sc = Scene('term_' + key, stem, a, b, out=out_dir(c['out']) if c.get('out') else OUT_TERMS)
    Wd = sc.W()
    t_term = Wd.at(c['at'])
    card = card_base(c['seed'])
    # the vignette pops in piece by piece from the start; the term strip wipes on the word; the definition writes on after
    for i, (img, xy) in enumerate(c['vig']() if c.get('vig') else []):
        card.decal(img, xy, t=0.25 + i * 0.14, press=0.12, op=1.0, blend='paint')
    strip = tape_card(c['term'], 74, seed=c['seed'] + 1)
    # the term strip and pronunciation sit on the card as part of it: render the strip as a decal (wipe = write)
    srgb, sal = strip.rgb, strip.alpha
    simg = np.dstack([np.clip(srgb, 0, 255), sal * 255]).astype(np.uint8)
    simg = np.asarray(Image.fromarray(simg).rotate(1.5, resample=Image.BICUBIC, expand=True))
    card.decal(simg, (0, 40), t=t_term - 0.05, write=0.3, op=1.0, blend='paint')
    card.decal(text_img(c['pron'], 44, 'Plex', TEAL_P), (0, c.get('pron_y', 150)), t=t_term + 0.35, press=0.25, op=1.0, blend='paint')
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
    if c.get('def_at') is not None:      # owner C (added): the narration already defined it, so write it from the start
        t_def = c['def_at']
    per = 0.11
    k = 0
    for li, ln in enumerate(lines):
        n = len(ln.split())
        img = text_img(ln, 58, 'Inter8', INKC)
        card.decal(img, (0, c.get('defn_y', 250) + li * 78), t=t_def + k * per, write=n * per, op=1.0, blend='paint')
        k += n
    t_def_done = t_def + k * per
    hold = max(4.0, read_time(c['defn']))
    sc.dur = max(b - a, t_def_done + hold + 0.3)
    it = sc.add(card, at=(2200, 1300), rot=-1.5, t=-0.35)
    it.depth = 1.0
    stills = [t_term + 0.5, t_def_done + 0.5, sc.dur - 0.1]
    if c.get('puck'):
        pk = c['puck']
        t_p = Wd.at(pk['at_word'])
        sc.dur = max(sc.dur, t_p + 0.6 + read_time('NO CHANCE TO CRITICIZE'))
        sc.add(photo(ARC(pk['file']), width=900, crop=pk['crop'], seed=c['seed'] + 40, tone='color',
                     border=0.025), at=(3420, 1290), rot=2.5, t=t_p - 0.1, enter='slide', slide=(1500, -60), fall=0.6)
        # the camera eases right and out to hold both (definition type stays >= 36 px on screen)
        sc.cam([(0, 2200, 1300, 2050), (t_p - 0.1, 2200, 1302, 1990), (t_p + 0.9, 2650, 1300, 3000), (sc.dur, 2650, 1300, 2950)])
        credit(sc, pk['credit'], t0=t_p + 0.4, dur=sc.dur)
        stills = [t_term + 0.5, t_def_done + 0.3, t_p + 1.2, sc.dur - 0.1]
    else:
        sc.cam([(0, 2200, 1300, 2050), (sc.dur, 2200, 1305, 1930)])
    sc.push = 0.03
    print(f'{key}: definition on screen {sc.dur - t_def_done:.2f} s (needs {hold:.2f}); term from {t_term:.2f} s')
    return sc, stills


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
