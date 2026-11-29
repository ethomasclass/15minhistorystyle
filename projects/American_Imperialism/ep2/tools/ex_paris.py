"""#14 paris (ch 8, "The fighting between Spain and the United States stopped in August ... no Puerto Ricans or Filipinos
there either.") The key image of the chapter.
A plan view of the treaty table in Paris: SPAIN's chairs along one side, the UNITED STATES' along the other, a small sheet of
the four islands on the table (real coastlines, Natural Earth 1:50m), all in Spain's ochre. As they are named they change
hands one at a time: Cuba to coral striped with teal (OCCUPIED, not annexed), Puerto Rico, Guam and the Philippines to
teal; a $20,000,000 price tag hangs on the Philippines. On "There were no Cubans at the table in Paris" the camera pulls
back: a row of empty chairs, set back from the table, place cards CUBA, PUERTO RICO, THE PHILIPPINES.
  python ex_paris.py  |  python ex_paris.py --test 2 7 10 15 18 21
"""
import sys
from ex_maps import *

NAME = 'paris'
STEM = 'ch08_the_gate_again'

TABLE = (340, 240, 1240, 460)                         # x, y, w, h (world px; zoom 1 = screen px)
SHEET_R = (590, 300, 740, 336)
INSETS = [('CUBA', (-85.2, 19.6, -73.9, 23.4), 236), ('PUERTO RICO', (-67.4, 17.8, -65.5, 18.6), 150),
          ('GUAM', (144.5, 13.1, 145.1, 13.8), 96), ('THE PHILIPPINES', (116.0, 4.5, 127.0, 21.5), 170)]
SPAIN_X = [640, 960, 1280]
EMPTY_X = [520, 960, 1400]
CH_TOP, CH_BOT, CH_EMPTY = 186, 754, 1000


def floor_defs():
    """a dark herringbone parquet (plan view) as a pattern"""
    return ('<pattern id="parq" width="120" height="120" patternUnits="userSpaceOnUse">'
            '<rect width="120" height="120" fill="#241d16"/>'
            '<path d="M0,0 L60,60 L60,90 L0,30 z" fill="#2c231a"/><path d="M60,60 L120,0 L120,30 L60,90 z" fill="#211a13"/>'
            '<path d="M0,60 L60,120 L60,150 L0,90 z" fill="#2c231a"/><path d="M60,120 L120,60 L120,90 L60,150 z" fill="#211a13"/>'
            '<path d="M0,-60 L60,0 L60,30 L0,-30 z" fill="#2c231a"/><path d="M60,0 L120,-60 L120,-30 L60,30 z" fill="#211a13"/>'
            '</pattern>')


def chair(cushion, facing=1, occupant=None):
    """a chair in plan view, the table toward +facing*y (its back away from the table), optionally with a seated figure
    seen from above (shoulders, head, forearms resting toward the table; faceless); centred on 0,0"""
    f = facing
    by = -f * 44 - (8 if f < 0 else 0)
    o = (f'<rect x="-44" y="-38" width="88" height="80" rx="12" fill="#000" opacity="0.45" filter="url(#soft4)" transform="translate(6,9)"/>'
         f'<rect x="-42" y="-36" width="84" height="74" rx="12" fill="#4a2c1e"/>'
         f'<rect x="-33" y="-27" width="66" height="56" rx="9" fill="{cushion}"/>'
         f'<rect x="-34" y="-20" width="66" height="10" rx="5" fill="#fff" opacity="0.10"/>'
         f'<rect x="-48" y="{by - 2}" width="96" height="20" rx="8" fill="#5a3424"/>'
         f'<rect x="-48" y="{by - 2}" width="96" height="6" rx="3" fill="#fff" opacity="0.10"/>')
    if occupant:
        coat, hair = occupant
        o += (f'<rect x="-40" y="{min(0, f * 62)}" width="18" height="62" rx="9" fill="{coat}"/>'
              f'<rect x="22" y="{min(0, f * 62)}" width="18" height="62" rx="9" fill="{coat}"/>'
              f'<circle cx="-31" cy="{f * 64}" r="9" fill="#d9b48f"/><circle cx="31" cy="{f * 64}" r="9" fill="#d9b48f"/>'
              f'<ellipse cx="0" cy="{-f * 4}" rx="48" ry="26" fill="{coat}"/>'
              f'<ellipse cx="0" cy="{-f * 10}" rx="44" ry="14" fill="#000" opacity="0.15"/>'
              f'<rect x="-9" y="{f * 6 - 6}" width="18" height="12" fill="#f3ead8" opacity="0.9"/>'
              f'<circle cx="0" cy="{-f * 2}" r="21" fill="{hair}"/><circle cx="-5" cy="{-f * 6}" r="7" fill="#fff" opacity="0.10"/>')
    return o


