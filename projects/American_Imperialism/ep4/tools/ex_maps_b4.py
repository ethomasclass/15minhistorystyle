"""Owner A maps for Ep 4, part 2 (the rest of the map pieces in EXPLAINERS_EP4.md). Same CLI as ex_maps_a4.py, and it
knows every map piece (part 1's too):

  python -X utf8 ex_maps_b4.py <piece> --test 1.0 4.5
  python -X utf8 ex_maps_b4.py <piece> [<piece> ...] | all
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex_maps_a4 as A4
from ex_maps_a4 import *        # noqa: F401,F403
from ex_maps_a4 import timeline, S_, std_frame, P, op_attr


# ================================================================ #8 ex_series_pullback (ch 2)
def b_series_pullback():
    STEM = 'ch02'
    a, b, slot, Wd = timeline(STEM, 'This is the last', 'expression of them?')
    m = world_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('ATLANTIC',))]   # Dec 12: cropped or under a label here
    T_SER, T_Q, T_BET, T_EXP = Wd.at('of a series'), Wd.at('one question'), Wd.at('a betrayal'), Wd.at('an expression')
    fills = (cfill(m, 'us', 0.3) + cfill(m, 'cuba') + cfill(m, 'puerto_rico')
             + ''.join(f'<g id="pac{i}" opacity="0"><path d="{land_in(m, bx)}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1"/></g>'
                       for i, bx in enumerate([(-161, 18.5, -154, 22.6), (144.4, 13.0, 145.2, 13.8), (116.5, 4.4, 127.0, 21.3)])))
    R = Reads('ex_series_pullback')
    R.add('THE LAST EPISODE · PART 4 OF 4', T_SER + 0.3)
    R.add('BETRAYAL', T_BET + 0.1)
    R.add('OR EXPRESSION?', T_EXP + 0.1)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_series_pullback', fills, dur=DUR)
    CU = m.xy(-78, 21)
    MID = m.xy(-112, 4.5)         # the widest the world sheet allows without showing the desk (zoom >= 0.93)
    cam = Cam([(0, CU[0], CU[1], 2.6), (T_SER, CU[0] - 60, CU[1], 2.2), (T_Q + 1.2, MID[0], MID[1], 0.95), (DUR, MID[0] + 6, MID[1], 0.95)], drift=0.4)

    def ov(t, cs):
        tq = step12(t)
        o = strip(150, 210, 'The last episode · part 4 of 4', 50, (tq - T_SER - 0.1) / 0.3)
        for nm, lab, t0 in (('Honolulu', 'HAWAIʻI', T_Q), ('Guam', 'GUAM', T_Q + 0.25), ('Manila', 'THE PHILIPPINES', T_Q + 0.5),
                            ('Havana', 'CUBA', T_SER + 0.3), ('San Juan', 'PUERTO RICO', T_SER + 0.5)):
            x, y = P(m, cs, nm)
            dx, dy, anc = {'Manila': (-14, -26, 'start'), 'San Juan': (-8, 40, 'start')}.get(nm, (0, 40, 'middle'))
            o += dot_pin(x, y, CORAL, 8, fade(t, t0, 0.3)) + place(x + dx, y + dy, lab, 28, CREAM, anc, op=fade(t, t0 + 0.1, 0.3))
        o += strip(960, 900, 'Betrayal', 72, (tq - T_BET + 0.2) / 0.3, anchor='middle', fill=CORAL)
        o += strip(960, 1000, 'or expression?', 72, (tq - T_EXP + 0.2) / 0.3, anchor='middle', fill=TEAL)
        return o

    def attrs(t):
        return {f'pac{i}': op_attr(t, T_Q + 0.25 * i, 0.4, 0, 0.85) for i in range(3)}

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.3, T_Q + 1.4, DUR - 0.2],
                labels=['the Caribbean', 'pull back: the Pacific', 'the question'])


# ================================================================ #11 ex_cuba_90 (ch 3)
def sea_at(m, cam_end, sx, sy, text, size, ls=10):
    """Dec 12: one whole sea name placed where the piece's LAST camera (x, y, zoom) shows it centred at screen (sx, sy);
    size = px on screen there. Replaces the sheet's big lettering, which was cropped at close framings."""
    cx, cy, z = cam_end
    X, Y = cx + (sx - 960) / z, cy + (sy - 540) / z
    return (X / (COSL * m.k) + m.b[0], m.b[3] - Y / m.k, text, round(size / z, 1), round(ls / z, 1))


def b_cuba_90():
    STEM = 'ch03'
    a, b, slot, Wd = timeline(STEM, 'Cuba is an island', 'for three years.')
    m = carib_sheet()
    T_90, T_FL, T_ARMY = Wd.at('ninety miles'), Wd.at('of Florida.'), Wd.at('the American army')
    fills = cfill(m, 'us', 0.3) + cfill(m, 'cuba')
    R = Reads('ex_cuba_90')
    R.add('90 MILES', T_90 + 0.5, key=True)
    R.add('U.S. ARMY IN CHARGE, 1899-1902', T_ARMY + 0.2)
    DUR = fit_dur(R, slot)
    _c = m.xy(-80.6, 23.2)
    m.seas = [sea_at(m, (_c[0] + 10, _c[1] + 6, 2.65), 420, 300, 'GULF  OF  MEXICO', 46)]
    S = S_(m, 'ex_cuba_90', fills, dur=DUR, coast=0.45)
    C0, C1 = m.xy(-80.0, 23.6), m.xy(-80.6, 23.2)
    cam = Cam([(0, C0[0] + 200, C0[1] - 60, 1.4), (T_90, C1[0], C1[1], 2.5), (DUR, C1[0] + 10, C1[1] + 6, 2.65)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        kw, hv = P(m, cs, 'Key West'), P(m, cs, 'Havana')
        o = dot_pin(*kw, TEAL, 9, fade(t, 0.2, 0.3)) + place(kw[0] + 20, kw[1] - 26, 'KEY WEST', 28, CREAM, 'start', fade(t, 0.3, 0.3))
        o += dot_pin(*hv, CORAL, 9, fade(t, 0.2, 0.3)) + place(hv[0] - 10, hv[1] + 44, 'HAVANA', 28, CREAM, 'middle', fade(t, 0.3, 0.3))
        x, y = P(m, cs, (-81.5, 28.0))
        o += place(x, y, 'FLORIDA', 34, INK, op=fade(t, T_FL - 0.2, 0.3), ls=6).replace('stroke="#0d0c09"', 'stroke="#e6dccb"')
        x, y = P(m, cs, (-79.4, 21.9))
        o += place(x, y, 'CUBA', 40, CREAM, op=fade(t, 0.4, 0.3), ls=8)
        u = clamp((t - T_90) / 0.6)
        if u > 0:
            ln, head, _ = line_on([kw, hv], u, TEAL, 6, dash='14 10')
            o += ln
            mx, my = (kw[0] + hv[0]) / 2, (kw[1] + hv[1]) / 2
            o += strip(mx + 40, my + 16, '90 miles', 58, (tq - T_90 - 0.4) / 0.3, safe=False)
        o += strip(150, 980, 'U.S. Army in charge, 1899-1902', 48, (tq - T_ARMY + 0.1) / 0.3, fill=CREAM)
        if t >= T_ARMY + 0.2:
            o += g(1640, 860, pop(t, T_ARMY + 0.2), us_flag(tq, 1.6, 90))
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.4, T_90 + 1.0, DUR - 0.2],
                labels=['Florida, Cuba', '90 miles', 'army in charge'])


