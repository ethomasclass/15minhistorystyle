"""Ep 4 desk pieces (owner B, Dec 4, 2026), numbered as in EXPLAINERS_EP4.md: real archival photos as prints, people as
agent D's duotone cutouts (a halftone placeholder until they exist), documents as flat vector cards (docs_ep4.py), tape,
coral ink stamps, the teal hand, a slow push, on grid paper per act (desk_kit4.CH_GROUND). Every time comes from the
narration words (Words4: the real words.json, or the script estimate until the chapter is recorded).

  python -X utf8 desk_ep4.py                         render every piece -> renders/2d/<name>/<name>.mp4 (+ stills, contact)
  python -X utf8 desk_ep4.py desk_tr desk_villa      those
  python -X utf8 desk_ep4.py --stills desk_tr        quick stills (ep4/build/stills/)

Reading rule: every text stays read_time(text) after it's fully shown; a piece that needs longer than its slot runs long
and the overrun is logged (build/logs/b_render_log.txt).
"""
import os, sys, math, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit4 import *          # noqa: F401,F403
from desk_kit4 import _noise
import docs_ep4 as D
from docs_ep4 import lit, ring, stamp_on
import desk_b1
from desk_b1 import FlipCard, flag_card2

PIECES = {}
PREV = 'C:/15minhistory_renders/ep4/previews'


def piece(fn):
    PIECES[fn.__name__] = fn
    return fn


def scene(name, ch, first, last, way=None):
    ground(way or CH_GROUND[ch])
    stem, a, b = slot4(f'ch{ch:02d}', first, last)
    sc = Scene(name, stem, a, b)
    return sc, sc.W()


def need(sc, t_shown, text, floor=2.5):
    """stretch the piece so `text` stays its reading time"""
    sc.dur = max(sc.dur, t_shown + read_time(text, floor))


def ends(sc, keys):
    """camera keys, with a last key at the (final) end so the push never freezes"""
    last = keys[-1]
    sc.cam(keys + [(max(sc.dur, last[0] + 0.5), last[1], last[2], last[3] * 0.97)])


def PH(f, crop=None, width=1100, seed=1, **k):
    return photo(ARC4(f), width=width, crop=crop, seed=seed, **k)


def frame_png(mp4, t, name):
    """a still from a 3D preview (cached in build)"""
    p = os.path.join(BUILD4, 'desk_kit', name + '.png')
    if not os.path.exists(p):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof' if t < 0 else '-ss', str(t), '-i', mp4, '-frames:v', '1',
                        p], check=True)
    return p


def still_print(png, width=1300, seed=1, tone='color'):
    return photo(png, width=width, seed=seed, tone=tone, damage=0.5)