def place_card(label, w=None):
    size = 30
    w = w or tw(label, size, 'Inter8', 2) + 44
    return (f'<rect x="{-w / 2 + 6:.1f}" y="-24" width="{w:.1f}" height="52" fill="#000" opacity="0.45" filter="url(#soft4)"/>'
            f'<rect x="{-w / 2:.1f}" y="-30" width="{w:.1f}" height="52" rx="3" fill="{CREAM}"/>'
            f'<rect x="{-w / 2:.1f}" y="16" width="{w:.1f}" height="6" fill="#000" opacity="0.12"/>'
            + T(0, 7, label, size, 'Inter8', INK, 'middle', ls=2))


def price_tag(text_, size=36):
    w = tw(text_, size, 'Abril', 1) + 74
    return (f'<path d="M0,0 C-20,-40 -60,-50 -70,-80" fill="none" stroke="#3a352c" stroke-width="3"/>'
            f'<g transform="translate(-70,-80) rotate(-8)">'
            f'<path d="M0,0 L28,-30 L{w},-30 L{w},30 L28,30 z" fill="#000" opacity="0.45" filter="url(#soft4)" transform="translate(6,8)"/>'
            f'<path d="M0,0 L28,-30 L{w},-30 L{w},30 L28,30 z" fill="{ORANGE}" stroke="{ORANGE_D}" stroke-width="2"/>'
            f'<circle cx="22" cy="0" r="6" fill="#241d16"/>'
            + T(42, size * 0.36, text_, size, 'Abril', INK, 'start', ls=1) + '</g>')


