"""Shared pieces for the Ep 2 flat-map explainers (owner: explainers A; #1 title, #2 cuba_spain, #3 farms, #7 pressure,
#8 two_cards, #11 guam, #14 paris). Import after ex_style:

  from ex_maps import *

  Carib          the one Caribbean-and-Atlantic projection (Natural Earth 1:50m land, ep1/assets/geo/ne_50m_land.geojson),
                 Florida, the Bahamas, Cuba, Hispaniola, Puerto Rico, the Atlantic and Spain on a single sheet. Equirectangular
                 with longitudes scaled by cos 25 deg, 36 world px a degree of latitude. M = Carib() is the sheet.
  sheet_svg()    the period sheet: dark sea with a paper grain, a faint graticule and rhumb lines from a compass rose, coastal
                 water-lines, bone land, mountain hachures, sea lettering in IM Fell, a checkered neatline and the teal frame
  Cam            a glide camera over the sheet (monotone spline, zoom in log space, a slow drift so holds never freeze);
                 cam.state(t) gives .tf (the sheet transform) and .p(x, y, d) (world -> screen, d = float height for parallax)
  strip/place/card_label/pin  screen-space type and marks with measured widths (PIL reads the same TTFs the browser loads)
  Reads          the reading-time ledger: every text is logged with when it is fully shown and when it starts to leave;
                 check() fails loudly if any is short of read_time() (4 s for key claims)
  finish()       write frames, render (anim_render.mjs), finish (encode.py), lay the chapter narration under it, export the
                 mp4 and review stills to OUT
"""
import json, math, os, shutil, subprocess, sys
from ex_style import *                      # noqa: F401,F403
from ex_style import EP2, BUILD, OUT, read_time
import vkit as _vk
from kit import Spline, ROOT as KROOT, FONTS, fam, clamp, ease_out, back_out, step12, W, H, FPS
from xml.sax.saxutils import escape
from PIL import ImageFont

KIT = _vk.KIT
GEO = os.path.abspath(os.path.join(EP2, '..', 'ep1', 'assets', 'geo', 'ne_50m_land.geojson'))
SEA, SEA_D, SEA_L = '#1e1c18', '#0d0c09', '#2a2721'
LAND, LAND_D, LAND_S = '#e6dccb', '#a89f8e', '#c9bea9'          # bone land, its offset shade, its coast line
DESK_C = '#16140f'


def ease_io(u):
    u = clamp(u)
    return 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2


def lerp(a, b, u):
    return a + (b - a) * u


def mix(c1, c2, u):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return '#' + ''.join(f'{int(round(lerp(x, y, clamp(u)))):02x}' for x, y in zip(a, b))


# ================================================================ type measured from the real font files
_FONT_CACHE = {}


def tw(s, size, family='Abril', spacing=0.0):
    """the advance width of s in px, from the same TTF the page loads (so strips fit and the safe frame holds)"""
    key = (family, int(round(size * 4)))
    f = _FONT_CACHE.get(key)
    if f is None:
        f = ImageFont.truetype(os.path.join(KROOT, 'fonts', FONTS[family]), size=max(1, int(round(size * 4))))
        _FONT_CACHE[key] = f
    return f.getlength(s) / 4 + spacing * max(0, len(s) - 1)


def T(x, y, s, size, family='Inter8', fill=CREAM, anchor='start', ls=0.0, halo=None, hw=6, op=1.0, extra=''):
    h = (f' stroke="{halo}" stroke-width="{hw}" paint-order="stroke" stroke-linejoin="round"' if halo else '')
    o = f' opacity="{op:.3f}"' if op < 0.999 else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam(family)}" font-size="{size:.1f}" fill="{fill}" text-anchor="{anchor}"'
            f' letter-spacing="{ls}"{h}{o} xml:space="preserve" {extra}>{escape(s)}</text>')


SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 96, 1920 - 96, 54, 1080 - 54


def strip(x, y, s, size=44, prog=1.0, rot=-2.0, fill=ORANGE, ink=INK, anchor='start', shadow=True, safe=True):
    """the channel's Highlight strip (Abril caps on a torn orange strip that wipes on from the left), width measured;
    (x, y) is the text baseline at `anchor`. Kept inside the safe frame."""
    s = s.upper()
    pad = size * 0.28
    wt = tw(s, size, 'Abril')
    w = wt + 2 * pad
    hh = size * 1.18
    x0 = x if anchor == 'start' else (x - w / 2 if anchor == 'middle' else x - w)
    if safe:
        x0 = min(max(x0, SAFE_X0 + 4), SAFE_X1 - 4 - w)
        y = min(max(y, SAFE_Y0 + hh * 0.86 + 4), SAFE_Y1 - hh * 0.2 - 4)
    p = clamp(prog)
    if p <= 0:
        return ''
    cid = f'st{abs(hash((s, round(x0), round(y)))) % 10 ** 8}'
    o = f'<g transform="rotate({rot} {x0 + w / 2:.1f} {y:.1f})"><clipPath id="{cid}"><rect x="{x0 - 10:.1f}" y="{y - hh * 1.2:.1f}" width="{(w + 20) * p:.1f}" height="{hh * 1.8:.1f}"/></clipPath>'
    o += f'<g clip-path="url(#{cid})">'
    if shadow:
        o += f'<rect x="{x0 + 5:.1f}" y="{y - hh * 0.86 + 7:.1f}" width="{w:.1f}" height="{hh:.1f}" fill="#000" opacity="0.45" filter="url(#soft4)"/>'
    o += f'<rect x="{x0:.1f}" y="{y - hh * 0.86:.1f}" width="{w:.1f}" height="{hh:.1f}" fill="{fill}" filter="url(#tear)"/>'
    o += T(x0 + pad, y, s, size, 'Abril', ink) + '</g></g>'
    return o


def strip_w(s, size=44):
    return tw(s.upper(), size, 'Abril') + 2 * size * 0.28


def place(x, y, s, size=30, fill=CREAM, anchor='middle', op=1.0, ls=3.0, family='Plex'):
    """a place name on the map: mono caps, letter-spaced, with a dark halo so it reads on land or sea"""
    if op <= 0.003:
        return ''
    return T(x, y, s.upper(), size, family, fill, anchor, ls=ls, halo='#0d0c09', hw=7, op=op)


