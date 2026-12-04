"""Ep 3 map kit (owner: explainers A). Ep 2's ex_maps (sheet_svg, Cam, strip, place, pins, dotted lines, Reads,
finish...) imported as is and pointed at Ep 3 (ex_style3.retarget: Ep 3 narration, ep3/build, renders on C:), plus:

  PacAsia        one sheet from the Bay of Bengal to Hawaii (Natural Earth 1:50m land, rings shifted to 0..360 and clipped),
                 the same projection family as Eps 1-2 (equirectangular, longitudes scaled by cos 25 deg)
  ph_rings()     the Philippine islands (1:50m: 49 rings; 1:10m needs a download, ask Ellis) as separate paths, so each
                 island can pop or change colour on its own
  islets()       a scatter of tiny islands round the coasts (hand-placed noise, for "seven thousand islands")
  east_coast()   the U.S. Atlantic coast, Maine to Florida, at the SAME scale as the sheet at a given latitude
  cuba_ring()    Cuba, for the small inset card
  CHINA          porcelain blue (provisional), from ex_style3

  from ex_maps3 import *
"""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_style3 import *                 # noqa: F401,F403
import ex_style3 as X3
import ex_maps as _XM
from ex_maps import *                   # noqa: F401,F403  (sheet_svg, Cam, strip, place, g, pop, qpop, fade, ring, ...)
from ex_maps import _clip_ring, smooth_path, GEO, COSL, Reads
from kit import step12, FPS, W, H
from ex_style3 import (Words3, read_time, BUILD, out_dir, CHINA, CHINA_D, TEAL, TEAL_D, CORAL, CORAL_D, SPAIN, SPAIN_D,   # noqa
                       ORANGE, CREAM, BONE, BONE_D, INK, GREY)

X3.retarget(_XM, 'map')                 # Ep 2's module now reads Ep 3 narration and writes to ep3/build and C: only
Words2 = Words3
stage2 = X3.stage3

_NE = None


def _ne():
    global _NE
    if _NE is None:
        _NE = json.load(open(GEO))
    return _NE


def _polys():
    for f in _ne()['features']:
        gm = f['geometry']
        for p in (gm['coordinates'] if gm['type'] == 'MultiPolygon' else [gm['coordinates']]):
            yield p[0]


class PacAsia(_XM.Carib):
    """Asia's Pacific coast to Hawaii on one sheet; lon in 0..360 (Hawaii at ~205)"""

    def __init__(self, b=(76.0, -10.0, 212.0, 46.0), k=28.0):
        self.b, self.k = b, k
        self.w = (b[2] - b[0]) * COSL * k
        self.h = (b[3] - b[1]) * k
        cache = os.path.join(BUILD, f'geo_pacasia_{b[0]:.0f}_{b[1]:.0f}_{b[2]:.0f}_{b[3]:.0f}.json')
        if os.path.exists(cache):
            self.rings = json.load(open(cache))
        else:
            box = (b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2)
            rings = []
            for r in _polys():
                lo = [a for a, _ in r]
                if max(lo) < 0:                       # Hawaii and the Americas: into 0..360
                    r = [(a + 360, c) for a, c in r]
                    lo = [a for a, _ in r]
                la = [c for _, c in r]
                if max(lo) < box[0] or min(lo) > box[2] or max(la) < box[1] or min(la) > box[3]:
                    continue
                cr = _clip_ring([tuple(x) for x in r], box)
                if len(cr) >= 4:
                    rings.append([[round(a, 4), round(c, 4)] for a, c in cr])
            json.dump(rings, open(cache, 'w'))
            self.rings = rings
        self.rose = (160, 30)
        self.seas = [(168, 22, 'PACIFIC  OCEAN', 60, 20), (113.2, 9.2, 'SOUTH CHINA SEA', 30, 6)]

    def xy(self, lon, lat=None):
        if lat is None:
            lon, lat = lon
        return (((lon % 360) - self.b[0]) * COSL * self.k, (self.b[3] - lat) * self.k)


PH_BOX = (116.5, 4.4, 127.0, 21.3)


def ph_rings(m):
    """the Philippine islands (each a ring, biggest first): [(path_d, (cx, cy) world, area_world_px2)]"""
    out = []
    for r in _polys():
        lo = [a for a, _ in r]
        la = [c for _, c in r]
        if not (PH_BOX[0] <= min(lo) and max(lo) <= PH_BOX[2] and PH_BOX[1] <= min(la) and max(la) <= PH_BOX[3]):
            continue
        pts = [m.xy(a, c) for a, c in r]
        A = 0.5 * abs(sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])))
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        d = smooth_path(pts) if len(pts) > 6 else 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'z'
        out.append((d, (cx, cy), A))
    out.sort(key=lambda x: -x[2])
    return out


