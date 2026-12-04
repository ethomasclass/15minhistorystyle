"""decl_v2 (Dec 3, 2026): the Ep 3 Declaration pieces as FLAT VECTOR CARDS (Ellis: "use cards for declaration pages.
Render to look like the real docs in our flat vector style"). No scan is shown anywhere: both documents are redrawn.

  * the 1776 Declaration card: the W. J. Stone engraving's layout (portrait sheet ~0.82, IN CONGRESS, JULY 4, 1776 in
    roman capitals, the blackletter title with STATES OF AMERICA large, one full-width block of script, John Hancock large
    under the text, the signatures in six columns), flat parchment with a flat edge band and two fold creases. The key
    lines (the opening, the "We hold these truths" block with the consent line, the grievance block) are set in real type
    (IM Fell English Italic); every other line is a stylised script line.
  * the 1898 Acta card(s): the National Library of the Philippines manuscript's layout (folio sheet ~0.68): the cover
    with the three-line script title, and a ruled text page in a slanted hand. The key phrase "bajo la protección de la
    Poderosa y Humanitaria Nación Norte-Americana" is set in real type (French Script); the rest is stylised hand.
    The scans in ep3/img/archival/ref_acta_1898/ are LAYOUT REFERENCE ONLY (never on screen).
  * on the act's grid paper (orange ch 1-6, black ch 7-13, teal ch 14-15), 24 fps, fitted to the slot (ends <= 0.4 s
    after its narration; the free inserts keep the cut's slot length), narration under every narrated piece.

Pieces (renders C:/15minhistory_renders/ep3/renders/2d/v2/<piece>/<piece>.mp4 + _contact.jpg):
  decl_two_declarations  ch 3  "and it put the new country 'under the protection of' the United States."  (orange)
  decl_consent           ch 2  the consent line (orange)          decl_question  ch 2  the two question strips (orange)
  decl_mark1             ch 5  free, one teal underline (orange)  decl_mark2     ch 11 free, a second (black)
  decl_mark3             ch 13 free, the loop + dip (black)       decl_he_has    ch 12 the grievance, word by word (black)
  decl_answer            ch 15 all three marks, strips, the six tabs (teal)

  python -X utf8 decl_v2.py [piece ...] [--test t t ...]
"""
import os, sys, math, json, subprocess, shutil
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pv2_svg as P
from pv2_svg import clamp, ease, ease_out, back_out, lerp, esc, text_w, SHADOW
import pv2_grid
from ex_style3 import Words3, slot3, read_time, wav, duration

EP3 = P.EP3
P.BUILD = os.path.join(EP3, 'build', 'v2', 'decl_v2')
os.makedirs(P.BUILD, exist_ok=True)
OUT = P.no_d('C:/15minhistory_renders/ep3/renders/2d/v2')
W, H, FPS = P.W, P.H, P.FPS
WF = 'C:/Windows/Fonts/'
P.FONTS.update({'FellI': 'IMFellEnglishItalic.ttf', 'FellSC': 'IMFellEnglishSC.ttf', 'Fell': 'IMFellEnglish.ttf',
                'OldEng': WF + 'OLDENGL.TTF', 'FScript': WF + 'FRSCRIPT.TTF', 'Kunst': WF + 'KUNSTLER.TTF'})
CREAM, INK, ORANGE, TEAL, CORAL = '#F4EFE6', '#111111', '#FF9F1C', '#2FE0C4', '#FF6F61'
TE_HAND = '#138c79'                       # Ep 1's teal hand on paper
WAY_OF = {2: 'orange', 3: 'orange', 5: 'orange', 11: 'black', 12: 'black', 13: 'black', 15: 'teal'}


def T(x, y, s, size, fam, fill, anchor='start', extra=''):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>')


# ====================================================================================== stylised script lines
def squiggle_line(x0, x1, y, xh, rng, ink, op=0.75, sw=2.4, slant=-0.25, gap=(10, 22), word=(28, 120)):
    """a line of handwriting as flat strokes: words of small arches (x-height xh), some ascenders and descenders"""
    out = []
    x = x0
    while x < x1 - 20:
        w = min(rng.uniform(*word), x1 - x)
        per = xh * rng.uniform(0.85, 1.1)
        n = max(1, int(w / per))
        d = f'M{x:.1f},{y:.1f}'
        cx = x
        for k in range(n):
            r = rng.random()
            amp = xh * (2.3 if r < 0.12 else 1.0)
            if 0.12 <= r < 0.2:
                d += f' Q{cx + per * 0.5:.1f},{y + xh * 1.6:.1f} {cx + per:.1f},{y:.1f}'      # a descender
            else:
                d += f' Q{cx + per * 0.5 + amp * -slant:.1f},{y - amp * 1.25:.1f} {cx + per:.1f},{y:.1f}'
            cx += per
        out.append(d)
        x = cx + rng.uniform(*gap)
    return (f'<path d="{" ".join(out)}" fill="none" stroke="{ink}" stroke-width="{sw}" stroke-linecap="round" '
            f'stroke-linejoin="round" opacity="{op}"/>')


