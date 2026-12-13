"""Ep 4 desk kit (owner B, Dec 4, 2026): Ep 3's raster desk kit (ep3/tools/desk_kit.py, the v2 look) pointed at Ep 4
without editing any Ep 3 file. Shared by desk_ep4.py, terms_ep4.py, docs_ep4.py (and the comic for its fonts/run helper).

  from desk_kit4 import *
  ground('orange')                      grid paper for this piece: 'orange' (ch 2-7), 'black' (ch 8-10), 'quiet'
                                        (ch 11: black, darker), 'teal' (ch 12); 'wood-orange' etc. for real papers
  sc = Scene('desk_x', *slot4('ch04', 'Theodore Roosevelt became', 'on horseback'))
  person('roosevelt', width=900)        the pv4_cut halftone (ep4/img/portraits/<name>_ht.png), else a halftone
                                        placeholder cut from the real archival photo (PEOPLE below)
  finish(sc, stills, labels, kind)      render -> C:/15minhistory_renders/ep4/renders/2d/<kind>/<name>.mp4 + stills +
                                        <name>_contact.jpg, ffprobe check, a line in build/logs/b_render_log.txt

What changes from Ep 3 (all done here at import, by monkeypatching desk_kit):
  * ex_style3 -> ex_style4 (agent A): Words4 (real words.json per chapter, else the SCRIPT.md estimate), out_dir() on
    C:/15minhistory_renders/ep4, no_d()
  * desk_kit.BUILD -> ep4/build/desk_kit; 24 fps (v2)
  * no narration recorded yet: render() lays a silent track of the right length (desk_kit.wav3 -> silent WAV)
  * desk_kit.tabletop -> pv2_grid grid paper (per act), or the wood with the act's wash for real documents

Timing: never typed; every time comes from Words4 (W.at / W.end). While a chapter is estimated the piece prints EST.
"""
import os, sys, math, json, subprocess, time, wave, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ex_style4                                   # noqa: E402  (puts ep4/tools, ep3/tools, ep2, ep1 on sys.path)
sys.modules['ex_style3'] = ex_style4               # Ep 3's desk kit imports ex_style3: it gets Ep 4's rules
from ex_style4 import (Words4, slot4, read_time, out_dir, no_d, portrait, contact_sheet, is_estimated, duration,  # noqa
                       EP4, BUILD as BUILD4, ARC4, ARC3, TEAL, CORAL, ORANGE, CREAM, INK, BLACK, GREY, CORAL_L)
import numpy as np                                  # noqa: E402
import cv2                                          # noqa: E402
from PIL import Image, ImageDraw, ImageFont, ImageFilter   # noqa: E402

import desk_kit as _dk                              # noqa: E402  (ep3/tools/desk_kit.py, not edited)
_dk.BUILD = os.path.join(BUILD4, 'desk_kit')
os.makedirs(_dk.BUILD, exist_ok=True)
_dk.FPS = 24
FPS = 24
import desk_ep3                                     # noqa: E402
import desk_b2                                      # noqa: E402
import pv2_grid                                     # noqa: E402
from desk_kit import (Scene, Card, photo, sheet, stamp, text_img, tape_card, ink_card, texture, font, hexrgb, clamp,  # noqa
                      ease, ease_out, screen_text, hand_ring, quote_overlay, W, H, WW, WH, INK_CORAL, INK_TEAL,
                      TEAL_HAND, _wear, _noise, _blend)
from desk_ep3 import credit, note, hand, INK_DARK   # noqa: E402,F401
from desk_b2 import (typed_slip, flag_card, _flag, wtext, counter, bar, tape_at, hold_for, calendar_leaf,  # noqa: E402,F401
                     _card_from, to_screen)

LOG = os.path.join(BUILD4, 'logs', 'b_render_log.txt')
INK_BLUE = (40, 52, 92)
CORAL_RGB, TEAL_RGB, ORANGE_RGB = hexrgb(CORAL), hexrgb(TEAL), hexrgb(ORANGE)
PAPER = np.array([238, 230, 210], np.float32)


