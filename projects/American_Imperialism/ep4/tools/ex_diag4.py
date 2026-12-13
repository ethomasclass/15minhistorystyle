"""Owner A diagrams for Ep 4 (EXPLAINERS_EP4.md): flat vector diagrams on the act's grid paper (Ep 3 pv2_grid look,
cached into ep4/build/grid/). Every time from Words4 (real narration or the script estimate), never typed.

  #37 ex_deaths_5600       ch 5   5,600 markers fill row by row, four in five turn coral (black grid: the quiet beat)
  #38 ex_locks             free   the canal cross-section: three Gatún steps up to the lake, the Cut, Pedro Miguel and
                                  Miraflores down to the Pacific; a ship rides it (no narration; silent; Ellis to place)
  #46 ex_customs_house     ch 6   the Judge "Hands Off!" print, then the customs house: crates in, taxes out, the U.S.
                                  receiver on the till, MOST OF THE GOVERNMENT'S MONEY
  #63 ex_veracruz_counters ch 8   17 and 150+, HUERTA FORCED OUT, JULY 1914 (numbers only)
  #67 ex_three_columns     ch 8   Roosevelt / Taft / Wilson columns of interventions, Wilson's tallest
  #80 badges_return4       ch 12  Ep 1's four pitch badges become policy; the last one coral

  python -X utf8 ex_diag4.py <piece> --test        stills of the review times
  python -X utf8 ex_diag4.py <piece> ... | all     render -> C:/15minhistory_renders/ep4/renders/2d/diagram/
"""
import math, os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_maps4 import *          # noqa: F401,F403
from ex_maps_a4 import timeline, op_attr
from PIL import Image
import numpy as np

GRID = os.path.join(BUILD, 'grid')
os.makedirs(GRID, exist_ok=True)


def grid_png4(way, W_=1920, H_=1080, cell=48):
    """the act's grid paper (Ep 3 pv2_grid colours), cached in ep4/build/grid"""
    p = os.path.join(GRID, f'grid_{way}_{W_}x{H_}_{cell}.png')
    if not os.path.exists(p):
        import pv2_grid                 # ep3/tools (read only); its own cache folder is not used
        Image.fromarray(pv2_grid.grid_array(way, W_, H_, cell).astype(np.uint8)).save(p)
    return p


def dstage(name, dur, way):
    """a diagram stage: the grid paper (slightly oversized so the slow push never shows an edge) in group P"""
    S = stage4(name, dur, grain=0.3, bg=False)
    S.defs.append(hatch_defs4())
    href = S.img(grid_png4(way, 2112, 1188, 52))
    S.world.append(f'<g id="P"><image href="{href}" x="-96" y="-54" width="2112" height="1188"/><g id="pw"></g></g>')
    S.over.append('<g id="ov"></g>')
    return S


def push(t, dur, z0=1.0, z1=1.035):
    z = lerp(z0, z1, clamp(t / max(dur, 0.1)))
    return f'translate(960 540) scale({z:.4f}) translate(-960 -540)'


INK_ON = {'orange': INK, 'black': CREAM, 'teal': INK}


