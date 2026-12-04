"""Owner A (maps) for Ep 3: every map piece in EXPLAINERS_EP3.md's owner table except #3 (ex_philippines3.py, the
approved sample). One file, one CLI; the look is ex_philippines3's (Ep 2 ex_maps sheet, Cam, strips, pins), the timings
come from the narration (Words3), never typed by hand.

  #9  cavite        ch 3  Cavite lights from Kawit, Spain falls back, 1896 -> 1897 ring round the bay
  #12 two_routes    ch 3  Hong Kong -> Manila Bay, the teal route; Spain's six ship cards tip and go grey
  #13 luzon         ch 3  Luzon fills coral from Cavite outward; ends on Kawit's pin pulsing
  #18 stepping      ch 4  the ember line San Francisco -> Hawaii -> Guam -> Manila -> China, the coal gauge, 400,000,000
  #19 spheres       ch 4  the five grey hatched zones on China's porcelain blue, flag cards, U.S. traders nudged off
  #22 paris3        ch 5  the treaty table with only the Philippines; $20,000,000 -> LESS THAN $3 A PERSON; lower third
  #48 to_china      ch 9  the troopship route Manila -> Taku, 9TH INFANTRY
  #49 north_china   ch 9  railways, mines, ports, missions, FOREIGN COURTS, the Yellow River flood
  #56 samar_dive    ch 10 sparks across the islands, the dive to Balangiga on Samar
  #61 batangas      ch 11 Batangas, SOUTH OF MANILA, a dashed line round each town, the countryside greys
  #84 to_caribbean  ch 15 the swing east to Cuba, THE PROMISE, 1898 struck, 1901

  python -X utf8 ex_maps_a3.py <piece> --test 1.0 4.5     quick stills into ep3/build/<piece>/test
  python -X utf8 ex_maps_a3.py <piece> [--chunks 3]         render -> C:/15minhistory_renders/ep3/renders/2d/<piece>/

Province and country shapes are Natural Earth 1:50m land clipped by hand-drawn outlines (no admin-1 download); lakes
(Taal, Laguna de Bay) are hand-drawn. China's colour is ex_style3.CHINA (porcelain blue, provisional).
"""
import json, math, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_maps3 import *          # noqa: F401,F403
import ex_maps as XM
import ex_style3 as X3
from kit import note, step12, FPS, clamp, ease_out, back_out, loop_path

KIT = XM.KIT

# ---------------------------------------------------------------- places (lon, lat)
KAWIT, MANILA, CAVITE_PT = (120.904, 14.445), (120.98, 14.60), (120.89, 14.485)
HK, MIRS = (114.17, 22.30), (114.45, 22.52)
BALANGIGA = (125.385, 11.11)
SF, HONOLULU, GUAM_PT, SHANGHAI = (237.58, 37.78), (202.14, 21.31), (144.75, 13.45), (121.47, 31.23)
TAKU, TIANJIN, BEIJING = (117.70, 38.97), (117.20, 39.13), (116.40, 39.90)
HAVANA = (277.64, 23.13)

# Qing China, 1898 (hand-drawn; sea sides run out to sea, the land clips them). Taiwan and Korea are outside it.
CHINA_POLY = [(124.4, 40.0), (123.2, 38.7), (123.3, 37.5), (121.8, 35.5), (122.5, 31.5), (122.6, 29.5), (121.0, 27.0),
              (120.0, 25.6), (119.8, 24.5), (118.5, 23.3), (117.0, 22.6), (114.5, 21.7), (111.5, 20.8), (111.3, 19.8),
              (111.2, 18.0), (109.3, 17.6), (108.2, 18.3), (108.4, 19.6), (109.6, 20.5), (108.2, 21.5), (106.7, 22.0),
              (106.5, 22.9), (105.3, 23.3), (103.9, 22.5), (102.2, 22.4), (101.6, 21.2), (100.2, 21.5), (99.2, 22.1),
              (98.7, 23.9), (97.6, 23.9), (98.2, 25.4), (98.7, 27.5), (97.5, 28.3), (96.0, 29.4), (94.0, 29.0),
              (92.0, 27.8), (88.9, 27.9), (86.0, 28.0), (82.0, 30.2), (79.0, 31.5), (78.5, 34.0), (78.0, 35.5),
              (74.5, 37.0), (73.5, 39.5), (76.0, 40.5), (80.0, 42.5), (80.5, 45.0), (83.0, 47.2), (85.5, 47.0),
              (87.5, 49.0), (90.0, 50.5), (95.0, 50.5), (98.0, 52.0), (102.0, 51.5), (107.0, 50.0), (108.5, 49.3),
              (114.0, 50.2), (117.0, 49.7), (119.5, 53.3), (123.0, 53.5), (126.5, 52.8), (128.0, 49.6), (131.0, 47.8),
              (134.7, 48.3), (133.0, 45.5), (131.2, 44.9), (131.0, 43.0), (130.5, 42.6), (129.5, 42.4), (128.0, 41.9),
              (126.5, 41.5), (125.0, 40.4)]
# the spheres (rough, as period cartoons drew them): zone polygon, the port it spreads from, where its flag card sits
SPHERES = [
    ('britain', 'BRITAIN', [(104, 31.5), (108, 32.5), (112, 31.8), (116, 31.8), (119, 32.8), (121.8, 32.4), (123.0, 31.0),
                            (121.8, 29.5), (118, 29.0), (114, 28.6), (110, 28.8), (106, 29.0), (104, 29.6)],
     SHANGHAI, (111.5, 30.6), [(122.15, 37.50), HK]),
    ('france', 'FRANCE', [(97.6, 23.9), (98.7, 23.9), (99.2, 22.1), (100.2, 21.5), (101.6, 21.2), (102.2, 22.4),
                          (103.9, 22.5), (105.3, 23.3), (106.5, 22.9), (106.7, 22.0), (108.2, 21.5), (109.6, 20.5),
                          (110.8, 20.4), (111.0, 21.6), (110.0, 22.6), (108.5, 24.5), (106, 26.0), (103.5, 27.5),
                          (100, 27.5), (98.7, 27.5), (98.2, 25.4)],
     (110.40, 21.20), (104.0, 25.0), []),
    ('germany', 'GERMANY', [(115.5, 36.0), (116.5, 38.0), (118.5, 38.2), (119.5, 37.6), (121, 37.9), (123.4, 37.5),
                            (121.8, 35.5), (119.4, 34.9), (118.0, 34.6), (116.3, 34.6)],
     (120.33, 36.07), (125.8, 35.2), []),
    ('russia', 'RUSSIA', [(119.5, 53.3), (123, 53.5), (126.5, 52.8), (128, 49.6), (131, 47.8), (134.7, 48.3), (133, 45.5),
                          (131.2, 44.9), (131, 43), (130.5, 42.6), (129.5, 42.4), (128, 41.9), (126.5, 41.5), (125, 40.4),
                          (124.4, 40.0), (121.0, 38.4), (120.5, 40.2), (119.0, 41.3), (119.5, 44), (122, 47),
                          (119.7, 49.5), (117.0, 49.7)],
     (121.25, 38.80), (127.6, 43.6), []),
    ('japan', 'JAPAN', [(116.5, 24.0), (117.0, 25.5), (118.0, 27.8), (120.0, 28.0), (121.2, 27.0), (122.5, 25.6),
                        (122.3, 21.8), (120.0, 21.7), (118.5, 23.3), (117.0, 22.6)],
     (119.30, 26.08), (125.6, 24.6), []),
]
US_POLY = [(-124.7, 48.4), (-123, 49), (-95, 49), (-89, 48), (-83, 46), (-82.5, 42), (-79, 43.5), (-75, 45), (-71, 45),
           (-67, 47.3), (-66.0, 44.8), (-69, 41.0), (-74, 39.5), (-75, 36), (-75.0, 35.2), (-80, 31), (-79.5, 26.5),
           (-79.8, 25.1), (-81.8, 24.3), (-82.8, 27.5), (-84, 29.6), (-88, 30.0), (-89.6, 28.8), (-94, 29.3), (-97.0, 25.9),
           (-99.5, 27.5), (-101.4, 29.8), (-103, 29), (-104.5, 29.7), (-106.5, 31.8), (-111, 31.3), (-114.8, 32.5),
           (-117.1, 32.5), (-120.5, 34.2), (-122.8, 37.5), (-124.8, 40.5)]
CAVITE = [(120.98, 14.50), (120.92, 14.53), (120.86, 14.53), (120.80, 14.46), (120.70, 14.36), (120.60, 14.30),
          (120.52, 14.22), (120.55, 14.10), (120.68, 14.12), (120.85, 14.12), (120.97, 14.10), (121.05, 14.14),
          (121.06, 14.25), (121.02, 14.35), (121.00, 14.42)]
BATANGAS = [(120.55, 14.12), (120.68, 14.12), (120.85, 14.12), (120.97, 14.10), (121.05, 14.14), (121.12, 14.20),
            (121.25, 14.15), (121.33, 14.05), (121.48, 13.95), (121.55, 13.75), (121.45, 13.62), (121.2, 13.60),
            (120.95, 13.62), (120.7, 13.68), (120.5, 13.8)]
BAY_RING = [(120.15, 14.95), (120.6, 15.3), (121.2, 15.2), (121.65, 14.7), (121.65, 14.0), (121.4, 13.55), (120.9, 13.55),
            (120.45, 13.75), (120.2, 14.3)]
TAAL_LAKE = [(120.92, 14.02), (120.97, 14.08), (121.03, 14.07), (121.08, 13.98), (121.07, 13.90), (121.0, 13.87),
             (120.94, 13.90), (120.91, 13.96)]
LAGUNA_LAKE = [(121.03, 14.40), (121.10, 14.52), (121.22, 14.52), (121.30, 14.45), (121.45, 14.38), (121.42, 14.23),
               (121.33, 14.25), (121.26, 14.30), (121.22, 14.20), (121.12, 14.22), (121.05, 14.30)]
YELLOW_RIVER = [(104.0, 36.0), (105.5, 37.3), (106.4, 38.4), (106.8, 39.6), (108.5, 40.7), (110.5, 40.5), (111.3, 39.4),
                (110.6, 37.5), (110.4, 35.6), (111.0, 34.8), (113.0, 34.9), (114.6, 34.9), (115.5, 35.6), (116.5, 36.3),
                (117.5, 36.9), (118.5, 37.6), (119.1, 37.75)]


# ---------------------------------------------------------------- the sheets
def sheet(b, k, seas=(), rose=None):
    m = PacAsia(b, k)
    if k >= 150:
        hand_coast(m)                   # CLEANUP 3: hand-traced Manila Bay / Batangas coast (no 1:10m download)
    m.seas = list(seas)
    m.rose = rose or ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    return m


def ph_sheet():
    return sheet((108.5, 3.5, 131.5, 23.8), 200, [(116.6, 15.2, 'SOUTH CHINA SEA', 92, 16), (126.6, 16.8, 'PACIFIC  OCEAN', 92, 18)],
                 rose=(128.6, 20.6))


def bay_sheet():
    return sheet((119.0, 12.8, 122.8, 15.6), 1000, [(120.76, 14.70, 'MANILA  BAY', 46, 10), (119.95, 13.85, 'SOUTH CHINA SEA', 60, 12)],
                 rose=(119.85, 14.95))


def chn_sheet():
    return sheet((75.0, -5.0, 165.0, 58.0), 60, [(115.5, 13.5, 'SOUTH CHINA SEA', 60, 12), (130.5, 26.0, 'PACIFIC  OCEAN', 70, 18),
                                                (123.6, 35.6, 'YELLOW SEA', 40, 8)], rose=(134.0, 17.0))


def pac_sheet():
    return sheet((55.0, -20.0, 275.0, 62.0), 30, [(175, 30, 'PACIFIC  OCEAN', 110, 30)], rose=(168, 6))


def world_sheet():
    return sheet((65.0, -30.0, 320.0, 75.0), 22, [(180, 30, 'PACIFIC  OCEAN', 80, 26), (293, 33, 'ATLANTIC', 46, 12),
                                                  (272.5, 24.6, 'GULF OF MEXICO', 30, 6)], rose=(168, 4))


def ll(pts):
    """US_POLY etc. in -180..180 -> the sheets' 0..360"""
    return [((a % 360), b) for a, b in pts]