def card_label(lines, size=40, w=None, fill=CREAM, ink=INK, edge=None, pad=26, family='Inter8', ls=1.5):
    """a paper card with one or more lines of type, centred on 0,0, with a soft shadow beneath (draw it with g())"""
    lw = max(tw(l, size, family, ls) for l in lines)
    w = w or lw + 2 * pad + (14 if edge else 0)
    lh = size * 1.22
    h = lh * len(lines) + pad * 1.3
    o = (f'<rect x="{-w / 2 + 10:.1f}" y="{-h / 2 + 16:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="#000" opacity="0.5" filter="url(#soft)"/>'
         f'<rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{fill}"/>'
         f'<rect x="{-w / 2:.1f}" y="{h / 2 - 7:.1f}" width="{w:.1f}" height="7" rx="3" fill="#000" opacity="0.12"/>')
    if edge:
        o += f'<rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="14" height="{h:.1f}" rx="3" fill="{edge}"/>'
    x0 = (7 if edge else 0)
    for i, l in enumerate(lines):
        y = -h / 2 + pad * 0.65 + lh * (i + 0.8)
        o += T(x0, y, l, size, family, ink, 'middle', ls=ls)
    return o, w, h


def g(x, y, s, body, rot=0.0, op=1.0):
    if s <= 0.001 or op <= 0.001:
        return ''
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot:.2f}) scale({s:.4f})" opacity="{op:.3f}">{body}</g>'


def pop(t, t0, d=0.34, s=1.6):
    return back_out((step12(t) - t0) / d, s) if t >= t0 else 0.0


def qpop(t, t0, d=0.5, s=0.9):
    """a calmer pop for things that should not bounce much"""
    return back_out((step12(t) - t0) / d, s) if t >= t0 else 0.0


def fade(t, t0, d=0.3):
    return clamp((t - t0) / d)


def pin(fill, shade, k=1.0):
    """a map pin, its tip at 0,0"""
    return (f'<g transform="scale({k})"><ellipse cx="2" cy="1" rx="11" ry="4" fill="#000" opacity="0.45" filter="url(#soft4)"/>'
            f'<path d="M0,0 C-6,-16 -22,-28 -22,-46 A22,22 0 1,1 22,-46 C22,-28 6,-16 0,0 z" fill="#000" opacity="0.35" transform="translate(5,6)"/>'
            f'<path d="M0,0 C-6,-16 -22,-28 -22,-46 A22,22 0 1,1 22,-46 C22,-28 6,-16 0,0 z" fill="{shade}"/>'
            f'<path d="M0,-2 C-5,-16 -20,-28 -20,-46 A20,20 0 0,1 8,-64 A22,22 0 0,0 -10,-46 C-10,-28 -3,-14 0,-2 z" fill="{fill}"/>'
            f'<path d="M0,0 C-6,-16 -22,-28 -22,-46 A22,22 0 1,1 22,-46 C22,-28 6,-16 0,0 z" fill="{fill}" opacity="0.85"/>'
            f'<circle cy="-46" r="8.5" fill="{SEA}"/></g>')


def drop_pin(t, t0, x, y, fill, shade, k=1.0):
    """a pin that drops in on twos, squashes, and leaves a ring where it lands (screen space)"""
    if t < t0:
        return ''
    u = (step12(t) - t0) / 0.25
    dy = -90 * (1 - ease_out(clamp(u), 2))
    sq = 1.0 if u < 1 else 1 + 0.12 * math.exp(-(u - 1) * 3) * math.cos((u - 1) * 9)
    o = ''
    if 1 <= u < 3.2:
        r = 10 + (u - 1) * 16
        o += f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r:.1f}" ry="{r * 0.4:.1f}" fill="none" stroke="{fill}" stroke-width="3" opacity="{0.8 * (1 - (u - 1) / 2.2):.3f}"/>'
    return o + f'<g transform="translate({x:.1f},{y + dy:.1f}) scale({1 / sq:.3f},{sq:.3f})">{pin(fill, shade, k)}</g>'


def ring(x, y, u, r0=14, r1=70, color=CORAL, w=5):
    """an expanding ring, u 0..1"""
    if not 0 < u < 1:
        return ''
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{lerp(r0, r1, ease_out(u)):.1f}" fill="none" stroke="{color}" stroke-width="{w}" opacity="{1 - u:.3f}"/>'


def dotted(pts, prog, color=TEAL, w=6, gap=16, op=1.0, halo=True):
    """a screen-space dotted line through pts (a polyline), drawn on to prog 0..1, with a dark halo under it"""
    if prog <= 0 or len(pts) < 2:
        return ''
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.dist(a, b))
    tot = L[-1] * clamp(prog)
    d = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    for i in range(1, len(pts)):
        if L[i] <= tot:
            d += f' L{pts[i][0]:.1f},{pts[i][1]:.1f}'
        else:
            u = (tot - L[i - 1]) / max(1e-6, L[i] - L[i - 1])
            d += f' L{lerp(pts[i - 1][0], pts[i][0], u):.1f},{lerp(pts[i - 1][1], pts[i][1], u):.1f}'
            break
    o = ''
    if halo:
        o += f'<path d="{d}" fill="none" stroke="#0d0c09" stroke-width="{w + 6}" stroke-linecap="round" stroke-dasharray="0.1 {gap}" opacity="{0.6 * op:.3f}"/>'
    o += f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="0.1 {gap}" opacity="{op:.3f}"/>'
    return o