# ================================================================ #17 ex_guantanamo (ch 3)
def b_guantanamo():
    STEM = 'ch03'
    a, b, slot, Wd = timeline(STEM, 'Cuba had become one', 'still there today.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('CARIBBEAN', 'ATLANTIC', 'GULF'))]   # Dec 12: cropped at this framing
    T_BASE, T_GB, T_STILL = Wd.at('the American naval'), Wd.at('Guantánamo Bay'), Wd.at('still there')
    fills = cfill(m, 'cuba') + cfill(m, 'haiti', 0.0) + cfill(m, 'us', 0.3)
    R = Reads('ex_guantanamo')
    R.add('GUANTÁNAMO BAY', T_GB + 0.3)
    R.add('U.S. NAVAL BASE', T_BASE + 0.3)
    R.add('STILL THERE', T_STILL + 0.1)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_guantanamo', fills, dur=DUR, coast=0.45)
    photo = S.img(ARC4('ch03_guantanamo_bay_marine_camp_mccalla_1898.jpg'))
    G0 = m.xy(-77.5, 21.0)
    G1 = m.xy(-74.6, 19.8)
    cam = Cam([(0, G0[0], G0[1], 1.8), (T_GB, G1[0], G1[1], 3.2), (DUR, G1[0] + 8, G1[1], 3.4)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        o = ''
        if t >= 0.3:
            body = photo_card(photo, 430, 296, None, None, CORAL, 2.0)
            o += g(470, 790, pop(t, 0.3), body, 2.0)
            o += T(250, 990, 'CAMP McCALLA, GUANTÁNAMO BAY, 1898 · USMC ARCHIVES', 22, 'Plex', '#d9d2c4', 'start', halo='#0d0c09', hw=5, op=fade(t, 0.6, 0.3))
        x, y = P(m, cs, 'Guantanamo')
        o += drop_pin(t, T_GB - 0.1, x, y, TEAL, TEAL_D, 1.1)
        o += tape(x + 40, y + 70, 'Guantánamo Bay', 40, (tq - T_GB - 0.1) / 0.3)
        o += tape(x + 40, y + 140, 'U.S. naval base', 40, (tq - T_BASE) / 0.3, fill=TEAL)
        x2, y2 = P(m, cs, (-76.3, 20.9))
        o += place(x2, y2, 'CUBA', 40, CREAM, op=fade(t, 0.2, 0.3), ls=8)
        o += strip(1180, 940, 'Still there', 76, (tq - T_STILL + 0.2) / 0.3, fill=CORAL)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_GB + 0.8, DUR - 0.2],
                labels=['protectorate', 'the base', 'still there'])


# ================================================================ #18 ex_puerto_rico (ch 3)
def b_puerto_rico():
    STEM = 'ch03'
    a, b, slot, Wd = timeline(STEM, "Puerto Rico, Spain's other", 'vote for president.')
    m = carib_sheet()
    T_KEPT, T_1917 = Wd.at('simply kept.'), Wd.at('Puerto Ricans became')
    fills = cfill(m, 'cuba') + cfill(m, 'puerto_rico', 0.0)
    R = Reads('ex_puerto_rico')
    R.add('PUERTO RICO', 0.6)
    R.add('KEPT', T_KEPT + 0.3)
    C = ['1917: U.S. CITIZENS', 'NO VOTE FOR PRESIDENT']
    R.add(' '.join(C), T_1917 + 0.3)
    DUR = fit_dur(R, slot)
    _c = m.xy(-66.4, 18.6)
    m.seas = [sea_at(m, (_c[0] + 8, _c[1] + 4, 3.6), 520, 930, 'CARIBBEAN  SEA', 50)]
    S = S_(m, 'ex_puerto_rico', fills, dur=DUR, coast=0.45)
    C0, C1 = m.xy(-74.0, 19.6), m.xy(-66.4, 18.6)
    cam = Cam([(0, C0[0], C0[1], 2.0), (0.9, C1[0], C1[1], 3.4), (DUR, C1[0] + 8, C1[1] + 4, 3.6)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        x, y = P(m, cs, (-66.4, 18.0))
        o = place(x, y + 60, 'PUERTO RICO', 40, CREAM, op=fade(t, 0.5, 0.3), ls=6)
        o += tape(x - 80, y + 140, 'Kept', 44, (tq - T_KEPT) / 0.25, fill=CORAL)
        o += card_at(t, T_1917, 1380, 820, C, 44, edge=TEAL)
        return o

    def attrs(t):
        return {'cf_puerto_rico': op_attr(t, 0.4, 0.4)}

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.4, T_KEPT + 0.8, DUR - 0.2],
                labels=['to Puerto Rico', 'kept', '1917'])


# ================================================================ #22 ex_canal_wants (ch 4)
def b_canal_wants():
    STEM = 'ch04'
    a, b, slot, Wd = timeline(STEM, 'Roosevelt wanted a canal', 'in San Francisco.')
    m = americas_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('ATLANTIC', 'PACIFIC'))]   # Dec 12: cropped or under a label here
    T_WHY, T_WAR, T_OR, T_CUBA, T_SF = (Wd.at('had shown everyone'), Wd.at('When the war'), Wd.at('needed the Oregon'),
                                        Wd.at('in Cuba,'), Wd.at('in San Francisco.'))
    fills = cfill(m, 'us', 0.3) + cfill(m, 'cuba')
    R = Reads('ex_canal_wants')
    R.add('ROOSEVELT WANTS A CANAL', 0.5, key=True)
    R.add('USS OREGON', T_OR + 0.4)
    R.add('WAR, 1898', T_CUBA + 0.3)
    R.add('SAN FRANCISCO', T_SF + 0.1)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_canal_wants', fills, dur=DUR)
    CA = m.xy(-82, 12)
    MID = m.xy(-95, 20)
    cam = Cam([(0, CA[0], CA[1], 2.4), (T_WHY, CA[0], CA[1], 2.2), (T_OR, MID[0], MID[1], 1.15), (DUR, MID[0] + 6, MID[1], 1.1)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        o = strip(150, 980, 'Roosevelt wants a canal', 60, (tq - 0.3) / 0.3)
        c1, c2 = P(m, cs, (-81.0, 9.6)), P(m, cs, (-79.3, 8.6))
        u = clamp((t - 0.6) / 0.6)
        if u > 0:
            ln, head, _ = line_on([c1, c2], u, TEAL, 6, dash='4 12')
            o += ln + T(head[0] + 24, head[1] + 14, '?', 64, 'Abril', TEAL, 'start', halo='#0d0c09', hw=8, op=u)
        sf = P(m, cs, 'San Francisco')
        o += dot_pin(*sf, TEAL, 9, fade(t, T_OR, 0.3))
        if t >= T_OR:
            o += g(sf[0] - 130, sf[1] + 10, pop(t, T_OR), battleship(0.9, 1))
            o += tape(sf[0] + 0, sf[1] + 70, 'USS Oregon', 40, (tq - T_OR - 0.1) / 0.3, fill=CREAM)
        o += place(sf[0] - 10, sf[1] - 110, 'SAN FRANCISCO', 30, CREAM, 'middle', fade(t, T_SF - 0.2, 0.3))
        hv = P(m, cs, 'Havana')
        if t >= T_CUBA:
            o += spark(hv[0], hv[1], t - T_CUBA, 22, CORAL) + tape(hv[0] + 50, hv[1] - 30, 'War, 1898', 40, (tq - T_CUBA - 0.1) / 0.3, fill=CORAL)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.9, T_OR + 0.8, DUR - 0.2],
                labels=['a canal?', 'the Oregon', 'SF and Cuba'])


OREGON = ['San Francisco', (-117, 28), (-108, 16), (-92, 6), (-82, -4), 'Callao', (-79, -24), (-76.5, -42), (-75.6, -51.5),
          (-74.6, -52.7), (-72.6, -53.6), 'Punta Arenas', (-69.5, -52.6), (-67.5, -52.2), (-62, -46), (-52, -34), (-41.5, -24.0),
          (-37.5, -14.5), (-34.0, -7.5), (-44, 1), 'Bridgetown', (-66, 20.5), (-74, 24.5), (-79.6, 26.2), 'Jupiter Inlet']


# ================================================================ #23 ex_oregon_route (ch 4)
def b_oregon_route():
    STEM = 'ch04'
    a, b, slot, Wd = timeline(STEM, 'With no shortcut', 'sixty-six days.')
    m = americas_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('ATLANTIC',))]   # Dec 12: cropped or under a label here
    T_ALL, T_TRIP, T_66 = Wd.at('all the way around'), Wd.at('the trip took'), Wd.at('sixty-six days.')
    fills = cfill(m, 'us', 0.3) + cfill(m, 'cuba')
    R = Reads('ex_oregon_route')
    R.add('USS OREGON, MARCH 19 - MAY 24, 1898', 0.4)
    R.add('66 DAYS', T_66 + 0.1)
    DUR = fit_dur(R, slot, 0.3)
    S = S_(m, 'ex_oregon_route', fills, dur=DUR)
    route = route_pts(m, OREGON, 10)
    C0 = m.xy(-82, -6)
    cam = Cam([(0, C0[0], C0[1], 0.66), (DUR, C0[0] + 10, C0[1], 0.68)], drift=1.0)
    T0, T1 = 0.5, T_66 + 0.1

    def ov(t, cs):
        tq = step12(t)
        pts = [cs.p(x, y) for x, y in route]
        u = ease_io(clamp((t - T0) / (T1 - T0)))
        ln, head, ang = line_on(pts, u, TEAL, 7)
        o = ln
        if u > 0:
            o += ship_marker(head[0], head[1], ang, 0.42)
        days = int(round(66 * u))
        if T0 <= t < T_66 - 0.1:                    # the strip takes over from the counter
            o += T(1500, 300, f'DAY {max(1, days)}', 76, 'Abril', CREAM, 'middle', halo='#0d0c09', hw=10)
        o += strip(150, 1000, 'USS Oregon, March 19 - May 24, 1898', 40, (tq - 0.3) / 0.3, fill=CREAM)
        o += strip(1500, 420, '66 days', 64, (tq - T_66 + 0.2) / 0.3, anchor='middle')
        sf, ma = P(m, cs, 'San Francisco'), P(m, cs, 'Punta Arenas')
        o += place(sf[0] - 24, sf[1] + 34, 'SAN FRANCISCO', 26, CREAM, 'end', fade(t, 0.2, 0.3))
        o += place(ma[0] + 90, ma[1] + 2, 'STRAIT OF MAGELLAN', 26, CREAM, 'start', fade(t, T_ALL, 0.3))
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_ALL + 1.0, T_66 + 1.2, DUR - 0.2],
                labels=['SF', 'round the Horn', '66 days', 'end'])


HORN = ['New York', (-66, 33), (-52, 18), (-36, -5), (-38.5, -18), (-47, -30), (-60, -44), (-64.5, -54.5), (-67.3, -57.0),
        (-72, -55.5), (-76.5, -46), (-77, -30), (-81, -12), (-88, 2), (-100, 13), (-113, 23), 'San Francisco']
CANAL = ['New York', (-73, 31), (-74.0, 21.5), (-77.5, 14.0), 'Colon', 'Panama City', (-83, 6.5), (-98, 13), (-113, 23), 'San Francisco']