def land_in(m, box, smooth=True):
    """the sheet's land rings clipped to a lon/lat box (a light path for a region fill)"""
    d = ''
    for r in m.rings:
        lo = [a for a, _ in r]
        la = [c for _, c in r]
        if max(lo) < box[0] or min(lo) > box[2] or max(la) < box[1] or min(la) > box[3]:
            continue
        cr = XM._clip_ring([tuple(x) for x in r], box)
        if len(cr) >= 4:
            d += m.ring_path(cr, smooth)
    return d


def bbox(poly, pad=0.3):
    lo = [a for a, _ in poly]
    la = [b for _, b in poly]
    return (min(lo) - pad, min(la) - pad, max(lo) + pad, max(la) + pad)


def region(m, rid, poly, fill, stroke=None, op=1.0, grow=None, extra=''):
    """land inside a hand-drawn polygon, as <g id=rid>; grow=(x, y) world: a circle clip <circle id=rid_c> (r animated)"""
    lp = land_in(m, bbox(poly))
    o = f'<clipPath id="{rid}_p"><path d="{smooth_path([m.xy(a_, b_) for a_, b_ in poly])}"/></clipPath>'
    if grow:
        o += f'<clipPath id="{rid}_g"><circle id="{rid}_c" cx="{grow[0]:.1f}" cy="{grow[1]:.1f}" r="0"/></clipPath>'
    st = f' stroke="{stroke}" stroke-width="1.4" stroke-linejoin="round"' if stroke else ''
    inner = f'<path id="{rid}_f" d="{lp}" fill="{fill}"{st} {extra}/>'
    if grow:
        inner = f'<g clip-path="url(#{rid}_g)">{inner}</g>'
    return o + f'<g id="{rid}" opacity="{op}"><g clip-path="url(#{rid}_p)">{inner}</g></g>'


def lake(m, poly):
    pts = [m.xy(a, b) for a, b in poly]
    return f'<path d="{smooth_path(pts)}" fill="{SEA}" stroke="{LAND_S}" stroke-width="2"/>'


def path_pts(m, pts):
    return [m.xy(a, b) for a, b in pts]


def catmull(pts, n=10):
    """a smooth polyline through pts (world)"""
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
    """the first prog (0..1, by length) of a polyline, and its head point"""
    if prog <= 0:
        return [], pts[0]
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + math.dist(a, b))
    tot = L[-1] * clamp(prog)
    out = [pts[0]]
    for i in range(1, len(pts)):
        if L[i] <= tot:
            out.append(pts[i])
        else:
            u = (tot - L[i - 1]) / max(1e-6, L[i] - L[i - 1])
            out.append((lerp(pts[i - 1][0], pts[i][0], u), lerp(pts[i - 1][1], pts[i][1], u)))
            break
    return out, out[-1]


def polyd(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts)


def dot_pin(x, y, color, r=9, op=1.0):
    return (f'<g opacity="{op:.3f}"><circle cx="{x:.1f}" cy="{y + 3:.1f}" r="{r + 3}" fill="#000" opacity="0.45"/>'
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r + 3}" fill="#0d0c09"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{color}"/></g>')


def tape(x, y, s, size=34, prog=1.0, fill=ORANGE, rot=-2.0, anchor='start'):
    """a small label strip without the safe-frame clamp (for labels that ride the map)"""
    return strip(x, y, s, size, prog, rot=rot, fill=fill, anchor=anchor, safe=False)


def credit(s, op=1.0):
    return T(110, 1030, s, 28, 'Plex', '#d9d2c4', 'start', ls=0.5, halo='#0d0c09', hw=5, op=op)


def flag(key, w=84, h=56):
    """small flat period flags, colours muted to sit with the greys"""
    R_, B_, Wt, K_ = '#a8443a', '#3b4a6b', '#ece5d6', '#2a2620'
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
    elif key == 'russia':
        o += f'<rect x="{-w / 2}" y="{-h / 6}" width="{w}" height="{h / 3}" fill="{B_}"/><rect x="{-w / 2}" y="{h / 6}" width="{w}" height="{h / 3}" fill="{R_}"/>'
    elif key == 'japan':
        o += f'<circle r="{h * 0.3}" fill="{R_}"/>'
    return o + f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="none" stroke="#0d0c09" stroke-width="2"/>'


def flag_card(key, name, fill):
    """a grey card: the flag, the country's name; centred on 0,0"""
    w = max(150, tw(name, 30, 'Inter8', 2) + 36)
    return (f'<rect x="{-w / 2 + 8}" y="-48" width="{w}" height="118" rx="6" fill="#000" opacity="0.5" filter="url(#soft)"/>'
            f'<rect x="{-w / 2}" y="-56" width="{w}" height="118" rx="6" fill="{CREAM}"/>'
            f'<rect x="{-w / 2}" y="-56" width="{w}" height="10" rx="4" fill="{fill}"/>'
            f'<g transform="translate(0,-8)">{flag(key, 78, 52)}</g>' + T(0, 50, name, 30, 'Inter8', INK, 'middle', ls=2))


def hatch_defs(scale=1.0):
    """one pattern per power: a grey wash (blue shows through) and its own hatch"""
    o = ''
    for key, p in X3.POWERS.items():
        s = 16 * scale
        dark = mix(p['fill'], '#000000', 0.45)
        lines = {'diag': f'<path d="M0,{s} L{s},0" stroke="{dark}" stroke-width="{3 * scale}"/>',
                 'dots': f'<circle cx="{s / 2}" cy="{s / 2}" r="{2.6 * scale}" fill="{dark}"/>',
                 'cross': f'<path d="M0,{s} L{s},0 M0,0 L{s},{s}" stroke="{dark}" stroke-width="{2.2 * scale}"/>',
                 'horiz': f'<path d="M0,{s / 2} L{s},{s / 2}" stroke="{dark}" stroke-width="{3 * scale}"/>',
                 'vert': f'<path d="M{s / 2},0 L{s / 2},{s}" stroke="{dark}" stroke-width="{3 * scale}"/>'}[p['hatch']]
        o += (f'<pattern id="h_{key}" width="{s}" height="{s}" patternUnits="userSpaceOnUse">'
              f'<rect width="{s}" height="{s}" fill="{p["fill"]}" opacity="0.62"/>{lines}</pattern>')
    return o


def steamer(k=1.0, fill=CREAM):
    """a small side-on steamship (one funnel), waterline at 0, ~90 px long"""
    return (f'<g transform="scale({k})"><path d="M-46,-6 L44,-6 L50,-10 L42,8 L-40,8 L-48,-2 z" fill="{fill}"/>'
            f'<path d="M-44,2 L46,2 L42,8 L-40,8 z" fill="#0d0c09" opacity="0.35"/>'
            f'<rect x="-22" y="-16" width="40" height="10" fill="#d9c08a"/><rect x="-6" y="-34" width="11" height="20" fill="#2a2620"/>'
            f'<rect x="-34" y="-30" width="3" height="24" fill="#2a2620"/><rect x="28" y="-26" width="3" height="20" fill="#2a2620"/></g>')


def anchor_icon(c=CREAM, k=1.0):
    return (f'<g transform="scale({k})" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round">'
            f'<circle cy="-14" r="4"/><path d="M0,-10 V14 M-9,-4 H9 M-15,4 Q-14,16 0,16 Q14,16 15,4"/></g>')


def pick_icon(c=CREAM, k=1.0):
    return (f'<g transform="scale({k})" stroke-linecap="round"><path d="M-12,14 L10,-10" stroke="#8a6a44" stroke-width="5"/>'
            f'<path d="M-2,-16 Q12,-16 18,-4" fill="none" stroke="{c}" stroke-width="5"/></g>')


def church_icon(c=CREAM, k=1.0):
    return (f'<g transform="scale({k})"><path d="M-12,14 V-2 L0,-12 L12,-2 V14 z" fill="{c}" stroke="#0d0c09" stroke-width="2"/>'
            f'<path d="M0,-12 V-26 M-5,-21 H5" stroke="{c}" stroke-width="3"/><rect x="-4" y="4" width="8" height="10" fill="#0d0c09"/></g>')


def farm_icon(c, k=1.0):
    return (f'<g transform="scale({k})"><rect x="-16" y="-10" width="32" height="20" rx="2" fill="{c}" stroke="#0d0c09" stroke-width="1.5"/>'
            + ''.join(f'<path d="M{-13 + i * 6.5},-8 V8" stroke="#0d0c09" stroke-width="1.4" opacity="0.5"/>' for i in range(5)) + '</g>')


def spark(x, y, u, size=14, color=CORAL):
    """a coral spark (4-point star, a quick ring), u = time since it lit; it twinkles, never burns"""
    if u <= 0:
        return ''
    s = size * (back_out(clamp(u / 0.3), 2.0)) * (0.85 + 0.15 * math.sin(u * 9))
    o = ''
    if u < 0.9:
        o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{6 + 40 * ease_out(u / 0.9):.1f}" fill="none" stroke="{color}" stroke-width="3" opacity="{0.8 * (1 - u / 0.9):.3f}"/>'
    d = f'M0,{-s:.1f} L{s * 0.22:.1f},{-s * 0.22:.1f} L{s:.1f},0 L{s * 0.22:.1f},{s * 0.22:.1f} L0,{s:.1f} L{-s * 0.22:.1f},{s * 0.22:.1f} L{-s:.1f},0 L{-s * 0.22:.1f},{-s * 0.22:.1f} z'
    return o + (f'<g transform="translate({x:.1f},{y:.1f}) rotate({u * 20:.1f})"><path d="{d}" fill="#0d0c09" transform="scale(1.35)" opacity="0.6"/>'
                f'<path d="{d}" fill="{color}"/></g>')


# ---------------------------------------------------------------- render, mux, verify, clean
def next_word_after(stem, b):
    for w in Words3(stem).w:
        if w['s'] > b + 0.01:
            return w['s']
    return duration(stem)


def finish_a(S, frame, stem, a, b, piece, stills, labels, slot, reads, chunks=3, audio_end=None):
    """render in `chunks` parallel Chromium processes, encode, lay the chapter narration under it, write
    2d/<piece>/<piece>.mp4 + a contact sheet, verify with ffprobe, then delete the build folder"""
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
    if audio_end is None:
        audio_end = min(b + 0.25, next_word_after(stem, b) - 0.04)
    e = min(a + S.dur, audio_end, duration(stem))
    od = out_dir(piece)
    out = no_d(os.path.join(od, f'{piece}.mp4'))
    fo = 0.2
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, 'silent.mp4'), '-ss', f'{a:.3f}', '-to', f'{e:.3f}', '-i', wav(stem),
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'afade=t=out:st={max(0, e - a - fo):.3f}:d={fo},apad',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    pngs = []
    for ts in stills:
        p = os.path.join(d, f'still_{ts:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1', p], check=True)
        pngs.append(p)
    sheet_ = contact_sheet(pngs, os.path.join(od, f'{piece}_contact.jpg'), cols=4, w=560,
                           labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(stills, labels)])
    pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,width,height,r_frame_rate',
                         '-of', 'json', out], capture_output=True, text=True)
    info = json.loads(pr.stdout)
    types = sorted(s['codec_type'] for s in info['streams'])
    dur = float(info['format']['duration'])
    ok = types == ['audio', 'video'] and abs(dur - S.dur) < 0.3
    msg = (f'{piece}: {S.dur:.2f} s vs slot {slot:.2f} s ({S.dur - slot:+.2f}) | ffprobe {dur:.2f} s {types} '
           f'{"OK" if ok else "CHECK"} | {out} | {sheet_}')
    print(msg)
    with open(os.path.join(BUILD, 'logs', 'owner_a.log'), 'a', encoding='utf-8') as fh:
        fh.write(msg + '\n')
    if ok:
        shutil.rmtree(d, ignore_errors=True)
    return out, ok


