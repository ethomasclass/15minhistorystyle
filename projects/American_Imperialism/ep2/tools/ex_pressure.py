"""#7 pressure (ch 5, "President McKinley tried pressure on Spain instead of war ... Officially, it was a friendly visit.")
Four beats on the one sheet so 20 s stays alive:
  1  wide: a teal pressure arrow pushes from Washington across the Atlantic to Madrid (PRESSURE)
  2  "Spain called General Weyler home": Weyler's card lifts off Cuba and slides back along the ochre line to Spain
  3  "offered Cuba a government of its own, still under the Spanish flag": push in; HOME RULE OFFERED drops on Cuba and
     a Spanish flag is planted beside it
  4  "January of 1898, riots broke out in Havana": sparks over Havana; "McKinley sent a battleship": a white ship sails
     from Key West into Havana (the cut then goes to the 3D harbor)
  python ex_pressure.py  |  python ex_pressure.py --test 2 6 10 14 19
"""
import random
import sys
from ex_maps import *

NAME = 'pressure'
STEM = 'ch05_pushed'
# the on-screen credit for the Weyler engraving (img/archival/MANIFEST.md), in the quote cards' credit style
WEY_CREDIT = "WEYLER: ENGRAVING IN H. H. BECK, CUBA'S FIGHT FOR FREEDOM (1898)"


def sparks(tq, x, y, seed, r=60, n=9):
    """small riot sparks: bursts of short orange-cream strokes that flare and fade on twos"""
    rnd = random.Random(seed)
    o = ''
    for i in range(n):
        ph = (tq * 1.7 + i / n + rnd.random()) % 1.0
        a = rnd.uniform(0, 2 * math.pi)
        cx, cy = x + rnd.uniform(-r, r), y + rnd.uniform(-r * 0.6, r * 0.4)
        L = 14 + 34 * ph
        op = (1 - ph) * 0.95
        for k in range(5):
            b = a + k * 2 * math.pi / 5
            x0, y0 = cx + math.cos(b) * L * 0.35, cy + math.sin(b) * L * 0.35
            x1, y1 = cx + math.cos(b) * L, cy + math.sin(b) * L
            col = ORANGE if k % 2 else '#ffe0a6'
            o += f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{col}" stroke-width="5.5" stroke-linecap="round" opacity="{op:.3f}"/>'
    return o