def bez(p0, p1, bow=0.18, n=48):
    """points along a gentle arc from p0 to p1 (bowing to the left of travel by `bow` of its length)"""
    mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
    dx, dy = p1[0] - p0[0], p1[1] - p0[1]
    c = (mx + dy * bow, my - dx * bow)
    out = []
    for i in range(n + 1):
        u = i / n
        out.append(((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * c[0] + u * u * p1[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * c[1] + u * u * p1[1]))
    return out


# ================================================================ the reading-time ledger
class Reads:
    """log every on-screen text: add(text, t_full, t_leave, key) (t_leave None = stays to the end)"""

    def __init__(self, name):
        self.name, self.items = name, []

    def add(self, s, t_full, t_leave=None, key=False):
        self.items.append((s, t_full, t_leave, key))
        return t_full + read_time(s, 4.0 if key else 2.5)

    def check(self, dur):
        bad, lines = [], []
        for s, a, b, key in self.items:
            b = dur if b is None else b
            need = read_time(s, 4.0 if key else 2.5)
            ok = b - a >= need - 1e-6
            lines.append(f'  {"ok " if ok else "SHORT"} {s!r:44} shown {a:6.2f}  leaves {b:6.2f}  on {b - a:5.2f} s  needs {need:4.2f}')
            if not ok:
                bad.append(s)
        print(f'reading time, {self.name}:\n' + '\n'.join(lines))
        if bad:
            raise SystemExit(f'{self.name}: text leaves too early: {bad}')
        return lines


# ================================================================ the coastlines, one projection
BOX = (-104.0, 2.0, 10.0, 52.0)               # bake window (lon0, lat0, lon1, lat1), larger than the sheet
SHEET_B = (-98.0, 7.0, 4.0, 48.0)             # the sheet (lon0, lat0, lon1, lat1)
KDEG = 36.0                                   # world px per degree of latitude
COSL = math.cos(math.radians(25))


def _clip_ring(ring, box):
    """Sutherland-Hodgman against a lon/lat rectangle"""
    lon0, lat0, lon1, lat1 = box
    edges = [(lambda p: p[0] >= lon0, lambda a, b: (lon0, a[1] + (b[1] - a[1]) * (lon0 - a[0]) / (b[0] - a[0]))),
             (lambda p: p[0] <= lon1, lambda a, b: (lon1, a[1] + (b[1] - a[1]) * (lon1 - a[0]) / (b[0] - a[0]))),
             (lambda p: p[1] >= lat0, lambda a, b: (a[0] + (b[0] - a[0]) * (lat0 - a[1]) / (b[1] - a[1]), lat0)),
             (lambda p: p[1] <= lat1, lambda a, b: (a[0] + (b[0] - a[0]) * (lat1 - a[1]) / (b[1] - a[1]), lat1))]
    pts = ring
    for inside, cross in edges:
        if not pts:
            break
        out = []
        for i, cur in enumerate(pts):
            prev = pts[i - 1]
            if inside(cur):
                if not inside(prev):
                    out.append(cross(prev, cur))
                out.append(cur)
            elif inside(prev):
                out.append(cross(prev, cur))
        pts = out
    return pts


def coast():
    cache = os.path.join(BUILD, 'geo_carib.json')
    if os.path.exists(cache) and os.path.getmtime(cache) > os.path.getmtime(__file__) - 1e9:
        return json.load(open(cache))
    d = json.load(open(GEO))
    rings = []
    for f in d['features']:
        gm = f['geometry']
        polys = gm['coordinates'] if gm['type'] == 'MultiPolygon' else [gm['coordinates']]
        for p in polys:
            r = [tuple(x) for x in p[0]]
            lo = [a for a, b in r]
            la = [b for a, b in r]
            if max(lo) < BOX[0] or min(lo) > BOX[2] or max(la) < BOX[1] or min(la) > BOX[3]:
                continue
            c = _clip_ring(r, BOX)
            if len(c) >= 4:
                rings.append([[round(a, 4), round(b, 4)] for a, b in c])
    os.makedirs(BUILD, exist_ok=True)
    json.dump(rings, open(cache, 'w'))
    return rings


def smooth_path(pts, closed=True):
    """Catmull-Rom through the points as cubic Beziers (the 1:50m coast stays round when the camera pushes in)"""
    n = len(pts)
    if n < 5:
        return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ('z' if closed else '')
    o = f'M{pts[0][0]:.1f},{pts[0][1]:.1f}'
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        if not closed:
            p0 = pts[max(0, i - 1)]
            p3 = pts[min(n - 1, i + 2)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        o += f' C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}'
    return o + ('z' if closed else '')


# places used across the episode (lon, lat)
PL = {'Havana': (-82.36, 23.13), 'Key West': (-81.78, 24.56), 'Miami': (-80.19, 25.77), 'Tampa': (-82.46, 27.95),
      'Santiago': (-75.82, 20.02), 'Madrid': (-3.70, 40.42), 'Cadiz': (-6.29, 36.53), 'La Coruna': (-8.40, 43.37),
      'Demajagua': (-77.12, 20.30), 'Baire': (-76.31, 20.15), 'San Juan': (-66.11, 18.47), 'Washington': (-77.04, 38.90),
      'New York': (-74.0, 40.71)}

# Spain's land border as a clip (generous in the sea, close along Portugal and the Pyrenees; Balearics in, Morocco out)
SPAIN_CLIP = [(-10.5, 44.6), (-1.79, 44.6), (-1.79, 43.37), (-1.40, 43.10), (-0.70, 42.86), (0.70, 42.82), (1.45, 42.60),
              (1.73, 42.50), (2.65, 42.36), (3.17, 42.43), (5.5, 42.5), (5.5, 38.0), (-2.0, 36.3), (-5.25, 36.02),
              (-5.75, 35.98), (-6.6, 36.0), (-7.40, 36.6), (-7.40, 37.20), (-7.51, 37.55), (-7.25, 37.95), (-7.00, 38.03),
              (-7.32, 38.44), (-7.03, 38.98), (-7.52, 39.66), (-7.02, 39.68), (-6.86, 40.27), (-6.93, 41.02), (-6.59, 41.24),
              (-6.21, 41.58), (-6.62, 41.93), (-7.42, 41.80), (-8.16, 41.86), (-8.88, 41.88), (-10.5, 41.88)]
# the United States east of the sheet's edge: Rio Grande up to the Canadian line, the Bahamas left out (Florida's east coast)
US_CLIP = [(-105, 31.8), (-104.5, 29.7), (-103.0, 29.0), (-101.4, 29.8), (-99.5, 27.5), (-97.6, 26.0), (-97.14, 25.95), (-96, 25.0),
           (-84.0, 24.0), (-81.9, 24.3), (-80.0, 24.6), (-79.75, 25.3), (-79.75, 27.2), (-79.0, 28.5), (-60, 33),
           (-60, 44.6), (-66.9, 44.75), (-67.8, 45.7), (-67.8, 47.1), (-69.2, 47.45), (-70.3, 45.9), (-71.5, 45.0),
           (-74.7, 45.0), (-76.4, 44.2), (-79.2, 43.4), (-79.0, 42.8), (-82.5, 41.7), (-83.1, 42.1), (-82.4, 43.0),
           (-84.7, 46.5), (-89.6, 48.0), (-95.2, 49.0), (-105, 49.0)]
# Puerto Rico and the Bahamas boxes (for picking rings)
CUBA_BOX = (-85.2, 19.7, -74.0, 23.4)
PR_BOX = (-67.4, 17.8, -65.5, 18.6)


class Carib:
    """the sheet: equirectangular, longitudes scaled by cos 25 deg; world px; the sheet is (0, 0, self.w, self.h)"""

    def __init__(self, b=SHEET_B, k=KDEG):
        self.b, self.k = b, k
        self.w = (b[2] - b[0]) * COSL * k
        self.h = (b[3] - b[1]) * k
        self.rings = coast()

    def xy(self, lon, lat=None):
        if lat is None:
            lon, lat = PL[lon] if isinstance(lon, str) else lon
        return ((lon - self.b[0]) * COSL * self.k, (self.b[3] - lat) * self.k)

    def ring_path(self, ring, smooth=True):
        pts = [self.xy(a, b) for a, b in ring]
        return smooth_path(pts) if smooth and len(pts) > 6 else 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'z'

    def land_path(self, box=None):
        d = ''
        b = self.b
        for r in self.rings:
            lo = [a for a, _ in r]
            la = [x for _, x in r]
            if max(lo) < b[0] - 1 or min(lo) > b[2] + 1 or max(la) < b[1] - 1 or min(la) > b[3] + 1:
                continue
            if box:
                lo = [a for a, b in r]
                la = [b for a, b in r]
                if not (box[0] <= min(lo) and max(lo) <= box[2] and box[1] <= min(la) and max(la) <= box[3]):
                    continue
            d += self.ring_path(r)
        return d

    def poly(self, lonlat):
        return 'M' + ' L'.join('%.1f,%.1f' % self.xy(a, b) for a, b in lonlat) + 'z'

    def centroid(self, box):
        return self.xy((box[0] + box[2]) / 2, (box[1] + box[3]) / 2)


def mountains(m, spots, size=16, color=LAND_D):
    """period hachure hills: little inverted Vs with a shaded flank (world space, static)"""
    o = ''
    for (lon, lat, n, spread) in spots:
        cx, cy = m.xy(lon, lat)
        for i in range(n):
            a = i * 2.39996
            r = spread * math.sqrt((i + 0.5) / n)
            x, y = cx + r * math.cos(a) * 1.8, cy + r * math.sin(a) * 0.7
            s = size * (0.75 + 0.5 * ((i * 37) % 10) / 10)
            o += (f'<path d="M{x - s:.1f},{y:.1f} L{x:.1f},{y - s * 0.95:.1f} L{x + s:.1f},{y:.1f}" fill="none" stroke="{color}" stroke-width="1.6" stroke-linejoin="round"/>'
                  f'<path d="M{x:.1f},{y - s * 0.95:.1f} L{x + s:.1f},{y:.1f} L{x + s * 0.2:.1f},{y:.1f} z" fill="{color}" opacity="0.45"/>')
    return o


def compass(cx, cy, r, color=BONE, op=0.5):
    """a period compass rose (no letters except a small N)"""
    o = f'<g transform="translate({cx:.1f},{cy:.1f})" opacity="{op}">'
    o += f'<circle r="{r:.1f}" fill="none" stroke="{color}" stroke-width="3"/><circle r="{r * 0.9:.1f}" fill="none" stroke="{color}" stroke-width="1.5"/>'
    for i in range(32):
        a = math.radians(i * 11.25)
        l1 = r * (0.9 if i % 2 == 0 else 0.94)
        o += f'<line x1="{math.sin(a) * l1:.1f}" y1="{-math.cos(a) * l1:.1f}" x2="{math.sin(a) * r:.1f}" y2="{-math.cos(a) * r:.1f}" stroke="{color}" stroke-width="2"/>'
    for i, (L, wd) in enumerate([(0.86, 0.13), (0.62, 0.1)]):
        for k in range(4):
            a = math.radians(k * 90 + i * 45)
            tip = (math.sin(a) * r * L, -math.cos(a) * r * L)
            lft = (math.sin(a - math.pi / 2) * r * wd, -math.cos(a - math.pi / 2) * r * wd)
            rgt = (-lft[0], -lft[1])
            o += f'<path d="M{tip[0]:.1f},{tip[1]:.1f} L{lft[0]:.1f},{lft[1]:.1f} L0,0 z" fill="{color}"/>'
            o += f'<path d="M{tip[0]:.1f},{tip[1]:.1f} L{rgt[0]:.1f},{rgt[1]:.1f} L0,0 z" fill="{color}" opacity="0.45"/>'
    o += f'<circle r="{r * 0.06:.1f}" fill="{SEA}" stroke="{color}" stroke-width="2"/>'
    o += T(0, -r * 1.08, 'N', r * 0.26, 'Fell', color, 'middle')
    return o + '</g>'


def sea_texture(path, w, h, seed=5):
    """a dark paper-grain sea (made once, PIL/numpy): low-frequency mottling plus fine grain, slightly lighter centre"""
    import numpy as np
    from PIL import Image
    if os.path.exists(path):
        return path
    rng = np.random.default_rng(seed)
    W2, H2 = int(w // 2), int(h // 2)

    def noise(sc):
        a = rng.standard_normal((max(2, H2 // sc), max(2, W2 // sc))).astype(np.float32)
        return np.asarray(Image.fromarray(((a * 0.25 + 0.5).clip(0, 1) * 255).astype(np.uint8)).resize((W2, H2), Image.BICUBIC), np.float32) / 255 - 0.5
    n = noise(60) * 0.5 + noise(14) * 0.3 + noise(1) * 0.35
    yy, xx = np.mgrid[0:H2, 0:W2].astype(np.float32)
    r = np.hypot((xx - W2 / 2) / (W2 / 2), (yy - H2 / 2) / (H2 / 2))
    base = np.array([0x22, 0x20, 0x1b], np.float32)
    lum = 1.0 + 0.10 * n - 0.10 * np.clip(r - 0.4, 0, 1)
    img = np.clip(base[None, None, :] * lum[..., None], 0, 255).astype(np.uint8)
    Image.fromarray(img).save(path)
    return path


def sheet_svg(S, m, fills='', frame=TEAL, extra_mountains=True, lettering=True, neat=True, nested=False):
    """the static Caribbean-and-Atlantic sheet in world px (0, 0, m.w, m.h), on the desk, with its shadow"""
    tex = sea_texture(os.path.join(BUILD, f'carib_sea_{int(m.w)}x{int(m.h)}.png'), m.w, m.h)
    href = S.img(tex)
    land = m.land_path()
    W_, H_ = m.w, m.h
    cid = f'sheetclip{int(W_)}x{int(H_)}'
    o = f'<clipPath id="{cid}"><rect x="0" y="0" width="{W_:.1f}" height="{H_:.1f}"/></clipPath>'
    if not nested:
        o += (f'<rect x="18" y="30" width="{W_:.1f}" height="{H_:.1f}" fill="#000" opacity="0.6" filter="url(#soft)"/>'
              f'<rect x="-10" y="-10" width="{W_ + 20:.1f}" height="{H_ + 20:.1f}" fill="#0d0c09"/>')
    o += (f'<image href="{href}" x="0" y="0" width="{W_:.1f}" height="{H_:.1f}" preserveAspectRatio="none"/>'
          f'<g clip-path="url(#{cid})">')
    # graticule every 5 deg, faint; rhumb lines from the compass rose
    for lon in range(int(math.ceil(m.b[0] / 5) * 5), int(m.b[2]) + 1, 5):
        x, _ = m.xy(lon, 0)
        o += f'<line x1="{x:.1f}" y1="0" x2="{x:.1f}" y2="{H_:.1f}" stroke="{BONE}" stroke-width="1.6" opacity="0.07"/>'
    for lat in range(int(math.ceil(m.b[1] / 5) * 5), int(m.b[3]) + 1, 5):
        _, y = m.xy(0, lat)
        o += f'<line x1="0" y1="{y:.1f}" x2="{W_:.1f}" y2="{y:.1f}" stroke="{BONE}" stroke-width="1.6" opacity="0.07"/>'
    _, ytc = m.xy(0, 23.44)                               # the Tropic of Cancer, dashed, as period sheets mark it
    o += f'<line x1="0" y1="{ytc:.1f}" x2="{W_:.1f}" y2="{ytc:.1f}" stroke="{BONE}" stroke-width="2" stroke-dasharray="18 12" opacity="0.10"/>'
    cx, cy = m.xy(*getattr(m, 'rose', (-47, 21)))
    for i in range(16):
        a = math.radians(i * 22.5)
        o += f'<line x1="{cx:.1f}" y1="{cy:.1f}" x2="{cx + math.cos(a) * 5000:.1f}" y2="{cy + math.sin(a) * 5000:.1f}" stroke="{BONE}" stroke-width="1.4" opacity="0.045"/>'
    # coastal water-lines (two rings), the land's offset shade, the land, a thin coast line
    o += (f'<path d="{land}" fill="none" stroke="{SEA_L}" stroke-width="36" stroke-linejoin="round" opacity="0.9"/>'
          f'<path d="{land}" fill="none" stroke="{SEA}" stroke-width="32" stroke-linejoin="round"/>'
          f'<path d="{land}" fill="none" stroke="#3a362e" stroke-width="20" stroke-linejoin="round"/>'
          f'<path d="{land}" fill="none" stroke="{SEA}" stroke-width="16.5" stroke-linejoin="round"/>'
          f'<path d="{land}" fill="{LAND_D}" transform="translate(3,5)"/>'
          f'<path d="{land}" fill="{LAND}" stroke="{LAND_S}" stroke-width="1.6" stroke-linejoin="round"/>')
    o += fills                                          # the explainer's own fills (Cuba, Spain...), inside the sheet
    if extra_mountains:
        o += mountains(m, [(-76.4, 20.08, 9, 26), (-80.1, 21.95, 4, 10), (-83.6, 22.55, 3, 9), (-71.0, 19.0, 8, 26),
                           (-72.5, 18.35, 3, 9), (-66.5, 18.18, 3, 8), (-4.0, 40.4, 10, 60), (-3.4, 37.15, 4, 18),
                           (0.5, 42.6, 4, 24), (-81.5, 37.5, 12, 80), (-5.0, 31.6, 8, 60)], 8)
    o += '</g>'
    if lettering:                                       # period sea lettering, faint, in IM Fell italic
        def sea_word(lon, lat, s, size, sp=14, op=0.3):
            x, y = m.xy(lon, lat)
            return T(x, y, s, size, 'FellI', BONE, 'middle', ls=sp, op=op)
        for (lon, lat, s_, size, sp) in getattr(m, 'seas', [(-41, 33, 'ATLANTIC  OCEAN', 74, 22), (-91, 24.6, 'GULF OF MEXICO', 40, 8),
                                                       (-69.5, 13.6, 'CARIBBEAN  SEA', 50, 12)]):
            o += sea_word(lon, lat, s_, size, sp)
        o += compass(cx, cy, 120, BONE, 0.32)
    if neat:                                            # the checkered neatline and the teal frame
        o += f'<rect x="10" y="10" width="{W_ - 20:.1f}" height="{H_ - 20:.1f}" fill="none" stroke="{BONE}" stroke-width="2" opacity="0.35"/>'
        seg = m.k * COSL * (1 if m.k < 100 else 0.25)
        segy = m.k * (1 if m.k < 100 else 0.25)
        n = int(W_ // seg) + 1
        for i in range(n):
            if i % 2 == 0:
                o += f'<rect x="{i * seg:.1f}" y="0" width="{seg:.1f}" height="8" fill="{BONE}" opacity="0.4"/>'
                o += f'<rect x="{i * seg:.1f}" y="{H_ - 8:.1f}" width="{seg:.1f}" height="8" fill="{BONE}" opacity="0.4"/>'
        for i in range(int(H_ // segy) + 1):
            if i % 2 == 0:
                o += f'<rect x="0" y="{i * segy:.1f}" width="8" height="{segy:.1f}" fill="{BONE}" opacity="0.4"/>'
                o += f'<rect x="{W_ - 8:.1f}" y="{i * segy:.1f}" width="8" height="{segy:.1f}" fill="{BONE}" opacity="0.4"/>'
    if frame:
        o += f'<rect x="-4" y="-4" width="{W_ + 8:.1f}" height="{H_ + 8:.1f}" fill="none" stroke="{frame}" stroke-width="8"/>'
    return o


# ================================================================ the camera
class Cam:
    """keys (t, x, y, zoom): the world point at screen centre and the zoom (screen px per world px). A slow drift keeps
    holds alive; zoom is splined in log space."""

    def __init__(self, keys, drift=1.2):
        self.x = Spline([(k[0], k[1]) for k in keys])
        self.y = Spline([(k[0], k[2]) for k in keys])
        self.z = Spline([(k[0], math.log(k[3])) for k in keys])
        self.drift = drift

    def state(self, t):
        return _CS(self, t)


class _CS:
    def __init__(self, cam, t):
        z = math.exp(cam.z(t))
        w = cam.drift
        self.x = cam.x(t) + w * (math.sin(t * 0.83 + 1.1) * 0.6 + math.sin(t * 1.71 + 2.3) * 0.3) / z
        self.y = cam.y(t) + w * (math.sin(t * 0.67 + 0.4) * 0.6 + math.sin(t * 1.39 + 4.1) * 0.3) / z
        self.z = z

    @property
    def tf(self):
        return f'translate({W / 2} {H / 2}) scale({self.z:.5f}) translate({-self.x:.2f} {-self.y:.2f})'

    def tf_par(self, d):
        """the transform for a layer floating d above the sheet (moves a little more than the sheet: parallax)"""
        z = self.z * (1 + d)
        return f'translate({W / 2} {H / 2}) scale({z:.5f}) translate({-self.x:.2f} {-self.y:.2f})'

    def p(self, wx, wy=None, d=0.0):
        if wy is None:
            wx, wy = wx
        z = self.z * (1 + d)
        return (W / 2 + (wx - self.x) * z, H / 2 + (wy - self.y) * z)


def desk_tf(cs, par=0.35, x0=None, y0=None):
    """the desk under the sheet moves at `par` of the sheet's pan and zoom (it is further away)"""
    z = 1 + (cs.z - 1) * par * 0.25
    return f'translate({W / 2} {H / 2}) scale({z:.4f}) translate({-W / 2 - (cs.x - (x0 or 0)) * par * 0.15:.1f} {-H / 2 - (cs.y - (y0 or 0)) * par * 0.15:.1f})'


def desk_big():
    """the warm dark desk, oversized so a drifting desk layer never shows an edge"""
    return ('<g transform="translate(-960,-540) scale(2)"><rect width="1920" height="1080" fill="url(#desk)"/><g opacity="0.12">'
            + ''.join(f'<rect x="0" y="{y}" width="1920" height="1" fill="#fff" opacity="0.35"/>' for y in range(16, 1080, 32)) + '</g></g>')


# ================================================================ render and export
def finish(S, frame, stem, a, name, stills=(), slot=None, audio_end=None, reads=None):
    """write, render, encode; the narration from `a` for the clip's length (to audio_end at most) laid under it.
    Exports OUT/ex_<name>.mp4 and stills OUT/ex_<name>_<t>.png; returns the mp4 path."""
    if reads:
        reads.check(S.dur)
    S.write(frame)
    d = S.dir
    shutil.rmtree(os.path.join(d, 'f'), ignore_errors=True)
    r = subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), d], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit('render failed')
    r = subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), d, os.path.join(d, 'silent.mp4')], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit('encode failed')
    wav = os.path.join(EP2, 'public', 'audio', stem + '.wav')
    wlen = json.load(open(os.path.join(EP2, 'public', 'audio', stem + '.words.json'), encoding='utf-8'))['duration']
    b = min(a + S.dur, audio_end if audio_end is not None else wlen, wlen)
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, f'ex_{name}.mp4')
    fo = 0.25
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, 'silent.mp4'), '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', wav,
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'afade=t=out:st={max(0, b - a - fo):.3f}:d={fo},apad',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    for ts in stills:
        p = os.path.join(OUT, f'ex_{name}_{ts:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1', p], check=True)
    msg = f'{name}: {S.dur:.2f} s' + (f' vs slot {slot:.2f} s (overrun {S.dur - slot:+.2f} s)' if slot else '')
    print('clip', out, '\n' + msg)
    return out


def test_frames(S, frame, times):
    """render only a few frames (times in s) into S.dir/f for a quick look; returns their paths"""
    S.write(frame)
    d = S.dir
    lines = open(os.path.join(d, 'frames.ndjson')).read().splitlines()
    idx = [min(len(lines) - 1, int(round(x * FPS))) for x in times]
    td = os.path.join(d, 'test')
    shutil.rmtree(td, ignore_errors=True)
    os.makedirs(td)
    for fn in os.listdir(d):
        if fn.startswith('i') or fn == 'base.html' or fn.startswith('L_'):
            shutil.copy(os.path.join(d, fn), td)
    open(os.path.join(td, 'frames.ndjson'), 'w').write('\n'.join(lines[i] for i in idx) + '\n')
    r = subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), td], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-3000:])
        raise SystemExit('render failed')
    outs = []
    for k, x in enumerate(times):
        p = os.path.join(td, f't_{x:05.2f}.png')
        shutil.move(os.path.join(td, 'f', f'{k:04d}.png'), p)
        outs.append(p)
    return outs