# ================================================================ #24 ex_route_vs_horn (ch 4)
def b_route_vs_horn():
    STEM = 'ch04'
    # draft 2: no narration (the figures are on the cards only) -> a silent free insert between "sixty-six days." and
    # "The best place to dig"; its length is the cards' reading time
    T_13, T_CAN = 0.9, 3.3
    T_8 = T_CAN + 1.3
    fills = cfill(m := americas_sheet(), 'us', 0.3)
    m.seas = [x for x in m.seas if 'ATLANTIC' not in x[2]]   # Dec 12: under THROUGH PANAMA
    R = Reads('ex_route_vs_horn')
    R.add('NEW YORK → SAN FRANCISCO ABOUT 13,000 MILES', T_13 + 0.2)
    R.add('ALMOST 8,000 MILES SHORTER', T_8 + 0.2)
    DUR = fit_dur(R, 0.0, 0.0)
    a = b = 0.0
    slot = DUR
    S = S_(m, 'ex_route_vs_horn', fills, dur=DUR)
    horn = route_pts(m, HORN, 10)
    can = route_pts(m, CANAL, 10)
    C0 = m.xy(-82, -6)
    cam = Cam([(0, C0[0], C0[1], 0.66), (DUR, C0[0] + 10, C0[1], 0.68)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        hp = [cs.p(x, y) for x, y in horn]
        cp = [cs.p(x, y) for x, y in can]
        fade_long = 1 - 0.7 * clamp((t - T_8) / 0.6)
        ln, head, ang = line_on(hp, ease_io(clamp((t - 0.3) / max(0.5, T_13 + 0.3))), TEAL, 6, op=fade_long, dash='16 10')
        o = ln
        ln2, h2, a2 = line_on(cp, ease_io(clamp((t - T_CAN) / 1.4)), CORAL, 8)
        o += ln2
        ny, sf = P(m, cs, 'New York'), P(m, cs, 'San Francisco')
        o += dot_pin(*ny, TEAL, 9, fade(t, 0.2, 0.3)) + place(ny[0] + 24, ny[1] + 10, 'NEW YORK', 26, CREAM, 'start', fade(t, 0.2, 0.3))
        o += dot_pin(*sf, TEAL, 9, fade(t, 0.2, 0.3)) + place(sf[0] - 24, sf[1] + 34, 'SAN FRANCISCO', 26, CREAM, 'end', fade(t, 0.2, 0.3))
        o += strip(1190, 150, 'New York → San Francisco', 46, (tq - 0.2) / 0.3)
        o += tape(1300, 820, 'About 13,000 miles', 46, (tq - T_13 - 0.2) / 0.3, fill=CREAM)
        pc = P(m, cs, 'Colon')
        o += tape(pc[0] + 50, pc[1] - 40, 'Through Panama', 38, (tq - T_CAN - 0.6) / 0.3, fill=CORAL)
        o += strip(1060, 960, 'Almost 8,000 miles shorter', 58, (tq - T_8 - 0.2) / 0.3, fill=CORAL)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, silent=True, stills=[0.6, T_13 + 1.0, DUR - 0.2],
                labels=['NY to SF', '13,000 miles', '8,000 shorter'])


# ================================================================ #25 ex_panama_colombia (ch 4)
def isthmus_cam(m, t_keys):
    PA = m.xy(-79.6, 8.7)
    return PA


def b_panama_colombia():
    STEM = 'ch04'
    a, b, slot, Wd = timeline(STEM, 'The best place to dig', 'senate said no.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('ATLANTIC', 'PACIFIC', 'CARIBBEAN', 'GULF'))]   # Dec 12: cropped or under a label here
    T_IST, T_SEAS, T_1903, T_TIP, T_10M, T_NO = (Wd.at('an isthmus'), Wd.at('two seas.'), Wd.at('In 1903, Panama'),
                                                 Wd.at('part of Colombia.'), Wd.at('ten million'), Wd.at('senate said no.'))
    T_OFF = Wd.at('The United States offered')
    fills = (cfill(m, 'colombia', 0.0, rid='cf_colombia') + cfill(m, 'panama', 0.0, rid='cf_panama', fill=COUNTRY['colombia']['fill']))
    R = Reads('ex_panama_colombia')
    R.add('PANAMA', 0.5)
    R.add('ISTHMUS a narrow strip of land between two seas', T_IST + 0.6, key=True)
    R.add('PART OF COLOMBIA', T_TIP + 0.4, key=True)
    R.add('$10,000,000 TO RENT A STRIP', T_10M + 0.4)
    HH = ['HAY-HERRÁN TREATY, 1903', 'a canal zone rented from Colombia']
    R.add(' '.join(HH), T_OFF + 0.3)
    R.add('REJECTED AUG 1903', T_NO + 0.2)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_panama_colombia', fills, dur=DUR, coast=0.45)
    PA = m.xy(-79.8, 8.6)
    CO = m.xy(-76.5, 6.5)
    cam = Cam([(0, PA[0], PA[1], 3.6), (T_TIP - 0.3, PA[0], PA[1], 3.4), (T_TIP + 0.6, CO[0], CO[1] - 10, 1.9), (DUR, CO[0] + 6, CO[1] - 10, 1.95)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        x, y = P(m, cs, (-80.3, 8.3))
        o = place(x, y + 10, 'PANAMA', 40, CREAM, op=fade(t, 0.3, 0.3), ls=8)
        cs1, cs2 = P(m, cs, (-80.0, 10.4)), P(m, cs, (-79.6, 7.2))
        o += place(cs1[0], cs1[1], 'CARIBBEAN SEA', 30, BONE, op=fade(t, T_SEAS - 0.4, 0.3), ls=4)
        o += place(cs2[0], cs2[1], 'PACIFIC OCEAN', 30, BONE, op=fade(t, T_SEAS - 0.2, 0.3), ls=4)
        if t >= T_IST:
            u = clamp((t - T_IST) / 0.5)
            a1, a2 = P(m, cs, (-79.7, 9.45)), P(m, cs, (-79.45, 8.85))
            o += f'<path d="M{a1[0]:.1f},{a1[1]:.1f} L{a2[0]:.1f},{a2[1]:.1f}" stroke="{TEAL}" stroke-width="7" stroke-linecap="round" stroke-dasharray="{u * 400:.0f} 999"/>'
            o += term_strip(150, 860, 'Isthmus', 'a narrow strip of land between two seas', clamp((t - T_IST - 0.1) / 0.6) * (1 - clamp((t - T_TIP) / 0.3)))
        o += strip(1250, 220, 'Part of Colombia', 56, (tq - T_TIP - 0.2) / 0.3, fill=CREAM)
        xc, yc = P(m, cs, (-74.3, 5.9))
        o += place(xc, yc, 'COLOMBIA', 40, INK, op=fade(t, T_TIP, 0.3), ls=8).replace('stroke="#0d0c09"', 'stroke="#c9bfae"')
        o += tape(1250, 330, '$10,000,000 to rent a strip', 40, (tq - T_10M) / 0.3, fill=TEAL)
        if t >= T_OFF:
            body, w, h = card_label(HH, 36, family='Inter8')
            o += g(1380, 780, pop(t, T_OFF), body + stamp(10, h / 2 + 62, 'Rejected Aug 1903', 46, t - T_NO), -2)
        return o

    def attrs(t):
        A = {'cf_panama': op_attr(t, T_1903, 0.5, 0, 0.95), 'cf_colombia': op_attr(t, T_TIP - 0.2, 0.5, 0, 0.95)}
        return A

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.5, T_IST + 1.2, T_TIP + 1.2, DUR - 0.2],
                labels=['Panama', 'isthmus', 'part of Colombia', 'rejected'])


def nashville_card():
    return f'<g>{steamer(1.3, "#9c9483")}</g>'


# ================================================================ #26 ex_nashville (ch 4)
def b_nashville():
    STEM = 'ch04'
    a, b, slot, Wd = timeline(STEM, 'That November, leaders', 'waiting offshore.')
    m = carib_sheet()
    T_REB, T_WAR = Wd.at('rebelled against'), Wd.at('an American warship')
    fills = (cfill(m, 'colombia', 0.95) + cfill(m, 'panama', 0.95, fill=COUNTRY['colombia']['fill']))
    R = Reads('ex_nashville')
    R.add('NOV 3, 1903 PANAMA DECLARES INDEPENDENCE', T_REB + 0.4, key=True)
    R.add('USS NASHVILLE, NOV 2', T_WAR + 0.5)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_nashville', fills, dur=DUR, coast=0.45)
    PA = m.xy(-79.7, 8.9)
    cam = Cam([(0, PA[0] - 40, PA[1] + 10, 3.0), (DUR, PA[0], PA[1] - 6, 3.5)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        pc = P(m, cs, 'Panama City')
        cl = P(m, cs, 'Colon')
        o = dot_pin(*pc, CORAL, 9, fade(t, 0.2, 0.3)) + place(pc[0] + 10, pc[1] + 44, 'PANAMA CITY', 26, CREAM, 'start', fade(t, 0.2, 0.3))
        o += dot_pin(*cl, CREAM, 8, fade(t, 0.2, 0.3)) + place(cl[0] - 16, cl[1] - 22, 'COLÓN', 26, CREAM, 'end', fade(t, 0.2, 0.3))
        if t >= T_REB:
            o += spark(pc[0], pc[1], t - T_REB, 26, CORAL)
            o += card_at(t, T_REB + 0.1, 1360, 860, ['NOV 3, 1903', 'PANAMA DECLARES INDEPENDENCE'], 40, edge=CORAL)
        if t >= T_WAR - 0.4:
            u = ease_out(clamp((t - T_WAR + 0.4) / 1.2), 3)
            x = lerp(cl[0] + 420, cl[0] + 90, u)
            y = cl[1] - 60 + 4 * math.sin(t * 2)
            o += g(x, y, 1.0, steamer(1.4, '#bdb6a8'))
            o += tape(x - 60, y - 70, 'USS Nashville, Nov 2', 38, (tq - T_WAR - 0.1) / 0.3, fill=TEAL)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.4, T_REB + 1.0, DUR - 0.2],
                labels=['Panama, Colombian', 'revolt', 'Nashville offshore'])


# ================================================================ #27 ex_panama_splits (ch 4)
def b_panama_splits():
    STEM = 'ch04'
    a, b, slot, Wd = timeline(STEM, 'Three days later', 'from a Frenchman.')
    m = carib_sheet()
    T_ACC, T_TWO, T_TREATY, T_FR = Wd.at('accepted Panama'), Wd.at('Two weeks'), Wd.at('signed a treaty'), Wd.at('from a Frenchman.')
    fills = (cfill(m, 'colombia', 0.95) + cfill(m, 'panama', 0.0, rid='cf_pgrey', fill=COUNTRY['colombia']['fill'])
             + cfill(m, 'panama', 0.0, rid='cf_panama'))
    R = Reads('ex_panama_splits')
    R.add('RECOGNIZED BY THE U.S., NOV 6', T_ACC + 0.4, key=True)
    R.add('NOV 18: THE CANAL TREATY', T_TREATY + 0.3)
    R.add('SIGNED BY A FRENCHMAN', T_FR + 0.1)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_panama_splits', fills, dur=DUR, coast=0.45)
    PA = m.xy(-79.0, 8.4)
    cam = Cam([(0, PA[0], PA[1], 2.6), (DUR, PA[0] + 10, PA[1], 2.9)], drift=1.0)
    bord = [m.xy(*p) for p in [(-77.37, 8.67), (-77.2, 8.5), (-77.35, 7.95), (-77.75, 7.7), (-77.9, 7.22)]]

    def ov(t, cs):
        tq = step12(t)
        pts = [cs.p(x, y) for x, y in bord]
        ln, _, _ = line_on(pts, clamp((t - 0.2) / 0.7), CREAM, 5, dash='10 8')
        o = ln
        x, y = P(m, cs, (-80.3, 8.25))
        o += place(x, y, 'PANAMA', 44, CREAM, op=fade(t, 0.3, 0.3), ls=8)
        xc, yc = P(m, cs, (-75.2, 6.8))
        o += place(xc, yc, 'COLOMBIA', 36, INK, op=fade(t, 0.2, 0.3), ls=8).replace('stroke="#0d0c09"', 'stroke="#c9bfae"')
        o += card_at(t, T_ACC + 0.1, 600, 260, ['RECOGNIZED BY THE U.S.', 'NOV 6, 1903'], 42, edge=TEAL)
        if t >= T_ACC + 0.1:
            o += g(380, 380, pop(t, T_ACC + 0.2), flag('us', 90, 60))
        o += strip(1100, 860, 'Nov 18: the canal treaty', 50, (tq - T_TREATY) / 0.3, fill=CREAM)
        if t >= T_FR:
            o += g(1150, 960, pop(t, T_FR), flag('france', 96, 64))
            o += tape(1235, 984, 'Signed by a Frenchman', 44, (tq - T_FR + 0.1) / 0.3)
        return o

    def attrs(t):
        u = clamp((t - T_ACC) / 0.6)
        return {'cf_pgrey': {'opacity': f'{0.95 * (1 - u):.3f}'}, 'cf_panama': {'opacity': f'{u:.3f}'}}

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_ACC + 1.0, DUR - 0.2],
                labels=['the new border', 'Panama coral, recognized', 'a Frenchman'])


