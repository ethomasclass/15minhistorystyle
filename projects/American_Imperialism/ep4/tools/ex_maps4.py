"""Ep 4 map kit (owner A). Ep 2's ex_maps (sheet_svg, Cam, strip, place, pins, Reads...) imported as is and pointed at
Ep 4 with ex_style4.retarget (Ep 4 narration or its estimate, ep4/build, renders on C:), plus:

  Sheet          any lon/lat window on the series sheet (Natural Earth 1:50m land already on disk, clipped; windows may run
                 past +-180 for the round-the-world fleet). Same projection family as Eps 1-3 (equirectangular, lon * cos 25)
  carib_sheet()  the "backyard": Gulf, Caribbean, Central America, the top of South America, the U.S. down to Florida
  americas_sheet() North and South America (the Oregon, Cape Horn)
  world_sheet()  the globe from Japan round to Japan (the Great White Fleet, Mahan's chain)
  BORDERS        hand-drawn country outlines (generous at sea; the land clips them). Never real elevation data.
  cfill()        a country in its Ep 4 treatment (ex_style4.COUNTRY: coral family + hatch, Colombia grey)
  bubble()       a portrait bubble from agent D's ep4/img/portraits/<name>_duo.png, or a placeholder until it exists
  finish4()      render (parallel Chromium), encode, lay the narration (or silence while it's estimated), stills,
                 contact sheet -> C:/15minhistory_renders/ep4/renders/2d/<kind>/<piece>.mp4

  from ex_maps4 import *
"""
import json, math, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_style4 import *                 # noqa: F401,F403
import ex_style4 as X4
import ex_maps as _XM
from ex_maps import *                   # noqa: F401,F403  (sheet_svg, Cam, strip, place, g, pop, qpop, fade, ring, ...)
from ex_maps import _clip_ring, smooth_path, GEO, COSL, Reads, SEA, LAND, LAND_D, LAND_S, tw, T, mix, lerp
from kit import step12, FPS, W, H, clamp, ease_out, back_out, note
from ex_style4 import (Words4, read_time, BUILD, out_dir, TEAL, TEAL_D, CORAL, CORAL_D, CORAL_L, CORAL_LL, SPAIN,   # noqa
                       ORANGE, CREAM, BONE, BONE_D, INK, GREY, GREY_D, COUNTRY, POWERS, wav, duration, portrait,
                       contact_sheet, no_d, slot4, ARC4, is_estimated)

X4.retarget(_XM, 'map')                 # Ep 2's module now reads Ep 4 narration and writes to ep4/build and C: only
KIT = _XM.KIT

_NE = None


def _polys():
    global _NE
    if _NE is None:
        _NE = json.load(open(GEO))
    for f in _NE['features']:
        gm = f['geometry']
        for p in (gm['coordinates'] if gm['type'] == 'MultiPolygon' else [gm['coordinates']]):
            yield p[0]


def _reuse_sea(m):
    """reuse Ep 3's sea texture of the same size if there is one (the series sea art), else ex_maps makes it"""
    name = f'carib_sea_{int(m.w)}x{int(m.h)}.png'
    src, dst = os.path.join(X4.EP3_BUILD, name), os.path.join(BUILD, name)
    if os.path.exists(src) and not os.path.exists(dst):
        shutil.copy(src, dst)


class Sheet(_XM.Carib):
    """the series sheet over any window b = (lon0, lat0, lon1, lat1); lon0 may be < -180 or lon1 > 180"""

    def __init__(self, b, k, seas=(), rose=None):
        self.b, self.k = b, k
        self.w = (b[2] - b[0]) * COSL * k
        self.h = (b[3] - b[1]) * k
        cache = os.path.join(BUILD, f'geo4_{b[0]:.0f}_{b[1]:.0f}_{b[2]:.0f}_{b[3]:.0f}.json')
        if os.path.exists(cache):
            self.rings = json.load(open(cache))
        else:
            box = (b[0] - 2, b[1] - 2, b[2] + 2, b[3] + 2)
            rings = []
            for r in _polys():
                for sh in (-360, 0, 360):
                    rr = [(a + sh, c) for a, c in r]
                    lo = [a for a, _ in rr]
                    la = [c for _, c in rr]
                    if max(lo) < box[0] or min(lo) > box[2] or max(la) < box[1] or min(la) > box[3]:
                        continue
                    cr = _clip_ring([tuple(x) for x in rr], box)
                    if len(cr) >= 4:
                        rings.append([[round(a, 4), round(c, 4)] for a, c in cr])
            json.dump(rings, open(cache, 'w'))
            self.rings = rings
        self.rings = refine_coasts(self.rings)
        if k < 20:      # small-scale sheets (world, Americas): drop vertices under ~1.2 sheet px apart (13.8 MB pages timed out)
            step = 1.2 / k
            dec = []
            for r in self.rings:
                o = [r[0]]
                for q in r[1:]:
                    if abs(q[0] - o[-1][0]) + abs(q[1] - o[-1][1]) >= step:
                        o.append(q)
                if len(o) >= 4:
                    dec.append(o)
            self.rings = dec
        self.seas = list(seas)
        self.rose = rose or ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
        _reuse_sea(self)

    def lon(self, lon):
        """bring a longitude into this sheet's window"""
        while lon < self.b[0] - 1e-6:
            lon += 360
        while lon > self.b[2] + 1e-6:
            lon -= 360
        return lon

    def xy(self, lon, lat=None):
        if lat is None:
            lon, lat = PL4[lon] if isinstance(lon, str) else lon
        return ((self.lon(lon) - self.b[0]) * COSL * self.k, (self.b[3] - lat) * self.k)

    def ring_path(self, ring, smooth=True):
        """baked rings are already in the window's longitudes: never wrap them (a wrap draws bands across the sheet)"""
        pts = [((a - self.b[0]) * COSL * self.k, (self.b[3] - c) * self.k) for a, c in ring]
        return smooth_path(pts) if smooth and len(pts) > 6 else 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'z'