def font_check(d):
    """open base.html and report each @font-face status (Ep 1 had silent fallbacks on Windows)"""
    js = ("const {chromium}=require('playwright');const {pathToFileURL}=require('url');(async()=>{const b=await chromium.launch();"
          "const p=await b.newPage();await p.goto(pathToFileURL(process.argv[1]).href);"
          "const r=await p.evaluate(async()=>{await Promise.all([...document.fonts].map(f=>f.load().catch(()=>0)));"
          "return [...document.fonts].map(f=>f.family+':'+f.status)});console.log(r.join(' '));await b.close();})()")
    r = subprocess.run(['node', '-e', js, os.path.join(d, 'base.html')], capture_output=True, text=True,
                       cwd=os.path.join(KIT, '..'))
    print('fonts:', r.stdout.strip(), r.stderr.strip()[-500:])
    return r.stdout


def on_land(m, lon, lat, box=None):
    """True if lon, lat is on land (ray casting over the baked rings; box limits the rings checked)"""
    inside = False
    for r in m.rings:
        if box:
            lo = [a for a, b in r]
            la = [b for a, b in r]
            if not (box[0] <= min(lo) and max(lo) <= box[2] and box[1] <= min(la) and max(la) <= box[3]):
                continue
        n = len(r)
        for i in range(n):
            (x1, y1), (x2, y2) = r[i], r[i - 1]
            if (y1 > lat) != (y2 > lat) and lon < x1 + (x2 - x1) * (lat - y1) / (y2 - y1):
                inside = not inside
    return inside


