"""Ep 3 desk pieces and the guerrilla diagram for chapters 2-8 (owner B1), on desk_kit (Ep 3 port), desk_ep3's helpers and
desk_b2's paper things (DoorCard, flag_card, typed_slip: imported, not edited, so the Open Door card is the same object in
#21 and B2's #77). Same grammar as the approved #7 sample: real prints on Ep 1's tabletop, orange tape, coral ink stamps,
the teal hand, eased camera, a slow push, a credit line. Every time comes from the narration words (Words3).

  python -X utf8 desk_b1.py                       render every piece
  python -X utf8 desk_b1.py hay kipling           render those
  python -X utf8 desk_b1.py --stills hay          quick stills only (ep3/build/desk_kit/)

Renders: C:/15minhistory_renders/ep3/renders/2d/<piece>/<piece>.mp4 (narration under it), review stills, <piece>_contact.jpg.
The silent intermediate in ep3/build/desk_kit/ is deleted once ffprobe has checked the clip.

Pieces: #5 desk_come_back, #7 desk_aguinaldo (final of the approved sample), #11 desk_hongkong, #15 desk_play,
#16 cap_ceasefire, #21 desk_hay, #24 desk_mckinley, #25 desk_kipling, #26 desk_league, #39 desk_insurrection,
#40 desk_otis, #42 ex_guerrilla, #46 desk_long_bow.

Reading rule as Ep 2: read_time from the moment a text is fully shown; for a line TYPED IN SYNC WITH THE VOICE (Otis's
cable, McKinley's view) it counts from the first typed word, since the viewer reads along as it is spoken.
"""
import os, sys, math, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_ep3 import *          # noqa: F401,F403  desk_kit + credit(), hand(), note(), INK_DARK
from desk_kit import _wear, _noise
from desk_b2 import (typed_slip, flag_card, DoorCard, tape_at, hold_for, _card_from, pictogram, ffprobe)  # noqa: F401
import desk_b2

sys.path.insert(0, EP1T)
PIECES = {}


def piece(fn):
    PIECES[fn.__name__] = fn
    return fn


def PH(f, crop, width=1100, seed=1, **k):
    return photo(ARC(f), width=width, crop=crop, seed=seed, **k)


def SH(f, crop, width=1200, seed=1, **k):
    return sheet(ARC(f), width=width, crop=crop, seed=seed, **k)


# #7's portrait and where it lies: #5 ends on exactly this frame (the match cut into ch 3)
AG_FILE, AG_CROP = 'ch04_aguinaldo_portrait_c1901.jpg', (0.035, 0.115, 0.965, 0.93)
AG_X, AG_Y, AG_W, AG_ROT, AG_SEED = 1700, 1270, 1180, -2.5, 34
AG_CAM0 = (AG_X + 40, AG_Y + 40, 2900)


def ag_print():
    return PH(AG_FILE, AG_CROP, AG_W, seed=AG_SEED, tone='silver')


# ---------------------------------------------------------------- new paper things (code-drawn, no faces)
class FlipCard(Card):
    """a small card that turns over (front <-> back) at each time in `flips`: squashed across its width and swapped
    at the half-turn. front and back are Cards of the same size."""

    def __init__(self, front, back, flips, d=0.32):
        self.front, self.back, self.flips, self.d = front, back, sorted(flips), d
        self.h, self.w = front.h, front.w
        self.curl, self.seed, self.thick, self.kind = front.curl, front.seed, front.thick, front.kind
        self.decals = front.decals
        self._cache = (None, None)

    def decal(self, *a, **k):
        return self.front.decal(*a, **k)

    def image(self, t):
        n = sum(1 for f in self.flips if t >= f + self.d / 2)
        side = self.back if n % 2 else self.front
        k = 1.0
        for f in self.flips:
            if f <= t < f + self.d:
                k = abs(math.cos(math.pi * (t - f) / self.d))
        rgb, al = side.image(t)
        if k > 0.995:
            return rgb, al
        hh, ww = al.shape
        nw = max(2, int(ww * k))
        R, A = np.zeros_like(rgb), np.zeros_like(al)
        x0 = (ww - nw) // 2
        R[:, x0:x0 + nw] = cv2.resize(rgb, (nw, hh)) * (0.8 + 0.2 * k)
        A[:, x0:x0 + nw] = cv2.resize(al, (nw, hh))
        return R, A


def card_back(w, h, seed):
    rgb = texture('tex_card_stock.jpg', w, h, seed=seed) * 0.9
    return _card_from(rgb, seed, curl=0.25, damage=0.5)


def flag_card2(key, width=560, seed=1, name_size=46):
    """Spain (1785-1931 colours, no arms) and the Katipunan's KKK flag, on desk_b2's flag card stock"""
    fw, fh = width - 60, int((width - 60) * 0.62)
    names = dict(spain='SPAIN', kkk='THE REVOLUTION')
    h = fh + 60 + int(name_size * 1.9)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed)
    im = Image.new('RGB', (fw, fh), (240, 236, 226))
    d = ImageDraw.Draw(im)
    if key == 'spain':
        d.rectangle([0, 0, fw, fh], fill=(178, 34, 38))
        d.rectangle([0, fh / 4, fw, fh * 3 / 4], fill=(236, 186, 30))
    else:
        # the revolution's flag (Magdalo): red, a white sun of eight rays (the baybayin letter left off)
        d.rectangle([0, 0, fw, fh], fill=(186, 36, 40))
        cx, cy, r = fw / 2, fh / 2, fh * 0.17
        for k in range(8):
            an = k * math.pi / 4
            d.polygon([(cx + r * 1.15 * math.cos(an - 0.22), cy + r * 1.15 * math.sin(an - 0.22)),
                       (cx + r * 2.2 * math.cos(an), cy + r * 2.2 * math.sin(an)),
                       (cx + r * 1.15 * math.cos(an + 0.22), cy + r * 1.15 * math.sin(an + 0.22))], fill=(246, 240, 228))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(246, 240, 228))
    fl = np.asarray(im).astype(np.float32)
    rgb[30:30 + fh, 30:30 + fw] = fl * (0.8 + 0.2 * rgb[30:30 + fh, 30:30 + fw] / 235.0)
    f = font('Elite', name_size)
    m = Image.new('L', (width, h), 0)
    ImageDraw.Draw(m).text((width / 2, 30 + fh + 18 + name_size * 0.6), names[key], font=f, fill=255, anchor='mm')
    a = np.asarray(m).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - a * 0.9) + np.array([40, 34, 28], np.float32) * a * 0.9
    return _card_from(rgb, seed, curl=0.25, damage=0.5)


def ticket_card(width=900, seed=21):
    """a steamship ticket with only its destination on it (no line name, no fare: a prop)"""
    h = int(width * 0.42)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed) * np.array([1.0, 0.97, 0.9], np.float32)
    m = Image.new('L', (width, h), 0)
    d = ImageDraw.Draw(m)
    stub = int(width * 0.22)
    d.rectangle([16, 16, width - 16, h - 16], outline=255, width=4)
    d.rectangle([28, 28, width - 28, h - 28], outline=255, width=1)
    for y in range(24, h - 24, 18):
        d.ellipse([stub - 4, y - 4, stub + 4, y + 4], fill=255)
    d.text((stub / 2, h / 2), 'No.\n1897', font=font('Elite', 36), fill=255, anchor='mm', align='center')
    d.text(((stub + width) / 2, h * 0.30), 'PASSAGE TO', font=font('Elite', 40), fill=255, anchor='mm')
    d.text(((stub + width) / 2, h * 0.62), 'HONG KONG', font=font('Playfair', int(h * 0.30)), fill=255, anchor='mm')
    a = np.asarray(m).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - a * 0.88) + np.array([96, 40, 34], np.float32) * a * 0.88
    return _card_from(rgb, seed, curl=0.3, damage=0.5)


