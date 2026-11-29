"""#13 two_accounts (ch 8): "There are two accounts of why García was kept out ... The Cuban army stayed outside."
Split frame with the gate down the middle: SHAFTER's traced portrait on the city side (teal, left), GARCÍA's on the road
side (coral, right), mirrored, the same size. Each man's points appear under his card as they are said. On "Both
accounts agree" both columns fade; one line remains across the gate: THE CUBAN ARMY STAYED OUTSIDE (4 s or more).
Portraits traced from period plates (Ep 1's qcard method, vtrace): Shafter from Halstead 1899 p. 460 (on horseback,
head and shoulders cropped), García from "Three Cuban Fighters", Photographic History of the Spanish-American War, 1898.
  python ep2/tools/ex_two_accounts.py [--stills]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_diag import *   # noqa: F401,F403
from vtrace import trace
import vkit as _vk

STEM = 'ch08_the_gate_again'
ARC = os.path.join(XS.EP2, 'img', 'archival')
PW, PH = 330, 410                                   # portrait card size (both the same)


def portraits(d):
    """the two traced portraits as SVG groups sized PW x PH (cover-cropped), teal for Shafter, coral for García"""
    import cv2
    out = {}
    specs = {
        'S': dict(f='ch07_shafter_on_horseback_1898.jpg', crop=(990, 1000, 1500, 1660), cols=[INK, '#16675b', TEAL_D, CREAM], cuts=[22, 40, 52], blur=9, clahe=0.0),
        'G': dict(f='ch09_calixto_garcia_gomez_maceo_1898book.jpg', crop=(2080, 200, 2740, 1066), cols=[INK, '#8a2c25', CORAL_D, '#ffd9d3'], cuts=[24, 50, 78], blur=5, clahe=2.0),
    }
    for k, sp in specs.items():
        im = cv2.imread(os.path.join(ARC, sp['f']), cv2.IMREAD_GRAYSCALE)
        x0, y0, x1, y1 = sp['crop']
        src = os.path.join(d, f'portrait_{k}.png')
        cv2.imwrite(src, im[y0:y1, x0:x1])
        svg, (w, h) = trace(src, colors=sp['cols'], width=PW, work=520, blur=sp['blur'], cuts=sp['cuts'], eps=0.8, min_area=120, clahe=sp['clahe'])
        out[k] = (svg, h)
    return out


def build():
    W0 = Words2(STEM)
    a = W0.at('There are two accounts') - 0.35
    b = W0.at('The fighting between') - 0.15
    Wd = Words2(STEM, t0=a)
    T_TWO = Wd.at('two accounts')
    T_SHAF, T_INV, T_REF, T_IND = Wd.at('General Shafter said'), Wd.at('invited García'), Wd.at('refused'), Wd.at('Cuban independence')
    T_GAR, T_NOB, T_RUM, T_ABS = Wd.at('García said nobody'), Wd.at('nobody had invited'), Wd.at('the rumor'), Wd.at('too absurd')
    T_BOTH, T_ARMY = Wd.at('Both accounts agree'), Wd.at('The Cuban army stayed')
    slot = b - a

    LX, RX = 150, 1070                               # the two text columns' left edges; each 700 wide
    COLW = 700
    PTS = [('S', 'INVITED GARCÍA', T_INV - 0.1),
           ('S', "GARCÍA REFUSED WHILE SPAIN'S OFFICIALS KEPT THEIR JOBS", T_REF - 0.1),
           ('S', "INDEPENDENCE: NOT A GENERAL'S QUESTION", T_IND - 0.1),
           ('G', 'NEVER INVITED', T_NOB - 0.1),
           ('G', 'THE REVENGE RUMOR: “TOO ABSURD TO BELIEVE”', T_RUM - 0.1)]
    FS, LH, GAP, PY0 = 38, 48, 30, 672              # point text size, line height, gap, first baseline
    T_FADE = T_BOTH
    LINE = 'THE CUBAN ARMY STAYED OUTSIDE'

    R = Reads()
    R.add('TWO ACCOUNTS', T_TWO + 0.35, T_FADE, size=34)
    R.add('SHAFTER', T_SHAF + 0.3, T_FADE, size=60)
    R.add('U.S. GENERAL', T_SHAF + 0.3, T_FADE, size=28)
    R.add('GARCÍA', T_SHAF + 0.3, T_FADE, size=60)    # both names land together, so neither man is introduced first
    R.add('CUBAN GENERAL', T_SHAF + 0.3, T_FADE, size=28)
    for side, s, t0 in PTS:
        R.add(s, t0 + 0.35, T_FADE, size=FS, kind='body')
    R.add('TRACED FROM A BOOK PLATE, 1899', 0.7, size=28)
    R.add('TRACED FROM A BOOK PLATE, 1898', 0.85, size=28)
    R.add(LINE, T_ARMY + 0.35, key=True, size=78)
    dur = max(slot, R.min_end() + 0.3)

    S = stage3('ex_two_accounts', dur, grain=0.3)
    P = portraits(S.dir)
    for k, (svg, h) in P.items():
        S.defs.append(f'<clipPath id="pc{k}"><path d="{_vk.slab(PW, PH, 30)}"/></clipPath>'
                      f'<g id="por{k}"><g clip-path="url(#pc{k})">{svg}</g></g>')

    # the two sides: quiet tinted fields (city / road) behind each column, a faint skyline and faint hills
    city = ''
    for x, y, w in ((40, 640, 150), (210, 590, 110), (340, 670, 170), (530, 560, 90), (640, 630, 170)):
        city += (f'<rect x="{x}" y="{y}" width="{w}" height="{1080 - y}" fill="#16302c"/>'
                 f'<path d="M{x - 10},{y} L{x + w / 2},{y - 46} L{x + w + 10},{y} z" fill="#16302c"/>')
    city += '<path d="M550,560 L575,470 L600,560 z" fill="#16302c"/>'                 # a church spire
    hills = ('<path d="M960,640 Q1110,570 1260,630 T1560,610 T1920,590 L1920,1080 L960,1080 z" fill="#33201c"/>'
             '<path d="M1560,610 L1566,500 M1566,500 q-30,-6 -52,6 M1566,500 q26,-12 50,0 M1566,500 q-12,-24 -38,-30 M1566,500 q16,-24 40,-26" '
             'stroke="#33201c" stroke-width="7" fill="none" stroke-linecap="round"/>')
    mid = (f'<g opacity="0.85"><rect x="0" y="0" width="960" height="1080" fill="#122523"/>{city}'
           f'<rect x="960" y="0" width="960" height="1080" fill="#2a1714"/>{hills}</g>'
           '<rect x="0" y="0" width="1920" height="1080" fill="url(#pool)"/>')
    layers(S, desk2(props=False), mid)
    cam = Cam([(0, 960, 540, 1.0), (T_FADE, 960, 545, 1.035), (dur, 960, 600, 1.06)])

    def gate(op=1.0):
        """an iron gate, closed, down the middle of the frame (x 960), with two stone posts"""
        o = f'<g opacity="{op:.3f}">'
        o += '<rect x="884" y="40" width="168" height="1040" fill="#000" opacity="0.45" filter="url(#sh22)"/>'
        for px in (858, 1032):                       # posts
            o += (f'<rect x="{px}" y="70" width="30" height="1010" fill="{BONE_D}"/><rect x="{px + 20}" y="70" width="10" height="1010" fill="#a89f8e"/>'
                  f'<rect x="{px - 8}" y="54" width="46" height="22" fill="{BONE}"/>')
        for i in range(7):                           # bars with spear tips
            x = 900 + i * 20
            o += (f'<rect x="{x - 3}" y="120" width="7" height="960" fill="#2b2925"/><rect x="{x - 3}" y="120" width="2" height="960" fill="#5a564e"/>'
                  f'<path d="M{x - 8},122 L{x + 0.5},96 L{x + 9},122 z" fill="#2b2925"/>')
        for y in (180, 520, 900):
            o += f'<rect x="888" y="{y}" width="144" height="12" fill="#2b2925"/><rect x="888" y="{y}" width="144" height="3" fill="#5a564e"/>'
        return o + '</g>'

    def frame(t):
        o = ''
        cols_op = 1 - smooth(t, T_FADE, 0.6)                  # the columns fade on "Both accounts agree"
        por_op = 1 - 0.5 * smooth(t, T_FADE, 0.8)
        # header plaque on the gate
        hk = smooth(t, T_TWO, 0.35) * cols_op
        if hk > 0:
            o += g(960, 152, 1.0, paper(330, 64, BONE, lift=0.6) + txt(0, 12, 'TWO ACCOUNTS', 34, 'Inter8', INK, 'middle', spacing=3), op=hk)
        # portraits: set down together, mirrored about the gate
        for k, px, t0 in (('S', 140, 0.15), ('G', 1920 - 140 - PW, 0.3)):
            al, dy, lift = settle(t, t0, 0.55, 24)
            if al <= 0:
                continue
            body = (f'<g transform="translate({px},{120 + dy:.1f})">'
                    f'<path d="{_vk.slab(PW, PH, 30)}" fill="#000" opacity="0.45" filter="url(#sh22)" transform="translate({10 * lift:.1f},{18 * lift:.1f})"/>'
                    f'<path d="{_vk.slab(PW + 20, PH + 20, 34)}" transform="translate(-10,-10)" fill="{CREAM}"/>'
                    f'<use href="#por{k}"/>'
                    f'<path d="{_vk.slab(PW, PH, 30)}" fill="none" stroke="{TEAL if k == "S" else CORAL}" stroke-width="5"/></g>')
            cr = 'TRACED FROM A BOOK PLATE, ' + ('1899' if k == 'S' else '1898')
            body += txt(px if k == 'S' else px + PW, 120 + dy + PH + 48, cr, 28, 'Plex', '#9a9284', 'start' if k == 'S' else 'end')
            o += f'<g opacity="{al * por_op:.3f}">{body}</g>'
        # names (both on Shafter's line, so neither man is introduced first)
        nk = smooth(t, T_SHAF, 0.3)
        if nk > 0 and cols_op > 0:
            pr = (step12(t) - T_SHAF) / 0.3
            o += (f'<g opacity="{cols_op:.3f}">' + strip(140 + PW + 40, 300, 'SHAFTER', 60, prog=pr, rot=-1.5)
                  + txt(140 + PW + 48, 360, 'U.S. GENERAL', 28, 'Plex', TEAL, op=nk, spacing=2)
                  + strip(1920 - 140 - PW - 40, 300, 'GARCÍA', 60, prog=pr, rot=1.5, anchor='end')
                  + txt(1920 - 140 - PW - 48, 360, 'CUBAN GENERAL', 28, 'Plex', CORAL, 'end', op=nk, spacing=2) + '</g>')
        # points
        y = {'S': PY0, 'G': PY0}
        for side, s, t0 in PTS:
            x = LX if side == 'S' else RX
            lines = wrap(s, 'Inter8', FS, COLW - 50)
            k = smooth(t, t0, 0.35)
            if k > 0:
                col = TEAL if side == 'S' else CORAL
                yy = y[side]
                body = f'<rect x="{x}" y="{yy - 26}" width="16" height="16" fill="{col}" transform="rotate(45 {x + 8} {yy - 18})"/>'
                for i, ln in enumerate(lines):
                    body += txt(x + 40, yy + i * LH, ln, FS, 'Inter8', CREAM)
                if s.startswith('THE REVENGE'):                # underline the quoted words as they are said
                    up = smooth(t, T_ABS, 0.9)
                    if up > 0:
                        last = lines[-1]
                        q0 = last.find('“')
                        if q0 >= 0:
                            xs0 = x + 40 + tw(last[:q0], 'Inter8', FS)
                            wq = tw(last[q0:], 'Inter8', FS)
                            yl = yy + (len(lines) - 1) * LH + 12
                            body += f'<rect x="{xs0:.1f}" y="{yl}" width="{wq * up:.1f}" height="5" fill="{CORAL}"/>'
                o += f'<g opacity="{k * cols_op:.3f}" transform="translate({-18 * (1 - k) if side == "S" else 18 * (1 - k):.1f},0)">{body}</g>'
            y[side] += len(lines) * LH + GAP
        # the gate stays through everything
        o = gate() + o
        # the one line across the gate
        lk = (step12(t) - T_ARMY) / 0.4
        if lk > 0:
            o += strip(960, 770, LINE, 78, prog=lk, rot=-1.2, anchor='middle')
        return {'t': {'BG': cam.layer(t, 0.5), 'MID': cam.layer(t, 0.8), 'FG': cam.layer(t, 1.0)}, 'h': {'ov': o}}

    print(f'ex_two_accounts: clip {dur:.2f} s, narration slot {slot:.2f} s, overrun {dur - slot:+.2f} s; zoom max {cam.zmax(0, dur):.3f}')
    R.check(dur)
    return S, frame, a, b, dur, slot, dict(T_IND=T_IND, T_RUM=T_RUM, T_ABS=T_ABS, T_ARMY=T_ARMY)


if __name__ == '__main__':
    S, frame, a, b, dur, slot, T = build()
    if '--stills' in sys.argv:
        print(still_only(S, frame, [T['T_IND'] + 1.5, T['T_ABS'] + 1.2, T['T_ARMY'] + 1.0, dur - 0.1]))
    else:
        finish(S, frame, STEM, a, b, [T['T_IND'] + 1.5, T['T_ABS'] + 1.2, T['T_ARMY'] + 1.0, dur - 0.2])
