"""Ep 3 desk pieces and desk diagrams for chapters 9-15 (owner B2), on desk_kit (Ep 3 port) and desk_ep3's helpers
(imported, not edited). Same grammar as #7 desk_aguinaldo: real prints on Ep 1's tabletop, orange tape, coral ink stamps,
the teal hand, a slow push. Every time comes from the narration words (Words3), never typed.

  python -X utf8 desk_b2.py                       render every piece
  python -X utf8 desk_b2.py boxers cixi           render those
  python -X utf8 desk_b2.py --stills boxers       quick stills only (ep3/build/desk_kit/)

Each render goes to C:/15minhistory_renders/ep3/renders/2d/<piece>/<piece>.mp4 with the narration under it, review stills
and <piece>_contact.jpg; the silent intermediate in ep3/build/desk_kit/ is deleted once ffprobe has checked the clip.

Pieces: #50 desk_boxers, #51 desk_cixi, #52 ex_eight_armies, #53 ex_indemnity, #55 desk_captured_taft,
#58 desk_smith_waller, #67 ex_toll, #69 desk_liberty_bell, #72 desk_over, #73 desk_washington, #75 desk_bells,
#77 desk_closed_door, #81 desk_1946, #83 desk_taft_president. (#70 crack is crack.py, #76 badges_return3 is ex_badges3.py.)
"""
import os, sys, math, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_ep3 import *          # noqa: F401,F403  desk_kit + credit(), hand(), note(), INK_DARK
from desk_ep3 import CROPS as CROPS7
from desk_kit import _wear, _noise, _blend

PIECES = {}


def piece(fn):
    PIECES[fn.__name__] = fn
    return fn


def PH(f, crop, width=1100, seed=1, **k):
    """a real photograph as a print"""
    return photo(ARC(f), width=width, crop=crop, seed=seed, **k)


def SH(f, crop, width=1200, seed=1, **k):
    """a real printed page as paper"""
    return sheet(ARC(f), width=width, crop=crop, seed=seed, **k)


# ---------------------------------------------------------------- new paper things (code-drawn, no faces)
def _card_from(rgb, seed, curl=0.3, damage=0.6, creases=(1, 3)):
    alpha = np.ones(rgb.shape[:2], np.float32)
    _wear(rgb, alpha, np.random.default_rng(seed), creases=creases, strength=damage, stains=False)
    return Card(rgb, alpha, curl=curl, seed=seed)


def typed_slip(lines, width=1100, size=52, seed=1, tex='tex_card_stock.jpg', family='Elite', pad=64, lh=1.38,
               color=(44, 36, 30), align='left', damage=0.6):
    """card stock with typed lines; a line is a str or a list of (text, rgb) runs (a run in coral, say)"""
    f = font(family, size)
    lines = [[(l, color)] if isinstance(l, str) else l for l in lines]
    h = int(pad * 2 + size * lh * len(lines))
    base = texture(tex, width, h, seed=seed)
    ink = np.zeros((h, width, 3), np.float32)
    am = np.zeros((h, width), np.float32)
    for i, runs in enumerate(lines):
        tw = sum(f.getlength(t) for t, _ in runs)
        x = pad if align == 'left' else (width - tw) / 2
        for t, c in runs:
            im = Image.new('L', (width, h), 0)
            ImageDraw.Draw(im).text((x, pad + i * size * lh), t, font=f, fill=255)
            a = np.asarray(im).astype(np.float32) / 255
            a *= np.clip(0.75 + 0.5 * _noise(h, width, seed + i, 1.0), 0, 1)
            ink = ink * (1 - a[..., None]) + np.array(c, np.float32) * a[..., None]
            am = np.maximum(am, a)
            x += f.getlength(t)
    rgb = base * (1 - am[..., None] * 0.92) + ink * am[..., None] * 0.92
    return _card_from(rgb, seed, damage=damage)


# flags as they were in 1900, flat, on card stock with the country's name typed under (no faces, no arms)
def _flag(key, w, h):
    im = Image.new('RGB', (w, h), (240, 236, 226))
    d = ImageDraw.Draw(im)
    R, Wt, B = (190, 40, 46), (244, 240, 230), (32, 52, 120)
    if key == 'britain':
        d.rectangle([0, 0, w, h], fill=B)
        for wd, col in ((int(h * 0.2), Wt), (int(h * 0.08), R)):
            d.line([(0, 0), (w, h)], fill=col, width=wd)
            d.line([(0, h), (w, 0)], fill=col, width=wd)
        d.rectangle([w / 2 - h * 0.17, 0, w / 2 + h * 0.17, h], fill=Wt)
        d.rectangle([0, h / 2 - h * 0.17, w, h / 2 + h * 0.17], fill=Wt)
        d.rectangle([w / 2 - h * 0.1, 0, w / 2 + h * 0.1, h], fill=R)
        d.rectangle([0, h / 2 - h * 0.1, w, h / 2 + h * 0.1], fill=R)
    elif key == 'russia':
        for i, c in enumerate((Wt, (40, 70, 160), R)):
            d.rectangle([0, h * i / 3, w, h * (i + 1) / 3], fill=c)
    elif key == 'japan':
        d.rectangle([0, 0, w, h], fill=Wt)
        r = h * 0.3
        d.ellipse([w / 2 - r, h / 2 - r, w / 2 + r, h / 2 + r], fill=(196, 30, 40))
    elif key == 'france':
        for i, c in enumerate(((30, 60, 150), Wt, R)):
            d.rectangle([w * i / 3, 0, w * (i + 1) / 3, h], fill=c)
    elif key == 'germany':
        for i, c in enumerate(((20, 20, 20), Wt, R)):
            d.rectangle([0, h * i / 3, w, h * (i + 1) / 3], fill=c)
    elif key == 'us':
        for i in range(13):
            d.rectangle([0, h * i / 13, w, h * (i + 1) / 13], fill=R if i % 2 == 0 else Wt)
        cw, ch = w * 0.42, h * 7 / 13
        d.rectangle([0, 0, cw, ch], fill=B)
        for r_ in range(5):
            for c_ in range(6 if r_ % 2 == 0 else 5):
                x = cw * (c_ + (0.5 if r_ % 2 == 0 else 1.0)) / 6.2
                y = ch * (r_ + 0.6) / 5.3
                d.ellipse([x - 3.5, y - 3.5, x + 3.5, y + 3.5], fill=Wt)
    elif key == 'italy':
        for i, c in enumerate(((20, 130, 70), Wt, R)):
            d.rectangle([w * i / 3, 0, w * (i + 1) / 3, h], fill=c)
        s = h * 0.22
        d.rectangle([w / 2 - s / 2, h / 2 - s * 0.6, w / 2 + s / 2, h / 2 + s * 0.6], fill=R, outline=(40, 70, 160), width=3)
        d.rectangle([w / 2 - s * 0.1, h / 2 - s * 0.45, w / 2 + s * 0.1, h / 2 + s * 0.45], fill=Wt)
        d.rectangle([w / 2 - s * 0.38, h / 2 - s * 0.1, w / 2 + s * 0.38, h / 2 + s * 0.1], fill=Wt)
    elif key == 'austria':
        for i, c in enumerate((R, Wt, R)):
            d.rectangle([0, h * i / 3, w, h * (i + 1) / 3], fill=c)
        d.rectangle([w / 2, h / 3, w, h * 2 / 3], fill=Wt)
        d.rectangle([w / 2, h * 2 / 3, w, h], fill=(30, 120, 60))
    return np.asarray(im).astype(np.float32)


FLAG_NAMES = dict(britain='BRITAIN', russia='RUSSIA', japan='JAPAN', france='FRANCE', germany='GERMANY', us='U.S.',
                  italy='ITALY', austria='AUSTRIA-HUNGARY')


def flag_card(key, width=420, seed=1, name_size=46):
    fw, fh = width - 60, int((width - 60) * 0.62)
    h = fh + 60 + int(name_size * 1.9)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed)
    fl = _flag(key, fw, fh)
    paper = rgb[30:30 + fh, 30:30 + fw] / 235.0
    rgb[30:30 + fh, 30:30 + fw] = fl * (0.8 + 0.2 * paper)
    f = font('Elite', name_size)
    nm = FLAG_NAMES[key]
    if f.getlength(nm) > width - 30:
        f = font('Elite', int(name_size * (width - 30) / f.getlength(nm)))
    im = Image.new('L', (width, h), 0)
    ImageDraw.Draw(im).text((width / 2, 30 + fh + 18 + name_size * 0.6), nm, font=f, fill=255, anchor='mm')
    a = np.asarray(im).astype(np.float32)[..., None] / 255
    rgb = rgb * (1 - a * 0.9) + np.array([40, 34, 28], np.float32) * a * 0.9
    return _card_from(rgb, seed, curl=0.25, damage=0.5)