def islets(m, n=170, seed=7):
    """tiny islands scattered close to the Philippine coasts, in the sea (world px): [(x, y, r)]"""
    import random
    rnd = random.Random(seed)
    rings = [r for r in m.rings if PH_BOX[0] - 1 <= min(a for a, _ in r) and max(a for a, _ in r) <= PH_BOX[2] + 1
             and PH_BOX[1] - 1 <= min(c for _, c in r) and max(c for _, c in r) <= PH_BOX[3] + 1]
    coast = [p for r in rings for p in r[::2]]

    def inside(lon, lat):
        hit = False
        for r in rings:
            for (x0, y0), (x1, y1) in zip(r, r[1:] + r[:1]):
                if (y0 > lat) != (y1 > lat) and lon < x0 + (lat - y0) * (x1 - x0) / (y1 - y0):
                    hit = not hit
        return hit
    out = []
    tries = 0
    while len(out) < n and tries < n * 40:
        tries += 1
        lon, lat = rnd.choice(coast)
        ang = rnd.uniform(0, 2 * math.pi)
        dd = rnd.uniform(0.12, 0.55) ** 1.4
        lon2, lat2 = lon + dd * math.cos(ang), lat + dd * math.sin(ang)
        if inside(lon2, lat2):
            continue
        x, y = m.xy(lon2, lat2)
        if any(math.hypot(x - a, y - b) < 7 for a, b, _ in out):
            continue
        out.append((x, y, rnd.uniform(1.4, 3.6)))
    return out


def east_coast(m, at_lon, at_lat, anchor=(-75.5, 35.2)):
    """the U.S. Atlantic coast (Maine to the tip of Florida) as a world-space polyline drawn at the sheet's own scale at
    (at_lon, at_lat), with the coast's point `anchor` placed there; true km, so the size comparison is honest"""
    best = []
    for r in _polys():
        lo = [a for a, _ in r]
        if min(lo) > -60 or max(lo) < -100:
            continue
        run, runs = [], []
        for a, c in r:
            if -81.75 <= a <= -66.8 and 24.9 <= c <= 45.3:
                run.append((a, c))
            else:
                if run:
                    runs.append(run)
                run = []
        if run:
            runs.append(run)
        for rr in runs:
            if len(rr) > len(best):
                best = rr
    kx = COSL * m.k / (111.32 * math.cos(math.radians(at_lat)))      # sheet px per km at the target latitude
    ky = m.k / 110.57
    X0, Y0 = m.xy(at_lon, at_lat)
    pts = []
    for a, c in best:
        km_x = (a - anchor[0]) * 111.32 * math.cos(math.radians(c))
        km_y = (c - anchor[1]) * 110.57
        pts.append((X0 + km_x * kx, Y0 - km_y * ky))
    return pts


def cuba_ring():
    """Cuba's main ring (lon, lat)"""
    best = None
    for r in _polys():
        lo = [a for a, _ in r]
        la = [c for _, c in r]
        if -85.5 < min(lo) and max(lo) < -73.5 and 19.5 < min(la) and max(la) < 23.6:
            if best is None or len(r) > len(best):
                best = r
    return best


def polyline(pts, closed=False):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ('z' if closed else '')


def finish3(S, frame, stem, a, name, kind='map', stills=(), slot=None, audio_end=None, reads=None):
    """Ep 2's finish() into C:/15minhistory_renders/ep3/renders/2d/<kind>/ (ex_<name>.mp4 + stills)"""
    _XM.OUT = out_dir(kind)
    return _XM.finish(S, frame, stem, a, name, stills=stills, slot=slot, audio_end=audio_end, reads=reads)