# ================================================================ #37 ex_deaths_5600 (ch 5)
def b_deaths_5600():
    STEM = 'ch05'
    a, b, slot, Wd = timeline(STEM, 'About fifty-six hundred', 'came from the Caribbean.')
    T_DIED, T_FOUR = Wd.at('workers died'), Wd.at('Four out of every')
    T_BLACK = T_FOUR + 0.2
    R = Reads('ex_deaths_5600')
    R.add('ABOUT 5,600 DIED, 1904-1914', T_DIED + 1.6, key=True)
    R.add("4 IN 5 WEREN'T WHITE · MOST FROM THE CARIBBEAN", T_BLACK, key=True)
    DUR = fit_dur(R, slot, 0.8)
    S = dstage('ex_deaths_5600', DUR, 'black')
    COLS, ROWS, PIT, SZ = 112, 50, 13, 9
    X0, Y0 = 960 - COLS * PIT / 2, 300
    rnd = random.Random(11)
    grey, coral = [], []
    for r_ in range(ROWS):
        for c in range(COLS):
            x, y = X0 + c * PIT, Y0 + r_ * PIT
            sq = f'<rect x="{x:.0f}" y="{y:.0f}" width="{SZ}" height="{SZ}"/>'
            grey.append(sq)
            if rnd.random() < 0.8:
                coral.append(sq)
    S.defs.append(f'<clipPath id="fillclip"><rect id="fillrect" x="{X0 - 4}" y="{Y0 - 4}" width="{COLS * PIT + 8}" height="0"/></clipPath>')
    S.world[-1] = S.world[-1].replace('<g id="pw"></g>', (
        f'<g clip-path="url(#fillclip)"><g fill="{BONE}" opacity="0.85">{"".join(grey)}</g>'
        f'<g id="coral" fill="{CORAL}" opacity="0">{"".join(coral)}</g></g><g id="pw"></g>'))
    T0, T1 = 0.3, max(1.5, T_DIED + 1.4)

    def frame(t):
        tq = step12(t)
        u = clamp((t - T0) / (T1 - T0))
        rows = math.ceil(u * ROWS)
        o = counter(960, 200, 5600 * (rows / ROWS) / 5600 * 1.0 * 5600 / 5600, '', 0) if False else ''
        n = int(round(5600 * rows / ROWS / 100.0) * 100)
        o += T(960, 210, f'{n:,}', 110, 'Abril', CREAM, 'middle', halo='#0d0c09', hw=10, op=fade(t, T0, 0.2))
        if t < T_BLACK:
            o += strip(960, 1000, 'About 5,600 died, 1904-1914', 52, (tq - T_DIED - 1.4) / 0.4, anchor='middle', fill=CREAM)
        if t >= T_BLACK:
            o += strip(960, 1000, "4 in 5 weren't white · most from the Caribbean", 48, 1.0, anchor='middle', fill=CORAL)
        return {'t': {'P': push(t, DUR)}, 'h': {'ov': o},
                'a': {'fillrect': {'height': f'{rows * PIT + 8}'}, 'coral': op_attr(t, T_FOUR + 0.2, 1.0, 0, 0.95)}}

    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[1.0, T_DIED + 2.0, DUR - 0.2],
                labels=['filling', '5,600', 'four in five'])