# ---------------------------------------------------------------- hand-refined coasts (Dec 7)
# At the Panama and Nicaragua close-ups the 1:50m coast (a vertex every ~10 km, then Catmull-smoothed) went blobby. Inside
# each box below, the 1:50m run is swapped for a coast drawn by hand (lon, lat): Bocas del Toro and the Chiriqui lagoon,
# Colon, Portobelo, San Blas, the Darien; the Gulf of San Miguel, Panama Bay, the Azuero peninsula, the Gulf of Chiriqui;
# the Mosquito Coast, Cabo Gracias a Dios, Bluefields; Corinto, Cosiguina and the Gulf of Fonseca. Drawn, not downloaded.
COAST_FIX = [
    ((-82.62, 7.1, -77.3, 9.75), [   # Panama, Caribbean side, west -> east
        [(-82.56, 9.57), (-82.47, 9.49), (-82.38, 9.42), (-82.40, 9.30), (-82.30, 9.19), (-82.17, 9.06), (-82.02, 8.98),
         (-81.88, 9.02), (-81.84, 9.12), (-81.74, 9.18), (-81.60, 9.12), (-81.50, 9.00), (-81.36, 8.88), (-81.18, 8.80),
         (-80.98, 8.81), (-80.78, 8.86), (-80.55, 8.95), (-80.34, 9.06), (-80.14, 9.18), (-80.00, 9.28), (-79.92, 9.36),
         (-79.84, 9.43), (-79.72, 9.50), (-79.64, 9.56), (-79.52, 9.60), (-79.38, 9.59), (-79.22, 9.55), (-79.06, 9.56),
         (-78.95, 9.55), (-78.80, 9.47), (-78.62, 9.38), (-78.42, 9.27), (-78.22, 9.15), (-78.02, 9.01), (-77.82, 8.88),
         (-77.62, 8.77), (-77.47, 8.70), (-77.37, 8.67)],
        # Panama, Pacific side, east -> west
        [(-77.78, 7.10), (-77.84, 7.18), (-77.92, 7.25), (-78.06, 7.40), (-78.18, 7.53), (-78.30, 7.72), (-78.38, 7.92),
         (-78.42, 8.07), (-78.30, 8.18), (-78.12, 8.26), (-78.08, 8.38), (-78.25, 8.44), (-78.42, 8.50), (-78.58, 8.66),
         (-78.78, 8.80), (-78.98, 8.92), (-79.20, 8.99), (-79.40, 8.98), (-79.55, 8.93), (-79.68, 8.85), (-79.82, 8.70),
         (-79.97, 8.53), (-80.12, 8.36), (-80.30, 8.22), (-80.42, 8.08), (-80.42, 7.94), (-80.32, 7.78), (-80.15, 7.62),
         (-80.00, 7.48), (-80.08, 7.38), (-80.25, 7.27), (-80.45, 7.22), (-80.68, 7.21), (-80.90, 7.22), (-81.02, 7.40),
         (-81.06, 7.62), (-81.12, 7.84), (-81.12, 8.02), (-81.30, 8.07), (-81.52, 8.05), (-81.75, 8.10), (-81.98, 8.16),
         (-82.20, 8.21), (-82.42, 8.26), (-82.62, 8.28)]]),
    ((-88.0, 10.7, -83.0, 16.2), [   # Honduras + Nicaragua, Caribbean side, west -> south
        [(-88.0, 15.86), (-87.6, 15.82), (-87.2, 15.79), (-86.8, 15.78), (-86.4, 15.81), (-86.0, 15.93), (-85.7, 15.96),
         (-85.4, 15.94), (-85.08, 15.99), (-84.75, 15.88), (-84.45, 15.72), (-84.12, 15.55), (-83.80, 15.38), (-83.50, 15.24),
         (-83.28, 15.12), (-83.15, 15.00), (-83.20, 14.78), (-83.27, 14.52), (-83.34, 14.25), (-83.39, 14.03), (-83.44, 13.78),
         (-83.50, 13.50), (-83.53, 13.20), (-83.55, 12.92), (-83.60, 12.65), (-83.66, 12.38), (-83.72, 12.10), (-83.72, 11.88),
         (-83.68, 11.68), (-83.72, 11.42), (-83.80, 11.15), (-83.72, 10.93), (-83.62, 10.70)],
        # Nicaragua + the Gulf of Fonseca, Pacific side, south -> west
        [(-85.75, 10.70), (-85.86, 10.86), (-85.72, 11.05), (-85.87, 11.25), (-86.08, 11.48), (-86.38, 11.78), (-86.68, 12.04),
         (-86.94, 12.28), (-87.17, 12.48), (-87.38, 12.68), (-87.55, 12.84), (-87.68, 12.93), (-87.66, 13.10), (-87.52, 13.24),
         (-87.45, 13.40), (-87.58, 13.42), (-87.74, 13.32), (-87.86, 13.20), (-87.95, 13.16), (-88.0, 13.17)]]),
]


def refine_coasts(rings):
    """swap the 1:50m runs inside each COAST_FIX box for the hand-drawn coast whose ends are nearest the run's ends"""
    out = []
    for r in rings:
        for box, hands in COAST_FIX:
            inb = [box[0] <= a <= box[2] and box[1] <= c <= box[3] for a, c in r]
            if sum(inb) < 6:
                continue
            runs, i, n = [], 0, len(r)
            while i < n:
                if inb[i]:
                    j = i
                    while j + 1 < n and inb[j + 1]:
                        j += 1
                    if j - i >= 5:
                        runs.append((i, j))
                    i = j + 1
                else:
                    i += 1
            for i0, i1 in reversed(runs):
                p0, p1 = r[i0], r[i1]
                best = None
                for h in hands:
                    for hh in (h, h[::-1]):
                        d = math.dist(p0, hh[0]) + math.dist(p1, hh[-1])
                        if best is None or d < best[0]:
                            best = (d, hh)
                if best and best[0] < 1.6:
                    r = r[:i0] + [p0] + [list(q) for q in best[1]] + [p1] + r[i1 + 1:]
        out.append(r)
    return out


def carib_sheet():
    return Sheet((-122.0, -6.0, -46.0, 44.0), 44,
                 [(-61.5, 30.0, 'ATLANTIC  OCEAN', 70, 22), (-90.5, 25.2, 'GULF OF MEXICO', 44, 8),
                  (-73.5, 14.6, 'CARIBBEAN  SEA', 56, 14), (-96.0, 9.0, 'PACIFIC  OCEAN', 56, 18)], rose=(-52.0, 38.0))