# ================================================================ #9 ex_cavite
def b_cavite():
    STEM = 'ch03_the_ally'
    _, a, b = slot3(STEM, 'When the revolution began', 'the whole revolution.')
    Wd = Words3(STEM, t0=a)
    T96, T_MEN, T_PROV = Wd.at('1896,'), Wd.at("Aguinaldo's men"), Wd.at('home province')
    T_VIC, T97, T_LED = Wd.at('first big victories'), Wd.at('1897'), Wd.at('Aguinaldo led')
    slot = b - a
    m = bay_sheet()
    S = stage3('ex_cavite', 10, grain=0.3, bg=False)
    kx, ky = m.xy(*KAWIT)
    fills = (region(m, 'ring', BAY_RING, CORAL, CORAL_D, op=0, grow=(kx, ky))
             + region(m, 'cav', CAVITE, CORAL, CORAL_D, op=1, grow=(kx, ky))
             + lake(m, TAAL_LAKE) + lake(m, LAGUNA_LAKE))
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    TOWNS = [(120.94, 14.40), (120.98, 14.23), (120.77, 14.32)]
    C0 = m.xy(120.80, 14.45)
    WIDE = m.xy(120.86, 14.45)
    cam = Cam([(0.0, C0[0], C0[1] - 20, 1.35), (T_VIC, C0[0] + 10, C0[1], 1.6), (T97 + 0.1, WIDE[0] + 40, WIDE[1] + 20, 0.9),
               (b - a + 1.0, WIDE[0] + 40, WIDE[1] + 25, 0.95)], drift=1.0)
    R = Reads('ex_cavite')
    R.add('KAWIT', 0.5)
    R.add('MANILA', 0.5)
    R.add('1896', T96 + 0.3, T97 + 0.05)
    R.add('CAVITE', T_PROV + 0.3)
    R.add('1897', T97 + 0.3)
    DUR = round(max(slot + 0.35, T97 + 0.3 + read_time('1897') + 0.1), 2)
    S.dur = DUR

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        A = {}
        A['cav_c'] = {'r': f'{560 * ease_io(clamp((t - T_MEN) / 1.6)):.1f}'}
        ur = ease_io(clamp((t - T97 - 0.1) / 1.6))
        A['ring_c'] = {'r': f'{300 + 1300 * ur:.1f}'}
        A['ring'] = {'opacity': f'{0.55 * clamp((t - T97 - 0.1) / 0.3):.3f}'}
        o = ''
        # the wave at the coral's edge
        if 0 < ur < 1:
            x, y = cs.p(kx, ky)
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{(300 + 1300 * ur) * cs.z:.1f}" fill="none" stroke="{CORAL}" stroke-width="4" opacity="{0.6 * (1 - ur):.3f}"/>'
        uc = clamp((t - T_MEN) / 1.6)
        if 0 < uc < 1:
            x, y = cs.p(kx, ky)
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{560 * ease_io(uc) * cs.z:.1f}" fill="none" stroke="{CREAM}" stroke-width="3" opacity="{0.7 * (1 - uc):.3f}"/>'
        # Spain's flags on three towns tip over and slide back toward Manila
        mx, my = cs.p(*m.xy(*MANILA))
        for i, tp in enumerate(TOWNS):
            x, y = cs.p(*m.xy(*tp))
            t0 = T_VIC + 0.05 + i * 0.25
            u = clamp((tq - t0) / 0.35)
            v = ease_io(clamp((tq - t0 - 0.35) / 0.7))
            op = fade(t, 0.2 + i * 0.12, 0.3) * (1 - clamp((tq - t0 - 0.85) / 0.25))
            if op > 0:
                fx, fy = lerp(x, mx, v * 0.8), lerp(y, my, v * 0.8)
                o += g(fx, fy, 1.3, spain_flag(tq + i), rot=-80 * ease_out(u), op=op)
        # Manila, held by Spain
        o += dot_pin(mx, my, SPAIN, 10, fade(t, 0.2, 0.3))
        o += place(mx + 22, my - 14, 'MANILA', 30, op=fade(t, 0.2, 0.3), anchor='start')
        # Kawit, his town
        x, y = cs.p(kx, ky)
        o += drop_pin(t, 0.15, x, y, CORAL, CORAL_D, 0.85)
        o += place(x - 26, y + 6, 'KAWIT', 30, op=fade(t, 0.25, 0.3), anchor='end')
        if t >= T_MEN:
            o += ring(x, y, (tq - T_MEN) / 1.0, 12, 90, CREAM, 4)
        # CAVITE, on the province
        px, py = cs.p(*m.xy(120.80, 14.22))
        o += place(px, py, 'CAVITE', 40, CREAM, op=fade(t, T_PROV, 0.35), ls=6)
        # the years
        o += f'<g opacity="{1 - fade(t, T97 - 0.05, 0.25):.3f}">' + strip(150, 200, '1896', 72, (tq - T96 - 0.05) / 0.27) + '</g>'
        o += strip(150, 200, '1897', 72, (tq - T97 - 0.05) / 0.27)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, C0[0], C0[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.5, T96 + 0.8, T_MEN + 1.2, T_PROV + 0.9, T_VIC + 0.9, T97 + 0.9, T_LED + 0.4, DUR - 0.15)]
    labels = ['Kawit, Manila', '1896', 'Cavite lights', 'CAVITE', 'Spain falls back', '1897', 'ring round the bay', 'end']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #12 ex_two_routes
def b_two_routes():
    STEM = 'ch03_the_ally'
    _, a, b = slot3(STEM, 'In May of 1898', 'in Manila Bay,')
    Wd = Words3(STEM, t0=a)
    T_MAY, T_FLEET, T_SANK, T_BAY = Wd.at('May'), Wd.at('American fleet'), Wd.at('sank'), Wd.at('Manila Bay,')
    slot = b - a
    m = ph_sheet()
    S = stage3('ex_two_routes', 10, grain=0.3, bg=False)
    body = sheet_svg(S, m, '', extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    route = catmull(path_pts(m, [MIRS, (115.6, 20.9), (117.4, 18.6), (119.3, 16.6), (119.80, 15.3), (120.10, 14.62),
                                 (120.38, 14.36), (120.60, 14.34), (120.72, 14.42), (120.84, 14.50)]), 12)   # in by Boca Grande
    HKX, MBX = m.xy(*HK), m.xy(120.75, 14.55)
    MID = ((HKX[0] + MBX[0]) / 2 + 60, (HKX[1] + MBX[1]) / 2)
    cam = Cam([(0.0, MID[0] + 120, MID[1] - 60, 0.56), (T_FLEET, MID[0] + 140, MID[1] + 20, 0.6), (T_SANK - 0.15, MBX[0] - 20, MBX[1] + 6, 3.1),
               (b - a + 2.0, MBX[0] - 22, MBX[1] + 6, 3.25)], drift=1.0)
    T_R0, T_R1 = T_FLEET - 0.25, T_SANK - 0.05
    R = Reads('ex_two_routes')
    R.add('HONG KONG', 0.5)
    R.add('MAY 1, 1898', T_MAY + 0.3)
    R.add('AMERICAN FLEET', T_FLEET + 0.35)
    R.add('MANILA BAY', T_R1 - 0.6)
    R.add("SPAIN'S SHIPS", T_R1 - 0.5)
    DUR = round(max(slot + 0.35, max(it[1] + read_time(it[0]) for it in R.items) + 0.1), 2)
    S.dur = DUR
    SHIPS = [(-75, -12), (-33, -4), (9, 0), (-60, 26), (-18, 32), (24, 30)]

    def ship_card(col, sunk):
        return (f'<rect x="-30" y="-20" width="60" height="36" rx="4" fill="#000" opacity="0.45" filter="url(#soft4)" transform="translate(4,6)"/>'
                f'<rect x="-30" y="-20" width="60" height="36" rx="4" fill="{col}" stroke="#0d0c09" stroke-width="2"/>'
                f'<g transform="translate(0,6)">{steamer(0.5, "#2a2620")}</g>')

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        o = ''
        pts = [cs.p(x, y) for x, y in route]
        pr = ease_io(clamp((tq - T_R0) / (T_R1 - T_R0)))
        o += dotted(pts, pr, TEAL, 7, 16)
        if 0 < pr < 1 or t >= T_R1:
            _, head = partial(pts, pr)
            o += g(head[0], head[1] - 6, 0.75, steamer(1.0, TEAL), op=1 - fade(t, T_R1 + 0.6, 0.4))
        hx, hy = cs.p(*HKX)
        o += dot_pin(hx, hy, GREY, 9, fade(t, 0.2, 0.3))
        o += place(hx + 22, hy - 16, 'HONG KONG', 30, op=fade(t, 0.2, 0.3), anchor='start')
        if t >= T_FLEET + 0.1:
            lx, ly = cs.p(*route[len(route) // 3])
            o += place(lx + 26, ly, 'AMERICAN FLEET', 28, TEAL, op=fade(t, T_FLEET + 0.05, 0.3), anchor='start')
        # Spain's ships in the bay, off Cavite: six cards; on "sank" they tip and go grey, one by one (no flames)
        cx, cy = cs.p(*m.xy(120.79, 14.56))
        sop = fade(t, T_R1 - 0.9, 0.3)
        if sop > 0:
            o += place(cx - 20, cy + 110, "SPAIN'S SHIPS", 28, SPAIN, op=sop)
            for i, (dx, dy) in enumerate(SHIPS):
                t0 = T_SANK + 0.1 + i * 0.13
                u = ease_io(clamp((tq - t0) / 0.45))
                col = mix(SPAIN, GREY_D, u)
                o += g(cx + 1.3 * dx, cy + 1.3 * dy + 8 * u, 0.8, ship_card(col, u), rot=-70 * u, op=sop * (1 - 0.35 * u))
        mx, my = cs.p(*m.xy(120.74, 14.70))
        o += place(mx, my, 'MANILA BAY', 30, op=fade(t, T_R1 - 0.7, 0.3), anchor='middle')
        o += strip(150, 200, 'May 1, 1898', 60, (tq - T_MAY - 0.05) / 0.27)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, MID[0], MID[1])}, 'h': {'ov': o}}

    stills = [round(x, 2) for x in (0.4, T_MAY + 0.8, T_FLEET + 0.5, T_SANK - 0.3, T_SANK + 0.9, DUR - 0.15)]
    labels = ['Hong Kong, Manila', 'MAY 1, 1898', 'the fleet sets out', 'Spain\'s ships', 'tipped, grey', 'end (route held)']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #13 ex_luzon
def b_luzon():
    STEM = 'ch03_the_ally'
    _, a, b = slot3(STEM, "Aguinaldo's army took", 'the main island,')
    Wd = Words3(STEM, t0=a)
    T_TOOK, T_MOST, T_LUZ = Wd.at('took most'), Wd.at('most of Luzon'), Wd.at('Luzon, the')
    slot = b - a
    m = ph_sheet()
    S = stage3('ex_luzon', 6, grain=0.3, bg=False)
    kx, ky = m.xy(*KAWIT)
    LBOX = (119.5, 12.5, 124.5, 18.8)
    lp = m.land_path(LBOX)
    fills = (f'<clipPath id="lz_g"><circle id="lz_c" cx="{kx:.1f}" cy="{ky:.1f}" r="0"/></clipPath>'
             f'<g clip-path="url(#lz_g)"><path d="{lp}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1.4"/></g>'
             f'<path id="lz_o" d="{lp}" fill="none" stroke="{CREAM}" stroke-width="5" stroke-linejoin="round" opacity="0"/>')
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    LC = m.xy(121.4, 15.9)
    R = Reads('ex_luzon')
    T_ST = T_MOST + 0.05
    R.add('LUZON, THE MAIN ISLAND', T_ST + 0.3)
    R.add('KAWIT', T_TOOK)
    DUR = round(max(slot + 0.35, T_ST + 0.3 + read_time('LUZON, THE MAIN ISLAND') + 0.1), 2)
    S.dur = DUR
    cam = Cam([(0.0, LC[0] + 80, LC[1], 0.62), (T_LUZ + 0.5, LC[0] + 40, LC[1] + 60, 0.66), (DUR - 0.6, kx + 30, ky - 40, 1.25),
               (DUR + 0.5, kx + 26, ky - 40, 1.32)], drift=1.0)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        A = {'lz_c': {'r': f'{1500 * ease_io(clamp((t - T_TOOK + 0.1) / 1.7)):.1f}'},
             'lz_o': {'opacity': f'{0.8 * clamp((t - 0.1) / 0.4) * (1 - fade(t, T_TOOK + 1.6, 0.6)):.3f}'}}
        o = ''
        x, y = cs.p(kx, ky)
        o += drop_pin(t, 0.1, x, y, CORAL, CORAL_D, 0.85)
        o += place(x - 26, y + 6, 'KAWIT', 28, op=fade(t, 0.15, 0.3), anchor='end')
        if t >= DUR - 1.6:
            o += ring(x, y, ((tq - (DUR - 1.6)) % 0.8) / 0.8, 12, 70, CREAM, 4)
        mx, my = cs.p(*m.xy(*MANILA))
        o += dot_pin(mx, my, SPAIN, 8, fade(t, 0.2, 0.3))
        o += strip(150, 260, 'Luzon,', 64, (tq - T_ST) / 0.27)
        o += strip(150, 350, 'the main island', 46, (tq - T_ST - 0.1) / 0.27, fill=BONE)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, LC[0], LC[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.3, T_TOOK + 0.8, T_ST + 0.6, DUR - 0.8, DUR - 0.1)]
    labels = ['Luzon outlined', 'coral from Cavite', 'LUZON, THE MAIN ISLAND', 'push to Kawit', 'end: Kawit pulsing']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #18 ex_stepping_stones
