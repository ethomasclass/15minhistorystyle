"""#2 cuba_spain (ch 3, "Cuba is an island about ninety miles south of Florida ... ran it from across the Atlantic Ocean.")
Start on Florida; a dotted line, 90 MILES, carries south to Havana and Cuba fills coral; pins 1868 and 1895 on the island;
on "Spain" a long ochre line pulls east across the Atlantic to Spain and the camera follows it out to the whole sheet,
so the distance is felt; Cuba keeps a thin ochre border (Spain's).
  python ex_cuba_spain.py            render and export
  python ex_cuba_spain.py --test 1 3 8   a few test frames
"""
import sys
from ex_maps import *

NAME = 'cuba_spain'
STEM = 'ch03_cuba_s_war'


def build():
    W0 = Words2(STEM)
    a = max(0.0, W0.at('Cuba') - 0.40)
    slot_end = W0.at('Cubans first tried') - 0.08
    Wd = Words2(STEM, t0=a)
    T_CUBA, T_NINETY, T_SOUTH, T_FLA = Wd.at('Cuba'), Wd.at('ninety miles'), Wd.at('south'), Wd.at('Florida')
    T_1890, T_SPAIN, T_RAN, T_ATL = Wd.at('1890s'), Wd.at('Spain'), Wd.at('ran it'), Wd.at('Atlantic')
    T_LINE0 = T_SPAIN + 0.15
    T_ARRIVE = T_RAN + 0.55                     # the ochre line reaches Spain
    R = Reads(NAME)
    t_spain_full = T_ARRIVE + 0.3
    DUR = round(max(slot_end - a, R.add('SPAIN', t_spain_full) + 0.25), 2)

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    m = Carib()
    KW, HAV, MAD = m.xy('Key West'), m.xy('Havana'), m.xy('Madrid')
    DEM, BAI = m.xy('Demajagua'), m.xy('Baire')
    FLA = m.xy(-81.55, 28.3)
    cuba = m.land_path(CUBA_BOX)
    land = m.land_path()
    WIDE = (m.w / 2, m.h / 2 + 10, 0.545)

    # the sheet, with Cuba's fill (a circle clip that spreads from Havana) and Spain's (a clip, faded in) built in
    fills = (f'<clipPath id="cubafill"><circle id="cubacirc" cx="{HAV[0]:.1f}" cy="{HAV[1]:.1f}" r="0"/></clipPath>'
              f'<path d="{cuba}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1.5" clip-path="url(#cubafill)"/>'
              f'<clipPath id="spainclip"><path d="{m.poly(SPAIN_CLIP)}"/></clipPath>'
              f'<g id="spainfill" opacity="0"><path d="{land}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="1.5" clip-path="url(#spainclip)"/></g>'
              f'<clipPath id="usclip"><path d="{m.poly(US_CLIP)}"/></clipPath>'
              f'<g id="usfill" opacity="0"><path d="{land}" fill="{TEAL}" clip-path="url(#usclip)"/></g>'
              f'<g id="cubaedge" opacity="0"><path d="{cuba}" fill="none" stroke="{SPAIN}" stroke-width="3.5" stroke-dasharray="7 6"/></g>')
    sheet = sheet_svg(S, m, fills)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{sheet}</g>')
    S.over.append('<g id="ov"></g>')

    cam = Cam([(0.0, 548, 772, 2.55), (T_SOUTH, 566, 838, 2.42), (T_SPAIN - 0.1, 600, 872, 2.32),
               (T_SPAIN + 1.05, 1330, 700, 0.95), (T_ARRIVE + 0.55, WIDE[0], WIDE[1], WIDE[2]), (DUR, WIDE[0] + 20, WIDE[1] - 4, 0.575)])

    # the ochre line: Havana to Madrid, a gentle arc north over the Atlantic
    ARC = bez(HAV, MAD, bow=0.10, n=80)

    # the reading ledger
    t_cuba = T_CUBA + 0.27
    R.add('CUBA', t_cuba)
    R.add('FLORIDA', T_FLA - 0.25)
    t_90 = T_NINETY + 0.55
    T_90_OUT = T_SPAIN + 0.55
    R.add('90 MILES', t_90, T_90_OUT)
    R.add('1868', T_1890 + 0.25)
    R.add('1895', T_1890 + 0.55)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        o = ''
        # Florida, the line south, the 90 MILES strip
        u_line = clamp((tq - T_NINETY) / (T_SOUTH + 0.45 - T_NINETY))
        p0, p1 = cs.p(KW), cs.p(HAV)
        o += dotted([p0, p1], ease_io(u_line), TEAL, 7, 15, op=1 - fade(t, T_90_OUT, 0.4))
        if u_line > 0 and t < T_90_OUT + 0.4:
            o += g(p0[0], p0[1], qpop(t, T_NINETY - 0.05, 0.4), f'<circle r="8" fill="{TEAL}" stroke="#0d0c09" stroke-width="3"/>')
        if t >= T_NINETY + 0.3:
            mx, my = (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2
            op = 1 - fade(t, T_90_OUT, 0.3)
            if op > 0:
                o += f'<g opacity="{op:.3f}">' + strip(mx + 70, my + 18, '90 miles', 42, (tq - T_NINETY - 0.3) / 0.27, rot=-2) + '</g>'
        fx, fy = cs.p(FLA)
        o += place(fx + 12, fy, 'FLORIDA', 32, op=fade(t, T_FLA - 0.5, 0.25))
        # Cuba: the name, then the fill spreading from Havana when the line lands
        cx, cy = cs.p(m.xy(-79.0, 20.6))
        if t >= T_CUBA:
            o += strip(cx - 40, cy + 74 + 40 * clamp((2.3 - cs.z) / 1.7), 'Cuba', 52, (tq - T_CUBA) / 0.27, rot=-2.5)
        ul = clamp((tq - T_SOUTH - 0.45) / 0.6)
        if 0 < ul < 1:
            hx, hy = p1
            o += ring(hx, hy, ul, 10, 90, CORAL, 5)
        # the pins: 1868 (La Demajagua) and 1895 (Baire), leaning apart so they read at every zoom
        k = clamp(0.42 + 0.22 * cs.z, 0.5, 0.95)
        for (pt, t0, lab, rot, side) in ((DEM, T_1890 + 0.0, '1868', -16, -1), (BAI, T_1890 + 0.3, '1895', 16, 1)):
            if t >= t0:
                x, y = cs.p(pt)
                pn = drop_pin(t, t0, 0, 0, ORANGE, ORANGE_D, k)
                o += f'<g transform="translate({x:.1f},{y:.1f}) rotate({rot})">{pn}</g>'
                lx = x + side * (30 + 34 * k)
                o += f'<g opacity="{fade(t, t0 + 0.15, 0.2):.3f}">' + T(lx, y - 52 * k, lab, 34, 'Inter8', CREAM, 'end' if side < 0 else 'start', ls=1, halo='#0d0c09', hw=7) + '</g>'
        # the ochre line to Spain, its head a small dot; Spain fills when it lands
        ua = clamp((tq - T_LINE0) / (T_ARRIVE - T_LINE0))
        if ua > 0:
            pts = [cs.p(q) for q in ARC]
            o += dotted(pts, ease_io(ua), SPAIN, 7, 16)
            n = int(ease_io(ua) * (len(pts) - 1))
            hx, hy = pts[n]
            if ua < 1:
                o += f'<circle cx="{hx:.1f}" cy="{hy:.1f}" r="11" fill="{SPAIN}" stroke="#0d0c09" stroke-width="3"/>'
        us = clamp((tq - T_ARRIVE) / 0.6)
        if us > 0:
            mx, my = cs.p(MAD)
            o += ring(mx, my, us, 10, 120, SPAIN, 6)
            o += g(mx, my, qpop(t, T_ARRIVE, 0.4), f'<circle r="9" fill="{CREAM}" stroke="#0d0c09" stroke-width="3"/>')
            o += place(mx, my + 52, 'MADRID', 28, op=fade(t, T_ARRIVE + 0.1, 0.25))
            o += strip(mx - 40, my - 60, 'Spain', 52, (tq - T_ARRIVE - 0.05) / 0.27, rot=-2, anchor='middle')
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, WIDE[0], WIDE[1])},
                'a': {'cubacirc': {'r': f'{460 * ease_out(clamp((tq - T_SOUTH - 0.45) / 0.7), 2):.1f}'}},
                'o': {'spainfill': f'{fade(tq, T_ARRIVE, 0.4):.3f}', 'cubaedge': f'{0.9 * fade(tq, T_ARRIVE + 0.3, 0.4):.3f}',
                      'usfill': f'{0.30 * fade(tq, T_FLA - 0.5, 0.4):.3f}'},
                'h': {'ov': o}}

    return S, frame, a, slot_end - a, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(1.0, 3.6, 6.0, DUR - 0.5), slot=slot, reads=R)