def americas_sheet():
    return Sheet((-170.0, -62.0, 0.0, 55.0), 15,
                 [(-112.0, 2.0, 'PACIFIC  OCEAN', 70, 22), (-40.0, 18.0, 'ATLANTIC  OCEAN', 60, 18)], rose=(-48.0, -38.0))


def world_sheet():
    # Dec 7: lat -75..84 (was -58..74) so the sheet fills the frame top to bottom at zoom >= 0.93 (the old sheet showed the
    # desk above and below at the fleet's 0.8); the seam moved from 115E to 95E (Sumatra) so Manila sits clear of the left
    # edge. Keep cameras at zoom >= 0.93, centre lon -115..-55 at 0.94.
    return Sheet((-265.0, -75.0, 95.0, 84.0), 7.5,
                 [(-150.0, 8.0, 'PACIFIC  OCEAN', 60, 20), (-35.0, 22.0, 'ATLANTIC', 46, 14), (72.0, -18.0, 'INDIAN  OCEAN', 40, 12)],
                 rose=(-130.0, -30.0))


# ---------------------------------------------------------------- places (lon, lat)
PL4 = {
    'Havana': (-82.36, 23.13), 'Key West': (-81.78, 24.56), 'Miami': (-80.19, 25.77), 'Guantanamo': (-75.15, 19.95),
    'San Juan': (-66.11, 18.47), 'Washington': (-77.04, 38.90), 'New York': (-74.0, 40.71), 'San Francisco': (-122.42, 37.77),
    'Colon': (-79.90, 9.36), 'Panama City': (-79.52, 8.98), 'Bogota': (-74.07, 4.71), 'Caracas': (-66.90, 10.50),
    'La Guaira': (-66.93, 10.60), 'Puerto Cabello': (-68.01, 10.47), 'Maracaibo': (-71.64, 10.65), 'Managua': (-86.25, 12.13),
    'Corinto': (-87.17, 12.48), 'Bluefields': (-83.77, 12.01), 'Tegucigalpa': (-87.20, 14.07), 'Port-au-Prince': (-72.34, 18.54),
    'Santo Domingo': (-69.93, 18.47), 'Mexico City': (-99.13, 19.43), 'Tampico': (-97.86, 22.25), 'Veracruz': (-96.13, 19.20),
    'Columbus': (-107.64, 31.83), 'Chihuahua': (-106.07, 28.63), 'Bridgetown': (-59.62, 13.10), 'Kingston': (-76.80, 17.97),
    'Fort-de-France': (-61.07, 14.60), 'Pointe-a-Pitre': (-61.53, 16.24), 'Port of Spain': (-61.52, 10.65),
    'Cape Horn': (-67.27, -55.98), 'Punta Arenas': (-70.91, -53.16), 'Rio': (-43.20, -22.90), 'Callao': (-77.15, -12.05),
    'Hampton Roads': (-76.30, 36.95), 'Jupiter Inlet': (-80.07, 26.94), 'Honolulu': (-157.86, 21.31), 'Guam': (144.75, 13.45),
    'Manila': (120.98, 14.60), 'Yokohama': (139.64, 35.44), 'Auckland': (174.76, -36.85), 'Sydney': (151.21, -33.87),
    'Melbourne': (144.96, -37.81), 'Albany': (117.88, -35.02), 'Colombo': (79.86, 6.93), 'Suez': (32.55, 29.97),
    'Port Said': (32.30, 31.26), 'Gibraltar': (-5.35, 36.14), 'Magdalena Bay': (-112.1, 24.6), 'Trinidad': (-61.5, 10.5),
}

# ---------------------------------------------------------------- hand-drawn borders (lon, lat); sea sides run out to sea
US_POLY = [(-124.7, 48.4), (-123, 49), (-95, 49), (-89, 48), (-83, 46), (-82.5, 42), (-79, 43.5), (-75, 45), (-71, 45),
           (-67, 47.3), (-66.0, 44.8), (-69, 41.0), (-74, 39.5), (-75, 36), (-75.0, 35.2), (-80, 31), (-79.5, 26.5),
           (-79.8, 25.1), (-81.8, 24.3), (-82.8, 27.5), (-84, 29.6), (-88, 30.0), (-89.6, 28.8), (-94, 29.3), (-97.15, 25.95),
           (-99.5, 27.5), (-101.4, 29.8), (-103, 29), (-104.5, 29.7), (-106.5, 31.78), (-108.2, 31.78), (-108.2, 31.33),
           (-111, 31.33), (-114.8, 32.5), (-117.1, 32.5), (-120.5, 34.2), (-122.8, 37.5), (-124.8, 40.5)]
MEXICO = [(-117.1, 32.53), (-114.72, 32.72), (-111.0, 31.33), (-108.2, 31.33), (-108.2, 31.78), (-106.5, 31.78), (-104.5, 29.6),
          (-103.0, 29.0), (-101.4, 29.8), (-99.5, 27.5), (-97.15, 25.95), (-95.5, 26.5), (-94.5, 21.0), (-92.0, 18.9), (-90.8, 22.2),
          (-86.2, 22.3), (-86.4, 20.5), (-87.2, 18.4), (-88.3, 18.5), (-89.15, 17.95), (-89.15, 17.82), (-90.98, 17.82),
          (-90.98, 17.25), (-91.43, 17.25), (-90.42, 16.08), (-91.73, 16.07), (-92.21, 15.26), (-92.23, 14.53), (-93.5, 13.4),
          (-104.0, 16.0), (-112.0, 21.5), (-117.5, 28.0), (-118.5, 32.6)]
GUATEMALA = [(-92.23, 14.53), (-92.21, 15.26), (-91.73, 16.07), (-90.42, 16.08), (-91.43, 17.25), (-90.98, 17.25), (-90.98, 17.82),
             (-89.15, 17.82), (-89.22, 15.89), (-88.2, 15.7), (-89.15, 15.07), (-89.35, 14.42), (-90.1, 13.7), (-91.5, 13.2)]