# ================================================================ #38 ex_locks (free insert, silent)
def b_locks():
    STEM = 'ch05'
    SEA_Y, STEP = 800, 70
    LAKE_Y = SEA_Y - 3 * STEP                 # Gatún Lake, 85 ft
    MIRA_Y = LAKE_Y + STEP                    # Miraflores Lake
    WATER, WATER_D = '#8fb0ab', '#5f7f7a'     # a teal-grey water tint (not the U.S. teal)
    # chambers: (x0, x1, level below/seaward-side, level above/inland-side, going 'up' or 'down')
    CH = [(380, 450, SEA_Y, SEA_Y - STEP, 'up'), (450, 520, SEA_Y - STEP, SEA_Y - 2 * STEP, 'up'), (520, 590, SEA_Y - 2 * STEP, LAKE_Y, 'up'),
          (1230, 1300, LAKE_Y, MIRA_Y, 'down'), (1420, 1490, MIRA_Y, MIRA_Y + STEP * 0.5, 'down'), (1490, 1560, MIRA_Y + STEP * 0.5, SEA_Y, 'down')]
    # the ship's plan: (event, value, seconds)
    plan = [('move', 415, 1.1)]
    for i in range(3):
        plan += [('lift', i, 0.75), ('move', CH[i + 1][0] + 35 if i < 2 else 700, 0.35 if i < 2 else 0.6)]
    plan += [('move', 1265, 2.0), ('lift', 3, 0.75), ('move', 1455, 0.9), ('lift', 4, 0.6), ('move', 1525, 0.35), ('lift', 5, 0.6),
             ('move', 1760, 0.9)]
    t = 0.4
    sched = []
    x = 160
    for ev, v, d in plan:
        sched.append((t, t + d, ev, v, x))
        if ev == 'move':
            x = v
        t += d
    T_END = t
    R = Reads('ex_locks')
    R.add('HOW THE LOCKS LIFT A SHIP', 0.4)
    R.add('ATLANTIC', 0.3)
    R.add('GATÚN LOCKS', 1.4)
    R.add('GATÚN LAKE · 85 FT ABOVE THE SEA', sched[6][0])
    R.add('CULEBRA CUT', sched[6][0] + 0.8)
    R.add('PEDRO MIGUEL', sched[7][0])
    R.add('MIRAFLORES', sched[9][0])
    R.add('PACIFIC', sched[-1][0])
    DUR = round(max(T_END + 1.2, max(it[1] + read_time(it[0]) for it in R.items) + 0.1), 2)
    S = dstage('ex_locks', DUR, 'orange')

    def ship_state(t):
        """x, chamber levels lifted (fraction per chamber)"""
        x = 160
        lift = [0.0] * len(CH)
        for t0, t1, ev, v, x_before in sched:
            if t < t0:
                break
            u = ease_io(clamp((t - t0) / (t1 - t0)))
            if ev == 'move':
                x = lerp(x_before, v, u)
            else:
                lift[v] = u
                x = x_before
        return x, lift

    def level_at(x, lift):
        if x < CH[0][0]:
            return SEA_Y
        for i, (x0, x1, lb, lu, way) in enumerate(CH):
            if x0 <= x < x1:
                return lerp(lb, lu, lift[i]) if way == 'up' else lerp(lb, lu, lift[i])
        if CH[2][1] <= x < CH[3][0]:
            return LAKE_Y
        if CH[3][1] <= x < CH[4][0]:
            return MIRA_Y
        return SEA_Y

    # the ground: a side profile (bone), hills over the Cut
    ground = (f'<path d="M100,{SEA_Y + 40} L360,{SEA_Y + 40} L380,{SEA_Y - 0} L380,{SEA_Y + 40} '
              f'L380,{SEA_Y + 40} L600,{SEA_Y + 40} L600,{LAKE_Y + 30} L1230,{LAKE_Y + 30} L1230,{SEA_Y + 40} L1820,{SEA_Y + 40} L1820,{SEA_Y + 140} L100,{SEA_Y + 140} z" fill="{LAND}"/>')
    hills = (f'<path d="M900,{LAKE_Y + 30} C960,{LAKE_Y - 240} 1060,{LAKE_Y - 300} 1110,{LAKE_Y - 120} L1110,{LAKE_Y + 30} z" fill="{LAND_D}"/>'
             f'<path d="M940,{LAKE_Y - 10} L1090,{LAKE_Y - 10} L1090,{LAKE_Y + 30} L940,{LAKE_Y + 30} z" fill="{LAND}"/>')

    def frame(t):
        tq = step12(t)
        x, lift = ship_state(t)
        o = ''
        # water bodies
        o += f'<rect x="100" y="{SEA_Y}" width="{CH[0][0] - 100}" height="40" fill="{WATER}"/>'
        o += f'<rect x="{CH[3][1]}" y="{MIRA_Y}" width="{CH[4][0] - CH[3][1]}" height="{SEA_Y + 40 - MIRA_Y}" fill="{WATER}"/>'
        o += f'<rect x="{CH[5][1]}" y="{SEA_Y}" width="{1820 - CH[5][1]}" height="40" fill="{WATER}"/>'
        o += ground
        o += f'<rect x="{CH[2][1]}" y="{LAKE_Y}" width="{CH[3][0] - CH[2][1]}" height="30" fill="{WATER}"/>'
        o += hills
        for i, (x0, x1, lb, lu, way) in enumerate(CH):
            lv = lerp(lb, lu, lift[i])
            o += f'<rect x="{x0}" y="{min(lb, lu) - 6}" width="{x1 - x0}" height="{SEA_Y + 40 - min(lb, lu) + 6}" fill="#cfc6b4" stroke="{INK}" stroke-width="3"/>'
            o += f'<rect x="{x0 + 3}" y="{lv:.1f}" width="{x1 - x0 - 6}" height="{SEA_Y + 37 - lv:.1f}" fill="{WATER}"/>'
            for gx in (x0, x1):
                o += f'<rect x="{gx - 4}" y="{min(lb, lu) - 26}" width="8" height="{SEA_Y + 40 - min(lb, lu) + 26}" fill="{INK}"/>'
        # sea-level and lake-level marks
        o += f'<path d="M110,{SEA_Y} H360" stroke="{WATER_D}" stroke-width="3"/>'
        o += T(1800, LAKE_Y - 14, '85 FT', 34, 'Plex', INK, 'end') if t >= sched[6][0] else ''
        o += f'<path d="M1700,{LAKE_Y} V{SEA_Y}" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6" opacity="{fade(t, sched[6][0], 0.3):.2f}"/>'
        # the ship
        y = level_at(x, lift)
        o += f'<g transform="translate({x:.1f},{y - 2:.1f})">{steamer(1.15, CREAM)}</g>'
        # labels
        ink = INK
        o += strip(150, 170, 'How the locks lift a ship', 56, (tq - 0.3) / 0.3)
        o += T(230, SEA_Y + 100, 'ATLANTIC', 30, 'Plex', ink, 'middle', ls=4, op=fade(t, 0.3, 0.3))
        o += tape(380, CH[0][3] - 150, 'Gatún Locks', 38, (tq - 1.3) / 0.3, fill=CREAM)
        o += tape(610, LAKE_Y - 230, 'Gatún Lake · 85 ft above the sea', 38, (tq - sched[6][0]) / 0.3, fill=CREAM)
        o += T(1005, LAKE_Y - 330, 'CULEBRA CUT', 30, 'Plex', ink, 'middle', ls=4, op=fade(t, sched[6][0] + 0.8, 0.3))
        o += tape(1150, LAKE_Y - 170, 'Pedro Miguel', 36, (tq - sched[7][0]) / 0.3, fill=CREAM)
        o += tape(1420, MIRA_Y - 190, 'Miraflores', 36, (tq - sched[9][0]) / 0.3, fill=CREAM)
        o += T(1700, SEA_Y + 100, 'PACIFIC', 30, 'Plex', ink, 'middle', ls=4, op=fade(t, sched[-1][0], 0.3))
        return {'t': {'P': push(t, DUR)}, 'h': {'ov': o}, 'a': {}}

    return dict(S=S, frame=frame, stem=STEM, a=0.0, b=0.0, slot=DUR, R=R, silent=True,
                stills=[1.6, sched[6][0] + 0.8, sched[9][0] + 0.5, DUR - 0.2], labels=['Gatún steps', 'the lake, 85 ft', 'down again', 'Pacific'])