# ================================================================ #35 ex_islands_workers (ch 5)
ISLANDS = [('BARBADOS', 'Bridgetown', 1.0), ('JAMAICA', 'Kingston', 1.0), ('MARTINIQUE', 'Fort-de-France', 0.45),
           ('GUADELOUPE', 'Pointe-a-Pitre', 0.4), ('TRINIDAD', 'Port of Spain', 0.35)]


def b_islands_workers():
    STEM = 'ch05'
    a, b, slot, Wd = timeline(STEM, 'Most of the digging', 'Barbados and Jamaica.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('PACIFIC',))]   # Dec 12: cropped or under a label here
    T_BLACK, T_ISL, T_BAR, T_JAM = Wd.at('Black workers'), Wd.at('Caribbean islands,'), Wd.at('Barbados'), Wd.at('Jamaica.')
    fills = cfill(m, 'panama', 0.9)
    R = Reads('ex_islands_workers')
    R.add('THE CANAL ZONE', 0.4)
    for i, (nm, _, _) in enumerate(ISLANDS):
        R.add(nm, T_ISL + 0.2 + 0.18 * i)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_islands_workers', fills, dur=DUR)
    C0 = m.xy(-71, 13.5)
    cam = Cam([(0, C0[0], C0[1], 1.25), (DUR, C0[0] + 10, C0[1], 1.3)], drift=1.0)
    PZ = m.xy(-79.7, 9.1)
    import random
    rnd = random.Random(4)
    SEEDS = [[rnd.random() for _ in range(40)] for _ in ISLANDS]

    def ov(t, cs):
        tq = step12(t)
        pz = cs.p(*PZ)
        o = dot_pin(*pz, CORAL, 10, fade(t, 0.2, 0.3)) + tape(pz[0] - 40, pz[1] + 70, 'The Canal Zone', 36, (tq - 0.2) / 0.3, fill=CORAL)
        for i, (nm, city, wt) in enumerate(ISLANDS):
            t0 = T_ISL + 0.18 * i
            if nm == 'BARBADOS':
                t0 = min(t0, T_BAR)
            if nm == 'JAMAICA':
                t0 = min(t0, T_JAM)
            ic = P(m, cs, city)
            if t < t0:
                continue
            o += dot_pin(*ic, CREAM, 7)
            path = bez(ic, pz, 0.12 if i % 2 else -0.1, 40)
            n = int(10 + 26 * wt)
            for k in range(n):
                ph = ((t - t0) * 0.35 + SEEDS[i][k % 40] + k / n) % 1.0
                if (t - t0) * 0.35 < k / n * 0.6:
                    continue
                x, y = path[min(40, int(ph * 40))]
                o += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{4.5 if wt > 0.9 else 3.5}" fill="{CREAM}" opacity="0.9"/>'
            o += g(ic[0], ic[1] - 54, pop(t, t0), card_label([nm], 30, family='Inter8')[0], -1.5)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.4, T_ISL + 1.0, DUR - 0.2],
                labels=['the Zone', 'islands', 'Barbados and Jamaica'])


# ================================================================ #39 ex_mahan_chain (ch 5)
def b_mahan_chain():
    STEM = 'ch05'
    a, b, slot, Wd = timeline(STEM, 'With the canal, the chain', 'was finished.')
    m = world_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('ATLANTIC',))]   # Dec 12: cropped or under a label here
    T_CH, T_ADM, T_FIN = Wd.at('the chain'), Wd.at('American admirals'), Wd.at('was finished.')
    fills = cfill(m, 'us', 0.3)
    R = Reads('ex_mahan_chain')
    R.add('THE CHAIN OF NAVAL BASES', T_CH + 0.4, key=True)
    R.add('THE ADMIRAL', T_ADM + 0.3)
    R.add('FINISHED, 1914', T_FIN + 0.1)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_mahan_chain', fills, dur=DUR)
    STONES = [('Manila', 'PHILIPPINES'), ('Guam', 'GUAM'), ('Honolulu', 'HAWAIʻI'), ('San Francisco', None),
              ('Panama City', 'PANAMA CANAL'), ('Guantanamo', 'GUANTÁNAMO'), ('San Juan', 'PUERTO RICO')]
    C0 = m.xy(-112, 6)
    cam = Cam([(0, C0[0], C0[1], 0.96), (DUR, C0[0] + 8, C0[1], 0.97)], drift=0.5)
    n = len(STONES)
    t_st = [0.2 + (max(1.0, T_FIN - 0.6) - 0.2) * i / (n - 1) for i in range(n)]

    def ov(t, cs):
        tq = step12(t)
        pts = [P(m, cs, s[0]) for s in STONES]
        o = ''
        for i in range(n - 1):
            u = clamp((t - t_st[i]) / max(0.2, t_st[i + 1] - t_st[i]))
            if u > 0:
                col = CORAL if STONES[i + 1][0] == 'Panama City' else TEAL
                ln, _, _ = line_on([pts[i], pts[i + 1]], u, col, 6 if col == TEAL else 9)
                o += ln
        for i, (nm, lab) in enumerate(STONES):
            if t >= t_st[i] and lab:
                x, y = pts[i]
                dx, dy, anc = {'Manila': (-10, -34, 'start'), 'Guantanamo': (-14, 46, 'end'), 'San Juan': (16, -30, 'start')}.get(nm, (0, 48, 'middle'))
                o += g(x, y, pop(t, t_st[i]), anchor_icon(TEAL, 1.3)) + place(x + dx, y + dy, lab, 24, CREAM, anc, op=fade(t, t_st[i] + 0.1, 0.3), ls=3)
        o += strip(150, 210, 'The chain of naval bases', 54, (tq - T_CH - 0.1) / 0.3)
        if t >= T_ADM:
            body, w, h = card_label(['THE ADMIRAL'], 36, edge=TEAL)
            o += g(1600, 880, pop(t, T_ADM), body + f'<g transform="translate({-w / 2 - 40},0)">{anchor_icon(INK, 1.6)}</g>', -2)
        o += tape(150, 330, 'Finished, 1914', 44, (tq - T_FIN + 0.2) / 0.3, fill=CORAL)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.5, T_ADM + 0.5, DUR - 0.2],
                labels=['Pacific stones', 'the Admiral', 'canal joins oceans'])