def b_stepping():
    import vec_test as VT
    STEM = 'ch04_stepping_stones'
    _, a, b = slot3(STEM, 'so if you wanted', 'million customers.')
    Wd = Words3(STEM, t0=a)
    T_CROSS, T_EVERY, T_REF = Wd.at('cross the Pacific'), Wd.at('every few thousand'), Wd.at('refuel.')
    T_GUAM, T_NEXT = Wd.at('Guam'), Wd.at('the next stop.')
    T_HAW = Wd.at('became part') - 0.5
    T_END, T_CHINA, T_400 = Wd.at('At the end'), Wd.at('China, with'), Wd.at('four hundred million people')
    T_PEOP, T_FAC, T_400B, T_CUST = Wd.at('people.'), Wd.at('factory owner'), Wd.at('four hundred million customers'), Wd.at('customers.')
    slot = b - a
    m = pac_sheet()
    S = stage3('ex_stepping', 10, grain=0.3, bg=False)
    S.defs.append('<radialGradient id="ember" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="#ffd27a"/>'
                  '<stop offset="0.35" stop-color="#ff7a2a"/><stop offset="1" stop-color="#ff5a1f" stop-opacity="0"/></radialGradient>'
                  '<radialGradient id="coalbed" cx="50%" cy="55%" r="70%"><stop offset="0" stop-color="#ff8a3a"/>'
                  '<stop offset="0.45" stop-color="#8a2a12"/><stop offset="1" stop-color="#1a0d08"/></radialGradient>'
                  '<filter id="eglow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>')
    fills = (region(m, 'us', ll(US_POLY), TEAL, None, op=0.3)
             + f'<g id="haw" opacity="1"><path id="haw_f" d="{m.land_path((198.0, 18.5, 206.0, 22.6))}" fill="{LAND}" stroke="{CORAL_D}" stroke-width="1"/></g>'
             + f'<path id="guam_f" d="{m.land_path((144.4, 13.0, 145.2, 13.8))}" fill="{LAND}" stroke="{CORAL_D}" stroke-width="1"/>'
             + f'<path id="ph_f" d="{m.land_path((116.5, 4.4, 127.0, 21.3))}" fill="{LAND}" stroke="{CORAL_D}" stroke-width="0.8"/>'
             + region(m, 'cn', CHINA_POLY, CHINA, CHINA_D, op=1, grow=m.xy(*SHANGHAI)))
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    stops = [SF, HONOLULU, GUAM_PT, (120.75, 14.55), SHANGHAI]
    legs = []
    for p0, p1, bow in zip(stops, stops[1:], (0.10, 0.06, 0.05, -0.12)):
        legs.append(bez(m.xy(*p0), m.xy(*p1), bow, 60))
    T_ARR = [T_HAW, T_GUAM, T_NEXT + 0.15, T_CHINA]
    T_DEP = [T_CROSS - 0.5, T_HAW + 0.55, T_GUAM + 0.45, T_NEXT + 0.75]
    T_BLUE = T_CHINA + 0.05
    CUST_FULL = T_CUST - 0.15        # the teal 'customers' finishes as the word starts (trim, CLEANUP 5)
    R = Reads('ex_stepping')
    R.add('2,000 MI', T_EVERY + 0.4, T_HAW + 0.6)
    R.add('HAWAII', T_HAW + 0.3)
    R.add('U.S., 1898', T_HAW + 0.45, T_HAW + 3.4)
    R.add('GUAM', T_GUAM + 0.3)
    R.add('TAKEN FROM SPAIN', T_GUAM + 0.45, T_GUAM + 3.2)
    R.add('MANILA', T_NEXT + 0.45)
    R.add('THE NEXT STOP', T_NEXT + 0.75, T_NEXT + 0.15 + 3.2)
    R.add('A NAVY BASE', T_NEXT + 0.75)
    R.add('CHINA', T_BLUE + 0.4)
    R.add('400,000,000', T_400 + 1.0, key=True)
    R.add('CUSTOMERS', CUST_FULL)
    R.add('MARKETS', T_CUST - 0.05)
    DUR = round(max(slot + 0.35, CUST_FULL + read_time('CUSTOMERS') + 0.1), 2)
    S.dur = DUR
    SFX, HWX, GMX, MNX, SHX = [m.xy(*p) for p in stops]
    WIDE = ((SFX[0] + MNX[0]) / 2, (SFX[1] + MNX[1]) / 2 + 40)
    CH = m.xy(112.0, 28.0)
    cam = Cam([(0.0, SFX[0] - 570, SFX[1] + 90, 0.83), (T_EVERY, SFX[0] - 780, SFX[1] + 210, 0.67),
               (T_HAW, HWX[0] - 150, HWX[1] - 60, 0.62), (T_GUAM - 0.3, WIDE[0] - 300, WIDE[1], 0.55),
               (T_NEXT + 0.3, (GMX[0] + MNX[0]) / 2 - 90, MNX[1] - 135, 0.63), (T_BLUE + 0.4, CH[0] + 180, CH[1] + 60, 0.63),
               (T_400 + 1.0, CH[0] + 240, CH[1] + 15, 0.6), (DUR + 0.5, CH[0] + 240, CH[1] + 30, 0.63)], drift=1.0)
    mi2000 = 3218.7 / (111.32 * math.cos(math.radians(30))) * COSL * m.k       # world px of 2,000 miles at 30 N

    def badge_card(fill, shade, icon, label, lit):
        body = VT.badge(fill if lit > 0.5 else '#2b2721', shade if lit > 0.5 else '#1f1c17', icon if lit > 0.5 else f'<g opacity="0.25">{icon}</g>')
        return f'<g transform="scale(0.5)">{body}</g>' + T(0, 108, label, 30, 'Inter8', CREAM, 'middle', ls=2, halo='#0d0c09', hw=6, op=lit)

    def gauge(level, flare):
        w = 150
        o = (f'<rect x="-6" y="-10" width="{w + 52}" height="96" rx="8" fill="#000" opacity="0.45" filter="url(#soft4)" transform="translate(5,7)"/>'
             f'<rect x="-6" y="-10" width="{w + 52}" height="96" rx="8" fill="{CREAM}"/>'
             f'<g transform="translate({w - 8},34)">{steamer(0.95, "#d8cfbd")}</g>'
             f'<rect x="10" y="56" width="{w + 20}" height="18" rx="4" fill="#2a2620"/>'
             f'<rect x="13" y="59" width="{(w + 14) * clamp(level):.1f}" height="12" rx="3" fill="{mix("#c0392b", "#ff9a3a", clamp(level * 1.6))}"/>'
             + T(8, 40, 'COAL', 28, 'Plex', INK, 'start', ls=2))   # 28 px label (x1.35 on screen)
        if flare > 0:
            o += f'<rect x="-6" y="-10" width="{w + 52}" height="96" rx="8" fill="none" stroke="#ffb347" stroke-width="5" opacity="{flare:.3f}"/>'
        return o

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        A = {}
        # islands taken: they light coral when the line reaches them
        A['haw_f'] = {'fill': mix(LAND, CORAL, clamp((t - T_ARR[0]) / 0.4))}
        A['guam_f'] = {'fill': mix(LAND, CORAL, clamp((t - T_ARR[1]) / 0.4))}
        A['ph_f'] = {'fill': mix(LAND, CORAL, clamp((t - T_ARR[2]) / 0.4))}
        A['cn_c'] = {'r': f'{2600 * ease_io(clamp((t - T_BLUE) / 1.3)):.1f}'}
        o = ''
        level, flare = 1.0, 0.0
        head = cs.p(*SFX)
        for i, leg in enumerate(legs):
            pts = [cs.p(x, y) for x, y in leg]
            u = clamp((tq - T_DEP[i]) / (T_ARR[i] - T_DEP[i]))
            pr = ease_io(u) if i else u ** 1.2
            if pr <= 0:
                continue
            done, hd = partial(pts, pr)
            d = polyd(done)
            cool = clamp((t - T_ARR[i] - 0.6) / 1.5)
            o += f'<path d="{d}" fill="none" stroke="#ff7a2a" stroke-width="16" opacity="{0.35 * (1 - 0.5 * cool):.3f}" filter="url(#eglow)" stroke-linecap="round"/>'
            o += f'<path d="{d}" fill="none" stroke="#0d0c09" stroke-width="9" opacity="0.6" stroke-linecap="round"/>'
            o += f'<path d="{d}" fill="none" stroke="{mix("#ffb347", "#b8481f", cool)}" stroke-width="5" stroke-linecap="round"/>'
            if pr < 1:
                head = hd
                level = 1 - 0.85 * u
            else:
                head = pts[-1]
                level = clamp((t - T_ARR[i]) / 0.35) if i + 1 < len(legs) and t < T_DEP[i + 1] else level
                flare = max(flare, 1 - clamp((t - T_ARR[i]) / 0.6))
        # the ember at the head (it flickers)
        fl = 0.85 + 0.15 * math.sin(tq * 23) * math.sin(tq * 7.3)
        o += f'<circle cx="{head[0]:.1f}" cy="{head[1]:.1f}" r="{30 * fl:.1f}" fill="url(#ember)"/>'
        o += f'<circle cx="{head[0]:.1f}" cy="{head[1]:.1f}" r="5" fill="#fff2c8"/>'
        # stop flares
        for i, p in enumerate((HWX, GMX, MNX, SHX)):
            if t >= T_ARR[i]:
                x, y = cs.p(*p)
                o += ring(x, y, (tq - T_ARR[i]) / 0.9, 10, 90, '#ffb347', 5)
        # the ship card with its coal gauge, riding near the ember
        gop = fade(t, 0.5, 0.4) * (1 - fade(t, T_BLUE + 0.5, 0.4))
        if gop > 0:
            o += g(clamp(head[0] - 140, 120, 1500), clamp(head[1] + 80, 120, 820), 1.35, gauge(level, flare), op=gop)
        # labels at the stops
        x, y = cs.p(*SFX)
        o += place(x + 18, y + 40, 'SAN FRANCISCO', 26, op=fade(t, 0.4, 0.3) * (1 - fade(t, T_GUAM, 0.4)), anchor='start')
        x, y = cs.p(*HWX)
        o += place(x, y + 52, 'HAWAII', 28, op=fade(t, T_ARR[0], 0.3))
        o += f'<g opacity="{1 - fade(t, T_ARR[0] + 3.4, 0.4):.3f}">' + tape(x - 70, y - 50, 'U.S., 1898', 32, (tq - T_ARR[0] - 0.15) / 0.27, fill=CORAL) + '</g>'
        x, y = cs.p(*GMX)
        o += place(x, y + 48, 'GUAM', 28, op=fade(t, T_ARR[1], 0.3))
        o += f'<g opacity="{1 - fade(t, T_ARR[1] + 3.2, 0.4):.3f}">' + tape(x - 110, y - 46, 'taken from Spain', 30, (tq - T_ARR[1] - 0.15) / 0.27, fill=CORAL) + '</g>'
        x, y = cs.p(*MNX)
        o += place(x - 30, y + 10, 'MANILA', 28, op=fade(t, T_ARR[2] - 0.1, 0.3), anchor='end')
        o += f'<g opacity="{1 - fade(t, T_ARR[2] + 3.2, 0.4):.3f}">' + tape(x + 50, y + 60, 'the next stop', 30, (tq - T_ARR[2] - 0.15) / 0.27, fill=CORAL) + '</g>'
        # the 2,000-mile ruler on the first leg
        rop = fade(t, T_EVERY, 0.3) * (1 - fade(t, T_HAW + 0.6, 0.4))
        if rop > 0:
            x0, y0 = cs.p(SFX[0] - 60, SFX[1] + 260)
            L = mi2000 * cs.z * ease_out(clamp((t - T_EVERY) / 0.4))
            o += (f'<g opacity="{rop:.3f}"><path d="M{x0:.1f},{y0:.1f} L{x0 - L:.1f},{y0:.1f}" stroke="#0d0c09" stroke-width="9"/>'
                  f'<path d="M{x0:.1f},{y0 - 14:.1f} V{y0 + 14:.1f} M{x0 - L:.1f},{y0 - 14:.1f} V{y0 + 14:.1f} M{x0:.1f},{y0:.1f} L{x0 - L:.1f},{y0:.1f}" stroke="{CREAM}" stroke-width="4"/>'
                  + T(x0 - L / 2, y0 - 22, '2,000 MI', 30, 'Plex', CREAM, 'middle', ls=3, halo='#0d0c09', hw=7) + '</g>')
        # China, and the counter
        cx, cy = cs.p(*m.xy(108.0, 33.0))
        o += place(cx, cy, 'CHINA', 48, CREAM, op=fade(t, T_BLUE + 0.1, 0.3), ls=10)
        if t >= T_400 - 0.1:
            u = ease_out(clamp((tq - T_400) / 1.0), 2)
            val = int(round(400_000_000 * u / 1_000_000)) * 1_000_000
            pulse = 1 + 0.06 * math.sin(math.pi * clamp((tq - T_400B) / 0.4))
            o += g(150, 860, pulse, strip(0, 0, f'{val:,}', 76, 1.0, fill=CHINA, safe=False))
            po = 1 - clamp((tq - T_400B - 0.4) / 0.3)
            o += T(160, 948, 'PEOPLE', 44, 'Inter8', CREAM, ls=4, op=fade(t, T_400 + 0.6, 0.3), halo='#0d0c09', hw=7)
            if t >= T_400B + 0.2:
                sp = clamp((t - T_400B - 0.2) / 0.3)
                o += f'<path d="M150,{934} L{150 + tw("PEOPLE", 44, "Inter8", 4) * sp + 20:.1f},{930}" stroke="{TEAL}" stroke-width="7" stroke-linecap="round"/>'
                o += note(150 + tw('PEOPLE', 44, 'Inter8', 4) + 40, 952, 'customers', 40, TEAL, prog=clamp((tq - T_400B - 0.5) / (CUST_FULL - T_400B - 0.5)))
        # the badges (Ep 1): the Admiral at Manila, the Businessman on "customers"
        lit_a = clamp((t - T_NEXT - 0.5) / 0.25)
        lit_b = clamp((t - T_CUST + 0.3) / 0.25)
        bo = fade(t, T_NEXT + 0.3, 0.3)
        if bo > 0:
            fill, shade, icon, _ = VT.ICONS[1]
            o += g(1700, 330, qpop(t, T_NEXT + 0.3, 0.5) if t < T_NEXT + 1 else 1.0, badge_card(fill, shade, icon, 'A NAVY BASE', lit_a), op=bo)
            fill, shade, icon, _ = VT.ICONS[0]
            o += g(1700, 640, qpop(t, T_NEXT + 0.45, 0.5) if t < T_NEXT + 1.2 else 1.0, badge_card(fill, shade, icon, 'MARKETS', lit_b), op=bo)
        # the opening: SH1's coal bed cools into the dark Pacific; the last ember sits on San Francisco
        co = 1 - ease_io(clamp(t / 1.0))
        if co > 0:
            x, y = cs.p(*SFX)
            o = (o + f'<rect width="1920" height="1080" fill="url(#coalbed)" opacity="{co:.3f}"/>'
                 + ''.join(f'<circle cx="{(i * 397) % 1920}" cy="{(i * 233) % 1080}" r="{10 + (i * 7) % 18}" fill="#ffb347" opacity="{co * 0.5:.3f}" filter="url(#eglow)"/>' for i in range(40))
                 + f'<circle cx="{x:.1f}" cy="{y:.1f}" r="34" fill="url(#ember)"/>')
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, WIDE[0], WIDE[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.3, T_EVERY + 1.0, T_HAW + 1.2, T_GUAM + 1.4, T_NEXT + 1.2, T_BLUE + 1.0, T_400 + 1.4, DUR - 0.15)]
    labels = ['coal bed -> Pacific', '2,000 MI', 'Hawaii, U.S. 1898', 'Guam', 'Manila, NAVY BASE', 'China blue', '400,000,000 people', 'customers, MARKETS']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ China sheet helpers (#19, #48, #49)
def china_fills(m, hatch_op=0.0, grow=False):
    o = region(m, 'cn', CHINA_POLY, CHINA, CHINA_D, op=1)
    for key, name, poly, port, card, extra in SPHERES:
        o += region(m, f'z_{key}', poly, f'url(#h_{key})', None, op=hatch_op, grow=m.xy(*port) if grow else None)
    return o


# ================================================================ #19 ex_spheres
def b_spheres():
    STEM = 'ch04_stepping_stones'
    _, a, b = slot3(STEM, 'By 1898, Britain', 'best deals.')
    Wd = Words3(STEM, t0=a)
    T98 = Wd.at('1898,')
    TN = {'britain': Wd.at('Britain'), 'france': Wd.at('France'), 'germany': Wd.at('Germany'), 'russia': Wd.at('Russia'),
          'japan': Wd.at('Japan')}
    T_GRAB, T_DEALS = Wd.at('grabbed'), Wd.at('where their own')
    slot = b - a
    m = chn_sheet()
    S = stage3('ex_spheres', 10, grain=0.3, bg=False)
    S.defs.append(hatch_defs(1.0))
    body = sheet_svg(S, m, china_fills(m, 0.0, grow=True), extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    C = m.xy(115.5, 32.5)
    cam = Cam([(0.0, C[0] + 40, C[1] + 10, 0.66), (T_GRAB, C[0] + 50, C[1], 0.7), (b - a + 1.0, C[0] + 50, C[1] + 6, 0.73)], drift=1.0)
    R = Reads('ex_spheres')
    R.add('1898', T98 + 0.3)
    R.add('CHINA', 0.4)
    for key, name, *_ in SPHERES:
        R.add(name, TN[key] + 0.35)
    DUR = round(max(slot + 0.35, max(it[1] + read_time(it[0]) for it in R.items) + 0.1), 2)
    S.dur = DUR
    TRADERS = [((131.0, 31.0), SHANGHAI), ((130.0, 36.5), (120.4, 36.0)), ((122.0, 18.5), (114.2, 22.3))]

    def trader():
        return (f'<rect x="-30" y="-22" width="60" height="44" rx="4" fill="#000" opacity="0.45" filter="url(#soft4)" transform="translate(4,6)"/>'
                f'<rect x="-30" y="-22" width="60" height="44" rx="4" fill="{TEAL}" stroke="#0d0c09" stroke-width="2"/>'
                f'<path d="M-30,-6 H30 M-30,8 H30" stroke="{TEAL_D}" stroke-width="3"/>' + T(0, 12, '$', 30, 'Inter8', INK, 'middle'))

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        A = {}
        o = ''
        for key, name, poly, port, card, extra in SPHERES:
            t0 = TN[key] - 0.05
            u = ease_io(clamp((t - t0) / 0.9))
            A[f'z_{key}_c'] = {'r': f'{1500 * u:.1f}'}
            A[f'z_{key}'] = {'opacity': f'{clamp((t - t0) / 0.15):.3f}'}
            for p in [port] + extra:
                x, y = cs.p(*m.xy(*p))
                o += dot_pin(x, y, X3.POWERS[key]['fill'], 7, fade(t, t0, 0.2))
                if t >= t0:
                    o += ring(x, y, (tq - t0) / 0.8, 8, 60, CREAM, 3)
            x, y = cs.p(*m.xy(*card))
            s = qpop(t, t0 + 0.1, 0.45)
            if s > 0:
                o += g(x, y, s * 0.92, flag_card(key, name, X3.POWERS[key]['fill']), rot=(-2, 2, -1.5, 1.5, -2.5)[list(TN).index(key)])
        x, y = cs.p(*m.xy(103.0, 36.0))
        o += place(x, y, 'CHINA', 52, CREAM, op=fade(t, 0.2, 0.3), ls=12)
        o += strip(150, 200, '1898', 64, (tq - T98 - 0.05) / 0.27)
        # U.S. traders come in from the sea and are nudged back off the coast
        for i, (frm, to) in enumerate(TRADERS):
            t0 = T_DEALS + 0.05 + i * 0.22
            if t < t0:
                continue
            u = clamp((tq - t0) / 1.2)
            fx, fy = m.xy(*frm)
            tx_, ty_ = m.xy(*to)
            k = ease_out(clamp(u / 0.5)) * 0.82 - 0.35 * ease_io(clamp((u - 0.5) / 0.5))
            x, y = cs.p(lerp(fx, tx_, k), lerp(fy, ty_, k))
            bump = math.sin(math.pi * clamp((u - 0.42) / 0.16)) * 8
            o += g(x + bump, y, 1.3, trader(), rot=-6 * bump / 8, op=clamp(u / 0.15))
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, C[0], C[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.4, TN['britain'] + 0.8, TN['germany'] + 0.6, TN['japan'] + 0.9, T_DEALS + 0.7, DUR - 0.15)]
    labels = ['China blue, 1898', 'Britain', 'France, Germany', 'all five', 'U.S. traders nudged off', 'end']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #48 ex_to_china
def b_to_china(v2=False):
    """v2 (Dec 3): re-timed to play at 1.0x in its slot (ends <= 0.4 s after "China."): the tape and Tianjin come in on
    "American soldiers" instead of "soldiers", and the piece ends at slot + 0.35 (no reading-time tail)"""
    STEM = 'ch09_the_siege'
    _, a, b = slot3(STEM, 'In the summer of 1900', 'to China.')
    Wd = Words3(STEM, t0=a)
    T_SUM, T_SOLD, T_PH, T_CH = Wd.at('summer'), Wd.at('soldiers'), Wd.at('Philippines to'), Wd.at('China.')
    slot = b - a
    m = chn_sheet()
    S = stage3('ex_to_china', 6, grain=0.3, bg=False)
    S.defs.append(hatch_defs(1.0))
    fills = china_fills(m, 0.0) + f'<path d="{m.land_path((116.5, 4.4, 127.0, 21.3))}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="0.8"/>'
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    route = catmull(path_pts(m, [(120.6, 14.45), (119.9, 16.5), (120.2, 19.6), (121.4, 21.6), (122.6, 24.0), (123.0, 28.0),
                                 (123.6, 32.5), (123.6, 36.4), (122.9, 38.0), (121.0, 38.55), (119.4, 38.8), TAKU]), 10)
    MN, TK = m.xy(*MANILA), m.xy(*TAKU)
    MID = ((MN[0] + TK[0]) / 2 + 30, (MN[1] + TK[1]) / 2)
    T_R0, T_R1 = T_SOLD - 0.1, T_PH + 0.7
    if v2:
        T_SOLD = Wd.at('American soldiers') - 0.05          # labels in 0.5 s sooner (the route keeps its timing)
    R = Reads('ex_to_china')
    R.add('SUMMER 1900', T_SUM + 0.3)
    R.add('MANILA', 0.3)
    R.add('9TH INFANTRY, FROM MANILA', T_SOLD + 0.35)
    R.add('TIANJIN', T_SOLD + 0.6)
    DUR = round(max(slot + 0.35, max(it[1] + read_time(it[0]) for it in R.items) + 0.1), 2)
    if v2:
        DUR = round(slot + 0.35, 2)
    S.dur = DUR
    cam = Cam([(0.0, MN[0] + 60, MN[1] - 160, 0.75), (T_SOLD, MID[0], MID[1] + 40, 0.48), (T_R1, MID[0] - 10, MID[1] - 20, 0.5),
               (DUR + 0.5, TK[0] + 120, TK[1] + 120, 0.6) if not v2 else (DUR + 0.5, MID[0] - 10, MID[1] - 50, 0.52)], drift=1.0)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        o = ''
        pts = [cs.p(x, y) for x, y in route]
        pr = ease_io(clamp((tq - T_R0) / (T_R1 - T_R0)))
        o += dotted(pts, pr, TEAL, 7, 16)
        if 0 < pr < 1:
            _, hd = partial(pts, pr)
            o += g(hd[0], hd[1] - 6, 0.7, steamer(1.0, TEAL))
        x, y = cs.p(*MN)
        o += drop_pin(t, 0.1, x, y, TEAL, TEAL_D, 0.8)
        o += place(x + 26, y + 10, 'MANILA', 28, op=fade(t, 0.15, 0.3), anchor='start')
        o += tape(x + 26, y + 70, '9th Infantry, from Manila', 32, (tq - T_SOLD - 0.05) / 0.27, fill=TEAL)
        x, y = cs.p(*TK)
        if t >= T_SOLD + 0.3:
            o += dot_pin(x, y, CHINA_D, 8, fade(t, T_SOLD + 0.3, 0.3))
            o += place(x - 24, y - 30, 'TIANJIN', 28, op=fade(t, T_SOLD + 0.3, 0.3), anchor='end')
        if t >= T_R1:
            o += drop_pin(t, T_R1, x, y, TEAL, TEAL_D, 0.8)
        cx, cy = cs.p(*m.xy(108.0, 33.0))
        o += place(cx, cy, 'CHINA', 48, CREAM, op=fade(t, 0.2, 0.3), ls=10)
        o += strip(150, 200, 'Summer 1900', 60, (tq - T_SUM - 0.05) / 0.27)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, MID[0], MID[1])}, 'h': {'ov': o}}

    stills = [round(x, 2) for x in (0.4, T_SOLD + 0.6, T_PH + 0.4, T_CH + 0.2, DUR - 0.15)]
    labels = ['Manila, SUMMER 1900', '9TH INFANTRY', 'the troopship route', 'Tianjin', 'end']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #49 ex_north_china