# ================================================================ #46 ex_customs_house (ch 6)
def b_customs_house():
    STEM = 'ch06'
    a, b, slot, Wd = timeline(STEM, "Roosevelt didn't.", "government's money.")
    T_INST, T_OFF, T_CH, T_TAX = (Wd.at('Instead,'), Wd.at('an American official'), Wd.at('its customs houses,'), Wd.at('taxed goods'))
    T_MOST = Wd.at('Those taxes were') + 0.3
    R = Reads('ex_customs_house')
    R.add('CUSTOMS HOUSE · DOMINICAN REPUBLIC', T_INST + 0.6)
    R.add('U.S. RECEIVER, APRIL 1905', T_OFF + 0.5, key=True)
    R.add('CUSTOMS HOUSES the port offices that taxed goods coming in', T_CH + 0.5, key=True)
    R.add('MOST OF THE GOVERNMENT\'S MONEY', T_MOST + 0.5)
    DUR = fit_dur(R, slot)
    S = dstage('ex_customs_house', DUR, 'orange')
    judge = S.img(ARC4('ch05_judge_hands_off_dalrymple_1905.jpg'))
    HX, HY = 1000, 620                         # the customs house

    def house():
        return (f'<rect x="-190" y="-150" width="380" height="250" fill="{CREAM}" stroke="{INK}" stroke-width="5"/>'
                f'<path d="M-220,-150 L0,-260 L220,-150 z" fill="{CORAL}" stroke="{INK}" stroke-width="5"/>'
                + ''.join(f'<rect x="{-150 + i * 80}" y="-110" width="40" height="80" fill="{INK}" opacity="0.8"/>' for i in range(4))
                + f'<rect x="-40" y="10" width="80" height="90" fill="{INK}"/>'
                + f'<rect x="-170" y="-205" width="340" height="44" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
                + T(0, -173, 'CUSTOMS HOUSE', 30, 'Inter8', INK, 'middle', ls=3))

    def till(k=1.0):
        return (f'<g transform="scale({k})"><rect x="-80" y="-50" width="160" height="100" rx="8" fill="#d9c08a" stroke="{INK}" stroke-width="5"/>'
                f'<rect x="-60" y="-30" width="120" height="30" fill="{INK}" opacity="0.7"/>' + T(0, 38, 'TAXES', 26, 'Inter8', INK, 'middle', ls=3) + '</g>')

    def frame(t):
        tq = step12(t)
        o = ''
        # the Judge cartoon: big, then it slides up-left and shrinks
        u = ease_io(clamp((t - T_INST) / 0.7))
        jx, jy, js = lerp(960, 300, u), lerp(560, 330, u), lerp(1.0, 0.42, u)
        body = photo_card(judge, 560, 658, None, None, CORAL, 0)
        o += g(jx, jy, js * pop(t, 0.0), body, lerp(-1.5, -4, u))
        o += T(jx - 300 * js, jy + 380 * js, '"HANDS OFF!" JUDGE, MARCH 18, 1905 · HARVARD LIBRARY', 22, 'Plex', INK, 'start', op=1 - u) if u < 1 else ''
        if t >= T_INST:
            k = pop(t, T_INST + 0.2)
            o += g(HX, HY, k, house())
            if t < T_MOST + 0.4:                     # Dec 12: leaves before the money strip comes in under it
                o += tape(HX - 200, HY + 180, 'Dominican Republic', 36, (tq - T_INST - 0.4) / 0.3, fill=CREAM)
            # a ship at the dock and crates going in
            o += g(HX - 560, HY + 70, k, steamer(2.2, CREAM))
            for i in range(4):
                ph = ((t - T_INST) * 0.5 + i / 4) % 1
                cx = lerp(HX - 470, HX - 60, ph)
                o += f'<rect x="{cx:.1f}" y="{HY + 50}" width="40" height="34" fill="#b5895a" stroke="{INK}" stroke-width="3" opacity="{k:.2f}"/>'
            # coins out of the house into the till
            TX, TY = HX + 420, HY + 40
            o += g(TX, TY, pop(t, T_INST + 0.4), till(1.2))
            if t >= T_TAX:
                for i in range(5):
                    ph = ((t - T_TAX) * 0.7 + i / 5) % 1
                    x = lerp(HX + 190, TX, ph)
                    y = HY - 20 - 120 * math.sin(math.pi * ph)
                    o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="15" fill="#d9c08a" stroke="#8a6a44" stroke-width="3"/>'
            if t >= T_OFF:
                body, w, h = card_label(['U.S. RECEIVER', 'APRIL 1905'], 34, edge=TEAL)
                o += g(TX, TY - 150, pop(t, T_OFF), body + f'<g transform="translate({w / 2 - 20},{-h / 2 - 24})">{flag("us", 60, 40)}</g>', 2)
        if T_CH <= t < T_MOST + 0.5:
            o += term_strip(140, 930, 'Customs houses', 'the port offices that taxed goods coming in', clamp((t - T_CH - 0.1) / 0.6), 44)
        if t >= T_MOST + 0.5:
            # a bar: the government's money, most of it from customs
            v = ease_out(clamp((t - T_MOST - 0.5) / 0.8), 3)
            o += f'<rect x="140" y="900" width="1640" height="70" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
            o += f'<rect x="140" y="900" width="{1640 * 0.8 * v:.1f}" height="70" fill="{CORAL}" stroke="{INK}" stroke-width="4"/>'
            o += T(160, 948, 'CUSTOMS', 34, 'Inter8', INK, 'start', ls=3, op=v)
            o += strip(140, 860, "Most of the government's money", 50, (tq - T_MOST - 0.5) / 0.3)
        return {'t': {'P': push(t, DUR)}, 'h': {'ov': o}, 'a': {}}

    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_OFF + 0.8, T_CH + 1.4, DUR - 0.2],
                labels=['Judge cartoon', 'U.S. receiver', 'customs houses', 'most of the money'])