def hills(m, spots, w0=40, h0=30, seed=1, box=CUBA_BOX):
    """period hill profiles (rounded humps with a hachured shaded flank), world space, sorted back to front;
    spots: (lon, lat, n, spread_deg_lon, spread_deg_lat); humps off the land are skipped"""
    import random
    rnd = random.Random(seed)
    hs = []
    for (lon, lat, n, sx, sy) in spots:
        k = 0
        tries = 0
        while k < n and tries < n * 20:
            tries += 1
            lo, la = lon + rnd.uniform(-sx, sx), lat + rnd.uniform(-sy, sy)
            if not on_land(m, lo, la - 0.02, box):
                continue
            x, y = m.xy(lo, la)
            s = rnd.uniform(0.7, 1.25)
            hs.append((y, x, w0 * s, h0 * s * rnd.uniform(0.85, 1.2)))
            k += 1
    hs.sort()
    o = ''
    for y, x, w, h in hs:
        body = (f'M{x - w:.1f},{y:.1f} C{x - w * 0.5:.1f},{y - h * 0.15:.1f} {x - w * 0.42:.1f},{y - h:.1f} {x:.1f},{y - h:.1f} '
                f'C{x + w * 0.42:.1f},{y - h:.1f} {x + w * 0.5:.1f},{y - h * 0.15:.1f} {x + w:.1f},{y:.1f} z')
        flank = (f'M{x:.1f},{y - h:.1f} C{x + w * 0.42:.1f},{y - h:.1f} {x + w * 0.5:.1f},{y - h * 0.15:.1f} {x + w:.1f},{y:.1f} '
                 f'L{x + w * 0.1:.1f},{y:.1f} C{x + w * 0.2:.1f},{y - h * 0.4:.1f} {x + w * 0.12:.1f},{y - h * 0.8:.1f} {x:.1f},{y - h:.1f} z')
        o += f'<ellipse cx="{x + w * 0.15:.1f}" cy="{y + 2:.1f}" rx="{w * 1.05:.1f}" ry="{h * 0.16:.1f}" fill="#000" opacity="0.18"/>'
        o += f'<path d="{body}" fill="#ddd2bd" stroke="{LAND_D}" stroke-width="2"/>'
        o += f'<path d="{flank}" fill="{LAND_D}" opacity="0.55"/>'
        for j in range(4):
            u = 0.2 + j * 0.2
            o += (f'<path d="M{x + w * u * 0.9:.1f},{y - h * (1 - u * u) * 0.92:.1f} L{x + w * (u * 0.9 + 0.08):.1f},{y - h * 0.05:.1f}" '
                  f'stroke="{LAND_D}" stroke-width="1.6" opacity="0.7"/>')
    return o