# ================================================================ #42 ex_venezuela (ch 6)
def b_venezuela():
    STEM = 'ch06'
    # draft 2: one sentence, "By 1904, Roosevelt worried that European navies, sent to the Caribbean to collect debts,
    # might decide to stay." The three warship cards (the 1902 blockade) come in on "European navies".
    a, b, slot, Wd = timeline(STEM, 'By 1904, Roosevelt worried', 'decide to stay.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('CARIBBEAN', 'ATLANTIC', 'PACIFIC'))]   # Dec 12: cropped or under a label here
    T_WORRY, T_1902, T_OWE, T_STAY = Wd.at('Roosevelt worried'), Wd.at('European navies,'), Wd.at('collect debts,'), Wd.at('decide to stay.')
    T_BLOCK = T_1902 + 0.9
    fills = cfill(m, 'venezuela', 0.0) + cfill(m, 'us', 0.3)
    R = Reads('ex_venezuela')
    R.add('VENEZUELA', T_1902 + 0.4)
    R.add('BRITAIN', T_1902 + 0.8)
    R.add('GERMANY', T_1902 + 1.0)
    R.add('ITALY', T_1902 + 1.2)
    R.add('VENEZUELA, DEC 1902', T_BLOCK + 0.2)
    R.add('DEBTS TO EUROPEAN BANKS', T_OWE + 0.3)
    R.add('COME TO COLLECT, DECIDE TO STAY?', T_STAY - 0.6)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_venezuela', fills, dur=DUR)
    V0, V1 = m.xy(-72, 14), m.xy(-66.5, 10.0)
    cam = Cam([(0, V0[0], V0[1], 1.3), (T_1902, V1[0], V1[1], 1.75), (DUR, V1[0] + 8, V1[1] + 4, 1.85)], drift=1.0)
    PORTS = ['La Guaira', 'Puerto Cabello', 'Maracaibo']
    POW = [('britain', 'BRITAIN'), ('germany', 'GERMANY'), ('italy', 'ITALY')]

    def ov(t, cs):
        tq = step12(t)
        o = ''
        if T_OWE <= t:                                   # debts: coins drift east, out to Europe's banks
            for k in range(10):
                ph = ((t - T_OWE) * 0.6 + k / 10) % 1
                for cap in ('Caracas', 'Havana', 'Port-au-Prince', 'Managua'):
                    c = P(m, cs, cap)
                    o += f'<circle cx="{c[0] + ph * 900:.1f}" cy="{c[1] - ph * 260:.1f}" r="7" fill="#d9c08a" stroke="#8a6a44" stroke-width="2" opacity="{(1 - ph) * fade(t, T_OWE, 0.3):.3f}"/>'
            o += tape(1790, 220, 'Debts to European banks', 38, (tq - T_OWE) / 0.3, fill=CREAM, anchor='end')
        x, y = P(m, cs, (-66.0, 7.2))
        o += place(x, y, 'VENEZUELA', 44, INK, op=fade(t, T_1902 + 0.2, 0.3), ls=8).replace('stroke="#0d0c09"', 'stroke="#FFC7C0"')
        for i, (key, nm) in enumerate(POW):
            t0 = T_1902 + 0.5 + 0.2 * i
            if t < t0:
                continue
            port = P(m, cs, PORTS[i])
            u = ease_out(clamp((t - t0) / 1.6), 3)
            sx, sy = port[0] + lerp(380 + 120 * i, (230, 40, 20)[i], u), max(250, port[1] - lerp(200, 60, u))
            o += g(sx, sy + 3 * math.sin(t * 2 + i), 1.0, battleship(0.75, -1))
            o += g(sx + 30, sy - 130, pop(t, t0), flag_card(key, nm, POWERS[key]['fill']), -2 + 2 * i)
        o += strip(150, 980, 'Venezuela, Dec 1902', 60, (tq - T_BLOCK) / 0.3, fill=CORAL)
        if t >= T_STAY - 0.6:
            o += g(1640, 620, pop(t, T_STAY - 0.6), anchor_icon(CORAL, 3.0) + T(50, 30, '?', 90, 'Abril', CORAL, 'start', halo='#0d0c09', hw=8))
            o += tape(1790, 480, 'Come to collect, decide to stay?', 38, (tq - T_STAY + 0.5) / 0.3, fill=CREAM, anchor='end')
        return o

    def attrs(t):
        return {'cf_venezuela': op_attr(t, T_1902, 0.4)}

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[T_BLOCK + 0.8, T_OWE + 0.8, DUR - 0.2],
                labels=['navies', 'debts', 'stay?'])


# ================================================================ #44 ex_corollary (ch 6)
def b_corollary():
    STEM = 'ch06'
    a, b, slot, Wd = timeline(STEM, 'A rule that follows', 'America, coming in."')
    m = world_sheet()
    m.seas = [x for x in m.seas if 'INDIAN' in x[2]]           # the Monroe line cut ATLANTIC in two; PACIFIC showed cropped
    T_COR, T_RC, T_KEEP, T_NOW, T_IN = (Wd.at('is a corollary'), Wd.at('the Roosevelt Corollary.'), Wd.at('Europe, keep out.'),
                                        Wd.at('Now it also'), Wd.at('America, coming in.'))
    fills = cfill(m, 'us', 0.35)
    R = Reads('ex_corollary')
    R.add('MONROE DOCTRINE, 1823', 0.3)
    R.add('COROLLARY a rule that follows from another rule', T_COR + 0.6, key=True)
    R.add('+ ROOSEVELT COROLLARY, 1904', T_RC + 0.4, key=True)
    R.add('"EUROPE, KEEP OUT."', T_KEEP + 0.3)
    R.add('"AMERICA, COMING IN."', T_IN + 0.05)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_corollary', fills, dur=DUR)
    C0 = m.xy(-48, 20)
    cam = Cam([(0, C0[0], C0[1], 1.75), (DUR, C0[0] + 10, C0[1] + 4, 1.85)], drift=1.0)
    LINE = [m.xy(-38, 62), m.xy(-38, -20)]

    def ov(t, cs):
        tq = step12(t)
        l0, l1 = cs.p(*LINE[0]), cs.p(*LINE[1])
        o = f'<path d="M{l0[0]:.1f},{l0[1]:.1f} L{l1[0]:.1f},{l1[1]:.1f}" stroke="{CREAM}" stroke-width="6" stroke-dasharray="20 12" opacity="0.85"/>'
        o += place(l0[0] + 170, 450, 'EUROPE', 34, CREAM, 'middle', 1.0, ls=8)
        o += place(l0[0] - 280, 450, 'THE AMERICAS', 40, CREAM, 'middle', 1.0, ls=8)
        # the arrow: points east (keep out) until "coming in", then swings to point south-west into the Caribbean
        u = ease_io(clamp((t - T_IN + 0.15) / 0.5))
        ang = lerp(0, 158, u)
        ax, ay = l0[0], 600
        arrow = (f'<g transform="translate({ax:.1f},{ay}) rotate({ang:.1f})">'
                 f'<path d="M-10,-16 L150,-16 L150,-44 L220,0 L150,44 L150,16 L-10,16 z" fill="#000" opacity="0.45" transform="translate(6,8)"/>'
                 f'<path d="M-10,-16 L150,-16 L150,-44 L220,0 L150,44 L150,16 L-10,16 z" fill="{TEAL if u > 0.5 else CREAM}" stroke="#0d0c09" stroke-width="3"/></g>')
        o += arrow
        body, w, h = card_label(['MONROE DOCTRINE, 1823'], 40, edge=CORAL)
        o += g(560, 190, pop(t, 0.2), body, -1.5)
        if t >= T_RC:
            body2, w2, h2 = card_label(['+ ROOSEVELT COROLLARY, 1904'], 36, fill='#f2e6c9', edge=TEAL)
            o += g(600, 290, pop(t, T_RC), body2 + f'<rect x="{-w2 / 2 + 30}" y="{-h2 / 2 - 20}" width="16" height="44" rx="4" fill="#9c9483"/>', 1.5)
        o += term_strip(150, 860, 'Corollary', 'a rule that follows from another rule', clamp((t - T_COR - 0.1) / 0.6) if t < T_KEEP else 0)
        if t >= T_KEEP:
            q = '"Europe, keep out."' if t < T_IN else '"America, coming in."'
            o += strip(960, 960, q, 70, 1.0 if t >= T_IN else (tq - T_KEEP) / 0.3, anchor='middle', fill=CREAM if t < T_IN else TEAL)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_COR + 1.2, T_KEEP + 0.6, DUR - 0.2],
                labels=['Monroe line', 'corollary', 'keep out', 'coming in'])


FLEET_A = ['Hampton Roads', (-68, 30), (-60, 17), 'Port of Spain', (-48, 4), (-36, -6), 'Rio', (-52, -36), (-66.5, -51.5),
           (-68.4, -52.4), 'Punta Arenas', (-72.6, -53.6), (-75.2, -51.5), (-76.5, -40), 'Callao', (-90, 2), (-106, 16),
           'Magdalena Bay', (-119, 31), 'San Francisco', (-140, 28), 'Honolulu', (-170, -10), (174.76, -36.85), (160, -34),
           (151.21, -33.87), (144.96, -38.6), (130, -38), (117.88, -35.4), (112, -25), (116, -5), (120.0, 12), (120.98, 14.6),
           (125, 22), (139.64, 35.0), (128, 26), (120.98, 14.6), (117, 9), (104.2, 1.4), (100, 3.4), (-264.9, 5.6)]
FLEET_B = [(-265.0, 5.6), (92, 6.2), 'Colombo', (65, 13), (52, 13), (43, 12.5), (37, 21), 'Suez', 'Port Said', (20, 34),
           (5, 37.5), 'Gibraltar', (-20, 36), (-50, 36), 'Hampton Roads']