def hand_path(pts):
    d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(1, len(pts) - 1):
        mx, my = (pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2
        d += f' Q{pts[i][0]:.1f},{pts[i][1]:.1f} {mx:.1f},{my:.1f}'
    d += f' L{pts[-1][0]:.1f},{pts[-1][1]:.1f}'
    return d


def drawn(d, p, color, width, op=1.0):
    """a hand mark drawing on: p 0..1"""
    if p <= 0:
        return ''
    return (f'<path d="{d}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="{1 - clamp(p):.4f}" fill="none" '
            f'stroke="{color}" stroke-width="{width}" stroke-linecap="round" opacity="{op}"/>')


# ====================================================================================== the 1776 card
class Card:
    """a document card: svg in local coords, real-type lines kept for phrase lookup"""

    def __init__(self, w, h):
        self.w, self.h, self.svg, self.lines = w, h, [], {}

    def phrase(self, key, phrase, k=1):
        """local box (x0, x1, baseline, size) of a phrase on a real-type line"""
        x, y, s, fam, size = self.lines[key]
        i = -1
        for _ in range(k):
            i = s.index(phrase, i + 1)
        x0 = x + text_w(s[:i], size, fam)
        return (x0, x0 + text_w(phrase, size, fam), y, size)

    def words(self, key, upto=None):
        """[(word, x0, x1)] of a real-type line"""
        x, y, s, fam, size = self.lines[key]
        out, i = [], 0
        for wd in s.split(' '):
            j = s.index(wd, i)
            x0 = x + text_w(s[:j], size, fam)
            out.append((wd, x0, x0 + text_w(wd, size, fam)))
            i = j + len(wd)
        return out


DW, DH = 1800, 2200            # the Stone engraving sheet (24.25 x 29.75 in -> 0.82)
PAPER76, EDGE76, INK76 = '#ECE0C2', '#DDCBA2', '#3A2A1C'
BODY = [
    ('B0', 'When in the Course of human events, it becomes necessary for one people to dissolve the political bands which have connected them with'),
    ('B1', 'another, and to assume among the powers of the earth, the separate and equal station to which the Laws of Nature and of Nature\u2019s God entitle'),
    ('B2', 'them, a decent respect to the opinions of mankind requires that they should declare the causes which impel them to the separation. \u2014'),
    ('W1', 'We hold these truths to be self-evident, that all men are created equal, that they are endowed by their Creator with certain'),
    ('W2', 'unalienable Rights, that among these are Life, Liberty and the pursuit of Happiness. \u2014 That to secure these rights, Governments are'),
    ('W3', 'instituted among Men, deriving their just powers from the consent of the governed, \u2014 That whenever any Form of Government becomes'),
    ('W4', 'destructive of these ends, it is the Right of the People to alter or to abolish it, and to institute new Government, laying its'),
] + [(None, 1.0)] * 10 + [
    ('G0', 'He has abdicated Government here, by declaring us out of his Protection and waging War against us. \u2014 He has plundered our seas,'),
    ('G1', 'ravaged our Coasts, burnt our towns, and destroyed the lives of our people. \u2014 He is at this time transporting large Armies of'),
    ('G2', 'foreign Mercenaries to compleat the works of death, desolation and tyranny, already begun with circumstances of Cruelty & perfidy'),
] + [(None, 1.0)] * 7 + [(None, 0.55)]
BX0, BY0, BLS, BSIZE = 100, 560, 46, 33


def card1776():
    c = Card(DW, DH)
    rng = np.random.default_rng(1776)
    s = c.svg
    s.append(f'<rect x="0" y="0" width="{DW}" height="{DH}" fill="{EDGE76}"/>'
             f'<rect x="22" y="22" width="{DW - 44}" height="{DH - 44}" fill="{PAPER76}"/>'
             f'<rect x="{DW * 0.5 - 2}" y="22" width="4" height="{DH - 44}" fill="{EDGE76}" opacity="0.55"/>'
             f'<rect x="22" y="{DH * 0.5 - 2}" width="{DW - 44}" height="4" fill="{EDGE76}" opacity="0.55"/>')
    s.append(T(DW / 2, 160, 'IN CONGRESS, JULY 4, 1776.', 66, 'FellSC', INK76, 'middle', 'letter-spacing="6"'))
    s.append(T(DW / 2, 300, 'The unanimous Declaration of the thirteen united', 70, 'OldEng', INK76, 'middle'))
    s.append(T(DW / 2, 450, 'States of America,', 140, 'OldEng', INK76, 'middle'))
    c.lines['HEAD'] = (DW / 2 - text_w('IN CONGRESS, JULY 4, 1776.', 66, 'FellSC') / 2, 160, 'IN CONGRESS, JULY 4, 1776.', 'FellSC', 66)
    for i, (key, val) in enumerate(BODY):
        y = BY0 + i * BLS
        if key:
            s.append(T(BX0, y, val, BSIZE, 'FellI', INK76))
            c.lines[key] = (BX0, y, val, 'FellI', BSIZE)
        else:
            s.append(squiggle_line(BX0, BX0 + 1600 * val * rng.uniform(0.97, 1.0), y, 9, rng, INK76, 0.62, 2.6))
    yh = BY0 + len(BODY) * BLS + 70
    s.append(T(DW / 2, yh, 'John Hancock', 120, 'Kunst', INK76, 'middle'))
    s.append(f'<path d="M{DW / 2 - 260},{yh + 26} Q{DW / 2},{yh + 60} {DW / 2 + 270},{yh + 18}" fill="none" stroke="{INK76}" stroke-width="4" opacity="0.8"/>')
    for col in range(6):
        x0 = 130 + col * 265
        for r in range(int(rng.integers(5, 8))):
            y = yh + 110 + r * 42
            s.append(squiggle_line(x0, x0 + rng.uniform(150, 220), y, 8, rng, INK76, 0.7, 2.6, word=(50, 110)))
    return c


# ====================================================================================== the 1898 Acta cards
AW, AH = 1000, 1470            # folio, the NLP manuscript (~0.68)
PAPER98, EDGE98, INK98, RULE98 = '#E9E0CB', '#D8CCB0', '#2A2833', '#C7BDA6'
ALS, AY0, ASIZE = 62, 150, 56
KEY_ES = ('y bajo la protección', 'de la Poderosa y Humanitaria Nación', 'Norte-Americana,')


def acta_cover():
    c = Card(AW, AH)
    c.svg.append(f'<rect width="{AW}" height="{AH}" fill="{EDGE98}"/><rect x="16" y="16" width="{AW - 32}" height="{AH - 32}" fill="{PAPER98}"/>')
    for i, ln in enumerate(['Acta de la procla-', 'mación de independen-', 'cia del pueblo Filipino.']):
        c.svg.append(T(175 - (0 if i == 0 else 40), 560 + i * 118, ln, 112, 'FScript', INK98))
    return c


def acta_page():
    c = Card(AW, AH)
    rng = np.random.default_rng(1898)
    s = c.svg
    s.append(f'<rect width="{AW}" height="{AH}" fill="{EDGE98}"/><rect x="16" y="16" width="{AW - 32}" height="{AH - 32}" fill="{PAPER98}"/>')
    nl = 21
    for i in range(nl):
        y = AY0 + i * ALS
        s.append(f'<rect x="40" y="{y + 4}" width="{AW - 80}" height="1.6" fill="{RULE98}"/>')
    s.append(f'<rect x="118" y="60" width="1.6" height="{AH - 120}" fill="{RULE98}"/>')
    for i in range(nl):
        y = AY0 + i * ALS
        x0, x1 = 140, 935 - rng.uniform(0, 30)
        if i == 10:
            k = KEY_ES[0]
            kx = x1 - text_w(k, ASIZE, 'FScript')
            s.append(squiggle_line(x0, kx - 24, y, 12, rng, INK98, 0.8, 2.6, slant=-0.4))
            s.append(T(kx, y, k, ASIZE, 'FScript', INK98))
            c.lines['K0'] = (kx, y, k, 'FScript', ASIZE)
        elif i == 11:
            s.append(T(x0, y, KEY_ES[1], ASIZE, 'FScript', INK98))
            c.lines['K1'] = (x0, y, KEY_ES[1], 'FScript', ASIZE)
        elif i == 12:
            s.append(T(x0, y, KEY_ES[2], ASIZE, 'FScript', INK98))
            c.lines['K2'] = (x0, y, KEY_ES[2], 'FScript', ASIZE)
            s.append(squiggle_line(x0 + text_w(KEY_ES[2], ASIZE, 'FScript') + 24, x1, y, 12, rng, INK98, 0.8, 2.6, slant=-0.4))
        else:
            s.append(squiggle_line(x0, x1, y, 12, rng, INK98, 0.8, 2.6, slant=-0.4))
    return c


# ====================================================================================== stage helpers
class Place:
    """a card placed in the world: translate + rotate + scale (local -> world)"""

    def __init__(self, card, x, y, rot=0.0, k=1.0):
        self.c, self.x, self.y, self.rot, self.k = card, x, y, rot, k

    def tf(self, dx=0.0, dy=0.0):
        return (f'translate({self.x + dx:.1f},{self.y + dy:.1f}) rotate({self.rot}) scale({self.k}) '
                f'translate({-self.c.w / 2},{-self.c.h / 2})')

    def world(self, lx, ly):
        a = math.radians(self.rot)
        u, v = (lx - self.c.w / 2) * self.k, (ly - self.c.h / 2) * self.k
        return self.x + u * math.cos(a) - v * math.sin(a), self.y + u * math.sin(a) + v * math.cos(a)


class Cam:
    """keyframes (t, cx, cy, z), eased between; world -> screen"""

    def __init__(self, keys):
        self.k = keys

    def at(self, t):
        k = self.k
        if t <= k[0][0]:
            return k[0][1:]
        for (t0, *a), (t1, *b) in zip(k, k[1:]):
            if t <= t1:
                u = ease((t - t0) / max(1e-6, t1 - t0))
                return tuple(lerp(p, q, u) for p, q in zip(a, b))
        return k[-1][1:]

    def tf(self, t):
        cx, cy, z = self.at(t)
        return f'translate({W / 2},{H / 2}) scale({z:.4f}) translate({-cx:.2f},{-cy:.2f})'

    def screen(self, t, x, y):
        cx, cy, z = self.at(t)
        return W / 2 + (x - cx) * z, H / 2 + (y - cy) * z


def tape(x, y, s, size, way, rot=-2.0, u=1.0, sub=None, anchor='start', lines=None, dark=False):
    """the desk-kit label tape: cream on the orange grid, orange on black/teal; Abril caps; pops in with u"""
    if u <= 0:
        return ''
    lines = lines or [s]
    fill, ink = (CREAM, INK) if way == 'orange' else (ORANGE, INK)
    if dark:
        fill, ink = '#1d1c1a', CREAM
    wd = max(text_w(l, size, 'Abril') for l in lines) + size * 0.9
    if sub:
        wd = max(wd, text_w(sub, size * 0.36, 'Plex') + size * 0.9)
    ht = size * 1.18 * len(lines) + (size * 0.5 if sub else 0) + size * 0.25
    x0 = x - wd / 2 if anchor == 'middle' else x
    o = (f'<rect x="{x0 + 7:.1f}" y="{y + 9:.1f}" width="{wd:.1f}" height="{ht:.1f}" fill="#000" opacity="0.28"/>'
         f'<rect x="{x0:.1f}" y="{y:.1f}" width="{wd:.1f}" height="{ht:.1f}" fill="{fill}"/>')
    for i, l in enumerate(lines):
        o += T(x0 + size * 0.45, y + size * (1.02 + 1.18 * i), l, size, 'Abril', ink)
    if sub:
        o += T(x0 + size * 0.45, y + ht - size * 0.32, sub, round(size * 0.36), 'Plex', ink, extra='letter-spacing="1.5"')
    sc = back_out(clamp(u), 1.4)
    cx, cy = x0 + wd / 2, y + ht / 2
    return (f'<g opacity="{clamp(u * 3):.3f}" transform="translate({cx:.1f},{cy:.1f}) rotate({rot}) scale({sc:.3f}) '
            f'translate({-cx:.1f},{-cy:.1f})">{o}</g>')


def credit(s, op=1.0):
    if op <= 0:
        return ''
    w = text_w(s, 15, 'Plex') + 24
    return (f'<g opacity="{op:.3f}"><rect x="36" y="1030" width="{w:.0f}" height="26" fill="#111" opacity="0.6"/>'
            + T(48, 1048, s, 15, 'Plex', '#d8d2c6', extra='letter-spacing="0.5"') + '</g>')


def band(x0, x1, y, size, p, color=ORANGE, op=0.55):
    """the flat highlighter band behind a phrase, sweeping left to right (p 0..1)"""
    if p <= 0:
        return ''
    w = (x1 - x0 + 24) * clamp(p)
    return (f'<rect x="{x0 - 12:.1f}" y="{y - size * 0.82:.1f}" width="{w:.1f}" height="{size * 1.12:.1f}" rx="{size * 0.18:.1f}" '
            f'fill="{color}" opacity="{op}" style="mix-blend-mode:multiply"/>')


def new_stage(name, dur, way):
    S = P.Stage(name, dur, bg='#111')
    S.defs.append(SHADOW.format(b=14, dx=10, dy=16, a=0.42))
    g = pv2_grid.grid_png(way, 3200, 1800, 48)
    S.static.append(f'<g id="GRID"><image href="{S.img(g)}" x="-1600" y="-900" width="3200" height="1800"/></g>')
    S.static.append('<g id="WORLD"></g>')
    S.static.append('<g id="OV"></g>')
    return S


def grid_tf(cam, t):
    cx, cy, z = cam.at(t)
    k = z ** 0.22
    return f'translate({W / 2 - (cx - 960) * 0.08:.1f},{H / 2 - (cy - 540) * 0.08:.1f}) scale({k:.4f})'


def place_svg(pl, gid):
    return (f'<g transform="{pl.tf()}"><g filter="url(#dshadow)">{"".join(pl.c.svg)}</g>'
            f'<g id="{gid}"></g></g>')


def write_world(S, pieces):
    """the static world: cards, each with a dynamic mark group (ids)"""
    i = S.static.index('<g id="WORLD"></g>')
    S.static[i] = '<g id="WORLD">' + ''.join(place_svg(pl, gid) for pl, gid in pieces) + '</g>'


# ====================================================================================== the consent line hold (ch 2/5/11/13/15)
C76 = None


def c76():
    global C76
    if C76 is None:
        C76 = card1776()
    return C76


def consent_geom():
    c = c76()
    x0, x1, y, size = c.phrase('W3', 'the consent of the governed')
    return c, x0, x1, y, size


def marks_svg(n_under, p_last, loop_p=0.0):
    """the episode's build-up of marks on the consent line: underline 1, underline 2, the loop (local coords)"""
    c, x0, x1, y, size = consent_geom()
    o = ''
    u1 = hand_path([(x0 - 4, y + 7), ((x0 + x1) / 2, y + 10), (x1 + 6, y + 6)])
    u2 = hand_path([(x0 + 14, y + 16), ((x0 + x1) / 2, y + 19), (x1 - 8, y + 15)])
    if n_under >= 1:
        o += drawn(u1, 1.0 if n_under > 1 else p_last, TE_HAND, 5)
    if n_under >= 2:
        o += drawn(u2, p_last if loop_p == 0 and n_under == 2 else 1.0, TE_HAND, 5)
    if loop_p > 0:
        cx, cy, rx, ry = (x0 + x1) / 2, y - 6, (x1 - x0) / 2 + 46, 35
        pts = [(cx + rx * math.cos(a) * (1 + 0.03 * math.sin(3 * a)), cy + ry * math.sin(a) + 2.5 * math.sin(2 * a))
               for a in np.linspace(math.pi * 0.95, math.pi * 0.95 + 2 * math.pi * 1.06, 60)]
        o += drawn(hand_path(pts), loop_p, TE_HAND, 5)
    return o


def hold_cam(z=2.9):
    c, x0, x1, y, size = consent_geom()
    return ((x0 + x1) / 2 + 40, y - 30, z)


Q1, Q2 = 'LIVING UP TO IT?', 'WALKING AWAY?'


def q_strips(t, t1, t2, way, dim1=0.0, dim2=0.0):
    o = ''
    for s_, t0, x, y, dm in ((Q1, t1, 430, 760, dim1), (Q2, t2, 1000, 860, dim2)):
        if t0 is None or t < t0:
            continue
        u = ease_out(clamp((t - t0) / 0.3))
        g = tape(x, y - 26 * (1 - u), s_, 64, 'black' if way == 'orange' else way, rot=-2 if s_ == Q1 else 1.5, u=u)
        o += f'<g opacity="{1 - 0.65 * dm:.3f}">{g}</g>'
    return o


TABS6 = ['PRINCIPLE', 'MONEY', 'CONSCIENCE', 'JOBS', 'RACE', 'HOME']


def tabs6(t, t_in, t_lost):
    o, x = '', 250
    for i, s_ in enumerate(TABS6):
        w = text_w(s_, 24, 'Plex') + 40
        ti = t_in + 0.1 * i
        if t >= ti:
            u = ease_out(clamp((t - ti) / 0.3))
            tl = t_lost + 0.06 * i
            f = ease(clamp((t - tl) / 0.4)) if t >= tl else 0.0
            y = 1000 - 60 * u
            o += (f'<g opacity="{u * (1 - 0.55 * f):.3f}" transform="translate({x + w / 2:.1f},{y + 30 * f:.1f}) rotate({-3 + 78 * f:.1f}) translate({-w / 2:.1f},-24)">'
                  f'<rect x="4" y="6" width="{w:.0f}" height="46" rx="6" fill="#000" opacity="0.4"/>'
                  f'<rect width="{w:.0f}" height="46" rx="6" fill="{CREAM}"/><rect width="{w:.0f}" height="8" rx="3" fill="{ORANGE}"/>'
                  + T(w / 2, 36, s_, 24, 'Plex', INK, 'middle') + '</g>')
        x += w + 18
    return o


CREDIT76 = 'REDRAWN AFTER THE DECLARATION OF INDEPENDENCE, 1776 (W. J. STONE ENGRAVING, 1823 \u00b7 NATIONAL ARCHIVES)'


def line_piece(name, way, dur, cam, extra_world, extra_ov, credit_until=3.5):
    """the 1776 card alone, camera on it; extra_world(t) -> local-coords marks, extra_ov(t) -> screen overlays"""
    c = c76()
    pl = Place(c, c.w / 2, c.h / 2)
    S = new_stage(name, dur, way)
    write_world(S, [(pl, 'M76')])

    def frame(t):
        return {'t': {'WORLD': cam.tf(t), 'GRID': grid_tf(cam, t)},
                'h': {'M76': extra_world(t), 'OV': extra_ov(t) + credit(CREDIT76, 1 - clamp((t - credit_until) / 0.4))}}
    return S, frame


# ====================================================================================== the pieces
def p_consent():
    stem, a, b = slot3('ch02_the_question', 'In 1776, America', 'say yes')
    Wd = Words3(stem, t0=a)
    dur = round(b - a + 0.4, 2)
    c, x0, x1, y, size = consent_geom()
    hx, hy, hz = hold_cam()
    hx0, hy0 = c.w / 2, 300
    t76, ttold, tc0, tc1 = Wd.at('1776'), Wd.at('told'), Wd.at('the consent of'), Wd.end('governed')
    tp0, tp1 = Wd.at('The people have'), Wd.end('say yes')
    cam = Cam([(0.0, hx0, hy0 + 40, 0.86), (t76 + 0.3, hx0, hy0, 0.95), (ttold + 0.1, hx0 - 80, hy0 + 120, 1.0),
               (tc0 - 0.1, hx, hy, hz * 0.97), (dur, hx, hy, hz * 1.03)])
    PEOPLE = 'The people have to say yes.'

    def world(t):
        return band(x0, x1, y, size, (t - tc0) / max(0.3, tc1 - tc0))

    def ov(t):
        if t < tp0 - 0.05:
            return ''
        u = clamp((t - tp0 + 0.05) / max(0.4, tp1 - tp0))
        n = max(0, int(round(len(PEOPLE) * u)))
        txt = PEOPLE[:n]
        wd = text_w(PEOPLE, 84, 'Pen') + 44
        return (f'<g transform="rotate(-2 960 720)"><rect x="{960 - wd / 2:.0f}" y="676" width="{wd:.0f}" height="100" rx="8" fill="{CREAM}" '
                f'opacity="{0.92 * clamp((t - tp0 + 0.05) / 0.2):.3f}"/>' + T(960 - wd / 2 + 22, 748, txt, 84, 'Pen', TE_HAND) + '</g>')
    S, frame = line_piece('decl_consent', 'orange', dur, cam, world, ov)
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.2), slot=b - a, stills=[0.5, t76 + 0.6, tc1 + 0.2, tp1, dur - 0.05],
                labels=['IN CONGRESS', '1776', 'the consent of the governed', 'the people have to say yes', 'end'])