def booklet_cover(width=900, seed=31):
    h = int(width * 1.36)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed) * np.array([0.98, 0.93, 0.82], np.float32)
    m = Image.new('L', (width, h), 0)
    d = ImageDraw.Draw(m)
    d.rectangle([30, 30, width - 30, h - 30], outline=255, width=6)
    d.rectangle([48, 48, width - 48, h - 48], outline=255, width=2)
    d.text((width / 2, h * 0.24), 'THE BATTLE', font=font('Playfair', int(width * 0.13)), fill=255, anchor='mm')
    d.text((width / 2, h * 0.36), 'OF MANILA', font=font('Playfair', int(width * 0.13)), fill=255, anchor='mm')
    d.line([(width * 0.3, h * 0.46), (width * 0.7, h * 0.46)], fill=255, width=3)
    d.text((width / 2, h * 0.55), 'A SHORT PLAY', font=font('FellSC', int(width * 0.085)), fill=255, anchor='mm')
    d.text((width / 2, h * 0.63), 'in one act', font=font('Fell', int(width * 0.06)), fill=255, anchor='mm')
    d.text((width / 2, h * 0.84), 'MANILA · AUGUST 13, 1898', font=font('Elite', int(width * 0.045)), fill=255, anchor='mm')
    a = np.asarray(m).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - a * 0.9) + np.array([38, 30, 24], np.float32) * a * 0.9
    c = _card_from(rgb, seed, curl=0.2, damage=0.5)
    c.thick = 6
    return c


def cast_page(width=900, seed=33):
    """the play's inside page: the cast. Line positions (card px from centre) in CAST_Y"""
    h = int(width * 1.36)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed) * np.array([1.0, 0.97, 0.9], np.float32)
    m = Image.new('L', (width, h), 0)
    d = ImageDraw.Draw(m)
    d.text((width / 2, h * 0.13), 'THE CAST', font=font('FellSC', int(width * 0.1)), fill=255, anchor='mm')
    d.line([(width * 0.32, h * 0.2), (width * 0.68, h * 0.2)], fill=255, width=3)
    for i, s in enumerate(('SPAIN', 'THE UNITED STATES', 'THE FILIPINO ARMY')):
        d.text((width / 2, h * (0.33 + 0.15 * i)), s, font=font('Playfair', int(width * 0.075)), fill=255, anchor='mm')
    a = np.asarray(m).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - a * 0.9) + np.array([38, 30, 24], np.float32) * a * 0.9
    return _card_from(rgb, seed, curl=0.25, damage=0.5)


def rule_line(length, color=INK_TEAL, lw=10, seed=2):
    """a hand-ruled line (strike-through), RGBA"""
    im = Image.new('L', (length + 40, 60), 0)
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    pts = [(20 + length * u, 30 + 3 * math.sin(u * 7 + seed) + rng.normal(0, 0.6)) for u in np.linspace(0, 1, 40)]
    d.line(pts, fill=255, width=lw, joint='curve')
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(0.8)))
    rgba = np.zeros(a.shape + (4,), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = a
    return rgba


def index_card(title, width=1300, seed=41):
    """a typed index card (ruled, a red head rule), title in Special Elite: a recreated office card, credited so"""
    h = int(width * 0.6)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed) * np.array([1.0, 0.98, 0.93], np.float32)
    for y in range(int(h * 0.36), h - 30, 58):
        rgb[y:y + 2, 30:width - 30] = rgb[y:y + 2, 30:width - 30] * 0.7 + np.array([90, 130, 170]) * 0.3
    rgb[int(h * 0.27):int(h * 0.27) + 3, 30:width - 30] = rgb[int(h * 0.27):int(h * 0.27) + 3, 30:width - 30] * 0.4 + \
        np.array([200, 60, 60]) * 0.6
    m = Image.new('L', (width, h), 0)
    ImageDraw.Draw(m).text((width / 2, h * 0.16), title, font=font('Elite', int(width * 0.062)), fill=255, anchor='mm')
    a = np.asarray(m).astype(np.float32)[..., None] / 255
    a *= np.clip(0.75 + 0.5 * _noise(h, width, seed, 1.0), 0, 1)[..., None]
    rgb = rgb * (1 - a * 0.92) + np.array([40, 34, 30], np.float32) * a * 0.92
    return _card_from(rgb, seed, curl=0.2, damage=0.5)


def badge_card(i, size=520, seed=51):
    """Ep 1's pitch badge i (vec_test.ICONS: 2 MISSIONARIES, 3 "SCIENCE") as a thick card on the desk (SVG -> PNG
    through svg_png.mjs, the vector kit's Chromium)"""
    import vec_test as VT
    fill, shade, icon, _ = VT.ICONS[i]
    d = os.path.join(EP3, 'build', 'desk_b1')
    os.makedirs(d, exist_ok=True)
    svg, png = os.path.join(d, f'badge{i}_{size}.svg'), os.path.join(d, f'badge{i}_{size}.png')
    if not os.path.exists(png):
        k = size / 300
        open(svg, 'w', encoding='utf-8').write(
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">'
            f'<g transform="translate({size / 2},{size / 2}) scale({k})">{VT.badge(fill, shade, icon)}</g></svg>')
        subprocess.run(['node', os.path.join(HERE, 'svg_png.mjs'), svg, png], check=True)
    a = np.asarray(Image.open(png).convert('RGBA')).astype(np.float32)
    c = Card(a[..., :3], a[..., 3] / 255, curl=0.0, seed=seed, thick=7)
    c.kind = 'tape'
    return c


def chip(w=74, h=50, color=CORAL, seed=61):
    """a small painted card (one band of fighters)"""
    col = np.array(hexrgb(color), np.float32)
    rgb = np.ones((h, w, 3), np.float32) * col
    rgb[:5], rgb[-5:], rgb[:, :5], rgb[:, -5:] = col * 0.7, col * 0.7, col * 0.7, col * 0.7
    rgb += (_noise(h, w, seed, 1.0)[..., None] - 0.5) * 12
    c = Card(rgb, np.ones((h, w), np.float32), curl=0.0, seed=seed, thick=2.5)
    c.kind = 'tape'
    return c