# ================================================================ #47 ex_fleet_route (ch 6)
def b_fleet_route():
    STEM = 'ch06'
    # draft 2: "To reach the Pacific, the fleet had to go all the way around South America, just like the Oregon. [beat]
    # There was still no canal." The route reaches Magellan on "around South America", San Francisco on "like the
    # Oregon", and finishes the globe (Japan a card on the route) under "There was still no canal".
    a, b, slot, Wd = timeline(STEM, 'To reach the Pacific', 'still no canal.')
    m = world_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('ATLANTIC',))]   # Dec 12: cropped or under a label here
    T_SA, T_OR, T_NO = Wd.at('around South America,'), Wd.at('just like the Oregon.'), Wd.at('still no canal.')
    fills = cfill(m, 'us', 0.35)
    R = Reads('ex_fleet_route')
    R.add('THE GREAT WHITE FLEET, DEC 1907 - FEB 1909', 0.3)
    R.add('STILL NO CANAL', T_NO + 0.1)
    rA = route_pts(m, FLEET_A, 8)
    # FLEET_B starts at the sheet's seam: the -265 point wraps to the right edge (95E); keep both halves on screen
    rB = route_pts(m, FLEET_B[1:], 8)
    rB = [m.xy(95.0, 5.6)] + rB
    LA = sum(math.dist(p, q) for p, q in zip(rA, rA[1:]))
    LB = sum(math.dist(p, q) for p, q in zip(rB, rB[1:]))
    fA = LA / (LA + LB)

    def frac_at(name):
        q = m.xy(*PL4[name])
        i = min(range(len(rA)), key=lambda j: math.dist(rA[j], q))
        return sum(math.dist(p, r) for p, r in zip(rA[:i], rA[1:i + 1])) / (LA + LB)
    U_MAG, U_SF, U_JAP = frac_at('Punta Arenas'), frac_at('San Francisco'), frac_at('Yokohama')
    UK = [(0.3, 0.0), (T_SA + 0.6, U_MAG), (T_OR + 0.4, U_SF), (T_NO + 0.9, 1.0)]

    def u_at(t):
        if t <= UK[0][0]:
            return 0.0
        for (t0, u0), (t1, u1) in zip(UK, UK[1:]):
            if t <= t1:
                return lerp(u0, u1, ease_io((t - t0) / (t1 - t0)) if (t0, u0) == UK[0] else (t - t0) / (t1 - t0))
        return 1.0
    T_JAP = UK[2][0] + (U_JAP - U_SF) / (1.0 - U_SF) * (UK[3][0] - UK[2][0])
    R.add('JAPAN', T_JAP + 0.1)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_fleet_route', fills, dur=DUR)
    # the sheet fills the frame at 0.94; the camera starts on the Americas and eases west as the fleet crosses the Pacific
    C0, C1 = m.xy(-66, 4.5), m.xy(-100, 4.5)
    cam = Cam([(0, C0[0], C0[1], 0.94), (UK[2][0], C0[0], C0[1], 0.94), (T_JAP + 0.3, C1[0], C1[1], 0.94), (DUR, C1[0] + 4, C1[1], 0.945)], drift=0.4)

    def ov(t, cs):
        tq = step12(t)
        u = u_at(t)
        pa = [cs.p(x, y) for x, y in rA]
        pb = [cs.p(x, y) for x, y in rB]
        o = ''
        lnA, hA, aA = line_on(pa, u / fA, CREAM, 5)
        o += lnA
        head, ang = hA, aA
        if u > fA:
            lnB, hB, aB = line_on(pb, (u - fA) / (1 - fA), CREAM, 5)
            o += lnB
            head, ang = hB, aB
        if 0 < u < 1:
            o += f'<g transform="translate({head[0]:.1f},{head[1] - 4:.1f})">{battleship(0.32, 1 if math.cos(ang) >= 0 else -1)}</g>'
        for nm, lab, t0 in (('Hampton Roads', 'HAMPTON ROADS', 0.3), ('Yokohama', 'JAPAN', T_JAP), ('Punta Arenas', 'STRAIT OF MAGELLAN', T_SA)):
            x, y = P(m, cs, nm)
            o += dot_pin(x, y, TEAL if nm == 'Hampton Roads' else CORAL, 7, fade(t, t0, 0.3))
            o += place(x, y + 36, lab, 22, CREAM, op=fade(t, t0 + 0.1, 0.3), ls=2)
            if nm == 'Yokohama' and t >= T_JAP:
                o += ring(x, y, ((tq - T_JAP) % 1.2) / 1.2, 10, 60, CORAL, 4)
        o += strip(150, 140, 'The Great White Fleet, Dec 1907 - Feb 1909', 40, (tq - 0.2) / 0.3)
        if t >= T_NO:
            pa_ = P(m, cs, (-79.7, 9.1))
            o += g(pa_[0], pa_[1], pop(t, T_NO), f'<circle r="26" fill="none" stroke="{CORAL}" stroke-width="5"/><path d="M-18,18 L18,-18" stroke="{CORAL}" stroke-width="5"/>')
            o += strip(1400, 960, 'Still no canal', 60, (tq - T_NO - 0.1) / 0.3, fill=CORAL)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.5, T_SA + 0.7, T_JAP + 0.3, DUR - 0.2],
                labels=['Hampton Roads', 'round South America', 'Japan', 'still no canal'])


# ================================================================ #51 ex_dollars_flow (ch 7)
def b_dollars_flow():
    STEM = 'ch07'
    a, b, slot, Wd = timeline(STEM, 'Taft thought money', 'pay their debts.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if 'PACIFIC' not in x[2]]     # it sat cropped on the bottom edge at this framing
    T_IF, T_INV, T_GROW, T_BUILD, T_RAIL, T_PORT, T_INF = (
        Wd.at('American banks would'), Wd.at('called investment.'), Wd.at('grow steadier'), Wd.at('It would build'),
        Wd.at('railroads and'), Wd.at('and ports,'), Wd.at('the infrastructure an'))
    T_BANK = T_GROW            # the bank icon lands on "grow steadier and pay their debts"
    fills = cfill(m, 'us', 0.3)
    R = Reads('ex_dollars_flow')
    R.add('MONEY, NOT WARSHIPS', 0.4)
    R.add('INVESTMENT money sent abroad to earn more', T_INV + 0.6, key=True)
    R.add('INFRASTRUCTURE the things an economy runs on', T_INF + 0.6, key=True)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_dollars_flow', fills, dur=DUR)
    DEST = [('Managua', 'rail'), ('Tegucigalpa', 'crane'), ('Port-au-Prince', 'bank'), ('Santo Domingo', 'crane'), ('Havana', 'rail')]
    C0 = m.xy(-80, 26.0)          # Dec 7: pulled back so the New York banks are in frame with the capitals
    cam = Cam([(0, C0[0], C0[1], 0.74), (DUR, C0[0] + 6, C0[1] + 2, 0.75)], drift=0.6)
    TIME_ICON = {'rail': T_RAIL, 'crane': T_PORT, 'bank': T_BANK}

    def icon(kind, k=1.0):
        if kind == 'rail':
            return (f'<g transform="scale({k})"><rect x="-30" y="-6" width="60" height="6" fill="{CREAM}"/><rect x="-30" y="8" width="60" height="6" fill="{CREAM}"/>'
                    + ''.join(f'<rect x="{-26 + i * 13}" y="-12" width="5" height="32" fill="#8a6a44"/>' for i in range(5)) + '</g>')
        if kind == 'crane':
            return (f'<g transform="scale({k})" stroke="{CREAM}" stroke-width="5" fill="none" stroke-linecap="round">'
                    f'<path d="M-14,22 V-26 L30,-26 M-14,-14 L8,-26 M24,-26 V0"/><rect x="16" y="0" width="16" height="12" fill="{CREAM}"/></g>')
        return (f'<g transform="scale({k})"><path d="M-30,-8 L0,-28 L30,-8 z" fill="{CREAM}"/>'
                + ''.join(f'<rect x="{-24 + i * 14}" y="-4" width="7" height="22" fill="{CREAM}"/>' for i in range(4))
                + f'<rect x="-32" y="18" width="64" height="6" fill="{CREAM}"/></g>')

    def ov(t, cs):
        tq = step12(t)
        ny = P(m, cs, 'New York')
        o = dot_pin(*ny, TEAL, 9, fade(t, 0.2, 0.3)) + place(ny[0] + 24, ny[1] + 34, 'NEW YORK BANKS', 26, CREAM, 'start', fade(t, 0.2, 0.3))
        o += strip(150, 140, 'Money, not warships', 50, (tq - 0.3) / 0.3)
        for i, (cap, kind) in enumerate(DEST):
            c = P(m, cs, cap)
            path = bez(ny, c, 0.14 * (1 if i % 2 else -1), 40)
            t0 = T_IF + 0.25 * i
            for k in range(3):
                tk = t0 + k * 0.7
                u = clamp((t - tk) / 1.4)
                if 0 < u < 1:
                    x, y = path[min(40, int(ease_io(u) * 40))]
                    o += g(x, y, 1.0, dollar_card(1.5), 8 * math.sin(tk * 3))
            if t >= t0 + 1.4:
                o += dot_pin(*c, CORAL, 7)
            ti = TIME_ICON[kind]
            if t >= ti:
                o += g(c[0] + 34, c[1] - 56, pop(t, ti), icon(kind, 1.4))
        if T_INV <= t < T_BUILD:
            o += term_strip(1150, 505, 'Investment', 'money sent abroad to earn more', clamp((t - T_INV - 0.1) / 0.6))
        if t >= T_INF:
            o += term_strip(1150, 505, 'Infrastructure', 'the things an economy runs on', clamp((t - T_INF - 0.1) / 0.6))
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[T_IF + 1.0, T_INV + 1.2, T_BANK + 0.6, DUR - 0.2],
                labels=['dollars fly', 'investment', 'rail, port, bank', 'infrastructure'])


