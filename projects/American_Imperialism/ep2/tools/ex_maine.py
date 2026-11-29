"""#9 maine (ch 6): "So what did blow up the Maine? In 1898 the Navy said a mine ... In 1976 ... an accident, a coal fire
next to the ship's gunpowder. A 1998 study said it could've been either. Nobody knew in 1898. They went to war anyway."
A flat side cutaway of the bow on a dark tablet, hand-built from simple geometry like a museum placard (straight lines,
flat fills, one curve where the hull turns to the keel): white hull, red-brown bottom, ram bow and anchor, one turret
and gun, a bridge and mast, three decks, and below the waterline two big rooms side by side, the COAL BUNKER (a
low-poly heap of coal) and the MAGAZINE (rows of brass powder cans on shelves, a hoist up to the turret). The
waterline in teal. On "a mine" a mine rises under the hull and 1898 MINE is stamped straight onto the desk. On
"In 1976" the camera eases toward the bunker; COAL BUNKER and MAGAZINE label the two rooms; the bunker glows and heat
spreads through the wall into the magazine; 1976 ACCIDENT. On "either" both drawings sit half-faded together;
1998 EITHER. On "They went to war anyway" the drawing dims and the three stamps stay up together. No blast, no bodies.
The stamps are rubber-stamp ink on the dark desk (no cards): patchy coverage, worn edges, a slight turn, a quick press.
  python ep2/tools/ex_maine.py [--stills]
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_diag import *   # noqa: F401,F403
import vkit as _vk

STEM = 'ch06_the_maine'

# ---------------------------------------------------------------- the ship (page px, bow to the left)
TB = (350, 40, 1186, 790)          # tablet box (x, y, w, h); the ship runs on past its right edge
WL = 450                           # the waterline
HULL_BG = '#2a2722'                # ink for outlines and dark cut spaces
WHITE, WHITE_S = BONE, '#d9d1c2'   # hull above water, its shade side
RED, RED_D = '#6e5444', '#5c4a3c'  # the bottom paint
STEEL, STEEL_D = BONE_D, '#a89f8e'  # cut edges of decks and bulkheads
ROOM_HI, ROOM_LO = '#4a463e', '#3e3a33'
BRASS, BRASS_D = '#b49a62', '#8c6e55'

BUNK = [(700, 462), (1060, 462), (1060, 622), (812, 622), (742, 614), (700, 596)]
WALL = (1060, 1072)
MAG = ((1072, 462), (1480, 622))
MINE = (1000, 742)


def _pts(p):
    return ' '.join(f'{x:.1f},{y:.1f}' for x, y in p)


def coal_heap():
    """a low-poly heap: a straight-line ridge, faceted in three tones; returns (svg, ember points)"""
    rnd = random.Random(11)
    x0, x1, base = 704, 1056, 620
    ridge = []
    n = 12
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        hump = math.sin(math.pi * (0.15 + 0.75 * i / n))           # heaped toward the middle
        y = 560 - 62 * hump + rnd.uniform(-9, 9)
        ridge.append((x, y))
    o = f'<polygon points="{_pts(ridge + [(x1, base), (x0, base)])}" fill="#2c2823"/>'
    tones = ['#36322b', '#25221d', '#302c26']
    embers = []
    for i in range(n):                                              # the ridge, faceted
        (ax, ay), (bx, by) = ridge[i], ridge[i + 1]
        mx, my = (ax + bx) / 2 + rnd.uniform(-6, 6), max(ay, by) + rnd.uniform(14, 22)
        o += f'<polygon points="{_pts([(ax, ay), (bx, by), (mx, my)])}" fill="{tones[i % 3]}"/>'
        embers.append(((ax + bx + mx) / 3, (ay + by + my) / 3 + 4))
    for row, yc in enumerate((568, 598)):                           # lumps lower in the heap: small flat-faced stones
        for k in range(9 - row):
            cx = x0 + 26 + (k + 0.5 * row) * 38 + rnd.uniform(-6, 6)
            top = 560 - 62 * math.sin(math.pi * (0.15 + 0.75 * (cx - x0) / (x1 - x0)))
            if yc - 10 < top + 18:
                continue
            w, h = rnd.uniform(14, 20), rnd.uniform(8, 11)
            cy = yc + rnd.uniform(-4, 4)
            lump = [(cx - w, cy), (cx - w * 0.3, cy - h), (cx + w * 0.6, cy - h * 0.8), (cx + w, cy + h * 0.2), (cx + w * 0.2, cy + h)]
            o += f'<polygon points="{_pts(lump)}" fill="{tones[(k + row) % 3]}"/>'
            o += f'<polygon points="{_pts(lump[:3])}" fill="#3d3830"/>'
            embers.append((cx, cy))
    return o, embers


def magazine():
    """the powder room: shelves of brass cans (simple repeated rectangles)"""
    (x0, y0), (x1, y1) = MAG
    o = f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" fill="#40352c"/>'
    rows, cols = 4, 13
    cw, ch, gap = 20, 26, 9.2
    sx = x0 + 18
    for r in range(rows):
        shelf = y0 + 8 + (r + 1) * 37.5
        o += f'<rect x="{x0}" y="{shelf:.1f}" width="{x1 - x0}" height="4" fill="{STEEL_D}"/>'
        for c in range(cols):
            if c == 6:                                                # an aisle down the middle
                continue
            x = sx + c * (cw + gap) + (8 if c > 6 else 0)
            y = shelf - ch
            o += (f'<rect x="{x:.1f}" y="{y:.1f}" width="{cw}" height="{ch}" rx="2" fill="{BRASS}"/>'
                  f'<rect x="{x:.1f}" y="{y + 8:.1f}" width="{cw}" height="4" fill="{BRASS_D}"/>'
                  f'<rect x="{x + 5:.1f}" y="{y - 3:.1f}" width="{cw - 10}" height="3" fill="{BRASS_D}"/>')
    return o


def ship():
    """the whole static drawing, page px; returns (svg, ember points)"""
    # hull outline: bow top -> sheer -> off the right edge -> keel -> the turn (one curve) -> ram -> stem
    hull = 'M585,272 L760,290 L1600,296 L1600,640 L800,640 Q660,640 590,606 L532,586 L500,566 L548,540 L566,450 Z'
    o = (f'<clipPath id="hullc"><path d="{hull}"/></clipPath>'
         f'<path d="{hull}" fill="#000" opacity="0.35" transform="translate(6,8)" filter="url(#sh10)"/>'
         f'<path d="{hull}" fill="{RED}"/>'
         f'<g clip-path="url(#hullc)">'
         f'<rect x="480" y="200" width="1140" height="{WL - 200}" fill="{WHITE}"/>'
         f'<rect x="480" y="{WL - 6}" width="1140" height="12" fill="{HULL_BG}"/>'           # boot-top
         + ''.join(f'<rect x="480" y="{y}" width="1140" height="3" fill="{RED_D}"/>' for y in (505, 560))
         + f'<rect x="480" y="272" width="1140" height="10" fill="{WHITE_S}"/>'             # sheer strake shade
         '</g>')
    # bow: hawse pipe, anchor, chain; capstan and a jackstaff on the forecastle; two portholes
    o += (f'<circle cx="606" cy="300" r="9" fill="{HULL_BG}"/>'
          f'<line x1="606" y1="300" x2="636" y2="318" stroke="{HULL_BG}" stroke-width="4" stroke-dasharray="7 4"/>'
          f'<g fill="none" stroke="{HULL_BG}" stroke-linecap="round" stroke-linejoin="round">'
          f'<circle cx="636" cy="322" r="6" stroke-width="4"/>'
          f'<line x1="636" y1="328" x2="636" y2="382" stroke-width="7"/>'
          f'<line x1="618" y1="338" x2="654" y2="338" stroke-width="6"/>'
          f'<path d="M608,364 L622,382 L650,382 L664,364" stroke-width="7"/></g>'
          f'<path d="M601,356 L612,366 L604,372 Z M671,356 L660,366 L668,372 Z" fill="{HULL_BG}"/>'
          f'<rect x="650" y="262" width="22" height="18" fill="{STEEL}"/><rect x="646" y="258" width="30" height="5" fill="{STEEL_D}"/>'
          f'<rect x="591" y="160" width="4" height="114" fill="{STEEL}"/>'
          + ''.join(f'<circle cx="{x}" cy="408" r="6" fill="{HULL_BG}"/>' for x in (604, 642)))
    # the cutaway: interior back walls, deck plates, bulkheads (straight lines only)
    cut = _pts([(692, 296), (1600, 296), (1600, 628), (812, 628), (740, 620), (692, 600)])
    o += (f'<clipPath id="cutc"><polygon points="{cut}"/></clipPath>'
          f'<polygon points="{cut}" fill="{HULL_BG}"/>'
          f'<g clip-path="url(#cutc)">'
          f'<rect x="692" y="306" width="908" height="72" fill="{ROOM_HI}"/>'
          f'<rect x="692" y="386" width="908" height="68" fill="{ROOM_LO}"/>')
    # upper decks: a few bulkheads, lockers, ladders
    for x in (820, 980, 1190, 1400):
        o += f'<rect x="{x}" y="306" width="6" height="72" fill="{STEEL_D}"/>'
    for x in (760, 930, 1250, 1460):
        o += f'<rect x="{x}" y="386" width="6" height="68" fill="{STEEL_D}"/>'
    for x, y, w, h in ((840, 344, 56, 34), (1012, 352, 40, 26), (1220, 340, 70, 38), (1430, 350, 46, 28),
                       (790, 420, 60, 34), (960, 428, 84, 26), (1290, 418, 64, 36)):
        o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#5c564b"/><rect x="{x}" y="{y}" width="{w}" height="4" fill="#6b6457"/>'
    for lx, ly in ((900, 306), (1140, 386)):
        o += (f'<rect x="{lx}" y="{ly}" width="4" height="70" fill="{STEEL_D}"/><rect x="{lx + 22}" y="{ly}" width="4" height="70" fill="{STEEL_D}"/>'
              + ''.join(f'<rect x="{lx}" y="{ly + 10 + k * 14}" width="26" height="3" fill="{STEEL_D}"/>' for k in range(5)))
    # the two rooms below the waterline
    heap, embers = coal_heap()
    o += f'<polygon points="{_pts(BUNK)}" fill="#1f1c18"/>' + heap + magazine()
    o += '<rect x="1480" y="462" width="120" height="160" fill="#2f2b25"/>'                # the next room aft, dim
    # the hoist trunk: magazine up to the turret
    o += (f'<rect x="1096" y="306" width="22" height="156" fill="#2f2b25"/><rect x="1094" y="306" width="3" height="156" fill="{STEEL_D}"/>'
          f'<rect x="1117" y="306" width="3" height="156" fill="{STEEL_D}"/>')
    # deck plates and the big bulkheads (cut edges, light)
    for y, h in ((378, 8), (454, 8), (622, 8)):
        o += f'<rect x="680" y="{y}" width="930" height="{h}" fill="{STEEL}"/>'
    o += (f'<rect x="{WALL[0]}" y="462" width="{WALL[1] - WALL[0]}" height="160" fill="{STEEL}"/>'
          f'<rect x="1480" y="462" width="8" height="160" fill="{STEEL}"/>'
          '</g>')
    # the cut edge of the hull plating around the opening
    o += (f'<polyline points="{_pts([(692, 296), (692, 600), (740, 620), (812, 628), (1600, 628)])}" fill="none" stroke="{STEEL}" stroke-width="10" stroke-linejoin="round"/>'
          f'<rect x="680" y="290" width="930" height="12" fill="{STEEL}"/>')
    # on deck: a funnel going off the edge, the superstructure, bridge, mast, then the gun and the turret
    o += (f'<rect x="1524" y="146" width="80" height="150" fill="{STEEL_D}"/><rect x="1524" y="146" width="80" height="12" fill="{HULL_BG}"/>'
          f'<rect x="1236" y="222" width="370" height="70" fill="{WHITE}"/><rect x="1236" y="222" width="370" height="8" fill="{WHITE_S}"/>'
          + ''.join(f'<circle cx="{x}" cy="258" r="6" fill="{HULL_BG}"/>' for x in range(1266, 1600, 40))
          + f'<rect x="1300" y="178" width="186" height="44" fill="{WHITE}"/><rect x="1292" y="172" width="202" height="8" fill="{STEEL}"/>'
          + ''.join(f'<rect x="{x}" y="190" width="22" height="16" fill="{HULL_BG}"/>' for x in range(1314, 1480, 34))
          + f'<rect x="1395" y="62" width="10" height="112" fill="{STEEL}"/>'
          f'<rect x="1366" y="104" width="68" height="16" fill="{STEEL_D}"/><rect x="1372" y="96" width="56" height="8" fill="{STEEL}"/>'
          f'<rect x="1352" y="80" width="96" height="5" fill="{STEEL_D}"/>'
          f'<polygon points="1010,236 840,240 840,252 1010,258" fill="{STEEL_D}"/>'
          f'<rect x="832" y="236" width="16" height="20" fill="{STEEL}"/>'
          f'<path d="M1000,292 L1000,226 L1018,206 L1150,206 L1168,226 L1168,292 Z" fill="{WHITE}"/>'
          f'<path d="M1132,206 L1150,206 L1168,226 L1168,292 L1132,292 Z" fill="{WHITE_S}"/>'
          f'<rect x="1000" y="268" width="168" height="6" fill="{WHITE_S}"/>'
          f'<rect x="1040" y="196" width="34" height="10" fill="{STEEL}"/>')
    # a thin dark ink line round the hull keeps it crisp at small size
    o += f'<path d="{hull}" fill="none" stroke="{HULL_BG}" stroke-width="3" stroke-linejoin="round"/>'
    return o, embers


def build():
    W0 = Words2(STEM)
    a = W0.at('So what did blow up') - 0.35
    Wd = Words2(STEM, t0=a)
    b = a + Wd.end('war anyway') + 0.5
    T_SO, T_NAVY, T_MINE = Wd.at('So what'), Wd.at('the Navy said'), Wd.at('a mine')
    T_76, T_STUD, T_ACC, T_COAL, T_NEXT = Wd.at('In 1976'), Wd.at('studied the evidence'), Wd.at('accident'), Wd.at('a coal fire'), Wd.at('next to the')
    T_98, T_EITH, T_NOB, T_WAR = Wd.at('A 1998 study'), Wd.at('either'), Wd.at('Nobody knew'), Wd.at('They went to war')
    slot = b - a

    CY = 924
    CX = [960 - 450, 960, 960 + 450]
    STAMPS = [('1898', 'MINE', T_MINE + 0.25), ('1976', 'ACCIDENT', T_ACC + 0.1), ('1998', 'EITHER', T_EITH + 0.15)]
    ST_SIZE, ST_ROT = 64, [-4.5, 2.5, -2.0]

    R = Reads()
    R.add('USS MAINE, THE BOW', T_SO + 0.6, size=36)
    R.add('WATERLINE', T_SO + 0.9, size=28)
    for top, wd, ts in STAMPS:
        R.add(f'{top} {wd}', ts + 0.25, key=True, size=60)
    R.add('COAL BUNKER', T_STUD + 0.35, size=32)
    R.add('MAGAZINE (GUNPOWDER)', T_STUD + 0.75, size=32)
    dur = max(slot, R.min_end() + 0.4)

    S = stage3('ex_maine', dur, grain=0.3)
    cp = f'M{TB[0] + 34},{TB[1]} h{TB[2] - 68} l34,34 v{TB[3] - 68} l-34,34 h{-(TB[2] - 68)} l-34,-34 v{-(TB[3] - 68)} z'
    ship_svg, embers = ship()
    # rubber-stamp ink, one filter per stamp (own seeds): worn, broken edges; patchy coverage; a few dry speckles
    ink = ''
    for i in range(3):
        s = 5 + 17 * i
        ink += (f'<filter id="ink{i}" x="-12%" y="-25%" width="124%" height="150%" color-interpolation-filters="sRGB">'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="2" seed="{s}" result="n1"/>'
                f'<feDisplacementMap in="SourceGraphic" in2="n1" scale="6" xChannelSelector="R" yChannelSelector="G" result="d"/>'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.022" numOctaves="3" seed="{s + 3}" result="n2"/>'
                f'<feColorMatrix in="n2" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  2.2 0 0 0 -0.35" result="m2"/>'
                f'<feComponentTransfer in="m2" result="m2c"><feFuncA type="linear" slope="0.62" intercept="0.38"/></feComponentTransfer>'
                f'<feTurbulence type="fractalNoise" baseFrequency="0.38" numOctaves="1" seed="{s + 7}" result="n3"/>'
                f'<feColorMatrix in="n3" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -14 0 0 0 10.0" result="m3"/>'
                f'<feComposite in="m2c" in2="m3" operator="arithmetic" k1="1" result="m"/>'
                f'<feComposite in="d" in2="m" operator="in"/></filter>')
    S.defs.append(f'<clipPath id="tab"><path d="{cp}"/></clipPath>'
                  f'<g id="ship">{ship_svg}</g>' + ink +
                  f'<radialGradient id="fireglow" cx="50%" cy="70%" r="65%"><stop offset="0" stop-color="#ffd27a" stop-opacity="0.95"/>'
                  f'<stop offset="0.55" stop-color="{ORANGE}" stop-opacity="0.7"/><stop offset="1" stop-color="{CORAL_D}" stop-opacity="0.3"/></radialGradient>'
                  f'<linearGradient id="heat" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{ORANGE}" stop-opacity="0.75"/>'
                  f'<stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></linearGradient>')
    # the tablet: dark slate, a teal outline like Ep 1's map tablets; under-water tint; the drawing on top
    sea = (f'<rect x="{TB[0]}" y="{WL}" width="{TB[2]}" height="{TB[1] + TB[3] - WL}" fill="#16302c"/>'
           + ''.join(f'<rect x="{TB[0]}" y="{WL + 40 + i * 46}" width="{TB[2]}" height="2" fill="{TEAL}" opacity="0.06"/>' for i in range(8)))
    tablet = (f'<path d="{cp}" fill="#000" opacity="0.5" filter="url(#sh22)" transform="translate(12,20)"/>'
              f'<path d="{cp}" fill="#1d1b17"/><g clip-path="url(#tab)">{sea}</g>')
    layers(S, desk2(), '')
    # one calm push toward the two rooms on "In 1976", a slow ease back out for "either", a last breath in
    cam = Cam([(0, 960, 540, 1.0), (T_76 - 0.2, 960, 545, 1.02), (T_76 + 1.6, 1000, 520, 1.06), (T_98 - 0.3, 1008, 520, 1.07),
               (T_98 + 1.2, 960, 545, 1.0), (dur, 960, 548, 1.03)])

    def mine_svg():
        o = f'<line x1="0" y1="40" x2="0" y2="{TB[1] + TB[3] - MINE[1]:.1f}" stroke="#8f877a" stroke-width="4" stroke-dasharray="9 6"/>'
        for i in range(8):
            ang = i * math.pi / 4 + math.pi / 8
            o += (f'<line x1="0" y1="0" x2="{56 * math.cos(ang):.1f}" y2="{56 * math.sin(ang):.1f}" stroke="{BONE_D}" stroke-width="8" stroke-linecap="round"/>')
        o += (f'<circle r="42" fill="#4a463e" stroke="{BONE_D}" stroke-width="4"/><path d="M-42,0 A42,42 0 0,0 42,0 z" fill="#3a362f"/>'
              f'<circle cx="-13" cy="-14" r="10" fill="#7d766a"/><rect x="-44" y="-3" width="88" height="6" fill="{BONE_D}" opacity="0.6"/>')
        return o

    def stamp(i, t):
        """rubber-stamp ink straight on the desk: a quick press (comes down a touch large, bites, settles), the fresh
        ink a little brighter, drying back"""
        top, wd, ts = STAMPS[i]
        if t < ts:
            return ''
        u = (t - ts) / 0.14
        if u < 1:
            e = 1 - (1 - u) ** 3
            sc, al = 1.10 - 0.13 * e, clamp(u * 2.2)
        else:
            v = (t - ts - 0.14) / 0.22
            sc, al = 0.97 + 0.03 * _vk.ease_out(clamp(v), 2), 1.0
        wet = 1 + 0.12 * math.exp(-(t - ts) * 3.5)
        st, sw, sh = stamp_svg(top, wd, CORAL, ST_SIZE, rot=0)
        st = st.replace(' filter="url(#tear)"', '').replace('opacity="0.92"', f'opacity="{min(1.0, 0.9 * wet):.3f}"')
        return (f'<g transform="translate({CX[i]},{CY}) rotate({ST_ROT[i]}) scale({sc:.4f})" opacity="{al:.3f}">'
                f'<g filter="url(#ink{i})">{st}</g></g>')

    def frame(t):
        tq = step12(t)
        o = tablet
        dim = 1 - 0.62 * smooth(t, T_WAR, 1.0)                 # "They went to war anyway": the drawing dims
        ins = ''
        # the mine: rises from below on "a mine"; at full until "In 1976", then waits faded; "either": half
        mk = smooth(t, T_MINE - 0.15, 0.6)
        m_op = mk * (1 - 0.65 * smooth(t, T_76, 0.6))
        m_op = max(m_op, 0.5 * smooth(t, T_EITH - 0.2, 0.6)) if t > T_EITH - 0.2 else m_op
        if mk > 0:
            ins += f'<g transform="translate({MINE[0]:.1f},{MINE[1] + 60 * (1 - mk):.1f})" opacity="{m_op:.3f}">{mine_svg()}</g>'
        ins += '<use href="#ship"/>'
        # the coal fire: embers flicker in the heap, then the glow, then heat through the wall into the magazine
        gk = smooth(t, T_ACC - 0.6, 1.4)
        g_half = 1 - 0.5 * smooth(t, T_EITH - 0.2, 0.6)
        if gk > 0:
            fl = 0.85 + 0.15 * math.sin(tq * 9.0) * math.sin(tq * 3.7 + 1)
            ins += f'<polygon points="{_pts(BUNK)}" fill="url(#fireglow)" opacity="{gk * fl * g_half * 0.8:.3f}" style="mix-blend-mode:screen"/>'
            er = random.Random(int(tq * 12))
            for (x, y) in embers:
                if er.random() < 0.55:
                    r = er.uniform(4, 7)
                    ins += (f'<polygon points="{x:.1f},{y - r:.1f} {x + r:.1f},{y:.1f} {x:.1f},{y + r:.1f} {x - r:.1f},{y:.1f}" '
                            f'fill="#ffd27a" opacity="{gk * g_half * er.uniform(0.45, 0.95):.3f}"/>')
            hk = smooth(t, T_NEXT, 1.6)
            if hk > 0:
                (mx0, my0), (mx1, my1) = MAG
                ins += f'<rect x="{WALL[0]}" y="{my0}" width="{WALL[1] - WALL[0]}" height="{my1 - my0}" fill="{ORANGE}" opacity="{0.9 * hk * g_half:.3f}"/>'
                ins += f'<rect x="{WALL[1]}" y="{my0}" width="{(mx1 - WALL[1]) * hk:.1f}" height="{my1 - my0}" fill="url(#heat)" opacity="{0.8 * fl * g_half:.3f}" style="mix-blend-mode:screen"/>'
        # the waterline
        ins += f'<rect x="{TB[0]}" y="{WL - 2}" width="{TB[2]}" height="4" fill="{TEAL}" opacity="0.85"/>'
        if dim < 1:                                             # dim with a slate wash (opacity would show the sea through the hull)
            ins += f'<rect x="{TB[0]}" y="{TB[1]}" width="{TB[2]}" height="{TB[3]}" fill="#1d1b17" opacity="{1 - dim:.3f}"/>'
        o += f'<g clip-path="url(#tab)">{ins}</g>'
        o += f'<path d="{cp}" fill="none" stroke="{TEAL}" stroke-width="5" opacity="{0.4 + 0.6 * dim:.3f}"/>'
        # labels on the drawing
        lab = ''
        lab += strip(TB[0] + 40, TB[1] + 66, 'USS MAINE, THE BOW', 36, prog=(tq - T_SO - 0.25) / 0.35, rot=-1.2)
        lab += txt(TB[0] + 30, WL - 14, 'WATERLINE', 28, 'Plex', TEAL, op=smooth(t, T_SO + 0.5, 0.4))
        bx = (BUNK[0][0] + BUNK[1][0]) / 2
        lab += strip(bx, BUNK[0][1] + 48, 'COAL BUNKER', 32, prog=(tq - T_STUD) / 0.35, rot=-1, anchor='middle')
        lab += strip((MAG[0][0] + MAG[1][0]) / 2 + 10, MAG[0][1] - 20, 'MAGAZINE (GUNPOWDER)', 32, prog=(tq - T_STUD - 0.4) / 0.35, rot=1, anchor='middle')
        o += f'<g opacity="{0.35 + 0.65 * dim:.3f}">{lab}</g>'
        # the stamps, inked on the desk (they stay up together)
        for i in range(3):
            o += stamp(i, t)
        return {'t': {'BG': cam.layer(t, 0.5), 'FG': cam.layer(t, 1.0)}, 'h': {'ov': o}}

    S.sound('stamp', T_MINE + 0.25, 0.5)
    S.sound('stamp', T_ACC + 0.1, 0.5)
    S.sound('stamp', T_EITH + 0.15, 0.5)
    print(f'ex_maine: clip {dur:.2f} s, narration slot {slot:.2f} s, overrun {dur - slot:+.2f} s; zoom max {cam.zmax(0, dur):.3f}')
    R.check(dur)
    return S, frame, a, b, dur, slot, dict(T_MINE=T_MINE, T_ACC=T_ACC, T_COAL=T_COAL, T_EITH=T_EITH, T_WAR=T_WAR)


if __name__ == '__main__':
    S, frame, a, b, dur, slot, T = build()
    ts = [T['T_MINE'] + 1.5, T['T_COAL'] + 1.8, T['T_EITH'] + 1.0, dur - 0.15]
    if '--stills' in sys.argv:
        print(still_only(S, frame, ts + [T['T_ACC'] + 0.17]))   # plus one mid-press of a stamp
    else:
        finish(S, frame, STEM, a, b, ts)
