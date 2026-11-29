"""#3 farms (ch 3, "Cuba's fighters had one big advantage ... went after the families" and on through "into towns").
A close sheet of eastern Cuba (the same projection, larger scale): fighters are a few coral dots in the hills, farms are
bohío roofs on the plains, the Spanish army a walled town. On "fed the fighters" thin food lines march from the farms to the
dots; on "hid them" the dots tuck in under the roofs and come back out. On "went after the families" the farms empty one
by one, each roof dotting a line of people into the walled town; the lines to the fighters go dark. It ends clean (empty
roofs, a full town, fighters alone in the hills) for the RECONCENTRATION term card, which is built separately.
  python ex_farms.py  |  python ex_farms.py --test 1 7 14 16
"""
import sys
from ex_maps import *

NAME = 'farms'
STEM = 'ch03_cuba_s_war'
CLOSE_B = (-78.7, 19.45, -73.9, 21.75)


def bohio(empty=0.0):
    """a palm-thatch farmhouse, its ground centre at 0,0, about 64 px wide; empty -> grey and dark"""
    wall = mix(CREAM, '#7d776c', empty)
    roof = mix('#b98a4e', '#5f5a52', empty)
    roof_d = mix('#8f6534', '#46423b', empty)
    o = (f'<ellipse cx="4" cy="3" rx="38" ry="8" fill="#000" opacity="0.4" filter="url(#soft4)"/>'
         f'<rect x="-22" y="-26" width="44" height="26" fill="{wall}"/>'
         f'<rect x="-6" y="-17" width="12" height="17" fill="{mix("#5a4632", "#1c1a16", empty)}"/>'
         f'<path d="M-34,-22 L0,-58 L34,-22 z" fill="{roof}"/>'
         f'<path d="M0,-58 L34,-22 L10,-22 z" fill="{roof_d}"/>')
    for i in range(5):
        y = -50 + i * 7
        hw = (y + 58) * 34 / 36
        o += f'<line x1="{-hw + 3:.1f}" y1="{y}" x2="{hw - 3:.1f}" y2="{y}" stroke="{roof_d}" stroke-width="2" opacity="0.7"/>'
    return o


def fighter(lit=1.0):
    c = mix('#5f5a52', CORAL, lit)
    return (f'<ellipse cx="3" cy="16" rx="14" ry="4" fill="#000" opacity="0.4" filter="url(#soft4)"/>'
            f'<circle r="15" fill="#0d0c09"/><circle r="11.5" fill="{c}"/><circle cx="-4" cy="-4" r="3.5" fill="#fff" opacity="{0.35 * lit:.2f}"/>')


def town(n_in, tq, flag=True):
    """the walled town (Spain's ochre walls, star-fort corners), centred on 0,0, about 190 px wide, with the people
    who have been moved inside drawn as packed coral dots"""
    o = f'<ellipse cx="8" cy="86" rx="120" ry="18" fill="#000" opacity="0.45" filter="url(#soft4)"/>'
    S_, B_ = 72, 30
    sq = f'M{-S_},{-S_} L{S_},{-S_} L{S_},{S_} L{-S_},{S_} z'
    bast = ''.join(f'M{cx_ - B_},{cy_} L{cx_},{cy_ - B_} L{cx_ + B_},{cy_} L{cx_},{cy_ + B_} z'
                   for cx_ in (-S_, S_) for cy_ in (-S_, S_))
    for dd, fl, st in ((f'translate(6,9)', SPAIN_D, 'none'), ('', SPAIN, '#6e5722')):
        o += f'<g transform="{dd}"><path d="{bast}" fill="{fl}" stroke="{st}" stroke-width="3"/><path d="{sq}" fill="{fl}" stroke="{st}" stroke-width="3"/></g>'
    o += f'<path d="{bast}" fill="{SPAIN}"/>'
    o += f'<rect x="{-S_ + 14}" y="{-S_ + 14}" width="{2 * S_ - 28}" height="{2 * S_ - 28}" fill="#cfc2a6" stroke="#8a6f45" stroke-width="2"/>'
    # roofs inside
    for (x, y) in ((-30, -30), (4, -36), (34, -24), (-36, 0), (36, 4)):
        o += f'<rect x="{x - 11}" y="{y - 6}" width="22" height="14" fill="#a89f8e"/><path d="M{x - 13},{y - 6} L{x},{y - 15} L{x + 13},{y - 6} z" fill="#8a6f45"/>'
    # people moved in
    for i in range(n_in):
        col, row = i % 9, i // 9
        x = -46 + col * 11.5 + (row % 2) * 5
        y = 44 - row * 10
        o += f'<circle cx="{x}" cy="{y}" r="4.6" fill="{CORAL}" stroke="#0d0c09" stroke-width="1.6"/>'
    if flag:
        wv = math.sin(tq * 6) * 3
        o += (f'<rect x="28" y="-96" width="5" height="70" fill="#3a352c"/>'
              f'<path d="M33,-96 Q49,{-100 + wv:.1f} 66,-96 L66,-72 Q49,{-76 + wv:.1f} 33,-72 z" fill="#b5452f"/>'
              f'<path d="M33,-90 Q49,{-94 + wv:.1f} 66,-90 L66,-78 Q49,{-82 + wv:.1f} 33,-78 z" fill="{SPAIN}"/>')
    return o