HONDURAS = [(-89.35, 14.42), (-89.15, 15.07), (-88.2, 15.7), (-86.0, 16.4), (-83.15, 15.6), (-83.15, 15.0), (-84.5, 14.62),
            (-85.0, 14.55), (-85.7, 13.85), (-86.0, 14.05), (-86.4, 13.75), (-86.7, 13.3), (-87.3, 12.98), (-87.8, 13.3),
            (-88.4, 13.9)]
SALVADOR = [(-90.1, 13.7), (-89.35, 14.42), (-88.4, 13.9), (-87.8, 13.3), (-87.9, 12.9), (-90.2, 13.3)]
NICARAGUA = [(-87.3, 12.98), (-86.7, 13.3), (-86.4, 13.75), (-86.0, 14.05), (-85.7, 13.85), (-85.0, 14.55), (-84.5, 14.62),
             (-83.15, 15.0), (-82.0, 15.2), (-82.2, 11.1), (-83.65, 10.93), (-84.7, 11.08), (-85.7, 11.08), (-85.75, 11.2),
             (-86.6, 10.8), (-88.3, 12.3)]
COSTA_RICA = [(-85.75, 11.2), (-85.7, 11.08), (-84.7, 11.08), (-83.65, 10.93), (-82.2, 10.9), (-82.56, 9.57), (-82.93, 9.07),
              (-82.9, 8.03), (-83.6, 7.3), (-86.6, 9.6), (-86.6, 10.8)]
PANAMA = [(-82.56, 9.57), (-82.93, 9.07), (-82.9, 8.03), (-82.6, 6.8), (-78.2, 6.4), (-77.9, 7.22), (-77.75, 7.7), (-77.35, 7.95),
          (-77.2, 8.5), (-77.37, 8.67), (-77.2, 9.4), (-80.0, 10.6), (-82.2, 10.9)]
COLOMBIA = [(-77.37, 8.67), (-77.2, 8.5), (-77.35, 7.95), (-77.75, 7.7), (-77.9, 7.22), (-78.2, 6.4), (-80.0, 4.0), (-79.6, 1.4),
            (-78.8, 1.4), (-77.4, 0.4), (-75.3, -0.1), (-73.6, -1.2), (-72.0, -2.4), (-70.0, -4.2), (-69.9, -4.2), (-69.4, -1.1),
            (-69.6, 0.6), (-70.0, 1.1), (-69.4, 1.75), (-68.2, 1.75), (-67.85, 2.0), (-67.25, 1.15), (-67.05, 1.3), (-67.4, 2.2), (-67.55, 3.1), (-67.85, 3.9), (-67.8, 4.6), (-67.55, 5.2), (-67.62, 5.7), (-67.5, 6.2), (-68.4, 6.25), (-69.4, 6.1), (-70.1, 7.0), (-72.0, 7.3),
            (-72.4, 8.0), (-72.7, 9.2), (-73.0, 9.7), (-72.9, 10.5), (-72.2, 11.1), (-71.3, 11.85), (-71.0, 13.2), (-76.0, 11.5),
            (-77.0, 9.4)]
VENEZUELA = [(-71.3, 11.85), (-72.2, 11.1), (-72.9, 10.5), (-73.0, 9.7), (-72.7, 9.2), (-72.4, 8.0), (-72.0, 7.3), (-70.1, 7.0),
             (-69.4, 6.1), (-68.4, 6.25), (-67.5, 6.2), (-67.62, 5.7), (-67.55, 5.2), (-67.8, 4.6), (-67.85, 3.9), (-67.55, 3.1), (-67.4, 2.2), (-67.05, 1.3), (-66.0, 0.8), (-64.0, 1.5), (-63.4, 2.2), (-64.6, 4.1), (-62.8, 4.0),
             (-60.7, 5.2), (-60.0, 6.0), (-59.8, 8.3), (-60.5, 11.2), (-64.0, 12.2), (-70.0, 13.0), (-71.0, 12.6)]
HAITI = [(-71.72, 19.72), (-71.75, 19.3), (-71.65, 19.0), (-71.95, 18.6), (-71.7, 18.3), (-71.75, 18.03), (-71.9, 17.3),
         (-75.2, 17.8), (-74.95, 18.9), (-73.75, 19.55), (-73.5, 20.4), (-71.7, 20.4)]   # Dec 12: clear of Cuba's eastern tip
DOMINICAN = [(-71.72, 19.72), (-71.7, 20.4), (-68.0, 20.3), (-67.8, 18.0), (-71.6, 17.3), (-71.75, 18.03), (-71.7, 18.3),
             (-71.95, 18.6), (-71.65, 19.0), (-71.75, 19.3)]
CUBA_BOX = (-85.2, 19.7, -74.0, 23.4)
PR_BOX = (-67.4, 17.8, -65.5, 18.6)
BORDERS = {'mexico': MEXICO, 'guatemala': GUATEMALA, 'honduras': HONDURAS, 'salvador': SALVADOR, 'nicaragua': NICARAGUA,
           'costa_rica': COSTA_RICA, 'panama': PANAMA, 'colombia': COLOMBIA, 'venezuela': VENEZUELA, 'haiti': HAITI,
           'dominican': DOMINICAN, 'us': US_POLY}
LAKE_NICARAGUA = [(-85.95, 11.95), (-85.55, 12.05), (-85.15, 11.85), (-84.85, 11.55), (-84.85, 11.2), (-85.15, 11.05),
                  (-85.55, 11.2), (-85.85, 11.5)]
GATUN_LAKE = [(-80.02, 9.25), (-79.85, 9.28), (-79.72, 9.22), (-79.68, 9.12), (-79.78, 9.05), (-79.92, 9.08), (-80.05, 9.15)]
CANAL_LINE = [(-79.92, 9.38), (-79.92, 9.27), (-79.85, 9.17), (-79.72, 9.12), (-79.65, 9.08), (-79.62, 9.02), (-79.58, 8.95),
              (-79.55, 8.88)]


def bbox(poly, pad=0.3):
    lo = [a for a, _ in poly]
    la = [b for _, b in poly]
    return (min(lo) - pad, min(la) - pad, max(lo) + pad, max(la) + pad)