def carib_fills(m, cuba=CORAL, spain=SPAIN, us=0.30, cuba_edge=SPAIN, pr=None, ids=False):
    """the standing colours of the big sheet (Cuba coral, Spain ochre, the U.S. a teal wash, Cuba's ochre border while
    Spain holds it); with ids=True each sits in its own <g id=...> so a frame can fade it"""
    land = m.land_path()
    cub = m.land_path(CUBA_BOX)
    o = (f'<clipPath id="spainclip"><path d="{m.poly(SPAIN_CLIP)}"/></clipPath>'
         f'<clipPath id="usclip"><path d="{m.poly(US_CLIP)}"/></clipPath>')

    def grp(i, body, op=1.0):
        return f'<g id="{i}" opacity="{op}">{body}</g>' if ids else f'<g opacity="{op}">{body}</g>'
    if us:
        o += grp('usfill', f'<path d="{land}" fill="{TEAL}" clip-path="url(#usclip)"/>', us)
    if spain:
        o += grp('spainfill', f'<path d="{land}" fill="{spain}" stroke="{SPAIN_D}" stroke-width="1.5" clip-path="url(#spainclip)"/>')
    if cuba:
        o += grp('cubafill', f'<path d="{cub}" fill="{cuba}" stroke="{CORAL_D}" stroke-width="1.5"/>')
    if pr:
        o += grp('prfill', f'<path d="{m.land_path(PR_BOX)}" fill="{pr}" stroke="{CORAL_D}" stroke-width="1.5"/>')
    if cuba_edge:
        o += grp('cubaedge', f'<path d="{cub}" fill="none" stroke="{cuba_edge}" stroke-width="3.5" stroke-dasharray="7 6"/>', 0.9)
    return o