# ---------------------------------------------------------------- flat icons (RGBA, drawn for this video, no faces)
def _rgba(im_l, color):
    a = np.asarray(im_l).astype(np.uint8)
    rgba = np.zeros(a.shape + (4,), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = a
    return rgba


def icon(name, size=300, color=(36, 30, 26)):
    """flat one-colour icons on transparent: treaty_lock, rifle, anchor, clock, train, ship"""
    S = size * 2
    im = Image.new('L', (S, S), 0)
    d = ImageDraw.Draw(im)
    if name == 'treaty_lock':
        d.rectangle([S * .18, S * .08, S * .68, S * .78], fill=255)
        for i in range(5):
            d.rectangle([S * .24, S * (.18 + i * .1), S * .62, S * (.21 + i * .1)], fill=0)
        d.rounded_rectangle([S * .48, S * .52, S * .88, S * .88], radius=S * .04, fill=255)
        d.arc([S * .54, S * .34, S * .82, S * .66], 180, 360, fill=255, width=int(S * .06))
        d.ellipse([S * .64, S * .64, S * .72, S * .72], fill=0)
    elif name == 'rifle':
        d.polygon([(S * .05, S * .62), (S * .30, S * .52), (S * .36, S * .62), (S * .14, S * .74)], fill=255)   # stock
        d.rectangle([S * .30, S * .50, S * .62, S * .58], fill=255)
        d.rectangle([S * .55, S * .515, S * .97, S * .545], fill=255)                                       # barrel
        d.arc([S * .36, S * .52, S * .48, S * .68], 0, 180, fill=255, width=int(S * .02))
        d.rectangle([S * .40, S * .46, S * .46, S * .50], fill=255)
    elif name == 'anchor':
        d.ellipse([S * .42, S * .06, S * .58, S * .22], outline=255, width=int(S * .04))
        d.rectangle([S * .47, S * .2, S * .53, S * .86], fill=255)
        d.rectangle([S * .3, S * .28, S * .7, S * .33], fill=255)
        d.arc([S * .16, S * .46, S * .84, S * .9], 20, 160, fill=255, width=int(S * .06))
        d.polygon([(S * .12, S * .6), (S * .24, S * .58), (S * .2, S * .7)], fill=255)
        d.polygon([(S * .88, S * .6), (S * .76, S * .58), (S * .8, S * .7)], fill=255)
    elif name == 'clock':
        d.ellipse([S * .08, S * .08, S * .92, S * .92], outline=255, width=int(S * .05))
        for i in range(12):
            a = i / 12 * 2 * math.pi
            r0, r1 = S * .33, S * .38
            d.line([(S / 2 + r0 * math.sin(a), S / 2 - r0 * math.cos(a)), (S / 2 + r1 * math.sin(a), S / 2 - r1 * math.cos(a))],
                   fill=255, width=int(S * .02))
        d.line([(S / 2, S / 2), (S / 2 + S * .02, S * .24)], fill=255, width=int(S * .04))        # near midnight
        d.line([(S / 2, S / 2), (S * .44, S * .2)], fill=255, width=int(S * .025))
    elif name == 'train':
        d.rectangle([S * .08, S * .45, S * .62, S * .7], fill=255)
        d.rectangle([S * .5, S * .3, S * .72, S * .7], fill=255)
        d.rectangle([S * .14, S * .32, S * .22, S * .45], fill=255)
        d.polygon([(S * .02, S * .7), (S * .1, S * .55), (S * .1, S * .7)], fill=255)
        for x in (.2, .38, .6):
            d.ellipse([S * (x - .07), S * .64, S * (x + .07), S * .78], fill=255)
        d.rectangle([S * .66, S * .5, S * .96, S * .7], fill=255)
        d.ellipse([S * .74, S * .64, S * .86, S * .76], fill=255)
    elif name == 'ship':
        d.polygon([(S * .05, S * .6), (S * .95, S * .6), (S * .85, S * .75), (S * .12, S * .75)], fill=255)
        d.rectangle([S * .35, S * .45, S * .65, S * .6], fill=255)
        d.rectangle([S * .44, S * .28, S * .5, S * .45], fill=255)
        d.rectangle([S * .55, S * .32, S * .6, S * .45], fill=255)
    im = im.resize((size, size), Image.LANCZOS)
    return _rgba(im, color)


def icon_card(name, size=300, ink=(36, 30, 26), bg=None, seed=1, label=None, lsize=44):
    """an icon on a small square of card stock (bg None) or a flat colour card"""
    w = int(size * 1.35)
    if label:
        w = max(w, int(font('Plex', lsize).getlength(label) + 70))
    h = int(size * 1.35) + (int(lsize * 1.6) if label else 0)
    P = Pad(w, h, seed=seed, tint=bg, paper_mix=0.82 if bg else 0.5)
    if label:
        P.text((w / 2, int(size * 1.35) - 10), label, lsize, 'Plex', ink, anchor='ma')
    card = P.card(curl=0.2, damage=0.3)
    card.decal(icon(name, size, ink), (0, -(h - int(size * 1.35)) / 2), -99, press=0.01, op=1.0, blend='paint')
    return card


def coin_stack(n, w=170, seed=1):
    """a stack of gold coins seen from the side-above (RGBA), n coins"""
    th = int(w * 0.09)
    eh = int(w * 0.32)
    H_ = eh + th * n + 8
    rgb = np.zeros((H_, w, 3), np.float32)
    al = np.zeros((H_, w), np.float32)
    rng = np.random.default_rng(seed)
    gold, dark, light = np.array([212, 160, 60.]), np.array([150, 104, 34.]), np.array([246, 214, 120.])
    yy, xx = np.mgrid[0:H_, 0:w].astype(np.float32)
    for i in range(n):
        y0 = H_ - eh - th * (i + 1) - 4
        dx = rng.normal(0, w * 0.015)
        cx = w / 2 + dx
        e = (((xx - cx) / (w / 2 - 3)) ** 2 + ((yy - (y0 + eh / 2 + th)) / (eh / 2)) ** 2) <= 1
        band = (np.abs(xx - cx) <= w / 2 - 3) & (yy >= y0 + eh / 2) & (yy <= y0 + eh / 2 + th)
        m = e | band
        shade = 1 - 0.25 * ((xx - cx) / (w / 2)) ** 2
        rgb[m] = (dark * shade[..., None])[m]
        top = (((xx - cx) / (w / 2 - 3)) ** 2 + ((yy - (y0 + eh / 2)) / (eh / 2)) ** 2) <= 1
        rgb[top] = gold
        rim = top & ((((xx - cx) / (w / 2 - 12)) ** 2 + ((yy - (y0 + eh / 2)) / (eh / 2 - 6)) ** 2) > 1)
        rgb[rim] = light
        al[m | top] = 1
    rgba = np.dstack([rgb, al * 255]).astype(np.uint8)
    return rgba


def mosquito(size=300, color=(36, 30, 26)):
    S = size * 2
    im = Image.new('L', (S, S), 0)
    d = ImageDraw.Draw(im)
    d.ellipse([S * .44, S * .30, S * .56, S * .44], fill=255)                     # head/thorax
    d.polygon([(S * .47, S * .44), (S * .53, S * .44), (S * .51, S * .9), (S * .49, S * .9)], fill=255)   # abdomen
    d.line([(S * .5, S * .32), (S * .5, S * .05)], fill=255, width=int(S * .012))  # proboscis
    for sgn in (-1, 1):
        for k, (a, b) in enumerate(((.42, .30), (.40, .45), (.42, .62))):
            x0 = S * .5 + sgn * S * .05
            d.line([(x0, S * a), (S * .5 + sgn * S * b * 0.9, S * (a - .12 + k * .12)),
                    (S * .5 + sgn * S * .47, S * (a + .08 + k * .1))], fill=255, width=int(S * .01))
    wing = Image.new('L', (S, S), 0)
    dw = ImageDraw.Draw(wing)
    for sgn in (-1, 1):
        dw.ellipse([S * .5 + (sgn > 0) * S * .02 - (sgn < 0) * S * .34, S * .32, S * .5 + (sgn > 0) * S * .34 - (sgn < 0) * S * .02,
                    S * .5], fill=110)
    im = Image.fromarray(np.maximum(np.asarray(im), np.asarray(wing)))
    return _rgba(im.resize((size, size), Image.LANCZOS), color)


def mover(sc, rgba, path, t0, t1, scale=1.0, flap=False):
    """an RGBA thing flying across the desk in world coordinates: path(u) -> (wx, wy), u 0..1 from t0 to t1"""
    base = rgba.astype(np.float32)

    def ov(fr, t, cam):
        if t < t0 or t > t1 + 0.01:
            return
        u = ease((t - t0) / (t1 - t0))
        wx, wy = path(u)
        x, y, s = to_screen(cam, wx, wy)
        k = s * scale * (1 + (0.04 * math.sin(t * 60) if flap else 0))
        h, w = base.shape[:2]
        nw, nh = max(2, int(w * k)), max(2, int(h * k))
        im = cv2.resize(base, (nw, nh))
        x0, y0 = int(x - nw / 2), int(y - nh / 2)
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + nw), min(H, y0 + nh)
        if X1 <= X0 or Y1 <= Y0:
            return
        sub = im[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        a = sub[..., 3:4] / 255
        sh = fr[min(H - 1, Y0 + 12):min(H, Y1 + 12), min(W - 1, X0 + 10):min(W, X1 + 10)]
        ah = a[:sh.shape[0], :sh.shape[1]]
        sh *= 1 - 0.25 * ah
        fr[Y0:Y1, X0:X1] = fr[Y0:Y1, X0:X1] * (1 - a) + sub[..., :3] * a
    sc.overlays.append(ov)


def zone_map(w=1500, seed=5):
    """the Canal Zone as a flat drawn map card: the isthmus, the ten-mile Zone band, two seas named; drawn for this video"""
    h = int(w * 0.62)
    P = Pad(w, h, seed=seed, tint=(226, 236, 236), paper_mix=0.45)
    sea = (120, 170, 186)
    P.rect((0, 0, w, h), sea)
    land = (232, 222, 196)
    P.poly([(0, h * .42), (w * .2, h * .36), (w * .38, h * .44), (w * .52, h * .3), (w * .7, h * .38), (w, h * .3),
            (w, h * .72), (w * .78, h * .76), (w * .6, h * .66), (w * .45, h * .8), (w * .25, h * .7), (0, h * .78)], land)
    P.poly([(w * .44, h * .33), (w * .54, h * .3), (w * .58, h * .7), (w * .48, h * .76)], (226, 160, 150))
    P.line([(w * .49, h * .32), (w * .53, h * .73)], (60, 90, 110), 6)
    P.text((w * .22, h * .12), 'CARIBBEAN SEA', 44, 'Fell', (40, 70, 80), anchor='ma')
    P.text((w * .76, h * .86), 'PACIFIC OCEAN', 44, 'Fell', (40, 70, 80), anchor='ma')
    P.text((w * .62, h * .5), 'CANAL ZONE', 40, 'Plex', (60, 40, 36))
    return P.card(curl=0.25, damage=0.35)


def gates_card(w=1500, seed=7):
    """the National Palace gates in Port-au-Prince, closed, as a flat illustration: no figures (drawn for this video)"""
    h = int(w * 0.66)
    P = Pad(w, h, seed=seed, tint=(236, 226, 206), paper_mix=0.6)
    P.rect((0, 0, w, h * .62), (196, 214, 214))                       # sky
    P.rect((0, h * .62, w, h), (214, 196, 160))                         # ground
    pal = (244, 240, 230)
    P.rect((w * .18, h * .22, w * .82, h * .6), pal)                    # the palace front
    P.poly([(w * .42, h * .22), (w * .5, h * .1), (w * .58, h * .22)], pal)
    for i in range(9):
        x = w * (.22 + i * .07)
        P.rect((x, h * .3, x + w * .03, h * .5), (110, 130, 132))
    P.rect((w * .1, h * .52, w * .9, h * .58), (90, 86, 80))            # wall line behind the fence
    for x0 in (w * .14, w * .52):                                       # two leaves of iron gate, shut
        for i in range(12):
            x = x0 + i * w * .028
            P.rect((x, h * .48, x + w * .008, h * .9), (34, 32, 30))
            P.poly([(x - 6, h * .48), (x + w * .004, h * .44), (x + w * .008 + 6, h * .48)], (34, 32, 30))
        P.rect((x0, h * .56, x0 + w * .33, h * .575), (34, 32, 30))
        P.rect((x0, h * .8, x0 + w * .33, h * .815), (34, 32, 30))
    P.rect((w * .12, h * .42, w * .145, h * .92), (60, 56, 52))
    P.rect((w * .86, h * .42, w * .885, h * .92), (60, 56, 52))
    P.rect((w * .49, h * .4, w * .515, h * .92), (60, 56, 52))
    return P.card(curl=0.25, damage=0.35)


# ================================================================ #7 ch 2: three presidents, three promises
@piece
def desk_three_presidents():
    sc, Wd = scene('desk_three_presidents', 2, 'Over the next twenty', 'in the Marines?')
    t_three, t_stick, t_dol, t_mor, t_why = (Wd.at('three presidents'), Wd.at('a big stick'), Wd.at('One promised dollars'),
                                             Wd.at('One promised morals'), Wd.at('So why'))
    xs = [1150, 2200, 3250]
    sc.push = 0.05                                     # Dec 7: the default push cropped the title tape at the end
    for i, (n, tab, tt) in enumerate(zip(('roosevelt', 'taft', 'wilson'), ('BIG STICK', 'DOLLARS', 'MORALS'),
                                         (t_stick, t_dol, t_mor))):
        sc.add(person(n, 820, seed=10 + i), at=(xs[i], 1200), rot=(-2, 1.5, -1)[i], t=(-0.6, 0.5, t_three - 0.1)[i])   # Dec 12: the desk was bare for 1.6 s
        sc.add(label_card([tab], 700, 74, color=CORAL_RGB if False else None, seed=20 + i), at=(xs[i], 1800),
               rot=(1.5, -1, 2)[i], t=tt - 0.1, fall=0.35)
    tape(sc, 'ROOSEVELT · TAFT · WILSON', (2200, 560), t_three + 0.6, 56, sub='1901 - 1921')     # Dec 7: 380 -> 450, stamp 2230 -> 2100: the end push cropped the tape
    t_m = t_why + 0.2
    sc.add(ink_card(stamp('MARINES', top='ALL THREE SENT IN THE', size=118, rot=-7, seed=5)), at=(2200, 2050), t=t_m)
    sc.shake.append((t_m, 6))
    need(sc, t_m, 'ALL THREE SENT IN THE MARINES')
    ends(sc, autocam(sc, [0, t_mor + 0.6, t_why], extra=[(0, 720, 620, 3680, 1900)]))
    credit(sc, 'PORTRAITS: T. ROOSEVELT c. 1904, W. H. TAFT 1909, W. WILSON 1912 (LOC)', t0=t_three + 1.0, dur=sc.dur)
    return sc, [t_three + 1.2, t_stick + 0.8, t_mor + 0.8, t_m + 0.6, sc.dur - 0.1], \
        ['three cutouts', 'BIG STICK', 'MORALS', 'MARINES stamp', 'end']


# ================================================================ #9 ch 2: we'll come back to this room
@piece
def desk_come_back():
    sc, Wd = scene('desk_come_back', 2, "We'll come back", 'promise to Cuba.')
    t_room, t_cuba = Wd.at('this room'), Wd.at('promise to Cuba')
    p = frame_png(f'{PREV}/set11/set11_s11_12.mp4', 2.5, 'set11_chamber_empty')   # Dec 12: the shut doors printed nearly black
    sc.add(still_print(p, 1500, seed=31), at=(2100, 1250), rot=-2, t=-0.6)
    tape(sc, 'HAITI · JUNE 1917', (2150, 1980), t_room - 0.1, 56)
    need(sc, t_room - 0.1, 'HAITI · JUNE 1917')
    ends(sc, autocam(sc, [0, sc.dur]))
    return sc, [0.6, t_room + 0.8, sc.dur - 0.1], ['the shut doors (SET 11)', 'tape', 'end']


# ================================================================ #12 ch 3: the Platt Amendment
@piece
def desk_platt():
    sc, Wd = scene('desk_platt', 3, 'In 1901, Congress said', 'who proposed it.')
    # draft 2: "...conditions into their new constitution. The list is called the Platt Amendment, after the senator who
    # proposed it." (the title tape now lands before the senator)
    t_leave, t_cond, t_const, t_senator, t_attach, t_called = (Wd.at('the army would leave'), Wd.at('American conditions'),
                                                               Wd.at('new constitution'), Wd.at('after the senator'),
                                                               Wd.at('The list is called'), Wd.at('the Platt Amendment'))
    teller, ts = D.teller_card(1300)
    it_t = sc.add(teller, at=(2200, 1250), rot=-1.5, t=-0.6)
    lit(it_t, ts, 'leave', t_leave - 0.2)
    it_t.exit = (t_cond - 0.5, -1150, 40)              # the Teller card slides left; the Platt card comes in beside it
    platt, ps = D.platt_card(1500)
    it_p = sc.add(platt, at=(2650, 1300), rot=1.2, t=t_cond - 0.3, enter='slide', slide=(1800, 0), fall=0.7)
    lit(it_p, ps, 'teller_q', t_const)
    sc.add(person('platt', 640, seed=41), at=(1150, 1820), rot=-3, t=t_senator - 0.3)
    tape(sc, 'ORVILLE H. PLATT', (1150, 2290), t_senator + 0.3, 56, sub='SENATOR, CONNECTICUT')
    tape(sc, 'THE PLATT AMENDMENT', (2650, 460), t_attach + 0.6, 62, sub='ARMY APPROPRIATION ACT, 1901')
    need(sc, t_attach + 0.8, 'THE PLATT AMENDMENT ARMY APPROPRIATION ACT, 1901')
    ends(sc, autocam(sc, [0, t_cond - 0.3, t_cond + 0.8, t_senator - 0.2]))
    credit(sc, 'ORVILLE H. PLATT, 1902 (LOC) · 30 STAT. 738 AND 31 STAT. 897, REDRAWN', t0=t_senator + 0.6, dur=sc.dur)
    return sc, [1.5, t_const + 0.8, t_called + 1.0, t_senator + 1.0, sc.dur - 0.1], \
        ['Teller line lit', 'Platt page, Teller quote lit', 'title tape', 'Platt cutout', 'end']


# ================================================================ #13 ch 3: three articles, three icons
@piece
def desk_platt_articles():
    sc, Wd = scene('desk_platt_articles', 3, "Cuba couldn't sign", 'for naval bases.')
    t1, t2, t3 = Wd.at("Cuba couldn't sign"), Wd.at('could send in troops'), Wd.at('had to lease')
    platt, ps = D.platt_card(1500)
    it = sc.add(platt, at=(1700, 1300), rot=1.2, t=-0.6)
    for k, t, ic, y in (('I', t1, 'treaty_lock', 760), ('III', t2, 'rifle', 1300), ('VII', t3, 'anchor', 1840)):
        lit(it, ps, k, t - 0.05)
        sc.add(icon_card(ic, 260, seed=hash(ic) % 100, bg=CORAL_RGB, ink=(250, 244, 232)), at=(2950, y), rot=-2, t=t + 0.1,
               fall=0.3)
    tape(sc, 'NO TREATIES THAT GIVE AWAY INDEPENDENCE', (3000, 1000), t1 + 0.5, 40)
    tape(sc, 'U.S. TROOPS WHEN IT DECIDES', (3000, 1540), t2 + 0.5, 40)
    tape(sc, 'LAND FOR NAVAL BASES', (3000, 2080), t3 + 0.5, 40)
    need(sc, t3 + 0.5, 'LAND FOR NAVAL BASES')
    ends(sc, autocam(sc, [0, t1 + 0.2, t2 + 0.2, t3 + 0.2]))
    return sc, [t1 + 1.2, t2 + 1.2, t3 + 1.2, sc.dur - 0.1], ['I + lock', 'III + rifle', 'VII + anchor', 'end']


# ================================================================ #14 ch 3: the convention's vote
@piece
def desk_convention_vote():
    sc, Wd = scene('desk_convention_vote', 3, 'The Cubans writing', 'votes to eleven.')
    t0, t_acc, t16, t11 = Wd.at('The Cubans writing'), Wd.at('They accepted'), Wd.at('sixteen votes'), Wd.at('to eleven')
    sc.add(label_card(['CUBAN CONVENTION'], 1500, 86, seed=51, sub='HAVANA · JUNE 12, 1901', sub_size=44), at=(2200, 640),
           rot=-1, t=t0 - 0.2)
    def chip(color, seed):
        im = Image.new('L', (150, 150), 0)
        ImageDraw.Draw(im).ellipse([6, 6, 144, 144], fill=255)
        rgba = _rgba(im, color)
        return rgba_card(rgba, seed=seed, thick=2.5)
    for i in range(16):                              # YES: a stack of 16
        sc.add(chip((246, 238, 222), 60 + i), at=(1500 + (i % 2) * 6, 2050 - i * 34), t=t16 - 0.2 + i * 0.045, fall=0.2,
               hop=0.3)
    for i in range(11):                              # NO: a stack of 11
        sc.add(chip(CORAL_RGB, 90 + i), at=(2900 + (i % 2) * 6, 2050 - i * 34), t=t11 - 0.1 + i * 0.045, fall=0.2, hop=0.3)
    wtext(sc, 1500, 1300, '16 YES', 110, t16 + 0.5, family='Abril', anchor='ma')
    wtext(sc, 2900, 1400, '11 NO', 110, t11 + 0.4, family='Abril', anchor='ma')
    tape(sc, 'THE LIST, OR THE ARMY', (2200, 1050), t0 + 1.0, 56)
    need(sc, t16 + 0.5, '16 YES 11 NO')
    ends(sc, autocam(sc, [0, t16 - 0.4], extra=[(t16, 1200, 1100, 3200, 1650)]))
    return sc, [t0 + 1.5, t16 + 0.9, t11 + 0.9, sc.dur - 0.1], ['card', '16 stack', '11 stack', 'end']


# ================================================================ #19 ch 4: Theodore Roosevelt
@piece
def desk_tr():
    sc, Wd = scene('desk_tr', 4, 'Theodore Roosevelt became', 'soldiers in Cuba.')
    # draft 2 drops McKinley: "...became president in 1901. He was forty-two, and he'd become famous leading volunteer
    # soldiers in Cuba." (the McKinley tape is gone)
    t0, t_1901, t_42, t_cuba = (Wd.at('Theodore Roosevelt'), Wd.at('president in 1901'), Wd.at('forty-two'),
                                Wd.at('volunteer soldiers'))
    sc.add(person('roosevelt', 1150, seed=61), at=(1800, 1250), rot=-2, t=-0.6)
    sc.add(label_card(['PRESIDENT, 1901'], 900, 74, seed=62), at=(3000, 950), rot=2, t=t_1901 + 0.2)
    tape(sc, 'AGE 42', (3000, 1400), t_42 + 0.1, 62, sub='THE YOUNGEST PRESIDENT')
    pen(sc, 'Rough Riders, Cuba, 1898', (3000, 1850), t_cuba + 0.2, 60)
    need(sc, t_cuba + 0.7, 'Rough Riders, Cuba, 1898')
    ends(sc, autocam(sc, [0, t0 + 0.5]))
    credit(sc, person_credit('roosevelt'), t0=1.0, dur=sc.dur)
    return sc, [0.8, t_1901 + 1.0, t_42 + 0.8, t_cuba + 1.4, sc.dur - 0.1], ['cutout', 'PRESIDENT 1901', 'AGE 42', 'hand', 'end']


# ================================================================ #28 ch 4: Bunau-Varilla
@piece
def desk_bunau_varilla():
    sc, Wd = scene('desk_bunau_varilla', 4, 'Philippe Bunau-Varilla was', 'in Washington.')
    t0, t_fail, t_17, t_rep = (Wd.at('Philippe Bunau-Varilla'), Wd.at('failed French canal'), Wd.at('seventeen years'),
                               Wd.at('its representative'))
    # the French canal works photo is NOT in hand: the Hay + Bunau-Varilla State Dept photo (Nov 13, 1903) sits behind
    sc.add(PH('ch04_hay_and_bunau_varilla_state_dept_nov13_1903.jpg', None, 1250, seed=71, tone='silver'), at=(3000, 1100),
           rot=2.5, t=t_rep - 0.6)
    sc.add(person('bunau_varilla', 900, seed=72), at=(1600, 1250), rot=-2, t=-0.6)
    tape(sc, 'PHILIPPE BUNAU-VARILLA', (1600, 2000), t0 + 0.4, 56, sub='FRENCH ENGINEER')
    tape(sc, 'THE FRENCH CANAL, ABANDONED 1889', (3000, 380), t_fail + 0.1, 46)
    tape(sc, 'GONE FROM PANAMA 17 YEARS', (3000, 1750), t_17 - 0.2, 42)
    tape(sc, "PANAMA'S MAN IN WASHINGTON", (3000, 2050), t_rep, 46)
    need(sc, t_rep + 0.2, "PANAMA'S MAN IN WASHINGTON")
    ends(sc, autocam(sc, [0, t_fail - 0.2, t_rep - 0.4]))
    credit(sc, person_credit('bunau_varilla') + ' · WITH JOHN HAY, NOV. 13, 1903 (CLINEDINST)', t0=1.0, dur=sc.dur)
    return sc, [1.0, t_fail + 1.0, t_17 + 1.0, t_rep + 1.2, sc.dur - 0.1], ['cutout', 'French canal', '17 years',
                                                                             'Washington + photo', 'end']


# ================================================================ #30 ch 4: the treaty signed at night
@piece
def desk_treaty_night():
    sc, Wd = scene('desk_treaty_night', 4, 'Bunau-Varilla signed the treaty', 'No Panamanian signed the treaty.')
    t_sign, t_night, t_deleg, t_zone, t_forever, t_40, t_owned, t_no = (
        Wd.at('Bunau-Varilla signed'), Wd.at('the night before'), Wd.at("Panama's own delegates"), Wd.at('a zone across'),
        Wd.at('forever'), Wd.at('forty million'), Wd.at('Bunau-Varilla owned'), Wd.at('No Panamanian'))
    card, sp = D.hbv_card(1250)
    it = sc.add(card, at=(1500, 1300), rot=-1.5, t=-0.6)
    lit(it, sp, 'bv', t_sign + 0.1, color=TEAL_RGB)
    sc.add(icon_card('clock', 300, seed=81, label='NOV. 18, 1903, NIGHT', lsize=40), at=(2650, 650), rot=3, t=t_night - 0.1)
    sc.add(icon_card('train', 300, seed=82, label="PANAMA'S DELEGATES: NEXT DAY", lsize=30), at=(3550, 700), rot=-2,
           t=t_deleg + 0.1, enter='slide', slide=(1200, 0), fall=0.6)
    tape(sc, 'A ZONE 10 MILES WIDE, FOREVER', (2950, 1250), t_zone + 0.4, 50)
    for i, n in enumerate((9, 13, 7, 11)):
        sc.add(rgba_card(coin_stack(n, 190, seed=i), seed=300 + i), at=(2550 + i * 260, 1900 - n * 8), t=t_40 - 0.2 + i * 0.12,
               fall=0.3, hop=0.4)
    t_c = t_40
    wtext(sc, 2950, 1450, lambda t: '$' + counter(t, t_c, 1.2, 40000000), 120, t_c - 0.05, family='Abril', anchor='ma')
    sc.add(label_card(['FRENCH CANAL COMPANY'], 880, 52, seed=83, color=(240, 222, 196)), at=(2950, 2150), rot=1.5,
           t=t_40 + 0.8, fall=0.3)
    pen(sc, 'Bunau-Varilla owned shares', (2950, 2400), t_owned + 0.2, 60)
    t_st = t_no + 0.1
    it.decal(stamp('NOT ONE', top='PANAMANIAN SIGNATURES:', size=104, rot=-9, seed=8), (-60, 700), t=t_st, press=0.1)
    sc.shake.append((t_st, 7))
    need(sc, t_st, 'PANAMANIAN SIGNATURES: NOT ONE')
    sc.push = 0.02                      # Dec 12: the push cropped the clock card
    ends(sc, autocam(sc, [0, t_night - 0.3, t_40 - 0.4, t_no - 0.3], margin=1.42, extra=[(t_40, 2500, 1300, 3400, 1500)]))
    credit(sc, 'HAY-BUNAU-VARILLA TREATY, LAST PAGE (FROM BUNAU-VARILLA, PANAMA, 1913), REDRAWN', t0=1.0,
           dur=max(3.0, t_owned - 1.5))         # Dec 7: gone before the pen line lands on the bottom edge
    return sc, [1.2, t_deleg + 1.0, t_40 + 1.5, t_owned + 1.0, t_st + 0.8, sc.dur - 0.1], \
        ['treaty page', 'clock + train', '$40,000,000', 'shares', 'NOT ONE stamp', 'end']


# ================================================================ #33 ch 5: TR at the steam shovel (silent insert in SET 4)
@piece
def desk_steam_shovel():
    sc, Wd = scene('desk_steam_shovel', 5, 'Digging the canal', 'ten years,')
    sc.add(PH('ch04_roosevelt_at_steam_shovel_culebra_1906_stereo.jpg', (0.03, 0.06, 0.495, 0.94), 1500, seed=91,
              tone='sepia'), at=(2200, 1300), rot=-1.5, t=-0.6)
    tape(sc, 'CULEBRA CUT, NOV. 1906', (2300, 2000), 0.4, 50)
    sc.dur = max(sc.dur, 3.2)
    ends(sc, autocam(sc, [0, sc.dur]))
    credit(sc, 'PRESIDENT ROOSEVELT RUNNING AN AMERICAN STEAM-SHOVEL, UNDERWOOD & UNDERWOOD, 1906 (LOC)', t0=0.3, dur=sc.dur)
    return sc, [0.8, sc.dur - 0.1], ['print', 'end push']


# ================================================================ #34 ch 5: the mosquito and the swamps
@piece
def desk_mosquito():
    sc, Wd = scene('desk_mosquito', 5, 'The first enemy', 'mosquitoes bred.')
    # draft 2: "American doctors wiped out yellow fever in Panama by getting rid of the standing water where mosquitoes
    # bred." (the stamp now comes first, then the swamps flip)
    t0, t_drain, t_mosq, t_doc, t_yf = (Wd.at('The first enemy'), Wd.at('getting rid of'), Wd.at('mosquitoes bred'),
                                        Wd.at('American doctors'), Wd.at('yellow fever'))
    sc.add(zone_map(1700), at=(2000, 1200), rot=-1, t=-0.6)
    mover(sc, mosquito(260), lambda u: (900 + 2300 * u, 900 + 300 * math.sin(u * 7)), t0, t_mosq + 0.6, flap=True)
    flips = []
    for i in range(4):
        fr = label_card([('RAIN BARREL', 'WATER TANK', 'CISTERN', 'BUCKET')[i]], 520, 64,   # Dec 12: the yellow-fever mosquito bred in
                        seed=100 + i, color=(120, 190, 176), ink=(20, 18, 14))
        bk = label_card([('COVERED', 'SCREENED', 'COVERED', 'EMPTIED')[i]], 520, 64,   # household water, not swamps (SCRIPT ch 5)
                        seed=110 + i, color=(232, 220, 190))
        bk = Card(bk.rgb[:fr.h, :fr.w] if bk.h >= fr.h else np.pad(bk.rgb, ((0, fr.h - bk.h), (0, 0), (0, 0)), mode='edge'),
                  np.ones((fr.h, fr.w), np.float32), curl=0.2, seed=120 + i)
        f = FlipCard(fr, bk, [t_drain + 0.3 + i * 0.35])
        sc.add(f, at=(800 + i * 620, 2150), rot=(-2, 1, -1, 2)[i], t=t0 + 0.2 + i * 0.1, fall=0.3)
    t_st = t_yf - 0.1
    sc.add(ink_card(stamp('WIPED OUT', top='YELLOW FEVER', size=104, rot=-8, seed=9)), at=(3550, 1150), t=t_st)
    sc.shake.append((t_st, 6))
    need(sc, t_st, 'YELLOW FEVER WIPED OUT')
    need(sc, t_drain + 1.4, 'COVERED', floor=1.0)
    ends(sc, autocam(sc, [0, t_yf - 0.3, t_drain], extra=[(t_yf - 0.3, 3150, 900, 3950, 1400)]))
    credit(sc, 'MAP AND MOSQUITO DRAWN FOR THIS VIDEO', t0=1.0, dur=3.0)
    return sc, [t0 + 1.0, t_st + 0.6, t_drain + 1.6, sc.dur - 0.1], ['zone + mosquito', 'stamp', 'swamps flip', 'end']


# ================================================================ #40 ch 6: Monroe
@piece
def desk_monroe():
    sc, Wd = scene('desk_monroe', 6, 'Back in 1823', 'the Americas.')
    t0, t_eur, t_col = Wd.at('Back in 1823'), Wd.at('told Europe'), Wd.at('new colonies')
    sc.add(person('monroe', 900, seed=131), at=(1350, 1250), rot=-2, t=-0.6)
    sc.add(label_card(['1823'], 520, 110, seed=132), at=(1350, 2050), rot=2, t=t0 + 0.2)
    # the flat line down the Atlantic: EUROPE | THE AMERICAS
    def ov(fr, t, cam):
        if t < t_eur:
            return
        u = ease_out(clamp((t - t_eur) / 0.8))
        x, y0, s = to_screen(cam, 2900, 450)
        _, y1, _ = to_screen(cam, 2900, 450 + 1700 * u)
        lw = max(4, int(22 * s))
        x0i = int(x - lw / 2)
        fr[int(max(0, y0)):int(min(H, y1)), max(0, x0i):min(W, x0i + lw)] = np.array(TEAL_RGB, np.float32)
    sc.overlays.append(ov)
    wtext(sc, 2450, 1150, 'THE AMERICAS', 110, t_eur + 0.4, family='Abril', anchor='ma')
    wtext(sc, 3400, 1150, 'EUROPE', 110, t_eur + 0.2, family='Abril', anchor='ma')
    pen(sc, 'no new colonies here', (2400, 1650), t_col + 0.1, 70)
    need(sc, t_col + 0.9, 'no new colonies here')
    ends(sc, autocam(sc, [0, t_eur - 0.2], extra=[(t_eur, 2100, 400, 3700, 2200)]))
    credit(sc, person_credit('monroe'), t0=0.8, dur=sc.dur)
    return sc, [0.9, t_eur + 1.2, t_col + 1.5, sc.dur - 0.1], ['Monroe', 'the line', 'hand', 'end']


# ================================================================ #50 ch 7: Taft
@piece
def desk_taft():
    sc, Wd = scene('desk_taft', 7, 'The next president', 'of the Philippines.')
    t0, t_gov, t_isl = Wd.at('William Howard Taft'), Wd.at('American governor'), Wd.at('the Philippines')
    pr = photo(ARC3('ch06_taft_governor_at_desk_manila_c1901.jpg'), width=1200, seed=141, tone='silver', damage=0.6)
    it = sc.add(pr, at=(3000, 1150), rot=2.5, t=t_gov - 0.4)
    it.dim = lambda t: 0.25                            # faint: it sits behind
    sc.add(person('taft', 1050, seed=142), at=(1700, 1250), rot=-2, t=-0.6)
    tape(sc, 'WILLIAM HOWARD TAFT', (1700, 2050), t0 + 0.3, 58, sub='PRESIDENT, 1909')
    sc.add(label_card(['GOVERNOR OF THE', 'PHILIPPINES, 1901'], 980, 62, seed=143), at=(3000, 2000), rot=-1.5, t=t_gov + 0.2)
    need(sc, t_gov + 0.4, 'GOVERNOR OF THE PHILIPPINES, 1901')
    ends(sc, autocam(sc, [0, t_gov - 0.3]))
    credit(sc, person_credit('taft') + ' · TAFT AT HIS DESK, MANILA, c. 1901 (LOC)', t0=1.0, dur=sc.dur)
    return sc, [1.0, t_gov + 1.2, sc.dur - 0.1], ['Taft', 'governor card + photo', 'end']


# ================================================================ #55 ch 7: Butler, young
@piece
def desk_butler():
    sc, Wd = scene('desk_butler', 7, 'One of their officers', 'until 1933.')
    t0, t_again, t_stay, t_1933 = Wd.at('Smedley Butler'), Wd.at('turn up again'), Wd.at('The Marines stayed'), Wd.at('until 1933')
    sc.add(person('butler_young', 1000, seed=151), at=(1600, 1250), rot=-2, t=-0.6)
    tape(sc, 'SMEDLEY BUTLER', (1600, 2120), t0 + 0.3, 58, sub='U.S. MARINES · PHOTO c. 1898')
    sc.add(label_card(['MAJOR, U.S. MARINES'], 980, 62, seed=152, sub='NICARAGUA, 1912'), at=(3000, 900), rot=2, t=t0 + 0.8)
    pen(sc, 'remember him', (3000, 1300), t_again + 0.1, 64)
    sc.add(label_card(['MARINES STAY', 'UNTIL 1933'], 900, 74, seed=153, color=CORAL_RGB, ink=(20, 18, 14)),
           at=(3000, 1850), rot=-1.5, t=t_stay + 0.3)
    need(sc, t_stay + 0.5, 'MARINES STAY UNTIL 1933')
    ends(sc, autocam(sc, [0, t_again, t_stay]))
    credit(sc, person_credit('butler_young'), t0=1.0, dur=sc.dur)
    return sc, [1.0, t_again + 1.0, t_1933 + 1.0, sc.dur - 0.1], ['Butler', 'remember him', 'UNTIL 1933', 'end']


# ================================================================ #56 ch 8: Wilson
@piece
def desk_wilson():
    sc, Wd = scene('desk_wilson', 8, 'Woodrow Wilson became', 'them around.')
    t0, t_dem, t_pers = Wd.at('Woodrow Wilson'), Wd.at('stood for democracy'), Wd.at('persuaded')
    sc.add(person('wilson', 1100, seed=161), at=(1750, 1250), rot=-2, t=-0.6)
    sc.add(label_card(['PRESIDENT, 1913'], 900, 74, seed=162), at=(3050, 850), rot=2, t=t0 + 0.6)
    tape(sc, 'DEMOCRACY · HUMAN RIGHTS', (3050, 1300), t_dem + 0.1, 50)
    pen(sc, 'persuade, not push', (3050, 1750), t_pers + 0.1, 66)
    need(sc, t_pers + 0.9, 'persuade, not push')
    ends(sc, autocam(sc, [0, t0 + 0.6]))
    credit(sc, person_credit('wilson'), t0=1.0, dur=sc.dur)
    return sc, [1.0, t_dem + 0.9, t_pers + 1.4, sc.dur - 0.1], ['Wilson', 'tape', 'hand', 'end']


# ================================================================ #61 ch 8: recognizing Huerta
@piece
def desk_recognize():
    sc, Wd = scene('desk_recognize', 8, 'Many countries accepted', "hadn't been elected.")
    t0, t_wil, t_el = Wd.at('Many countries'), Wd.at('Wilson refused'), Wd.at("hadn't been elected")
    sc.add(person('huerta', 760, seed=171), at=(1100, 1250), rot=-2, t=-0.6)
    keys = ['britain', 'germany', 'france', 'japan']
    for i, k in enumerate(keys):
        sc.add(flag_card(k, 460, seed=180 + i), at=(2300 + i * 40, 1100 + i * 40), rot=(-4, 3, -2, 5)[i], t=t0 - 0.2 + i * 0.12,
               fall=0.3)
    sc.add(flag_card2('spain', 460, seed=185), at=(2460, 1260), rot=-1, t=t0 + 0.3, fall=0.3)
    tape(sc, 'RECOGNIZED HUERTA', (2450, 1750), t0 + 0.6, 50)
    sc.add(label_card(['U.S.: NO'], 760, 96, seed=186, color=TEAL_RGB, ink=(17, 17, 17)), at=(3500, 1250), rot=2,
           t=t_wil - 0.1, enter='slide', slide=(-900, 0), fall=0.5)
    pen(sc, 'not elected', (3500, 1700), t_el + 0.1, 64)
    need(sc, t_el + 0.1, 'not elected')
    ends(sc, autocam(sc, [0, t_wil - 0.2]))
    credit(sc, person_credit('huerta'), t0=0.6, dur=sc.dur)
    return sc, [t0 + 1.0, t_wil + 0.8, sc.dur - 0.1], ['stack', 'U.S.: NO', 'end']


# ================================================================ #64 ch 8: Villa and Columbus
@piece
def desk_villa():
    sc, Wd = scene('desk_villa', 8, 'In 1916, a Mexican', 'eighteen Americans.')
    # draft 2: "In 1916, a Mexican rebel named Pancho Villa, angry that Wilson had backed his rival, raided a town in New
    # Mexico and killed eighteen Americans."
    t0, t_back, t_mar, t_col, t_18 = (Wd.at('Pancho Villa'), Wd.at('had backed his rival'), Wd.at('raided a town'),
                                      Wd.at('in New Mexico'), Wd.at('eighteen Americans'))
    sc.add(PH('ch07_columbus_nm_post_office_after_raid_1916.jpg', None, 1400, seed=191, tone='sepia'), at=(2900, 1150),
           rot=2, t=t_mar - 0.4)
    sc.add(person('villa', 820, seed=192), at=(1350, 1300), rot=-2, t=-0.6)     # the photo sits behind the cutout
    tape(sc, 'PANCHO VILLA', (1350, 2150), t0 + 0.3, 58, sub='MEXICAN REBEL')
    sc.add(label_card(['COLUMBUS, NEW MEXICO', 'MARCH 9, 1916'], 1100, 60, seed=193), at=(2900, 1950), rot=-1.5,
           t=t_col + 0.1)
    t_c = t_18
    wtext(sc, 2900, 330, lambda t: counter(t, t_c, 0.6, 18) + ' KILLED', 80, t_c - 0.05, family='Abril', anchor='ma')
    need(sc, t_c + 0.6, '18 KILLED', floor=2.0)
    ends(sc, autocam(sc, [0, t_mar - 0.4, t_18 - 0.2], extra=[(t_18, 2300, 300, 3500, 450)]))
    credit(sc, person_credit('villa') + ' · POST OFFICE, COLUMBUS, N.M., 1916 (BAIN, LOC)', t0=1.0, dur=sc.dur)
    return sc, [1.0, t_col + 1.2, t_18 + 1.2, sc.dur - 0.1], ['Villa', 'Columbus card + photo', '18', 'end']


# ================================================================ #69 ch 9: July 1915, the palace gates
@piece
def desk_july1915():
    sc, Wd = scene('desk_july1915', 9, 'In July of 1915', 'killed its president.')
    # draft 2: "In July of 1915, after years of fighting over who would rule Haiti, a crowd killed its president."
    t0, t_jul, t_pris = Wd.at('after years of fighting'), Wd.at('In July of 1915'), Wd.at('a crowd killed')
    sc.add(gates_card(1700), at=(2000, 1250), rot=-1, t=-0.6)
    tape(sc, 'SIX PRESIDENTS, 1911-1915', (3300, 650), t0 + 0.8, 46)
    sc.add(calendar_leaf('JULY', '27', '1915', 'TUESDAY', 560, seed=201), at=(3500, 1450), rot=3, t=t_jul - 0.1)
    tape(sc, 'THE NATIONAL PALACE, PORT-AU-PRINCE', (2000, 1900), t_jul + 0.4, 44)     # Dec 7: up, off the credit
    need(sc, t_jul + 0.4, 'THE NATIONAL PALACE, PORT-AU-PRINCE')
    ends(sc, autocam(sc, [0, t_jul - 0.3, t_pris]))
    credit(sc, 'THE PALACE GATES DRAWN FOR THIS VIDEO', t0=1.0, dur=3.0)
    return sc, [1.0, t_jul + 1.0, sc.dur - 0.1], ['gates', 'calendar + tape', 'end']


# ================================================================ #70 ch 9: the 1915 treaty
@piece
def desk_haiti_treaty():
    sc, Wd = scene('desk_haiti_treaty', 9, 'By September', 'nineteen years.')
    t0, t_cus, t_mon, t_pol, t_stay = (Wd.at('By September'), Wd.at('its taxes'), Wd.at('its spending'),
                                       Wd.at('police force'), Wd.at('nineteen years'))
    card, sp = D.haiti_treaty_card(1500)
    it = sc.add(card, at=(1800, 1300), rot=-1.2, t=-0.6)
    for k, t in (('customs', t_cus), ('finances', t_mon), ('police', t_pol)):
        lit(it, sp, k, t - 0.05)
    sc.add(label_card(['SEPT. 16, 1915'], 760, 74, seed=211), at=(3300, 700), rot=2, t=t0 + 0.2)
    sc.add(label_card(['MARINES STAY', '19 YEARS'], 840, 80, seed=212, color=CORAL_RGB, ink=(20, 18, 14)),
           at=(3350, 1800), rot=-2, t=t_stay - 0.9)
    need(sc, t_stay - 0.7, 'MARINES STAY 19 YEARS')
    ends(sc, autocam(sc, [0, t_cus, t_pol, t_stay - 0.4]))
    credit(sc, 'TREATY BETWEEN THE UNITED STATES AND HAITI, SEPT. 16, 1915, REDRAWN', t0=1.0, dur=sc.dur)
    return sc, [t_cus + 0.8, t_pol + 0.8, t_stay + 1.0, sc.dur - 0.1], ['customs lit', 'police lit', '19 YEARS', 'end']


# ================================================================ #72 ch 10: the constitution drafted in Washington
@piece
def desk_constitution():
    sc, Wd = scene('desk_constitution', 10, 'The room at the start', 'their own.')
    # draft 2: "In 1917, American officials in Washington wrote a new constitution... Haiti's lawmakers refused to pass it"
    t0, t_sd, t_land, t_down = (Wd.at('The room at the start'), Wd.at('officials in Washington'), Wd.at('foreigners own land'),
                                Wd.at('refused to pass it'))
    p = frame_png(f'{PREV}/set11/set11_s11_12.mp4', 1.0, 'set11_empty_chamber')
    sc.add(still_print(p, 1250, seed=221), at=(1150, 1050), rot=-3, t=-0.6)
    tape(sc, "HAITI'S LEGISLATURE", (1150, 1700), t0 + 0.4, 50)
    card, sp = D.constitution_card(1400)
    it = sc.add(card, at=(2800, 1350), rot=1.2, t=t_sd - 0.4)
    stamp_on(it, stamp('WASHINGTON', top='DRAFTED IN', size=96, rot=-7, seed=6), (sp['stamp'][0] + 330, sp['stamp'][1] + 140),
             t_sd + 1.6)
    lit(it, sp, 'land', t_land - 0.1)
    sc.add(label_card(['REFUSED'], 760, 86, seed=222, color=CORAL_RGB, ink=(20, 18, 14),
                      sub="BY HAITI'S LAWMAKERS", sub_size=36), at=(1250, 2100), rot=-2, t=t_down)
    need(sc, t_down + 0.3, "REFUSED BY HAITI'S LAWMAKERS")
    ends(sc, autocam(sc, [0, t_sd - 0.4, t_land - 0.3, t_down - 0.3]))
    credit(sc, 'DRAFT CONSTITUTION FOR HAITI, 1917, REDRAWN (LAND CLAUSE AS STATED IN CRS 94-459)', t0=1.0,
           dur=sc.dur)
    return sc, [1.0, t_sd + 2.0, t_land + 1.0, t_down + 1.2, sc.dur - 0.1], ['chamber print', 'DRAFTED IN WASHINGTON',
                                                                             'land clause lit', 'REFUSED', 'end']


# ================================================================ #73 ch 10: the order, and who carried it
@piece
def desk_butler_order():
    sc, Wd = scene('desk_butler_order', 10, 'The officer who walked', 'thirteen years.')
    # draft 2: "...Haiti's own president had signed it, under American pressure. Haiti's legislature didn't meet again for
    # thirteen years." (it next met in 1930: SCRIPT verify 0b)
    t0, t_head, t_name, t_sig, t_press, t_12 = (Wd.at('The officer who walked'), Wd.at("head of Haiti's police"),
                                                Wd.at('Smedley Butler'), Wd.at('had signed it'), Wd.at('American pressure'),
                                                Wd.at('thirteen years'))
    sc.add(person('butler_old', 860, seed=231), at=(1250, 1400), rot=-2, t=-0.6)
    tape(sc, 'SMEDLEY BUTLER', (1250, 2050), t_name + 0.2, 58, sub='THE MARINE FROM NICARAGUA · PHOTO 1927')
    sc.add(label_card(['COMMANDER, HAITIAN', 'GENDARMERIE'], 1000, 62, seed=232), at=(1300, 520), rot=1.5, t=t_head + 0.1)
    card, sp = D.decree_card(1150)
    it = sc.add(card, at=(2600, 1300), rot=-1, t=t_sig - 0.5)
    ring(it, sp, 'sig', t_sig + 0.6)
    sc.add(person('dartiguenave', 700, seed=233), at=(3600, 1050), rot=3, t=t_sig + 0.1)
    tape(sc, 'PRES. DARTIGUENAVE', (3600, 1620), t_sig + 0.6, 46, sub='PRESSURED TO SIGN')
    sc.add(label_card(['NEXT SESSION: 1930'], 900, 70, seed=234, color=CORAL_RGB, ink=(20, 18, 14)), at=(3600, 2060),
           rot=-2, t=t_12 - 0.1)
    need(sc, t_12, 'NEXT SESSION: 1930')
    sc.push = 0.03                      # Dec 12: the default push took the top card out of the safe box
    ends(sc, autocam(sc, [0, t_sig - 0.4, t_12 - 0.3]))
    credit(sc, person_credit('butler_old'), t0=1.0, dur=max(1.0, t_sig - 1.3))          # Dec 12: one at a time (ran off the edge)
    credit(sc, person_credit('dartiguenave') + ' · DECREE REDRAWN', t0=t_sig + 0.1, dur=sc.dur)
    return sc, [1.0, t_name + 1.0, t_sig + 1.3, t_press + 1.0, t_12 + 0.9, sc.dur - 0.1], \
        ['Butler', 'name tape', 'decree, signature ringed', 'Dartiguenave', 'NEXT SESSION 1930', 'end']


# ================================================================ #76 ch 11: Péralte (quiet)
@piece
def desk_peralte():
    sc, Wd = scene('desk_peralte', 11, 'Charlemagne Péralte was', 'revolt against it.')
    t0, t_roads, t_1918 = Wd.at('Charlemagne Péralte'), Wd.at('build roads'), Wd.at('in 1918')
    sc.push = 0.05
    sc.add(person('peralte', 860, seed=241), at=(1700, 1230), rot=-1.5, t=-0.6)
    tape(sc, 'CHARLEMAGNE PÉRALTE', (1700, 1980), t0 + 0.4, 58, sub='HAITIAN ARMY COMMANDER')
    sc.add(typed_slip(['ROADS BUILT BY', 'UNPAID, FORCED LABOR', '(THE "CORVÉE")'], 900, 50, seed=242), at=(3000, 1050),
           rot=1.5, t=t_roads)
    sc.add(label_card(['REVOLT, 1918'], 760, 80, seed=243), at=(3000, 1750), rot=-1.5, t=t_1918 + 0.1)
    need(sc, t_1918 + 0.3, 'REVOLT, 1918')
    ends(sc, autocam(sc, [0, t_roads - 0.5], minvw=3300, margin=1.42, extra=[(0, 1000, 600, 2400, 2150)]))   # Dec 12: the tape sat on the credit
    credit(sc, person_credit('peralte'), t0=1.0, dur=sc.dur)
    return sc, [1.0, t_roads + 1.2, t_1918 + 1.2, sc.dur - 0.1], ['Péralte', 'corvée slip', 'REVOLT 1918', 'end']


# ================================================================ #79 ch 12: the three presidents return
@piece
def desk_presidents_return():
    sc, Wd = scene('desk_presidents_return', 12, 'Theodore Roosevelt promised', "didn't get a vote.")
    t_tr, t_canal, t_taft, t_bul, t_wil, t_arm, t_ideal, t_vote = (
        Wd.at('Theodore Roosevelt promised'), Wd.at('get a canal'), Wd.at('William Howard Taft'), Wd.at('the bullets followed'),
        Wd.at('Woodrow Wilson promised'), Wd.at('bigger armies'), Wd.at('order, prosperity, democracy'),
        Wd.at("didn't get a vote"))
    xs = [1150, 2200, 3250]
    fronts = ['BIG STICK', 'DOLLARS', 'MORALS']
    backs = ['A CANAL', 'BULLETS FOLLOWED', 'BIGGER ARMIES']
    ideals = ['ORDER', 'PROSPERITY', 'DEMOCRACY']
    flips = [t_canal, t_bul, t_arm]
    for i, n in enumerate(('roosevelt', 'taft', 'wilson')):
        sc.add(person(n, 820, seed=250 + i), at=(xs[i], 1100), rot=(-2, 1.5, -1)[i], t=-0.6)
        fr = label_card([fronts[i]], 760, 70, seed=260 + i)
        bk = label_card([backs[i]], 760, 70, seed=270 + i, color=CORAL_RGB, ink=(20, 18, 14))
        bk.rgb, bk.alpha = bk.rgb[:fr.h, :fr.w], bk.alpha[:fr.h, :fr.w]
        bk.h, bk.w = fr.h, fr.w
        bk._bake_curl()
        sc.add(FlipCard(fr, bk, [flips[i] + 0.1]), at=(xs[i], 1780), rot=(1.5, -1, 2)[i], t=-0.6)
        wtext(sc, xs[i], 2010, ideals[i], 84, t_ideal + i * 0.45, family='Abril', anchor='ma')
    t_st = t_vote - 0.1
    sc.add(ink_card(stamp('NO VOTE', top='THE PEOPLE PROTECTED:', size=118, rot=-7, seed=7)), at=(2200, 2330), t=t_st)
    sc.shake.append((t_st, 6))
    need(sc, t_st, 'THE PEOPLE PROTECTED: NO VOTE')
    ends(sc, autocam(sc, [0, t_ideal - 0.3], extra=[(0, 700, 2000, 3700, 2100)]))
    credit(sc, 'PORTRAITS: T. ROOSEVELT c. 1904, W. H. TAFT 1909, W. WILSON 1912 (LOC)', t0=0.8, dur=3.0)
    return sc, [t_canal + 0.8, t_bul + 0.8, t_arm + 0.8, t_ideal + 1.6, t_st + 0.7, sc.dur - 0.1], \
        ['A CANAL', 'BULLETS FOLLOWED', 'BIGGER ARMIES', 'ideals', 'NO VOTE', 'end']


# ================================================================ #85 ch 12: the Fourteen Points and Péralte's letter
@piece
def desk_fourteen_points():
    sc, Wd = scene('desk_fourteen_points', 12, 'The words Péralte quoted', "Germany's colonies.")
    # draft 2: "The words Péralte quoted came from Wilson's Fourteen Points, his 1918 plan for peace. One point said that in
    # deciding who ruled a colony, the people living there had to count as much as the governments claiming it."
    t0, t_14, t_one, t_need, t_germ = (Wd.at('The words Péralte quoted'), Wd.at('Fourteen Points'), Wd.at('One point said'),
                                       Wd.at('the people living there'), Wd.at("Germany's colonies"))
    sc.add(sheet(ARC4('ch10_wilson_fourteen_points_shorthand_notes_p1_1918.jpg'), width=850, seed=281, tex='tex_card_stock.jpg'),
           at=(3350, 950), rot=4, t=t_14 - 0.2)
    card, sp = D.fourteen_points_card(1400)
    it = sc.add(card, at=(2050, 1300), rot=-1, t=t_14 + 0.1)
    lit(it, sp, 'V', t_one + 0.1)
    let, lp = D.peralte_letter_card(1100)
    il = sc.add(let, at=(850, 1350), rot=-3, t=-0.6)     # Dec 7: smaller and in, the notes sheet was cropped right
    lit(il, lp, 'wilson', -0.5)
    tape(sc, 'POINT V · JAN. 8, 1918', (2050, 300), t_one + 0.4, 50)
    pen(sc, "Germany's colonies", (3350, 2000), t_germ - 0.1, 66, write=0.6)
    need(sc, t_germ + 0.3, "Germany's colonies")
    ends(sc, autocam(sc, [0, t_14 - 0.3, t_one + 0.3, t_germ - 0.4]))
    credit(sc, "WILSON'S SHORTHAND NOTES FOR THE FOURTEEN POINTS, p. 1 (LOC) · ADDRESS AND PÉRALTE LETTER REDRAWN", t0=t_14 + 0.5,
           dur=sc.dur)
    return sc, [1.0, t_14 + 1.0, t_one + 1.4, t_need + 1.0, t_germ + 1.2, sc.dur - 0.1], \
        ["Péralte's letter, Wilson line lit", 'notes + address', 'Point V lit', 'Point V read', 'hand', 'end']


if __name__ == '__main__':
    main(PIECES)