def land_in(m, box, smooth=True):
    """the sheet's land rings clipped to a lon/lat box (a light path for a region fill)"""
    d = ''
    box = (m.lon(box[0]), box[1], m.lon(box[0]) + (box[2] - box[0]), box[3])
    for r in m.rings:
        lo = [a for a, _ in r]
        la = [c for _, c in r]
        if max(lo) < box[0] or min(lo) > box[2] or max(la) < box[1] or min(la) > box[3]:
            continue
        cr = _clip_ring([tuple(x) for x in r], box)
        if len(cr) >= 4:
            d += m.ring_path(cr, smooth)
    return d


# ---------------------------------------------------------------- country fills (Ep 4 treatments)
def hatch_defs4(scale=1.0):
    """one pattern per country with a hatch (fill + darker lines), and the European powers' grey hatches"""
    o = ''
    items = [(f'c_{k}', v['fill'], v['hatch'], v) for k, v in COUNTRY.items() if v['hatch']]
    items += [(f'h_{k}', v['fill'], v['hatch'], v) for k, v in POWERS.items()]
    for pid, fill, hatch, v in items:
        # optional per-country softening: ink (how dark the lines are), lw (line weight factor), sp (spacing factor)
        s = 18 * scale * v.get('sp', 1.0)
        dark = mix(fill, '#000000', v.get('ink', 0.38))
        scale_w = scale * v.get('lw', 1.0)
        lines = {'diag': f'<path d="M0,{s} L{s},0 M{-s / 2},{s / 2} L{s / 2},{-s / 2} M{s / 2},{s * 1.5} L{s * 1.5},{s / 2}" stroke="{dark}" stroke-width="{3 * scale_w}"/>',
                 'dots': f'<circle cx="{s / 2}" cy="{s / 2}" r="{2.8 * scale_w}" fill="{dark}"/>',
                 'cross': f'<path d="M0,{s} L{s},0 M0,0 L{s},{s}" stroke="{dark}" stroke-width="{2.2 * scale_w}"/>',
                 'horiz': f'<path d="M0,{s / 2} L{s},{s / 2}" stroke="{dark}" stroke-width="{3 * scale_w}"/>',
                 'vert': f'<path d="M{s / 2},0 L{s / 2},{s}" stroke="{dark}" stroke-width="{3 * scale_w}"/>'}[hatch]
        o += (f'<pattern id="{pid}" width="{s}" height="{s}" patternUnits="userSpaceOnUse">'
              f'<rect width="{s}" height="{s}" fill="{fill}"/>{lines}</pattern>')
    return o


def cpaint(key):
    c = COUNTRY[key]
    return f'url(#c_{key})' if c['hatch'] else c['fill']


def region(m, rid, poly, fill, stroke=None, op=1.0, extra=''):
    """land inside a hand-drawn polygon, as <g id=rid> (fade it with the frame's 'a' attrs)"""
    lp = land_in(m, bbox(poly))
    o = f'<clipPath id="{rid}_p"><path d="{smooth_path([m.xy(a_, b_) for a_, b_ in poly])}"/></clipPath>'
    st = f' stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round"' if stroke else ''
    return o + f'<g id="{rid}" opacity="{op}"><g clip-path="url(#{rid}_p)"><path id="{rid}_f" d="{lp}" fill="{fill}"{st} {extra}/></g></g>'


def cfill(m, key, op=1.0, rid=None, fill=None):
    """a country in its Ep 4 treatment (COUNTRY) as <g id=rid or 'cf_<key>'>"""
    rid = rid or f'cf_{key}'
    if key == 'cuba':
        return f'<g id="{rid}" opacity="{op}"><path d="{m.land_path(CUBA_BOX)}" fill="{fill or cpaint(key)}" stroke="{CORAL_D}" stroke-width="1.5"/></g>'
    if key == 'puerto_rico':
        return f'<g id="{rid}" opacity="{op}"><path d="{m.land_path(PR_BOX)}" fill="{fill or cpaint(key)}" stroke="{CORAL_D}" stroke-width="1.5"/></g>'
    if key == 'us':
        return region(m, rid, US_POLY, fill or TEAL, None, op)
    return region(m, rid, BORDERS[key], fill or cpaint(key), COUNTRY.get(key, {}).get('edge'), op)


def border_line(m, a, b, color=BONE_D, w=2.2, dash='6 6', op=0.7):
    """a dashed hand-drawn border between two known points of a polygon run (list of lon/lat)"""
    pts = [m.xy(*p) for p in a]
    return f'<path d="{polyd(pts)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}" opacity="{op}"/>'


# ---------------------------------------------------------------- small helpers
def catmull(pts, n=10):
    if len(pts) < 3:
        return pts
    P = [pts[0]] + pts + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            u = k / n
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * u + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * u * u
                                    + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * u ** 3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def partial(pts, prog):
    """the first prog (0..1, by length) of a polyline, and its head point and heading (radians)"""
    if prog <= 0 or len(pts) < 2:
        return [pts[0]], pts[0], 0.0
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.dist(a, b))
    tot = L[-1] * clamp(prog)
    out = [pts[0]]
    ang = 0.0
    for i in range(1, len(pts)):
        if L[i] <= tot:
            out.append(pts[i])
            ang = math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0])
        else:
            u = (tot - L[i - 1]) / max(1e-6, L[i] - L[i - 1])
            out.append((lerp(pts[i - 1][0], pts[i][0], u), lerp(pts[i - 1][1], pts[i][1], u)))
            ang = math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0])
            break
    return out, out[-1], ang