# ================================================================ #53 ex_nicaragua (ch 7)
def b_nicaragua():
    STEM = 'ch07'
    a, b, slot, Wd = timeline(STEM, 'Nicaragua, in Central America', 'loans were repaid.')
    m = carib_sheet()
    T_TEST, T_1909, T_ZEL, T_NY, T_AM = (Wd.at('was the test.'), Wd.at('In 1909,'), Wd.at('forced out its') - 0.2,
                                         Wd.at('New York bankers'), Wd.at('an American took'))
    T_RES = T_ZEL + 0.8
    fills = (cfill(m, 'nicaragua', 0.0) + region(m, 'hond', HONDURAS, '#d8cdb9', None, 1.0) + region(m, 'cr', COSTA_RICA, '#d8cdb9', None, 1.0))
    R = Reads('ex_nicaragua')
    R.add('NICARAGUA', 0.4)
    R.add('HONDURAS', 0.5)
    R.add('COSTA RICA', 0.6)
    R.add('THE OTHER CANAL ROUTE', T_TEST - 0.2)
    R.add('JOSÉ SANTOS ZELAYA', T_ZEL + 0.6)
    R.add('FORCED OUT, 1909', T_RES + 0.3)
    R.add('LOAN: BROWN BROTHERS & CO., NEW YORK', T_NY + 0.4)
    R.add('CUSTOMS COLLECTED BY AN AMERICAN', T_AM + 0.5, key=True)
    DUR = fit_dur(R, slot)
    _c = m.xy(-85.2, 12.6)
    _c = (_c[0] + 20, _c[1], 2.75)
    m.seas = [sea_at(m, _c, 1490, 210, 'CARIBBEAN  SEA', 48), sea_at(m, _c, 440, 900, 'PACIFIC  OCEAN', 48)]
    S = S_(m, 'ex_nicaragua', fills, dur=DUR, coast=0.45)
    lake = f'<path d="{smooth_path([m.xy(*p) for p in LAKE_NICARAGUA])}" fill="{SEA}" stroke="{LAND_S}" stroke-width="2"/>'
    S.world[-1] = S.world[-1].replace('<g id="wmarks"></g>', f'<g id="lake">{lake}</g><g id="wmarks"></g>')
    N0 = m.xy(-85.2, 12.6)
    cam = Cam([(0, N0[0] - 60, N0[1], 2.4), (DUR, N0[0] + 20, N0[1], 2.75)], drift=1.0)
    ROUTE = [(-83.7, 10.95), (-84.6, 11.05), (-85.1, 11.4), (-85.7, 11.4), (-85.9, 11.25)]

    def ov(t, cs):
        tq = step12(t)
        x, y = P(m, cs, (-85.1, 13.1))
        o = place(x, y, 'NICARAGUA', 40, INK, op=fade(t, 0.3, 0.3), ls=6).replace('stroke="#0d0c09"', 'stroke="#FF9C92"')
        hx, hy = P(m, cs, (-86.8, 14.6))
        o += place(hx, hy, 'HONDURAS', 30, INK, op=fade(t, 0.4, 0.3), ls=4).replace('stroke="#0d0c09"', 'stroke="#d8cdb9"')
        cx_, cy_ = P(m, cs, (-84.25, 10.15))
        o += place(cx_, cy_, 'COSTA RICA', 30, INK, op=fade(t, 0.5, 0.3), ls=4).replace('stroke="#0d0c09"', 'stroke="#d8cdb9"')
        pts = [P(m, cs, p) for p in ROUTE]
        ln, _, _ = line_on(pts, clamp((t - T_TEST + 0.4) / 0.8), TEAL, 5, dash='10 8', op=1 - 0.6 * clamp((t - T_ZEL) / 0.5))
        o += ln
        o += tape(1180, 960, 'The other canal route', 38, (tq - T_TEST + 0.3) / 0.3, fill=CREAM) if t < T_ZEL + 0.3 else ''
        mg = P(m, cs, 'Managua')
        o += dot_pin(*mg, CORAL, 8, fade(t, T_1909, 0.3)) + place(mg[0] - 16, mg[1] + 40, 'MANAGUA', 24, CREAM, 'end', fade(t, T_1909, 0.3))
        o += bubble(S, 'zelaya', 'José Santos Zelaya', 300, 340, 100, t - T_ZEL)
        if t >= T_RES:
            o += stamp(330, 500, 'Forced out, 1909', 40, t - T_RES, CORAL_D, -8)
        if t >= T_NY:
            body, w, h = card_label(['LOAN', 'BROWN BROTHERS & CO., NEW YORK'], 32, edge=TEAL)
            o += g(1500, 400, pop(t, T_NY), body + (stamp(0, 110, 'Customs collected by an American', 30, t - T_AM, TEAL_D, -4) if t >= T_AM else ''), 1.5)
        return o

    def attrs(t):
        return {'cf_nicaragua': op_attr(t, 0.2, 0.4)}

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_ZEL + 0.8, T_AM + 0.8, DUR - 0.2],
                labels=['Nicaragua', 'Zelaya', 'customs', 'end'])