def luzon_map(width=1150, seed=71, n_icons=12):
    """Luzon on card stock in ash tones (Natural Earth 1:50m from ep3/build), with small village roofs and tree clumps
    drawn in; returns (card, icons) where icons = [(x, y, kind)] in card px from the card's centre"""
    rings = json.load(open(os.path.join(EP3, 'build', 'geo_pacasia_98_-8_212_46.json')))
    box = (119.4, 12.1, 124.6, 18.9)
    sel = [r for r in rings if box[0] <= min(p[0] for p in r) and max(p[0] for p in r) <= box[2]
           and box[1] <= min(p[1] for p in r) and max(p[1] for p in r) <= box[3]]
    k = math.cos(math.radians(15))
    sx = (width - 160) / ((box[2] - box[0]) * k)
    top = 150
    h = int((box[3] - box[1]) * sx + top + 70)
    P_ = lambda lo, la: (80 + (lo - box[0]) * k * sx, top + (box[3] - la) * sx)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed)
    sea = rgb * 0.62 + np.array([112, 126, 132], np.float32) * 0.38
    S = 2
    land = Image.new('L', (width * S, h * S), 0)
    lines = Image.new('L', (width * S, h * S), 0)
    dl, dn = ImageDraw.Draw(land), ImageDraw.Draw(lines)
    luzon = max(sel, key=len)
    for r in sel:
        pts = [(P_(*q)[0] * S, P_(*q)[1] * S) for q in r]
        dl.polygon(pts, fill=255)
        dn.line(pts + [pts[0]], fill=255, width=3 * S)
    la = np.asarray(land.resize((width, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    ln = np.asarray(lines.resize((width, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    rgb = sea * (1 - la) + (rgb * 0.5 + np.array([226, 220, 204], np.float32) * 0.5) * la
    rgb = rgb * (1 - ln * 0.85) + np.array([70, 64, 58], np.float32) * ln * 0.85
    # icons inside Luzon (not on the coast), alternating village / forest, spread out
    poly = np.array([P_(*q) for q in luzon], np.float32)
    rng = np.random.default_rng(seed)
    icons = []
    tries = 0
    while len(icons) < n_icons and tries < 5000:
        tries += 1
        x, y = rng.uniform(80, width - 80), rng.uniform(top, h - 60)
        if cv2.pointPolygonTest(poly, (float(x), float(y)), True) < 34:
            continue
        if any((x - a) ** 2 + (y - b) ** 2 < 120 ** 2 for a, b, _ in icons):
            continue
        icons.append((x, y, 'village' if len(icons) % 2 == 0 else 'forest'))
    m = Image.new('L', (width * S, h * S), 0)
    d = ImageDraw.Draw(m)
    for x, y, kind in icons:
        X, Y = x * S, y * S
        if kind == 'village':
            for dx in (-22, 16):
                d.polygon([(X + (dx - 16) * S, Y), (X + dx * S, Y - 20 * S), (X + (dx + 16) * S, Y)], fill=255)
                d.rectangle([X + (dx - 11) * S, Y, X + (dx + 11) * S, Y + 12 * S], fill=255)
        else:
            for dx, dy in ((-18, 4), (0, -8), (18, 4)):
                d.ellipse([X + (dx - 13) * S, Y + (dy - 15) * S, X + (dx + 13) * S, Y + (dy + 11) * S], fill=255)
    ic = np.asarray(m.resize((width, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - ic * 0.8) + np.array([84, 92, 74], np.float32) * ic * 0.8
    tm = Image.new('L', (width, h), 0)
    ImageDraw.Draw(tm).text((width / 2, 78), 'LUZON', font=font('FellSC', 70), fill=255, anchor='mm')
    ta = np.asarray(tm).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - ta * 0.9) + np.array([50, 44, 40], np.float32) * ta * 0.9
    c = _card_from(rgb, seed, curl=0.3, damage=0.5)
    return c, [(x - width / 2, y - h / 2, kd) for x, y, kd in icons]


def figure_card(label, hoe, width=440, seed=81):
    """a flat silhouette in a salakot (no face, nothing raised), the label typed under it"""
    h = int(width * 1.45)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed)
    S = 3
    m = Image.new('L', (width * S, h * S), 0)
    d = ImageDraw.Draw(m)
    cx, base = width / 2 * S, h * 0.78 * S
    fh = h * 0.6 * S
    r = fh * 0.075
    hy = base - fh + r * 2.6
    d.ellipse([cx - r, hy - r, cx + r, hy + r], fill=255)
    d.polygon([(cx - r * 3.0, hy - r * 0.3), (cx, hy - r * 2.4), (cx + r * 3.0, hy - r * 0.3)], fill=255)   # salakot
    d.rounded_rectangle([cx - fh * 0.13, hy + r * 1.2, cx + fh * 0.13, base - fh * 0.36], radius=int(fh * 0.05), fill=255)
    d.rectangle([cx - fh * 0.11, base - fh * 0.38, cx - fh * 0.02, base], fill=255)
    d.rectangle([cx + fh * 0.02, base - fh * 0.38, cx + fh * 0.11, base], fill=255)
    if hoe:                     # a hoe resting upright beside him, blade on the ground
        hx = cx + fh * 0.26
        d.rectangle([hx - 6 * S / 3, base - fh * 0.72, hx + 6 * S / 3, base], fill=255)
        d.polygon([(hx - 6, base - 4), (hx + fh * 0.1, base - 4), (hx + fh * 0.1, base - fh * 0.06), (hx - 6, base - fh * 0.03)],
                  fill=255)
    a = np.asarray(m.resize((width, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - a * 0.92) + np.array([46, 40, 34], np.float32) * a * 0.92
    t = Image.new('L', (width, h), 0)
    ImageDraw.Draw(t).text((width / 2, h * 0.9), label, font=font('Abril', int(width * 0.13)), fill=255, anchor='mm')
    ta = np.asarray(t).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - ta * 0.92) + np.array(INK_CORAL, np.float32) * ta * 0.92
    return _card_from(rgb, seed, curl=0.2, damage=0.4)


def telegram_form(width=2000, seed=6):
    """Flow's blank 1890s telegraph form (Ep 2's texture), cropped off its dark ground"""
    im = Image.open(os.path.join(FLOW, 'tex_telegraph_form.jpg')).convert('RGB').crop((40, 26, 1300, 742))
    hgt = int(width * im.size[1] / im.size[0])
    a = np.asarray(im.resize((width, hgt), Image.LANCZOS)).astype(np.float32)
    al = np.ones((hgt, width), np.float32)
    _wear(a, al, np.random.default_rng(seed), creases=(2, 3), strength=0.6, stains=False)
    return Card(a, al, curl=0.45, seed=seed)


def typed(text, size=64, color=INK_DARK):
    return text_img(text, size, 'Elite', color)


import desk_kit as _dk


class Dart(_dk.Item):
    """an item that darts out (dx, dy) and back over [t0, t0 + d]"""
    darts = ()

    def pose(self, t):
        p = super().pose(t)
        if p is None:
            return None
        h, dx, dy, rot = p
        for t0, d, ex, ey in self.darts:
            u = (t - t0) / d
            if 0 <= u <= 1:
                k = math.sin(math.pi * u) ** 1.5
                dx += ex * k
                dy += ey * k
        return h, dx, dy, rot


def add_dart(sc, card, at, t, darts, **k):
    it = Dart(card, at, k.pop('rot', 0.0), t, **k)
    it.darts = darts
    sc.items.append(it)
    return it


# ================================================================ #5 ch 2: the bell photo slides off Aguinaldo
@piece
def desk_come_back():
    """#5 (ch 2 "We'll come back to Balangiga. First, the man the U.S. Navy brought home."): the 1901 photograph of
    Company C with a Balangiga bell lies on top; SAMAR, 1901 in teal on its border; on "First," it slides off and
    reveals Aguinaldo's portrait, ending on #7's first frame (the match cut into ch 3)."""
    stem, a, b = slot('ch02_the_question', "We'll come back", 'brought home')
    sc = Scene('desk_come_back', stem, a, b)
    sc.push = 0.0                     # the camera keys carry the push, so the last frame is exactly #7's first
    Wd = sc.W()
    t_bal, t_first, t_navy = Wd.at('Balangiga'), Wd.at('First'), Wd.at('Navy')
    sc.add(ag_print(), at=(AG_X, AG_Y), rot=AG_ROT, t=-0.6)
    bell = sc.add(PH('ch09_balangiga_bell_9th_infantry_c1901.jpg', (0.16, 0.36, 0.86, 1.0), 1560, seed=12, tone='sepia',
                     bottom=0.11),
                  at=(1880, 1230), rot=3.0, t=-0.25, exit=(t_first + 0.05, -3300, 260))
    bell.decal(hand('Samar, 1901', 60, INK_TEAL, rot=-2), (-440, bell.card.h / 2 - 105), t=t_bal - 0.1, write=0.8)
    sc.add(tape_card('A BALANGIGA BELL', 52, seed=13, sub='WITH COMPANY C, 9TH U.S. INFANTRY'), at=(2250, 1860), rot=2,
           t=0.15, fall=0.25, exit=(t_first + 0.12, -3300, 300))
    sc.dur = max(sc.dur, hold_for(t_bal + 0.7, 'Samar, 1901') - 0.6)
    sc.cam([(0, 1950, 1300, 3250), (t_first - 0.1, 1900, 1300, 3150), (t_first + 0.9, AG_CAM0[0], AG_CAM0[1], 2990),
            (sc.dur, *AG_CAM0)])
    credit(sc, 'COMPANY C, 9TH U.S. INFANTRY, WITH A BALANGIGA BELL, c. 1901 (HISTORY OF THE NINTH U.S. INFANTRY, 1909)',
           t0=0.3, dur=t_first - 0.6)
    st = [0.6, t_bal + 0.9, t_first + 0.35, t_navy + 0.3, sc.dur - 0.04]
    return sc, st, ['the bell photo', 'SAMAR, 1901', 'slides off', 'Aguinaldo under it', 'end = #7 first frame']


# ================================================================ #7 ch 3: Aguinaldo, MAYOR OF KAWIT, AGE 25
@piece
def desk_aguinaldo():
    """#7, the approved sample re-rendered as the final: same layout and timing as desk_ep3.aguinaldo, with the house
    stereo repointed to the file on disk (ch03_aguinaldo_home_stereo_c1900.jpg) and the house tape no longer claiming
    it is his family's house in Kawit (the manifest: which house is not stated)."""
    stem, a, b = slot('ch03_the_ally', 'Emilio Aguinaldo grew up', 'became its mayor')
    sc = Scene('desk_aguinaldo', stem, a, b)
    Wd = sc.W()
    t_name, t_kawit, t_bay, t_25 = Wd.at('Emilio Aguinaldo'), Wd.at('Kawit'), Wd.at('Manila Bay'), Wd.at('twenty-five')
    PX, PY = AG_X, AG_Y
    p = sc.add(ag_print(), at=(PX, PY), rot=AG_ROT, t=-0.6)
    sc.add(tape_card('EMILIO AGUINALDO', 58, seed=4, sub='PHOTOGRAPHED c. 1901'), at=(PX - 60, PY + 640), rot=-2.0,
           t=t_name + 0.35, fall=0.25)
    h = sc.add(PH('ch03_aguinaldo_home_stereo_c1900.jpg', (0.098, 0.115, 0.488, 0.855), 1000, seed=37, tone='sepia', damage=0.9),
               at=(2840, 1130), rot=3.2, t=t_kawit - 0.35)
    h.depth = 1.08
    sc.add(tape_card('KAWIT, ON MANILA BAY', 54, seed=6, sub='HIS HOME TOWN'), at=(2900, 1745), rot=1.8, t=t_bay - 0.05, fall=0.25)
    t_st = t_25 + 0.12
    p.decal(stamp('MAYOR', top='OF KAWIT', bottom='AT AGE 25', size=112, rot=-8, seed=9), (250, 330), t=t_st, press=0.1)
    sc.shake.append((t_st, 7))
    sc.cam([(0, PX + 40, PY + 40, 2900), (t_kawit - 0.5, PX + 100, PY + 40, 3000), (t_kawit + 0.9, 2280, 1330, 3400),
            (t_25 - 0.2, 2270, 1330, 3350), (t_25 + 0.6, 2230, 1345, 3200)])
    sc.dur = max(sc.dur, t_st + 0.1 + read_time('MAYOR OF KAWIT AT AGE 25'))
    sc.cam(sc.keys + [(sc.dur, 2220, 1350, 3120)])
    credit(sc, 'EMILIO AGUINALDO, c. 1901 (BAIN COLL., LOC) · “THE HOME OF AGUINALDO”, KEYSTONE STEREO (LOC)', dur=sc.dur)
    st = [0.5, t_name + 1.0, t_kawit + 0.9, t_bay + 0.9, t_st + 0.5, sc.dur - 0.1]
    return sc, st, ['the portrait (from #5)', 'name tape', 'Kawit: the house print', 'KAWIT, ON MANILA BAY', 'MAYOR stamp',
                    'end hold']


# ================================================================ #11 ch 3: stalemate, the money, Hong Kong
@piece
def desk_hongkong():
    """#11 (ch 3 "By the end of 1897, neither side could win ... which he spent on guns."): Spain's and the Katipunan's
    flag cards slide together and stop (STALEMATE, 1897 in the teal hand); Aguinaldo's c. 1898 photograph, PAID TO
    LEAVE; the ticket HONG KONG; BRITISH COLONY; 400,000 PESOS; SPENT ON GUNS stamped on the desk. (No banknote or
    Hong Kong Junta photograph is in hand, so neither is shown; no rifle picture.)"""
    stem, a, b = slot('ch03_the_ally', 'By the end of 1897', 'spent on guns')
    sc = Scene('desk_hongkong', stem, a, b)
    Wd = sc.W()
    t_nei, t_win, t_paid, t_sail, t_brit, t_400, t_spent = (Wd.at('neither side'), Wd.at('could win'), Wd.at('Spain paid'),
                                                           Wd.at('sailed to'), Wd.at('a British colony'),
                                                           Wd.at('four hundred thousand'), Wd.at('spent on guns'))
    sc.add(flag_card2('spain', 600, seed=91), at=(1180, 820), rot=-3, t=t_nei - 0.45, enter='slide', fall=0.8, slide=(-1500, 60))
    sc.add(flag_card2('kkk', 600, seed=92), at=(1880, 840), rot=2.5, t=t_nei - 0.45, enter='slide', fall=0.8, slide=(1700, -40))
    note(sc, 'stalemate, 1897', (1530, 1270), t_win - 0.05, 72, 0.8)
    sc.add(PH('ch03_aguinaldo_seated_1898.jpg', (0.1, 0.03, 0.9, 0.6), 720, seed=93, tone='silver'), at=(2900, 960), rot=2.5,
           t=t_paid - 0.35)
    tape_at(sc, 'PAID TO LEAVE', (2880, 1530), t_paid + 0.45, 56, seed=94, sub='SPAIN’S TERMS, DEC. 1897')
    sc.add(ticket_card(820, seed=95), at=(1350, 1640), rot=-4, t=t_sail - 0.35)
    tape_at(sc, 'A BRITISH COLONY', (1400, 1960), t_brit + 0.1, 50, seed=96, sub='ON THE COAST OF CHINA', rot=1)
    ps = sc.add(typed_slip(['400,000 PESOS', ''], width=820, size=84, seed=97, align='center'), at=(2350, 1760), rot=-3, t=t_400 - 0.2)
    t_st = t_spent + 0.15
    ps.decal(stamp('GUNS', top='SPENT ON', size=96, rot=-9, seed=98), (130, 75), t=t_st, press=0.1)
    sc.shake.append((t_st, 7))
    sc.dur = max(sc.dur, hold_for(t_st + 0.1, 'SPENT ON GUNS'))
    sc.cam([(0, 1560, 1100, 2700), (t_win + 0.6, 1600, 1130, 2800), (t_paid - 0.2, 2150, 1200, 3400),
            (t_sail + 0.2, 2150, 1330, 3450), (t_400 - 0.3, 2150, 1380, 3400), (sc.dur, 2150, 1390, 3300)])
    credit(sc, 'EMILIO AGUINALDO, c. 1898 (LOC) · FLAGS AND TICKET DRAWN FOR THIS VIDEO', t0=t_paid + 0.4, dur=sc.dur)
    st = [t_win + 0.3, t_win + 1.4, t_paid + 1.2, t_brit + 1.0, t_400 + 0.9, t_st + 0.4, sc.dur - 0.1]
    return sc, st, ['flags meet', 'stalemate, 1897', 'PAID TO LEAVE', 'ticket, BRITISH COLONY', '400,000 PESOS', 'SPENT ON GUNS',
                    'end hold']


# ================================================================ #15 ch 3: the fake battle as a play
@piece
def desk_play():
    """#15 (ch 3 "The Spanish and American commanders secretly agreed on a fake one."): a play booklet, THE BATTLE OF
    MANILA, A SHORT PLAY; its cast page drops beside it; THE FILIPINO ARMY is ruled out in teal, "no part"."""
    stem, a, b = slot('ch03_the_ally', 'The Spanish and American commanders', 'a fake one')
    sc = Scene('desk_play', stem, a, b)
    Wd = sc.W()
    t_cmd, t_sec, t_fake = Wd.at('commanders'), Wd.at('secretly agreed'), Wd.at('a fake one')
    sc.add(booklet_cover(900, seed=31), at=(1500, 1250), rot=-4, t=-0.35)
    pg = sc.add(cast_page(900, seed=33), at=(2600, 1270), rot=2.5, t=t_cmd - 0.4)
    hh = pg.card.h
    y3 = hh * (0.33 + 0.30) - hh / 2
    pg.decal(rule_line(640), (0, y3 + 4), t=t_sec + 0.05, write=0.45, blend='ink')
    pg.decal(hand('no part', 70, INK_TEAL, rot=-4), (60, y3 + 130), t=t_sec + 0.35, write=0.45)
    t_full = t_sec + 0.8                    # finishing pass: "no part" written 0.3 s sooner (was +0.5/0.6, full at +1.1)
    sc.dur = max(sc.dur, hold_for(t_full, 'THE FILIPINO ARMY no part'))
    sc.cam([(0, 1650, 1260, 2900), (t_cmd, 2050, 1270, 3200), (t_sec + 0.3, 2250, 1290, 2950), (sc.dur, 2250, 1300, 2850)])
    credit(sc, 'A PROP MADE FOR THIS VIDEO: THE STAGED BATTLE OF MANILA, AUG. 13, 1898', t0=0.4, dur=sc.dur)
    st = [0.6, t_cmd + 0.6, t_sec + 0.6, t_full + 0.3, sc.dur - 0.1]
    return sc, st, ['the booklet', 'the cast page', 'ruled out', 'no part', 'end hold']


# ================================================================ #16 ch 3: MEANWHILE, IN WASHINGTON (silent insert)
@piece
def cap_ceasefire():
    """#16 the CUT gag, a silent insert after "raised a white flag.": the telegraph form slides in, the tape MEANWHILE,
    IN WASHINGTON, and AUG. 12: CEASE-FIRE SIGNED typed on it. (The Chartran painting is not in hand: the form is the
    series' recreated one, credited so.)"""
    W0 = Words3('ch03_the_ally')
    a = W0.end('a white flag')
    sc = Scene('cap_ceasefire', 'ch03_the_ally', a, a)
    f = sc.add(telegram_form(1900, seed=106), at=(2200, 1320), rot=-2, t=-0.3, enter='slide', fall=0.6, slide=(-1500, 100))
    tape_at(sc, 'MEANWHILE, IN WASHINGTON', (2050, 760), 0.1, 70, seed=107, rot=-2)
    l1, l2 = 'AUG. 12, 1898:', 'CEASE-FIRE SIGNED.'
    f.decal(typed(l1, 104), (-660 + font('Elite', 104).getlength(l1) / 2, 0), t=0.35, write=0.3, op=0.95)
    f.decal(typed(l2, 104), (-660 + font('Elite', 104).getlength(l2) / 2, 150), t=0.62, write=0.4, op=0.95)
    sc.dur = hold_for(1.05, 'MEANWHILE, IN WASHINGTON, AUG 12: CEASE-FIRE SIGNED')
    sc.cam([(0, 2150, 1150, 2900), (sc.dur, 2150, 1170, 2750)])
    credit(sc, 'TELEGRAPH FORM RECREATED · THE PEACE PROTOCOL WAS SIGNED IN WASHINGTON, AUG. 12, 1898', t0=0.4, dur=sc.dur)
    st = [0.5, 1.2, sc.dur - 0.1]
    return sc, st, ['form + tape', 'typed', 'end hold']


# ================================================================ #21 ch 4: Hay, the Open Door, AGREED
@piece
def desk_hay():
    """#21 (ch 4 "In 1899, America's top diplomat ... Hay announced that they had."): the five powers' flag cards on the
    desk; 1899; Hay's portrait and strip; Puck's "The Open Door" (May 1899) as the period print (the note itself is not
    in hand); "equal terms" in the teal hand; the paper door card (desk_b2.DoorCard, the one #77 shuts) with the term
    strip OPEN DOOR; the five flags turn face down one by one; AGREED is stamped anyway; a beat on Hay's face."""
    stem, a, b = slot('ch04_stepping_stones', 'In 1899', 'that they had')
    sc = Scene('desk_hay', stem, a, b)
    Wd = sc.W()
    t_1899, t_dip, t_sos, t_ask, t_eq, t_od, t_none, t_hay2, t_had = (
        Wd.at('In 1899'), Wd.at("America's top"), Wd.at('Secretary of State'), Wd.at('asked those powers'),
        Wd.at('equal terms'), Wd.at('Open Door policy'), Wd.at('None of them'), Wd.at('Hay announced'), Wd.at('they had'))
    keys = ['britain', 'france', 'germany', 'russia', 'japan']
    flip_t = [t_none + 0.05 + i * 0.2 for i in range(5)]
    for i, k in enumerate(keys):
        fr = flag_card(k, 340, seed=120 + i, name_size=38)
        bk = card_back(fr.w, fr.h, 130 + i)
        sc.add(FlipCard(fr, bk, [flip_t[i]]), at=(1950 + i * 390, 560 + (i % 2) * 40), rot=(-3, 2, -1, 3, -2)[i], t=-0.6)
    sc.add(ink_card(stamp('1899', size=130, rot=-6, seed=125, box=False, color=(226, 214, 190))), at=(1200, 620), t=t_1899 + 0.15)
    sc.add(PH('ch03_john_hay_c1902.jpg', (0.02, 0.0, 0.98, 0.95), 760, seed=126, tone='silver'), at=(1100, 1220), rot=-2.5,
           t=t_dip - 0.4)
    tape_at(sc, 'JOHN HAY', (1100, 1790), t_sos - 0.05, 60, seed=127, sub='SECRETARY OF STATE')
    pk = sc.add(PH('ch04_puck_the_open_door_1899.jpg', (0.115, 0.07, 0.915, 0.935), 1150, seed=128, tone='color', border=0.03),
                at=(2330, 1330), rot=1.5, t=t_ask - 0.3)
    note(sc, 'equal terms', (1850, 1940), t_eq - 0.05, 66, 0.7)
    door = DoorCard(470, seed=182)
    sc.add(door, at=(3420, 1300), rot=2, t=t_od - 0.5)
    tape_at(sc, 'OPEN DOOR', (3000, 1920), t_od + 0.1, 50, seed=129, sub='= EVERY COUNTRY TRADES IN CHINA ON EQUAL TERMS', rot=-1)
    t_ag = t_hay2 + 0.05            # finishing pass: stamp on "Hay announced" (the stamp's own top line), 1 s earlier
    sc.add(ink_card(stamp('AGREED', top='HAY ANNOUNCED', size=170, rot=-6, seed=131)), at=(2730, 600), t=t_ag)
    sc.shake.append((t_ag, 8))
    t_end = hold_for(t_ag + 0.1, 'AGREED')
    sc.dur = max(sc.dur, t_end)
    sc.cam([(0, 2250, 760, 2600), (t_dip - 0.3, 2100, 950, 3000), (t_dip + 0.4, 1500, 1200, 2800), (t_ask - 0.4, 1600, 1220, 3000),
            (t_ask + 0.6, 2250, 1280, 3700), (t_ag + 0.7, 2250, 1280, 3600), (t_end - 1.1, 2200, 1280, 3550),
            (sc.dur, 1250, 1330, 2500)])
    credit(sc, 'JOHN HAY, 1902 (J. E. PURDY, LOC) · J. S. PUGHE, “THE OPEN DOOR”, PUCK, MAY 1899 (LOC)', t0=t_ask + 0.3,
           dur=sc.dur - t_ask - 1.6)
    st = [t_1899 + 0.8, t_sos + 0.9, t_eq + 0.8, t_od + 1.0, t_none + 1.2, t_ag + 0.5, sc.dur - 0.1]
    return sc, st, ['the powers, 1899', 'JOHN HAY', 'equal terms', 'OPEN DOOR', 'flags face down', 'AGREED', 'Hay, the beat']


# ================================================================ #24 ch 5: McKinley
@piece
def desk_mckinley():
    """#24 (ch 5 "President William McKinley decided the Filipinos weren't fit to govern themselves,"): McKinley's
    portrait falls in, his strip; his view typed under it in grey (not teal: it isn't the show's explanation)."""
    stem, a, b = slot('ch05_keep_them', 'President William McKinley', 'govern themselves')
    sc = Scene('desk_mckinley', stem, a, b)
    Wd = sc.W()
    t_mk, t_dec, t_fit = Wd.at('William McKinley'), Wd.at('decided'), Wd.at("weren't fit")
    sc.add(PH('ch05_mckinley_johnston_1897.jpg', (0.0, 0.18, 1.0, 0.95), 900, seed=141, tone='silver'), at=(1500, 1180), rot=-2,
           t=-0.4)
    tape_at(sc, 'PRESIDENT WILLIAM McKINLEY', (1450, 1830), t_mk + 0.1, 58, seed=142)
    slip = sc.add(typed_slip(['', ''], width=1300, size=78, seed=143), at=(2700, 1330), rot=1.5, t=t_dec - 0.35)
    grey = (96, 92, 86)
    for i, (s, t0) in enumerate((("“weren't fit to", t_fit), ('govern themselves”', Wd.at('govern themselves')))):
        slip.decal(text_img(s, 78, 'Elite', grey), (-650 + 64 + font('Elite', 78).getlength(s) / 2 + 12, -60 + i * 108), t=t0,
                   write=0.45, op=0.95)
    sc.add(ink_card(text_img('HIS VIEW:', 52, 'Plex', (232, 220, 196))), at=(2240, 1040), t=t_dec)
    sc.dur = max(sc.dur, hold_for(t_fit, "weren't fit to govern themselves"))
    sc.cam([(0, 1650, 1250, 2800), (t_dec - 0.2, 1900, 1300, 3100), (sc.dur, 2050, 1320, 3050)])
    credit(sc, 'WILLIAM McKINLEY, 1897 (FRANCES BENJAMIN JOHNSTON, LOC)', t0=0.4, dur=sc.dur)
    st = [0.5, t_mk + 0.9, t_fit + 1.2, sc.dur - 0.1]
    return sc, st, ['McKinley', 'strip', 'his view typed', 'end hold']


# ================================================================ #25 ch 5: Kipling
@piece
def desk_kipling():
    """#25 (ch 5 "In 1899, the British poet Rudyard Kipling ... a white man's duty."): Kipling's engraved portrait and
    strip; McClure's first page (Feb 1899) slides over half of it; the two quoted lines lift off it in coral; on
    "Translation:" Ep 1's MISSIONARIES and "SCIENCE" badges slide in and light; "= a white man's duty" in teal."""
    stem, a, b = slot('ch05_keep_them', 'In 1899, the British poet', "a white man's duty")
    sc = Scene('desk_kipling', stem, a, b)
    Wd = sc.W()
    t_poet, t_rk, t_urged, t_take, t_half, t_tr, t_rule = (Wd.at('the British poet'), Wd.at('Rudyard Kipling'), Wd.at('urged'),
                                                          Wd.at('Take up'), Wd.at('Half devil'), Wd.at('Translation'),
                                                          Wd.at('ruling them'))
    sc.add(PH('ch05_kipling_portrait_1899.jpg', (0.08, 0.1, 0.92, 0.8), 880, seed=151, tone='sepia'), at=(1100, 1450), rot=-3,
           t=t_poet - 0.45)
    tape_at(sc, 'RUDYARD KIPLING', (1100, 2140), t_rk + 0.1, 58, seed=152, sub='BRITISH POET')
    sc.add(SH('ch05_mcclures_white_mans_burden_feb1899.jpg', (0.04, 0.06, 0.94, 0.62), 1200, seed=153, tex='tex_photo_paper.jpg',
              mult=0.93, damage=0.5), at=(2100, 1450), rot=2, t=t_urged - 0.3, enter='slide', fall=0.7, slide=(1900, 80))
    i0 = Wd._find('Take up the White')[0]
    q1 = [(Wd.w[i0 + k]['w'].strip('"",'), Wd.w[i0 + k]['s'] - a) for k in range(6)]
    i1 = Wd._find('Half devil and half child')[0]
    q2 = [(Wd.w[i1 + k]['w'].strip('"".'), Wd.w[i1 + k]['s'] - a) for k in range(5)]
    quote_overlay(sc, 130, 150, q1, size=60, width=1700, family='Abril', color=CORAL)
    quote_overlay(sc, 130, 245, q2, size=60, width=1700, family='Abril', color=CORAL)

    def lab(fr, t, cam):
        screen_text(fr, 132, 98, ['KIPLING, McCLURE’S MAGAZINE, FEB. 1899:'], 28, 'Plex', '#e8dcc4', op=clamp((t - t_take + 0.4) / 0.3))
    sc.overlays.insert(0, lab)

    def plate(fr, t, cam):           # a dark band under the lifted lines, so they read over the papers
        op = 0.62 * clamp((t - t_take + 0.4) / 0.3)
        if op > 0.01:
            fr[84:320, 100:1400] *= 1 - op
    sc.overlays.insert(0, plate)
    for j, (i, lbl) in enumerate(((2, 'MISSIONARIES'), (3, '“SCIENCE”'))):
        x = 3050 + j * 620
        sc.add(badge_card(i, 520, seed=154 + j), at=(x, 1400), rot=(-3, 3)[j], t=t_tr - 0.2 + j * 0.15, enter='slide', fall=0.6,
               slide=(1400, 0))
        tape_at(sc, lbl, (x, 1770), t_tr + 0.3 + j * 0.15, 50, seed=156 + j)
    note(sc, '= a white man’s duty', (3350, 2060), t_rule, 70, 1.0)
    sc.dur = max(sc.dur, hold_for(t_rule + 1.0, "= a white man's duty"), hold_for(Wd.end('half child'), 'Half devil and half child'))
    sc.cam([(0, 1300, 1450, 2800), (t_urged - 0.3, 1450, 1450, 3000), (t_urged + 0.6, 1700, 1450, 3300),
            (t_tr - 0.3, 1800, 1450, 3400), (t_tr + 0.7, 2300, 1480, 3850), (sc.dur, 2320, 1490, 3750)])
    credit(sc, 'RUDYARD KIPLING, 1899 (LOC) · “THE WHITE MAN’S BURDEN”, McCLURE’S, FEB. 1899 (INTERNET ARCHIVE)', t0=t_urged,
           dur=sc.dur)
    st = [t_rk + 0.9, t_take + 1.6, t_half + 1.6, t_tr + 1.1, t_rule + 1.4, sc.dur - 0.1]
    return sc, st, ['Kipling', 'Take up...', 'Half devil...', 'the badges', '= a white man’s duty', 'end hold']


# ================================================================ #26 ch 6: the League
@piece
def desk_league():
    """#26 (ch 6 "including Mark Twain ... for very different reasons."): the League's Tremont Temple pamphlet (Apr 1899),
    25,000+ MEMBERS stamped on it; Twain, Carnegie, Addams and Cleveland drop in a fan as named; six tabs fan out of the
    pamphlet on "very different reasons" (PRINCIPLE · MONEY · CONSCIENCE · JOBS · RACE · HOME, the corner tabs of #27-#33)."""
    stem, a, b = slot('ch06_the_anti_imperialists', 'including Mark Twain', 'different reasons')
    sc = Scene('desk_league', stem, a, b)
    Wd = sc.W()
    t_tw, t_ca, t_ad, t_cl, t_col, t_diff = (Wd.at('Mark Twain'), Wd.at('Andrew Carnegie'), Wd.at('Jane Addams'),
                                            Wd.at('Grover Cleveland'), Wd.at('a colony'), Wd.at('for very different'))
    tabs = ['PRINCIPLE', 'MONEY', 'CONSCIENCE', 'JOBS', 'RACE', 'HOME']
    t_tab0 = t_col + 0.1                   # finishing pass: tabs 0.15 s sooner, stagger 0.1 -> 0.06 (overrun trim)
    for i, s in enumerate(tabs):           # added first, so they come out from under the pamphlet
        tape_at(sc, s, (2960, 600 + i * 150), t_tab0 + i * 0.06, 46, seed=160 + i, rot=(-2, 1, -1, 2, -1.5, 1)[i],
                enter='slide', slide=(-520, 0))
    pm = sc.add(SH('ch05_anti_imperialist_league_protest_1899.jpg', (0.04, 0.03, 0.96, 0.62), 1150, seed=167,
                   tex='tex_photo_paper.jpg', mult=0.95, damage=0.5), at=(2050, 1020), rot=-1.5, t=-0.6)
    pm.decal(stamp('25,000+', bottom='MEMBERS', size=110, rot=-8, seed=168), (300, 260), t=0.25, press=0.1)
    sc.shake.append((0.25, 5))
    people = [('ch05_mark_twain_1902.jpg', (0.1, 0.05, 0.92, 0.62), 'MARK TWAIN', t_tw, 'silver', ARC),
              ('ch06_andrew_carnegie_1905.jpg', (0.08, 0.06, 0.92, 0.6), 'ANDREW CARNEGIE', t_ca, 'silver', ARC),
              ('ch06_jane_addams_c1900.jpg', (0.22, 0.2, 0.86, 0.66), 'JANE ADDAMS', t_ad, 'silver', ARC),
              ('ch05_grover_cleveland_1893.jpg', (0.18, 0.18, 0.86, 0.72), 'GROVER CLEVELAND', t_cl, 'silver', ARC2)]
    for i, (f, cr, nm, t0, tone, src) in enumerate(people):
        x = 900 + i * 790
        sc.add(photo(src(f), width=580, crop=cr, seed=170 + i, tone=tone), at=(x, 1760), rot=(-4, 2.5, -2, 3.5)[i], t=t0 - 0.4)
        tape_at(sc, nm, (x, 2140), t0 + 0.2, 48, seed=175 + i, rot=(-2, 1.5, -1, 2)[i],
                sub='FORMER PRESIDENT' if nm.startswith('GROVER') else None)
    sc.dur = max(sc.dur, hold_for(t_tab0 + 0.3 + 0.5, ' '.join(tabs)), hold_for(t_cl + 0.45, 'GROVER CLEVELAND FORMER PRESIDENT'))
    sc.cam([(0, 2100, 1050, 2600), (t_tw - 0.3, 2100, 1150, 3100), (t_tw + 0.6, 2100, 1400, 3950), (t_col - 0.2, 2150, 1400, 3950),
            (t_tab0 + 0.4, 2250, 1180, 3350), (sc.dur, 2270, 1170, 3250)])
    credit(sc, 'IN THE NAME OF LIBERTY, 1899 (IA) · TWAIN, CARNEGIE, ADDAMS (LATER PHOTO), CLEVELAND (LOC)', t0=0.4, dur=sc.dur)
    st = [0.6, t_ca + 0.6, t_cl + 0.9, t_tab0 + 1.2, sc.dur - 0.1]
    return sc, st, ['pamphlet, 25,000+', 'Twain, Carnegie', 'all four', 'six tabs', 'end hold']


# ================================================================ #39 ch 8: INSURRECTION
@piece
def desk_insurrection():
    """#39 (ch 8 "The United States called it the Philippine Insurrection ... the Philippine-American War."): a 1901
    photograph captioned "Officers of the Insurgent Army, prisoners" (the U.S. word, in print); a typed index card
    PHILIPPINE INSURRECTION underlined grey; the definition tape; INSURRECTION struck in coral on "lawbreakers";
    PHILIPPINE-AMERICAN WAR written above in the teal hand on "Historians call it"."""
    stem, a, b = slot('ch08_the_war_nobody_named', 'The United States called', 'Philippine-American War')
    sc = Scene('desk_insurrection', stem, a, b)
    Wd = sc.W()
    t_called, t_pi, t_word, t_law, t_hist = (Wd.at('called it'), Wd.at('Philippine Insurrection'), Wd.at('a word for'),
                                            Wd.at('lawbreakers'), Wd.at('Historians call'))
    # finishing pass: the real 1902 War Department title page ("INSURRECTION IN THE PHILIPPINE ISLANDS" in its own type)
    tp = sc.add(SH('ch08_correspondence_war_with_spain_insurrection_title_1902.jpg', (0.04, 0.03, 0.96, 0.97), 980, seed=191,
                   tex='tex_card_stock.jpg', mult=0.96), at=(1050, 1250), rot=-3, t=-0.4)
    tp.decal(rule_line(680, color=(80, 76, 70), lw=7, seed=4), (-16, -236), t=t_pi + 0.1, write=0.5)
    card = sc.add(index_card('PHILIPPINE INSURRECTION', 1500, seed=192), at=(2650, 1150), rot=1.5, t=t_called - 0.45)
    ch = card.card.h
    yt = ch * 0.16 - ch / 2
    tw = font('Elite', int(1500 * 0.062)).getlength('PHILIPPINE INSURRECTION')
    card.decal(rule_line(int(tw), color=(80, 76, 70), lw=7, seed=3), (0, yt + 50), t=t_pi + 0.2, write=0.5)
    tape_at(sc, 'INSURRECTION', (2600, 1800), t_word + 0.1, 60, seed=193, sub='= A REBELLION AGAINST A LAWFUL GOVERNMENT')
    wx = font('Elite', int(1500 * 0.062)).getlength('PHILIPPINE ')
    w2 = font('Elite', int(1500 * 0.062)).getlength('INSURRECTION')
    card.decal(rule_line(int(w2) + 30, color=INK_CORAL, lw=12, seed=5), (-tw / 2 + wx + w2 / 2, yt - 4), t=t_law + 0.1, write=0.4)
    card.decal(hand('Philippine-American War', 84, INK_TEAL, rot=-2), (0, yt + 250), t=t_hist + 0.1, write=1.0)
    t_full = t_hist + 1.1
    sc.dur = max(sc.dur, t_full + 3.2, hold_for(t_word + 0.35, 'INSURRECTION = A REBELLION AGAINST A LAWFUL GOVERNMENT', 4.0))
    sc.cam([(0, 1700, 1250, 3000), (t_called, 1900, 1250, 3300), (t_word, 2000, 1350, 3500), (t_hist - 0.3, 2200, 1300, 3300),
            (sc.dur, 2300, 1300, 3150)])
    credit(sc, 'CORRESPONDENCE RELATING TO THE WAR WITH SPAIN, 1902 (INTERNET ARCHIVE) · CARD RECREATED',
           t0=0.4, dur=sc.dur)
    st = [t_pi + 0.9, t_word + 1.5, t_law + 0.8, t_full + 0.3, sc.dur - 0.1]
    return sc, st, ['PHILIPPINE INSURRECTION', 'the definition', 'struck', 'Philippine-American War', 'end hold']


# ================================================================ #40 ch 8: Otis's cable
@piece
def desk_otis():
    """#40 (ch 8 "Washington: 'Have buried some 500 of their dead.'"): the cable typed onto the recreated telegraph form
    as it is read; Otis's engraved portrait on the corner, OTIS, U.S. COMMANDER. No picture of the dead."""
    stem, a, b = slot('ch08_the_war_nobody_named', 'Washington', 'their dead')
    sc = Scene('desk_otis', stem, a, b)
    Wd = sc.W()
    t_w, t_have, t_of = Wd.at('Washington'), Wd.at('Have buried'), Wd.at('of their dead')
    f = sc.add(telegram_form(1850, seed=201), at=(1650, 1280), rot=-1.5, t=-0.35, enter='slide', fall=0.6, slide=(-1500, 80))
    lines = [('TO WASHINGTON:', t_w, 0.4), ('HAVE BURIED SOME 500', t_have, t_of - t_have - 0.05),
             ('OF THEIR DEAD.  OTIS.', t_of, 0.7)]
    for i, (s, t0, d) in enumerate(lines):
        f.decal(typed(s, 96), (-700 + font('Elite', 96).getlength(s) / 2 + 24, -80 + i * 135), t=t0, write=d, op=0.95)
    sc.add(PH('ch08_gen_elwell_otis_c1899.jpg', (0.12, 0.22, 0.9, 0.84), 560, seed=202, tone='sepia'), at=(3150, 1000), rot=4,
           t=-0.2)
    tape_at(sc, 'GEN. ELWELL OTIS', (3100, 1480), 0.3, 52, seed=203, sub='U.S. COMMANDER', rot=2)
    sc.dur = max(sc.dur, hold_for(t_have, 'HAVE BURIED SOME 500 OF THEIR DEAD'))
    sc.cam([(0, 2300, 1250, 3350), (t_have, 2250, 1260, 3200), (sc.dur, 2230, 1270, 3100)])
    credit(sc, 'TELEGRAPH FORM RECREATED · MAJ. GEN. ELWELL S. OTIS, KURZ & ALLISON, c. 1899 (LOC)', t0=0.3, dur=sc.dur)
    st = [0.5, t_have + 1.0, t_of + 0.8, sc.dur - 0.1]
    return sc, st, ['form, Otis', 'typing', 'OF THEIR DEAD', 'end hold']


# ================================================================ #42 ch 8: the army breaks up (diagram on the desk)
@piece
def ex_guerrilla():
    """#42 (ch 8 "By the end of 1899 ... couldn't tell a farmer from a fighter."): Luzon in ash tones on a map card; one
    coral stamp AGUINALDO'S ARMY; on "broken into small bands" it fades and a dozen coral chips fly out to villages and
    forests; on "struck and then vanished" two dart out and back; the chips sink (dim) into cover; a teal U.S. PATROL
    chip; a card FARMER? flips to FIGHTER? (the same figure: no weapons)."""
    stem, a, b = slot('ch08_the_war_nobody_named', 'By the end of 1899', 'a farmer from a fighter')
    sc = Scene('ex_guerrilla', stem, a, b)
    Wd = sc.W()
    t_1899, t_army, t_broken, t_struck, t_van, t_pat, t_tell, t_fighter = (
        Wd.at('By the end'), Wd.at("Aguinaldo's army"), Wd.at('broken into'), Wd.at('struck and'), Wd.at('vanished into'),
        Wd.at('an American patrol'), Wd.at("couldn't tell"), Wd.at('a fighter'))
    MX, MY = 1750, 1300
    mp, icons = luzon_map(960, seed=71)
    sc.add(mp, at=(MX, MY), rot=0, t=-0.6)
    sc.add(ink_card(stamp('1899', top='END OF', size=110, rot=-7, seed=211, color=(225, 218, 205))), at=(950, 700), t=t_1899 + 0.15)
    big = sc.add(ink_card(stamp('ARMY', top='AGUINALDO’S', size=140, rot=-5, seed=212)), at=(MX - 60, MY - 180), t=t_army + 0.1)
    big.fade_out = t_broken + 0.1
    sc.shake.append((t_army + 0.1, 5))
    ox, oy = MX - 60, MY - 180
    dim_k = lambda t: 0.5 * clamp((t - t_van - 0.3) / 0.8)
    for i, (x, y, kd) in enumerate(icons):
        tx, ty = MX + x + 4, MY + y - 44
        darts = ()
        if i in (3, 8):
            darts = ((t_struck + (0.0 if i == 3 else 0.12), 0.75, 260, -60 + 40 * (i == 8)),)
        it = add_dart(sc, chip(seed=220 + i), (tx, ty), t_broken + 0.2 + i * 0.05, darts, rot=(i * 37) % 11 - 5, enter='slide',
                      fall=0.55, slide=(ox - tx, oy - ty))
        it.dim = dim_k
    sc.add(chip(110, 56, TEAL, seed=240), at=(2500, 1180), rot=-4, t=t_pat - 0.4, enter='slide', fall=0.7, slide=(900, -100))
    tape_at(sc, 'U.S. PATROL', (2560, 1320), t_pat + 0.2, 46, seed=241, fill=TEAL)
    fr, bk = figure_card('FARMER?', True, 520, seed=242), figure_card('FIGHTER?', False, 520, seed=242)
    t_flip = Wd.at('from a fighter')       # finishing pass: the card turns on "from" (was "fighter" - 0.05)
    sc.add(FlipCard(fr, bk, [t_flip]), at=(3150, 1300), rot=3, t=t_tell - 0.35)
    sc.dur = max(sc.dur, hold_for(t_flip + 0.32, 'FIGHTER?'))
    sc.cam([(0, 1750, 1300, 3000), (t_broken - 0.2, 1750, 1300, 3000), (t_pat - 0.6, 1950, 1300, 3300),
            (t_tell + 0.2, 2350, 1320, 3400), (sc.dur, 2400, 1320, 3300)])
    credit(sc, 'MAP: NATURAL EARTH, DRAWN FOR THIS VIDEO · SILHOUETTES: NO WEAPONS SHOWN', t0=0.4, dur=sc.dur)
    st = [t_army + 0.6, t_broken + 1.1, t_struck + 0.35, t_van + 1.3, t_pat + 0.8, t_tell + 0.6, t_flip + 0.6, sc.dur - 0.1]
    return sc, st, ['ARMY', 'bands scatter', 'struck', 'vanished', 'U.S. PATROL', 'FARMER?', 'FIGHTER?', 'end hold']


# ================================================================ #46 ch 8: the Army's reply
@piece
def desk_long_bow():
    """#46 (ch 8 "The Army's official reply said soldiers liked to 'draw the long bow,' an old phrase for telling tall
    tales."): a typed slip (set from the quoted words only; the printed page is not in hand), the phrase ringed in coral
    and lifted; "= telling tall tales" in the teal hand."""
    stem, a, b = slot('ch08_the_war_nobody_named', "The Army's official reply", 'tall tales')
    sc = Scene('desk_long_bow', stem, a, b)
    Wd = sc.W()
    t_rep, t_draw, t_old = Wd.at('official reply'), Wd.at('draw the long'), Wd.at('an old phrase')
    slip = sc.add(typed_slip(['THE ARMY’S REPLY:', '', '“draw the long bow”', ''], width=1300, size=84, align='center',
                             seed=251), at=(2150, 1150), rot=-1.5, t=-0.4)
    sh = slip.card.h
    slip.decal(hand_ring(1060, 170, seed=4), (0, -sh / 2 + 64 + 84 * 1.38 * 2 + 50), t=t_draw, write=0.6, sweep='angle')
    tape_at(sc, 'U.S. ARMY, OFFICIAL REPLY', (1800, 1740), t_rep + 0.1, 54, seed=252, sub='PRINTED BY THE SENATE, 1902')
    note(sc, '= telling tall tales', (2600, 1960), t_old, 80, 1.0)
    sc.dur = max(sc.dur, hold_for(t_old + 1.0, '= telling tall tales'))
    sc.cam([(0, 2150, 1250, 2800), (t_draw - 0.2, 2150, 1350, 2800), (t_old, 2200, 1480, 3000), (sc.dur, 2200, 1490, 2900)])
    credit(sc, 'SLIP SET FROM THE QUOTED WORDS · THE REPLY: WAR DEPARTMENT, PRINTED IN A SENATE DOCUMENT, 1902', t0=0.4, dur=sc.dur)
    st = [0.6, t_draw + 1.0, t_old + 1.4, sc.dur - 0.1]
    return sc, st, ['the slip', 'draw the long bow', '= telling tall tales', 'end hold']


# ---------------------------------------------------------------- render, verify, clean up
def run(name, stills=False):
    sc, st, labels = PIECES[name]()
    sc.out = out_dir(sc.name)
    if stills:
        return sc.render(stills=st, still_only=True)
    t0 = time.time()
    out = sc.render(stills=st, log=[])
    info = ffprobe(out)
    kinds = sorted(s['codec_type'] for s in info['streams'])
    v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]
    dur = float(info['format']['duration'])
    ok = kinds == ['audio', 'video'] and v['width'] == 1920 and v['height'] == 1080 and abs(dur - sc.dur) < 0.15
    silent = os.path.join(BUILD, sc.name + '_silent.mp4')
    if ok and os.path.exists(silent):
        os.remove(silent)
    paths = [os.path.join(sc.out, f'{sc.name}_{ts:05.2f}.png') for ts in st]
    contact_sheet(paths, os.path.join(sc.out, f'{sc.name}_contact.jpg'), cols=3, w=640,
                  labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(st, labels)])
    msg = (f'{sc.name}: {dur:.2f} s vs slot {sc.b - sc.a:.2f} s ({dur - (sc.b - sc.a):+.2f}), ffprobe {"ok" if ok else "FAILED"},'
           f' render {time.time() - t0:.0f} s -> {out}')
    print(msg, flush=True)
    os.makedirs(os.path.join(EP3, 'build', 'logs'), exist_ok=True)
    open(os.path.join(EP3, 'build', 'logs', 'b1_render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    for n in (args or list(PIECES)):
        if '--stills' in sys.argv:
            print(run(n, stills=True))
        else:
            run(n)