def polyd(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def route_pts(m, names, n=12):
    """a smooth world-space route through named places / (lon, lat) points"""
    pts = [m.xy(*(PL4[p] if isinstance(p, str) else p)) for p in names]
    return catmull(pts, n)


def line_on(pts_screen, prog, color=TEAL, w=7, op=1.0, dash=None):
    """a solid (or dashed) line drawn on to prog along screen-space points, with a dark halo"""
    p, head, ang = partial(pts_screen, prog)
    if len(p) < 2:
        return '', head, ang
    d = polyd(p)
    da = f' stroke-dasharray="{dash}"' if dash else ''
    o = (f'<path d="{d}" fill="none" stroke="#0d0c09" stroke-width="{w + 7}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.55 * op:.3f}"{da}/>'
         f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{op:.3f}"{da}/>')
    return o, head, ang


def dot_pin(x, y, color, r=9, op=1.0):
    return (f'<g opacity="{op:.3f}"><circle cx="{x:.1f}" cy="{y + 3:.1f}" r="{r + 3}" fill="#000" opacity="0.45"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 3}" fill="#0d0c09"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/></g>')


def tape(x, y, s, size=34, prog=1.0, fill=ORANGE, rot=-2.0, anchor='start'):
    """a small label strip without the safe-frame clamp (for labels that ride the map)"""
    return strip(x, y, s, size, prog, rot=rot, fill=fill, anchor=anchor, safe=False)


def credit(s, op=1.0):
    return T(110, 1030, s, 28, 'Plex', '#d9d2c4', 'start', ls=0.5, halo='#0d0c09', hw=5, op=op)


def card(lines, size=40, fill=CREAM, ink=INK, edge=None, family='Inter8'):
    """card_label's svg only (centred on 0,0); returns (svg, w, h)"""
    return card_label(lines, size=size, fill=fill, ink=ink, edge=edge, family=family)


def card_at(t, t0, x, y, lines, size=40, edge=None, rot=-1.5, fill=CREAM, ink=INK, t_out=None, family='Inter8'):
    """a card that pops on at t0 (and drops away at t_out), centred at x, y screen; kept inside the safe frame"""
    if t < t0:
        return ''
    body, w, h = card(lines, size, fill, ink, edge, family)
    x = min(max(x, 96 + w / 2 + 6), 1920 - 96 - w / 2 - 6)
    y = min(max(y, 54 + h / 2 + 6), 1080 - 54 - h / 2 - 6)
    s = pop(t, t0)
    op = 1.0
    if t_out is not None and t >= t_out:
        u = clamp((t - t_out) / 0.3)
        op = 1 - u
        y += 30 * u
    return g(x, y, s, body, rot, op)


def stamp(x, y, s, size=54, u=1.0, color=CORAL_D, rot=-12):
    """a rubber stamp that thumps on (u = time since it landed)"""
    if u <= 0:
        return ''
    k = 1.0 + 0.6 * (1 - ease_out(clamp(u / 0.18), 3))
    w = tw(s.upper(), size, 'Abril', 3) + 44
    h = size * 1.5
    body = (f'<rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" fill="none" stroke="{color}" stroke-width="7"/>'
            + T(0, size * 0.36, s.upper(), size, 'Abril', color, 'middle', ls=3))
    body = f'<rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="8" fill="#f2e9d8" opacity="0.82"/>' + body
    return f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot}) scale({k:.3f})" opacity="{min(1, u / 0.08):.3f}" filter="url(#tear)">{body}</g>'


def counter(x, y, value, label, u, size=96, color=CREAM, fmt='{:,.0f}', prefix='', suffix='', anchor='middle'):
    """a number that counts up over u 0..1 with its label under it"""
    if u <= 0:
        return ''
    v = value * ease_out(clamp(u), 3)
    s = prefix + fmt.format(v) + suffix
    return (T(x, y, s, size, 'Abril', color, anchor, halo='#0d0c09', hw=10)
            + T(x, y + size * 0.62, label.upper(), max(30, size * 0.34), 'Plex', BONE, anchor, ls=3, halo='#0d0c09', hw=7))


def flag(key, w=84, h=56):
    """small flat period flags, colours muted"""
    R_, B_, Wt, K_, G_ = '#a8443a', '#3b4a6b', '#ece5d6', '#2a2620', '#4c6b45'
    o = f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{Wt}"/>'
    if key == 'britain':
        o = (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{B_}"/>'
             f'<path d="M{-w / 2},{-h / 2} L{w / 2},{h / 2} M{w / 2},{-h / 2} L{-w / 2},{h / 2}" stroke="{Wt}" stroke-width="10"/>'
             f'<path d="M{-w / 2},{-h / 2} L{w / 2},{h / 2} M{w / 2},{-h / 2} L{-w / 2},{h / 2}" stroke="{R_}" stroke-width="3.5"/>'
             f'<rect x="{-w / 2}" y="-9" width="{w}" height="18" fill="{Wt}"/><rect x="-9" y="{-h / 2}" width="18" height="{h}" fill="{Wt}"/>'
             f'<rect x="{-w / 2}" y="-5" width="{w}" height="10" fill="{R_}"/><rect x="-5" y="{-h / 2}" width="10" height="{h}" fill="{R_}"/>')
    elif key == 'france':
        o += f'<rect x="{-w / 2}" y="{-h / 2}" width="{w / 3}" height="{h}" fill="{B_}"/><rect x="{w / 6}" y="{-h / 2}" width="{w / 3}" height="{h}" fill="{R_}"/>'
    elif key == 'germany':
        o += f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h / 3}" fill="{K_}"/><rect x="{-w / 2}" y="{h / 6}" width="{w}" height="{h / 3}" fill="{R_}"/>'
    elif key == 'italy':
        o += f'<rect x="{-w / 2}" y="{-h / 2}" width="{w / 3}" height="{h}" fill="{G_}"/><rect x="{w / 6}" y="{-h / 2}" width="{w / 3}" height="{h}" fill="{R_}"/>'
    elif key == 'japan':
        o += f'<circle r="{h * 0.3}" fill="{R_}"/>'
    elif key == 'us':
        for i in range(7):
            o += f'<rect x="{-w / 2}" y="{-h / 2 + i * h / 6.5:.1f}" width="{w}" height="{h / 13:.1f}" fill="{R_}"/>'
        o += f'<rect x="{-w / 2}" y="{-h / 2}" width="{w * 0.42:.1f}" height="{h * 0.54:.1f}" fill="{B_}"/>'
    return o + f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="none" stroke="#0d0c09" stroke-width="2"/>'


def flag_card(key, name, fill):
    """a cream card: the flag, the name; centred on 0,0"""
    w = max(150, tw(name, 30, 'Inter8', 2) + 36)
    return (f'<rect x="{-w / 2 + 8}" y="-48" width="{w}" height="118" rx="6" fill="#000" opacity="0.5" filter="url(#soft)"/>'
            f'<rect x="{-w / 2}" y="-56" width="{w}" height="118" rx="6" fill="{CREAM}"/>'
            f'<rect x="{-w / 2}" y="-56" width="{w}" height="10" rx="4" fill="{fill}"/>'
            f'<g transform="translate(0,-8)">{flag(key, 78, 52)}</g>' + T(0, 50, name, 30, 'Inter8', INK, 'middle', ls=2))


