"""#8 two_cards (ch 6, "In April of 1898, Spain ordered its army in Cuba to stop fighting ... That promise comes back.")
On the sheet, Spain plays two cards like a hand: CEASE-FIRE ORDERED (laid face up), then INDEPENDENCE: NO (slapped down).
On "Congress voted" the joint resolution of April 20, 1898 drops onto the desk over the map; on "attached a promise" the
camera travels down it to the fourth clause (THE TELLER AMENDMENT); on "leave" the phrase is marked in coral and lifts off
the page as a slip, its words going coral as they are said.

THE PAGE IS A PLACEHOLDER: a period-looking typeset page with the real wording (Public Resolution No. 24, 55th Congress,
approved April 20, 1898). To drop a real scan in later, set SCAN below: the image replaces the typeset page, and the
camera target and the coral marks come from the boxes given there (in the scan's own pixels).
  python ex_two_cards.py  |  python ex_two_cards.py --test 3 6 9 13 17 20
"""
import sys
from ex_maps import *

NAME = 'two_cards'
STEM = 'ch06_the_maine'

# ---- the real scan (None = the typeset placeholder). Ellis approved the real page, Nov 28: the joint resolution as
# printed in the Statutes at Large, vol. 30, pp. 738-739 (Library of Congress scan, see img/archival/MANIFEST.md).
# The two pages are laid side by side as an open volume; boxes are in each page's own scan px.
SCAN = dict(
    pages=[os.path.join(EP2, 'img', 'archival', 'ch06_joint_resolution_1898_30stat738.png'),
           os.path.join(EP2, 'img', 'archival', 'ch06_joint_resolution_1898_30stat739.png')],
    head=(0, (60, 1795, 1660, 170)),               # p. 738: "[No. 24.] Joint Resolution For the recognition ..."
    clause4=(1, (58, 462, 1372, 215)),             # p. 739: the whole fourth clause (camera frames it)
    phrase=(1, [(640, 586, 780, 44), (58, 628, 392, 44)]),   # "leave the government and control of the / Island to its people."
)
SCAN_CREDIT = 'PUBLIC RESOLUTION NO. 24, 30 STAT. 738-39 (LIBRARY OF CONGRESS)'
SPG = 40                                            # paper margin around each scanned page in the spread, scan px

TITLE = ('Joint Resolution For the recognition of the independence of the people of Cuba, demanding that the Government of '
         'Spain relinquish its authority and government in the Island of Cuba, and to withdraw its land and naval forces '
         'from Cuba and Cuban waters, and directing the President of the United States to use the land and naval forces of '
         'the United States to carry these resolutions into effect.')
PARAS = [
    ('Whereas the abhorrent conditions which have existed for more than three years in the Island of Cuba, so near our own '
     'borders, have shocked the moral sense of the people of the United States, have been a disgrace to Christian '
     'civilization, culminating, as they have, in the destruction of a United States battle ship, with two hundred and '
     'sixty-six of its officers and crew, while on a friendly visit in the harbor of Havana, and can not longer be endured, '
     'as has been set forth by the President of the United States in his message to Congress of April eleventh, eighteen '
     'hundred and ninety-eight, upon which the action of Congress was invited: Therefore,'),
    ('Resolved by the Senate and House of Representatives of the United States of America in Congress assembled, First. '
     'That the people of the Island of Cuba are, and of right ought to be, free and independent.'),
    ('Second. That it is the duty of the United States to demand, and the Government of the United States does hereby '
     'demand, that the Government of Spain at once relinquish its authority and government in the Island of Cuba and '
     'withdraw its land and naval forces from Cuba and Cuban waters.'),
    ('Third. That the President of the United States be, and he hereby is, directed and empowered to use the entire land '
     'and naval forces of the United States, and to call into the actual service of the United States the militia of the '
     'several States, to such extent as may be necessary to carry these resolutions into effect.'),
    ('Fourth. That the United States hereby disclaims any disposition or intention to exercise sovereignty, jurisdiction, '
     'or control over said Island except for the pacification thereof, and asserts its determination, when that is '
     'accomplished, to leave the government and control of the Island to its people.'),
]
PHRASE = 'leave the government and control of the Island to its people.'
PW, PH = 1150, 1560                  # the page, in its own px
PAD = 92
FS, LH = 25.5, 37.5
PH_SCAN = 1560                       # the scanned spread's height in world px (same as the typeset page)