def build():
    W0 = Words2(STEM)
    a = W0.at('The fighting between') - 0.3
    slot_end = Words2(STEM).w[-1]['e'] + 0.3
    Wd = Words2(STEM, t0=a)
    T_STOP, T_AUG, T_DEC = Wd.at('stopped'), Wd.at('August'), Wd.at('December')
    T_SIGNED, T_TREATY, T_PARIS = Wd.at('signed'), Wd.at('peace treaty'), Wd.at('Paris')
    T_CUBA, T_HANDED, T_PR, T_GUAM = Wd.at('gave up Cuba'), Wd.at('handed'), Wd.at('Puerto Rico'), Wd.at('Guam')
    T_20, T_PH, T_NOCUB = Wd.at('twenty million'), Wd.at('the Philippines'), Wd.at('There were no Cubans')
    T_TABLE, T_NOPR, T_FIL, T_EITHER = Wd.at('at the table'), Wd.at('Puerto Ricans'), Wd.at('Filipinos'), Wd.end('either')
    CH = {'CUBA': T_CUBA + 0.35, 'PUERTO RICO': T_PR, 'GUAM': T_GUAM, 'THE PHILIPPINES': T_PH + 0.05}

    R = Reads(NAME)
    R.add('SPAIN', 0.8)
    R.add('UNITED STATES', 1.0)
    T_AUG_OUT = T_PARIS + 0.2
    R.add('AUGUST 1898', T_AUG + 0.3, T_AUG_OUT)
    R.add('PARIS, DECEMBER 1898', T_DEC + 0.3)
    R.add('TREATY OF PEACE', T_TREATY + 0.6)
    for nm in CH:
        R.add(nm.replace('THE ', ''), 1.2)
    R.add('OCCUPIED', CH['CUBA'] + 0.6)
    R.add('$20,000,000', T_20 + 0.4, key=True)
    T_E = [T_NOCUB + 0.9, T_NOCUB + 1.25, T_NOCUB + 1.6]
    for nm, te in zip(['CUBA', 'PUERTO RICO', 'THE PHILIPPINES'], T_E):
        R.add(nm + ' (empty chair)', te + 0.3)
    end_reads = max(it[1] + read_time(it[0].replace(' (empty chair)', ''), 4.0 if it[3] else 2.5) for it in R.items if it[2] is None)
    DUR = round(max(slot_end - a, end_reads + 0.2, T_EITHER + 1.4), 2)     # a calm 1 s hold on the key image at the end

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    S.defs.append(floor_defs())
    S.defs.append('<filter id="sprsh" x="-20%" y="-20%" width="140%" height="140%"><feColorMatrix type="matrix" '
                  'values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.5 0"/><feGaussianBlur stdDeviation="5"/></filter>')
    # the delegates (Flow sprites, seen from overhead, arms toward the image bottom = the table side)
    DEL = os.path.join(EP2, 'assets', 'paris_delegates')
    dels = [S.img(os.path.join(DEL, f'd{i}.png')) for i in range(1, 7)]
    SPR_S = 0.36                                       # sprite px -> world px (shoulders about the chair's width)
    SPR_HEAD = 100                                     # the head's y in the sprite (it sits over the seat)

    def delegate(href, top):
        """one seated delegate centred on his chair; top=True on Spain's side (arms down to the table), else rotated 180"""
        w, h = 380 * SPR_S, 322 * SPR_S
        x0, y0 = -w / 2, -SPR_HEAD * SPR_S
        img = f'<image href="{href}" x="{x0:.1f}" y="{y0:.1f}" width="{w:.1f}" height="{h:.1f}"/>'
        sh = f'<g transform="translate(5,8)" filter="url(#sprsh)">{img}</g>'
        body = sh + img
        return body if top else f'<g transform="rotate(180)">{body}</g>'
    SEATS = ''.join(g(x, CH_TOP, 1, delegate(dels[i], True)) + g(x, CH_BOT, 1, delegate(dels[3 + i], False))
                    for i, x in enumerate(SPAIN_X))
    tx, ty, tw_, th = TABLE
    # ---- the static room
    room = f'<rect x="-900" y="-700" width="3720" height="2600" fill="url(#parq)"/>'
    room += '<rect x="-900" y="-700" width="3720" height="2600" fill="url(#desk)" opacity="0.55"/>'
    # a rug under the table
    room += f'<rect x="{tx - 150}" y="{ty - 170}" width="{tw_ + 300}" height="{th + 340}" rx="8" fill="#3a2622" opacity="0.9"/>'
    room += f'<rect x="{tx - 130}" y="{ty - 150}" width="{tw_ + 260}" height="{th + 300}" rx="6" fill="none" stroke="#7d5a3a" stroke-width="4" opacity="0.7"/>'
    # the table
    room += (f'<rect x="{tx + 16}" y="{ty + 26}" width="{tw_}" height="{th}" rx="16" fill="#000" opacity="0.6" filter="url(#soft)"/>'
             f'<rect x="{tx}" y="{ty}" width="{tw_}" height="{th}" rx="16" fill="#5a3424"/>'
             f'<rect x="{tx + 12}" y="{ty + 12}" width="{tw_ - 24}" height="{th - 24}" rx="10" fill="#6b3d2a"/>'
             f'<rect x="{tx + 40}" y="{ty + 40}" width="{tw_ - 80}" height="{th - 80}" rx="4" fill="#2f4a3a" opacity="0.85"/>'
             f'<rect x="{tx + 12}" y="{ty + 12}" width="{tw_ - 24}" height="8" rx="4" fill="#fff" opacity="0.08"/>')
    # the sheet of the four islands
    sx, sy, sw, sh = SHEET_R
    room += (f'<rect x="{sx + 8}" y="{sy + 12}" width="{sw}" height="{sh}" fill="#000" opacity="0.5" filter="url(#soft4)"/>'
             f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="#efe6d2"/>'
             f'<rect x="{sx + 8}" y="{sy + 8}" width="{sw - 16}" height="{sh - 16}" fill="none" stroke="#8a7d62" stroke-width="2"/>')
    ins_boxes = {}
    x = sx + 18
    ih = 196
    iy = sy + 22
    for nm, box, w in INSETS:
        ins_boxes[nm] = (x, iy, w, ih)
        x += w + 16
    fills = ''
    for nm, box, w in INSETS:
        bx, by, bw, bh = ins_boxes[nm]
        d = fit_rings(ne_rings(box), bx, by, bw, bh, 0.1 if nm != 'GUAM' else 0.2)
        room += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="{SEA}"/>'
        room += f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" fill="none" stroke="#3a352c" stroke-width="3"/>'
        key = nm.replace(' ', '_')
        fills += (f'<g id="f_{key}"><path d="{d}" fill="{SPAIN}" stroke="{SPAIN_D}" stroke-width="1.5"/></g>')
    S.world.append(f'<g id="SHEET">{room}{fills}<g id="wov"></g></g>')
    S.over.append('<g id="ov"></g>')
    # stripes for Cuba (occupied, not annexed)
    S.defs.append(f'<pattern id="occ" width="18" height="18" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
                  f'<rect width="18" height="18" fill="{CORAL}"/><rect width="9" height="18" fill="{TEAL}"/></pattern>')
    ins_paths = {nm: fit_rings(ne_rings(box), *ins_boxes[nm], 0.1 if nm != 'GUAM' else 0.2) for nm, box, w in INSETS}

    MAPC = (sx + sw / 2, sy + sh / 2)
    WIDEC = (960, 600)
    cam = Cam([(0, 960, 470, 1.12), (T_SIGNED, 960, 465, 1.16), (T_CUBA - 0.6, MAPC[0], MAPC[1] + 30, 1.72),
               (T_20 - 0.3, MAPC[0] + 20, MAPC[1] + 28, 1.78), (T_PH + 0.4, MAPC[0] + 70, MAPC[1] + 24, 1.82),
               (T_NOCUB - 0.05, MAPC[0] + 70, MAPC[1] + 24, 1.84), (T_NOCUB + 1.5, WIDEC[0], WIDEC[1], 0.86),
               (DUR, WIDEC[0], WIDEC[1] - 6, 0.885)], drift=1.0)
    US_COAT, SP_COAT = '#2a2f36', '#2b2621'
    TREATY_P = (1452, 470)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        w_ = ''                                              # world-space dynamic (on the table)
        # chairs and the commissioners
        for x in SPAIN_X:
            w_ += g(x, CH_TOP, 1.1, chair(SPAIN, 1))
            w_ += g(x, CH_BOT, 1.1, chair(TEAL_D, -1))
        w_ += SEATS
        # the treaty, slid onto the table
        u = ease_out(clamp((tq - T_TREATY + 0.1) / 0.5), 3)
        if u > 0:
            px, py = lerp(TREATY_P[0] + 160, TREATY_P[0], u), TREATY_P[1]
            doc = (f'<rect x="-92" y="-128" width="184" height="256" fill="#000" opacity="0.5" filter="url(#soft4)" transform="translate(6,9)"/>'
                   f'<rect x="-92" y="-128" width="184" height="256" fill="#f3ead8"/>'
                   + T(0, -86, 'TREATY', 30, 'Fell', INK, 'middle', ls=3) + T(0, -54, 'OF PEACE', 30, 'Fell', INK, 'middle', ls=3)
                   + ''.join(f'<rect x="-70" y="{-30 + i * 14}" width="{140 - (i % 3) * 18}" height="5" fill="#8a7d62" opacity="0.6"/>' for i in range(9))
                   + f'<path d="M-60,104 Q-30,88 0,104 T60,100" fill="none" stroke="#2a2418" stroke-width="2.5"/>'
                   + f'<circle cx="54" cy="96" r="16" fill="#9b2f24"/><circle cx="54" cy="96" r="10" fill="#7d241b"/>')
            w_ += g(px, py, 1, doc, rot=4 - 2 * u)
        # an inkwell and pen on the Spanish side's corner
        w_ += (f'<g transform="translate(450,330)"><circle r="26" fill="#000" opacity="0.4" filter="url(#soft4)" transform="translate(5,7)"/>'
               f'<circle r="26" fill="#3a352c"/><circle r="15" fill="#111"/><path d="M8,-8 L70,-60" stroke="#d9c08a" stroke-width="5" stroke-linecap="round"/></g>')
        # the islands change hands
        o_fill = {}
        marks = ''
        for nm, tch in CH.items():
            p = clamp((tq - tch) / 0.4)
            key = nm.replace(' ', '_')
            if p > 0:
                bx, by, bw, bh = ins_boxes[nm]
                cid = f'cl_{key}'
                fillc = 'url(#occ)' if nm == 'CUBA' else TEAL
                strk = CORAL_D if nm == 'CUBA' else TEAL_D
                marks += (f'<clipPath id="{cid}"><rect x="{bx}" y="{by}" width="{bw * ease_io(p):.1f}" height="{bh}"/></clipPath>'
                          f'<path d="{ins_paths[nm]}" fill="{fillc}" stroke="{strk}" stroke-width="1.5" clip-path="url(#{cid})"/>')
                if p < 1:
                    marks += f'<rect x="{bx + bw * ease_io(p) - 3:.1f}" y="{by}" width="6" height="{bh}" fill="{CREAM}" opacity="0.7"/>'
        w_ += marks
        o = ''
        # labels: the two sides
        lx, ly = cs.p(960, CH_TOP - 78)
        o += place(lx, ly, 'SPAIN', 34, SPAIN, op=fade(t, 0.5, 0.3))
        lx, ly = cs.p(960, CH_BOT + 100)
        o += place(lx, ly, 'UNITED STATES', 34, TEAL, op=fade(t, 0.7, 0.3) * (1 - 0.0))
        # the island names under the insets (gone on the pull-back; the chairs carry the names then)
        nop = fade(t, 0.9, 0.3)
        for k, (nm, box, w) in enumerate(INSETS):
            bx, by, bw, bh = ins_boxes[nm]
            px, py = cs.p(bx + bw / 2, by + bh + (34 if k % 2 == 0 else 70))
            o += place(px, py, nm.replace('THE ', ''), 28, CREAM, op=nop, ls=1.5)
        # OCCUPIED tag on Cuba; the price tag on the Philippines
        if t >= CH['CUBA'] + 0.3:
            bx, by, bw, bh = ins_boxes['CUBA']
            px, py = cs.p(bx + bw * 0.5, by + 22)
            o += strip(px - 120, py - 18, 'Occupied', 38, (tq - CH['CUBA'] - 0.3) / 0.27, rot=-3, fill=CREAM)
        ts = pop(t, T_20 - 0.05, 0.4)
        if ts > 0:
            bx, by, bw, bh = ins_boxes['THE PHILIPPINES']
            px, py = cs.p(bx + bw * 0.62, by + 30)
            o += g(px, py, ts * clamp(cs.z / 1.8, 0.78, 1.0), price_tag('$20,000,000', 40), rot=0)
        # dates
        if t < T_AUG_OUT + 0.35:
            o += f'<g opacity="{1 - fade(t, T_AUG_OUT, 0.3):.3f}">' + strip(140, 150, 'August 1898', 48, (tq - T_AUG) / 0.27, rot=-2.5) + '</g>'
        o += strip(140, 150 if t >= T_AUG_OUT + 0.3 else 236, 'Paris, December 1898', 48, (tq - T_DEC) / 0.27, rot=-2.5)
        # the treaty's title is on the document; the empty chairs on the pull-back
        for (nm, te, x) in zip(['CUBA', 'PUERTO RICO', 'THE PHILIPPINES'], T_E, EMPTY_X):
            s = qpop(t, te - 0.1, 0.45)
            if s > 0:
                w_ += g(x, CH_EMPTY, s * 1.1, chair('#8d877c', -1))
                px, py = cs.p(x, CH_EMPTY + 76, d=0.02)
                named = {'CUBA': T_NOCUB + 0.5, 'PUERTO RICO': T_NOPR, 'THE PHILIPPINES': T_FIL}[nm]
                glow = clamp((tq - named) / 0.3) * (1 - clamp((tq - named - 1.4) / 0.6))
                body = place_card(nm)
                if glow > 0:
                    w__ = tw(nm, 30, 'Inter8', 2) + 44
                    body = f'<rect x="{-w__ / 2 - 8:.1f}" y="-38" width="{w__ + 16:.1f}" height="68" rx="6" fill="{CORAL}" opacity="{0.55 * glow:.3f}"/>' + body
                o += g(px, py, s, body)
        return {'t': {'SHEET': cs.tf}, 'h': {'wov': w_, 'ov': o}}

    return S, frame, a, slot_end - a, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(3.0, 9.6, 16.6, DUR - 0.6), slot=slot, reads=R)