def p_question():
    stem, a, b = slot3('ch02_the_question', 'So when the United States', 'walking away from it')
    Wd = Words3(stem, t0=a)
    dur = round(b - a + 0.4, 2)
    t1, t2 = Wd.at('living up to'), Wd.at('walking away')
    c, x0, x1, y, size = consent_geom()
    hx, hy, hz = hold_cam()
    cam = Cam([(0.0, hx, hy, hz * 1.0), (dur, hx, hy, hz * 1.06)])
    S, frame = line_piece('decl_question', 'orange', dur, cam, lambda t: band(x0, x1, y, size, 1.0),
                          lambda t: q_strips(t, t1, t2, 'orange'), credit_until=2.5)
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.2), slot=b - a, stills=[0.4, t1 + 0.5, t2 + 0.5, dur - 0.05],
                labels=['the line, lit', 'LIVING UP TO IT?', 'WALKING AWAY?', 'end'])


def p_mark(n):
    """free silent inserts: hard cut to the lit line, the next mark draws; mark3 adds the loop and dips to black"""
    way = {1: 'orange', 2: 'black', 3: 'black'}[n]
    dur, dip = {1: (1.74, 0.0), 2: (1.74, 0.0), 3: (1.86, 0.45)}[n]
    total = round(dur + dip, 2)
    c, x0, x1, y, size = consent_geom()
    hx, hy, hz = hold_cam()
    cam = Cam([(0.0, hx, hy, hz), (total, hx, hy, hz * 1.04)])

    def world(t):
        o = band(x0, x1, y, size, 1.0)
        p = ease_out(clamp((t - 0.22) / 0.55))
        if n == 1:
            o += marks_svg(1, p)
        elif n == 2:
            o += marks_svg(2, p)
        else:
            o += marks_svg(2, 1.0, loop_p=ease_out(clamp((t - 0.22) / 0.7)))
        return o

    def ov(t):
        k = ease(clamp((t - dur) / dip)) if dip else 0.0
        return f'<rect x="-10" y="-10" width="1940" height="1100" fill="#000" opacity="{k:.3f}"/>' if k > 0 else ''
    S, frame = line_piece(f'decl_mark{n}', way, total, cam, world, ov, credit_until=-1.0)
    return dict(S=S, frame=frame, audio=None, slot=total, stills=[0.1, 0.6, 1.1, total - 0.05], labels=['cut in', 'the mark draws', 'drawn', 'end'])