RAILS = [[TAKU, TIANJIN, BEIJING], [TIANJIN, (118.2, 39.6), (119.6, 39.95), (121.1, 40.8), (123.4, 41.8)],
         [(120.33, 36.07), (119.1, 36.7), (118.0, 36.8), (117.0, 36.65)], [BEIJING, (115.5, 38.87), (114.5, 37.0), (114.3, 34.8)],
         [(121.6, 38.9), (122.2, 40.6), (123.4, 41.8), (124.4, 43.9), (125.3, 45.2)]]
MINES = [(118.2, 39.7), (117.9, 36.5), (123.9, 41.85), (112.6, 37.9)]
PORTS = [TAKU, (120.33, 36.07), (121.25, 38.8), (122.15, 37.5)]
MISSIONS = [(116.6, 35.7), (115.2, 38.4), (123.0, 42.6), (112.6, 36.8), (119.2, 36.2)]
FARMS = [(114.6, 35.6), (115.4, 36.2), (116.2, 35.2), (115.0, 37.0), (116.4, 37.3), (117.2, 36.0), (114.0, 36.6),
         (117.6, 37.8), (113.6, 35.4), (116.0, 34.6)]


def b_north_china():
    STEM = 'ch09_the_siege'
    _, a, b = slot3(STEM, 'In northern China', 'of the north.')
    Wd = Words3(STEM, t0=a)
    T_N, T_RAIL, T_MINE, T_PORT = Wd.at('northern China'), Wd.at('railways,'), Wd.at('mines'), Wd.at('ports')
    T_MISS, T_LAWS, T_98 = Wd.at('missionaries'), Wd.at('under their own'), Wd.at('1898,')
    T_YR, T_FLOOD, T_FARMS = Wd.at('Yellow River'), Wd.at('flooded'), Wd.at('wrecked the farms')
    slot = b - a
    m = chn_sheet()
    S = stage3('ex_north_china', 10, grain=0.3, bg=False)
    S.defs.append(hatch_defs(0.7))
    rv = path_pts(m, YELLOW_RIVER)
    fills = china_fills(m, 0.35) + f'<path d="{polyd(catmull(rv, 8))}" fill="none" stroke="{CHINA_D}" stroke-width="4" stroke-linecap="round" opacity="0.9"/>'
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}<g id="wov"></g></g>')
    S.over.append('<g id="ov"></g>')
    rvc = catmull(rv[-8:], 8)
    TK = m.xy(*TAKU)
    NC = m.xy(117.0, 38.0)
    cam = Cam([(0.0, TK[0] + 120, TK[1] + 120, 0.6), (T_N + 1.0, NC[0], NC[1], 1.35), (T_LAWS, NC[0] + 20, NC[1] - 10, 1.4),
               (T_98 - 0.2, NC[0] - 30, NC[1] + 40, 1.35), (T_FLOOD + 0.5, NC[0] - 90, NC[1] + 120, 1.5),
               (b - a + 1.0, NC[0] - 100, NC[1] + 130, 1.55)], drift=1.0)
    COL_OUT = T_98 - 0.4
    R = Reads('ex_north_china')
    R.add('RAILWAYS', T_RAIL + 0.3, COL_OUT)
    R.add('MINES', T_MINE + 0.3, COL_OUT)
    R.add('PORTS', T_PORT + 0.3, COL_OUT)
    R.add('MISSIONS', T_MISS + 0.3, COL_OUT)
    R.add('FOREIGN COURTS', T_LAWS + 0.45, T_98 + 0.6)
    R.add('BEIJING', 0.5)
    R.add('TIANJIN', 0.5)
    R.add('1898', T_98 + 0.45)
    R.add('YELLOW RIVER', T_YR + 0.35)
    DUR = round(max(slot + 0.35, max(it[1] + read_time(it[0]) for it in R.items if it[2] is None) + 0.1), 2)
    S.dur = DUR
    rails = [path_pts(m, r) for r in RAILS]

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        w = ''
        # railways: hand-drawn lines with ties, drawn from the ports
        for i, r in enumerate(rails):
            done, _ = partial(r, ease_io(clamp((tq - T_RAIL - 0.08 * i) / 1.0)))
            if len(done) > 1:
                d = polyd(done)
                w += (f'<path d="{d}" fill="none" stroke="#0d0c09" stroke-width="9" stroke-linecap="round" opacity="0.7"/>'
                      f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="7" stroke-dasharray="2 7"/>'
                      f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="2.2"/>')
        # the flood: the river swells in a blue-grey wash across the plain
        uf = ease_io(clamp((t - T_FLOOD) / 1.6))
        if t >= T_YR:
            hi = clamp((t - T_YR) / 0.4)
            w += f'<path d="{polyd(rvc)}" fill="none" stroke="#8fa3b8" stroke-width="{6 + 4 * hi + 70 * uf:.1f}" stroke-linecap="round" stroke-linejoin="round" opacity="{0.35 + 0.25 * hi:.3f}"/>'
            w += f'<path d="{polyd(rvc)}" fill="none" stroke="#c9d6e3" stroke-width="{5 + 2 * hi:.1f}" stroke-linecap="round" opacity="{hi:.3f}"/>'
        o = ''
        # farms (on the plain, from the start); they sink to grey in the flood
        for i, p in enumerate(FARMS):
            x, y = cs.p(*m.xy(*p))
            uu = clamp((t - T_FARMS - 0.08 * i) / 0.5)
            o += g(x, y + 6 * uu, 1.4 * (1 - 0.15 * uu), farm_icon(mix('#b9a76a', '#6c6a66', uu)), op=fade(t, 0.8 + 0.05 * i, 0.3) * (1 - 0.3 * uu))
        for i, p in enumerate(MINES):
            x, y = cs.p(*m.xy(*p))
            s = pop(t, T_MINE + 0.1 * i)
            o += g(x, y, s * 1.5, f'<circle r="20" fill="#0d0c09" opacity="0.75"/>{pick_icon(CREAM)}')
        for i, p in enumerate(PORTS):
            x, y = cs.p(*m.xy(*p))
            s = pop(t, T_PORT + 0.1 * i)
            o += g(x, y, s * 1.5, f'<circle r="20" fill="#0d0c09" opacity="0.75"/>{anchor_icon(CREAM)}')
        for i, p in enumerate(MISSIONS):
            x, y = cs.p(*m.xy(*p))
            s = pop(t, T_MISS + 0.12 * i)
            o += g(x, y, s * 1.4, church_icon(CREAM))
        x, y = cs.p(*m.xy(*BEIJING))
        o += dot_pin(x, y, CHINA_D, 8, fade(t, 0.3, 0.3))
        o += place(x - 18, y - 16, 'BEIJING', 28, op=fade(t, 0.3, 0.3), anchor='end')
        tx, ty = cs.p(*m.xy(*TIANJIN))
        o += dot_pin(tx, ty, CHINA_D, 8, fade(t, 0.3, 0.3))
        o += place(tx - 18, ty + 34, 'TIANJIN', 28, op=fade(t, 0.3, 0.3), anchor='end')
        # the left column
        cop = 1 - fade(t, COL_OUT, 0.35)
        if cop > 0:
            o += f'<g opacity="{cop:.3f}">'
            o += strip(150, 230, 'Railways', 48, (tq - T_RAIL) / 0.27, fill=BONE)
            o += strip(150, 330, 'Mines', 48, (tq - T_MINE) / 0.27, fill=BONE)
            o += strip(150, 430, 'Ports', 48, (tq - T_PORT) / 0.27, fill=BONE)
            o += strip(150, 530, 'Missions', 48, (tq - T_MISS) / 0.27, fill=BONE)
            o += '</g>'
        # the seal card over Tianjin
        s = back_out(clamp((tq - T_LAWS - 0.05) / 0.3), 1.2) if t >= T_LAWS else 0
        sop = 1 - fade(t, T_98 + 0.6, 0.35)
        if s > 0 and sop > 0:
            card, cw, ch = card_label(['FOREIGN', 'COURTS'], 36, fill=CREAM, edge=GREY_D, family='Inter8', ls=3)
            seal = f'<circle cx="{cw / 2 - 10:.1f}" cy="{-ch / 2 + 10:.1f}" r="26" fill="#9b2f24" opacity="0.9"/>'
            o += g(tx + 150, ty - 120, (2.2 - 1.2 * s), card + seal, rot=-4, op=sop * clamp(s * 3))
        o += strip(150, 230, '1898', 64, (tq - T_98 - 0.15) / 0.27)
        if t >= T_YR:
            x, y = cs.p(*m.xy(112.0, 34.4))
            o += place(x, y, 'YELLOW RIVER', 32, '#d6e1ec', op=fade(t, T_YR, 0.35))
            o += strip(150, 330, 'Flood', 52, (tq - T_FLOOD - 0.05) / 0.27, fill='#8fa3b8')
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, NC[0], NC[1])}, 'h': {'wov': w, 'ov': o}}

    stills = [round(x, 2) for x in (0.5, T_RAIL + 1.0, T_PORT + 0.9, T_MISS + 0.9, T_LAWS + 0.9, T_98 + 0.9, T_FLOOD + 1.2, DUR - 0.15)]
    labels = ['north China', 'railways', 'mines, ports', 'missions', 'FOREIGN COURTS', '1898', 'the flood', 'farms grey']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #56 ex_samar_dive