# ================================================================ #59 ex_mexico_huerta (ch 8)
def b_mexico_huerta():
    STEM = 'ch08'
    a, b, slot, Wd = timeline(STEM, 'Mexico, the country', 'was murdered.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('GULF', 'CARIBBEAN', 'PACIFIC', 'ATLANTIC'))]   # Dec 12: cropped or under a label here
    T_REV, T_FEB, T_HU, T_OUT = Wd.at('middle of a revolution.'), Wd.at('In 1913, a'), Wd.at('Victoriano Huerta'), Wd.at('took power by')
    T_COUP = Wd.at('called a coup,')
    fills = cfill(m, 'mexico', 0.0) + cfill(m, 'us', 0.3)
    R = Reads('ex_mexico_huerta')
    R.add('MEXICO', 0.4)
    R.add('REVOLUTION, 1910-1920', T_REV + 0.3)
    R.add('VICTORIANO HUERTA', T_HU + 0.6)
    R.add('TOOK POWER, FEB 1913', T_OUT + 0.3, key=True)
    R.add('COUP taking power by force', T_COUP + 0.5, key=True)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_mexico_huerta', fills, dur=DUR)
    M0 = m.xy(-100, 25)
    cam = Cam([(0, M0[0] + 80, M0[1], 1.15), (DUR, M0[0] + 100, M0[1] + 6, 1.22)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        x, y = P(m, cs, (-102, 23.5))
        o = place(x, y, 'MEXICO', 52, INK, op=fade(t, 0.3, 0.3), ls=10).replace('stroke="#0d0c09"', 'stroke="#FFC7C0"')
        ux, uy = P(m, cs, (-98, 36))
        o += place(ux, uy, 'UNITED STATES', 36, INK, op=fade(t, 0.3, 0.3), ls=6).replace('stroke="#0d0c09"', 'stroke="#a9dccf"')
        mc = P(m, cs, 'Mexico City')
        o += dot_pin(*mc, CORAL, 9, fade(t, T_FEB, 0.3)) + place(mc[0] + 16, mc[1] + 40, 'MEXICO CITY', 26, CREAM, 'start', fade(t, T_FEB, 0.3))
        if t < T_COUP:
            o += strip(150, 980, 'Revolution, 1910-1920', 48, (tq - T_REV) / 0.3, fill=CREAM)
        o += term_strip(150, 880, 'Coup', 'taking power by force', clamp((t - T_COUP - 0.1) / 0.6))
        o += bubble(S, 'huerta', 'Victoriano Huerta', 1440, 360, 110, t - T_HU, side='left')
        o += strip(1180, 600, 'Took power, Feb 1913', 50, (tq - T_OUT) / 0.3, fill=CORAL)
        return o

    def attrs(t):
        return {'cf_mexico': op_attr(t, 0.2, 0.4)}

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_HU + 0.8, DUR - 0.2],
                labels=['Mexico', 'Huerta', 'took power'])


# ================================================================ #62 ex_tampico_veracruz (ch 8)
def b_tampico_veracruz():
    STEM = 'ch08'
    a, b, slot, Wd = timeline(STEM, 'In April of 1914', 'about to land.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if not any(q in x[2] for q in ('GULF', 'CARIBBEAN', 'PACIFIC'))]   # Dec 12: cropped at this framing
    T_ARR, T_LET, T_SEIZE, T_GER = (Wd.at('a few American sailors'), Wd.at('briefly arrested') + 0.5, Wd.at('to seize the port'),
                                    Wd.at('shipload of guns'))
    fills = cfill(m, 'mexico', 0.9, fill=CORAL_LL) + cfill(m, 'us', 0.3)
    R = Reads('ex_tampico_veracruz')
    TC = ['TAMPICO, APRIL 9, 1914', 'U.S. SAILORS ARRESTED']
    R.add(' '.join(TC), T_ARR + 0.4)
    R.add('RELEASED, WITH AN APOLOGY', T_LET + 0.3)
    R.add('VERACRUZ', T_SEIZE + 0.6)
    R.add('GERMAN GUNS FOR HUERTA', T_GER + 0.4)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_tampico_veracruz', fills, dur=DUR, coast=0.45)
    G0, G1 = m.xy(-97.6, 22.6), m.xy(-96.5, 20.2)
    cam = Cam([(0, G0[0], G0[1], 3.0), (T_SEIZE - 0.2, G0[0], G0[1], 3.0), (T_SEIZE + 1.0, G1[0], G1[1], 3.0), (DUR, G1[0] + 6, G1[1], 3.2)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        tp, vc = P(m, cs, 'Tampico'), P(m, cs, 'Veracruz')
        o = drop_pin(t, 0.2, tp[0], tp[1], CORAL, CORAL_D, 1.0) + place(tp[0] - 30, tp[1] + 40, 'TAMPICO', 30, CREAM, 'end', fade(t, 0.3, 0.3))
        o += card_at(t, T_ARR, 1340, 230, TC, 38, edge=CORAL, t_out=max(T_SEIZE + 0.6, T_ARR + 3.6))
        if T_LET <= t < max(T_SEIZE + 0.6, T_LET + 2.9):
            o += tape(1080, 380, 'Released, with an apology', 40, (tq - T_LET) / 0.3, fill=CREAM)
        if t >= T_SEIZE:
            u = clamp((t - T_SEIZE) / 1.0)
            ln, head, _ = line_on([(tp[0] + 60, tp[1] - 20), (tp[0] + 160, (tp[1] + vc[1]) / 2), (vc[0] + 60, vc[1] - 10)], u, TEAL, 8)
            o += ln
            o += drop_pin(t, T_SEIZE + 0.6, vc[0], vc[1], TEAL, TEAL_D, 1.1) + tape(vc[0] - 300, vc[1] + 80, 'Veracruz', 44, (tq - T_SEIZE - 0.7) / 0.3)
        if t >= T_GER:
            u = ease_out(clamp((t - T_GER) / 1.4), 3)
            x = lerp(vc[0] + 500, vc[0] + 170, u)
            o += g(x, vc[1] - 30 + 3 * math.sin(t * 2), 1.0, steamer(1.3, '#9a948a'))
            o += g(x + 20, vc[1] - 120, pop(t, T_GER), flag('germany', 60, 40))
            o += tape(x - 150, vc[1] + 40, 'German guns for Huerta', 38, (tq - T_GER - 0.1) / 0.3, fill=CREAM)
        return o

    frame = std_frame(cam, m, ov)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[T_ARR + 0.8, T_LET + 0.8, T_SEIZE + 1.2, DUR - 0.2],
                labels=['arrested', 'released', 'Veracruz', 'German guns'])


# ================================================================ #65 ex_every_pin, the occupations timeline map (ch 8)
OCC = [  # key, label, pin place, timeline start, end, the narration words that light it
    ('mexico', 'VERACRUZ', 'Veracruz', 1914.3, 1914.9, 'into Mexico twice.'),
    ('mexico', 'PERSHING', 'Chihuahua', 1916.2, 1917.1, 'Mexico twice.'),
    ('haiti', 'HAITI', 'Port-au-Prince', 1915.55, 1934.6, 'control of Haiti'),
    ('dominican', 'DOMINICAN REP.', 'Santo Domingo', 1916.4, 1924.6, 'the Dominican Republic,'),
    ('cuba', 'CUBA', (-75.8, 20.2), 1917.2, 1922.1, 'back into Cuba'),
    ('nicaragua', 'NICARAGUA', 'Managua', 1912.6, 1933.0, 'them in Nicaragua.'),
]


def b_every_pin():
    STEM = 'ch08'
    a, b, slot, Wd = timeline(STEM, "If you're keeping count", 'in Nicaragua.')
    m = carib_sheet()
    m.seas = [x for x in m.seas if 'PACIFIC' not in x[2] and 'ATLANTIC' not in x[2]]   # Dec 12: both sat cropped
    T_PRES = Wd.at('the president')
    TL = {i: Wd.at(o[5]) for i, o in enumerate(OCC)}
    TL[1] = TL[0] + 0.5
    fills = ''.join(cfill(m, k, 0.0, rid=f'oc_{k}') for k in ('mexico', 'haiti', 'dominican', 'cuba', 'nicaragua')) + cfill(m, 'us', 0.3)
    R = Reads('ex_every_pin')
    R.add('"NOT ONE MORE FOOT"', T_PRES + 0.3)
    for i, o in enumerate(OCC):
        R.add(f'{o[1]} {int(o[3])}', TL[i] + 0.3)
    DUR = fit_dur(R, slot, 0.8)
    S = S_(m, 'ex_every_pin', fills, dur=DUR)
    C0 = m.xy(-88.0, 15.5)
    C0 = (C0[0], C0[1] - 55)            # Dec 12: the Chihuahua pin clear of the top edge
    cam = Cam([(0, C0[0], C0[1], 0.75), (DUR, C0[0] + 8, C0[1], 0.77)], drift=0.8)
    X0, X1, Y0 = 300, 1760, 742          # the timeline panel: 1910 .. 1935

    def yx(yr):
        return X0 + (yr - 1910) / 25 * (X1 - X0)

    def ov(t, cs):
        tq = step12(t)
        o = strip(1190, 170, '"Not one more foot"', 50, (tq - T_PRES) / 0.3, fill=CREAM)
        # the timeline panel
        pan = clamp((t - 0.2) / 0.4)
        o += (f'<g opacity="{pan:.3f}"><rect x="120" y="{Y0 - 40}" width="1700" height="316" rx="10" fill="#0d0c09" opacity="0.95"/>'
              f'<line x1="{X0}" y1="{Y0 + 230}" x2="{X1}" y2="{Y0 + 230}" stroke="{BONE}" stroke-width="2" opacity="0.6"/>')
        for yr in range(1910, 1936, 5):
            o += (f'<line x1="{yx(yr):.1f}" y1="{Y0 - 20}" x2="{yx(yr):.1f}" y2="{Y0 + 236}" stroke="{BONE}" stroke-width="1.5" opacity="0.25"/>'
                  + T(yx(yr), Y0 + 264, str(yr), 28, 'Plex', BONE, 'middle'))
        x13, x21 = yx(1913.2), yx(1921.2)
        o += f'<rect x="{x13:.1f}" y="{Y0 - 30}" width="{x21 - x13:.1f}" height="260" fill="{TEAL}" opacity="0.10"/>' + T(x13 + 8, Y0 - 6, 'WILSON', 24, 'Plex', TEAL, 'start', ls=3)
        o += '</g>'
        for i, (key, lab, place_, y0, y1, _) in enumerate(OCC):
            t0 = TL[i]
            row = Y0 + 20 + i * 36
            if t >= t0:
                u = ease_out(clamp((t - t0) / 0.8), 3)
                xa, xb = yx(y0), yx(y0) + (yx(y1) - yx(y0)) * u
                col = COUNTRY[key]['fill']
                o += f'<rect x="{xa:.1f}" y="{row}" width="{max(8, xb - xa):.1f}" height="24" rx="4" fill="{col}" stroke="#0d0c09" stroke-width="1.5"/>'
                yrs = f'{int(y0)}' if int(y1) == int(y0) else f'{int(y0)}-{str(int(y1))[2:]}'
                o += T(xa - 12, row + 21, f'{lab} {yrs}', 24, 'Plex', CREAM, 'end', op=clamp((t - t0) / 0.3))
                x, y = P(m, cs, place_)
                o += drop_pin(t, t0, x, y, col, COUNTRY[key]['edge'], 0.9)
        return o

    def attrs(t):
        A = {}
        for k in ('mexico', 'haiti', 'dominican', 'cuba', 'nicaragua'):
            t0 = min(TL[i] for i, o in enumerate(OCC) if o[0] == k)
            A[f'oc_{k}'] = op_attr(t, t0, 0.4)
        return A

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, TL[2] + 0.6, TL[4] + 0.6, DUR - 0.2],
                labels=['not one more foot', 'Haiti', 'Cuba', 'all six'])


# ================================================================ #68 ex_hispaniola (ch 9)
def b_hispaniola():
    STEM = 'ch09'
    a, b, slot, Wd = timeline(STEM, 'Haiti is the second-oldest', 'in 1804.')
    m = carib_sheet()
    T_OLD, T_FREED, T_1804 = Wd.at('second-oldest'), Wd.at('freed themselves'), Wd.at('in 1804.')
    T_DR = 0.8                 # draft 2 doesn't name the DR here: a plain map label, so the island reads
    fills = cfill(m, 'haiti', 0.0) + cfill(m, 'dominican', 0.0) + cfill(m, 'cuba', 0.5)
    R = Reads('ex_hispaniola')
    R.add('HAITI', 0.4)
    R.add('DOMINICAN REPUBLIC', T_DR + 0.3)
    R.add('2ND INDEPENDENT COUNTRY IN THE AMERICAS', T_OLD + 0.4, key=True)
    R.add('1804: FREE OF SLAVERY AND FRENCH RULE', T_FREED + 0.1)
    DUR = fit_dur(R, slot)
    _c = m.xy(-71.6, 19.0)
    m.seas = [sea_at(m, (_c[0], _c[1], 3.0), 760, 820, 'CARIBBEAN  SEA', 54)]
    S = S_(m, 'ex_hispaniola', fills, dur=DUR, coast=0.45)
    H0 = m.xy(-71.6, 19.0)
    cam = Cam([(0, H0[0] - 60, H0[1], 2.6), (DUR, H0[0], H0[1], 3.0)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        x, y = P(m, cs, (-73.0, 18.9))
        o = place(x, y, 'HAITI', 44, CREAM, op=fade(t, 0.3, 0.3), ls=8)
        x2, y2 = P(m, cs, (-70.15, 19.05))         # Dec 12: two lines, clear of HAITI and inside the country
        for k_, ln_ in enumerate(('DOMINICAN', 'REPUBLIC')):
            o += place(x2, y2 + 40 * k_, ln_, 32, INK, op=fade(t, T_DR, 0.3), ls=4).replace('stroke="#0d0c09"', 'stroke="#FF9C92"')
        pp = P(m, cs, 'Port-au-Prince')
        o += dot_pin(*pp, CREAM, 8, fade(t, 0.4, 0.3)) + place(pp[0] - 14, pp[1] + 40, 'PORT-AU-PRINCE', 24, CREAM, 'end', fade(t, 0.4, 0.3))
        wp = P(m, cs, (-73.1, 20.45))
        o += place(wp[0], wp[1], 'WINDWARD PASSAGE', 22, BONE, op=fade(t, 0.6, 0.3) * 0.8, ls=3)
        o += card_at(t, T_OLD, 520, 250, ['2ND INDEPENDENT COUNTRY', 'IN THE AMERICAS'], 40, edge=CORAL)
        if t >= T_FREED - 0.2:
            o += strip(1100, 940, '1804: free of slavery and French rule', 46, (tq - T_FREED + 0.2) / 0.3, fill=CORAL)
        return o

    def attrs(t):
        return {'cf_haiti': op_attr(t, 0.2, 0.4), 'cf_dominican': op_attr(t, T_DR - 0.2, 0.4)}

    frame = std_frame(cam, m, ov, attrs)
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=[0.6, T_OLD + 0.8, DUR - 0.2],
                labels=['Haiti', 'second oldest', '1804'])


def ease_io(u):
    u = clamp(u)
    return 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2


PIECES = dict(A4.PIECES)
PIECES.update({
    'ex_series_pullback': b_series_pullback, 'ex_cuba_90': b_cuba_90, 'ex_guantanamo': b_guantanamo,
    'ex_puerto_rico': b_puerto_rico, 'ex_canal_wants': b_canal_wants, 'ex_oregon_route': b_oregon_route,
    'ex_route_vs_horn': b_route_vs_horn, 'ex_panama_colombia': b_panama_colombia, 'ex_nashville': b_nashville,
    'ex_panama_splits': b_panama_splits, 'ex_islands_workers': b_islands_workers, 'ex_mahan_chain': b_mahan_chain,
    'ex_venezuela': b_venezuela, 'ex_corollary': b_corollary, 'ex_fleet_route': b_fleet_route,
    'ex_dollars_flow': b_dollars_flow, 'ex_nicaragua': b_nicaragua, 'ex_mexico_huerta': b_mexico_huerta,
    'ex_tampico_veracruz': b_tampico_veracruz, 'ex_every_pin': b_every_pin, 'ex_hispaniola': b_hispaniola,
})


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
        if test == []:
            test = spec['stills']
        run_piece(spec, kind='map', test=test or None)