# ---------------------------------------------------------------- silent track while the narration isn't recorded
def _wav_or_silent(stem):
    p = ex_style4.wav(stem)
    if p:
        return p
    d = duration(stem) + 30.0
    sp = os.path.join(_dk.BUILD, f'silent_{int(d)}.wav')
    if not os.path.exists(sp):
        with wave.open(sp, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000)
            w.writeframes(b'\0' * int(d * 48000) * 4)
    return sp


_dk.wav3 = _wav_or_silent

_SH = np.array([0.90, 0.93, 0.95], np.float32)


def _mul(self, fr, img, src, dst, op):
    """shadow multiply (Ep 3's had a [1, .985, .97] tint across the whole warped box even where the shadow is zero:
    invisible on dark desks, a visible warm rectangle on cream cards; fixed here, same look where there IS shadow)"""
    Hm = cv2.getPerspectiveTransform(src, dst)
    x0, y0, x1, y1 = _dk._bbox(dst)
    if x1 <= x0 or y1 <= y0:
        return
    T = np.float64([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]]) @ Hm
    a = cv2.warpPerspective(img, T, (x1 - x0, y1 - y0))
    fr[y0:y1, x0:x1] *= 1 - (a * op)[..., None] * _SH


_dk.Scene._mul = _mul


# ---------------------------------------------------------------- grounds (grid paper per act; PROPOSED, Ellis to approve)
CH_GROUND = {2: 'orange', 3: 'orange', 4: 'orange', 5: 'orange', 6: 'orange', 7: 'black',
             8: 'black', 9: 'black', 10: 'black', 11: 'quiet', 12: 'teal', 13: 'black'}   # EXPLAINERS_EP4 proposal
CELL = 75
_GRIDS = {}
_TABLE = None


def _table():
    global _TABLE
    if _TABLE is None:
        p = os.path.join(_dk.BUILD, 'table.png')
        src = os.path.join(_dk.EP3, 'build', 'desk_kit', 'table.png')       # Ep 3's bake of Ep 1's tabletop (read only)
        if not os.path.exists(p):
            import shutil
            shutil.copy(src, p)
        _TABLE = np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
    return _TABLE


def ground(way):
    """set the desk for the next Scene: 'orange' | 'black' | 'teal' | 'quiet' | 'wood-<orange|black|teal>'"""
    if way not in _GRIDS:
        if way.startswith('wood'):
            _GRIDS[way] = pv2_grid.wash_wood(_table(), way.split('-')[1], k=0.46)
        elif way == 'quiet':
            _GRIDS[way] = pv2_grid.grid_array('teal', WW, WH, cell=CELL) * 0.62     # ch 11: the teal act, dimmed
        else:
            _GRIDS[way] = pv2_grid.grid_array(way, WW, WH, cell=CELL)
    g = _GRIDS[way]
    _dk.tabletop = lambda: g
    fill = CREAM if way == 'orange' else ORANGE        # orange tape vanishes on orange grid: cream there (pv2_desk)
    tape_card.__defaults__ = (54, 5, fill, INK, 'Abril', None)
    d = list(desk_b2.tape_at.__defaults__)
    d[4] = fill
    desk_b2.tape_at.__defaults__ = tuple(d)
    desk_ep3.TEAL_HAND = (244, 239, 230) if way in ('teal', 'quiet') else TEAL_HAND
    global GROUND
    GROUND = way
    return way


GROUND = 'orange'


def tape(sc, s, at, t, size=54, seed=5, sub=None, rot=-1.5, **k):
    """the label tape in the current ground's colour (cream on orange grid, orange elsewhere)"""
    fill = CREAM if GROUND == 'orange' else ORANGE
    return sc.add(tape_card(s, size, seed=seed, sub=sub, fill=fill), at=at, rot=rot, t=t, fall=0.25, **k)


def pen(sc, text, at, t, size=66, write=0.9, rot=-3):
    """the teal hand (cream on the teal grid)"""
    col = (244, 239, 230) if GROUND in ('teal', 'quiet') else (28, 24, 18) if GROUND == 'orange' else TEAL_HAND   # Dec 12: teal on orange did not read
    it = sc.add(ink_card(hand(text, size, col, rot=rot)), at=at, t=t)
    it.write = write
    it.halo = True
    return it