def b_samar_dive():
    STEM = 'ch10_back_to_balangiga'
    _, a, b = slot3(STEM, 'Plenty of Filipinos', 'of Samar.')
    Wd = Words3(STEM, t0=a)
    T_FIL, T_KEPT, T_NOW, T_BAL, T_ISL = Wd.at('Filipinos kept'), Wd.at('kept fighting'), Wd.at('Now go back'), Wd.at('Balangiga,'), Wd.at('island of Samar')
    slot = b - a
    m = ph_sheet()
    S = stage3('ex_samar_dive', 6, grain=0.3, bg=False)
    lp = m.land_path((116.5, 4.4, 127.0, 21.3))
    sam = m.land_path((124.1, 10.9, 126.2, 12.7))
    fills = (f'<path id="sam_o" d="{sam}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="2" stroke-linejoin="round" opacity="0"/>')
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    SPARKS = [(120.6, 16.4), (121.3, 17.6), (121.0, 15.2), (121.6, 14.2), (122.9, 13.7), (123.6, 13.2), (124.9, 11.9),
              (125.4, 11.6), (125.0, 12.3), (124.9, 11.1), (124.7, 10.6), (122.6, 10.9), (123.3, 10.3), (120.9, 13.0)]
    BX = m.xy(*BALANGIGA)
    OV = m.xy(122.5, 14.0)
    T_D0 = T_NOW
    cam = Cam([(0.0, OV[0], OV[1], 0.62), (T_D0, OV[0] + 20, OV[1] + 10, 0.64), (T_ISL - 0.1, BX[0] - 60, BX[1] - 40, 2.0),
               (b - a + 1.5, BX[0] - 60, BX[1] - 44, 2.15)], drift=1.0)
    R = Reads('ex_samar_dive')
    R.add('SAMAR', T_D0 + 0.6)
    R.add('BALANGIGA', T_BAL + 0.35)
    DUR = round(max(slot + 0.35, T_BAL + 0.35 + read_time('BALANGIGA') + 0.1), 2)
    S.dur = DUR

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        A = {'sam_o': {'opacity': f'{0.9 * fade(t, T_D0 + 0.4, 0.4):.3f}'}}
        o = ''
        sop = 1 - fade(t, T_D0 + 0.6, 0.6)
        if sop > 0:
            o += f'<g opacity="{sop:.3f}">'
            for i, p in enumerate(SPARKS):
                x, y = cs.p(*m.xy(*p))
                o += spark(x, y, tq - (T_FIL + 0.08 * i * 0.9), 30)
            o += '</g>'
        x, y = cs.p(*m.xy(125.05, 11.85))
        o += place(x, y, 'SAMAR', 38, CREAM, op=fade(t, T_D0 + 0.4, 0.3), ls=8)
        bx, by = cs.p(*BX)
        if t >= T_BAL:
            o += drop_pin(t, T_BAL, bx, by, CORAL, CORAL_D, 0.9)
            o += place(bx + 30, by + 30, 'BALANGIGA', 30, op=fade(t, T_BAL + 0.05, 0.3), anchor='start')
            o += ring(bx, by, (tq - T_BAL - 0.3) / 1.0, 12, 90, CREAM, 4)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, OV[0], OV[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.3, T_KEPT + 0.6, T_D0 + 0.4, T_BAL + 0.6, DUR - 0.15)]
    labels = ['the islands', 'sparks: kept fighting', 'the dive', 'Balangiga', 'end (into B1)']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #61 ex_batangas