def p_answer():
    stem, a, b = slot3('ch15_back_to_the_question', 'So was it a betrayal', 'They lost')
    Wd = Words3(stem, t0=a)
    dur = round(b - a + 0.4, 2)
    t1, t2 = Wd.at('betrayal of American'), Wd.at('or an expression')
    t_ans, t_some, t_lost = Wd.at('it was a betrayal'), Wd.at('some Americans said'), Wd.at('They lost')
    c, x0, x1, y, size = consent_geom()
    hx, hy, hz = hold_cam()
    cam = Cam([(0.0, hx, hy, hz), (dur, hx, hy, hz * 1.05)])
    S, frame = line_piece('decl_answer', 'teal', dur, cam, lambda t: band(x0, x1, y, size, 1.0) + marks_svg(2, 1.0, 1.0),
                          lambda t: q_strips(t, t1, t2, 'teal', dim1=clamp((t - t_ans) / 0.4)) + tabs6(t, t_some, t_lost),
                          credit_until=2.5)
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.2), slot=b - a,
                stills=[0.4, t1 + 0.5, t2 + 0.5, t_ans + 0.6, t_some + 0.9, dur - 0.05],
                labels=['all three marks', 'LIVING UP TO IT?', 'WALKING AWAY?', 'it was a betrayal', 'the six tabs', 'They lost'])


