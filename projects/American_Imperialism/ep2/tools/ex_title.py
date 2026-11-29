"""#1 title (ch 2, "The war that ended at Santiago is called the Spanish-American War ... Cubans aren't in that name")
The old map sheet; on "is called" the name prints in a ribbon banner across the Caribbean, THE SPANISH-AMERICAN WAR. On
"a fight between two countries" the camera settles on the two names; SPANISH takes Spain's ochre on "Spain", AMERICAN the
U.S. teal on "America". A small Cuban flag card sits off the banner's end, cut by the frame; on "Cubans aren't in that
name" the camera nudges in and the card nudges toward the banner, bumps the frame edge, and is still left out.
  python ex_title.py  |  python ex_title.py --test 1 4 7 9 10.5
"""
import sys
from ex_maps import *

NAME = 'title'
STEM = 'ch02_the_question'


def cuban_flag(w=170, h=110):
    """a flat Cuban flag card (five stripes, the triangle, the star), centred on 0,0, with a cream border and shadow"""
    b = 9
    o = (f'<rect x="{-w / 2 - b + 10:.1f}" y="{-h / 2 - b + 16:.1f}" width="{w + 2 * b}" height="{h + 2 * b}" fill="#000" opacity="0.55" filter="url(#soft)"/>'
         f'<rect x="{-w / 2 - b:.1f}" y="{-h / 2 - b:.1f}" width="{w + 2 * b}" height="{h + 2 * b}" rx="3" fill="{CREAM}"/>')
    for i in range(5):
        col = '#2f5a8a' if i % 2 == 0 else '#f4efe6'
        o += f'<rect x="{-w / 2:.1f}" y="{-h / 2 + i * h / 5:.1f}" width="{w}" height="{h / 5 + 0.5:.1f}" fill="{col}"/>'
    o += f'<path d="M{-w / 2:.1f},{-h / 2:.1f} L{-w / 2 + h * 0.866:.1f},0 L{-w / 2:.1f},{h / 2:.1f} z" fill="{CORAL_D}"/>'
    cx, r = -w / 2 + h * 0.30, h * 0.16
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.42
        a = -math.pi / 2 + k * math.pi / 5
        pts.append(f'{cx + rr * math.cos(a):.1f},{rr * math.sin(a):.1f}')
    o += f'<path d="M{" L".join(pts)} z" fill="#f4efe6"/>'
    return o


def banner(cx, cy, words, size, prog, hl_sp, hl_am, ink=0.0):
    """a printed ribbon banner (world px) centred on cx, cy; words = (THE, SPANISH, -, AMERICAN, WAR) laid out by width"""
    full = 'THE SPANISH-AMERICAN WAR'
    tw_full = tw(full, size, 'Abril', 3)
    w = tw_full + size * 1.5
    h = size * 1.55
    x0, y0 = cx - w / 2, cy - h / 2
    sag = size * 0.16
    ink_c = mix('#5d5546', INK, ink)
    o = ''
    # tails (folded behind), then the band with a gentle sag, double rules, the type
    for side in (-1, 1):
        ex = cx + side * (w / 2)
        tx = ex + side * size * 1.25
        o += (f'<path d="M{ex - side * size * 0.3:.1f},{y0 + size * 0.38:.1f} L{tx:.1f},{y0 + size * 0.38:.1f} L{tx - side * size * 0.42:.1f},{y0 + h * 0.5 + size * 0.38:.1f} '
              f'L{tx:.1f},{y0 + h + size * 0.38:.1f} L{ex - side * size * 0.3:.1f},{y0 + h + size * 0.38:.1f} z" fill="#cfc2a6" stroke="#8a7d62" stroke-width="2"/>')
        o += f'<path d="M{ex:.1f},{y0 + h:.1f} L{ex - side * size * 0.3:.1f},{y0 + h + size * 0.38:.1f} L{ex - side * size * 0.3:.1f},{y0 + h:.1f} z" fill="#8a7d62"/>'
    band = (f'M{x0:.1f},{y0:.1f} Q{cx:.1f},{y0 + sag:.1f} {x0 + w:.1f},{y0:.1f} L{x0 + w:.1f},{y0 + h:.1f} '
            f'Q{cx:.1f},{y0 + h + sag:.1f} {x0:.1f},{y0 + h:.1f} z')
    o += f'<path d="{band}" fill="#000" opacity="0.45" filter="url(#soft4)" transform="translate(8,12)"/>'
    o += f'<path d="{band}" fill="#efe6d2" stroke="#8a7d62" stroke-width="2.5"/>'
    for dy in (size * 0.16, h - size * 0.16):
        o += f'<path d="M{x0 + size * 0.2:.1f},{y0 + dy:.1f} Q{cx:.1f},{y0 + dy + sag:.1f} {x0 + w - size * 0.2:.1f},{y0 + dy:.1f}" fill="none" stroke="#8a7d62" stroke-width="2"/>'
    # the type, word by word (each word follows the sag a little)
    x = cx - tw_full / 2
    base = cy + size * 0.36
    parts = [('THE ', None), ('SPANISH', 'sp'), ('-', None), ('AMERICAN', 'am'), (' WAR', None)]
    for s, key in parts:
        ww = tw(s, size, 'Abril', 3)
        if s == '-':
            x -= size * 0.07
        mid = x + ww / 2
        u = (mid - cx) / (w / 2)
        yy = base + sag * 0.5 * (1 - u * u)
        col = ink_c
        hl = hl_sp if key == 'sp' else (hl_am if key == 'am' else 0)
        if key and hl > 0:
            hc = SPAIN_D if key == 'sp' else TEAL_D
            col = mix(ink_c, hc, hl)
            o += f'<rect x="{x - 4:.1f}" y="{yy + size * 0.12:.1f}" width="{(ww + 8) * hl:.1f}" height="{size * 0.13:.1f}" fill="{SPAIN if key == "sp" else TEAL}"/>'
        o += f'<text x="{x:.1f}" y="{yy:.1f}" font-family="{fam("Abril")}" font-size="{size}" fill="{col}" letter-spacing="3" xml:space="preserve">{escape(s)}</text>'
        x += ww + 3
    # a printing reveal: the band is pressed in (a clip that opens from the centre)
    if prog < 1:
        cw = (w + size * 3) * ease_out(prog, 2)
        cid = 'bnclip'
        o = f'<clipPath id="{cid}"><rect x="{cx - cw / 2:.1f}" y="{y0 - size:.1f}" width="{cw:.1f}" height="{h + size * 3:.1f}"/></clipPath><g clip-path="url(#{cid})">{o}</g>'
    return o, w, h