def sycee_row(n, width_each=230, seed=1):
    """a row of silver sycee ingots (the boat-shaped Chinese ingot), lying on the desk: one Card"""
    w, h = int(width_each * n + 20), int(width_each * 0.62)
    S = 3
    im = Image.new('RGBA', (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rng = np.random.default_rng(seed)
    for i in range(n):
        x0 = (10 + i * width_each + rng.uniform(-6, 6)) * S
        bw, bh = (width_each - 16) * S, h * S
        top = bh * 0.18
        # the boat: a broad body with raised ends (wings) and a dome in the middle
        body = [(x0, top + bh * 0.05), (x0 + bw * 0.14, top + bh * 0.32), (x0 + bw * 0.86, top + bh * 0.32), (x0 + bw, top + bh * 0.05),
                (x0 + bw * 0.88, top + bh * 0.62), (x0 + bw * 0.12, top + bh * 0.62)]
        d.polygon(body, fill=(168, 170, 172, 255))
        d.polygon([(x0 + bw * 0.12, top + bh * 0.62), (x0 + bw * 0.88, top + bh * 0.62), (x0 + bw * 0.8, top + bh * 0.78),
                   (x0 + bw * 0.2, top + bh * 0.78)], fill=(120, 122, 126, 255))
        d.ellipse([x0 + bw * 0.3, top - bh * 0.05, x0 + bw * 0.7, top + bh * 0.5], fill=(205, 207, 208, 255))
        d.ellipse([x0 + bw * 0.38, top + bh * 0.02, x0 + bw * 0.55, top + bh * 0.2], fill=(236, 238, 238, 255))
        d.line([(x0 + bw * 0.04, top + bh * 0.08), (x0 + bw * 0.18, top + bh * 0.3)], fill=(232, 233, 233, 255), width=3 * S)
    im = im.resize((w, h), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    c = Card(a[..., :3], a[..., 3] / 255, curl=0.0, seed=seed, thick=1.5)
    return c


def pictogram(h, color, op=1.0):
    """a plain standing figure (head and body, faceless), RGBA uint8, h px tall"""
    S = 3
    w = int(h * 0.5)
    im = Image.new('L', (w * S, h * S), 0)
    d = ImageDraw.Draw(im)
    r = h * 0.14 * S
    d.ellipse([w * S / 2 - r, 0, w * S / 2 + r, 2 * r], fill=255)
    d.rounded_rectangle([w * S * 0.1, 2 * r + h * 0.05 * S, w * S * 0.9, h * S * 0.68], radius=int(h * 0.12 * S), fill=255)
    d.rectangle([w * S * 0.24, h * S * 0.6, w * S * 0.46, h * S], fill=255)
    d.rectangle([w * S * 0.54, h * S * 0.6, w * S * 0.76, h * S], fill=255)
    im = im.resize((w, h), Image.LANCZOS)
    a = (np.asarray(im).astype(np.float32) * op).astype(np.uint8)
    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = a
    return rgba


def calendar_leaf(month, day, year, weekday, width=760, seed=3):
    """a tear-off calendar leaf on card stock: coral band with the month, the day huge, the weekday and year"""
    h = int(width * 1.18)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed)
    band = int(h * 0.2)
    rgb[:band] = rgb[:band] * 0.25 + np.array(hexrgb(CORAL), np.float32) * 0.75
    im = Image.new('L', (width, h), 0)
    d = ImageDraw.Draw(im)
    d.text((width / 2, band / 2), month, font=font('Abril', int(band * 0.62)), fill=255, anchor='mm')
    m1 = np.asarray(im).astype(np.float32) / 255
    im2 = Image.new('L', (width, h), 0)
    d2 = ImageDraw.Draw(im2)
    d2.text((width / 2, band + (h - band) * 0.42), day, font=font('Playfair', int(h * 0.46)), fill=255, anchor='mm')
    d2.text((width / 2, h - h * 0.15), weekday, font=font('Elite', int(h * 0.06)), fill=255, anchor='mm')
    d2.text((width / 2, h - h * 0.07), year, font=font('Elite', int(h * 0.06)), fill=255, anchor='mm')
    m2 = np.asarray(im2).astype(np.float32) / 255
    rgb = rgb * (1 - m1[..., None]) + np.array([250, 244, 232], np.float32) * m1[..., None]
    rgb = rgb * (1 - m2[..., None] * 0.92) + np.array([36, 30, 26], np.float32) * m2[..., None] * 0.92
    # two punched holes at the top edge where it was torn off the pad
    yy, xx = np.mgrid[0:h, 0:width]
    alpha = np.ones((h, width), np.float32)
    for hx in (width * 0.3, width * 0.7):
        alpha[(xx - hx) ** 2 + (yy - 22) ** 2 < 12 ** 2] = 0
    _wear(rgb, alpha, np.random.default_rng(seed), creases=(1, 2), strength=0.5, stains=False)
    return Card(rgb, alpha, curl=0.35, seed=seed)


def ph_south_card(width=900, seed=5):
    """a small map card of the Philippines (Natural Earth 1:50m rings from ep3/build), the south (Mindanao, Sulu) coral"""
    rings = json.load(open(os.path.join(EP3, 'build', 'geo_pacasia_98_-8_212_46.json')))
    box = (116.5, 4.4, 127.0, 19.8)
    sel = []
    for r in rings:
        lo = [p[0] for p in r]
        la = [p[1] for p in r]
        if box[0] <= min(lo) and max(lo) <= box[2] and box[1] <= min(la) and max(la) <= box[3]:
            sel.append(r)
    k = math.cos(math.radians(12))
    sx = (width - 120) / ((box[2] - box[0]) * k)
    h = int((box[3] - box[1]) * sx + 160)
    rgb = texture('tex_card_stock.jpg', width, h, seed=seed)
    S = 2
    im = Image.new('RGB', (width * S, h * S), (0, 0, 0))
    m = Image.new('L', (width * S, h * S), 0)
    d, dm = ImageDraw.Draw(im), ImageDraw.Draw(m)
    for r in sel:
        pts = [((60 + (a - box[0]) * k * sx) * S, (80 + (box[3] - c) * sx) * S) for a, c in r]
        cx = sum(a for a, _ in r) / len(r)
        cy = sum(c for _, c in r) / len(r)
        south = cy < 9.9 and (cx > 121.4 or cy < 7.3)
        col = hexrgb(CORAL) if south else (226, 218, 200)
        d.polygon(pts, fill=col)
        dm.polygon(pts, fill=255)
        d.line(pts + [pts[0]], fill=(70, 60, 50), width=2 * S)
        dm.line(pts + [pts[0]], fill=255, width=2 * S)
    im = np.asarray(im.resize((width, h), Image.LANCZOS)).astype(np.float32)
    a = np.asarray(m.resize((width, h), Image.LANCZOS)).astype(np.float32)[..., None] / 255
    sea = rgb * 0.82 + np.array([150, 170, 175], np.float32) * 0.18
    rgb = sea * (1 - a) + im * a
    return _card_from(rgb, seed, curl=0.3, damage=0.5)


class DoorCard(Card):
    """the paper door card (stand-in for #21's Flow prop, drawn in code): a cream door frame on card stock with
    THE OPEN DOOR on the lintel; two leaves hinged at the jambs swing shut between t_shut and t_shut + d"""

    def __init__(self, width=700, seed=11, t_shut=1e9, d=0.7, label='THE OPEN DOOR'):
        h = int(width * 1.25)
        base = texture('tex_card_stock.jpg', width, h, seed=seed)
        self.t_shut, self.d = t_shut, d
        self.ox0, self.ox1, self.oy0, self.oy1 = int(width * 0.18), int(width * 0.82), int(h * 0.2), int(h * 0.93)
        # the dark doorway (a warm gloom inside), the frame lines, the lintel label
        inside = base.copy()
        inside[self.oy0:self.oy1, self.ox0:self.ox1] = base[self.oy0:self.oy1, self.ox0:self.ox1] * 0.18 + np.array([40, 30, 22]) * 0.5
        im = Image.new('L', (width, h), 0)
        dd = ImageDraw.Draw(im)
        dd.rectangle([self.ox0 - 14, self.oy0 - 14, self.ox1 + 14, self.oy1], outline=255, width=8)
        f = font('Abril', int(width * 0.085))
        dd.text((width / 2, self.oy0 * 0.5), label, font=f, fill=255, anchor='mm')
        a = np.asarray(im).astype(np.float32)[..., None] / 255
        self.base = inside * (1 - a * 0.85) + np.array([60, 46, 34], np.float32) * a * 0.85
        lw, lh = (self.ox1 - self.ox0) // 2, self.oy1 - self.oy0
        leaf = texture('tex_card_stock.jpg', lw, lh, seed=seed + 1) * 0.92 + np.array([10, 6, 0], np.float32)
        li = Image.new('L', (lw, lh), 0)
        ld = ImageDraw.Draw(li)
        for (y0, y1) in ((0.08, 0.45), (0.55, 0.92)):
            ld.rectangle([lw * 0.15, lh * y0, lw * 0.85, lh * y1], outline=255, width=5)
        la = np.asarray(li).astype(np.float32)[..., None] / 255
        self.leaf = leaf * (1 - la * 0.5) + np.array([70, 56, 40]) * la * 0.5
        self._key = None
        super().__init__(self.base.copy(), np.ones((h, width), np.float32), curl=0.3, seed=seed)
        self._compose(1.0)
        _wear(self.rgb, self.alpha, np.random.default_rng(seed), creases=(1, 2), strength=0.4, stains=False)
        self.base = self.rgb.copy()

    def _compose(self, opn):
        """opn 1 = leaves swung right back against the jambs (open), 0 = shut"""
        rgb = self.base.copy()
        lw, lh = self.leaf.shape[1], self.leaf.shape[0]
        vis = max(4, int(lw * (0.06 + 0.94 * (1 - opn))))           # foreshortened width
        shade = 0.55 + 0.45 * (1 - opn)
        leaf = cv2.resize(self.leaf, (vis, lh), interpolation=cv2.INTER_AREA) * shade
        knob_x = int(vis * 0.82)
        y0 = self.oy0
        rgb[y0:y0 + lh, self.ox0:self.ox0 + vis] = leaf
        r = np.ascontiguousarray(leaf[:, ::-1])
        rgb[y0:y0 + lh, self.ox1 - vis:self.ox1] = r
        if opn < 0.2:
            for kx in (self.ox0 + knob_x, self.ox1 - knob_x):
                cv2.circle(rgb, (int(kx), int(y0 + lh * 0.52)), 9, (150, 112, 52), -1)
        self.rgb = rgb.astype(np.float32)

    def image(self, t):
        u = clamp((t - self.t_shut) / self.d)
        opn = 1 - u * u * (3 - 2 * u)
        key = int(round(opn * 40))
        if key != self._key:
            self._key = key
            self._compose(opn)
            self._cache = (None, None)
        return Card.image(self, t)


# ---------------------------------------------------------------- world-anchored screen overlays
def to_screen(cam, wx, wy):
    cx, cy, s = cam
    return W / 2 + (wx - cx) * s, H / 2 + (wy - cy) * s, s


def wtext(sc, wx, wy, text, size, t0, family='Inter8', color=CREAM, fade=0.35, anchor='la', t1=None, shadow=True):
    """text pinned to a desk position (scales with the push); text may be fn(t) -> str"""
    def ov(fr, t, cam):
        if t < t0:
            return
        op = clamp((t - t0) / fade) * (1 - (clamp((t - t1) / 0.4) if t1 else 0))
        if op <= 0.01:
            return
        x, y, s = to_screen(cam, wx, wy)
        s_ = text(t) if callable(text) else text
        screen_text(fr, x, y, s_.split('\n'), max(10, int(size * s)), family, color, op=op, anchor=anchor, shadow=shadow)
    sc.overlays.append(ov)


def counter(t, t0, d, v1, fmt='{:,}', v0=0):
    u = clamp((t - t0) / d)
    e = 1 - (1 - u) ** 3
    return fmt.format(int(round(v0 + (v1 - v0) * e)))


def bar(sc, wx, wy_base, bw, bh, t0, d, color, op_fn=None):
    """a flat painted card bar standing up from a base line on the desk, growing from t0 over d"""
    col = np.array(hexrgb(color) if isinstance(color, str) else color, np.float32)

    def ov(fr, t, cam):
        if t < t0:
            return
        e = ease_out(clamp((t - t0) / d), 3)
        x0, yb, s = to_screen(cam, wx, wy_base)
        w_, h_ = bw * s, bh * s * e
        X0, X1, Y0, Y1 = int(x0), int(x0 + w_), int(yb - h_), int(yb)
        if Y1 - Y0 < 1:
            return
        k = 1.0 if op_fn is None else op_fn(t)
        # soft shadow down-right, then the bar with a light left edge and a darker right edge
        sx0, sx1, sy0, sy1 = max(0, X0 + 10), min(W, X1 + 16), max(0, Y0 + 14), min(H, Y1 + 10)
        fr[sy0:sy1, sx0:sx1] *= 1 - 0.35 * k
        X0c, X1c, Y0c, Y1c = max(0, X0), min(W, X1), max(0, Y0), min(H, Y1)
        if X1c <= X0c or Y1c <= Y0c:
            return
        xs = np.linspace(0, 1, X1 - X0, dtype=np.float32)[X0c - X0:X1c - X0]
        shade = (1.06 - 0.16 * xs)[None, :, None]
        fr[Y0c:Y1c, X0c:X1c] = fr[Y0c:Y1c, X0c:X1c] * (1 - k) + (col * shade) * k
    sc.overlays.append(ov)


def tape_at(sc, s, at, t, size=54, seed=5, sub=None, rot=-1.5, fill=ORANGE, **k):
    return sc.add(tape_card(s, size, seed=seed, sub=sub, fill=fill), at=at, rot=rot, t=t, fall=0.25, **k)


def hold_for(t_shown, text, floor=2.5):
    return t_shown + read_time(text, floor)


# ================================================================ #50 ch 9: the Boxers
@piece
def desk_boxers():
    """#50 ch 9 "In 1899, a movement rose out of that misery ... churches and railway stations." The real stereo card
    (one half; the caption is the publisher's) with tape THE BOXERS on "Boxers", the teal hand "= martial arts" on
    "martial arts", and four tapes in a column as the targets are named."""
    stem, a, b = slot('ch09_the_siege', 'In 1899, a movement', 'railway stations')
    sc = Scene('desk_boxers', stem, a, b)
    Wd = sc.W()
    t_box, t_arts, t_att = Wd.at('the Boxers, because'), Wd.at('martial arts'), Wd.at('attacked missionaries')
    tl = [(Wd.at('missionaries'), 'MISSIONARIES'), (Wd.at('Chinese Christians'), 'CHINESE CHRISTIANS'),
          (Wd.at('churches'), 'CHURCHES'), (Wd.at('railway stations'), 'RAILWAY STATIONS')]
    PX, PY = 1500, 1250
    sc.add(PH('ch07_company_of_boxers_tientsin_c1901.jpg', (0.105, 0.115, 0.497, 0.86), 1300, seed=51, tone='sepia'),
           at=(PX, PY), rot=-2.0, t=-0.6)
    sc.add(tape_card('1899', 60, seed=3), at=(PX - 520, PY - 560), rot=-4, t=Wd.at('1899') + 0.1, fall=0.25)
    tape_at(sc, 'THE BOXERS', (PX - 180, PY + 700), t_box + 0.05, 64, seed=8, sub='WHAT THE WEST CALLED THEM')
    note(sc, '= martial arts', (PX + 760, PY + 640), t_arts + 0.1, size=70)
    note(sc, 'attacked:', (2860, 820), t_att - 0.1, size=70, write=0.6)
    for i, (t, s) in enumerate(tl):
        tape_at(sc, s, (2900 + (i % 2) * 40, 1060 + i * 230), t + 0.05, 58, seed=20 + i, rot=(-1.5, 1.2, -0.8, 1.6)[i])
    end = hold_for(tl[-1][0] + 0.3, tl[-1][1])
    sc.dur = max(sc.dur, end)
    sc.cam([(0, PX + 60, PY + 60, 2700), (t_arts + 0.4, PX + 200, PY + 120, 2900), (t_att - 0.3, 2200, 1350, 3300),
            (sc.dur, 2350, 1360, 3200)])
    credit(sc, 'COMPANY OF BOXERS, TIEN-TSIN, c. 1901 (STEREO, LOC) · THE PUBLISHER’S CAPTION', dur=sc.dur)
    st = [0.4, t_box + 0.9, t_arts + 1.0, tl[1][0] + 0.5, tl[3][0] + 0.6, sc.dur - 0.1]
    return sc, st, ['the stereo half', 'THE BOXERS', '= martial arts', 'targets named', 'RAILWAY STATIONS', 'end hold']


# ================================================================ #51 ch 9: Cixi
@piece
def desk_cixi():
    """#51 ch 9 "In June of 1900, China's ruler, the Empress Dowager Cixi, took the Boxers' side and declared war on the
    foreign powers." The real photograph (Xunling, c. 1903) drops; strip EMPRESS DOWAGER CIXI; on "declared war" a coral
    stamp hits the desk: JUNE 21, 1900 / WAR / ON THE POWERS."""
    stem, a, b = slot('ch09_the_siege', 'In June of 1900', 'foreign powers')
    sc = Scene('desk_cixi', stem, a, b)
    Wd = sc.W()
    t_rul, t_emp, t_war = Wd.at("China's ruler"), Wd.at('Empress Dowager'), Wd.at('declared war')
    PX, PY = 1750, 1250
    sc.add(tape_card('JUNE 1900', 60, seed=12), at=(PX + 800, PY - 420), rot=-3, t=0.25, fall=0.25)
    sc.add(PH('ch09_cixi_portrait_c1903.jpg', (0.13, 0.17, 0.87, 0.80), 1150, seed=52, tone='silver'), at=(PX, PY),
           rot=2.0, t=min(t_rul - 0.45, 0.6))
    tape_at(sc, 'EMPRESS DOWAGER CIXI', (PX - 30, PY + 680), t_emp + 0.1, 58, seed=13, sub='CHINA’S RULER · PHOTOGRAPHED c. 1903')
    t_st = t_war + 0.15
    sc.add(ink_card(stamp('WAR', top='JUNE 21, 1900', bottom='ON THE POWERS', size=150, rot=-7, seed=14)),
           at=(PX + 930, PY + 250), t=t_st)
    sc.shake.append((t_st, 8))
    sc.dur = max(sc.dur, t_st + 0.15 + read_time('JUNE 21, 1900 WAR ON THE POWERS'))
    sc.cam([(0, PX - 200, PY - 60, 3300), (t_rul + 0.3, PX + 60, PY + 80, 3000), (t_war - 0.3, PX + 360, PY + 120, 3150),
            (sc.dur, PX + 380, PY + 130, 3050)])
    credit(sc, 'EMPRESS DOWAGER CIXI, BY XUNLING, c. 1903 (FREER|SACKLER ARCHIVES, SMITHSONIAN)', t0=t_rul, dur=sc.dur)
    st = [0.5, t_rul + 0.6, t_emp + 1.0, t_st + 0.4, sc.dur - 0.1]
    return sc, st, ['JUNE 1900', 'the photograph drops', 'name strip', 'WAR stamp', 'end hold']


# ================================================================ #52 ch 9: eight armies
@piece
def ex_eight_armies():
    """#52 ch 9 "Eight countries sent about eighteen thousand soldiers ... straight from the Philippines." Eight flag
    cards (1900 flags, flat) drop in a row; ABOUT 18,000 counts up; the U.S. card gets a teal ring, ABOUT 2,500, and a
    teal dotted line runs off the edge: from Manila. The real "Allied Forces on the March" stereo half sits above."""
    stem, a, b = slot('ch09_the_siege', 'Eight countries sent', 'straight from the Philippines')
    sc = Scene('ex_eight_armies', stem, a, b)
    Wd = sc.W()
    t8, t18, t_am, t_ph = Wd.at('Eight countries'), Wd.at('eighteen thousand'), Wd.at('many of the Americans'), Wd.at('came straight')
    keys = ['britain', 'russia', 'japan', 'france', 'germany', 'us', 'italy', 'austria']
    X0, PIT, Y = 760, 410, 1500
    items = {}
    for i, k in enumerate(keys):
        items[k] = sc.add(flag_card(k, 380, seed=60 + i), at=(X0 + i * PIT, Y + (i % 2) * 22), rot=(-3, 2, -1.5, 2.5, -2, 1, -2.5, 2)[i],
                          t=t8 + 0.1 + i * 0.13, fall=0.35)
    sc.add(PH('ch07_allied_forces_march_tientsin_1900.jpg', (0.07, 0.10, 0.495, 0.80), 1050, seed=59, tone='sepia', damage=0.8),
           at=(1300, 820), rot=-2.5, t=-0.6)
    # the count, written in ink on the desk under the row
    wtext(sc, 2200, 860, lambda t: 'ABOUT ' + counter(t, t18, 0.8, 18000), 110, t18, family='Abril', color=CREAM)
    wtext(sc, 2210, 1010, 'SOLDIERS, EIGHT ARMIES', 52, t18 + 0.3, family='Plex', color='#d8cfbd')
    ux = X0 + 5 * PIT
    ring = sc.add(ink_card(hand_ring(470, 420, color=TEAL_HAND, lw=11, seed=4)), at=(ux, Y + 40), t=t_am)
    ring.write = 0.5
    tape_at(sc, 'ABOUT 2,500 AMERICANS', (ux - 40, Y + 400), t_am + 0.35, 56, seed=66, fill=TEAL)
    # the dotted line from the U.S. card off the bottom edge, and where it comes from
    dots = Image.new('L', (900, 60), 0)
    dd = ImageDraw.Draw(dots)
    for x in range(0, 880, 46):
        dd.rounded_rectangle([x, 20, x + 26, 34], radius=6, fill=255)
    rg = np.zeros((60, 900, 4), np.uint8)
    rg[..., :3] = TEAL_HAND
    rg[..., 3] = np.asarray(dots)
    ln = sc.add(ink_card(rg), at=(ux + 520, Y + 640), rot=28, t=t_ph)
    ln.write = 0.7
    ln.halo = True
    note(sc, 'from Manila', (ux - 40, Y + 600), t_ph + 0.2, size=72, write=0.5)   # finishing pass: 0.4 s sooner
    sc.dur = max(sc.dur, hold_for(t_ph + 0.7, 'from Manila'))
    sc.cam([(0, 2050, 1250, 3700), (t_am - 0.2, 2150, 1300, 3650), (t_ph + 0.3, 2450, 1420, 3300), (sc.dur, 2470, 1430, 3250)])
    credit(sc, 'ALLIED FORCES ON THE MARCH, TIEN-TSIN, 1900 (KEYSTONE STEREO, LOC) · FLAGS AS OF 1900', dur=t_ph - 0.8)
    st = [t8 + 1.3, t18 + 1.0, t_am + 0.9, t_ph + 1.3, sc.dur - 0.1]
    return sc, st, ['eight flags', 'ABOUT 18,000', 'the U.S.: ABOUT 2,500', 'from Manila', 'end hold']


# ================================================================ #53 ch 9: the indemnity
@piece
def ex_indemnity():
    """#53 ch 9 "In 1901, China had to pay ... more than the United States had paid for the whole Philippines." Silver
    sycee pile up row by row and the count runs to 450,000,000 TAELS; the TAELS tape defines the word; "1 for every
    person in China" in the teal hand; then two bars at one scale: the U.S. share, about $24 million (teal), against the
    $20 million paid for the Philippines in 1898 (coral). Hold on the comparison."""
    stem, a, b = slot('ch09_the_siege', 'In 1901, China had to pay', 'whole Philippines')
    sc = Scene('ex_indemnity', stem, a, b)
    Wd = sc.W()
    t01, t450, t_tael, t_one = Wd.at('In 1901'), Wd.at('four hundred and fifty'), Wd.at('taels'), Wd.at('about one for every')
    t_us, t_more, t_ph = Wd.at('The American share'), Wd.at('was more than'), Wd.at('whole Philippines')
    sc.add(tape_card('1901 · THE BOXER PROTOCOL', 56, seed=70), at=(1180, 560), rot=-2, t=t01 + 0.05, fall=0.25)
    for r in range(5):
        sc.add(sycee_row(5 - r // 2, 240, seed=71 + r), at=(1180 + (r % 2) * 60, 1650 - r * 120), rot=(r - 2) * 0.6,
               t=t450 + r * 0.3, fall=0.3, hop=0.4)
    wtext(sc, 600, 780, lambda t: counter(t, t450, 1.6, 450000000), 118, t450, family='Abril')
    tape_at(sc, 'TAELS', (900, 1980), t_tael + 0.05, 70, seed=72, sub='AN OLD CHINESE MEASURE OF SILVER')
    note(sc, '≈ 1 for every person in China', (2250, 1300), t_one + 0.1, size=60, write=1.0)
    # the comparison at one scale: 1 world px of height = $20,000
    BASE, SCL = 1900, 1 / 32000
    bar(sc, 2450, BASE, 300, 24440000 * SCL, t_us + 0.1, 0.9, TEAL)
    bar(sc, 3150, BASE, 300, 20000000 * SCL, t_more, 0.9, CORAL)
    wtext(sc, 2600, BASE - 24440000 * SCL - 130, 'ABOUT $24 MILLION', 62, t_us + 0.6, family='Abril', anchor='ma')
    wtext(sc, 2600, BASE + 30, 'U.S. SHARE, 1901', 46, t_us + 0.6, family='Plex', color='#d8cfbd', anchor='ma')
    wtext(sc, 3300, BASE - 20000000 * SCL - 130, '$20 MILLION', 62, t_more + 0.5, family='Abril', anchor='ma')
    wtext(sc, 3300, BASE + 30, 'PHILIPPINES, 1898', 46, t_more + 0.5, family='Plex', color='#d8cfbd', anchor='ma')
    sc.dur = max(sc.dur, hold_for(t_more + 1.0, 'ABOUT $24 MILLION THE U.S. SHARE, 1901 $20 MILLION THE PHILIPPINES, 1898', 2.5) - 1.5)
    sc.cam([(0, 1300, 1250, 3000), (t_tael + 0.3, 1350, 1500, 3200), (t_one + 1.2, 1500, 1550, 3500),
            (t_us - 0.3, 2850, 1500, 3100), (sc.dur, 2900, 1520, 3000)])
    credit(sc, 'BOXER PROTOCOL, SEPT. 7, 1901, ART. VI: 450,000,000 TAELS · U.S. SHARE $24,440,778.81', t0=t450, dur=sc.dur)
    st = [t01 + 0.8, t450 + 1.8, t_tael + 1.2, t_one + 1.6, t_us + 1.4, sc.dur - 0.1]
    return sc, st, ['1901', 'silver and the count', 'TAELS defined', '1 per person', 'U.S. share bar', 'the comparison']


# ================================================================ #55 ch 10: captured; Taft
@piece
def desk_captured_taft():
    """#55 ch 10 "Emilio Aguinaldo was captured in March of 1901 ... became governor of the islands." Aguinaldo's
    portrait (the #7 print, creased now) takes a CAPTURED stamp; the real New-York Tribune of March 29, 1901 lands on
    "swore loyalty"; then Taft at his desk in Manila slides over, strip WILLIAM HOWARD TAFT, teal "later: president",
    tape GOVERNOR, JULY 1901."""
    stem, a, b = slot('ch10_back_to_balangiga', 'Emilio Aguinaldo was captured', 'governor of the islands')
    sc = Scene('desk_captured_taft', stem, a, b)
    Wd = sc.W()
    t_cap, t_swore, t_july, t_taft, t_later, t_gov = (Wd.at('captured'), Wd.at('and swore'), Wd.at('That July'),
                                                       Wd.at('William Howard Taft'), Wd.at("who'd later"), Wd.at('became governor'))
    f, c = CROPS7['aguinaldo']
    PX, PY = 1250, 1250
    p = sc.add(photo(ARC(f), width=1050, crop=c, seed=81, tone='silver', damage=1.6), at=(PX, PY), rot=-3, t=-0.6)
    p.decal(stamp('CAPTURED', top='MARCH 23, 1901', bottom='PALANAN', size=104, rot=-9, seed=82), (40, 300), t=t_cap + 0.1)
    sc.shake.append((t_cap + 0.1, 7))
    sc.add(SH('ch10_ny_tribune_aguinaldo_captured_1901-03-29.jpg', (0.66, 0.068, 0.992, 0.152), 1250, seed=83, torn=True),
           at=(2350, 820), rot=2, t=t_swore - 0.2)
    tape_at(sc, 'SWORE LOYALTY, APRIL 1901', (2330, 1150), t_swore + 0.45, 52, seed=84)
    tx = sc.add(PH('ch06_taft_governor_at_desk_manila_c1901.jpg', (0.0, 0.05, 1.0, 0.95), 1500, seed=85, tone='sepia'),
                at=(2650, 1500), rot=1.5, t=t_july + 0.5, enter='slide', slide=(1800, 200), fall=0.7)
    tx.depth = 1.06
    tape_at(sc, 'WILLIAM HOWARD TAFT', (2500, 2010), t_taft + 0.1, 58, seed=86, sub='A JUDGE FROM OHIO')
    note(sc, 'later: president', (3200, 870), t_later + 0.1, size=72)
    tape_at(sc, 'GOVERNOR, JULY 1901', (3250, 1080), t_gov + 0.15, 58, seed=87, rot=2)
    sc.dur = max(sc.dur, hold_for(t_gov + 0.45, 'GOVERNOR, JULY 1901'))
    sc.cam([(0, PX + 80, PY + 40, 2700), (t_swore - 0.4, PX + 200, PY + 40, 2800), (t_swore + 0.6, 1850, 1100, 3300),
            (t_july + 0.3, 1950, 1150, 3300), (t_taft - 0.2, 2650, 1450, 3200), (sc.dur, 2700, 1420, 3150)])
    credit(sc, 'AGUINALDO, c. 1901 (BAIN, LOC) · NEW-YORK TRIBUNE, MARCH 29, 1901 (CHRONICLING AMERICA)', dur=t_july - 0.9)
    credit(sc, 'WILLIAM H. TAFT, GOVERNOR, AT HIS DESK IN MANILA, 1901-03 (LOC)', t0=t_july + 1.1, dur=sc.dur)
    st = [t_cap + 0.6, t_swore + 1.2, t_july + 1.3, t_taft + 1.0, t_later + 1.2, sc.dur - 0.1]
    return sc, st, ['CAPTURED stamp', 'the Tribune', 'Taft slides over', 'Taft strip', 'later: president', 'GOVERNOR, JULY 1901']


# ================================================================ #58 ch 11: Smith, Waller
@piece
def desk_smith_waller():
    """#58 ch 11 "The general sent to Samar after Balangiga, Jacob Smith, told a Marine officer, Major Littleton Waller,
    whom to kill ... in 1902 he testified to the answer." Smith's photograph, then Waller's beside it; on "in 1902 he
    testified" the real Minneapolis Journal column (April 28, 1902: "Smith's Trial ... Major Littleton W. T. Waller ...
    testified") lands over both, ready for #59. No music here."""
    stem, a, b = slot('ch11_the_howling_wilderness', 'The general sent to Samar', 'testified to the answer')
    sc = Scene('desk_smith_waller', stem, a, b, dark=0.12)
    Wd = sc.W()
    t_js, t_wal, t_1902 = Wd.at('Jacob Smith'), Wd.at('Major Littleton Waller'), Wd.at('in 1902')
    sc.add(tape_card('SAMAR, AFTER BALANGIGA', 54, seed=90), at=(1050, 640), rot=-2, t=0.3, fall=0.25)
    sc.add(PH('ch06_gen_jacob_h_smith_c1902.jpg', (0.05, 0.08, 0.95, 0.86), 1000, seed=91, tone='silver'), at=(1350, 1300),
           rot=-2.5, t=1.0)
    tape_at(sc, 'GEN. JACOB SMITH', (1300, 1980), t_js + 0.1, 58, seed=92)
    sc.add(PH('ch11_littleton_waller_portrait.jpg', (0.0, 0.03, 1.0, 0.62), 1000, seed=93, tone='silver'), at=(2500, 1250),
           rot=2.5, t=t_wal - 0.3)
    tape_at(sc, 'MAJ. LITTLETON WALLER', (2480, 1960), t_wal + 0.35, 58, seed=94, sub='U.S. MARINES · PHOTOGRAPHED LATER')
    sc.add(SH('ch11_minneapolis_journal_smith_order_1902-04-28.jpg', (0.428, 0.645, 0.558, 0.775), 860, seed=95, torn=True),
           at=(3420, 1250), rot=-1.5, t=t_1902 - 0.1)
    tape_at(sc, 'HIS TESTIMONY, 1902', (3420, 1960), t_1902 + 0.5, 56, seed=96)
    sc.dur = max(sc.dur, hold_for(t_1902 + 0.8, 'HIS TESTIMONY, 1902'))
    sc.cam([(0, 1350, 1300, 2900), (t_js + 0.5, 1350, 1350, 2900), (t_wal - 0.4, 1900, 1350, 3400),
            (t_1902 - 0.3, 2150, 1400, 3500), (t_1902 + 0.6, 2850, 1450, 3350), (sc.dur, 2880, 1460, 3250)])
    credit(sc, 'GEN. JACOB H. SMITH, c. 1902 (BAIN, LOC) · L. W. T. WALLER (NHHC NH 119391)', dur=t_1902 - 1.3)
    credit(sc, 'THE MINNEAPOLIS JOURNAL, APRIL 28, 1902 (CHRONICLING AMERICA)', t0=t_1902 + 0.5, dur=sc.dur)
    st = [0.8, t_js + 0.8, t_wal + 1.0, t_1902 + 0.8, sc.dur - 0.1]
    return sc, st, ['SAMAR', 'Smith', 'Waller', 'the Journal column', 'end hold']


# ================================================================ #67 ch 11: the toll
@piece
def ex_toll():
    """#67 ch 11 "More than four thousand two hundred American soldiers died ... about one in every forty people on the
    islands." Three rows of plain figures at one scale (each = 2,000 people), written onto the dark desk as said; the
    civilians' block runs far past the others; three tapes for the causes; then forty figures with one greyed. Source
    line, a 2 s hold, a dip to black (no logo)."""
    stem, a, b = slot('ch11_the_howling_wilderness', 'More than four thousand two hundred', 'on the islands')
    sc = Scene('ex_toll', stem, a, b, dark=0.42)
    sc.push = 0.025
    Wd = sc.W()
    t1, t2, t3 = Wd.at('More than four thousand'), Wd.at('More than twenty'), Wd.at('As many as')
    tv, th, td, t40 = Wd.at('violence'), Wd.at('hunger'), Wd.at('disease, about'), Wd.at('about one in every')
    tend = b - a
    sc.dur = tend + 2.0
    sc.cam([(0, 2200, 1300, 4000)])        # s = 0.48: 1 world px ~ 0.48 screen px
    S = 1920 / 4000
    def wx(x):                              # screen -> world (fixed camera; the push grows it gently)
        return 2200 + (x - 960) / S
    def wy(y):
        return 1300 + (y - 540) / S
    fig_t, fig_c, fig_p = pictogram(int(64 / S), hexrgb(TEAL)), pictogram(int(64 / S), hexrgb(CORAL)), \
        pictogram(int(52 / S), (240, 170, 160))
    def row(rgba, n, x0, y, pitch, t0, wr):
        """n figures (n may be fractional: the last one cut) as one ink strip written left to right"""
        fh, fw = rgba.shape[:2]
        full = int(math.ceil(n))
        strip = np.zeros((fh, int(pitch / S * full) + fw, 4), np.uint8)
        for i in range(full):
            x = int(i * pitch / S)
            part = rgba.copy()
            if i == full - 1 and n < full:
                part[:, int(fw * (n - i)):, 3] = 0
            strip[:, x:x + fw] = np.maximum(strip[:, x:x + fw], part)
        it = sc.add(ink_card(strip), at=(wx(x0) + strip.shape[1] / 2, wy(y) + fh / 2), t=t0)
        it.write = wr
        return it
    # labels (screen px), then the figures
    L = dict(family='Inter8', anchor='la')
    wtext(sc, wx(110), wy(108), 'MORE THAN 4,200 AMERICAN SOLDIERS', 40 / S, t1, color=TEAL, **L)
    row(fig_t, 2.1, 110, 160, 42, t1 + 0.3, 0.5)
    wtext(sc, wx(110), wy(262), 'MORE THAN 20,000 FILIPINO SOLDIERS', 40 / S, t2, color=CORAL, **L)
    row(fig_c, 10, 110, 314, 42, t2 + 0.3, 0.9)
    wtext(sc, wx(110), wy(416), 'AS MANY AS 200,000 FILIPINO CIVILIANS', 40 / S, t3, color='#f0aaa0', **L)
    for r in range(4):
        row(fig_p, 25, 110, 466 + r * 62, 34, t3 + 0.4 + r * 0.45, 0.8)
    wtext(sc, wx(1820), wy(60), 'EACH FIGURE = 2,000 PEOPLE', 30 / S, t1 + 0.6, family='Plex', color='#d8cfbd', anchor='ra')
    for i, (t, s) in enumerate(((tv, 'VIOLENCE'), (th, 'HUNGER'), (td, 'DISEASE'))):
        sc.add(tape_card(s, 55, seed=100 + i), at=(wx(1000 + i * 290), wy(300)), rot=(-2, 1.5, -1)[i],
               t=t + 0.05, fall=0.25)
    # one in forty: forty small figures, one greyed
    g40 = pictogram(int(46 / S), (226, 214, 196))
    gx = pictogram(int(46 / S), (70, 66, 60))
    strip = np.zeros((g40.shape[0], int(28 / S * 40) + g40.shape[1], 4), np.uint8)
    for i in range(40):
        x = int(i * 28 / S)
        strip[:, x:x + g40.shape[1]] = gx if i == 23 else g40
    it = sc.add(ink_card(strip), at=(wx(110) + strip.shape[1] / 2, wy(780) + g40.shape[0] / 2), t=t40 + 0.2)
    it.write = 0.9
    rg = sc.add(ink_card(hand_ring(int(70 / S), int(84 / S), color=TEAL_HAND, lw=12, seed=6)), at=(wx(110 + 23 * 28 + 12), wy(780 + 23)), t=t40 + 1.2)
    rg.write = 0.5
    wtext(sc, wx(1290), wy(778), 'ABOUT 1 IN 40', 44 / S, t40 + 1.1, family='Abril', color=CREAM, **{'anchor': 'la'})
    wtext(sc, wx(1290), wy(832), 'PEOPLE ON THE ISLANDS', 30 / S, t40 + 1.2, family='Plex', color='#d8cfbd', anchor='la')
    credit(sc, 'SOURCE: U.S. DEPARTMENT OF STATE, OFFICE OF THE HISTORIAN', t0=0.8, dur=sc.dur)

    def dip(fr, t, cam):                    # the dip to black over the last 0.8 s
        k = clamp((t - (sc.dur - 0.8)) / 0.8)
        if k > 0:
            fr *= 1 - k
    sc.overlays.append(dip)
    reads = [(t1, 'MORE THAN 4,200 AMERICAN SOLDIERS'), (t40 + 1.1, 'ABOUT 1 IN 40 PEOPLE ON THE ISLANDS')]
    sc.dur = max(sc.dur, max(hold_for(t, s) for t, s in reads) + 0.8)
    st = [t1 + 1.2, t2 + 1.5, t3 + 2.4, td + 0.8, t40 + 2.0, sc.dur - 1.2]
    return sc, st, ['4,200', '20,000', '200,000', 'the causes', '1 in 40', 'the hold before the dip']


# ================================================================ #69 ch 12: the Liberty Bell
@piece
def desk_liberty_bell():
    """#69 ch 12 "One was the State House bell, which says, 'Proclaim LIBERTY ...' Abolitionists later named it the
    Liberty Bell." The real 1904 photograph of the bell; the camera slides along the inscription band as the line is
    read (the words set in IM Fell under it, catching light), the tape THE LIBERTY BELL on "named it", then the camera
    tilts down the crack (TRANSITIONS #5: crack.py takes over on its last frame)."""
    stem, a, b = slot('ch12_he_has_we_have', 'One was the State House bell', 'the Liberty Bell')
    sc = Scene('desk_liberty_bell', stem, a, b)
    Wd = sc.W()
    t_sh, t_pr, t_end_q, t_ab, t_lb = (Wd.at('State House bell'), Wd.at('Proclaim LIBERTY'), Wd.end('Inhabitants thereof'),
                                       Wd.at('Abolitionists'), Wd.at('the Liberty Bell'))
    BX, BY, BW = 2200, 1300, 2300          # the print: 2300 world px wide
    sc.add(PH('ch12_old_liberty_bell_1904.jpg', (0.03, 0.06, 0.97, 0.90), BW, seed=120, tone='silver'), at=(BX, BY), rot=-0.8, t=-0.6)
    tape_at(sc, 'THE STATE HOUSE BELL, PHILADELPHIA', (1450, 360), t_sh + 0.1, 54, seed=121)
    words = [(w['w'], w['s'] - a) for w in Words3(stem).w if a + t_pr - 0.05 <= w['s'] <= a + t_end_q]
    words[0] = ('“' + words[0][0].lstrip('"“”'), words[0][1])
    words[-1] = (words[-1][0].rstrip('"“”') + '”', words[-1][1])
    quote_overlay(sc, 300, 780, words, size=58, width=1340, family='Fell', color=CREAM, quotes=False,
                  op_fn=lambda t: 1 - clamp((t - t_ab + 0.1) / 0.4))
    tape_at(sc, 'THE LIBERTY BELL', (BX - 950, BY + 420), t_ab + 0.05, 66, seed=122, sub='NAMED BY ABOLITIONISTS, 1835')
    # the band runs across the bell's shoulder at about 37-45% of the print's height
    pw = BW
    ph_ = pw * (0.84 * 1536) / (0.94 * 1211)
    band_y = BY - ph_ / 2 + ph_ * 0.42
    crack = (BX - pw / 2 + pw * 0.33, BY - ph_ / 2 + ph_ * 0.72)
    # finishing pass: the tape lands on "Abolitionists" (was +0.3), so the read ends 0.25 s sooner; the 0.6 s tilt stays
    sc.dur = max(sc.dur, hold_for(t_ab + 0.3, 'THE LIBERTY BELL NAMED BY ABOLITIONISTS, 1835') + 0.6)
    sc.cam([(0, BX, BY, 3900), (t_pr - 0.4, BX - 420, band_y + 120, 2500), (t_end_q, BX + 520, band_y + 140, 2500),
            (t_ab - 0.2, BX - 60, BY + 260, 3300), (sc.dur - 1.0, crack[0] + 120, crack[1] - 40, 2700),
            (sc.dur, crack[0] + 40, crack[1] + 60, 1900)])
    credit(sc, 'OLD LIBERTY BELL, 1904 (LOC) · THE INSCRIPTION AS CAST', t0=0.6, dur=t_ab)
    st = [0.5, t_pr + 0.8, t_end_q - 0.3, t_ab + 1.2, sc.dur - 1.0, sc.dur - 0.05]
    return sc, st, ['the State House bell', 'Proclaim LIBERTY', 'the band, end of the line', 'THE LIBERTY BELL tape',
                    'tilt to the crack', 'last frame (crack.py)']


# ================================================================ #72 ch 13: "Over"
@piece
def desk_over():
    """#72 ch 13 "On July 4th, 1902, President Theodore Roosevelt declared the war over. In the south, Muslim Filipinos,
    whom the Spanish had called Moros, kept fighting for years." The real New-York Tribune of July 4, 1902 (PEACE IN
    PHILIPPINES); Roosevelt's photograph; the proclamation's words on a typed slip with "at an end" in coral; then a map
    card with the south in coral and the proclamation's own exception on tape."""
    stem, a, b = slot('ch13_over', 'On July 4th', 'fighting for years')
    sc = Scene('desk_over', stem, a, b)
    Wd = sc.W()
    t_tr, t_dec, t_south, t_moros = Wd.at('President Theodore Roosevelt'), Wd.at('declared the war'), Wd.at('In the south'), Wd.at('Moros')
    sc.add(SH('ch13_ny_tribune_philippine_proclamation_1902-07-04.jpg', (0.0, 0.0, 1.0, 0.42), 1900, seed=130), at=(1700, 1150),
           rot=-1.2, t=-0.6)
    sc.add(PH('ch13_theodore_roosevelt_1902.jpg', (0.2, 0.12, 0.8, 0.6), 820, seed=131, tone='sepia'), at=(620, 1500),
           rot=-4, t=t_tr - 0.35)
    tape_at(sc, 'PRESIDENT THEODORE ROOSEVELT', (700, 2080), t_tr + 0.4, 48, seed=132)
    slip = typed_slip(['“...the insurrection ...', [('is now ', (44, 36, 30)), ('at an end', INK_CORAL), ('.”', (44, 36, 30))],
                       'PROCLAMATION, JULY 4, 1902'], width=1100, size=60, seed=133)
    sc.add(slip, at=(2450, 1900), rot=2, t=t_dec - 0.05)
    sc.add(ph_south_card(820, seed=134), at=(3650, 1250), rot=3, t=t_south - 0.2, enter='slide', slide=(1200, -200), fall=0.6)
    tape_at(sc, 'EXCEPT THE MORO SOUTH', (3600, 2020), t_south + 0.55, 54, seed=135, sub='THE PROCLAMATION’S OWN WORDS')
    sc.dur = max(sc.dur, hold_for(t_south + 0.85, 'EXCEPT THE MORO SOUTH THE PROCLAMATION’S OWN WORDS') - 0.5)
    sc.cam([(0, 2250, 700, 2600), (t_tr - 0.5, 2000, 900, 3000), (t_tr + 0.6, 1500, 1350, 3600),
            (t_dec + 0.2, 1900, 1650, 3300), (t_south - 0.1, 2950, 1550, 3300), (sc.dur, 3050, 1570, 3150)])
    credit(sc, 'NEW-YORK TRIBUNE, JULY 4, 1902 (CHRONICLING AMERICA) · T. ROOSEVELT, 1902 (F. B. JOHNSTON, LOC)', dur=t_south - 1.5)
    credit(sc, 'PROCLAMATION 483, JULY 4, 1902 · MAP: NATURAL EARTH', t0=t_south + 0.3, dur=sc.dur)
    st = [0.6, t_tr + 0.9, t_dec + 1.0, t_south + 0.6, t_moros + 0.8, sc.dur - 0.1]
    return sc, st, ['the Tribune', 'Roosevelt', '"at an end"', 'the south', 'EXCEPT THE MORO SOUTH', 'end hold']


# ================================================================ #73 ch 13: chosen in Washington
def seal_card(path, size=560, seed=1):
    """a real engraved seal (a grey+alpha scan) printed in dark ink on a square of card stock"""
    im = Image.open(path).convert('LA')
    pad = int(size * 0.09)
    s = size - 2 * pad
    g = np.asarray(im.resize((s, s), Image.LANCZOS)).astype(np.float32) / 255
    ink = (1 - g[..., 0]) * g[..., 1]                         # dark, opaque lines = ink
    rgb = texture('tex_card_stock.jpg', size, size, seed=seed) * np.array([1.0, 0.98, 0.94], np.float32)
    m = np.zeros((size, size), np.float32)
    m[pad:pad + s, pad:pad + s] = ink
    m *= np.clip(0.8 + 0.4 * _noise(size, size, seed, 1.0), 0, 1)
    rgb = rgb * (1 - m[..., None] * 0.9) + np.array([38, 32, 30], np.float32) * m[..., None] * 0.9
    return _card_from(rgb, seed, curl=0.15, damage=0.4, creases=(0, 1))


@piece
def desk_washington():
    """#73 ch 13 "The Philippines now had a government chosen in Washington." The real photograph of the Second
    Philippine Commission at its table (Taft presiding, appointed by the President) drops; tape APPOINTED IN
    WASHINGTON."""
    stem, a, b = slot('ch13_over', 'The Philippines now had', 'in Washington')
    sc = Scene('desk_washington', stem, a, b)
    Wd = sc.W()
    t_gov = Wd.at('a government')
    sc.add(PH('ch10_second_philippine_commission_taft_1900.jpg', (0.0, 0.18, 1.0, 0.98), 1700, seed=140, tone='silver'),
           at=(2100, 1200), rot=-1.5, t=-0.1, fall=0.45)
    # finishing pass: the real seal of the U.S. government of the islands (Melecio Figueroa's 1903 engraving), printed on card
    sc.add(seal_card(ARC('ch13_seal_government_philippine_islands_1903.png'), 560, seed=142), at=(3220, 1150), rot=4,
           t=t_gov - 0.1, fall=0.3)
    tape_at(sc, 'APPOINTED IN WASHINGTON', (2150, 1850), t_gov + 0.2, 62, seed=141, sub='THE PHILIPPINE COMMISSION, TAFT PRESIDING')
    sc.dur = max(sc.dur, hold_for(t_gov + 0.5, 'APPOINTED IN WASHINGTON') + 0.3)
    sc.cam([(0, 2100, 1280, 3200), (sc.dur, 2120, 1380, 2950)])
    credit(sc, 'THE SECOND PHILIPPINE COMMISSION, 1900 (LOC) · SEAL OF THE GOVERNMENT OF THE PHILIPPINE ISLANDS, 1903', t0=0.4,
           dur=sc.dur)
    st = [0.6, t_gov + 0.9, sc.dur - 0.1]
    return sc, st, ['the Commission', 'APPOINTED IN WASHINGTON', 'end hold']


# ================================================================ #75 ch 14: the bells (the quiet chapter)
@piece
def desk_bells():
    """#75 ch 14, the whole chapter on one slow camera path, three stops, rack focus between, no humour.
    Stop 1: the North American Review page "By a Filipino" (underlined), the two quoted lines set beside it as read.
    Stop 2: the Wyoming postcard (c. 1910) and a typed card: where the bells were. Stop 3: three typed slips of the
    defense bills stamped BLOCKED, the FY2018 slip with a teal tick and the F. E. Warren photo (Nov 2018), then the three
    bells together in Manila (Dec 11, 2018). Hold 2 s, dip to black."""
    stem, a, b = slot('ch14_the_bells', 'In 1899, a representative', 'smallest one rang')
    sc = Scene('desk_bells', stem, a, b, dark=0.1)
    sc.push = 0.02
    Wd = sc.W()
    W0 = Words3(stem)
    t_nar, t_sig, t_q1, t_q1e, t_q2, t_q2e = (Wd.at('North American Review'), Wd.at('signed only'), Wd.at('Give us the chance'),
                                              Wd.end('autocratic methods'), Wd.at('Be convinced'), Wd.end('for the Filipinos'))
    t_s2, t_wy, t_sk, t_s3 = Wd.at('The bells of Balangiga'), Wd.at('two in Wyoming'), Wd.at('one in South Korea'), Wd.at('For decades')
    t_vet, t_blk, t_3, t_18, t_dec, t_home, t_rang = (Wd.at("American veterans'"), Wd.at('Congress blocked'), Wd.at('three times'),
                                                      Wd.at('In 2018'), Wd.at('On December 15th'), Wd.at('came home'),
                                                      Wd.at('the smallest one'))
    sc.dur = (b - a) + 2.0
    # stop 1: the page, left; the quotes set on the frame at right
    page = sc.add(SH('ch09_nar_aguinaldos_case_sept1899.jpg', (0.02, 0.18, 0.93, 0.86), 1350, seed=150,
                     tex='tex_card_stock.jpg', mult=0.95), at=(1000, 1250), rot=-1.5, t=-0.6)
    # "BY A FILIPINO." sits at about 49% across, 9% down this crop: underline it in teal on "signed only"
    ul = text_img('______________', 70, 'Pen', INK_TEAL)
    page.decal(ul, (-25, -int(page.card.h * 0.5) + int(page.card.h * 0.105)), t=t_sig + 0.2, write=0.6)
    tape_at(sc, 'THE NORTH AMERICAN REVIEW, SEPT. 1899', (1050, 380), t_nar + 0.1, 52, seed=151)
    wfa = note(sc, 'written for Aguinaldo', (2100, 1750), Wd.at('a representative') + 0.2, size=64)

    def words_between(t0, t1):
        ws = [(w['w'], w['s'] - a) for w in W0.w if a + t0 - 0.05 <= w['s'] <= a + t1]
        ws[0] = ('“' + ws[0][0].lstrip('"“”'), ws[0][1])
        ws[-1] = (ws[-1][0].rstrip('"“”') + '”', ws[-1][1])
        return ws
    op1 = lambda t: 1 - clamp((t - (t_s2 + 0.2)) / 0.6)
    quote_overlay(sc, 1000, 250, words_between(t_q1, t_q1e), size=48, width=820, family='Fell', op_fn=op1, quotes=False)
    quote_overlay(sc, 1000, 680, words_between(t_q2, t_q2e), size=48, width=820, family='Fell', op_fn=op1,
                  mark={3, 4, 5}, quotes=False)
    # stop 2: Wyoming. The page racks out of focus and dims as the camera leaves it
    page.blur = lambda t: 6 * clamp((t - t_s2) / 0.8)
    page.dim = lambda t: 0.35 * clamp((t - t_s2) / 0.8)
    pc = sc.add(PH('ch14_fe_warren_bells_c1910.jpg', (0.0, 0.07, 1.0, 1.0), 1250, seed=152, tone='sepia', damage=1.2),
                at=(2300, 950), rot=2, t=t_s2 - 0.3)
    tape_at(sc, 'FORT D. A. RUSSELL, WYOMING, c. 1910', (2300, 1470), t_s2 + 0.5, 46, seed=153)
    card = typed_slip(['WHERE THE BELLS WERE', '2 · CHEYENNE, WYOMING', '1 · SOUTH KOREA'], width=1000, size=54, seed=154)
    cd = sc.add(card, at=(2250, 1900), rot=-2, t=t_wy - 0.25)
    wfa.fade_out = t_wy - 0.25 + 0.3      # finishing pass (CLEANUP 1): the note fades as the Wyoming card lands on it
    # stop 3: the bills, in a row along the top; then 2018
    for it in (pc, cd):
        it.blur = lambda t: 5 * clamp((t - t_blk + 0.4) / 0.8)
        it.dim = lambda t: 0.3 * clamp((t - t_blk + 0.4) / 0.8)
    yrs = ['2000', '2006', '2013']
    for i, y in enumerate(yrs):
        s = typed_slip(['NATIONAL DEFENSE', 'AUTHORIZATION ACT', f'FISCAL YEAR {y}', ' '], width=680, size=48, seed=160 + i)
        ti = t_blk - 0.1 + i * 0.45
        it = sc.add(s, at=((2650, 3330, 3980)[i], (900, 830, 940)[i]), rot=(-3, 2, -1)[i], t=ti, fall=0.35)
        it.decal(stamp('BLOCKED', size=84, rot=-12 + i * 5, seed=165 + i), (30, 70), t=t_3 + i * 0.25)
        sc.shake.append((t_3 + i * 0.25, 4))
    s18 = typed_slip(['NATIONAL DEFENSE', 'AUTHORIZATION ACT', 'FISCAL YEAR 2018', ' '], width=680, size=48, seed=170)
    sl = sc.add(s18, at=(3900, 1500), rot=2.5, t=t_18 - 0.1)
    sl.decal(text_img('✓ allowed', 100, 'Pen', INK_TEAL, rot=-4), (40, 110), t=Wd.at('allowed it'), write=0.6)
    sc.add(PH('ch14_balangiga_bells_fe_warren_2018.jpg', (0.0, 0.2, 1.0, 0.98), 760, seed=171, tone='color', damage=0.4),
           at=(2950, 1650), rot=-3, t=t_18 + 0.5)
    vil = sc.add(PH('ch14_balangiga_bells_villamor_ceremony_2018.jpg', (0.0, 0.08, 1.0, 1.0), 1700, seed=172, tone='color',
                    damage=0.3), at=(3250, 1450), rot=-1, t=t_home - 0.5, fall=0.6)
    vil.depth = 1.1
    tape_at(sc, 'ALL THREE BELLS, MANILA, DEC. 11, 2018', (3250, 1960), t_home + 0.3, 50, seed=173)

    def dip(fr, t, cam):
        k = clamp((t - (sc.dur - 0.8)) / 0.8)
        if k > 0:
            fr *= 1 - k
    sc.overlays.append(dip)
    sc.cam([(0, 1250, 1250, 3400), (t_nar - 0.3, 1200, 1050, 3100), (t_q1 - 0.5, 1500, 1150, 3500),
            (t_q2e + 0.2, 1550, 1180, 3350), (t_s2 + 0.3, 2350, 1400, 2900), (t_s3 - 0.2, 2400, 1450, 3000),
            (t_vet, 2600, 1300, 3200), (t_blk + 0.2, 3250, 1100, 2300), (t_18 + 0.2, 3150, 1350, 2600),
            (t_home - 0.4, 3150, 1350, 2600), (t_home + 0.5, 3250, 1550, 2300), (sc.dur, 3250, 1560, 2200)])
    credit(sc, 'NORTH AMERICAN REVIEW, SEPT. 1899, P. 425 (INTERNET ARCHIVE) · QUOTES PP. 427, 432', t0=1.0, dur=t_s2 - 1.6)
    credit(sc, 'POSTCARD, FT. D. A. RUSSELL, WYO., c. 1910 (WIKIMEDIA COMMONS)', t0=t_s2 + 0.6, dur=t_blk - t_s2 - 1.2)
    credit(sc, 'NDAA FY2000, FY2006, FY2013, FY2018 (CONGRESS.GOV) · F. E. WARREN AFB, NOV. 2018 (U.S. EMBASSY MANILA)',
           t0=t_blk, dur=t_home - t_blk - 0.6)
    credit(sc, 'THE BELLS AT VILLAMOR AIR BASE, MANILA, DEC. 11, 2018 (U.S. EMBASSY MANILA)', t0=t_home + 0.1, dur=sc.dur)
    st = [t_nar + 1.0, t_q1 + 4.0, t_q2e + 0.3, t_sk + 1.0, t_3 + 1.2, t_18 + 1.5, t_home + 1.5, sc.dur - 1.0]
    return sc, st, ['the NAR page', 'the first quote', 'both quotes', 'Wyoming / South Korea', 'BLOCKED x3', 'FY2018 allowed',
                    'all three bells', 'hold before the dip']


# ================================================================ #77 ch 15: the closed door
@piece
def desk_closed_door():
    """#77 ch 15 "John Hay asked the world to keep China's door open, but America kept its own door shut ... Wu Tingfang,
    had written about that door." Puck's "As to China" (the door held open) lands; the paper door card beside it swings
    shut (Puck's stays open); the real Chinese Exclusion Act, p. 1 (1882), RENEWED 1902 and applied to the islands;
    Wu Tingfang's photograph and strip."""
    stem, a, b = slot('ch15_back_to_the_question', 'John Hay asked the world', 'about that door')
    sc = Scene('desk_closed_door', stem, a, b)
    Wd = sc.W()
    t_keep, t_but, t_shut, t_1902, t_ren, t_cea = (Wd.at("keep China's door"), Wd.at('but America'), Wd.at('shut'), Wd.at('In 1902'),
                                                   Wd.at('renewed'), Wd.at('Chinese Exclusion Act'))
    t_ban, t_app, t_min, t_wu = Wd.at('which banned'), Wd.at('and applied it'), Wd.at("China's minister"), Wd.at('Wu Tingfang')
    sc.add(PH('ch03_puck_as_to_china_open_door_1902.jpg', (0.02, 0.0, 0.99, 0.97), 1000, seed=180, tone='color', border=0.02),
           at=(900, 1250), rot=-2, t=-0.5)
    tape_at(sc, 'PUCK, 1902: THE OPEN DOOR', (950, 1800), t_keep + 0.1, 52, seed=181)
    door = DoorCard(640, seed=182, t_shut=t_shut - 0.45, d=0.6)
    sc.add(door, at=(1900, 1300), rot=1.5, t=t_but - 0.4)
    tape_at(sc, 'AMERICA’S OWN DOOR', (1900, 1830), t_but + 0.35, 52, seed=183, rot=2)
    sc.shake.append((t_shut + 0.15, 4))
    act = sc.add(SH('ch10_chinese_exclusion_act_page1_1882.jpg', (0.02, 0.0, 0.97, 0.9), 1150, seed=184, tex='tex_ledger.jpg',
                    mult=0.95), at=(2950, 1250), rot=-1.5, t=t_1902 - 0.1)
    act.decal(stamp('RENEWED', top='1902', size=110, rot=-10, seed=185), (40, -120), t=t_ren + 0.1)
    sc.shake.append((t_ren + 0.1, 6))
    tape_at(sc, 'CHINESE EXCLUSION ACT, 1882', (2950, 640), t_cea + 0.1, 52, seed=186)
    note(sc, 'no Chinese workers', (3000, 1560), t_ban + 0.15, size=66)
    tape_at(sc, 'AND IN THE PHILIPPINES TOO', (2950, 1740), t_app + 0.3, 52, seed=187, fill=CORAL)
    sc.add(PH('ch10_wu_tingfang_washington_1900.jpg', (0.12, 0.0, 0.88, 0.62), 1050, seed=188, tone='silver'),
           at=(3700, 1150), rot=2.5, t=t_min - 0.3)
    # finishing pass: the real page he wrote ("Her door is wide open ... slammed"), NAR July 1900, p. 9
    sc.add(SH('ch15_nar_wu_mutual_helpfulness_p9_jul1900.jpg', None, 860, seed=190, tex='tex_card_stock.jpg', mult=0.95),
           at=(2780, 1330), rot=-2.5, t=t_wu + 0.25)
    tape_at(sc, 'WU TINGFANG', (3650, 1690), t_wu + 0.1, 62, seed=189, sub='CHINA’S MINISTER IN WASHINGTON')
    sc.dur = max(sc.dur, hold_for(t_wu + 0.4, 'WU TINGFANG CHINA’S MINISTER IN WASHINGTON') - 0.5)
    sc.cam([(0, 1100, 1250, 2900), (t_but - 0.3, 1350, 1300, 3200), (t_shut + 0.5, 1500, 1300, 3200),
            (t_1902 + 0.1, 2700, 1300, 3300), (t_app - 0.2, 2850, 1500, 3400), (t_min - 0.4, 3500, 1300, 3000),
            (t_wu + 0.2, 3300, 1320, 2600), (sc.dur, 3200, 1350, 2400)])
    credit(sc, 'J. S. PUGHE, “AS TO CHINA”, PUCK, MARCH 12, 1902 (LOC)', t0=0.5, dur=t_1902 - 0.4)
    credit(sc, 'AN ACT ... RELATING TO CHINESE, MAY 6, 1882, P. 1 (NATIONAL ARCHIVES) · RENEWED, 32 STAT. 176 (1902)',
           t0=t_1902 + 0.4, dur=t_min - t_1902 - 0.6)
    credit(sc, 'WU TINGFANG, c. 1900 (F. B. JOHNSTON, LOC) · NORTH AMERICAN REVIEW, JULY 1900, P. 9 (INTERNET ARCHIVE)',
           t0=t_min + 0.4, dur=sc.dur)
    st = [t_keep + 0.8, t_but + 0.6, t_shut + 0.6, t_ren + 0.6, t_app + 1.0, t_wu + 1.0, sc.dur - 0.1]
    return sc, st, ['Puck: the open door', 'the door card', 'shut', 'RENEWED 1902', 'in the Philippines too', 'Wu Tingfang',
                    'end hold']


# ================================================================ #81 ch 15: July 4, 1946
@piece
def desk_1946():
    """#81 ch 15 "The Philippines became independent on July 4th, 1946, America's birthday." (No PD photograph of the
    ceremony is in hand yet.) A calendar leaf JULY 4 / 1946 drops; on "independent" a coral stamp; the teal hand
    "America's birthday" on "July 4th"."""
    stem, a, b = slot('ch15_back_to_the_question', 'The Philippines became independent', "America's birthday")
    sc = Scene('desk_1946', stem, a, b)
    Wd = sc.W()
    t_ind, t_j4 = Wd.at('independent'), Wd.at('July 4th')
    # finishing pass: the real photograph of the flags changing at the ceremony, Manila, July 4, 1946
    sc.add(PH('ch15_philippine_independence_flag_july4_1946.jpg', (0.0, 0.0, 1.0, 1.0), 900, seed=192, tone='silver'),
           at=(1000, 1250), rot=-2.5, t=-0.5)
    cal = sc.add(calendar_leaf('JULY', '4', '1946', 'THURSDAY'), at=(2000, 1250), rot=-3, t=-0.2, fall=0.4)
    cal.decal(stamp('INDEPENDENT', top='THE PHILIPPINES', size=78, rot=-14, seed=191), (40, 170), t=t_ind + 0.05)
    sc.shake.append((t_ind + 0.05, 6))
    note(sc, '= America’s birthday', (2060, 1930), t_j4 + 0.4, size=78, write=0.7)
    sc.dur = max(sc.dur, hold_for(t_j4 + 1.1, '= America’s birthday'))
    sc.cam([(0, 1600, 1280, 3000), (t_j4, 1950, 1320, 3350), (sc.dur, 2000, 1330, 3300)])
    credit(sc, 'THE FLAGS CHANGE, INDEPENDENCE DAY, MANILA, JULY 4, 1946 (PHILIPPINE PRESIDENTIAL MUSEUM & LIBRARY)', t0=0.4,
           dur=sc.dur)
    st = [0.5, t_ind + 0.5, t_j4 + 1.3, sc.dur - 0.1]
    return sc, st, ['the leaf', 'INDEPENDENT', 'America’s birthday', 'end hold']


# ================================================================ #83 ch 15: Taft goes home
@piece
def desk_taft_president():
    """#83 ch 15 "William Howard Taft went home to run the War Department, and then the country." The ch 10 Taft print
    and two tapes: SECRETARY OF WAR, 1904 and PRESIDENT, 1909. (His 1909 portrait is still to find.)"""
    stem, a, b = slot('ch15_back_to_the_question', 'William Howard Taft went', 'then the country')
    sc = Scene('desk_taft_president', stem, a, b)
    Wd = sc.W()
    t_home, t_war, t_then = Wd.at('went home'), Wd.at('War Department'), Wd.at('and then')
    sc.add(PH('ch06_taft_governor_at_desk_manila_c1901.jpg', (0.0, 0.05, 1.0, 0.95), 1500, seed=200, tone='sepia'),
           at=(1900, 1250), rot=-1.5, t=-0.6)
    tape_at(sc, 'SECRETARY OF WAR, 1904', (1900, 560), t_home + 0.3, 60, seed=201, rot=2)
    # finishing pass: his real presidential portrait (LoC, March 1909) slides over on "and then the country"
    sc.add(PH('ch15_taft_president_1909.jpg', (0.0, 0.0, 1.0, 0.9), 820, seed=203, tone='silver'), at=(3150, 1130), rot=2.5,
           t=t_then - 0.35)
    tape_at(sc, 'PRESIDENT, 1909', (3150, 1790), t_then + 0.05, 72, seed=202, rot=-1.5)
    sc.dur = max(sc.dur, hold_for(t_then + 0.35, 'PRESIDENT, 1909'))
    sc.cam([(0, 2000, 1250, 3300), (t_war, 2300, 1200, 3200), (sc.dur, 2420, 1220, 3000)])
    credit(sc, 'WILLIAM H. TAFT AT HIS DESK IN MANILA, 1901-03 (LOC)', t0=0.4, dur=t_then - 0.5)
    credit(sc, 'PRESIDENT WILLIAM H. TAFT, MARCH 1909 (LOC)', t0=t_then + 0.3, dur=sc.dur)
    st = [0.5, t_home + 1.0, t_then + 0.8, sc.dur - 0.1]
    return sc, st, ['the Taft print', 'SECRETARY OF WAR, 1904', 'PRESIDENT, 1909', 'end hold']


# ---------------------------------------------------------------- render, verify, clean up
def ffprobe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate:format=duration',
                        '-of', 'json', path], capture_output=True, text=True, check=True)
    return json.loads(r.stdout)


def run(name, stills=False):
    sc, st, labels = PIECES[name]()
    sc.out = out_dir(sc.name)
    if stills:
        return sc.render(stills=st, still_only=True)
    t0 = time.time()
    log = []
    out = sc.render(stills=st, log=log)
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
    open(os.path.join(EP3, 'build', 'logs', 'b2_render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    for n in (args or list(PIECES)):
        if '--stills' in sys.argv:
            print(run(n, stills=True))
        else:
            run(n)