# ---------------------------------------------------------------- people: D's duotone cutouts, else a placeholder
# name: (archival file, crop fractions (x0, y0, x1, y1) for the placeholder, credit)
PEOPLE = {
    'roosevelt': ('ch02_theodore_roosevelt_pach_1904.jpg', (0.08, 0.04, 0.92, 0.80), 'THEODORE ROOSEVELT, c. 1904 (PACH BROS., LOC)'),
    'taft': ('ch02_william_howard_taft_1909.jpg', (0.04, 0.05, 0.96, 0.78), 'WILLIAM HOWARD TAFT, 1909 (LOC)'),
    'wilson': ('ch02_woodrow_wilson_pach_1912.jpg', (0.06, 0.04, 0.94, 0.80), 'WOODROW WILSON, 1912 (PACH BROS., LOC)'),
    'platt': ('ch03_orville_platt_1902.jpg', (0.08, 0.06, 0.92, 0.82), 'ORVILLE H. PLATT, 1902 (LOC)'),
    'bunau_varilla': ('ch04_bunau_varilla_minister_of_panama_1903.jpg', (0.14, 0.12, 0.88, 0.70),
                      'PHILIPPE BUNAU-VARILLA, 1903-04 (BUNAU-VARILLA, PANAMA, 1913)'),
    'monroe': ('ch05_james_monroe_engraving_1817.jpg', (0.12, 0.10, 0.88, 0.70), 'JAMES MONROE, ENGRAVING, 1817 (LOC)'),
    'zelaya': ('ch06_jose_santos_zelaya_1913.jpg', (0.30, 0.05, 0.62, 0.70), 'JOSÉ SANTOS ZELAYA, 1913 (BAIN COLL., LOC)'),
    'butler_young': ('ch06_smedley_butler_captain_china_1901.jpg', (0.0, 0.0, 1.0, 1.0), 'SMEDLEY BUTLER, 1901 (USMC ARCHIVES)'),
    'butler_old': ('ch10_smedley_butler_brigadier_general_1927.jpg', (0.05, 0.03, 0.95, 0.72), 'SMEDLEY BUTLER, 1927 (USMC ARCHIVES)'),
    'huerta': ('ch07_victoriano_huerta_1913.jpg', (0.10, 0.04, 0.90, 0.62), 'VICTORIANO HUERTA, 1913 (BAIN COLL., LOC)'),
    'villa': ('ch07_pancho_villa_bain_c1914.jpg', (0.30, 0.04, 0.70, 0.75), 'PANCHO VILLA, c. 1914 (BAIN COLL., LOC)'),
    'dartiguenave': ('ch08_president_dartiguenave_haiti_c1915.jpg', (0.10, 0.06, 0.90, 0.66),
                     'PHILIPPE SUDRÉ DARTIGUENAVE, c. 1915 (BAIN COLL., LOC)'),
    'peralte': ('ch09_charlemagne_peralte_portrait.jpg', (0.0, 0.0, 1.0, 1.0), 'CHARLEMAGNE PÉRALTE, BEFORE 1919'),
}
PLACEHOLDERS = set()


def halftone(gray, cell=7.0, angle=45):
    """a newspaper halftone of a grey image (0..1, 1 = paper): round dots on a 45-degree screen (ink coverage 0..1)"""
    h, w = gray.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    a = math.radians(angle)
    u = (xx * math.cos(a) + yy * math.sin(a)) / cell
    v = (-xx * math.sin(a) + yy * math.cos(a)) / cell
    du, dv = u - np.round(u), v - np.round(v)
    d = np.sqrt(du * du + dv * dv)                 # 0 at the dot centre .. ~0.707 at the corner
    r = np.sqrt(np.clip(1 - gray, 0, 1) / math.pi) * 1.05
    return np.clip((r - d) * cell * 0.9 + 0.5, 0, 1)