# ================================================================ #63 ex_veracruz_counters (ch 8)
def b_veracruz_counters():
    STEM = 'ch08'
    a, b, slot, Wd = timeline(STEM, 'Seventeen Americans', 'forced out.')
    T_US, T_MX, T_SUM = Wd.at('Seventeen Americans'), Wd.at('More than a hundred'), Wd.at('that summer')
    R = Reads('ex_veracruz_counters')
    R.add('VERACRUZ, APRIL 1914', 0.3)
    R.add('17 AMERICANS KILLED', T_US + 0.9, key=True)
    R.add('150+ MEXICANS KILLED', T_MX + 0.9, key=True)
    R.add('HUERTA FORCED OUT, JULY 1914', T_SUM + 0.5)
    DUR = fit_dur(R, slot)
    S = dstage('ex_veracruz_counters', DUR, 'black')

    def frame(t):
        tq = step12(t)
        o = strip(150, 170, 'Veracruz, April 1914', 52, (tq - 0.2) / 0.3, fill=CREAM)
        o += counter(560, 560, 17, 'Americans killed', clamp((t - T_US) / 0.8), 200, TEAL)
        o += counter(1360, 560, 150, 'Mexicans killed', clamp((t - T_MX) / 0.8), 200, CORAL, suffix='+' if t >= T_MX + 0.8 else '')
        o += strip(960, 930, 'Huerta forced out, July 1914', 58, (tq - T_SUM) / 0.3, anchor='middle')
        return {'t': {'P': push(t, DUR)}, 'h': {'ov': o}, 'a': {}}

    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[T_US + 1.0, T_MX + 1.2, DUR - 0.2],
                labels=['17', '150+', 'Huerta out'])


