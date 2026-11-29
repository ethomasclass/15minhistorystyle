"""#11 guam (ch 7, "In June, an American cruiser stopped at Guam ... No one had told them there was a war.")
The Pacific sheet (the same projection family as the Caribbean sheet): the cruiser runs west from Hawaii and stops at Guam,
another Spanish island (Guam and the Philippines in Spain's ochre). The camera dives into Guam: a close sheet of the island
sits inside the big one at true scale and fades up as we pass through. In Apra Harbor the cruiser fires; a puff of dust
at the fort. A rowboat puts out. On "to apologize" a hard cut to the gag: the port officials (Flow cards c_port_off pa2,
cap to chest, and pa3, seated) in a flat rowboat under the cruiser's hull. Held still through "No one had told them there
was a war" and 1.5 s after it.
  python ex_guam.py  |  python ex_guam.py --test 1 3 5 6.5 8 11 13
The close Guam outline is hand-traced (approximate) from the island's known shape (Ritidian Point, Orote Peninsula,
Apra Harbor, Cocos Lagoon); the 1:50m Natural Earth ring has only 12 points and no harbor.
"""
import sys
from ex_maps import *

NAME = 'guam'
STEM = 'ch07_a_splendid_little_war'
SPRITES = 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/lookdev/assets/sprites/c_port_off'

GUAM_HAND = [(144.865, 13.652), (144.905, 13.640), (144.950, 13.603), (144.957, 13.585), (144.925, 13.545), (144.885, 13.503),
             (144.845, 13.462), (144.805, 13.420), (144.785, 13.372), (144.765, 13.312), (144.748, 13.262), (144.712, 13.243),
             (144.668, 13.240), (144.652, 13.268), (144.660, 13.302), (144.662, 13.345), (144.672, 13.392), (144.652, 13.418),
             (144.622, 13.437), (144.628, 13.447), (144.650, 13.443), (144.672, 13.432), (144.693, 13.440), (144.690, 13.458),
             (144.664, 13.466), (144.640, 13.471), (144.652, 13.477), (144.680, 13.481), (144.722, 13.482), (144.752, 13.484),
             (144.785, 13.505), (144.805, 13.525), (144.828, 13.562), (144.842, 13.603), (144.852, 13.640)]


def fort():
    """a small stone fort on a reef (plan-ish, flat), Spain's flag over it; centred on 0,0, about 70 px"""
    return (f'<ellipse cx="4" cy="22" rx="46" ry="11" fill="#000" opacity="0.4" filter="url(#soft4)"/>'
            f'<path d="M-34,18 L-28,-8 L28,-8 L34,18 z" fill="#b9ab8e" stroke="#6e6250" stroke-width="2"/>'
            + ''.join(f'<rect x="{x}" y="-16" width="9" height="9" fill="#b9ab8e" stroke="#6e6250" stroke-width="1.5"/>' for x in (-28, -12, 4, 19))
            + f'<rect x="-6" y="2" width="12" height="16" fill="#3a352c"/>')


def rowboat_icon():
    return (f'<ellipse cx="2" cy="5" rx="20" ry="5" fill="#000" opacity="0.4"/>'
            f'<path d="M-18,-2 L18,-2 L13,6 L-13,6 z" fill="#7a4b2e"/><line x1="-12" y1="-2" x2="-22" y2="8" stroke="#d9c08a" stroke-width="2.5"/>'
            f'<line x1="12" y1="-2" x2="22" y2="8" stroke="#d9c08a" stroke-width="2.5"/><circle cx="-4" cy="-7" r="4" fill="{CREAM}"/><circle cx="6" cy="-7" r="4" fill="{CREAM}"/>')