def person(name, width=900, seed=1, curl=0.25):
    """a person as a card on the desk: agent D's duotone cutout if it exists, else a placeholder halftone clipping
    (the real photo screened like a 1900 newspaper print, a straight-cut cream border). Logged in PLACEHOLDERS."""
    p = portrait(name)
    if p:
        im = Image.open(p).convert('RGBA')
        hgt = int(width * im.height / im.width)
        a = np.asarray(im.resize((width, hgt), Image.LANCZOS)).astype(np.float32)
        return Card(a[..., :3], a[..., 3] / 255, curl=curl, seed=seed, thick=2.0)
    PLACEHOLDERS.add(name)
    f, crop, _ = PEOPLE[name]
    im = Image.open(ARC4(f)).convert('L')
    W0, H0 = im.size
    im = im.crop((int(crop[0] * W0), int(crop[1] * H0), int(crop[2] * W0), int(crop[3] * H0)))
    bd = int(width * 0.045)
    iw = width - 2 * bd
    ih = int(iw * im.height / im.width)
    g = np.asarray(im.resize((iw, ih), Image.LANCZOS)).astype(np.float32) / 255
    clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(6, 6))
    g = clahe.apply((g * 255).astype(np.uint8)).astype(np.float32) / 255
    lo, hi = np.percentile(g, 2), np.percentile(g, 98)
    g = np.clip((g - lo) / max(1e-3, hi - lo), 0, 1)
    cov = halftone(g, cell=max(5.0, width / 150))
    paper = texture('tex_newsprint.jpg', width, ih + 2 * bd, seed=seed) * 0.5 + PAPER * 0.5
    rgb = paper.copy()
    inkc = np.array([30, 26, 22], np.float32)
    reg = rgb[bd:bd + ih, bd:bd + iw]
    reg[:] = reg * (1 - cov[..., None] * 0.92) + inkc * cov[..., None] * 0.92
    alpha = np.ones(rgb.shape[:2], np.float32)
    _wear(rgb, alpha, np.random.default_rng(seed), creases=(1, 2), strength=0.4, stains=False)
    return Card(rgb, alpha, curl=curl, seed=seed, thick=2.0)


def person_credit(name):
    try:                                   # Dec 7: the halftones' own photo credit (pv4_cut picks some photos from refs)
        import pv4_cut
        if name in pv4_cut.PORTRAITS and portrait(name):
            return pv4_cut.PORTRAITS[name]['credit']
    except Exception:
        pass
    return PEOPLE[name][2]


# ---------------------------------------------------------------- flat vector drawing on paper (documents, icons)
SS = 2      # supersample for drawn cards