# ================================================================ #67 ex_three_columns (ch 8)
def b_three_columns():
    STEM = 'ch08'
    a, b, slot, Wd = timeline(STEM, 'Roosevelt and Taft had', 'lasted longer.')
    T_TOO, T_WIL, T_BIG, T_LONG = Wd.at('done it too,'), Wd.at("but Wilson's"), Wd.at('were bigger,'), Wd.at('lasted longer.')
    COLS = [('roosevelt', 'ROOSEVELT', [('PANAMA', 1903), ('DOMINICAN CUSTOMS', 1905)], 0.25),
            ('taft', 'TAFT', [('NICARAGUA', 1912)], 0.25),
            ('wilson', 'WILSON', [('VERACRUZ', 1914), ('HAITI', 1915), ('DOMINICAN REP.', 1916), ('PERSHING, MEXICO', 1916),
                                  ('CUBA', 1917), ('NICARAGUA', '(KEPT)')], 0.0)]
    R = Reads('ex_three_columns')
    R.add('ROOSEVELT TAFT WILSON', 0.3)
    R.add('BIGGER', T_BIG + 0.1)
    R.add('LONGER', T_LONG + 0.1)
    DUR = fit_dur(R, slot, 0.6)
    S = dstage('ex_three_columns', DUR, 'black')
    XS = [330, 790, 1260]

    def frame(t):
        tq = step12(t)
        o = ''
        for ci, (key, nm, items, _) in enumerate(COLS):
            x = XS[ci]
            o += bubble(S, key, '', x, 200, 80, t - 0.15 * ci - 0.1)
            o += tape(x, 340, nm, 34, (tq - 0.15 * ci - 0.3) / 0.3, fill=CREAM, anchor='middle')
            t0 = (0.4 + 0.3 * ci) if ci < 2 else T_WIL
            big = 1.1 if ci == 2 else 1.0
            for k, (lab, yr) in enumerate(items):
                tk = t0 + 0.18 * k
                if t < tk:
                    continue
                y = 960 - k * 84 * big
                wv = 440 * big
                body = (f'<rect x="{-wv / 2:.0f}" y="-36" width="{wv:.0f}" height="{72 * big:.0f}" rx="6" fill="{CORAL if ci == 2 else CORAL_L}" stroke="#0d0c09" stroke-width="3"/>'
                        + T(0, 10 * big, f'{lab} {yr}', 26 * big, 'Inter8', INK, 'middle', ls=1))
                o += g(x, y, pop(t, tk), body)
        o += strip(1540, 560, 'Bigger', 64, (tq - T_BIG + 0.2) / 0.3, fill=CORAL)
        o += strip(1540, 680, 'Longer', 64, (tq - T_LONG + 0.2) / 0.3, fill=CORAL)
        return {'t': {'P': push(t, DUR)}, 'h': {'ov': o}, 'a': {}}

    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[1.0, T_BIG + 0.5, DUR - 0.2],
                labels=['TR, Taft', 'Wilson bigger', 'longer'])