def steamer(k=1.0, fill=CREAM):
    """a small side-on steamship (one funnel), waterline at 0, ~90 px long"""
    return (f'<g transform="scale({k})"><path d="M-46,-6 L44,-6 L50,-10 L42,8 L-40,8 L-48,-2 z" fill="{fill}"/>'
            f'<path d="M-44,2 L46,2 L42,8 L-40,8 z" fill="#0d0c09" opacity="0.35"/>'
            f'<rect x="-22" y="-16" width="40" height="10" fill="#d9c08a"/><rect x="-6" y="-34" width="11" height="20" fill="#2a2620"/>'
            f'<rect x="-34" y="-30" width="3" height="24" fill="#2a2620"/><rect x="28" y="-26" width="3" height="20" fill="#2a2620"/></g>')


def ship_marker(x, y, ang, k=0.6, fill=CREAM):
    """a battleship riding a route: flipped to face its direction of travel, bobbing"""
    facing = 1 if math.cos(ang) >= 0 else -1
    return f'<g transform="translate({x:.1f},{y - 6:.1f})">{battleship(k, facing)}</g>'


def anchor_icon(c=CREAM, k=1.0):
    return (f'<g transform="scale({k})" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round">'
            f'<circle cy="-14" r="4"/><path d="M0,-10 V14 M-9,-4 H9 M-15,4 Q-14,16 0,16 Q14,16 15,4"/></g>')


def dollar_card(k=1.0, fill='#cfe3c4'):
    """a small flat banknote with a $"""
    return (f'<g transform="scale({k})"><rect x="-34" y="-18" width="68" height="36" rx="3" fill="#000" opacity="0.4" transform="translate(4,5)"/>'
            f'<rect x="-34" y="-18" width="68" height="36" rx="3" fill="{fill}" stroke="#4c6b45" stroke-width="2"/>'
            f'<ellipse rx="12" ry="12" fill="none" stroke="#4c6b45" stroke-width="2"/>'
            + T(0, 9, '$', 24, 'Abril', '#2f4a2a', 'middle') + '</g>')


def spark(x, y, u, size=14, color=CORAL):
    if u <= 0:
        return ''
    s = size * (back_out(clamp(u / 0.3), 2.0)) * (0.85 + 0.15 * math.sin(u * 9))
    o = ''
    if u < 0.9:
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 + 40 * ease_out(u / 0.9):.1f}" fill="none" stroke="{color}" stroke-width="3" opacity="{0.8 * (1 - u / 0.9):.3f}"/>'
    d = f'M0,{-s:.1f} L{s * 0.22:.1f},{-s * 0.22:.1f} L{s:.1f},0 L{s * 0.22:.1f},{s * 0.22:.1f} L0,{s:.1f} L{-s * 0.22:.1f},{s * 0.22:.1f} L{-s:.1f},0 L{-s * 0.22:.1f},{-s * 0.22:.1f} z'
    return o + (f'<g transform="translate({x:.1f},{y:.1f}) rotate({u * 20:.1f})"><path d="{d}" fill="#0d0c09" transform="scale(1.35)" opacity="0.6"/>'
                f'<path d="{d}" fill="{color}"/></g>')


def term_strip(x, y, word, gloss, prog=1.0, size=46):
    """a term in the C term-card look, riding a map: the word on an orange strip, the plain gloss in cream under it"""
    if prog <= 0:
        return ''
    o = strip(x, y, word, size, prog / 0.6 if prog < 0.6 else 1.0)
    if prog > 0.4:
        o += T(x + 8, y + size * 1.15, gloss, 38, 'Inter8', CREAM, 'start', halo='#0d0c09', hw=8, op=clamp((prog - 0.4) / 0.4))
    return o


# ---------------------------------------------------------------- portrait bubbles (agent D's files, or a placeholder)
def bubble(S, name, label, x, y, r=96, u=1.0, side='right'):
    """a round portrait bubble at x, y (screen), u = time since it popped. Uses ep4/img/portraits/<name>_duo.png when it
    exists, else a placeholder disc with a plain silhouette and the words PORTRAIT TO COME"""
    if u <= 0:
        return ''
    s = back_out(clamp(u / 0.35), 1.6)
    p = portrait(name)
    cid = f'bub_{name}'
    if not hasattr(S, '_bub'):
        S._bub = {}
    if name not in S._bub:
        S._bub[name] = S.img(p) if p else None
    href = S._bub[name]
    # the clipPath rides in the frame's own svg: bubbles are drawn inside frame(t), after the base page's <defs> are
    # written, so a clip appended to S.defs never reached the page and the cutout showed square (fixed Dec 7)
    o = f'<clipPath id="{cid}"><circle r="{r}"/></clipPath><circle r="{r + 12}" fill="#000" opacity="0.5" transform="translate(8,12)" filter="url(#soft)"/><circle r="{r + 10}" fill="{CREAM}"/>'
    if href:
        o += f'<g clip-path="url(#{cid})"><circle r="{r}" fill="#e8e0cc"/><image href="{href}" x="{-r * 1.3:.1f}" y="{-r * 0.92:.1f}" width="{2.6 * r:.1f}" height="{2.6 * r:.1f}" preserveAspectRatio="xMidYMin slice"/></g>'
    else:
        o += (f'<g clip-path="url(#{cid})"><rect x="{-r}" y="{-r}" width="{2 * r}" height="{2 * r}" fill="#b9b1a3"/>'
              f'<circle cy="{-r * 0.2:.1f}" r="{r * 0.36:.1f}" fill="#8d877c"/><ellipse cy="{r * 0.82:.1f}" rx="{r * 0.72:.1f}" ry="{r * 0.55:.1f}" fill="#8d877c"/></g>'
              + T(0, r * 0.08, 'PORTRAIT', 22, 'Plex', INK, 'middle', ls=2) + T(0, r * 0.08 + 26, 'TO COME', 22, 'Plex', INK, 'middle', ls=2))
    o += f'<circle r="{r + 10}" fill="none" stroke="{TEAL}" stroke-width="5"/>'
    lx = r + 30 if side == 'right' else -(r + 30)
    if label:
        o += strip(lx, r * 0.55, label, 40, clamp((u - 0.2) / 0.3), anchor='start' if side == 'right' else 'end', safe=False)
    return f'<g transform="translate({x:.1f},{y:.1f}) scale({s:.3f})">{o}</g>'