def p_he_has():
    stem, a, b = slot3('ch12_he_has_we_have', 'The Declaration of Independence', 'lives of our people')
    Wd = Words3(stem, t0=a)
    dur = round(b - a + 0.4, 2)
    c = c76()
    seq = 'He has plundered our seas, ravaged our Coasts, burnt our towns, and destroyed the lives of our people.'.split()
    i0, _ = Wd._find('He has plundered our seas')
    times = [(Wd.w[i0 + k]['s'] - a, Wd.w[i0 + k]['e'] - a) for k in range(len(seq))]
    g0 = [w for w in c.words('G0')][-5:]                  # He has plundered our seas,
    g1 = c.words('G1')[:13]                               # ravaged ... people.
    boxes = [('G0',) + w[1:] for w in g0] + [('G1',) + w[1:] for w in g1]
    assert len(boxes) == len(seq), (len(boxes), len(seq))
    Lg0, Lg1 = c.lines['G0'], c.lines['G1']
    t_one = Wd.at('One of them')
    z = 2.5
    cx0 = boxes[0][1] + 260
    xs1 = boxes[5][1] + 700 / z * 0.9
    cam = Cam([(0.0, c.w / 2, c.h / 2 - 60, 0.46), (t_one - 0.2, c.w / 2, c.h / 2 - 60, 0.5),
               (times[0][0] - 0.05, cx0, Lg0[1] - 10, z), (times[4][1], boxes[4][2] - 300, Lg0[1] - 10, z),
               (times[5][0] + 0.05, xs1, Lg1[1] - 30, z), (times[11][0], boxes[11][1] + 120, Lg1[1] - 30, z),
               (times[-1][1] + 0.2, boxes[-1][2] - 260, Lg1[1] - 30, z * 0.98), (dur, boxes[-1][2] - 270, Lg1[1] - 30, z * 1.0)])
    tb0, tb1 = times[8][0], times[10][1]                  # burnt our towns
    u0, u1 = boxes[8][1], boxes[10][2]

    def world(t):
        o = ''
        for ln, L in (('G0', Lg0), ('G1', Lg1)):
            edge = None
            for (bl, bx0, bx1), (s, e) in zip(boxes, times):
                if bl != ln or t < s - 0.04:
                    continue
                u = clamp((t - s + 0.04) / max(0.12, e - s))
                start = [bb for bb in boxes if bb[0] == ln][0][1]
                edge = (start, bx0 + (bx1 - bx0) * u)
            if edge:
                o += band(edge[0], edge[1], L[1], L[4], 1.0)
        if t >= tb0:
            y = Lg1[1]
            o += drawn(hand_path([(u0 - 4, y + 10), ((u0 + u1) / 2, y + 14), (u1 + 4, y + 9)]), ease_out((t - tb0) / (tb1 - tb0 + 0.1)), TE_HAND, 6)
        return o

    def ov(t):
        k = 1 - ease_out(clamp(t / 0.5))
        return f'<rect x="-10" y="-10" width="1940" height="1100" fill="#000" opacity="{k:.3f}"/>' if k > 0 else ''
    S, frame = line_piece('decl_he_has', 'black', dur, cam, world, ov, credit_until=4.5)
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.2), slot=b - a,
                stills=[1.0, t_one + 0.3, times[2][1], times[7][1], times[10][1] + 0.1, dur - 0.05],
                labels=['the card', 'One of them', 'He has plundered', 'ravaged our Coasts', 'burnt our towns', 'end'])