def battleship(k=1.0, facing=1):
    """a side-on 1890s battleship (white hull, buff upperworks and funnels, two masts), waterline at y=0, ~150 px long;
    facing=1 bow to the right"""
    o = (f'<g transform="scale({facing * k},{k})">'
         f'<ellipse cx="0" cy="8" rx="82" ry="8" fill="#000" opacity="0.4" filter="url(#soft4)"/>'
         f'<path d="M-74,-10 L70,-10 L80,-14 L72,10 L-66,10 L-76,-2 z" fill="{CREAM}"/>'
         f'<path d="M-70,2 L76,2 L72,10 L-66,10 z" fill="{BONE_D}"/>'
         f'<rect x="-74" y="-13" width="150" height="4" fill="#3a352c"/>'
         f'<rect x="-36" y="-28" width="66" height="16" fill="#d9c08a"/>'
         f'<rect x="-12" y="-52" width="12" height="26" fill="#d9c08a"/><rect x="-12" y="-52" width="12" height="5" fill="#2a2620"/>'
         f'<rect x="8" y="-50" width="12" height="24" fill="#d9c08a"/><rect x="8" y="-50" width="12" height="5" fill="#2a2620"/>'
         f'<rect x="-50" y="-70" width="3.5" height="58" fill="#3a352c"/><rect x="40" y="-64" width="3.5" height="52" fill="#3a352c"/>'
         f'<rect x="-56" y="-60" width="16" height="4" fill="#3a352c"/><rect x="34" y="-56" width="16" height="4" fill="#3a352c"/>'
         f'<rect x="44" y="-22" width="20" height="8" rx="3" fill="#9c9483"/><rect x="62" y="-20" width="16" height="3" fill="#3a352c"/>'
         f'<rect x="-62" y="-22" width="20" height="8" rx="3" fill="#9c9483"/><rect x="-78" y="-20" width="16" height="3" fill="#3a352c"/>'
         f'</g>')
    return o