# ================================================================ #80 badges_return4 (ch 12)
def b_badges_return4():
    STEM = 'ch12'
    a, b, slot, Wd = timeline(STEM, 'Each of them gave', "didn't get a vote.")
    import vec_test as VT
    # order = the Admiral's bases, prosperity = markets, democracy = the mission, "didn't get a vote" = "can't govern themselves"
    T_MK, T_NB, T_MI, T_BE = Wd.at('prosperity,'), Wd.at('order,'), Wd.at('democracy.'), Wd.at('the people being')
    T_LAST = T_BE
    NAMES = [('MARKETS', 'DOLLARS'), ('NAVAL BASES', 'THE CANAL'), ('A MISSION', 'MORALS'), ('"THEY CAN\'T GOVERN THEMSELVES"', 'THE REASON GIVEN')]
    TS = [T_MK, T_NB, T_MI, T_BE]
    R = Reads('ex_badges_return4')
    R.add('FOUR ARGUMENTS FOR AN EMPIRE', 0.4)
    for i, (n1, n2) in enumerate(NAMES):
        R.add(n1, TS[i] + 0.3)
    DUR = fit_dur(R, slot)
    S = dstage('badges_return4', DUR, 'teal')
    XS = [780, 420, 1140, 1500]          # lit in the words' order (order, prosperity, democracy, the vote) left to right

    def frame(t):
        tq = step12(t)
        o = strip(150, 170, 'Four arguments for an empire', 52, (tq - 0.3) / 0.3)
        for i in range(4):
            fill, shade, icon, _ = VT.ICONS[i]
            lit = clamp((t - TS[i]) / 0.3)
            dim = 0.35 if (t >= T_LAST and i < 3) else 1.0
            if lit < 1:                             # Dec 12: four empty places wait (the grid stood bare for 3 s)
                o += f'<rect x="{XS[i] - 135}" y="335" width="270" height="270" rx="46" fill="#f4efe6" fill-opacity="{0.10 * clamp((t - 0.1) / 0.3) * (1 - lit):.3f}" stroke="#f4efe6" stroke-opacity="{0.55 * clamp((t - 0.1) / 0.3) * (1 - lit):.3f}" stroke-width="4" stroke-dasharray="16 12"/>'
            if lit > 0:
                o += g(XS[i], 470, 1.3 * pop(t, TS[i]), VT.badge(fill, shade, icon), 0, dim)
                o += tape(XS[i], 650, NAMES[i][0], 28, (tq - TS[i] - 0.1) / 0.3, fill=CREAM, anchor='middle')
        if t >= T_LAST:
            o += f'<circle cx="{XS[3]}" cy="470" r="{150 + 4 * math.sin(t * 3):.1f}" fill="none" stroke="{CORAL}" stroke-width="8"/>'
        return {'t': {'P': push(t, DUR)}, 'h': {'ov': o}, 'a': {}}

    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[T_NB + 0.6, T_MI + 0.8, T_BE + 1.0, DUR - 0.2],
                labels=['naval bases', 'three badges', 'the fourth', 'end'])


def ease_io(u):
    u = clamp(u)
    return 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2


PIECES = {'ex_deaths_5600': b_deaths_5600, 'ex_locks': b_locks, 'ex_customs_house': b_customs_house,
          'ex_veracruz_counters': b_veracruz_counters, 'ex_three_columns': b_three_columns, 'badges_return4': b_badges_return4}


if __name__ == '__main__':
    args = sys.argv[1:]
    test = None
    if '--test' in args:
        i = args.index('--test')
        test = [float(x) for x in args[i + 1:]]
        args = args[:i]
    names = list(PIECES) if args == ['all'] else args
    for nm in names:
        spec = PIECES[nm]()
        run_piece(spec, kind='diagram', test=(test or spec['stills']) if test is not None else None)