# ---------------------------------------------------------------- render, mux, verify
def next_word_after(stem, b):
    for w in Words4(stem).w:
        if w['s'] > b + 0.01:
            return w['s']
    return duration(stem)


def finish4(S, frame, stem, a, b, piece, stills, labels, slot, reads, kind='map', chunks=4, audio_end=None, keep=False, silent=False):
    """render in `chunks` parallel Chromium processes, encode, lay the chapter narration under it (silence while the
    chapter is only estimated), write 2d/<kind>/<piece>.mp4 + stills + a contact sheet, verify with ffprobe"""
    reads.check(S.dur)
    S.write(frame)
    d = S.dir
    shutil.rmtree(os.path.join(d, 'f'), ignore_errors=True)
    n = int(round(S.dur * FPS))
    step = -(-n // chunks)
    ps = [subprocess.Popen(['node', os.path.join(KIT, 'anim_render.mjs'), d, str(i * step), str(min(n - 1, (i + 1) * step - 1))],
                           stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True) for i in range(chunks)]
    for p in ps:
        _, err = p.communicate()
        if p.returncode:
            print(err[-3000:])
            raise SystemExit('render failed')
    r = subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), d, os.path.join(d, 'silent.mp4')], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-2000:], r.stderr[-2000:])
        raise SystemExit('encode failed')
    od = out_dir(kind)
    out = no_d(os.path.join(od, f'{piece}.mp4'))
    wv = None if silent else wav(stem)
    if wv:
        if audio_end is None:
            audio_end = min(b + 0.25, next_word_after(stem, b) - 0.04)
        e = min(a + S.dur, audio_end, duration(stem))
        fo = 0.2
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, 'silent.mp4'), '-ss', f'{a:.3f}', '-to', f'{e:.3f}', '-i', wv,
                        '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'afade=t=out:st={max(0, e - a - fo):.3f}:d={fo},apad',
                        '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    else:                                   # not recorded yet: a silent stereo track so the edit can drop it in
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, 'silent.mp4'), '-f', 'lavfi', '-i',
                        'anullsrc=r=48000:cl=stereo', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '128k',
                        '-shortest', out], check=True)
    sd = os.path.join(od, 'stills')
    os.makedirs(sd, exist_ok=True)
    pngs = []
    for ts in stills:
        p = os.path.join(sd, f'{piece}_{ts:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{min(ts, S.dur - 0.05):.3f}', '-i', out, '-frames:v', '1', p], check=True)
        pngs.append(p)
    sheet_ = contact_sheet(pngs, os.path.join(od, f'{piece}_contact.jpg'), cols=4, w=560,
                           labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(stills, labels)])
    pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type', '-of', 'json', out],
                        capture_output=True, text=True)
    info = json.loads(pr.stdout)
    types = sorted(s['codec_type'] for s in info['streams'])
    dur = float(info['format']['duration'])
    ok = types == ['audio', 'video'] and abs(dur - S.dur) < 0.3
    msg = (f'{piece}: {S.dur:.2f} s vs slot {slot:.2f} s ({S.dur - slot:+.2f}) {"SILENT" if silent else ("EST" if not wv else "REAL")} | ffprobe {dur:.2f} s '
           f'{"OK" if ok else "CHECK"} | {out}')
    print(msg)
    with open(os.path.join(BUILD, 'logs', 'owner_a.log'), 'a', encoding='utf-8') as fh:
        fh.write(msg + '\n')
    if ok and not keep:
        shutil.rmtree(os.path.join(d, 'f'), ignore_errors=True)
    return out, ok, pngs


def run_piece(spec, kind='map', test=None, chunks=4):
    """spec: dict(S, frame, stem, a, b, slot, R, stills, labels). test = [times] for quick stills only"""
    S, frame = spec['S'], spec['frame']
    if test:
        spec['R'].check(S.dur)
        outs = _XM.test_frames(S, frame, test)
        print('\n'.join(outs))
        return outs
    return finish4(S, frame, spec['stem'], spec['a'], spec['b'], S.name, spec['stills'], spec['labels'], spec['slot'], spec['R'],
                   kind=kind, chunks=chunks, silent=spec.get('silent', False))


def base_stage(name, m, fills, dur=10, frame_color=TEAL, mountains=False, extra_defs='', coast=1.0):
    """a stage with the desk and the sheet (SHEET group) and an overlay group 'ov'; returns S. coast < 1 thins the coastal
    water-lines (36/32/20/16.5 px in sheet px) for close-ups, so a camera at 3x doesn't swell them into blobs"""
    S = stage4(name, dur, grain=0.3, bg=False)
    S.defs.append(hatch_defs4() + extra_defs)
    body = sheet_svg(S, m, fills, frame=frame_color, extra_mountains=mountains)
    land = m.land_path()            # Dec 7: the land path is written once in <defs> and <use>d by every coast layer
    if land and body.count(f'd="{land}"') > 1:  # (the world page carried it 6x and Chromium timed out loading it)
        S.defs.append(f'<path id="landp_{name}" d="{land}"/>')
        body = body.replace(f'<path d="{land}"', f'<use href="#landp_{name}"')
    if coast != 1.0:
        for w in ('36', '32', '20', '16.5'):
            body = body.replace(f'stroke-width="{w}" stroke-linejoin="round"', f'stroke-width="{float(w) * coast:.1f}" stroke-linejoin="round"', 1)
        body = body.replace('transform="translate(3,5)"', f'transform="translate({3 * coast:.1f},{5 * coast:.1f})"', 1)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}<g id="wmarks"></g></g>')
    S.over.append('<g id="ov"></g>')
    return S


def fit_dur(R, slot, tail=0.3):
    """the piece's length: the slot (+tail) or the last text's reading time, whichever is longer"""
    need = max([it[1] + read_time(it[0], 4.0 if it[3] else 2.5) for it in R.items] or [0])
    return round(max(slot + tail, need + 0.1), 2)