def build():
    W0 = Words2(STEM)
    a = W0.at("Cuba's fighters had") - 0.35
    slot_end = W0.at('He ordered people') - 0.06
    Wd = Words2(STEM, t0=a)
    T_F, T_SA, T_CS, T_FF = Wd.at('fighters'), Wd.at('Spanish army'), Wd.at('countryside'), Wd.at('Farm families')
    T_FED, T_HID, T_1896 = Wd.at('fed'), Wd.at('hid them'), Wd.at('1896')
    T_WEY, T_FAM = Wd.at('Weyler'), Wd.at('the families')
    T_INTO = Wd.at('into towns')

    m = Carib(b=CLOSE_B, k=560)
    P = lambda lo, la: m.xy(lo, la)
    FAR = {'f1': P(-77.05, 20.98), 'f2': P(-77.1, 20.62), 'f6': P(-76.75, 20.75), 'f3': P(-76.3, 20.9), 'f4': P(-75.9, 20.7),
           'f5': P(-75.45, 20.62)}
    FIG = {'h1': P(-76.95, 20.12), 'h2': P(-76.35, 20.06), 'h3': P(-75.6, 20.12), 'h4': P(-75.15, 20.4)}
    TOWN = P(-76.3, 20.45)
    PAIR = [('f1', 'h1'), ('f2', 'h1'), ('f6', 'h2'), ('f3', 'h3'), ('f4', 'h3'), ('f5', 'h4')]
    ORDER = ['f6', 'f3', 'f4', 'f2', 'f1', 'f5']               # the farms empty one by one, nearest first
    E0, EGAP, EWALK, NPEOP = T_FAM - 0.15, 0.5, 1.35, 5
    ESTART = {f: E0 + i * EGAP for i, f in enumerate(ORDER)}
    t_last = ESTART[ORDER[-1]] + EWALK + 0.12 * (NPEOP - 1)

    R = Reads(NAME)
    R.add('FIGHTERS', T_F + 0.45)
    R.add('SPANISH ARMY', T_SA + 0.3)
    R.add('FARMS', T_FF + 0.3)
    t_food = T_FED + 0.35
    R.add('1896', T_1896 + 0.27)
    R.add('GEN. WEYLER', T_WEY + 0.35)
    end_reads = max(it[1] + read_time(it[0]) for it in R.items)
    DUR = round(max(slot_end - a, t_last + 0.9, end_reads + 0.2), 2)
    T_FOOD_OUT = max(ESTART[ORDER[2]], t_food + read_time('FOOD'))
    R.add('FOOD', t_food, T_FOOD_OUT)

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    fills = hills(m, [(-76.9, 20.06, 9, 0.75, 0.07), (-75.9, 20.08, 5, 0.25, 0.05), (-75.2, 20.45, 6, 0.4, 0.1),
                      (-74.6, 20.3, 4, 0.3, 0.1)], 38, 30, seed=4)
    sheet = sheet_svg(S, m, fills, extra_mountains=False, lettering=False)
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{sheet}</g>')
    S.over.append('<g id="ov"></g>')
    CX, CY = P(-76.2, 20.55)
    cam = Cam([(0, CX - 40, CY - 10, 1.10), (T_CS, CX - 10, CY, 1.18), (T_HID + 1.0, CX, CY + 6, 1.24),
               (T_FAM - 0.4, CX + 6, CY + 8, 1.27), (t_last, CX + 0.3 * (TOWN[0] - CX), CY + 10, 1.33), (DUR, CX + 0.35 * (TOWN[0] - CX), CY + 12, 1.35)])
    D = 0.025                                                # icons float a little above the sheet (parallax)

    def food_line(p0, p1, prog, tq, dark):
        if prog <= 0:
            return ''
        x1, y1 = lerp(p0[0], p1[0], prog), lerp(p0[1], p1[1], prog)
        col = mix(CREAM, '#4a463e', dark)
        op = 1 - 0.55 * dark
        off = -(tq * 46) % 22 if dark < 1 else 0
        return (f'<path d="M{p0[0]:.1f},{p0[1]:.1f} L{x1:.1f},{y1:.1f}" stroke="#0d0c09" stroke-width="8" stroke-linecap="round" opacity="{0.5 * op:.3f}"/>'
                f'<path d="M{p0[0]:.1f},{p0[1]:.1f} L{x1:.1f},{y1:.1f}" stroke="{col}" stroke-width="4" stroke-dasharray="10 12" stroke-dashoffset="{off:.1f}" stroke-linecap="round" opacity="{op:.3f}"/>')

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        o = ''
        sp = {k: cs.p(v, d=D) for k, v in {**FAR, **FIG, 'town': TOWN}.items()}
        # food lines (under the icons): farm -> fighter, marching toward the hills; dark once that farm is emptied
        for i, (f, h) in enumerate(PAIR):
            prog = ease_io((tq - T_FED - 0.08 * i) / 0.55)
            dark = clamp((tq - ESTART[f] - 0.15) / 0.5)
            o += food_line(sp[f], sp[h], prog, tq, dark)
        # the town (the Spanish army)
        ts = qpop(t, T_SA - 0.1, 0.45)
        n_in = 0
        for f in ORDER:
            for j in range(NPEOP):
                if tq >= ESTART[f] + 0.12 * j + EWALK:
                    n_in += 1
        tx, ty = sp['town']
        if ts > 0:
            o += g(tx, ty, ts * 1.1, town(n_in, tq))
            o += place(tx - 10, ty - 138, 'SPANISH ARMY', 30, SPAIN, op=fade(t, T_SA, 0.3))
        # farms
        for i, f in enumerate(['f1', 'f2', 'f6', 'f3', 'f4', 'f5']):
            s = pop(t, T_CS - 0.1 + 0.16 * i, 0.34)
            empty = clamp((tq - ESTART[f] - 0.25) / 0.45)
            x, y = sp[f]
            o += g(x, y, s * 1.35, bohio(empty))
        # fighters: in the hills; on "hid them" they tuck in under a farm roof and come back out
        hide0, hide1 = T_HID - 0.1, T_1896 + 0.5
        for i, h in enumerate(['h1', 'h2', 'h3', 'h4']):
            s = pop(t, T_F + 0.12 * i, 0.34)
            if s <= 0:
                continue
            hx, hy = sp[h]
            fx, fy = sp[[f for f, hh in PAIR if hh == h][-1]]
            u_in = ease_io((tq - hide0 - 0.06 * i) / 0.5)
            u_out = ease_io((tq - hide1 - 0.06 * i) / 0.6)
            u = u_in - u_out
            x, y = lerp(hx, fx, u), lerp(hy, fy - 22, u)
            lit = 1 - 0.55 * clamp((tq - ESTART[ORDER[3]]) / 1.5)
            o += g(x, y, 1.25 * s * (1 - 0.65 * clamp(u * 1.4 - 0.4)), fighter(lit))
        # people walking from each farm into the town, a dotted file
        for f in ORDER:
            t0 = ESTART[f]
            if tq < t0:
                continue
            path = bez(sp[f], (tx, ty + 10), bow=0.12, n=30)
            for j in range(NPEOP):
                u = (tq - t0 - 0.12 * j) / EWALK
                if 0 < u < 1:
                    e = ease_io(u)
                    k = e * (len(path) - 1)
                    i0 = int(k)
                    i1 = min(i0 + 1, len(path) - 1)
                    px = lerp(path[i0][0], path[i1][0], k - i0)
                    py = lerp(path[i0][1], path[i1][1], k - i0) - abs(math.sin(u * 18 + j)) * 3
                    o += f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6.5" fill="{CORAL}" stroke="#0d0c09" stroke-width="2.2"/>'
            # a faint trail of the route
            pr = clamp((tq - t0) / (EWALK + 0.5))
            fadeout = 1 - clamp((tq - t0 - EWALK - 0.6) / 0.6)
            if fadeout > 0:
                o += dotted(path, pr, CORAL, 3, 10, op=0.5 * fadeout, halo=False)
        # labels
        hx, hy = sp['h3']
        o += strip(hx + 40, hy + 100, 'Fighters', 42, (tq - T_F - 0.15) / 0.27, rot=-2)
        fx, fy = sp['f1']
        o += strip(fx - 70, fy - 100, 'Farms', 42, (tq - T_FF) / 0.27, rot=-2)
        if t < T_FOOD_OUT + 0.3:
            ax, ay = sp['f3']
            bx, by = sp['h3']
            op = 1 - fade(t, T_FOOD_OUT, 0.3)
            o += f'<g opacity="{op:.3f}">' + strip((ax + bx) / 2 + 40, (ay + by) / 2 - 30, 'Food', 36, (tq - T_FED - 0.1) / 0.27, rot=2) + '</g>'
        o += strip(1530, 150, '1896', 56, (tq - T_1896) / 0.27, rot=-2.5)
        ws = qpop(t, T_WEY - 0.05, 0.4)
        if ws > 0:
            body, cw, ch = card_label(['GEN. WEYLER'], 30, edge=SPAIN, pad=18)
            o += g(tx, ty + 150, ws, body, rot=-2)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4)}, 'h': {'ov': o}}

    return S, frame, a, slot_end - a, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(2.0, 6.9, 13.8, DUR - 0.5), slot=slot, reads=R)