# ---------------------------------------------------------------- hand-traced coasts (CLEANUP 3, Dec 2)
# Natural Earth 1:50m is blobby at Manila Bay scale and the 1:10m download was not approved, so the coast from Zambales
# round Bataan, Manila Bay, Bacoor Bay and the Cavite spit (Sangley Point), the Ternate mouth, Nasugbu, the Calatagan
# peninsula, Balayan Bay, the Calumpan peninsula, Batangas Bay and the Batangas shore to Tayabas Bay is traced by hand
# (lon, lat; from period and modern charts, ~1-2 km) and spliced into the 1:50m Luzon ring. Mindoro's north shore too.
HAND_LUZON = [
    (120.06, 15.05), (120.08, 14.98), (120.11, 14.92), (120.15, 14.86), (120.19, 14.81), (120.22, 14.79), (120.25, 14.81),
    (120.28, 14.84), (120.30, 14.82), (120.29, 14.79), (120.26, 14.76), (120.24, 14.72), (120.25, 14.68), (120.29, 14.65),
    (120.34, 14.62), (120.39, 14.59), (120.42, 14.55), (120.44, 14.50), (120.46, 14.45), (120.49, 14.42), (120.51, 14.43),
    (120.54, 14.43), (120.58, 14.45), (120.60, 14.50), (120.61, 14.55), (120.59, 14.60), (120.58, 14.64), (120.56, 14.67),
    (120.55, 14.71), (120.55, 14.75), (120.55, 14.79), (120.53, 14.82), (120.55, 14.85), (120.60, 14.86), (120.66, 14.83),
    (120.72, 14.80), (120.78, 14.78), (120.84, 14.76), (120.89, 14.72), (120.93, 14.68), (120.95, 14.64), (120.965, 14.60),
    (120.975, 14.56), (120.985, 14.52), (120.99, 14.48), (120.97, 14.46), (120.94, 14.455), (120.91, 14.44), (120.895, 14.435),
    (120.885, 14.445), (120.888, 14.465), (120.897, 14.482), (120.908, 14.495), (120.917, 14.505), (120.910, 14.510),
    (120.895, 14.500), (120.882, 14.487), (120.872, 14.470), (120.862, 14.450), (120.850, 14.425), (120.835, 14.400),
    (120.81, 14.37), (120.78, 14.33), (120.74, 14.30), (120.70, 14.29), (120.66, 14.29), (120.62, 14.28), (120.60, 14.25),
    (120.61, 14.20), (120.62, 14.15), (120.61, 14.10), (120.62, 14.06), (120.64, 14.03), (120.63, 13.98), (120.60, 13.93),
    (120.61, 13.87), (120.62, 13.81), (120.65, 13.76), (120.68, 13.79), (120.68, 13.85), (120.70, 13.90), (120.73, 13.93),
    (120.78, 13.93), (120.82, 13.92), (120.86, 13.90), (120.90, 13.87), (120.92, 13.83), (120.91, 13.78), (120.88, 13.73),
    (120.89, 13.69), (120.93, 13.68), (120.96, 13.71), (120.98, 13.75), (121.01, 13.78), (121.05, 13.77), (121.07, 13.74),
    (121.09, 13.70), (121.13, 13.66), (121.18, 13.63), (121.23, 13.60), (121.28, 13.61), (121.33, 13.63), (121.38, 13.66),
    (121.42, 13.70), (121.44, 13.76), (121.47, 13.82), (121.52, 13.87), (121.57, 13.90), (121.62, 13.92), (121.68, 13.94),
    (121.75, 13.93)]
HAND_MINDORO_N = [(120.32, 13.36), (120.30, 13.44), (120.38, 13.48), (120.52, 13.47), (120.66, 13.45), (120.78, 13.46),
                  (120.86, 13.50), (120.92, 13.53), (120.98, 13.52), (121.05, 13.50), (121.12, 13.44), (121.18, 13.41),
                  (121.24, 13.36), (121.27, 13.30)]
HAND_ISLES = [  # Corregidor (the tadpole), Caballo, Maricaban, Verde Island
    [(120.555, 14.386), (120.565, 14.396), (120.578, 14.393), (120.592, 14.389), (120.610, 14.393), (120.616, 14.388),
     (120.596, 14.381), (120.578, 14.378), (120.562, 14.378)],
    [(120.618, 14.368), (120.626, 14.369), (120.628, 14.362), (120.620, 14.360)],
    [(120.81, 13.68), (120.84, 13.70), (120.88, 13.68), (120.87, 13.65), (120.83, 13.65)],
    [(121.03, 13.56), (121.07, 13.58), (121.11, 13.56), (121.08, 13.54), (121.04, 13.545)],
]


def _splice(ring, trace, probe):
    """replace the stretch of `ring` between the points nearest trace[0] and trace[-1] (the one that passes through
    the lon/lat box `probe`) with the hand trace"""
    def near(p):
        return min(range(len(ring)), key=lambda i: (ring[i][0] - p[0]) ** 2 + (ring[i][1] - p[1]) ** 2)
    i_s, i_e = near(trace[0]), near(trace[-1])
    r = ring[i_s:] + ring[:i_s]
    j = (i_e - i_s) % len(ring)

    def hits(seg):
        return sum(probe[0] <= a <= probe[2] and probe[1] <= b <= probe[3] for a, b in seg)
    if hits(r[:j + 1]) >= hits(r[j:]):
        return [list(p) for p in trace] + [list(p) for p in r[j + 1:]]
    return [list(p) for p in r[:j + 1]] + [list(p) for p in trace[::-1][1:-1]]


def hand_coast(m):
    """swap the hand-traced coasts into a sheet's rings (in place); for close sheets (k >= 150)"""
    rings = m.rings
    for i, r in enumerate(rings):
        lo = [a for a, _ in r]
        la = [c for _, c in r]
        if min(lo) < 120.3 and max(lo) > 121.8 and min(la) < 13.9 and max(la) > 15.1:          # Luzon
            rings[i] = _splice(r, HAND_LUZON, (120.3, 13.6, 121.5, 14.9))
        elif min(lo) < 120.5 and max(lo) > 121.3 and 12.0 < min(la) and 13.3 < max(la) < 13.7:  # Mindoro
            rings[i] = _splice(r, HAND_MINDORO_N, (120.4, 13.38, 121.2, 13.6))
    rings.extend([[list(p) for p in isl] for isl in HAND_ISLES])
    return m