def puff(u, r=26, col='#e9e2cf'):
    """a puff of smoke or dust, u 0..1 (grows and thins)"""
    if not 0 < u < 1:
        return ''
    o = ''
    for k, (dx, dy, s) in enumerate(((0, 0, 1.0), (-0.7, -0.4, 0.75), (0.7, -0.5, 0.7), (0.1, -0.9, 0.6))):
        rr = r * s * (0.4 + 0.9 * ease_out(u))
        o += f'<circle cx="{dx * r * (0.5 + u):.1f}" cy="{dy * r * (0.5 + u):.1f}" r="{rr:.1f}" fill="{col}" opacity="{0.85 * (1 - u) ** 1.2:.3f}"/>'
    return o


def card_scene(S, pa2, pa3):
    """the flat gag plate (screen px): sky, the island far off, the sea, the cruiser's hull, the rowboat with the two
    officials; returns (static svg, ids of the moving groups)"""
    o = ('<linearGradient id="gsky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfd6d2"/><stop offset="1" stop-color="#efe6cf"/></linearGradient>'
         '<linearGradient id="gsea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3f7d82"/><stop offset="1" stop-color="#1f4a52"/></linearGradient>')
    o += '<rect x="-200" y="-200" width="2320" height="980" fill="url(#gsky)"/>'
    # far island and the fort on it
    o += '<path d="M-200,600 L-200,540 C40,500 160,470 300,488 C420,500 520,452 640,470 C760,488 860,520 980,560 L980,600 z" fill="#8aa58a"/>'
    o += '<path d="M-200,600 L-200,560 C80,540 300,520 500,530 C700,540 860,560 980,580 L980,600 z" fill="#6f8f73"/>'
    o += '<g transform="translate(560,548) scale(0.7)">' + fort() + '</g>'
    # clouds
    for (x, y, s) in ((300, 170, 1.0), (980, 120, 0.7), (60, 300, 0.6)):
        o += (f'<g transform="translate({x},{y}) scale({s})" opacity="0.9"><ellipse cx="0" cy="0" rx="120" ry="34" fill="#f6f1e4"/>'
              f'<ellipse cx="-60" cy="-14" rx="60" ry="30" fill="#f6f1e4"/><ellipse cx="50" cy="-22" rx="70" ry="38" fill="#f6f1e4"/></g>')
    o += '<rect x="-200" y="596" width="2320" height="700" fill="url(#gsea)"/>'
    for i, y in enumerate(range(620, 1300, 46)):
        o += f'<rect x="-200" y="{y}" width="2320" height="3" fill="#cfe3e0" opacity="{0.10 + 0.02 * (i % 3):.2f}"/>'
    # the cruiser's hull, looming at the right, cut by the frame
    hull = ('M1330,820 C1340,600 1360,330 1420,120 L2200,80 L2200,840 z')
    o += f'<path d="{hull}" fill="#000" opacity="0.35" filter="url(#soft)" transform="translate(-30,20)"/>'
    o += f'<path d="{hull}" fill="#efeae0"/>'
    o += '<path d="M1336,760 C1338,700 1342,640 1350,580 L2200,560 L2200,780 z" fill="#d9c08a"/>'
    o += '<path d="M1332,840 C1333,810 1334,790 1336,760 L2200,770 L2200,860 z" fill="#2a2620"/>'
    for i, x in enumerate(range(1480, 1980, 110)):
        y = 330 + i * 6
        o += f'<circle cx="{x}" cy="{y}" r="17" fill="#3a352c" stroke="#b9ab8e" stroke-width="5"/>'
    o += '<path d="M1420,120 L2200,80 L2200,104 L1416,146 z" fill="#b9ab8e"/>'
    o += '<rect x="1240" y="420" width="260" height="34" rx="12" fill="#5f5a52"/><rect x="1440" y="400" width="110" height="74" rx="10" fill="#8d877c"/>'
    o += '<rect x="1228" y="414" width="26" height="46" rx="6" fill="#3a352c"/>'
    for y in range(160, 820, 70):
        o += f'<line x1="{1360 + (820 - y) * 0.09:.0f}" y1="{y}" x2="2200" y2="{y - 30}" stroke="#d9d2c4" stroke-width="2" opacity="0.6"/>'
    # the boat (its own group, it bobs): officials behind the gunwale, oars, the hull in front
    k2, k3 = 0.86, 0.86
    boat = ''
    boat += f'<ellipse cx="0" cy="96" rx="420" ry="26" fill="#0d2a30" opacity="0.6"/>'
    boat += f'<path d="M-400,-10 L380,-10 L330,90 L-350,90 z" fill="#5c3a24"/>'                       # the inside, dark
    boat += f'<image href="{pa3}" x="{-270 - 293 * k3 / 2:.1f}" y="{130 - 578 * k3:.1f}" width="{293 * k3:.1f}" height="{578 * k3:.1f}"/>'
    boat += f'<image href="{pa2}" x="{130 - 246 * k2 / 2:.1f}" y="{110 - 632 * k2:.1f}" width="{246 * k2:.1f}" height="{632 * k2:.1f}"/>'
    boat += '<line x1="-150" y1="-6" x2="-520" y2="140" stroke="#c9a46a" stroke-width="12" stroke-linecap="round"/>'
    boat += '<path d="M-560,150 L-500,128 L-490,160 L-548,178 z" fill="#c9a46a"/>'
    boat += f'<path d="M-430,-30 L420,-30 C400,40 370,90 330,120 L-360,120 C-400,80 -420,30 -430,-30 z" fill="#7a4b2e"/>'
    for y in (0, 34, 68):
        boat += f'<path d="M{-424 + y * 0.6:.0f},{y - 8} L{416 - y * 0.9:.0f},{y - 8}" stroke="#5c3a24" stroke-width="3"/>'
    boat += '<rect x="-436" y="-38" width="862" height="16" rx="6" fill="#9a6a44"/>'
    boat += '<circle cx="-150" cy="-30" r="7" fill="#3a352c"/>'
    return o, boat