def layout_par(text, x0, y0, width, size=FS, lh=LH, fam_='Noto', indent=40):
    """justified lines; returns (svg, words [(x, y, w, word)], y_after)"""
    words = text.split()
    sp = tw(' ', size, fam_)
    lines, cur, cw = [], [], 0.0
    for w in words:
        ww = tw(w, size, fam_)
        avail = width - (indent if not lines else 0)
        if cur and cw + sp + ww > avail:
            lines.append(cur)
            cur, cw = [w], ww
        else:
            cw = cw + (sp if cur else 0) + ww
            cur.append(w)
    if cur:
        lines.append(cur)
    o, out = '', []
    y = y0
    for i, ln in enumerate(lines):
        xi = x0 + (indent if i == 0 else 0)
        avail = width - (indent if i == 0 else 0)
        wsum = sum(tw(w, size, fam_) for w in ln)
        gap = (avail - wsum) / (len(ln) - 1) if (len(ln) > 1 and i < len(lines) - 1) else sp
        x = xi
        for w in ln:
            ww = tw(w, size, fam_)
            o += f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam(fam_)}" font-size="{size}" fill="#2a2418">{escape(w)}</text>'
            out.append((x, y, ww, w))
            x += ww + gap
        y += lh
    return o, out, y


def paper_texture(path, w, h, seed=11):
    import numpy as np
    from PIL import Image
    if os.path.exists(path):
        return path
    rng = np.random.default_rng(seed)

    def noise(sc):
        a = rng.standard_normal((max(2, h // sc), max(2, w // sc))).astype(np.float32)
        return np.asarray(Image.fromarray(((a * 0.25 + 0.5).clip(0, 1) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255 - 0.5
    n = noise(90) * 0.6 + noise(20) * 0.3 + noise(2) * 0.25
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.minimum(np.minimum(xx, w - xx), np.minimum(yy, h - yy))
    burn = np.clip(1 - edge / 70, 0, 1) ** 2
    base = np.array([0xef, 0xe5, 0xcf], np.float32)
    tint = np.array([0xc9, 0xa9, 0x72], np.float32)
    k = np.clip(0.10 * n + 0.55 * burn, 0, 1)[..., None]
    img = base * (1 - k) + tint * k + n[..., None] * 10
    for _ in range(14):                                   # a few foxing spots
        cx, cy, r = rng.uniform(0, w), rng.uniform(0, h), rng.uniform(4, 16)
        d = np.hypot(xx - cx, yy - cy)
        img -= (np.clip(1 - d / r, 0, 1) ** 2 * 26)[..., None] * np.array([0.6, 0.8, 1.0])
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(path)
    return path


def make_spread():
    """the two scanned Statutes pages side by side as an open volume: the bilevel scan inked onto warm paper, a gutter
    shadow down the middle. Cached in build/. Returns (path, [page offsets in spread px], (w, h))."""
    import numpy as np
    from PIL import Image, ImageFilter
    ims = [Image.open(p_).convert('L') for p_ in SCAN['pages']]
    cw = max(im.width for im in ims) + 2 * SPG
    chh = max(im.height for im in ims) + 2 * SPG
    W_, H_ = 2 * cw, chh
    offs = []
    for i, im in enumerate(ims):
        offs.append((i * cw + (cw - im.width) // 2, (chh - im.height) // 2))
    out = os.path.join(BUILD, 'jr_spread.jpg')
    if os.path.exists(out) and os.path.getmtime(out) > max(os.path.getmtime(p_) for p_ in SCAN['pages']):
        return out, offs, (W_, H_)
    ink = np.ones((H_, W_), np.float32)
    for (ox, oy), im in zip(offs, ims):
        a = np.asarray(im.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255
        ink[oy:oy + im.height, ox:ox + im.width] = a
    paper = np.asarray(Image.open(paper_texture(os.path.join(BUILD, 'jr_paper.png'), PW, PH)).convert('RGB')
                       .resize((W_ // 2, H_), Image.BICUBIC), np.float32)
    paper = np.concatenate([paper, paper[:, ::-1]], 1)[:, :W_]
    xx = np.arange(W_, dtype=np.float32)
    gut = 1 - 0.30 * np.exp(-((xx - W_ / 2) / 70) ** 2) - 0.10 * np.exp(-((xx - W_ / 2) / 260) ** 2)
    inkc = np.array([0x26, 0x20, 0x16], np.float32)
    img = paper * ink[..., None] + inkc * (1 - ink[..., None]) * 0.92 + paper * (1 - ink[..., None]) * 0.08
    img *= gut[None, :, None]
    Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(out, quality=92)
    return out, offs, (W_, H_)


def typeset_page(S):
    """the placeholder page: returns (svg in page px, clause-4 box, phrase word boxes)"""
    tex = S.img(paper_texture(os.path.join(BUILD, 'jr_paper.png'), PW, PH))
    o = f'<image href="{tex}" x="0" y="0" width="{PW}" height="{PH}"/>'
    o += f'<rect x="34" y="34" width="{PW - 68}" height="{PH - 68}" fill="none" stroke="#6b5a3e" stroke-width="2" opacity="0.6"/>'
    o += f'<rect x="42" y="42" width="{PW - 84}" height="{PH - 84}" fill="none" stroke="#6b5a3e" stroke-width="1" opacity="0.5"/>'
    y = 118
    o += T(PW / 2, y, 'FIFTY-FIFTH CONGRESS.    SESS. II.    RES. 24.    1898.', 21, 'Noto', '#4a3f2c', 'middle', ls=2)
    y += 40
    o += f'<line x1="{PAD}" y1="{y - 18}" x2="{PW - PAD}" y2="{y - 18}" stroke="#4a3f2c" stroke-width="1.5"/>'
    o += T(PW / 2, y + 30, 'April 20, 1898.', 23, 'NotoI', '#2a2418', 'end' if False else 'middle')
    y += 76
    o += T(PW / 2, y + 22, 'JOINT RESOLUTION', 50, 'Fell', '#1d1810', 'middle', ls=6)
    y += 64
    tt, _, y = layout_par(TITLE, PAD + 60, y + 20, PW - 2 * PAD - 120, 22, 32, 'NotoI', 0)
    o += tt
    y += 22
    boxes = []
    c4 = None
    for i, ptxt in enumerate(PARAS):
        sv, ws, y2 = layout_par(ptxt, PAD, y, PW - 2 * PAD)
        o += sv
        if i == 4:
            c4 = (PAD - 20, y - FS - 14, PW - 2 * PAD + 40, y2 - y + 30)
            pw = PHRASE.split()
            for k in range(len(ws) - len(pw) + 1):
                if [w for _, _, _, w in ws[k:k + len(pw)]] == pw:
                    boxes = [(x, yy - FS * 0.82, ww, FS * 1.12, w) for x, yy, ww, w in ws[k:k + len(pw)]]
                    break
        y = y2 + 14
    o += T(PW - PAD, y + 30, 'Approved, April 20, 1898.', 24, 'Noto', '#2a2418', 'end')
    return o, c4, boxes


def build():
    W0 = Words2(STEM)
    a = W0.at('In April of') - 0.3
    slot_end = W0.at('So what did') - 0.06
    Wd = Words2(STEM, t0=a)
    T_APR, T_SPAIN, T_ORD, T_STOP = Wd.at('April'), Wd.at('Spain ordered'), Wd.at('ordered'), Wd.at('stop fighting')
    T_BUT, T_GIVE = Wd.at('but it still'), Wd.at('give Cuba up')
    T_CONG, T_VOTED, T_ATT, T_PROM = Wd.at('So Congress'), Wd.at('voted'), Wd.at('attached'), Wd.at('promise to that vote')
    T_TELLER, T_SAID, T_LEAVE, T_PEOPLE, T_BACK = Wd.at('Teller Amendment'), Wd.at('and it said'), Wd.at('leave'), Wd.end('its people'), Wd.at('That promise comes back')

    R = Reads(NAME)
    R.add('APRIL 1898', T_APR + 0.3, T_VOTED + 0.1)
    t_c1 = T_ORD + 0.35
    t_c2 = T_GIVE + 0.25
    R.add('CEASE-FIRE ORDERED', t_c1, T_ATT + 0.9, key=True)
    R.add('INDEPENDENCE: NO', t_c2, T_ATT + 0.9, key=True)
    T_DATE_OUT = max(T_PROM + 0.3, T_VOTED + 0.6 + 2.6)
    R.add('APRIL 20, 1898', T_VOTED + 0.6, T_DATE_OUT)
    if SCAN:
        R.add(SCAN_CREDIT, T_VOTED - 0.15 + 0.9)
    R.add('THE TELLER AMENDMENT', T_TELLER + 0.3)
    t_q = T_LEAVE + 0.35
    R.add('"leave the government and control of the Island to its people."', t_q, key=True)
    end_reads = max(it[1] + read_time(it[0], 4.0 if it[3] else 2.5) for it in R.items if it[2] is None)
    DUR = round(max(slot_end - a, end_reads + 0.2), 2)

    S = stage2('ex_' + NAME, DUR, grain=0.3, bg=False)
    m = Carib()
    MAD, HAV = m.xy('Madrid'), m.xy('Havana')
    sheet = sheet_svg(S, m, carib_fills(m))
    # the page, dropped on the desk over the map's western half
    if SCAN:
        sp_path, offs, (SW, SH) = make_spread()
        href = S.img(sp_path)
        k = PH_SCAN / SH
        pw, ph = SW * k, SH * k

        def to_w(pi, b):
            return ((offs[pi][0] + b[0]) * k, (offs[pi][1] + b[1]) * k, b[2] * k, b[3] * k)
        page_svg = f'<image href="{href}" x="0" y="0" width="{pw:.1f}" height="{ph:.1f}"/>'
        c4 = to_w(*SCAN['clause4'])
        head = to_w(*SCAN['head'])
        boxes = [to_w(SCAN['phrase'][0], b) + ('',) for b in SCAN['phrase'][1]]
    else:
        page_svg, c4, boxes = typeset_page(S)
        pw, ph, head = PW, PH, None
    PX, PY, PS = 260, 40, 1.0                          # the page's world position (its top-left) and scale on the desk
    page = (f'<rect x="22" y="34" width="{pw:.1f}" height="{ph:.1f}" fill="#000" opacity="0.55" filter="url(#soft)"/>'
            f'{page_svg}<g id="pmark"></g>')
    S.world.append(f'<g id="DESK">{desk_big()}</g><g id="SHEET">{sheet}'
                   f'<rect id="dim" x="-400" y="-400" width="{m.w + 800:.0f}" height="{m.h + 800:.0f}" fill="#0d0c09" opacity="0"/>'
                   f'<g id="PAGE" transform="translate(-9999,0)">{page}</g></g>')
    S.over.append('<g id="ov"></g>')

    # cameras: the wide map, then onto the page and down to the fourth clause
    WIDE = (m.w / 2 + 120, m.h / 2 - 10, 0.585)
    pc = (PX + pw / 2, PY + ph / 2)
    c4w = (PX + c4[0] + c4[2] / 2, PY + c4[1] + c4[3] / 2)
    if SCAN:                                           # over the open volume: settle on the spread, pass the heading of
        hw_ = (PX + head[0] + head[2] / 2, PY + head[1] + head[3] / 2)    # No. 24 on p. 738, then up across to p. 739
        cam = Cam([(0, WIDE[0] - 40, WIDE[1], 0.575), (T_GIVE, WIDE[0] - 10, WIDE[1], 0.59), (T_VOTED + 0.3, WIDE[0] - 120, WIDE[1] + 20, 0.6),
                   (T_ATT - 0.5, pc[0] + 20, pc[1] - 10, 0.64), (T_ATT + 0.35, hw_[0] + 40, hw_[1] + 170, 0.92),
                   (T_PROM + 1.0, c4w[0] + 10, c4w[1] - 50, 1.5), (T_LEAVE - 0.2, c4w[0] + 10, c4w[1] - 66, 1.6),
                   (DUR, c4w[0] + 14, c4w[1] - 76, 1.7)])
    else:
        cam = Cam([(0, WIDE[0] - 40, WIDE[1], 0.575), (T_GIVE, WIDE[0] - 10, WIDE[1], 0.59), (T_VOTED + 0.3, WIDE[0] - 120, WIDE[1] + 20, 0.6),
                   (T_ATT - 0.1, pc[0] + 60, pc[1] - 40, 0.66), (T_PROM + 0.5, c4w[0] + 10, c4w[1] - 40, 1.12),
                   (T_LEAVE - 0.2, c4w[0] + 10, c4w[1] - 60, 1.2), (DUR, c4w[0] + 10, c4w[1] - 70, 1.27)])
    T_DROP = T_VOTED - 0.15

    def card(lines, edge, big=None):
        body, w, h = card_label(lines, 42, w=420, fill=CREAM, edge=edge, pad=26)
        return body

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        o = ''
        # ---- the hand on Spain's side
        hx, hy = 1390, 700                               # the hand: held over Spain's side of the sheet (screen space)
        if t < T_DROP + 0.6:
            o += f'<g opacity="{1 - fade(t, T_DROP + 0.25, 0.3):.3f}">' + strip(140, 160, 'April 1898', 54, (tq - T_APR) / 0.27, rot=-2.5) + '</g>'
        out = fade(t, T_ATT + 0.9, 0.35)
        if out < 1:
            s1 = pop(t, T_ORD - 0.05, 0.36)
            if s1 > 0:
                o += g(hx - 205, hy + 40 * (1 - s1), s1, card(['CEASE-FIRE', 'ORDERED'], SPAIN), rot=-8, op=1 - out)
            u2 = clamp((tq - T_GIVE + 0.05) / 0.2)
            if u2 > 0:
                sl = 1.35 - 0.35 * ease_out(u2, 3)
                o += g(hx + 205, hy + 26, sl, card(['INDEPENDENCE:', 'NO'], CORAL_D), rot=8 - 3 * u2, op=(1 - out) * clamp(u2 * 3))
                if 0.9 < u2 or tq < T_GIVE + 0.5:
                    v = clamp((tq - T_GIVE - 0.15) / 0.45)
                    if 0 < v < 1:
                        o += f'<ellipse cx="{hx + 205:.1f}" cy="{hy + 30:.1f}" rx="{240 + 120 * v:.1f}" ry="{150 + 70 * v:.1f}" fill="none" stroke="{CREAM}" stroke-width="4" opacity="{(1 - v) * 0.6:.3f}"/>'
            # Cuba's ochre edge (Spain's army there) flares when the cease-fire card lands
            v = clamp((tq - T_ORD - 0.2) / 0.8)
            if 0 < v < 1:
                cx, cy = cs.p(m.xy(-79.5, 21.6))
                o += f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{120 + 140 * v:.1f}" ry="{40 + 50 * v:.1f}" fill="none" stroke="{SPAIN}" stroke-width="5" opacity="{1 - v:.3f}"/>'
        # ---- the page drops on the desk
        u = ease_out(clamp((t - T_DROP) / 0.55), 3)
        pt = 'translate(-9999,0)'
        if t >= T_DROP:
            dy = 900 * (1 - u)
            rot = -6 * (1 - u) - 1.2
            sc = PS * (1.06 - 0.06 * u)
            pt = f'translate({PX:.1f},{PY + dy:.1f}) rotate({rot:.2f} {pw / 2:.1f} {ph / 2:.1f}) scale({sc:.4f})'
        # the coral marks over the phrase (page px), drawn on word by word quickly on "leave"
        pm = ''
        if t >= T_LEAVE - 0.1:
            rows = {}
            for (x, y, w, h, _) in boxes:                 # one marker stroke per line of the phrase
                r = rows.setdefault(round(y), [x, y, x + w, h])
                r[0], r[2] = min(r[0], x), max(r[2], x + w)
            for i, (x0, y, x1, h) in enumerate(sorted(rows.values(), key=lambda r: r[1])):
                p = clamp((tq - T_LEAVE + 0.1 - i * 0.15) / 0.3)
                if p > 0:
                    pm += f'<rect x="{x0 - 6:.1f}" y="{y:.1f}" width="{(x1 - x0 + 12) * p:.1f}" height="{h:.1f}" rx="3" fill="{CORAL}" opacity="0.42"/>'
        if T_TELLER - 0.2 <= t:
            p = clamp((tq - T_TELLER + 0.2) / 0.5)
            x, y, w, h = c4
            pm += f'<path d="M{x - 10},{y} L{x - 10},{y + h * p:.1f}" stroke="{TEAL_D}" stroke-width="7" stroke-linecap="round"/>'
        # labels on the page
        if t >= T_VOTED + 0.3:
            px_, py_ = cs.p(PX + pw, PY + 120)
            op = 1 - fade(t, T_DATE_OUT, 0.3)
            if op > 0:
                o += f'<g opacity="{op:.3f}">' + strip(min(px_ + 30, 1500), py_ + 40, 'April 20, 1898', 44, (tq - T_VOTED - 0.3) / 0.27, rot=-2) + '</g>'
        if t >= T_TELLER:
            x, y = cs.p(PX + c4[0], PY + c4[1])
            o += strip(x - 10, y - 30, 'The Teller Amendment', 46, (tq - T_TELLER) / 0.27, rot=-2)
        # the phrase lifts off the page as a slip, its words going coral as they are said
        lq = ease_out(clamp((t - T_LEAVE - 0.05) / 0.4), 3)
        if lq > 0:
            words = ['“leave', 'the', 'government', 'and', 'control', 'of', 'the', 'Island', 'to', 'its', 'people.”']
            spoken = ['leave', 'the', 'government', 'and', 'control', 'of', 'the', 'island', 'to', 'its', 'people']
            times = []
            k0 = Wd._find('leave the government')[0]
            for i in range(len(words)):
                times.append(Wd.w[k0 + i]['s'] - Wd.t0)
            size = 50
            lines = [words[:5], words[5:]]
            lw = max(sum(tw(w, size, 'Playfair7') for w in ln) + tw(' ', size, 'Playfair7') * (len(ln) - 1) for ln in lines)
            cw_, ch_ = lw + 90, size * 1.3 * 2 + 70
            bx, by = cs.p(PX + boxes[0][0], PY + boxes[0][1]) if boxes else (960, 700)
            tx, ty = 960, 300
            x = lerp(bx + cw_ / 2, tx, lq)
            y = lerp(by, ty, lq)
            sc = lerp(0.6, 1.0, lq)
            body = (f'<rect x="{-cw_ / 2 + 12:.1f}" y="{-ch_ / 2 + 20:.1f}" width="{cw_:.1f}" height="{ch_:.1f}" fill="#000" opacity="0.5" filter="url(#soft)"/>'
                    f'<rect x="{-cw_ / 2:.1f}" y="{-ch_ / 2:.1f}" width="{cw_:.1f}" height="{ch_:.1f}" fill="#f6efe0" filter="url(#tear)"/>'
                    f'<rect x="{-cw_ / 2:.1f}" y="{-ch_ / 2:.1f}" width="12" height="{ch_:.1f}" fill="{CORAL}"/>')
            wi = 0
            for li, ln in enumerate(lines):
                lwid = sum(tw(w, size, 'Playfair7') for w in ln) + tw(' ', size, 'Playfair7') * (len(ln) - 1)
                xx = -lwid / 2 + 6
                yy = -ch_ / 2 + 35 + size * 1.0 + li * size * 1.3
                for w in ln:
                    said = tq >= times[wi] - 0.02
                    col = CORAL_D if said else '#2a2418'
                    body += f'<text x="{xx:.1f}" y="{yy:.1f}" font-family="{fam("Playfair7")}" font-size="{size}" fill="{col}">{escape(w)}</text>'
                    xx += tw(w, size, 'Playfair7') + tw(' ', size, 'Playfair7')
                    wi += 1
            o += g(x, y, sc, body, rot=-1.5 * lq)
        if SCAN and t >= T_DROP + 0.4:                   # the scan's credit, quote-card style, low left corner
            cop = ease_out(clamp((t - T_DROP - 0.4) / 0.5))
            o += (f'<rect x="{96:.0f}" y="{984:.0f}" width="{tw(SCAN_CREDIT, 28, "Plex", 0.5) + 34:.1f}" height="40" rx="6" '
                  f'fill="#0d0c09" opacity="{0.93 * cop:.3f}"/>')
            o += T(96 + 16, 1012, SCAN_CREDIT, 28, 'Plex', '#8d857a', ls=0.5, op=cop)
        dim = 0.55 * ease_io((t - T_DROP) / 0.8)
        return {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, WIDE[0], WIDE[1]), 'PAGE': pt},
                'o': {'dim': f'{dim:.3f}'}, 'h': {'ov': o, 'pmark': pm}}

    return S, frame, a, slot_end - a, R, DUR


if __name__ == '__main__':
    S, frame, a, slot, R, DUR = build()
    if sys.argv[1:2] == ['--test']:
        R.check(DUR)
        print('\n'.join(test_frames(S, frame, [float(x) for x in sys.argv[2:]])))
    else:
        finish(S, frame, STEM, a, NAME, stills=(4.5, 8.0, 13.5, 17.0, DUR - 0.5), slot=slot, reads=R)