def build():
    W0 = Words2(STEM)
    a = 0.25
    slot_end = W0.at("Cubans aren't in") - 0.06
    Wd = Words2(STEM, t0=a)
    T_CALLED, T_SAW, T_WHICH, T_FIGHT = Wd.at('is called'), Wd.at('Spanish-American War'), Wd.at('which makes'), Wd.at('a fight')
    T_TWO, T_SPAIN, T_AMER = Wd.at('two countries'), Wd.at('Spain and'), Wd.at('America.')
    T_CUBANS, T_NAME = Wd.at("Cubans aren't"), Wd.end('that name')
    R = Reads(NAME)
    t_ban = T_CALLED + 0.55
    R.add('THE SPANISH-AMERICAN WAR', t_ban, key=True)
    DUR = round(max(T_NAME + 0.65, R.items[0][1] + 4.2), 2)

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    m = Carib()
    sheet = sheet_svg(S, m, carib_fills(m, cuba_edge=None))
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{sheet}<g id="mapov"></g></g>')
    S.over.append('<g id="ov"></g>')

    BC = m.xy(-71.8, 25.6)                               # the banner, across the Caribbean (over the Bahamas, Cuba below)
    SIZE = 86
    _, BW, BH = banner(BC[0], BC[1], None, SIZE, 1, 0, 0)
    Z_SET = 1660 / (BW + SIZE * 2.5)                     # zoom that settles the whole banner in frame
    cam = Cam([(0, BC[0] - 60, BC[1] + 150, 0.78), (T_CALLED, BC[0] - 30, BC[1] + 110, 0.84),
               (T_TWO + 0.6, BC[0], BC[1] + 40, Z_SET), (T_CUBANS - 0.05, BC[0] + 4, BC[1] + 36, Z_SET * 1.02),
               (T_CUBANS + 0.7, BC[0] + 70, BC[1] + 30, Z_SET * 1.05), (DUR, BC[0] + 76, BC[1] + 30, Z_SET * 1.065)])

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        pr = clamp((tq - T_CALLED - 0.05) / 0.5)
        ink = clamp((tq - T_CALLED - 0.35) / 0.4)
        hs = ease_out(clamp((tq - T_SPAIN) / 0.35))
        ha = ease_out(clamp((tq - T_AMER) / 0.35))
        mo = ''
        if pr > 0:
            press = 1 + 0.035 * (1 - ease_out(clamp((tq - T_CALLED - 0.05) / 0.35)))
            b, _, _ = banner(0, 0, None, SIZE, pr, hs, ha, ink)
            mo = f'<g transform="translate({BC[0]:.1f},{BC[1]:.1f}) scale({press:.4f})">{b}</g>'
        o = ''
        # the Cuban flag card: off the banner's right end, cut by the frame; on "Cubans aren't" it nudges in, bumps, stays out
        fs = qpop(t, T_FIGHT, 0.45)
        if fs > 0:
            ex, ey = cs.p(BC[0] + BW / 2 + SIZE * 1.25, BC[1])
            base_x = 1920 + 18                               # its centre sits past the frame edge: about a third shows
            nudge = 0.0
            if t >= T_CUBANS:
                u = (tq - T_CUBANS) / 0.55
                nudge = 120 * ease_out(clamp(u)) - 34 * math.sin(clamp((u - 0.75) / 0.5) * math.pi) * (u > 0.75)
                nudge = min(nudge, 104)
            x = base_x - 80 * fs - nudge
            x = max(x, ex + 112)                         # it can't get into the banner: it stops against the end
            o += g(x, ey + 30, 1.25, cuban_flag(), rot=6 - 3 * clamp((tq - T_CUBANS) / 0.5))
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4)}, 'h': {'mapov': mo, 'ov': o}}

    return S, frame, a, slot_end - a, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(3.0, 6.6, 8.4, DUR - 0.4), slot=slot, reads=R)