def build():
    W0 = Words2(STEM)
    a = W0.at('In June, an') - 0.3
    slot_end = W0.at('Then the war') - 0.06
    Wd = Words2(STEM, t0=a)
    T_JUNE, T_CRUISER, T_STOPPED, T_GUAM = Wd.at('June'), Wd.at('American cruiser'), Wd.at('stopped at Guam'), Wd.at('Guam')
    T_ANOTHER, T_FIRED, T_FORT = Wd.at('another Spanish island'), Wd.at('fired at'), Wd.at('its fort')
    T_OFFIC, T_ROWED, T_APOL, T_SALUTE = Wd.at('Spanish officials'), Wd.at('rowed out'), Wd.at('to apologize'), Wd.at('salute')
    T_NOONE, T_WAR_END = Wd.at('No one had told'), Wd.end('there was a war')
    T_CUT = T_APOL - 0.05
    DUR = round(max(slot_end - a, T_WAR_END + 1.5), 2)

    R = Reads(NAME)
    R.add('JUNE 1898', T_JUNE + 0.3, T_CUT)
    R.add('GUAM', T_GUAM + 0.3, T_CUT)
    R.add('USS CHARLESTON', T_CRUISER + 0.3, T_CUT)
    R.add('FORT SANTA CRUZ', T_FIRED - 0.6, T_CUT)

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    m = PacSheet()
    GU = m.xy(144.75, 13.45)
    PHB = (116.0, 4.5, 127.0, 21.5)
    fills = (f'<path d="{m.land_path((143.8, 12.6, 145.8, 14.4))}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="1"/>'
             f'<path d="{m.land_path(PHB)}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="1.2"/>')
    big = sheet_svg(S, m, fills, extra_mountains=False)
    # the close sheet of Guam (its own scale), nested at Guam's true place on the big sheet
    K2 = 3000.0
    gb = (143.7, 12.85, 145.85, 14.05)
    g2 = PacSheet(b=gb, k=K2)
    g2.rings = [[list(p) for p in GUAM_HAND]]
    g2.seas = []
    gpath = g2.ring_path(g2.rings[0])
    gfills = (f'<path d="{gpath}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="2.5"/>'
              + hills(g2, [(144.72, 13.33, 7, 0.04, 0.05), (144.80, 13.42, 3, 0.02, 0.03)], 34, 26, seed=3, box=gb))
    close = sheet_svg(S, g2, gfills, extra_mountains=False, lettering=False, neat=False, frame=None, nested=True)
    sc2 = m.k / K2
    ox, oy = m.xy(gb[0], gb[3])
    S.world.append(f'<g id="SHEET">{big}<g id="CLOSE" opacity="0" transform="translate({ox:.3f},{oy:.3f}) scale({sc2:.6f})">{close}</g></g>')
    # the gag plate (screen space), shown by a hard cut
    pa2 = S.img(os.path.join(SPRITES, 'pa2.png'))
    pa3 = S.img(os.path.join(SPRITES, 'pa3.png'))
    plate, boat = card_scene(S, pa2, pa3)
    S.over.append('<g id="ov"></g>')
    front = ('<path id="FRONTW" d="" fill="#2c5a61"/>')
    S.over.append(f'<g id="CARD" opacity="0"><g id="CARDCAM">{plate}<g id="BOAT">{boat}</g>{front}<g id="cardov"></g></g></g>')

    # positions on the close sheet (world = big-sheet px)
    def C(lon, lat):
        x, y = g2.xy(lon, lat)
        return (ox + x * sc2, oy + y * sc2)
    SHIP = C(144.590, 13.468)
    FORT = C(144.662, 13.452)
    SHORE = C(144.675, 13.446)
    HAW = m.xy(201.5, 21.0)
    ISL = C(144.79, 13.45)
    Z_ISL = 900 / (0.56 * K2) / sc2                       # whole island ~900 px tall
    HARB = C(144.645, 13.458)
    Z_HARB = Z_ISL * 1.7
    cam = Cam([(0, m.w / 2 + 60, m.h / 2 + 10, 0.93), (T_CRUISER, m.w / 2 + 40, m.h / 2 + 20, 0.95),
               (T_STOPPED + 0.4, GU[0] + 140, GU[1] - 10, 1.05), (T_ANOTHER + 0.4, GU[0] + 10, GU[1], 3.0),
               (T_FIRED - 0.9, ISL[0], ISL[1], Z_ISL), (T_FIRED - 0.1, HARB[0] + 0.5, HARB[1], Z_HARB),
               (T_CUT, HARB[0] + 0.7, HARB[1] + 0.1, Z_HARB * 1.08)], drift=0.6)
    TRACK = bez(HAW, (GU[0] + 6, GU[1] - 2), bow=-0.08, n=50)

    def frame(t):
        tq = step12(t)
        out = {}
        if t < T_CUT:
            cs = cam.state(t)
            o = ''
            close_op = clamp((math.log(cs.z) - math.log(8)) / (math.log(40) - math.log(8)))
            # the cruiser's run from Hawaii to Guam (big sheet)
            if close_op < 1:
                u = ease_io((tq - T_CRUISER) / (T_STOPPED + 0.5 - T_CRUISER))
                pts = [cs.p(q) for q in TRACK]
                o += f'<g opacity="{1 - close_op:.3f}">' + dotted(pts, max(0.001, u), CREAM, 4, 12, op=0.8)
                k = u * (len(pts) - 1)
                i0 = int(k)
                i1 = min(i0 + 1, len(pts) - 1)
                sx, sy = lerp(pts[i0][0], pts[i1][0], k - i0), lerp(pts[i0][1], pts[i1][1], k - i0)
                ss = qpop(t, T_CRUISER - 0.15, 0.4)
                if u < 1 or cs.z < 2.2:
                    o += g(sx, sy - 12 + 2 * math.sin(tq * 5), ss * 0.6, battleship(1, -1))
                    o += place(sx, sy - 64, 'USS CHARLESTON', 28, op=fade(t, T_CRUISER + 0.1, 0.25) * clamp((2.4 - cs.z) / 0.5))
                gx, gy = cs.p(GU)
                o += g(gx, gy, 1, f'<circle r="9" fill="{CREAM}" stroke="#0d0c09" stroke-width="3"/>') if cs.z < 3 else ''
                o += '</g>'
            # the harbor (close sheet): the cruiser fires, a puff at the fort; the rowboat puts out
            if close_op > 0:
                o += f'<g opacity="{close_op:.3f}">'
                fx, fy = cs.p(FORT)
                shx, shy = cs.p(SHIP)
                kz = clamp(cs.z / Z_HARB, 0.5, 1.0)
                o += g(fx, fy, kz * 1.2, fort())
                o += g(fx + 2, fy - 30 * kz, kz * 1.2, spain_flag(tq, 0.6, 50))
                o += g(shx, shy, kz * 1.25, battleship(1, 1))
                o += place(shx - 20, shy - 100 * kz, 'USS CHARLESTON', 28, op=fade(t, T_FIRED - 0.8, 0.3))
                o += place(fx + 40, fy + 70 * kz, 'FORT SANTA CRUZ', 28, op=fade(t, T_FIRED - 0.7, 0.3))
                for i, tf in enumerate((T_FIRED + 0.05, T_FIRED + 0.55)):
                    u = (tq - tf) / 0.9
                    if 0 < u < 1:
                        o += g(shx + 80 * kz, shy - 30 * kz, kz, puff(u, 30, '#f3ecdc'))
                        if u < 0.25:
                            o += f'<circle cx="{shx + 84 * kz:.1f}" cy="{shy - 26 * kz:.1f}" r="{14 + 30 * u:.1f}" fill="{ORANGE}" opacity="{1 - u * 4:.3f}"/>'
                    v = (tq - tf - 0.35) / 1.1
                    if 0 < v < 1:
                        o += g(fx + (i * 16 - 8) * kz, fy - 4 * kz, kz * 1.3, puff(v, 34, '#d9c9a6'))
                ur = ease_io((tq - T_OFFIC + 0.1) / (T_CUT - T_OFFIC + 0.3))
                if ur > 0:
                    rx, ry = cs.p(lerp(SHORE[0], SHIP[0] + 0.6, ur), lerp(SHORE[1], SHIP[1] + 0.25, ur))
                    o += g(rx, ry + 2 * math.sin(tq * 6), kz * 1.4, rowboat_icon())
                o += '</g>'
            o += strip(140, 150, 'June 1898', 52, (tq - T_JUNE) / 0.27, rot=-2.5)
            o += strip(150, 250, 'Guam', 52, (tq - T_GUAM) / 0.27, rot=-1.5)
            out = {'t': {'SHEET': cs.tf}, 'o': {'CLOSE': f'{close_op:.3f}', 'CARD': '0'}, 'h': {'ov': o, 'cardov': ''}}
        else:
            # the gag plate: a calm push; the boat bobs on twos; held still through the line and 1.5 s after
            u = (t - T_CUT) / max(0.1, DUR - T_CUT)
            z = 1.0 + 0.05 * ease_io(u)
            cam_t = f'translate(960 540) scale({z:.4f}) translate({-960 - 40 * ease_io(u):.1f} -540)'
            bob = 5 * math.sin(tq * 2.6)
            rock = 0.8 * math.sin(tq * 2.0 + 0.6)
            boat_t = f'translate(780,{770 + bob:.1f}) rotate({rock:.2f})'
            wy = 872
            pts = ' '.join(f'L{x},{wy + 7 * math.sin(x / 70 + tq * 3.0):.1f}' for x in range(-200, 2141, 40))
            wave = f'M-200,1300 {pts} L2120,1300 z'
            out = {'t': {'CARDCAM': cam_t, 'BOAT': boat_t}, 'o': {'CARD': '1'}, 'a': {'FRONTW': {'d': wave}}, 'h': {'ov': '', 'cardov': ''}}
        return out

    return S, frame, a, slot_end - a, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(2.2, 5.2, 6.8, 11.2), slot=slot, reads=R)