def p_two_declarations():
    """#14 ch 3: the 1776 card behind on the left, the Acta (cover + the ruled text page) over it on the right; the camera
    pushes into the Acta's protection phrase as it is said; the English on a tape"""
    stem = 'ch03_the_ally'
    W0 = Words3(stem)
    a = W0.at('and it put the new') - 0.15
    Wd = Words3(stem, t0=a)
    b = a + Wd.end('United States.')
    dur = round(b - a + 0.4, 2)
    t_under, t_prot, t_of = Wd.at('under the protection'), Wd.at('protection of'), Wd.end('protection of')
    t_us0, t_us1 = Wd.at('the United States.'), Wd.end('United States.')
    c1, cv, pg = c76(), acta_cover(), acta_page()
    P76 = Place(c1, 600, 570, rot=-4.0, k=0.56)
    PCV = Place(cv, 1240, 500, rot=5.0, k=0.82)
    PPG = Place(pg, 1330, 610, rot=-2.0, k=0.82)
    S = new_stage('decl_two_declarations', dur, 'orange')
    write_world(S, [(P76, 'M76'), (PCV, 'MCV')])
    i = S.static.index('<g id="OV"></g>')
    S.static.insert(i, '<g id="PG"></g>')
    pg_svg = place_svg(PPG, 'MPG')
    k0x0, k0x1, k0y, ks = pg.phrase('K0', KEY_ES[0])
    k1x0, k1x1, k1y, _ = pg.phrase('K1', KEY_ES[1])
    k2x0, k2x1, k2y, _ = pg.phrase('K2', KEY_ES[2].rstrip(','))
    fx, fy = PPG.world((k1x0 + k1x1) / 2 + 20, k1y - 40)
    cam = Cam([(0.0, 990, 590, 0.74), (0.35, 990, 590, 0.745), (t_under - 0.1, fx, fy + 120, 1.75), (dur, fx, fy + 110, 1.85)])
    TR = ['\u201cTHE MIGHTY AND HUMANE', 'NORTH AMERICAN NATION\u201d']

    def frame(t):
        tq = t
        sl = ease_out(clamp(t / 0.45), 3)
        pgt = f'translate({(1 - sl) * 900:.1f},{(1 - sl) * 40:.1f}) rotate({(1 - sl) * 6:.2f} 1330 610)'
        m = band(k0x0, k0x1, k0y, ks, (tq - t_under) / max(0.3, t_of - t_under))
        m += band(k1x0, k1x1, k1y, ks, (tq - t_us0) / max(0.25, (t_us1 - t_us0) * 0.6))
        m += band(k2x0, k2x1, k2y, ks, (tq - t_us0 - (t_us1 - t_us0) * 0.6) / 0.3)
        ov = tape(70, 60, 'KAWIT, JUNE 12, 1898', 40, 'orange', rot=-2, u=clamp((t - 0.1) / 0.25),
                  sub='ACTA DE LA PROCLAMACI\u00d3N DE LA INDEPENDENCIA')
        ov += tape(960, 800, '', 52, 'black', rot=-1.5, u=clamp((t - t_prot - 0.1) / 0.3), anchor='middle', lines=TR,
                   sub='IN ENGLISH, FROM THE SPANISH', dark=True)
        cx, cy, z = cam.at(t)
        lx, ly = cam.screen(t, *P76.world(900, 2120))
        ov += tape(lx - 150, ly - 40, 'PHILADELPHIA, 1776', 36, 'orange', rot=3, u=clamp((t - 0.2) / 0.25) * (1 - clamp((t - 1.0) / 0.3)))
        ov += credit('REDRAWN AFTER THE ACTA (1898, NATIONAL LIBRARY OF THE PHILIPPINES) AND THE DECLARATION (STONE ENGRAVING, 1823)')
        return {'t': {'WORLD': cam.tf(t), 'GRID': grid_tf(cam, t), 'PG': cam.tf(t) + ' ' + pgt},
                'h': {'MPG': m, 'OV': ov}}
    # the page group: static content with its own transform (camera + slide)
    S.static[S.static.index('<g id="PG"></g>')] = f'<g id="PG">{pg_svg}</g>'
    return dict(S=S, frame=frame, audio=(wav(stem), a, b + 0.2), slot=b - a,
                stills=[0.05, 0.5, t_under + 0.1, t_of + 0.1, t_us1, dur - 0.05],
                labels=['cut in', 'the two declarations', '"under the protection', 'of" -> the tape', 'the United States', 'end'])


