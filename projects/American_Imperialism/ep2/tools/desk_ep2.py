"""Ep 2 desk pieces (every DESK slate in rough_cut_v2.CUT), on desk_kit: real photographs as prints dropping onto Ep 1's
wooden tabletop, ink stamps pressed into the paper, the orange label tape, the teal hand. Each is keyed to the narration.

  python desk_ep2.py                    render every piece (mp4 + review stills each) to renders/desk/
  python desk_ep2.py weyler marti       render those
  python desk_ep2.py --stills weyler    quick stills only (build/desk_kit/)
"""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit import *   # noqa: F401,F403
from desk_kit import _wear

CROPS = dict(
    weyler=('ch03_weyler_portrait_1898book.jpg', (0.08, 0.08, 0.95, 0.86)),
    marti=('ch03_jose_marti_portrait_1898book.jpg', (0.03, 0.02, 0.97, 0.86)),
    garcia=('ch10_calixto_garcia_portrait_1898.jpg', (0.03, 0.03, 0.97, 0.97)),
    cubans=('ch07_cuban_army_soldiers_1898book.jpg', (0.09, 0.05, 0.89, 0.80)),
    cleveland=('ch05_grover_cleveland_1893.jpg', (0.15, 0.10, 0.88, 0.62)),
    mckinley=('ch05_mckinley_portrait_1898book.jpg', (0.08, 0.10, 0.92, 0.88)),
    pulitzer=('ch04_joseph_pulitzer_sargent_portrait_1905.jpg', (0.10, 0.08, 0.90, 0.78)),
    hearst=('ch04_william_randolph_hearst_c1898.jpg', (0.06, 0.05, 0.96, 0.90)),
    kettle=('ch07_roosevelt_rough_riders_kettle_hill_1898.jpg', (0.0, 0.08, 0.95, 0.90)),
    troopd=('ch07_tenth_cavalry_troop_d_1898.jpg', (0.06, 0.05, 0.97, 0.88)),
    crest=('ch07_tenth_cavalry_on_crest_san_juan_1898.jpg', (0.05, 0.05, 0.97, 0.88)),
    trpres=('ch07_roosevelt_president_portrait_1902_rice.jpg', (0.05, 0.03, 0.85, 0.95)),
)
INK_DARK = (52, 40, 32)
INK_BLUE = (40, 52, 92)


def P(key, width=1100, seed=1, **k):
    f, c = CROPS[key]
    return photo(ARC(f), width=width, crop=c, seed=seed, **k)


def credit(sc, text, t0=0.6):
    """the small mono source line, bottom left inside the safe frame, on a dark plate"""
    def ov(fr, t, cam):
        op = 0.9 * clamp((t - t0) / 0.5) * (1 - clamp((t - t0 - 4.0) / 0.6))
        if op > 0.01:
            w = font('Plex', 28).getlength(text) + 28
            fr[984:1030, 92:int(min(1828, 92 + w))] *= 1 - 0.6 * op
            screen_text(fr, 106, 990, [text], 28, 'Plex', '#d8cfbd', op=op, shadow=False)
    sc.overlays.append(ov)


PIECES = {}


def piece(fn):
    PIECES[fn.__name__] = fn
    return fn


# ---------------------------------------------------------------- made papers (typeset where no scan exists)
def cuba_map(width=1500, seed=4):
    """a small period-style map of Cuba drawn in ink on Flow's photo paper (Natural Earth 1:50m coast)"""
    rings = json.load(open(os.path.join(EP2, 'build', 'geo_carib.json')))
    rings = [r for r in rings if min(p[0] for p in r) > -85.5 and max(p[0] for p in r) < -73.5 and min(p[1] for p in r) > 19.5
             and max(p[1] for p in r) < 23.6]
    hgt = int(width * 0.52)
    base = texture('tex_photo_paper.jpg', width, hgt, seed=seed, crop=(40, 30, 1336, 738))
    im = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    lon0, lon1 = -85.2, -73.9
    kx = width * 0.9 / (lon1 - lon0)
    P_ = lambda lo, la: (width * 0.05 + (lo - lon0) * kx, hgt * 0.58 - (la - 21.5) * kx * 1.08)
    for r in rings:
        pts = [P_(*q) for q in r]
        d.polygon(pts, fill=(222, 208, 178))
        d.line(pts + [pts[0]], fill=INK_DARK, width=4, joint='curve')
    d.rectangle([18, 18, width - 18, hgt - 18], outline=INK_DARK, width=3)
    d.rectangle([28, 28, width - 28, hgt - 28], outline=INK_DARK, width=1)
    d.text((width * 0.5, hgt * 0.14), 'ISLAND OF CUBA', font=font('FellSC', int(width * 0.05)), fill=INK_DARK, anchor='mm')
    for nm, lo, la in (('Havana', -82.36, 23.13), ('Santiago', -75.82, 20.02)):
        x, y = P_(lo, la)
        d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=INK_DARK)
        d.text((x + 14, y + (8 if la > 22 else -50)), nm, font=font('Fell', int(width * 0.03)), fill=INK_DARK)
    a = np.asarray(im).astype(np.float32)
    al = np.ones((hgt, width), np.float32)
    _wear(a, al, np.random.default_rng(seed), creases=(2, 4), strength=0.8)
    return Card(a, al, curl=0.5, seed=seed)