class Pad:
    """a PIL canvas at SS x for drawing a flat vector card; .card() -> desk_kit Card on a Flow paper texture.
    Draw ink with .text / .line / .rect etc. in card px (the SS scale is applied for you)."""

    def __init__(self, w, h, tex='tex_card_stock.jpg', seed=1, tint=None, paper_mix=0.5):
        self.w, self.h, self.seed, self.tex, self.tint, self.mix = int(w), int(h), seed, tex, tint, paper_mix
        self.layers = []           # (L mask image, rgb)
        self.im = {}

    def _layer(self, rgb):
        k = tuple(rgb)
        if k not in self.im:
            self.im[k] = Image.new('L', (self.w * SS, self.h * SS), 0)
            self.layers.append(k)
        return ImageDraw.Draw(self.im[k])

    def text(self, xy, s, size, family='Old', rgb=(36, 30, 26), anchor='la', spacing=0):
        d = self._layer(rgb)
        f = font(family, size * SS)
        if spacing:
            x, y = xy[0] * SS, xy[1] * SS
            tw = sum(f.getlength(c) + spacing * SS for c in s)
            if anchor[0] == 'm':
                x -= tw / 2
            elif anchor[0] == 'r':
                x -= tw
            for c in s:
                d.text((x, y), c, font=f, fill=255, anchor='l' + anchor[1])
                x += f.getlength(c) + spacing * SS
            return tw / SS
        d.text((xy[0] * SS, xy[1] * SS), s, font=f, fill=255, anchor=anchor)
        return f.getlength(s) / SS

    def wrap(self, xy, s, size, width, family='Old', rgb=(36, 30, 26), lh=1.32, align='left', indent=0):
        """wrapped text; returns the y after the last line"""
        f = font(family, size * SS)
        words, lines, cur = s.split(), [], ''
        for wd in words:
            trial = (cur + ' ' + wd).strip()
            lim = (width - (indent if not lines else 0)) * SS
            if cur and f.getlength(trial) > lim:
                lines.append(cur)
                cur = wd
            else:
                cur = trial
        if cur:
            lines.append(cur)
        x, y = xy
        for i, l in enumerate(lines):
            xx = x + (indent if i == 0 else 0)
            if align == 'center':
                self.text((x + width / 2, y), l, size, family, rgb, anchor='ma')
            elif align == 'justify' and i < len(lines) - 1 and ' ' in l:
                ws = l.split()
                tot = sum(f.getlength(q) for q in ws) / SS
                gap = (width - (indent if i == 0 else 0) - tot) / (len(ws) - 1)
                for q in ws:
                    self.text((xx, y), q, size, family, rgb)
                    xx += f.getlength(q) / SS + gap
            else:
                self.text((xx, y), l, size, family, rgb)
            y += size * lh
        return y

    def line(self, pts, rgb=(36, 30, 26), width=3):
        self._layer(rgb).line([(x * SS, y * SS) for x, y in pts], fill=255, width=int(width * SS), joint='curve')

    def rect(self, box, rgb=(36, 30, 26), width=0, fill=True, r=0):
        d = self._layer(rgb)
        b = [v * SS for v in box]
        if fill:
            d.rounded_rectangle(b, radius=r * SS, fill=255)
        else:
            d.rounded_rectangle(b, radius=r * SS, outline=255, width=int(width * SS))

    def poly(self, pts, rgb=(36, 30, 26)):
        self._layer(rgb).polygon([(x * SS, y * SS) for x, y in pts], fill=255)

    def ellipse(self, box, rgb=(36, 30, 26), width=0):
        d = self._layer(rgb)
        b = [v * SS for v in box]
        if width:
            d.ellipse(b, outline=255, width=int(width * SS))
        else:
            d.ellipse(b, fill=255)

    def signature(self, x, y, w, seed=3, rgb=(30, 34, 70), lw=3.2, word=None):
        """a hand signature: a pen-script word (if given) with a flourish under it"""
        if word:
            self.text((x, y), word, int(w / max(4, len(word)) * 1.9), 'Pen', rgb)
        rng = np.random.default_rng(seed)
        pts = []
        for i in range(60):
            u = i / 59
            pts.append((x + u * w, y + w * 0.32 + math.sin(u * 9 + seed) * w * 0.035 + rng.normal(0, 0.6) - u * w * 0.05))
        self.line(pts, rgb, lw)

    def paint(self, rgb_img):
        """paste a flat RGB(A) image in (e.g. a seal) later in card(): stored"""
        self.paste = getattr(self, 'paste', []) + [rgb_img]

    def card(self, curl=0.35, damage=0.45, creases=(1, 3), ink_op=0.94):
        base = texture(self.tex, self.w, self.h, seed=self.seed)
        if self.tint is not None:
            base = base * (1 - self.mix) + np.array(self.tint, np.float32) * self.mix
        rgb = base
        for k in self.layers:
            a = np.asarray(self.im[k].resize((self.w, self.h), Image.LANCZOS)).astype(np.float32) / 255 * ink_op
            col = np.array(k, np.float32)
            rgb = rgb * (1 - a[..., None]) + (rgb * col / 255 * 0.25 + col * 0.75) * a[..., None]
        alpha = np.ones((self.h, self.w), np.float32)
        _wear(rgb, alpha, np.random.default_rng(self.seed), creases=creases, strength=damage, stains=False)
        return Card(rgb, alpha, curl=curl, seed=self.seed)