def build():
    W0 = Words2(STEM)
    a = W0.at('President McKinley tried') - 0.3
    slot_end = W0.at('The battleship was') - 0.06
    Wd = Words2(STEM, t0=a)
    T_PRESS, T_SPAIN0, T_WAR, T_PART = Wd.at('pressure'), Wd.at('on Spain'), Wd.at('instead of war'), Wd.at('partly worked')
    T_CALLED, T_WEY, T_HOME = Wd.at('Spain called'), Wd.at('General Weyler'), Wd.at('home')
    T_OFFER, T_GOV, T_FLAG = Wd.at('offered Cuba'), Wd.at('a government of its own'), Wd.at('Spanish flag')
    T_JAN, T_RIOTS, T_HAV, T_SENT, T_SHIP = Wd.at('January'), Wd.at('riots'), Wd.at('Havana'), Wd.at('McKinley sent'), Wd.at('battleship')
    T_FRIEND = Wd.at('friendly visit')

    R = Reads(NAME)
    R.add('PRESSURE', T_PRESS + 0.35, T_CALLED + 0.2)
    R.add('WEYLER', T_PRESS + 0.6, T_OFFER + 0.2)
    R.add(WEY_CREDIT, T_PRESS + 0.25 + 0.5, T_OFFER + 0.2)
    t_home = T_GOV - 0.25
    R.add('HOME RULE OFFERED', t_home + 0.35, T_SENT - 0.3, key=True)
    R.add('JANUARY 1898', T_JAN + 0.3)
    R.add('RIOTS IN HAVANA', T_RIOTS + 0.3)
    R.add('USS MAINE', T_SHIP + 0.3)
    T_ARR = T_FRIEND + 0.2
    end_reads = max(it[1] + read_time(it[0], 4.0 if it[3] else 2.5) for it in R.items if it[2] is None)
    DUR = round(max(slot_end - a, end_reads + 0.15, T_ARR + 0.6), 2)

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    m = Carib()
    HAV, KW, MAD, WAS = m.xy('Havana'), m.xy('Key West'), m.xy('Madrid'), m.xy('Washington')
    CUBA_C = m.xy(-78.6, 21.6)
    sheet = sheet_svg(S, m, carib_fills(m))
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{sheet}</g>')
    S.over.append('<g id="ov"></g>')
    wey = S.img(os.path.join(BUILD, 'weyler_crop.jpg'))

    WIDE = (m.w / 2 - 40, m.h / 2 - 10, 0.56)
    CU = (CUBA_C[0] - 10, CUBA_C[1] - 30, 2.25)
    HV = (HAV[0] + 20, HAV[1] - 24, 2.7)
    cam = Cam([(0, WIDE[0] - 60, WIDE[1], 0.58), (T_PART, WIDE[0], WIDE[1], 0.56), (T_HOME + 0.6, WIDE[0] + 20, WIDE[1], 0.565),
               (T_OFFER + 0.9, CU[0], CU[1], CU[2]), (T_JAN, CU[0] - 10, CU[1], 2.32),
               (T_RIOTS + 0.5, HV[0], HV[1], HV[2]), (T_SENT - 0.1, HV[0] - 4, HV[1] - 4, 2.78),
               (T_SHIP + 0.6, (HAV[0] + KW[0]) / 2 + 6, (HAV[1] + KW[1]) / 2 + 8, 3.7), (DUR, (HAV[0] + KW[0]) / 2 + 6, (HAV[1] + KW[1]) / 2 + 10, 3.95)])

    ARC = bez(HAV, MAD, bow=0.10, n=80)
    PARC = bez(WAS, MAD, bow=0.07, n=60)
    SHIP_PATH = bez(KW, (HAV[0] + 4, HAV[1] - 10), bow=-0.25, n=30)
    WEY_HOME = m.xy(-78.0, 21.75)                       # where Weyler's card sits on Cuba

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        o = ''
        # ---- 1: the pressure arrow, Washington -> Madrid
        up = ease_io((tq - T_PRESS + 0.1) / 0.8)
        op_p = 1 - fade(t, T_CALLED + 0.2, 0.4)
        if up > 0 and op_p > 0:
            pts = [cs.p(q) for q in PARC]
            n = max(2, int(up * (len(pts) - 1)))
            seg = pts[:n + 1]
            push = 0.5 + 0.5 * math.sin(max(0, tq - T_PRESS) * 7) if T_WAR < t < T_PART + 0.6 else 0
            d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in seg)
            o += f'<g opacity="{op_p:.3f}"><path d="{d}" fill="none" stroke="#0d0c09" stroke-width="20" stroke-linecap="round" opacity="0.5"/>'
            o += f'<path d="{d}" fill="none" stroke="{TEAL}" stroke-width="12" stroke-linecap="round"/>'
            (x0, y0), (x1, y1) = seg[-2], seg[-1]
            ang = math.degrees(math.atan2(y1 - y0, x1 - x0))
            o += g(x1 + math.cos(math.radians(ang)) * 6 * push, y1 + math.sin(math.radians(ang)) * 6 * push, 1.0,
                   f'<path d="M-8,-22 L26,0 L-8,22 z" fill="{TEAL}" stroke="#0d0c09" stroke-width="3"/>', rot=ang)
            wx, wy = cs.p(WAS)
            o += g(wx, wy, 1, f'<circle r="9" fill="{CREAM}" stroke="#0d0c09" stroke-width="3"/>')
            o += place(wx - 20, wy - 22, 'WASHINGTON', 28, anchor='end')
            mid = pts[len(pts) // 2]
            o += strip(mid[0] - 40, mid[1] - 34, 'Pressure', 46, (tq - T_PRESS - 0.08) / 0.27, rot=-3, anchor='middle')
            o += '</g>'
        mx, my = cs.p(MAD)
        o += g(mx, my, 1, f'<circle r="9" fill="{CREAM}" stroke="#0d0c09" stroke-width="3"/>')
        if cs.z < 1.2:
            o += place(mx, my + 50, 'MADRID', 28, op=clamp((1.2 - cs.z) / 0.3))
        # the ochre line, faint, Cuba <-> Spain (Spain still holds the island)
        if cs.z < 1.3:
            o += dotted([cs.p(q) for q in ARC], 1, SPAIN, 5, 14, op=0.55 * clamp((1.3 - cs.z) / 0.3))
        # ---- 2: Weyler's card: on Cuba, then lifted and slid home along the line
        ws = qpop(t, T_PRESS + 0.25, 0.4)
        if ws > 0:
            u = ease_io((tq - T_WEY) / (T_HOME + 0.55 - T_WEY))
            lift = math.sin(math.pi * u) * 0.12
            if u <= 0:
                x, y = cs.p(WEY_HOME, d=0.04)
            else:
                k = u * (len(ARC) - 1)
                i0 = int(k)
                i1 = min(i0 + 1, len(ARC) - 1)
                wp = (lerp(ARC[i0][0], ARC[i1][0], k - i0), lerp(ARC[i0][1], ARC[i1][1], k - i0))
                wp = (lerp(WEY_HOME[0], wp[0], min(1, u * 4)), lerp(WEY_HOME[1], wp[1], min(1, u * 4)))
                x, y = cs.p(wp, d=0.04 + lift)
            if u >= 1:
                x, y = cs.p(MAD[0] - 10, MAD[1] + 150, d=0.04)
            sc = ws * (1 + lift)
            out = fade(t, T_OFFER + 0.2, 0.3)
            if out < 1:
                body = photo_card(wey, 132, 165, 'WEYLER', None, SPAIN)
                o += g(x, y - 120 * sc, sc, body, rot=-4 + 8 * u, op=1 - out)
                # credit, low left corner, while his card is on screen (qcard.py style: 28 px Plex, muted)
                cop = ease_out(clamp((t - T_PRESS - 0.25) / 0.5)) * (1 - out)
                o += T(96 + 16, 1012, WEY_CREDIT, 28, 'Plex', '#8d857a', ls=0.5, op=cop)
        # ---- 3: HOME RULE OFFERED, with Spain's flag planted beside it
        hs = pop(t, t_home, 0.36)
        cx, cy = cs.p(CUBA_C, d=0.03)
        if hs > 0:
            body, cw, ch = card_label(['HOME RULE', 'OFFERED'], 44, fill=CREAM, edge=SPAIN, pad=24)
            o += g(cx + 30, cy + 150, hs, body, rot=-3, op=1 - fade(t, T_SENT - 0.3, 0.4))
        fs = pop(t, T_FLAG - 0.15, 0.34)
        if fs > 0:
            fx, fy = cs.p(m.xy(-77.75, 21.45), d=0.03)
            o += g(fx, fy, fs * 1.6, spain_flag(tq))
        # ---- 4: January 1898; riots in Havana; the battleship from Key West
        o += strip(150, 160, 'January 1898', 52, (tq - T_JAN) / 0.27, rot=-2.5)
        hx, hy = cs.p(HAV)
        if t >= T_RIOTS - 0.1:
            o += sparks(tq, hx + 6, hy + 14, 7, 70, 12)
            o += g(hx, hy, 1, f'<circle r="9" fill="{CREAM}" stroke="#0d0c09" stroke-width="3"/>')
            o += strip(hx - 160, hy + 120, 'Riots in Havana', 42, (tq - T_RIOTS - 0.05) / 0.27, rot=-2)
        if t >= T_SENT - 0.2:
            kx, ky = cs.p(KW)
            o += g(kx, ky, 1, f'<circle r="8" fill="{TEAL}" stroke="#0d0c09" stroke-width="3"/>')
            o += place(kx + 18, ky - 18, 'KEY WEST', 28, anchor='start', op=fade(t, T_SENT - 0.2, 0.3))
            u = ease_io((tq - T_SHIP + 0.1) / (T_ARR - T_SHIP + 0.1))
            pts = [cs.p(q) for q in SHIP_PATH]
            o += dotted(pts, u, CREAM, 4, 12, op=0.75)
            k = u * (len(pts) - 1)
            i0 = int(k)
            i1 = min(i0 + 1, len(pts) - 1)
            sx, sy = lerp(pts[i0][0], pts[i1][0], k - i0), lerp(pts[i0][1], pts[i1][1], k - i0)
            bob = 2.5 * math.sin(tq * 5)
            ss = qpop(t, T_SHIP - 0.2, 0.4)
            o += g(sx, sy - 10 + bob, ss * 0.95, battleship(1.0, -1 if pts[-1][0] < pts[0][0] else 1))
            o += place(sx - 100, sy - 4, 'USS MAINE', 28, anchor='end', op=fade(t, T_SHIP + 0.1, 0.25))
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, WIDE[0], WIDE[1])}, 'h': {'ov': o}}

    return S, frame, a, slot_end - a, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(3.0, 6.5, 10.5, 15.0, DUR - 0.6), slot=slot, reads=R)