PIECES = {'decl_two_declarations': p_two_declarations, 'decl_consent': p_consent, 'decl_question': p_question,
          'decl_mark1': lambda: p_mark(1), 'decl_mark2': lambda: p_mark(2), 'decl_mark3': lambda: p_mark(3),
          'decl_he_has': p_he_has, 'decl_answer': p_answer}


# ====================================================================================== render
def contact(pngs, labels, out):
    from PIL import Image, ImageDraw, ImageFont
    w, h = 640, 360
    cols = 3
    rows = -(-len(pngs) // cols)
    sheet = Image.new('RGB', (cols * w, rows * (h + 34)), (14, 13, 12))
    f = ImageFont.truetype(os.path.join(P.FONTDIR, 'IBMPlexMono-full.ttf'), 20)
    d = ImageDraw.Draw(sheet)
    for i, (p, l) in enumerate(zip(pngs, labels)):
        im = Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS)
        x, y = (i % cols) * w, (i // cols) * (h + 34)
        sheet.paste(im, (x, y))
        d.text((x + 10, y + h + 6), l, font=f, fill=(230, 225, 215))
    sheet.save(out, quality=88)
    return out


def run(name, test=None):
    R = PIECES[name]()
    S, frame = R['S'], R['frame']
    S.write(frame)
    od = os.path.join(OUT, name)
    os.makedirs(od, exist_ok=True)
    if test is not None:
        R['stills'] = test
        R['labels'] = [f'{x:.2f}' for x in test]
    out = os.path.join(od, f'{name}.mp4')
    if test is None:
        audio = None
        if R['audio']:
            wv, a, b = R['audio']
            nxt = [w['s'] for w in json.load(open(wv.replace('.wav', '.words.json'), encoding='utf-8'))['words'] if w['s'] > b - 0.15]
            b = min(b, (nxt[0] - 0.04) if nxt else b)
            audio = (wv, a, b)
        S.render(out, audio=audio, chunks=4)
    # stills from the frames folder (or a one-off frame set)
    fdir = os.path.join(S.dir, 'f')
    if test is not None:
        nf = S.nf
        keep = [min(nf - 1, int(round(x * FPS))) for x in test]
        lines = open(os.path.join(S.dir, 'frames.ndjson')).read().splitlines()
        open(os.path.join(S.dir, 'frames.ndjson'), 'w').write('\n'.join(lines[k] for k in keep) + '\n')
        S.nf = len(keep)
        S.frames(chunks=1)
    pngs = []
    for j, ts in enumerate(R['stills']):
        fi = j if test is not None else min(S.nf - 1, int(round(ts * FPS)))
        src = os.path.join(fdir, f'{fi:04d}.png')
        dst = os.path.join(od, f'{name}_{ts:05.2f}.png')
        shutil.copy(src, dst)
        pngs.append(dst)
    sheet = contact(pngs, [f'{ts:5.2f}s  {l}' for ts, l in zip(R['stills'], R['labels'])], os.path.join(od, f'{name}_contact.jpg'))
    if test is None:
        pr = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,r_frame_rate',
                                        '-of', 'json', out], capture_output=True, text=True).stdout)
        d = float(pr['format']['duration'])
        msg = f'{name}\t{S.dur:.2f}\tslot {R["slot"]:.2f}\t({S.dur - R["slot"]:+.2f})\tffprobe {d:.2f}\t{[s["codec_type"] for s in pr["streams"]]}'
        print(msg, flush=True)
        open(os.path.join(P.BUILD, 'render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
        shutil.rmtree(fdir, ignore_errors=True)
    return sheet


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    test = None
    if '--test' in sys.argv:
        i = sys.argv.index('--test')
        test = [float(x) for x in sys.argv[i + 1:]]
        args = [x for x in sys.argv[1:i] if not x.startswith('--')]
    for n in args or list(PIECES):
        print(run(n, test))