BTOWNS = [('TANAUAN', (121.150, 14.086)), ('LIPA', (121.163, 13.941)), ('ROSARIO', (121.205, 13.846)),
          ('SAN JUAN', (121.396, 13.826)), ('BATANGAS', (121.058, 13.757)), ('TAAL', (120.923, 13.881)),
          ('BALAYAN', (120.733, 13.937)), ('NASUGBU', (120.634, 14.072))]


def b_batangas():
    STEM = 'ch11_the_howling_wilderness'
    _, a, b = slot3(STEM, 'In the province of Batangas', 'December of 1901.')
    Wd = Words3(STEM, t0=a)
    T_BAT, T_SOUTH, T_BELL, T_LINE, T_TOWN, T_DEC = (Wd.at('Batangas,'), Wd.at('south of Manila'), Wd.at('General J.'),
                                                     Wd.at('drew a line'), Wd.at('each town'), Wd.at('December'))
    slot = b - a
    m = bay_sheet()
    S = stage3('ex_batangas', 10, grain=0.3, bg=False)
    fills = (region(m, 'bt', BATANGAS, CORAL, CORAL_D, op=0.0) + lake(m, TAAL_LAKE) + lake(m, LAGUNA_LAKE))
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    MN = m.xy(*MANILA)
    BC = m.xy(121.02, 13.92)
    cam = Cam([(0.0, (MN[0] + BC[0]) / 2 + 120, (MN[1] + BC[1]) / 2 + 40, 0.68), (T_SOUTH + 0.6, BC[0] + 40, BC[1] - 200, 0.8),
               (b - a + 1.0, BC[0] + 50, BC[1] - 190, 0.86)], drift=1.0)
    T_CAL = T_LINE + 0.3
    R = Reads('ex_batangas')
    R.add('MANILA', 0.3)
    R.add('BATANGAS', T_BAT + 0.3)
    R.add('SOUTH OF MANILA', T_SOUTH + 0.9)
    R.add('DEC 1901', T_CAL + 0.4)
    DUR = round(max(slot + 0.35, max(it[1] + read_time(it[0]) for it in R.items) + 0.1), 2)
    S.dur = DUR

    def calendar():
        return (f'<rect x="-96" y="-84" width="192" height="176" rx="8" fill="#000" opacity="0.5" filter="url(#soft)" transform="translate(8,12)"/>'
                f'<rect x="-96" y="-84" width="192" height="176" rx="8" fill="{CREAM}"/>'
                f'<rect x="-96" y="-84" width="192" height="52" rx="8" fill="{CORAL_D}"/><rect x="-96" y="-44" width="192" height="12" fill="{CORAL_D}"/>'
                + ''.join(f'<circle cx="{-60 + i * 40}" cy="-84" r="7" fill="#2a2620"/>' for i in range(4))
                + T(0, -46, '1901', 34, 'Inter8', CREAM, 'middle', ls=3) + T(0, 52, 'DEC', 74, 'Abril', INK, 'middle', ls=2))

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        ug = ease_io(clamp((t - T_TOWN) / 1.2))
        A = {'bt': {'opacity': f'{0.85 * fade(t, T_BAT, 0.5):.3f}'}, 'bt_f': {'fill': mix(CORAL, '#7d7870', ug)}}
        o = ''
        # the countryside goes grey (a grey wash over the province, the towns stay coral)
        mx, my = cs.p(*MN)
        o += dot_pin(mx, my, TEAL, 9, fade(t, 0.2, 0.3))
        o += place(mx + 22, my - 14, 'MANILA', 30, op=fade(t, 0.2, 0.3), anchor='start')
        for i, (nm, p) in enumerate(BTOWNS):
            x, y = cs.p(*m.xy(*p))
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{7 + 16 * ug:.1f}" fill="{CORAL}" opacity="{fade(t, T_BAT + 0.3 + 0.05 * i, 0.3):.3f}"/>'
            o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{CORAL}" stroke="#0d0c09" stroke-width="2" opacity="{fade(t, T_BAT + 0.3 + 0.05 * i, 0.3):.3f}"/>'
            u = clamp((tq - T_LINE - 0.18 * i) / 0.45)
            if u > 0:
                r = 30 * cs.z / 0.9
                lp_ = [(x + r * math.cos(-math.pi / 2 + 2 * math.pi * k / 48), y + r * math.sin(-math.pi / 2 + 2 * math.pi * k / 48)) for k in range(49)]
                done, _ = partial(lp_, ease_out(u, 2))
                if len(done) > 1:
                    d = polyd(done)
                    o += (f'<path d="{d}" fill="none" stroke="#0d0c09" stroke-width="8" opacity="0.55"/>'
                          f'<path d="{d}" fill="none" stroke="{CREAM}" stroke-width="3.5" stroke-dasharray="9 7"/>')
        x, y = cs.p(*m.xy(121.30, 13.70))
        o += place(x, y, 'BATANGAS', 40, CREAM, op=fade(t, T_BAT + 0.1, 0.3), ls=6)
        o += strip(150, 230, 'Batangas', 60, (tq - T_BAT) / 0.27)
        o += note(160, 330, 'south of Manila', 40, TEAL, prog=clamp((tq - T_SOUTH) / 0.9))
        s = qpop(t, T_CAL, 0.45)
        o += g(1660, 870, s, calendar(), rot=3)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, BC[0], BC[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.4, T_BAT + 0.8, T_SOUTH + 1.2, T_BELL + 1.0, T_LINE + 1.0, T_TOWN + 1.2, DUR - 0.15)]
    labels = ['Manila', 'Batangas', 'south of Manila', '(Bell bubble here, C)', 'a line round each town', 'countryside grey, DEC 1901', 'end']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #84 ex_to_caribbean
def b_to_caribbean():
    STEM = 'ch15_back_to_the_question'
    _, a, b = slot3(STEM, 'And in Cuba, the promise', 'being rewritten.')
    Wd = Words3(STEM, t0=a)
    T_CUBA, T_PROM, T_LAST, T_ALR, T_REW = Wd.at('Cuba,'), Wd.at('the promise'), Wd.at('last episode'), Wd.at('already'), Wd.at('rewritten.')
    slot = b - a
    m = world_sheet()
    S = stage3('ex_to_caribbean', 6, grain=0.3, bg=False)
    CUBA_B = (275.0, 19.6, 286.0, 23.4)
    fills = (region(m, 'us', ll(US_POLY), TEAL, None, op=0.3)
             + f'<path d="{m.land_path((116.5, 4.4, 127.0, 21.3))}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="0.8"/>'
             + f'<path d="{m.land_path((198.0, 18.5, 206.0, 22.6))}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1"/>'
             + f'<path d="{m.land_path((144.4, 13.0, 145.2, 13.8))}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1"/>'
             + f'<path d="{m.land_path((292.6, 17.8, 294.5, 18.6))}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1"/>'
             + f'<path id="cuba_f" d="{m.land_path(CUBA_B)}" fill="{LAND}" stroke="{CORAL_D}" stroke-width="1.2"/>')
    body = sheet_svg(S, m, fills, extra_mountains=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}</g>')
    S.over.append('<g id="ov"></g>')
    PH = m.xy(121.5, 14.0)
    CU = m.xy(280.5, 22.2)
    T_ARR = T_PROM + 0.15
    cam = Cam([(0.0, PH[0] + 160, PH[1] - 60, 0.95), (T_CUBA, PH[0] + 600, PH[1] - 120, 0.7), ((T_CUBA + T_ARR) / 2, (PH[0] + CU[0]) / 2, PH[1] - 200, 0.55),
               (T_ARR, CU[0] - 120, CU[1] + 30, 1.6), (b - a + 2.5, CU[0] - 130, CU[1] + 30, 1.7)], drift=1.0)
    T_STRIKE = T_ALR + 0.05
    R = Reads('ex_to_caribbean')
    R.add('CUBA', T_ARR + 0.3)
    R.add('THE PROMISE, 1898', T_ARR + 0.5)
    R.add('1901', T_STRIKE + 0.5)
    DUR = round(max(slot + 0.3, max(it[1] + read_time(it[0]) for it in R.items) + 0.1), 2)
    S.dur = DUR

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        A = {'cuba_f': {'fill': mix(LAND, CORAL, clamp((t - T_ARR) / 0.4))}}
        o = ''
        cx, cy = cs.p(*m.xy(*HAVANA))
        if t >= T_ARR:
            o += ring(cx, cy, (tq - T_ARR) / 1.0, 14, 160, CORAL, 5)
        x, y = cs.p(*m.xy(281.5, 20.6))
        o += place(x, y + 40, 'CUBA', 40, CREAM, op=fade(t, T_ARR, 0.3), ls=8)
        o += strip(150, 230, 'The promise, 1898', 58, (tq - T_ARR - 0.15) / 0.27)
        if t >= T_STRIKE:
            x0 = 150 + 0.28 * 58 + tw('THE PROMISE, ', 58, 'Abril')
            x1 = x0 + tw('1898', 58, 'Abril')
            sp = clamp((tq - T_STRIKE) / 0.2)
            o += f'<path d="M{x0 - 6:.1f},{212} L{lerp(x0 - 6, x1 + 8, sp):.1f},{200}" stroke="{TEAL}" stroke-width="8" stroke-linecap="round"/>'
            o += note(x1 + 34, 216, '1901', 52, TEAL, prog=clamp((tq - T_STRIKE - 0.2) / 0.3))
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, PH[0], PH[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.2, T_CUBA + 0.4, T_ARR + 0.6, T_STRIKE + 0.8, DUR - 0.15)]
    labels = ['the Philippines', 'the swing east', 'Cuba lights', '1898 struck, 1901', 'end']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels)