def telegram_form(width=1700, seed=6):
    """Flow's blank 1890s telegraph form, cropped off its dark ground"""
    im = Image.open(os.path.join(FLOW, 'tex_telegraph_form.jpg')).convert('RGB').crop((40, 26, 1300, 742))
    hgt = int(width * im.size[1] / im.size[0])
    im = im.resize((width, hgt), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    al = np.ones((hgt, width), np.float32)
    _wear(a, al, np.random.default_rng(seed), creases=(2, 3), strength=0.6, stains=False)
    return Card(a, al, curl=0.45, seed=seed)


def envelope(width=1250, seed=8):
    hgt = int(width * 0.5)
    base = texture('tex_card_stock.jpg', width, hgt, seed=seed, crop=(30, 30, 1340, 740))
    im = Image.fromarray(np.clip(base * 0.96 + 6, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im)
    d.line([(0, 0), (width / 2, hgt * 0.55), (width, 0)], fill=(176, 160, 128), width=3)
    d.text((70, 60), 'LEGACIÓN DE ESPAÑA', font=font('FellSC', 40), fill=INK_DARK)
    d.text((70, 108), 'Washington', font=font('Fell', 34), fill=INK_DARK)
    a = np.asarray(im).astype(np.float32)
    al = np.ones((hgt, width), np.float32)
    al[:10, :] = 0           # slit open along the top
    _wear(a, al, np.random.default_rng(seed), creases=(1, 3), strength=0.6, stains=False)
    return Card(a, al, curl=0.3, seed=seed)


def rail_sign(width=1150, seed=12):
    """a painted railroad-car sign as it would have hung in a Southern coach (typeset: no period photograph found)"""
    hgt = int(width * 0.30)
    im = Image.new('RGB', (width, hgt), (238, 230, 210))
    d = ImageDraw.Draw(im)
    d.rectangle([10, 10, width - 10, hgt - 10], outline=(28, 26, 24), width=10)
    fs = int(hgt * 0.30)
    while font('Playfair', fs).getlength('FOR COLORED PASSENGERS') > width * 0.86:
        fs -= 2
    d.text((width / 2, hgt * 0.53), 'FOR COLORED PASSENGERS', font=font('Playfair', fs), fill=(28, 26, 24), anchor='mm')
    a = np.asarray(im).astype(np.float32)
    tex = texture('tex_card_stock.jpg', width, hgt, seed=seed, crop=(30, 30, 1340, 740))
    a = a * (tex / 235.0) ** 1.3
    rng = np.random.default_rng(seed)
    al = np.ones((hgt, width), np.float32)
    n = cv2.GaussianBlur(rng.random((hgt, width)).astype(np.float32), (0, 0), 3)
    flake = n > np.percentile(n, 97.5)
    a[flake] = a[flake] * 0.55 + np.array([90, 70, 50]) * 0.45
    _wear(a, al, rng, creases=(0, 1), strength=0.3, stains=True)
    return Card(a, al, curl=0.0, seed=seed, thick=9)


def build_car_lettered():
    """Flow's coach interior at 2x with FOR COLORED PASSENGERS painted on the blank enamel plaque over the far door
    (plaque measured on the 1376 px original at x 665-735, y 267.5-286; lettered at 8x and set into the plate with the
    lantern's falloff, slight paint wear and a warm enamel sheen)"""
    out = os.path.join(BUILD, 'car_lettered.jpg')
    im = Image.open(os.path.join(FLOW, 'flow_colored_car_interior.jpg')).convert('RGB').resize((2752, 1536), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    x0, y0, x1, y1, K = 1332, 536, 1468, 571, 8
    W_, H_ = (x1 - x0) * K, (y1 - y0) * K
    m = Image.new('L', (W_, H_), 0)
    d = ImageDraw.Draw(m)
    for fs in range(200, 40, -2):
        f = font('Playfair', fs)
        if max(f.getlength('FOR COLORED'), f.getlength('PASSENGERS')) < W_ * 0.74 and fs * 2.15 < H_ * 0.9:
            break
    d.text((W_ / 2, H_ * 0.31), 'FOR COLORED', font=f, fill=255, anchor='mm')
    d.text((W_ / 2, H_ * 0.73), 'PASSENGERS', font=f, fill=255, anchor='mm')
    al = np.asarray(m.resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32) / 255
    al = cv2.GaussianBlur(al, (0, 0), 0.45)
    reg = a[y0:y1, x0:x1]
    lum = reg.mean(-1, keepdims=True)
    ink = np.array([34, 33, 40], np.float32) * (0.8 + 0.4 * lum / max(1.0, lum.mean()))
    rng = np.random.default_rng(3)
    wear = np.clip(0.82 + 0.36 * cv2.GaussianBlur(rng.random(al.shape).astype(np.float32), (0, 0), 1.2), 0, 1)
    aa = (al * 0.9 * wear)[..., None]
    reg[:] = reg * (1 - aa) + ink * aa
    yy = np.linspace(0, 1, y1 - y0)[:, None, None]
    reg[:] += (12 * np.exp(-((yy - 0.18) / 0.12) ** 2)) * np.array([1.0, 0.95, 0.8])
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(out, quality=95)
    return out


def news(path, crop, width, seed, torn=True, **k):
    return sheet(ARC(path), width=width, crop=crop, seed=seed, tex='tex_newsprint.jpg', torn=torn, **k)


def hand(text, size=64, color=INK_TEAL, rot=-3, lines=None):
    return text_img(text, int(size * 1.9), 'Pen', color, rot=rot, lines=lines)


def typed(text, size=40, color=INK_DARK):
    return text_img(text, size, 'Elite', color)


def note(sc, text, at, t, size=66, write=0.9, rot=-3):
    it = sc.add(ink_card(hand(text, size, TEAL_HAND, rot=rot)), at=at, t=t)
    it.write = write
    it.halo = True
    return it


# ================================================================ ch 2: the Cuban army
@piece
def cubans():
    stem, a, b = slot(2, "Cubans aren't in")
    sc = Scene('desk_cubans', stem, a, b)
    Wd = sc.W()
    sc.cam([(0, 2200, 1290, 3300), (sc.dur, 2200, 1300, 3150)])
    p = sc.add(P('cubans', 1700, seed=21), at=(2120, 1180), rot=-2.0, t=-0.3)
    sc.add(tape_card('CUBAN SOLDIERS, 1898', 60, seed=3), at=(1550, 1760), rot=-2.5, t=Wd.at('in that name') - 0.1, fall=0.25)
    t3 = Wd.at('three years')
    p.decal(stamp('1895', top='AT WAR SINCE', size=130, rot=-8, seed=5), (520, 230), t=t3, press=0.1)
    sc.shake.append((t3, 6))
    note(sc, 'three years before the first U.S. soldier', (2700, 1880), Wd.at('before the first'), 66, 1.1)
    credit(sc, 'CUBAN VOLUNTEERS, 1898 (PHOTOGRAPHIC HISTORY OF THE SPANISH-AMERICAN WAR)')
    return sc, [1.0, t3 + 0.5, sc.dur - 0.1]


# ================================================================ ch 3: the first war, García
@piece
def garcia():
    stem, a, b = slot(3, 'Cubans first tried')
    sc = Scene('desk_garcia', stem, a, b)
    Wd = sc.W()
    t68, t10, tf, tg, tm = Wd.at('1868'), Wd.at('ten years'), Wd.at('failed'), Wd.at('Calixto'), Wd.at('the man at')
    sc.cam([(0, 1750, 1300, 2900), (tg - 0.6, 1800, 1300, 2950), (tg + 0.5, 2250, 1310, 3400), (sc.dur, 2260, 1310, 3300)])
    m = sc.add(cuba_map(1650, seed=4), at=(1650, 1250), rot=-2.5, t=-0.3)
    m.decal(stamp('1868', top='FIRST WAR FOR INDEPENDENCE', size=120, rot=-6, seed=7), (-380, 250), t=t68 + 0.1)
    sc.shake.append((t68 + 0.1, 5))
    sc.add(tape_card('TEN YEARS: 1868–1878', 60, seed=4), at=(1950, 1760), rot=-2, t=t10, fall=0.25)
    m.decal(stamp('FAILED', size=90, rot=7, seed=9, color=INK_DARK), (330, 240), t=tf + 0.05)
    sc.add(P('garcia', 980, seed=31, tone='silver'), at=(2900, 1230), rot=3.0, t=tg - 0.35)
    sc.add(tape_card('GEN. CALIXTO GARCÍA', 58, seed=6, sub='PHOTOGRAPHED 1898'), at=(2950, 1870), rot=-2, t=tg + 0.45, fall=0.25)
    note(sc, 'the man at the gate', (2400, 700), tm, 70, 0.8, rot=-4)
    sc.dur = max(sc.dur, tm + read_time('the man at the gate'))   # read along as it is said
    credit(sc, 'CALIXTO GARCÍA, GEORGE PRINCE, 1898 (LIBRARY OF CONGRESS) · MAP: NATURAL EARTH')
    return sc, [t10 + 0.6, tg + 0.8, sc.dur - 0.1]


# ================================================================ ch 3: Martí
@piece
def marti():
    stem, a, b = slot(3, 'The second war')
    sc = Scene('desk_marti', stem, a, b)
    Wd = sc.W()
    t95, tp, tm, tny, tk = Wd.at('1895'), Wd.at('a poet'), Wd.at('José Martí'), Wd.at('New York City'), Wd.at('killed')
    sc.cam([(0, 2450, 1150, 2700), (tm - 0.8, 2150, 1260, 3000), (tny - 0.3, 2350, 1280, 3300), (tk, 2250, 1300, 3200),
            (sc.dur, 2230, 1300, 3050)])
    sc.add(ink_card(stamp('1895', top='THE SECOND WAR FOR INDEPENDENCE', size=140, rot=-5, seed=11)), at=(2750, 1000), t=t95 + 0.05)
    sc.shake.append((t95 + 0.05, 5))
    p = sc.add(P('marti', 960, seed=41), at=(1850, 1220), rot=-3, t=tm - 0.45)
    sc.add(tape_card('JOSÉ MARTÍ', 62, seed=8), at=(1650, 1880), rot=-2.5, t=tm + 0.35, fall=0.25)
    note(sc, 'a poet', (1250, 720), tp, 80, 0.5, rot=-5)
    sc.add(ink_card(stamp('NEW YORK', top='1880 – 1895', bottom='15 YEARS RAISING MONEY', size=110, rot=4, seed=13,
                          color=INK_BLUE)), at=(2900, 1600), t=tny + 0.1)
    sc.shake.append((tny + 0.1, 4))
    p.decal(stamp('KILLED IN BATTLE', top='MAY 19, 1895', size=64, rot=-4, seed=15, color=INK_DARK), (60, 560), t=tk + 0.1, op=0.8)
    sc.dur = max(sc.dur, tk + 0.1 + read_time('KILLED IN BATTLE'))
    credit(sc, 'JOSÉ MARTÍ, HALFTONE (HALSTEAD, THE STORY OF CUBA, 1898)')
    return sc, [tp + 1.0, tny + 1.0, sc.dur - 0.1]


# ================================================================ ch 3: Weyler, BUTCHER
@piece
def weyler():
    stem, a, b = slot(3, 'American newspapers gave')
    sc = Scene('desk_weyler', stem, a, b, dur=b - a + 0.6)
    Wd = sc.W()
    t_butcher = Wd.at('the Butcher')
    sc.cam([(0, 2250, 1330, 3150), (sc.dur, 2240, 1330, 3000)])
    p = sc.add(P('weyler', 1020, seed=11), at=(2080, 1330), rot=-3.5, t=-0.3)
    sc.add(tape_card('GEN. VALERIANO WEYLER', 56, seed=2, sub='SPAIN’S COMMANDER IN CUBA, 1896'), at=(2800, 1880), rot=-3, t=0.9, fall=0.25)
    p.decal(stamp('BUTCHER', top='AMERICAN PAPERS, 1896', size=135, rot=-11, seed=4), (150, 330), t=t_butcher + 0.05, press=0.1)
    sc.shake.append((t_butcher + 0.05, 7))
    sc.dur = max(sc.dur, t_butcher + 0.2 + read_time('BUTCHER AMERICAN PAPERS, 1896'))
    credit(sc, 'GEN. VALERIANO WEYLER, ENGRAVING, 1898 (BECK, CUBA’S FIGHT FOR FREEDOM)')
    return sc, [1.0, t_butcher + 0.6, sc.dur - 0.1]


# ================================================================ ch 4: the two papers
@piece
def papers():
    stem, a, b = slot(4, 'One was the')
    sc = Scene('desk_papers', stem, a, b)
    Wd = sc.W()
    tw_, tp, tj, th = Wd.at('the World'), Wd.at('Joseph Pulitzer'), Wd.at('the Journal'), Wd.at('William Randolph')
    sc.cam([(0, 1750, 1330, 3000), (tj - 0.5, 1850, 1340, 3200), (tj + 0.4, 2260, 1360, 3750), (sc.dur, 2260, 1360, 3650)])
    sc.add(news('ch04_evening_world_front_page_1895-01-02.jpg', (0.02, 0.0, 0.98, 0.115), 1600, 51), at=(1500, 880), rot=-2, t=tw_ - 0.45)
    sc.add(P('pulitzer', 640, seed=52), at=(1380, 1470), rot=-4, t=tp - 0.4)
    sc.add(tape_card('JOSEPH PULITZER', 54, seed=9, sub='THE WORLD'), at=(1450, 1960), rot=-2, t=tp + 0.4, fall=0.25)
    sc.add(news('ch04_ny_journal_front_page_1897-10-11.jpg', (0.02, 0.0, 0.98, 0.085), 1600, 53), at=(3080, 930), rot=2, t=tj - 0.45)
    sc.add(P('hearst', 640, seed=54, tone='silver'), at=(3050, 1480), rot=3, t=th - 0.4)
    sc.add(tape_card('WILLIAM RANDOLPH HEARST', 54, seed=10, sub='THE JOURNAL'), at=(3020, 1990), rot=-1.5, t=th + 0.35, fall=0.25)
    sc.dur = max(sc.dur, th + 0.35 + read_time('WILLIAM RANDOLPH HEARST THE JOURNAL'))
    credit(sc, 'MASTHEADS: EVENING WORLD, 1895; JOURNAL, 1897 (LOC) · PULITZER AFTER SARGENT, 1905')
    return sc, [tp + 0.6, th + 0.2, sc.dur - 0.1]


# ================================================================ ch 4: the telegram (two clips, one scene)
@piece
def telegram():
    stem, a, b = slot(4, 'The most famous')
    _, b, b2 = slot(4, "There's no proof")
    sc = Scene('desk_telegram', stem, a, b2)
    Wd = sc.W()
    tr, twire, tq, tq_, tn, tbook = (Wd.at('Frederic Remington'), Wd.at('wired back'), Wd.at('supposedly answered'),
                                     Wd.at('You furnish'), Wd.at("There's no proof"), Wd.at("another reporter's book"))
    tnobody = Wd.at('nobody has found')
    split = b - a
    sc.cam([(0, 1850, 1200, 3000), (tr - 0.4, 1950, 1200, 3150), (tr + 0.6, 2300, 1250, 3600), (twire + 0.2, 2150, 1230, 3350),
            (tq_ - 0.4, 2300, 1300, 3600), (tbook - 0.5, 2300, 1300, 3600), (tbook + 0.6, 2350, 1350, 3700), (sc.dur, 2350, 1350, 3550)])
    f = sc.add(telegram_form(2000, seed=6), at=(1700, 1180), rot=-2, t=-0.2, enter='slide', fall=0.7, slide=(-1500, 120))
    # the wire, typed onto the form as Remington is quoted (Creelman's 1901 wording)
    lines = ['TO W. R. HEARST, NEW YORK:', 'EVERYTHING IS QUIET.', 'THERE IS NO TROUBLE HERE.', 'THERE WILL BE NO WAR.',
             'I WISH TO RETURN.    REMINGTON.']
    dur_l = (Wd.end('no war') - twire) / 4.3
    for i, ln in enumerate(lines):
        f.decal(typed(ln, 64), (-760 + font('Elite', 64).getlength(ln) / 2 + 24, -70 + i * 96), t=twire + i * dur_l, write=dur_l * 0.95,
                op=0.95)
    sc.add(news('ch04_remington_in_shafters_train_cuba_1898_harpers1899.jpg', (0.06, 0.03, 0.94, 0.42), 860, 61, torn=False),
           at=(3400, 800), rot=3, t=tr - 0.45)
    sc.add(tape_card('FREDERIC REMINGTON', 52, seed=11, sub='ARTIST, IN CUBA FOR THE JOURNAL'), at=(3250, 1330), rot=-2, t=tr + 0.4, fall=0.25)
    # Hearst's line: beside the form, not on it (it was never on any form anyone has found)
    i0 = Wd._find('You furnish the pictures')[0]
    qw = [(Wd.w[i0 + k]['w'].strip('"'), Wd.w[i0 + k]['s'] - a) for k in range(9)]
    qw[-1] = ('war.', qw[-1][1])
    quote_overlay(sc, 1130, 700, qw, size=54, width=700, mark={5, 6, 7, 8}, op_fn=lambda t: 1 - clamp((t - tbook + 0.9) / 0.5))

    def ov(fr, t, cam):
        screen_text(fr, 1132, 640, ['HEARST, SUPPOSEDLY:'], 30, 'Plex', '#e8dcc4', op=clamp((t - tq) / 0.3) * (1 - clamp((t - tbook + 0.9) / 0.5)))
    sc.overlays.insert(0, ov)
    f.decal(stamp('NO PROOF', top='NO COPY HAS EVER BEEN FOUND', size=120, rot=-7, seed=17), (120, 60), t=tn + 0.35, press=0.1)
    sc.shake.append((tn + 0.35, 7))
    sc.add(sheet(ARC('ch04_creelman_on_the_great_highway_title_page_1901.jpg'), width=820, crop=(0.0, 0.08, 1.0, 0.93), seed=63,
                 tex='tex_photo_paper.jpg', mult=0.95, damage=0.4), at=(3200, 1620), rot=-3, t=tbook - 0.45)
    sc.add(tape_card('JAMES CREELMAN, 1901', 52, seed=12, sub='THREE YEARS AFTER THE WAR'), at=(2500, 2050), rot=-2, t=tbook + 0.45, fall=0.25)
    note(sc, 'nobody has found the telegram', (1550, 1930), tnobody, 64, 1.0)
    credit(sc, 'FORM RECREATED · REMINGTON: HARPER’S, 1899 · CREELMAN, ON THE GREAT HIGHWAY, 1901')
    sc.dur = max(sc.dur, tnobody + 1.0 + read_time('nobody has found the telegram'))
    sc.splits = [('desk_telegram', 0.0, split, b), ('desk_noproof', split, sc.dur, b2)]
    return sc, [twire + 2.0, tq_ + 2.6, split + 3.0, sc.dur - 0.1]


# ================================================================ ch 5: Cleveland and McKinley, NEUTRAL
@piece
def neutral():
    stem, a, b = slot(5, '')
    sc = Scene('desk_neutral', stem, a, b)
    Wd = sc.W()
    ts, t3, tc, tm, tno = (Wd.at('Sending an army'), Wd.at('for three years'), Wd.at('Grover Cleveland'), Wd.at('William McKinley'),
                           Wd.at('said no'))
    sc.cam([(0, 2200, 1050, 2400), (ts, 2200, 1150, 2800), (tc - 0.6, 2200, 1320, 3700), (sc.dur, 2200, 1330, 3550)])
    pg = sc.add(news('ch04_ny_journal_front_page_1897-10-11.jpg', (0.0, 0.0, 1.0, 0.62), 1200, 71), at=(2200, 1220), rot=1.5, t=-0.3)
    pg.decal(stamp('NEUTRAL', top='U.S. POLICY, 1895–1898', size=130, rot=-6, seed=19), (0, 160), t=t3 + 0.25, press=0.1)
    sc.shake.append((t3 + 0.25, 7))
    sc.add(P('cleveland', 820, seed=72, tone='silver'), at=(1180, 1330), rot=-4, t=tc - 0.4)
    sc.add(tape_card('GROVER CLEVELAND', 54, seed=13, sub='PRESIDENT, 1893–1897'), at=(1200, 1980), rot=-2, t=tc + 0.45, fall=0.25)
    sc.add(P('mckinley', 820, seed=73), at=(3230, 1330), rot=3.5, t=tm - 0.4)
    sc.add(tape_card('WILLIAM McKINLEY', 54, seed=14, sub='PRESIDENT FROM 1897'), at=(3230, 2000), rot=-2, t=tm + 0.4, fall=0.25)
    note(sc, 'said no', (2200, 1990), tno, 84, 0.5, rot=-4)
    sc.dur = max(sc.dur, tno + 0.5 + read_time('said no'))
    credit(sc, 'JOURNAL, OCT. 11, 1897 (LOC) · CLEVELAND, E. A. WRIGHT, 1893 (LOC) · McKINLEY, 1898')
    return sc, [ts + 0.5, t3 + 1.2, sc.dur - 0.1]


# ================================================================ ch 5: the de Lôme letter
@piece
def delome():
    stem, a, b = slot(5, 'In February, somebody')
    sc = Scene('desk_delome', stem, a, b)
    Wd = sc.W()
    tst, tpr, tsp, twk, tbd, tcu, tj = (Wd.at('stole a letter'), Wd.at('private letter'), Wd.at("Spain's top"), Wd.at('weak'),
                                        Wd.at('a bidder'), Wd.at('Cubans working'), Wd.at("Hearst's Journal"))
    sc.cam([(0, 2100, 1250, 2700), (tpr + 0.6, 2050, 1280, 3000), (twk - 0.4, 1900, 1290, 3100), (tj - 0.3, 2250, 1300, 3500),
            (sc.dur, 2300, 1300, 3400)])
    sc.add(envelope(1200, seed=8), at=(1500, 1750), rot=-8, t=tst - 0.45)
    sc.add(sheet(ARC('ch05_de_lome_letter_first_page_1897.jpg'), width=1050, seed=81, tex='tex_photo_paper.jpg', mult=0.9,
                 damage=0.5), at=(1650, 1320), rot=-2.5, t=tpr - 0.45)
    sc.add(tape_card('ENRIQUE DUPUY DE LÔME', 52, seed=15, sub='SPAIN’S MINISTER IN WASHINGTON'), at=(1650, 2000), rot=-2, t=tsp + 0.2,
           fall=0.25)
    # the two phrases lift off the page in coral (English: the 1898 State Department translation)
    quote_overlay(sc, 1010, 260, [('weak', twk)], size=78, width=700, family='Abril', color=CORAL)
    i0 = Wd._find('a bidder for the admiration of the crowd')[0]
    qw = [(Wd.w[i0 + k]['w'].strip('".'), Wd.w[i0 + k]['s'] - a) for k in range(8)]
    quote_overlay(sc, 1010, 380, qw, size=60, width=800, family='Abril', color=CORAL)

    def ov(fr, t, cam):
        screen_text(fr, 1012, 205, ['DE LÔME ON McKINLEY (TRANSLATED):'], 28, 'Plex', '#e8dcc4', op=clamp((t - twk + 0.4) / 0.3))
    sc.overlays.insert(0, ov)
    sc.add(news('ch05_evening_journal_front_page_de_lome_1898-02-09.jpg', (0.0, 0.0, 1.0, 0.55), 1100, 82), at=(3250, 1680), rot=3,
           t=tj - 0.4)
    sc.add(tape_card('NEW YORK JOURNAL, FEB. 9, 1898', 50, seed=16), at=(2750, 2120), rot=-2, t=tj + 0.5, fall=0.25)
    sc.dur = max(sc.dur, tj + 0.5 + read_time('NEW YORK JOURNAL, FEB. 9, 1898'))
    credit(sc, 'DE LÔME LETTER, 1897 (NATIONAL ARCHIVES) · EVENING JOURNAL, FEB. 9, 1898 (LOC)')
    return sc, [tpr + 1.0, tbd + 2.0, sc.dur - 0.1]


# ================================================================ ch 7: the Rough Riders
@piece
def roughriders():
    stem, a, b = slot(7, 'The most famous')
    sc = Scene('desk_roughriders', stem, a, b)
    Wd = sc.W()
    trr, tv, twm, ttr = Wd.at('Rough Riders'), Wd.at('volunteer cavalry'), Wd.at('which means'), Wd.at('Theodore Roosevelt')
    sc.cam([(0, 2200, 1250, 3200), (ttr - 0.5, 2200, 1250, 3100), (ttr + 0.6, 2080, 1150, 2400), (sc.dur, 2080, 1150, 2300)])
    p = sc.add(P('kettle', 2000, seed=91), at=(2200, 1180), rot=-1.5, t=-0.3)
    sc.add(tape_card('THE ROUGH RIDERS, JULY 1898', 58, seed=17), at=(1600, 1880), rot=-2, t=trr + 0.3, fall=0.25)
    sc.add(tape_card('1ST U.S. VOLUNTEER CAVALRY', 50, seed=18), at=(2850, 1960), rot=1.5, t=tv + 0.1, fall=0.25)
    note(sc, 'cavalry = soldiers on horseback', (2150, 2130), twm + 0.1, 64, 1.0)
    # Roosevelt, ringed in coral on the print (he stands left of the flag, in spectacles)
    card = p.card
    cx, cy = (0.467 - 0.5) * card.w + 8, (0.43 - 0.5) * card.h
    p.decal(hand_ring(150, 210, INK_CORAL, lw=10), (cx, cy), t=ttr, write=0.55, sweep='angle', op=0.95)
    p.decal(text_img('ROOSEVELT', 40, 'Inter8', INK_CORAL, spacing=2), (cx, cy - 150), t=ttr + 0.4, press=0.2)
    sc.dur = max(sc.dur, ttr + 0.6 + 2.5)
    credit(sc, 'ROOSEVELT AND THE ROUGH RIDERS, JULY 1898 (ROOSEVELT, THE ROUGH RIDERS, 1899)')
    return sc, [twm + 1.0, ttr + 0.9, sc.dur - 0.1]


# ================================================================ ch 7: Buffalo Soldiers, PRESIDENT 1901, the train car (one scene)
@piece
def buffalo():
    stem, a, b1 = slot(7, 'two regiments of')
    _, _, b2 = slot(7, 'That charge made')
    _, _, b3 = slot(7, 'The Buffalo Soldiers')
    sc = Scene('desk_buffalo', stem, a, b3)
    Wd = sc.W()
    tb, tw_, tc, th, tbs, tr = (Wd.at('Buffalo Soldiers'), Wd.at('Roosevelt wrote'), Wd.at('That charge'), Wd.at('national hero'),
                                Wd.at('The Buffalo Soldiers went'), Wd.at('ride in the same'))
    s1, s2 = b1 - a, b2 - a
    sc.cam([(0, 1900, 1250, 3000), (tw_ - 0.3, 2000, 1260, 3300), (tc - 0.3, 2100, 1270, 3500), (tc + 0.7, 3050, 1200, 2700),
            (tbs - 0.3, 3000, 1210, 2750)])
    sc.add(P('troopd', 1700, seed=101), at=(1800, 1150), rot=-2, t=-0.3)
    sc.add(tape_card('BUFFALO SOLDIERS', 72, seed=19, sub='TROOP D, 10TH U.S. CAVALRY'), at=(1250, 1790), rot=-2.5, t=tb + 0.1, fall=0.25)
    sc.add(P('crest', 1050, seed=102), at=(2650, 1650), rot=4, t=tw_ - 0.4)
    # (no note on 'the Ninth was right in front of him': it could not get its reading time before the cut)
    sc.add(P('trpres', 900, seed=103, tone='silver'), at=(3300, 1150), rot=3, t=tc - 0.35)
    sc.add(tape_card('PRESIDENT, 1901', 66, seed=20), at=(3300, 1800), rot=-2, t=th, fall=0.25)
    # the train car (Ellis, Nov 28): Flow's 1890s segregated coach, the sign over the far door lettered here in enamel paint
    # (build_car_lettered), laid on the desk as an illustration print; the camera pushes in to the sign
    PW, CX, CY, ROT = 2500, 2350, 1250, -1.5
    car = photo(build_car_lettered(), width=PW, seed=104, tone='color', damage=0.5, curl=0.35)
    sc.add(car, at=(CX, CY), rot=ROT, t=tbs + 0.3)
    bd = int(PW * 0.055)
    iw = PW - 2 * bd
    ih = int(iw * 1536 / 2752)
    lx, ly = bd + 700 / 1376 * iw - car.w / 2, bd + 277 / 768 * ih - car.h / 2
    c_, s_ = math.cos(math.radians(ROT)), math.sin(math.radians(ROT))
    px, py = CX + lx * c_ - ly * s_, CY + lx * s_ + ly * c_
    sc.dur = max(sc.dur, tr + 0.6 + read_time('FOR COLORED PASSENGERS'))
    sc.cam(sc.keys + [(tbs + 0.25, 2650, 1260, 3300), (tbs + 1.3, CX, CY, 2900), (tr + 0.5, px, py - 40, 1050), (sc.dur, px, py - 45, 850)])
    credit(sc, '10TH CAVALRY (CASHIN, UNDER FIRE, 1899) · ROOSEVELT, M. P. RICE, c1902 (LOC)')
    credit(sc, 'ILLUSTRATION (RECREATED)', t0=tbs + 0.9)
    sc.splits = [('desk_buffalo', 0.0, s1, b1), ('desk_president', s1, s2, b2), ('desk_traincar', s2, sc.dur, b3)]
    if '--traincar' in sys.argv:            # re-render only the last clip (the scene before it is unchanged)
        sc.splits = sc.splits[2:]
        return sc, [s2 + 1.5, tr + 0.6, sc.dur - 0.1]
    return sc, [tb + 1.2, s1 + 3.0, sc.dur - 0.5]


# ================================================================ ch 10: García's letter as the Journal printed it
@piece
def garcia_letter():
    stem, a, b = slot(10, '')
    sc = Scene('desk_garcia_letter', stem, a, b, dark=0.38)
    Wd = sc.W()
    tg, tsh = Wd.at('Calixto García wrote'), Wd.at('General Shafter')
    PW = 1800
    path = ARC('ch10_ny_journal_garcia_letter_front_page_1898-07-22.jpg')
    pg = sc.add(sheet(path, width=PW, seed=111, tex='tex_newsprint.jpg', mult=0.95, damage=0.4, curl=0.25), at=(2200, 1300), rot=-1.0, t=-1.0)
    ph = pg.card.h
    X = lambda fx: 2200 + (fx - 0.5) * PW
    Y = lambda fy: 1300 + (fy - 0.5) * ph
    # stop 1: the masthead and the date; rack focus; stop 2: the letter (col 5 from 72% down, col 6 from 48%)
    t_move = tg + 0.3
    sc.cam([(0, X(0.5), Y(0.06), 1500), (t_move - 0.2, X(0.5), Y(0.07), 1420), (t_move + 2.4, X(0.66), Y(0.62), 1350),
            (sc.dur, X(0.665), Y(0.63), 1250)])
    sc.push = 0.02

    def rack(t):
        u = (t - t_move) / 2.4
        return 9 * math.sin(math.pi * clamp(u)) if 0 < u < 1 else 0.0
    pg.blur = rack
    sc.add(tape_card('NEW YORK JOURNAL, JULY 22, 1898', 21, seed=22, fill=BONE), at=(X(0.3), Y(0.12)), rot=-2, t=0.8, fall=0.25)
    sc.add(tape_card('GARCÍA TO GEN. SHAFTER, JULY 17, 1898', 21, seed=23, fill=BONE), at=(X(0.6), Y(0.78)), rot=-1.5, t=tsh + 1.8, fall=0.25)
    credit(sc, 'NEW YORK JOURNAL AND ADVERTISER, JULY 22, 1898 (LIBRARY OF CONGRESS)')
    return sc, [2.0, t_move + 1.2, sc.dur - 0.1]


# ================================================================ ch 6: Proctor goes to see for himself (Remington, notes v1)
@piece
def remington():
    """Remington's Cuba (Hearst sent him in Jan 1897): the book poster drops, then his Journal drawing of the Olivette
    search (the famous exaggerated one: a matron did the search) lands on "the newspapers had exaggerated"."""
    stem, a, b = slot(6, 'The person who')
    sc = Scene('desk_remington', stem, a, b, dur=b - a + 0.3)
    Wd = sc.W()
    t_pr, t_ex = Wd.at('Redfield Proctor'), Wd.at('the newspapers had')
    sc.cam([(0, 2150, 1330, 3300), (t_ex - 0.6, 2250, 1340, 3150), (t_ex + 0.3, 2560, 1270, 2800), (sc.dur, 2600, 1260, 2650)])
    sc.add(sheet(ARC('ch06_remington_cuba_in_war_time_poster_1897.jpg'), width=1500, crop=(0.02, 0.02, 0.98, 0.98), seed=91,
                 tex='tex_card_stock.jpg', mult=0.95, damage=0.5), at=(1900, 1250), rot=-2.5, t=-0.3)
    sc.add(tape_card('FREDERIC REMINGTON', 54, seed=14, sub='SENT TO CUBA BY HEARST, 1897'), at=(1500, 1900), rot=-2, t=0.8, fall=0.25)
    sc.add(news('ch06_remington_spaniards_search_women_journal_1897.jpg', (0.0, 0.0, 1.0, 0.47), 1150, 92, torn=True),
               at=(2650, 1250), rot=3, t=t_ex - 0.45)
    credit(sc, 'FREDERIC REMINGTON: POSTER, 1897 (LOC) · "SPANIARDS SEARCH WOMEN," NEW YORK JOURNAL, FEB. 12, 1897')
    return sc, [t_pr, t_ex + 0.2, sc.dur - 0.1]


@piece
def proctor_saw():
    """'children whose arms were skin and bone': the World's starving-children page drops, then the 'What Senator
    Proctor saw in Cuba' page (both 1898 newspaper drawings, from Ellis, Nov 29). Holds ~2 s after the line."""
    import draft_cut as D
    a, b = D.find(6, 'and children whose'), 77.06
    sc = Scene('desk_proctor_saw', 'ch06_the_maine', a, b, dur=b - a + 2.2)
    Wd = sc.W()
    t_ch, t_sw = Wd.at('and children whose'), Wd.at('swollen from hunger')
    sc.cam([(0, 2250, 1330, 3400), (t_sw - 0.3, 2300, 1330, 3200), (sc.dur, 2350, 1320, 3000)])
    sc.add(news('ch06_world_scenes_of_torture_in_cuba_1898.jpg', (0.0, 0.0, 1.0, 1.0), 1250, 95, torn=True),
           at=(1800, 1330), rot=-3, t=t_ch - 0.35)
    sc.add(news('ch06_what_senator_proctor_saw_in_cuba_1898.jpg', (0.0, 0.0, 1.0, 1.0), 900, 96, torn=True),
           at=(2900, 1300), rot=2.5, t=t_sw - 0.45)
    credit(sc, '"SCENES OF TORTURE IN CUBA," THE WORLD, 1898 · "WHAT SENATOR PROCTOR SAW IN CUBA," 1898')
    return sc, [t_ch + 0.8, t_sw + 0.6, sc.dur - 0.1]


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    names = args or list(PIECES)
    log = []
    for n in names:
        sc, st = PIECES[n]()
        if '--stills' in sys.argv:
            print(sc.render(stills=st, still_only=True))
        else:
            sc.render(stills=st, log=log, splits=getattr(sc, 'splits', None))
    if log:
        open(os.path.join(BUILD, 'render_log.txt'), 'a').write('\n'.join(log) + '\n')