def spain_flag(tq, k=1.0, pole=70):
    """a small flat Spanish flag on a pole (red-yellow-red, muted to sit with the ochre), pole foot at 0,0"""
    wv = math.sin(tq * 6) * 3
    return (f'<g transform="scale({k})"><ellipse cx="3" cy="2" rx="9" ry="3" fill="#000" opacity="0.4"/>'
            f'<rect x="-2.5" y="{-pole}" width="5" height="{pole}" fill="#3a352c"/><circle cy="{-pole}" r="4" fill="#d9c08a"/>'
            f'<path d="M2.5,{-pole + 2} Q22,{-pole - 3 + wv:.1f} 42,{-pole + 2} L42,{-pole + 30} Q22,{-pole + 25 + wv:.1f} 2.5,{-pole + 30} z" fill="#b5452f"/>'
            f'<path d="M2.5,{-pole + 9} Q22,{-pole + 4 + wv:.1f} 42,{-pole + 9} L42,{-pole + 23} Q22,{-pole + 18 + wv:.1f} 2.5,{-pole + 23} z" fill="{SPAIN}"/></g>')


def us_flag(tq, k=1.0, pole=70):
    """a small flat U.S. flag on a pole (stripes simplified), pole foot at 0,0"""
    wv = math.sin(tq * 6) * 3
    o = f'<g transform="scale({k})"><ellipse cx="3" cy="2" rx="9" ry="3" fill="#000" opacity="0.4"/><rect x="-2.5" y="{-pole}" width="5" height="{pole}" fill="#3a352c"/><circle cy="{-pole}" r="4" fill="#d9c08a"/>'
    o += f'<path d="M2.5,{-pole + 2} Q22,{-pole - 3 + wv:.1f} 44,{-pole + 2} L44,{-pole + 30} Q22,{-pole + 25 + wv:.1f} 2.5,{-pole + 30} z" fill="{CREAM}"/>'
    for i in range(4):
        y = -pole + 2 + i * 8
        o += f'<path d="M2.5,{y} Q22,{y - 5 + wv:.1f} 44,{y} L44,{y + 4} Q22,{y - 1 + wv:.1f} 2.5,{y + 4} z" fill="#b5452f"/>'
    o += f'<rect x="2.5" y="{-pole + 2}" width="18" height="15" fill="#2f4a6b"/></g>'
    return o


def photo_card(href, w, h, name=None, credit=None, edge=SPAIN, rot=0.0):
    """a small portrait card (cream border, soft shadow, nameplate under it); centred on 0,0"""
    b = 10
    o = (f'<rect x="{-w / 2 - b + 10:.1f}" y="{-h / 2 - b + 16:.1f}" width="{w + 2 * b:.1f}" height="{h + 2 * b + (56 if name else 0):.1f}" fill="#000" opacity="0.5" filter="url(#soft)"/>'
         f'<rect x="{-w / 2 - b:.1f}" y="{-h / 2 - b:.1f}" width="{w + 2 * b:.1f}" height="{h + 2 * b + (56 if name else 0):.1f}" fill="{CREAM}"/>'
         f'<image href="{href}" x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" preserveAspectRatio="xMidYMin slice" filter="url(#sepia)"/>')
    if name:
        o += f'<rect x="{-w / 2 - b:.1f}" y="{h / 2 + b - 2:.1f}" width="{w + 2 * b:.1f}" height="8" fill="{edge}"/>'
        o += T(0, h / 2 + 46, name, 30, 'Inter8', INK, 'middle', ls=1)
    if credit:
        o += T(-w / 2 - b, h / 2 + b + (56 if name else 0) + 30, credit, 28, 'Plex', '#d9d2c4', 'start', ls=0.5, halo='#0d0c09', hw=5)
    return o


_NE = None


def ne_rings(box):
    """Natural Earth 1:50m land rings wholly inside box (lon0, lat0, lon1, lat1), unclipped (for small island insets)"""
    global _NE
    if _NE is None:
        _NE = json.load(open(GEO))
    out = []
    for f in _NE['features']:
        gm = f['geometry']
        polys = gm['coordinates'] if gm['type'] == 'MultiPolygon' else [gm['coordinates']]
        for p in polys:
            r = p[0]
            lo = [a for a, b in r]
            la = [b for a, b in r]
            if box[0] <= min(lo) and max(lo) <= box[2] and box[1] <= min(la) and max(la) <= box[3]:
                out.append(r)
    return out


def fit_rings(rings, x, y, w, h, margin=0.12):
    """the rings drawn to fit the box x, y, w, h (equirectangular at their own latitude), as one smoothed path"""
    lo = [a for r in rings for a, b in r]
    la = [b for r in rings for a, b in r]
    c = math.cos(math.radians((min(la) + max(la)) / 2))
    gw, gh = (max(lo) - min(lo)) * c, max(la) - min(la)
    k = min(w * (1 - 2 * margin) / gw, h * (1 - 2 * margin) / gh)
    ox = x + (w - gw * k) / 2
    oy = y + (h - gh * k) / 2
    d = ''
    for r in rings:
        pts = [(ox + (a - min(lo)) * c * k, oy + (max(la) - b) * k) for a, b in r]
        d += smooth_path(pts) if len(pts) > 6 else 'M' + ' L'.join(f'{px:.1f},{py:.1f}' for px, py in pts) + 'z'
    return d


class PacSheet(Carib):
    """the Pacific in the same projection family (equirectangular, longitudes scaled by cos 25 deg), lon in 0..360,
    from Ep 1's baked Pacific coast (ep1/assets/geo/pacific_coast.json) plus Guam from Natural Earth"""

    def __init__(self, b=(115.0, -2.0, 210.0, 38.0), k=24.0):
        self.b, self.k = b, k
        self.w = (b[2] - b[0]) * COSL * k
        self.h = (b[3] - b[1]) * k
        pc = json.load(open(os.path.join(EP2, '..', 'ep1', 'assets', 'geo', 'pacific_coast.json')))['coast']
        rings = []
        for r in pc + ne_rings((144.5, 13.1, 145.1, 13.8)):
            rr = [[a % 360, bb] for a, bb in r]
            lo = [a for a, _ in rr]
            if max(lo) - min(lo) > 180:
                continue
            rings.append(rr)
        self.rings = rings
        self.rose = (175, 8)
        self.seas = [(172, 27, 'PACIFIC  OCEAN', 64, 20)]

    def xy(self, lon, lat=None):
        if lat is None:
            lon, lat = lon
        return (((lon % 360) - self.b[0]) * COSL * self.k, (self.b[3] - lat) * self.k)
