"""#3 ex_philippines (ch 2, "The Philippines is a country of more than seven thousand islands ... gave up the Philippines
too."): the Pacific sheet (PacAsia) wide with Hawaii, Guam and the Philippines in coral (the Ep 2 state), the dive west
to the archipelago; on "seven thousand islands" the islands draw in again one by one with a scatter of islets; strips
7,000+ ISLANDS, SOUTHEAST ASIA, 7,000,000 PEOPLE (1898); the U.S. Atlantic coast (Maine to Florida) slides over the
islands at the same scale, in teal; on "Spain had ruled it" the islands wash ochre (SPAIN · 1565-1898); a small Cuba
inset on "went to war with Spain" (FREE CUBA?); on "gave up the Philippines too" the ochre peels off to coral from the
north, a teal U.S. pin drops on Manila (UNITED STATES, 1898).

  python -X utf8 ex_philippines3.py [--test 1 5 9] [--out samples]
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_maps3 import *          # noqa: F401,F403
from kit import note, step12, FPS

NAME = 'philippines'
STEM = 'ch02_the_question'
MANILA = (120.98, 14.60)


def build():
    _, a, b = slot3(STEM, 'The Philippines is a country', 'Philippines too')
    Wd = Words3(STEM, t0=a)
    T_PH, T_7K, T_SEA = Wd.at('The Philippines is'), Wd.at('seven thousand islands'), Wd.at('Southeast Asia')
    T_7M, T_98 = Wd.at('about seven million'), Wd.end('in 1898')
    T_SP, T_300 = Wd.at('Spain had ruled'), Wd.at('three hundred years')
    T_YEAR, T_WAR, T_CUBA = Wd.at('That year'), Wd.at('went to war'), Wd.at('free Cuba')
    T_LOST, T_GAVE, T_END = Wd.at('when Spain lost'), Wd.at('gave up the'), Wd.end('Philippines too')
    slot = b - a

    m = PacAsia()
    S = stage3('ex_' + NAME, 10, grain=0.3, bg=False)
    isl = ph_rings(m)
    lets = islets(m)
    ys = [c[1] for _, c, _ in isl]
    y0, y1 = min(ys), max(ys)
    ec = east_coast(m, 122.3, 12.6)
    ecx = sum(p[0] for p in ec) / len(ec)
    # static world: the desk, the sheet (Hawaii and Guam coral as in Ep 2), the islands and islets as separate shapes
    fills = (f'<path d="{m.land_path((198.0, 18.5, 206.0, 22.6))}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1"/>'
             f'<path d="{m.land_path((144.4, 13.0, 145.2, 13.8))}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1"/>')
    body = sheet_svg(S, m, fills, extra_mountains=False)
    phs = ''.join(f'<path id="ph{i}" d="{d}" fill="{CORAL}" stroke="#7a3a33" stroke-width="0.8" stroke-linejoin="round"/>'
                  for i, (d, c, A) in enumerate(isl))
    ils = ''.join(f'<circle id="il{i}" cx="{x:.1f}" cy="{y:.1f}" r="{r:.2f}" fill="{CORAL}" opacity="0"/>' for i, (x, y, r) in enumerate(lets))
    ecd = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in ec)
    ecg = (f'<g id="EC" opacity="0"><path d="{ecd}" fill="none" stroke="#0d0c09" stroke-width="8" stroke-linejoin="round" opacity="0.75"/>'
           f'<path d="{ecd}" fill="none" stroke="{TEAL}" stroke-width="3.4" stroke-linejoin="round" stroke-linecap="round"/></g>')
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{body}<g>{phs}{ils}</g>{ecg}</g>')
    S.over.append('<g id="ov"></g>')

    # camera: wide (Hawaii to the Philippines), then the dive west; the Philippines sit right of centre so the strips
    # have the left third; a small pull back while the East Coast is over the islands
    PHC = m.xy(121.8, 12.6)
    WIDE = (*m.xy(165.0, 16.7), 0.74)
    CLOSE = (PHC[0] - 150 / 1.5, PHC[1] + 10, 1.5)
    T_EC = T_98 + 0.15
    T_EC_OUT = max(T_YEAR - 0.05, T_EC + 1.4 + read_time('THE U.S. EAST COAST, SAME SCALE') + 0.05)
    cam = Cam([(0.0, *WIDE), (T_PH + 1.0, WIDE[0] - 40, WIDE[1] + 6, 0.75), (T_7K + 0.1, *CLOSE),
               (T_EC - 0.2, CLOSE[0] + 8, CLOSE[1], 1.56), (T_EC + 0.9, CLOSE[0] + 30, CLOSE[1] - 20, 1.36),
               (T_EC_OUT, CLOSE[0] + 30, CLOSE[1] - 20, 1.38), (T_WAR + 0.4, CLOSE[0] + 10, CLOSE[1], 1.5),
               (T_GAVE, CLOSE[0], CLOSE[1] + 5, 1.56), (T_END + 3.0, CLOSE[0] - 6, CLOSE[1] + 8, 1.64)], drift=1.0)

    # reading-time ledger
    R = Reads('ex_' + NAME)
    T_COL_OUT = T_SP - 0.1
    R.add('THE PHILIPPINES', 0.3, T_7K + 0.7)
    R.add('7,000+ ISLANDS', T_7K + 0.4, T_COL_OUT, key=True)
    R.add('SOUTHEAST ASIA', T_SEA + 0.25, T_COL_OUT)
    R.add('7,000,000 PEOPLE (1898)', T_7M + 0.45, T_COL_OUT + 0.5)
    R.add('THE U.S. EAST COAST, SAME SCALE', T_EC + 1.4, T_EC_OUT)
    R.add('MAINE FLORIDA', T_EC + 0.6, T_EC_OUT)
    R.add('SPAIN 1565–1898', T_SP + 0.3, T_GAVE + 0.15)
    R.add('CUBA', T_WAR + 0.55, T_GAVE + 0.2)
    R.add('FREE CUBA?', T_CUBA + 0.1, T_GAVE + 0.2)
    t_us = T_GAVE + 0.15                 # the U.S. strip on "gave" (was +0.55: trimmed 0.4 s, CLEANUP 5)
    R.add('UNITED STATES, 1898', t_us + 0.3)
    DUR = round(max(slot + 0.3, t_us + 0.3 + read_time('UNITED STATES, 1898') + 0.1), 2)
    S.dur = DUR

    CU = cuba_ring()
    lo = [p[0] for p in CU]
    la = [p[1] for p in CU]

    def cuba_card(w=330, h=150):
        c = math.cos(math.radians(21.5))
        kx = (w - 50) / ((max(lo) - min(lo)) * c)
        pts = [(-w / 2 + 25 + (p[0] - min(lo)) * c * kx, h * 0.12 + (21.6 - p[1]) * kx) for p in CU]
        return (f'<rect x="{-w / 2 + 8}" y="{-h / 2 + 14}" width="{w}" height="{h}" rx="6" fill="#000" opacity="0.5" filter="url(#soft)"/>'
                f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="6" fill="{SEA}" stroke="{BONE}" stroke-width="2" stroke-opacity="0.4"/>'
                f'<path d="{smooth_path(pts)}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1.2"/>'
                + T(-w / 2 + 22, -h / 2 + 40, 'CUBA', 30, 'Plex', CREAM, ls=3))

    def col_mix(c_from, c_to, u):
        return mix(c_from, c_to, ease_io(u))

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        A = {}
        # the islands: coral (Ep 2) -> bone while diving -> each pops coral on "seven thousand islands" -> ochre (Spain)
        # -> coral again from the north on "gave up the Philippines" (a peel, not a fade)
        n = len(isl)
        for i, (d, (cx, cy), area) in enumerate(isl):
            ti = T_7K + 0.05 + 1.25 * ((i * 0.6180339) % 1.0) if i else T_7K + 0.05
            if t < T_7K - 0.5:
                col = col_mix(CORAL, LAND, clamp((t - (T_7K - 1.3)) / 0.7))
                sc = 1.0
            else:
                u = clamp((tq - ti) / 0.3)
                col = col_mix(LAND, CORAL, u)
                sc = 1.0 + 0.22 * math.sin(math.pi * u) * (1 if area < 900 else 0.35)
                if t >= T_SP:
                    col = col_mix(CORAL, SPAIN, clamp((t - T_SP - 0.1) / 0.7))
                tp = T_GAVE + 0.15 + 0.8 * (cy - y0) / max(1.0, y1 - y0)
                if t >= tp:
                    col = col_mix(SPAIN, CORAL, clamp((t - tp) / 0.3))
            A[f'ph{i}'] = {'fill': col, 'transform': f'translate({cx:.1f},{cy:.1f}) scale({sc:.3f}) translate({-cx:.1f},{-cy:.1f})'}
        for i, (x, y, r) in enumerate(lets):
            ti = T_7K + 0.2 + 1.5 * ((i * 0.7548776) % 1.0)
            u = clamp((tq - ti) / 0.25)
            col = CORAL
            if t >= T_SP:
                col = col_mix(CORAL, SPAIN, clamp((t - T_SP - 0.1) / 0.7))
            tp = T_GAVE + 0.15 + 0.8 * (y - y0) / max(1.0, y1 - y0)
            if t >= tp:
                col = col_mix(SPAIN, CORAL, clamp((t - tp) / 0.3))
            A[f'il{i}'] = {'opacity': f'{0.95 * u:.3f}', 'fill': col, 'r': f'{r * (1 + 0.6 * math.sin(math.pi * u)):.2f}'}
        # the East Coast slides in from the right over the islands, holds, slides out
        ue = ease_io(clamp((t - T_EC) / 0.8))
        uo = ease_io(clamp((t - T_EC_OUT) / 0.6))
        A['EC'] = {'opacity': f'{clamp((t - T_EC) / 0.25) * (1 - uo):.3f}',
                   'transform': f'translate({520 * (1 - ue) + 600 * uo:.1f},{-30 * (1 - ue):.1f})'}
        o = ''
        # wide-shot labels (the Ep 2 state)
        lop = fade(t, 0.0, 0.3) * (1 - fade(t, T_7K + 0.7, 0.35))
        if lop > 0:
            x, y = cs.p(m.xy(124.6, 12.2))
            o += place(x + 40, y, 'THE PHILIPPINES', 30, op=lop, anchor='start')
        # the left column of strips
        cop = 1 - fade(t, T_COL_OUT, 0.35)
        if cop > 0:
            o += f'<g opacity="{cop:.3f}">'
            o += strip(150, 330, '7,000+ islands', 58, (tq - T_7K - 0.15) / 0.27)
            o += strip(150, 440, 'Southeast Asia', 48, (tq - T_SEA) / 0.27, fill=BONE)
            o += strip(150, 560, '7,000,000 people', 52, (tq - T_7M - 0.2) / 0.27)
            o += T(160, 616, '(1898)', 34, 'Plex', CREAM, ls=2, op=fade(t, T_7M + 0.45, 0.3), halo='#0d0c09', hw=7)
            o += '</g>'
        # East Coast label: the teal hand, written on
        if t >= T_EC + 0.3:
            sx_ = 520 * (1 - ue) + 600 * uo
            mx_, my_ = cs.p(ec[0][0] + sx_, ec[0][1] - 30 * (1 - ue))
            fx_, fy_ = cs.p(ec[-1][0] + sx_, ec[-1][1] - 30 * (1 - ue))
            eo = clamp((t - T_EC - 0.3) / 0.3) * (1 - uo)
            o += place(mx_ + 14, my_ - 14, 'MAINE', 28, op=eo, anchor='start')
            o += place(fx_ + 16, fy_ + 8, 'FLORIDA', 28, op=eo, anchor='start')
            pr = clamp((t - T_EC - 0.6) / 0.5) * (1 - uo)
            o += note(mx_ + 70, my_ + 50, 'the U.S. East Coast,', 34, TEAL, prog=pr)
            o += note(mx_ + 70, my_ + 110, 'same scale', 34, TEAL, prog=clamp((t - T_EC - 1.0) / 0.4) * (1 - uo))
        # Spain: the strip, with the dates
        sop = 1 - fade(t, T_GAVE + 0.05, 0.3)
        o += f'<g opacity="{sop:.3f}">' + strip(150, 330, 'Spain', 66, (tq - T_SP - 0.1) / 0.27, fill=SPAIN)
        o += T(162, 398, '1565–1898', 40, 'Plex', CREAM, ls=3, op=fade(t, T_300 - 0.2, 0.35) * sop, halo='#0d0c09', hw=7)
        o += T(162, 446, '(333 YEARS)', 30, 'Plex', BONE, ls=2, op=fade(t, T_300 + 0.4, 0.35) * sop, halo='#0d0c09', hw=7) + '</g>'
        # Cuba inset, right edge
        ci = ease_out(clamp((t - T_WAR - 0.1) / 0.5))
        cout = ease_io(clamp((t - T_GAVE - 0.2) / 0.5))
        if ci > 0 and cout < 1:
            o += g(1610 + 300 * (1 - ci) + 300 * cout, 250, 1.0, cuba_card(), rot=1.5, op=ci * (1 - cout))
            o += g(1610 + 300 * cout, 370, 1.0, strip(-150, 0, 'Free Cuba?', 44, (tq - T_CUBA - 0.05) / 0.27, safe=False),
                   op=1 - cout)
        # the United States: a teal pin on Manila and its strip
        mx, my = cs.p(m.xy(*MANILA))
        o += drop_pin(t, T_GAVE + 0.05, mx, my, TEAL, TEAL_D, 0.9)
        o += strip(150, 330, 'United States, 1898', 56, (tq - t_us) / 0.27, fill=TEAL)
        if t >= T_GAVE + 0.05:
            o += ring(mx, my, (tq - T_GAVE - 0.3) / 1.0, 14, 120, TEAL, 5)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, WIDE[0], WIDE[1])}, 'h': {'ov': o}, 'a': A}

    stills = [round(x, 2) for x in (0.6, T_7K + 1.7, T_7M + 1.2, T_EC + 2.2, T_SP + 1.6, T_CUBA + 0.6, T_GAVE + 1.4, DUR - 0.2)]
    labels = ['wide: the Ep 2 state', '7,000+ islands draw in', '7,000,000 people', 'East Coast, same scale',
              'Spain 1565-1898', 'Free Cuba?', 'peel to coral, U.S. pin', 'end hold']
    return S, frame, a, b, slot, R, DUR, stills, labels


if __name__ == '__main__':
    S, frame, a, b, slot, R, DUR, stills, labels = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        kind = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else 'map'
        out = finish3(S, frame, STEM, a, NAME, kind=kind, stills=stills, slot=slot, audio_end=b + 0.25, reads=R)
        d = out_dir(kind)
        sheet = contact_sheet([os.path.join(d, f'ex_{NAME}_{ts:05.2f}.png') for ts in stills],
                              os.path.join(d, f'ex_{NAME}_contact.jpg'), cols=4, w=560,
                              labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(stills, labels)])
        print('contact', sheet, f'| {DUR:.2f} s vs slot {slot:.2f} s ({DUR - slot:+.2f})')