def highlighter(w, h, color=CORAL_RGB, seed=2, op=0.55):
    """a highlighter stroke (RGBA) w x h: slightly ragged ends, a little uneven"""
    rng = np.random.default_rng(seed)
    a = np.zeros((h, w), np.float32)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    top = 4 + 3 * np.sin(xx[0] / 37 + seed) + rng.normal(0, 0.6, w)
    bot = h - 4 - 3 * np.sin(xx[0] / 41 + 2 * seed) + rng.normal(0, 0.6, w)
    m = (yy >= top[None, :]) & (yy <= bot[None, :])
    a[m] = 1
    a *= np.clip(0.8 + 0.3 * _noise(h, w, seed, 6), 0, 1)
    a[:, :6] *= np.linspace(0.2, 1, 6)[None, :]
    a[:, -6:] *= np.linspace(1, 0.2, 6)[None, :]
    rgba = np.zeros((h, w, 4), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = np.clip(a * op * 255, 0, 255).astype(np.uint8)
    return rgba


def strike(w, color=INK_CORAL, lw=10, seed=4):
    """a hand-drawn strike-through line (RGBA)"""
    pad = 16
    im = Image.new('L', (w + 2 * pad, lw * 4 + 2 * pad), 0)
    rng = np.random.default_rng(seed)
    pts = [(pad + u * w, pad + lw * 2 + math.sin(u * 5 + seed) * lw * 0.4 + rng.normal(0, 0.5)) for u in np.linspace(0, 1, 30)]
    ImageDraw.Draw(im).line(pts, fill=255, width=lw, joint='curve')
    a = np.asarray(im.filter(ImageFilter.GaussianBlur(0.7)))
    rgba = np.zeros(a.shape + (4,), np.uint8)
    rgba[..., :3] = color
    rgba[..., 3] = a
    return rgba


def flat_card(w, h, color, seed=1, tex='tex_card_stock.jpg', mix=0.82, curl=0.2):
    """a card painted in one flat colour (a tab card, a chip)"""
    base = texture(tex, w, h, seed=seed)
    rgb = base * (1 - mix) + np.array(color, np.float32) * mix
    return _card_from(rgb, seed, curl=curl, damage=0.35, creases=(0, 1))


def label_card(lines, w=900, size=64, color=None, ink=(36, 30, 26), family='Abril', seed=1, sub=None, sub_size=None,
               pad=50, align='center'):
    """a small typeset card: lines in Abril (or any face), optional mono sub-line; color None = card stock"""
    sub_size = sub_size or int(size * 0.5)
    hh = int(pad * 2 + size * 1.2 * len(lines) + (sub_size * 1.5 if sub else 0))
    P = Pad(w, hh, seed=seed, tint=color, paper_mix=0.82 if color else 0.5)
    y = pad
    for l in lines:
        if align == 'center':
            P.text((w / 2, y), l, size, family, ink, anchor='ma')
        else:
            P.text((pad, y), l, size, family, ink)
        y += size * 1.2
    if sub:
        if align == 'center':
            P.text((w / 2, y + sub_size * 0.25), sub, sub_size, 'Plex', ink, anchor='ma')
        else:
            P.text((pad, y + sub_size * 0.25), sub, sub_size, 'Plex', ink)
    return P.card(curl=0.25, damage=0.35)


def rgba_card(rgba, seed=1, curl=0.0, thick=0.6):
    """an RGBA image as a flat card (a vector icon cut out of card)"""
    a = rgba.astype(np.float32)
    return Card(a[..., :3], a[..., 3] / 255, curl=curl, seed=seed, thick=thick)


# ---------------------------------------------------------------- auto framing
def _item_box(it):
    c = it.card
    if c.kind == 'ink':
        h, w = c.ink.shape[:2]
    else:
        h, w = c.h, c.w
    r = math.radians(it.rot)
    bw = abs(w * math.cos(r)) + abs(h * math.sin(r))
    bh = abs(w * math.sin(r)) + abs(h * math.cos(r))
    x, y = it.at
    if it.exit:
        x, y = x + it.exit[1], y + it.exit[2]
    return x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2


def autocam(sc, times, extra=(), margin=1.32, minvw=2200, lead=0.5, maxvw=4300):
    """camera keys that frame every item on the desk by each time (items landing within `lead` s count), plus `extra`
    [(t, x0, y0, x1, y1)] boxes for overlay text. The slow push takes ~10% off, so the margin covers it."""
    keys = []
    tl = max([it.t for it in sc.items] + [b[0] for b in extra] + [0]) + 0.05
    times = list(times) + ([tl] if tl > max(times) + 0.3 else [])
    for t in times:
        bx = [_item_box(it) for it in sc.items if it.t <= t + lead and not (it.exit and it.exit[0] + 0.6 <= t and False)]
        bx += [b[1:] for b in extra if b[0] <= t + lead]
        if not bx:
            continue
        x0, y0 = min(b[0] for b in bx), min(b[1] for b in bx)
        x1, y1 = max(b[2] for b in bx), max(b[3] for b in bx)
        vw = min(maxvw, max(minvw, (x1 - x0) * margin, (y1 - y0) * margin * 16 / 9))
        keys.append((t, (x0 + x1) / 2, (y0 + y1) / 2 + vw * 9 / 16 * 0.045, vw))
    return keys


# ---------------------------------------------------------------- render + log
def finish(sc, stills, labels, kind=None, slot_note=''):
    """render the scene with its stills and a contact sheet into renders/2d/<kind or sc.name>/, ffprobe it, log it"""
    kind = kind or sc.name
    sc.out = out_dir(kind)
    t0 = time.time()
    stills = [min(sc.dur - 0.05, max(0.0, s)) for s in stills]
    out = sc.render(stills=stills)
    silent = os.path.join(_dk.BUILD, sc.name + '_silent.mp4')
    if os.path.exists(silent):
        os.remove(silent)
    paths = [os.path.join(sc.out, f'{sc.name}_{ts:05.2f}.png') for ts in stills]
    contact_sheet(paths, os.path.join(sc.out, f'{sc.name}_contact.jpg'), cols=3, w=640,
                  labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(stills, labels)])
    pr = ffprobe(out)
    slot = sc.b - sc.a
    est = 'EST' if is_estimated(sc.stem) else 'REAL'
    msg = (f'{sc.name}\t{kind}\t{sc.dur:.2f} s vs slot {slot:.2f} s ({sc.dur - slot:+.2f})\t{est}\t{pr}\t'
           f'render {time.time() - t0:.0f} s\t{slot_note}')
    print(msg, flush=True)
    open(LOG, 'a', encoding='utf-8').write(msg + '\n')
    return out


