"""why_pacific (public/audio/why_pacific.wav, its own line): "Why fight Spain on the far side of the world? Months before
the war, Theodore Roosevelt had readied the Navy's Pacific fleet. He and his allies wanted harbors in the Pacific, where
American steamships could take on coal on the way to the markets of Asia."
The Pacific sheet (ex_maps.PacSheet, widened east to the US west coast): the US coast in teal at the right, Spain's
islands (Guam, the Philippines) in ochre, China at the left. Rings on Spain's islands on "far side of the world"; the
Roosevelt bubble (bubble_roosevelt.make_bubble) pops in on "Theodore Roosevelt"; on "harbors" anchor badges pop at
Honolulu, Guam and Manila; from "steamships" a dotted steamer route draws from San Francisco west through the three
harbors to Hong Kong, a coal lump popping at each harbor as the steamer passes ("take on coal"); on "markets of Asia"
the strip ASIA TRADE lands on China. A slow push-in west the whole way; ends 1 s after the line.
  python -X utf8 tools/ex_why_pacific.py  |  python -X utf8 tools/ex_why_pacific.py --test 1 5 10 13 15
"""
import sys
from ex_maps import *
import vec_test as VT
from bubble_roosevelt import make_bubble

NAME = 'why_pacific'
STEM = 'why_pacific'

PL2 = {'SF': (-122.42, 37.77), 'HON': (-157.86, 21.31), 'GUAM': (144.70, 13.45), 'MNL': (120.98, 14.60),
       'HK': (114.17, 22.30)}
US_W = [(-131, 49), (-90, 49), (-90, 29.0), (-106.5, 31.8), (-111, 31.3), (-114.8, 32.5), (-131, 32.5)]


def anchor_badge(c=TEAL):
    """Ep 2's harbor badge (ex_badges.anchor_pin): Ep 1's anchor in teal on a dark disc"""
    return (f'<circle cx="4" cy="7" r="46" fill="#000" opacity="0.45" filter="url(#soft4)"/>'
            f'<circle r="44" fill="#1e1c18" stroke="{c}" stroke-width="5"/><g transform="scale(0.42)">{VT.anchor(c)}</g>')


def coal():
    """a little heap of coal lumps (about 40 px)"""
    lumps = [(-11, 2, 10), (9, 3, 11), (-1, -8, 10), (16, -4, 7), (-17, -5, 6)]
    o = (f'<circle cx="3" cy="5" r="30" fill="#000" opacity="0.45" filter="url(#soft4)"/>'
         f'<circle r="28" fill="{BONE}" stroke="{ORANGE}" stroke-width="4"/>')
    for i, (x, y, r) in enumerate(lumps):
        pts = ' '.join(f'{x + r * math.cos(a + i) * (0.8 + 0.25 * ((j * 7 + i) % 3) / 2):.1f},'
                       f'{y + r * math.sin(a + i) * (0.8 + 0.25 * ((j * 5 + i) % 3) / 2):.1f}'
                       for j, a in enumerate([k * math.pi / 3 for k in range(6)]))
        o += f'<polygon points="{pts}" fill="#26241f" stroke="#0d0c09" stroke-width="1.5"/>'
        o += f'<circle cx="{x - r * 0.3:.1f}" cy="{y - r * 0.35:.1f}" r="{r * 0.28:.1f}" fill="#8d877c" opacity="0.7"/>'
    return o


def steamer():
    """a small side-on steamer heading left (bow at -x), about 70 px"""
    return ('<ellipse cx="0" cy="12" rx="38" ry="6" fill="#000" opacity="0.45"/>'
            f'<path d="M-36,0 L34,0 L28,11 L-28,11 z" fill="{CREAM}" stroke="#0d0c09" stroke-width="2.5"/>'
            f'<rect x="-16" y="-9" width="34" height="9" fill="{BONE_D}" stroke="#0d0c09" stroke-width="2"/>'
            f'<rect x="2" y="-24" width="9" height="15" fill="{TEAL}" stroke="#0d0c09" stroke-width="2"/>'
            '<rect x="2" y="-24" width="9" height="4" fill="#0d0c09"/>')