# ================================================================ #22 ex_paris3
def b_paris3(v2=False):
    """v2 (Dec 3): re-timed to play at 1.0x in its slot (ends 0.4 s after "Filipinos."): the silent lower-third gag is
    dropped (it needed ~4 s of reading after the line), the empty seats and place card come 0.3 s sooner and the camera
    pulls out 0.4 s sooner"""
    import ex_paris as EP
    STEM = 'ch05_keep_them'
    _, a, b = slot3(STEM, 'In December of 1898', 'asked the Filipinos.')
    Wd = Words3(STEM, t0=a)
    T_DEC, T_SIGNED, T_TREATY, T_HANDED, T_PH = (Wd.at('December'), Wd.at('signed'), Wd.at('peace treaty'),
                                                 Wd.at('handed over'), Wd.at('Philippines for'))
    T_20, T_LESS, T_THREE, T_NOB, T_FIL = Wd.at('twenty million'), Wd.at('less than'), Wd.at('three dollars'), Wd.at('nobody'), Wd.at('Filipinos.')
    slot = b - a
    T_LT = (b - a) + 0.05             # CLEANUP 5: lower third in tighter (was +0.1, read from +0.45, tail 0.25)
    LT_TEXT = 'PHILIPPINES Population: about 7.6 million Price: $20 million'
    T_FLIP = max(T_THREE + 0.1, T_20 + 0.4 + 2.52)
    R = Reads('ex_paris3')
    R.add('PARIS, DECEMBER 1898', T_DEC + 0.35)
    R.add('SPAIN', 0.8)
    R.add('UNITED STATES', 1.0)
    R.add('TREATY OF PEACE', T_TREATY + 0.6, T_HANDED + 1.5)
    R.add('THE PHILIPPINES', 1.0, T_NOB + 0.2)
    R.add('$20,000,000', T_20 + 0.4, T_FLIP)
    R.add('LESS THAN $3 A PERSON', T_FLIP + 0.35)
    R.add('THE PHILIPPINES (place card)', T_NOB + 1.0)
    R.add(LT_TEXT, T_LT + 0.3)
    DUR = round(T_LT + 0.3 + read_time(LT_TEXT) + 0.1, 2)
    NOB_IN, NOB_WIDE = 0.6, 1.3
    if v2:
        R.items = [it for it in R.items if it[0] != LT_TEXT]
        DUR = round(slot + 0.4, 2)
        T_LT = DUR + 99.0                          # no lower third
        NOB_IN, NOB_WIDE = 0.3, 0.9
    S = stage3('ex_paris3', DUR, grain=0.3, bg=False)
    S.defs.append(EP.floor_defs())
    S.defs.append('<filter id="sprsh" x="-20%" y="-20%" width="140%" height="140%"><feColorMatrix type="matrix" '
                  'values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.5 0"/><feGaussianBlur stdDeviation="5"/></filter>')
    DEL = os.path.join(X3.EP2, 'assets', 'paris_delegates')
    dels = [S.img(os.path.join(DEL, f'd{i}.png')) for i in range(1, 7)]
    sig = S.img(ARC2('ch07_treaty_of_paris_signatures_1898.jpg'))
    SPR_S, SPR_HEAD = 0.36, 100

    def delegate(href, top):
        w, h = 380 * SPR_S, 322 * SPR_S
        img = f'<image href="{href}" x="{-w / 2:.1f}" y="{-SPR_HEAD * SPR_S:.1f}" width="{w:.1f}" height="{h:.1f}"/>'
        body = f'<g transform="translate(5,8)" filter="url(#sprsh)">{img}</g>' + img
        return body if top else f'<g transform="rotate(180)">{body}</g>'
    SPAIN_X, CH_TOP, CH_BOT, CH_EMPTY = EP.SPAIN_X, EP.CH_TOP, EP.CH_BOT, EP.CH_EMPTY
    tx, ty, tw_, th = EP.TABLE
    room = f'<rect x="-900" y="-700" width="3720" height="2600" fill="url(#parq)"/>'
    room += '<rect x="-900" y="-700" width="3720" height="2600" fill="url(#desk)" opacity="0.55"/>'
    room += f'<rect x="{tx - 150}" y="{ty - 170}" width="{tw_ + 300}" height="{th + 340}" rx="8" fill="#3a2622" opacity="0.9"/>'
    room += f'<rect x="{tx - 130}" y="{ty - 150}" width="{tw_ + 260}" height="{th + 300}" rx="6" fill="none" stroke="#7d5a3a" stroke-width="4" opacity="0.7"/>'
    room += (f'<rect x="{tx + 16}" y="{ty + 26}" width="{tw_}" height="{th}" rx="16" fill="#000" opacity="0.6" filter="url(#soft)"/>'
             f'<rect x="{tx}" y="{ty}" width="{tw_}" height="{th}" rx="16" fill="#5a3424"/>'
             f'<rect x="{tx + 12}" y="{ty + 12}" width="{tw_ - 24}" height="{th - 24}" rx="10" fill="#6b3d2a"/>'
             f'<rect x="{tx + 40}" y="{ty + 40}" width="{tw_ - 80}" height="{th - 80}" rx="4" fill="#2f4a3a" opacity="0.85"/>')
    # the sheet: only the Philippines
    sw, sh = 250, 330
    sx, sy = 960 - sw / 2, ty + (th - sh) / 2
    ix, iy, iw, ih = sx + 14, sy + 14, sw - 28, sh - 28
    room += (f'<rect x="{sx + 8}" y="{sy + 12}" width="{sw}" height="{sh}" fill="#000" opacity="0.5" filter="url(#soft4)"/>'
             f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#efe6d2"/>'
             f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="{SEA}"/><rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" fill="none" stroke="#3a352c" stroke-width="3"/>')
    php = fit_rings(ne_rings((116.0, 4.5, 127.0, 21.5)), ix, iy, iw, ih, 0.08)
    room += f'<path d="{php}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="1.5"/>'
    S.world.append(f'<g id="SHEET">{room}<g id="wov"></g></g>')
    S.over.append('<g id="ov"></g>')
    SEATS = ''.join(g(x, CH_TOP, 1, delegate(dels[i], True)) + g(x, CH_BOT, 1, delegate(dels[3 + i], False)) for i, x in enumerate(SPAIN_X))
    MAPC = (sx + sw / 2, sy + sh / 2)
    WIDEC = (960, 640)
    cam = Cam([(0, 960, 470, 1.12), (T_SIGNED, 960, 465, 1.16), (T_HANDED - 0.5, MAPC[0] + 60, MAPC[1] + 20, 1.75),
               (T_LESS, MAPC[0] + 90, MAPC[1] + 20, 1.82), (T_NOB - 0.05, MAPC[0] + 90, MAPC[1] + 20, 1.84),
               (T_NOB + NOB_WIDE, WIDEC[0], WIDEC[1], 0.8), (max(DUR, T_NOB + NOB_WIDE + 0.1), WIDEC[0], WIDEC[1] - 6, 0.83)], drift=1.0)
    SIG_P = (1430, 470)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        w_ = ''
        for x in SPAIN_X:
            w_ += g(x, CH_TOP, 1.1, EP.chair(SPAIN, 1))
            w_ += g(x, CH_BOT, 1.1, EP.chair(TEAL_D, -1))
        w_ += SEATS
        # the real signature page slides onto the table
        u = ease_out(clamp((tq - T_TREATY + 0.1) / 0.5), 3)
        if u > 0:
            pw, ph_ = 170, 243
            doc = (f'<rect x="{-pw / 2 - 8}" y="{-ph_ / 2 - 8}" width="{pw + 16}" height="{ph_ + 16}" fill="#000" opacity="0.5" filter="url(#soft4)" transform="translate(6,9)"/>'
                   f'<rect x="{-pw / 2 - 8}" y="{-ph_ / 2 - 8}" width="{pw + 16}" height="{ph_ + 16}" fill="{CREAM}"/>'
                   f'<image href="{sig}" x="{-pw / 2}" y="{-ph_ / 2}" width="{pw}" height="{ph_}" preserveAspectRatio="xMidYMid slice" filter="url(#sepia)"/>')
            w_ += g(lerp(SIG_P[0] + 180, SIG_P[0], u), SIG_P[1], 1, doc, rot=4 - 2 * u)
        # the Philippines changes hands: ochre -> teal, a wipe
        p = clamp((tq - T_PH) / 0.45)
        if p > 0:
            w_ += (f'<clipPath id="phw"><rect x="{ix}" y="{iy}" width="{iw * ease_io(p):.1f}" height="{ih}"/></clipPath>'
                   f'<path d="{php}" fill="{TEAL}" stroke="{TEAL_D}" stroke-width="1.5" clip-path="url(#phw)"/>')
            if p < 1:
                w_ += f'<rect x="{ix + iw * ease_io(p) - 3:.1f}" y="{iy}" width="6" height="{ih}" fill="{CREAM}" opacity="0.7"/>'
        # nobody asked: where a third side's chairs would be, only the floor and a place card
        s = qpop(t, T_NOB + NOB_IN, 0.45)
        o = ''
        if s > 0:
            for x in EP.EMPTY_X:
                w_ += g(x, CH_EMPTY, s, '<rect x="-48" y="-40" width="96" height="84" rx="12" fill="none" stroke="#d9d2c4" stroke-width="3" stroke-dasharray="10 8" opacity="0.45"/>')
            px, py = cs.p(960, CH_EMPTY + 80, d=0.02)
            glow = clamp((tq - T_FIL) / 0.3)
            body = EP.place_card('THE PHILIPPINES')
            wpc = tw('THE PHILIPPINES', 30, 'Inter8', 2) + 44
            body = f'<rect x="{-wpc / 2 - 8:.1f}" y="-38" width="{wpc + 16:.1f}" height="68" rx="6" fill="{CORAL}" opacity="{0.55 * glow:.3f}"/>' + body
            o += g(px, py, s, body)
        lx, ly = cs.p(960, CH_TOP - 78)
        o += place(lx, ly, 'SPAIN', 34, SPAIN, op=fade(t, 0.5, 0.3))
        lx, ly = cs.p(960, CH_BOT + 100)
        o += place(lx, ly, 'UNITED STATES', 34, TEAL, op=fade(t, 0.7, 0.3))
        px, py = cs.p(sx + sw / 2, sy + sh + 34)
        o += place(px, py, 'THE PHILIPPINES', 28, CREAM, op=fade(t, 0.9, 0.3) * (1 - fade(t, T_NOB + 0.2, 0.3)), ls=1.5)
        # the price tag, then the flip
        ts = pop(t, T_20 - 0.05, 0.4)
        if ts > 0:
            px, py = cs.p(ix + iw * 0.72, iy + 60)
            k = ts * clamp(cs.z / 1.8, 0.7, 1.0)
            fl = clamp((tq - T_FLIP) / 0.3)
            sx_ = abs(math.cos(math.pi * fl))
            label = '$20,000,000' if fl < 0.5 else 'LESS THAN $3 A PERSON'
            o += f'<g transform="translate({px:.1f},{py:.1f}) scale({k * max(0.02, sx_):.3f},{k:.3f})">{EP.price_tag(label, 40)}</g>'
        o += strip(140, 150, 'Paris, December 1898', 48, (tq - T_DEC) / 0.27, rot=-2.5)
        # the lower third (the cut gag), held in silence
        if t >= T_LT:
            u = ease_out(clamp((tq - T_LT) / 0.35))
            y0 = 1080 - 60 - 230 * u
            o += (f'<g opacity="{u:.3f}"><rect x="96" y="{y0 + 10:.1f}" width="690" height="216" rx="6" fill="#000" opacity="0.5" filter="url(#soft)"/>'
                  f'<rect x="96" y="{y0:.1f}" width="690" height="216" rx="6" fill="#16140f" opacity="0.94"/>'
                  f'<rect x="96" y="{y0:.1f}" width="12" height="216" fill="{CORAL}"/>'
                  + strip(126, y0 + 64, 'Philippines', 52, (tq - T_LT - 0.1) / 0.27, safe=False)
                  + T(136, y0 + 136, 'Population: about 7.6 million', 40, 'Inter8', CREAM, op=fade(t, T_LT + 0.12, 0.15))
                  + T(136, y0 + 190, 'Price: $20 million', 40, 'Inter8', CREAM, op=fade(t, T_LT + 0.18, 0.12)) + '</g>')
        if t >= T_TREATY:
            o += credit('Treaty of Paris, signature page, 1898 (Halstead 1899, Internet Archive)', fade(t, T_TREATY + 0.4, 0.3) * (1 - fade(t, T_NOB, 0.3)))
        return {'t': {'SHEET': cs.tf}, 'h': {'wov': w_, 'ov': o}}

    stills = [round(x, 2) for x in (0.8, T_TREATY + 0.9, T_PH + 0.8, T_20 + 0.8, T_FLIP + 0.8, T_NOB + 1.6, T_LT + 0.8, DUR - 0.15)]
    labels = ['the table', 'signature page', 'Philippines to teal', '$20,000,000', 'LESS THAN $3 A PERSON', 'no seat, nobody asked', 'lower third', 'end']
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills, labels=labels,
                audio_end=min(b + 0.25, next_word_after(STEM, b) - 0.04))


PIECES = {'ex_cavite': b_cavite, 'ex_two_routes': b_two_routes, 'ex_luzon': b_luzon, 'ex_stepping_stones': b_stepping,
          'ex_spheres': b_spheres, 'ex_paris3': b_paris3, 'ex_to_china': b_to_china, 'ex_north_china': b_north_china,
          'ex_samar_dive': b_samar_dive, 'ex_batangas': b_batangas, 'ex_to_caribbean': b_to_caribbean}


if __name__ == '__main__':
    os.makedirs(os.path.join(BUILD, 'logs'), exist_ok=True)
    piece = sys.argv[1]
    P = PIECES[piece]()
    S = P['S']
    if '--test' in sys.argv:
        P['R'].check(S.dur)
        ts = [float(x) for x in sys.argv[sys.argv.index('--test') + 1:]] or P['stills']
        print('\n'.join(test_frames(S, P['frame'], ts)))
        print(f'{piece}: {S.dur:.2f} s vs slot {P["slot"]:.2f} s ({S.dur - P["slot"]:+.2f})')
    else:
        ch = int(sys.argv[sys.argv.index('--chunks') + 1]) if '--chunks' in sys.argv else 3
        finish_a(S, P['frame'], P['stem'], P['a'], P['b'], piece, P['stills'], P['labels'], P['slot'], P['R'], chunks=ch,
                 audio_end=P.get('audio_end'))