def ffprobe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,width,height,r_frame_rate',
                        '-show_entries', 'format=duration', '-of', 'json', path], capture_output=True, text=True)
    d = json.loads(r.stdout)
    v = [s for s in d['streams'] if s['codec_type'] == 'video'][0]
    has_a = any(s['codec_type'] == 'audio' for s in d['streams'])
    return f"{v['width']}x{v['height']}@{v['r_frame_rate']} {float(d['format']['duration']):.2f}s{' +a' if has_a else ' NOAUDIO'}"


def stills_only(sc, stills):
    sc.out = os.path.join(BUILD4, 'stills')
    os.makedirs(sc.out, exist_ok=True)
    return sc.render(stills=stills, still_only=True)


def main(PIECES, kind_of=lambda n: n):
    """python -X utf8 <file>.py [names] [--stills]"""
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    names = args or list(PIECES)
    import traceback
    for n in names:
        try:
            sc, st, labels = PIECES[n]()
            if '--stills' in sys.argv:
                outs = stills_only(sc, st)
                contact_sheet(outs, os.path.join(BUILD4, 'stills', f'{n}_contact.jpg'), cols=3, w=640,
                              labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(st, labels)])
                print(n, f'{sc.dur:.2f} s vs {sc.b - sc.a:.2f} ({sc.dur - (sc.b - sc.a):+.2f})', flush=True)
            else:
                finish(sc, st, labels, kind_of(n))
        except Exception:
            print('FAILED', n)
            traceback.print_exc()
    if PLACEHOLDERS:
        print('placeholder portraits (no D duotone yet):', ', '.join(sorted(PLACEHOLDERS)))