def build():
    Wd = Words2(STEM)
    T_FAR, T_SPAIN = Wd.at('far side'), Wd.at('Spain')
    T_TR, T_FLEET = Wd.at('Theodore Roosevelt'), Wd.at('Pacific fleet')
    T_HARB, T_STEAM, T_COAL = Wd.at('harbors'), Wd.at('steamships'), Wd.at('take on coal')
    T_MKT, T_ASIA = Wd.at('markets of Asia'), Wd.at('Asia')
    line_end = json.load(open(os.path.join(EP2, 'public', 'audio', STEM + '.words.json'), encoding='utf-8'))['duration']
    DUR = round(max(line_end + 1.0, T_MKT + 0.35 + read_time('ASIA TRADE') + 0.05), 2)   # reading time wins
    T_BUB_OUT = Wd.at('where') - 0.35

    R = Reads(NAME)
    R.add('CHINA', 0.9)
    R.add('THEODORE ROOSEVELT  NAVY DEPT., 1897', T_TR + 0.3, T_BUB_OUT)
    for nm in ('HONOLULU', 'GUAM', 'MANILA'):
        R.add(nm, T_HARB + 0.5)
    R.add('SAN FRANCISCO', T_STEAM - 0.3, T_MKT + 0.3)
    R.add('ASIA TRADE', T_MKT + 0.35)

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    m = PacSheet(b=(84.0, -30.0, 264.0, 70.0), k=24.0)
    m.seas = [(178, 5, 'PACIFIC  OCEAN', 64, 20)]
    m.rose = (150, -12)
    P = {k: m.xy(*v) for k, v in PL2.items()}
    PHB = (116.0, 4.5, 127.0, 21.5)
    fills = (f'<clipPath id="usclip"><path d="{m.poly(US_W)}"/></clipPath>'
             f'<path d="{m.land_path()}" fill="{TEAL}" opacity="0.32" clip-path="url(#usclip)"/>'
             f'<path d="{m.land_path((143.8, 12.6, 145.8, 14.4))}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="1"/>'
             f'<path d="{m.land_path(PHB)}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="1.2"/>')
    sheet = sheet_svg(S, m, fills, extra_mountains=False)
    WIDE = (2050, 1035, 0.54)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{sheet}</g>')
    # the bubble: the static master (2x) from bubble_roosevelt, placed in screen space
    bub, (bcx, bcy) = make_bubble(2)
    bpath = os.path.join(S.dir, 'L_bubble.png')
    bub.save(bpath)
    href = S.img(bpath)
    BUB = (f'<image href="{href}" x="{-bcx / 2:.1f}" y="{-bcy / 2:.1f}" width="{bub.width / 2:.1f}" height="{bub.height / 2:.1f}"/>')
    S.over.append('<g id="ov"></g>')

    cam = Cam([(0.0, WIDE[0], WIDE[1], WIDE[2]), (T_TR, 2040, 1030, 0.55),
               (T_COAL, 2000, 1020, 0.565), (T_MKT, 1850, 1000, 0.59),
               (DUR, 1760, 990, 0.61)], drift=0.8)
    # the steamer route: SF -> Honolulu -> Guam -> Manila -> Hong Kong, gentle arcs; arrival times at each stop
    legs = [('SF', 'HON', 0.06), ('HON', 'GUAM', -0.05), ('GUAM', 'MNL', 0.04), ('MNL', 'HK', 0.10)]
    ROUTE = []
    for a_, b_, bw in legs:
        seg = bez(P[a_], P[b_], bow=bw, n=40)
        ROUTE += seg if not ROUTE else seg[1:]
    LL = [0.0]
    for p, q in zip(ROUTE, ROUTE[1:]):
        LL.append(LL[-1] + math.dist(p, q))
    T_R0, T_R1 = T_STEAM - 0.1, T_ASIA + 0.15
    stops = {'HON': T_COAL + 0.35, 'GUAM': None, 'MNL': None}
    # time-warp the route so the steamer reaches Honolulu on "coal", then runs on at the same speed to Hong Kong
    i_hon = 40
    f_hon = LL[i_hon] / LL[-1]

    def route_u(tq):
        """fraction of route length drawn at time tq"""
        if tq <= T_R0:
            return 0.0
        if tq < stops['HON']:
            return f_hon * ease_io((tq - T_R0) / (stops['HON'] - T_R0)) ** 0.85
        return min(1.0, f_hon + (1 - f_hon) * ease_out(clamp((tq - stops['HON']) / (T_R1 - stops['HON'])), 1.6))

    def t_at(frac):
        lo, hi = T_R0, T_R1 + 1
        for _ in range(40):
            mid = (lo + hi) / 2
            if route_u(mid) < frac:
                lo = mid
            else:
                hi = mid
        return hi
    T_ARR = {k: t_at(LL[i] / LL[-1] - 1e-4) for k, i in (('HON', 40), ('GUAM', 80), ('MNL', 120), ('HK', 160))}

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        o = ''
        # orientation labels
        cx_, cy_ = cs.p(m.xy(112.5, 35.0))
        o += place(cx_, cy_, 'CHINA', 30, op=fade(t, 0.6, 0.35))
        # Spain's islands: rings on "far side of the world"
        for k, key in enumerate(('GUAM', 'MNL')):
            x, y = cs.p(P[key])
            for j in range(2):
                o += ring(x, y, (tq - T_FAR - 0.1 * k - 0.45 * j) / 1.1, 12, 110, SPAIN, 5)
        # harbor badges on "harbors" (Honolulu, Guam, Manila), labels under them
        for k, (key, nm) in enumerate((('HON', 'HONOLULU'), ('GUAM', 'GUAM'), ('MNL', 'MANILA'))):
            x, y = cs.p(P[key])
            t0 = T_HARB - 0.05 + 0.18 * k
            s = pop(t, t0, 0.36) * 0.62
            if s > 0:
                o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="7" fill="{CREAM}" stroke="#0d0c09" stroke-width="2.5"/>'
                o += ring(x, y - 52, (tq - t0) / 0.8, 20, 80, TEAL, 4)
                o += g(x, y - 52 + 2 * math.sin(tq * 2.2 + k), s, anchor_badge())
                o += place(x, y + 40, nm, 28, op=fade(t, t0 + 0.15, 0.25))
        # the steamer route from San Francisco
        sx, sy = cs.p(P['SF'])
        o += g(sx, sy, qpop(t, T_STEAM - 0.45, 0.4), f'<circle r="8" fill="{CREAM}" stroke="#0d0c09" stroke-width="3"/>')
        o += place(sx - 14, sy - 24, 'SAN FRANCISCO', 28, op=fade(t, T_STEAM - 0.6, 0.3) * (1 - fade(t, T_MKT + 0.3, 0.4)), anchor='end')
        u = route_u(tq)
        if u > 0:
            pts = [cs.p(q) for q in ROUTE]
            o += dotted(pts, u, CREAM, 5, 14, op=0.9)
            # coal at each harbor once the steamer has passed it
            for k, key in enumerate(('HON', 'GUAM', 'MNL')):
                x, y = cs.p(P[key])
                cp = pop(t, T_ARR[key] - 0.05, 0.34)
                o += g(x + 58, y - 16, cp * 0.9, coal())
            # the steamer at the head of the line (it stops at the end, by Hong Kong)
            tot = LL[-1] * u
            i = max(0, min(len(LL) - 2, next((j for j in range(1, len(LL)) if LL[j] >= tot), len(LL) - 1) - 1))
            f = (tot - LL[i]) / max(1e-6, LL[i + 1] - LL[i])
            hx, hy = lerp(pts[i][0], pts[i + 1][0], f), lerp(pts[i][1], pts[i + 1][1], f)
            face = -1 if pts[i + 1][0] <= pts[i][0] else 1
            smoke = ''.join(f'<circle cx="{14 + 12 * j}" cy="{-30 - 7 * j - 2 * math.sin(tq * 4 + j)}" r="{5 + 2 * j}" fill="#e9e2cf" opacity="{0.55 - 0.15 * j:.2f}"/>'
                            for j in range(3))
            o += g(hx, hy - 14 + 1.5 * math.sin(tq * 5), qpop(t, T_R0, 0.35) * 0.85,
                   f'<g transform="scale({-face},1)">{steamer()}{smoke}</g>')
        # ASIA TRADE lands on China
        hx, hy = cs.p(m.xy(112.0, 28.5))
        if t >= T_MKT:
            o += ring(*cs.p(P['HK']), (tq - T_ASIA) / 1.0, 14, 120, ORANGE, 5)
        o += strip(hx, hy, 'Asia trade', 52, (tq - T_MKT - 0.05) / 0.3, rot=-2.5, anchor='middle')
        # the Roosevelt bubble, screen space, upper right
        bs = pop(t, T_TR - 0.08, 0.35, 1.9)
        out_k = ease_io(clamp((t - T_BUB_OUT) / 0.3))
        bs *= 1 - out_k * 0.98
        if bs > 0.02 and t < T_BUB_OUT + 0.3:
            hold = clamp((t - T_TR - 0.3) / 0.4)
            bob = hold * 5 * math.sin((t - T_TR) * 2 * math.pi / 1.8)
            o += g(1350, 250 + bob, bs, BUB)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, WIDE[0], WIDE[1])}, 'h': {'ov': o}}

    return S, frame, 0.0, DUR, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(), slot=None, reads=R)
