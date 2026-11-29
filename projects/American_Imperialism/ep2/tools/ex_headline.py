"""#5 headline (ch 4): "The fight between Pulitzer and Hearst produced a certain kind of news. True stories got stretched,
rumors got printed as facts, and the headlines kept getting bigger. People called it yellow journalism, after a cartoon
kid in a yellow nightshirt."
One front page lies on the desk (an invented, neutral masthead; every headline and story is bars, no readable words).
A small sober headline in one column grows across three steps, bigger and blacker each time, to a full-width banner,
and a dramatic drawing prints in under it (Flow plate expl_frontpage_drawing.jpg, multiplied into the newsprint like
ink). On "yellow journalism" a label strip; on "a cartoon kid in a yellow nightshirt" the Yellow Kid (Flow plate
expl_yellow_kid.jpg, the peeking pose, keyed off green; after R. F. Outcault's 1896 character) leans out from behind
the page's edge.
  python ep2/tools/ex_headline.py [--stills]
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_diag import *   # noqa: F401,F403
import numpy as np
from PIL import Image

STEM = 'ch04_the_newspaper_war'
FLOW = os.path.join(XS.EP2, 'flow', 'in')
NEWS, NEWS_D = '#eee5cf', '#d9ceb4'
PCX, PCY, PW, PH = 920, 548, 760, 960            # the page: centre and size (page px; drawn rotated a touch)
ROT = -1.6


def kid_png(d):
    """the peeking Yellow Kid, keyed off the plate's #00FF00 (with a light despill), cropped to his outline"""
    p = os.path.join(FLOW, 'expl_yellow_kid.jpg')
    out = os.path.join(d, 'kid.png')
    if not os.path.exists(p):
        return None, None
    im = np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
    r, g_, b = im[..., 0], im[..., 1], im[..., 2]
    a = np.clip(1 - ((g_ - np.maximum(r, b)) - 30) / 60, 0, 1)
    g2 = np.minimum(g_, np.maximum(r, b) + 10)
    k = Image.fromarray(np.dstack([r, g2, b, a * 255]).astype(np.uint8)).crop((530, 95, 875, 745))
    k = k.crop(k.getchannel('A').point(lambda v: 255 if v > 30 else 0).getbbox())
    k.save(out)
    return 'kid.png', k.size


def drawing_png(d):
    p = os.path.join(FLOW, 'expl_frontpage_drawing.jpg')
    if not os.path.exists(p):
        return None
    im = Image.open(p).convert('L')
    # tone the two-ink drawing into newsprint ink: near-black ink, paper becomes the page colour (multiplied in)
    from PIL import ImageOps
    im = ImageOps.colorize(ImageOps.autocontrast(im, cutoff=1), black='#1c1915', white='#fffaf0')
    im.save(os.path.join(d, 'drawing.jpg'), quality=90)
    return 'drawing.jpg'


def build():
    W0 = Words2(STEM)
    a = W0.at('The fight between Pulitzer') - 0.35
    b = W0.at('The most famous story') - 0.15
    Wd = Words2(STEM, t0=a)
    T_KIND, T_TRUE, T_RUM = Wd.at('a certain kind of news'), Wd.at('True stories'), Wd.at('rumors got printed')
    T_BIG, T_BIGGER = Wd.at('the headlines kept getting'), Wd.at('bigger', 1)
    T_YJ, T_KID = Wd.at('yellow journalism'), Wd.at('a cartoon kid')
    slot = b - a

    R = Reads()
    R.add('The Penny Paper', 0.6, size=78)
    R.add('NEW YORK · 1897 · ONE CENT', 0.6, size=28)
    R.add('YELLOW JOURNALISM', T_YJ + 0.35, size=54)
    R.add('THE YELLOW KID, 1896', T_KID + 0.5, size=30)
    R.add('AFTER R. F. OUTCAULT', T_KID + 0.5, size=28)
    dur = max(slot, R.min_end() + 0.3)

    S = stage3('ex_headline', dur, grain=0.35)
    KID, KSZ = kid_png(S.dir)
    DRAW = drawing_png(S.dir)
    layers(S, desk2(), '')
    cam = Cam([(0, 900, 545, 1.0), (T_TRUE, 905, 540, 1.015), (T_BIG + 0.4, 900, 520, 1.04), (T_YJ, 940, 535, 1.045), (dur, 1000, 548, 1.035)])

    # page-local coordinates: (0,0) is the page's top-left; content box
    M = 40
    CW = (PW - 2 * M - 2 * 24) / 3                   # three columns, 24 px gutters
    colx = [M + i * (CW + 24) for i in range(3)]
    TOP = 196                                         # first line below the masthead rules
    # the headline at each step: (x, y_top, width, bar height, line gap, n lines, ink)
    STEPS = [(colx[0], TOP + 6, CW, 13, 10, 2, '#6f685c'),
             (colx[0], TOP + 6, 2 * CW + 24, 26, 14, 2, '#3a352e'),
             (colx[0], TOP + 6, PW - 2 * M, 44, 16, 2, '#1d1a16'),
             (M - 6, TOP + 2, PW - 2 * M + 12, 92, 20, 2, '#0e0c0a')]
    T_STEP = [0.0, T_TRUE + 0.15, T_RUM + 0.15, T_BIG + 0.35]
    rnd = random.Random(11)
    # each headline line is 'words' of blocky pseudo-letters (widths in em, and a counter shape: 0 none, 1 hole, 2 notch)
    LINES = [[[(rnd.uniform(0.5, 0.78), rnd.choice((0, 0, 1, 2))) for _ in range(rnd.randint(3, 6))] for _ in range(rnd.choice((3, 4)))]
             for _ in range(2)]
    def head_at(t):
        """interpolated headline geometry (eased, smooth) between the steps"""
        s = max(i for i, ts in enumerate(T_STEP) if t >= ts)
        if s == 0:
            A = B = STEPS[0]; u = 1.0
        else:
            A, B = STEPS[s - 1], STEPS[s]; u = back_ease((t - T_STEP[s]) / 0.55)
        lerp = lambda p, q: p + (q - p) * u
        x, y, w, h, gp = (lerp(A[i], B[i]) for i in range(5))
        ink = B[6] if u > 0.5 else A[6]
        return x, y, w, h, gp, ink, s, u

    def headline(t):
        x, y, w, h, gp, ink, s, u = head_at(t)
        k0 = smooth(t, T_KIND - 0.3, 0.6)             # the first small headline inks in on "a certain kind of news"
        if k0 <= 0:
            return '', y
        o = ''
        for li in range(2):
            words = LINES[li]
            sp, wsp = 0.1, 0.45                       # letter and word spacing (em)
            nat = sum(sum(w_ for w_, _ in wd) + sp * (len(wd) - 1) for wd in words) + wsp * (len(words) - 1)
            lw = w * (1.0 if li == 0 else 0.8)
            em = lw / nat
            xx = x + (w - lw) / 2 if s >= 2 else x
            yy = y + li * (h + gp)
            for wd in words:
                for lwid, kind in wd:
                    ww = lwid * em
                    o += f'<rect x="{xx:.1f}" y="{yy:.1f}" width="{ww:.1f}" height="{h:.1f}" rx="{min(2.5, h * 0.06):.1f}" fill="{ink}"/>'
                    if h > 20 and kind == 1:
                        o += f'<rect x="{xx + ww * 0.32:.1f}" y="{yy + h * 0.28:.1f}" width="{ww * 0.36:.1f}" height="{h * 0.44:.1f}" fill="{NEWS}"/>'
                    elif h > 20 and kind == 2:
                        o += f'<rect x="{xx + ww * 0.34:.1f}" y="{yy + h * 0.5:.1f}" width="{ww * 0.32:.1f}" height="{h * 0.5 + 0.5:.1f}" fill="{NEWS}"/>'
                    xx += ww + sp * em
                xx += (wsp - sp) * em
        o = f'<g opacity="{k0:.3f}">{o}</g>'
        bottom = y + 2 * h + gp
        return o, bottom

    def body(t, hx, hy, hw, hbottom, dr_box):
        """grey text bars in three columns; lines under the headline or the drawing are pushed out of the way"""
        o = ''
        r2 = random.Random(5)
        for c in range(3):
            x0 = colx[c]
            yy = TOP + 6
            while yy < PH - 46:
                ln = CW * (r2.uniform(0.72, 1.0) if r2.random() < 0.85 else r2.uniform(0.3, 0.6))
                blocked = (hx - 4 <= x0 + CW and x0 <= hx + hw + 4 and yy < hbottom + 26)
                if dr_box and dr_box[1] - 10 <= yy <= dr_box[1] + dr_box[3] + 10:
                    blocked = True
                if not blocked:
                    o += f'<rect x="{x0:.1f}" y="{yy:.1f}" width="{ln:.1f}" height="7" fill="#8f877a" opacity="0.55"/>'
                yy += 17
                if r2.random() < 0.08:
                    yy += 17                          # a paragraph break
            if c < 2:                                 # column rules, broken round the headline and the drawing
                segs = [(max(TOP, hbottom + 16) if hx <= x0 + CW + 11 <= hx + hw else TOP, PH - 40)]
                if dr_box:
                    segs = [(segs[0][0], dr_box[1] - 12), (dr_box[1] + dr_box[3] + 26, PH - 40)]
                for y0_, y1_ in segs:
                    if y1_ > y0_:
                        o += f'<rect x="{x0 + CW + 11:.1f}" y="{y0_:.1f}" width="1.5" height="{y1_ - y0_:.1f}" fill="#8f877a" opacity="0.4"/>'
        return o

    def page(t):
        hx, hy, hw, hh, hg, ink, s, u = head_at(t)
        hl, hb = headline(t)
        # the drawing prints in under the banner on "bigger": an ink reveal from the top
        dr_box = None
        dk = smooth(t, T_BIGGER - 0.1, 0.8)
        o = ''
        if dk > 0:
            dw = PW - 2 * M
            dh = dw * 768 / 1376
            dy = hb + 30
            dr_box = (M, dy, dw, dh)
            if DRAW:
                o += (f'<clipPath id="drc"><rect x="{M}" y="{dy:.1f}" width="{dw}" height="{dh * dk:.1f}"/></clipPath>'
                      f'<image href="{DRAW}" x="{M}" y="{dy:.1f}" width="{dw}" height="{dh:.1f}" clip-path="url(#drc)" '
                      f'style="mix-blend-mode:multiply" opacity="0.94"/>')
            else:                                     # placeholder: a block of ink with a ship silhouette
                o += f'<rect x="{M}" y="{dy:.1f}" width="{dw}" height="{dh * dk:.1f}" fill="#1c1915"/>'
            o += f'<rect x="{M}" y="{dy + dh + 10:.1f}" width="{dw * 0.6:.1f}" height="7" fill="#5f5a52" opacity="{0.6 * dk:.3f}"/>'   # caption bar
        bod = body(t, hx, hy, hw, hb, dr_box)
        mast = (txt(PW / 2, 116, 'The Penny Paper', 78, 'Fell', '#141210', 'middle')
                + f'<rect x="{M}" y="138" width="{PW - 2 * M}" height="4" fill="#141210"/>'
                + txt(PW / 2, 172, 'NEW YORK · 1897 · ONE CENT', 28, 'Plex', '#3a352e', 'middle', spacing=1)
                + f'<rect x="{M}" y="184" width="{PW - 2 * M}" height="1.5" fill="#141210"/>')
        sheet = paper(PW, PH, NEWS, lift=1.0)
        return (f'<g transform="translate({PCX},{PCY}) rotate({ROT})">{sheet}<g transform="translate({-PW / 2},{-PH / 2})">'
                f'{bod}{hl}{o}{mast}</g></g>')

    def kid(t):
        if not KID:
            return ''
        u = clamp((t - T_KID + 0.05) / 0.55)
        if u <= 0:
            return ''
        e = back_ease(u, 1.2)
        kh = 560
        kw = KSZ[0] * kh / KSZ[1]
        x_end = PCX + PW / 2 - 150                     # his body stays behind the page's right edge; he leans out
        x = x_end - 230 * (1 - e)
        y = PCY + PH / 2 - kh + 10
        bob = 4 * math.sin(max(0, t - T_KID) * 2.2)
        return (f'<ellipse cx="{x + kw * 0.55:.1f}" cy="{y + kh - 4:.1f}" rx="{kw * 0.45:.1f}" ry="14" fill="#000" opacity="0.4" filter="url(#sh10)"/>'
                f'<image href="{KID}" x="{x:.1f}" y="{y + bob:.1f}" width="{kw:.1f}" height="{kh:.1f}"/>')

    def rival(t):
        st = max(0, max(i for i, ts in enumerate(T_STEP) if t >= ts) - 1)
        x, y, w, h, gp, _, ink = STEPS[st]
        u = smooth(t, T_STEP[st] if st > 0 else 0, 0.5)
        o = paper(PW, PH, '#ddd3bc', lift=0.5)
        o += f'<g transform="translate({-PW / 2},{-PH / 2})"><rect x="{M}" y="60" width="{PW - 2 * M}" height="60" fill="#3a352e"/>'
        o += f'<rect x="{M}" y="138" width="{PW - 2 * M}" height="4" fill="#3a352e"/>'
        for li in range(2):
            o += f'<rect x="{x:.1f}" y="{y + li * (h + gp):.1f}" width="{w * (1 if li == 0 else 0.7):.1f}" height="{h:.1f}" fill="#2a2620"/>'
        for c in range(3):
            for k in range(26):
                yy = y + 2 * h + gp + 30 + k * 22
                if yy < PH - 40:
                    o += f'<rect x="{colx[c]:.1f}" y="{yy:.1f}" width="{CW * 0.9:.1f}" height="8" fill="#8f877a" opacity="0.5"/>'
        o += '</g>'
        return f'<g transform="translate(40,640) rotate(7)" opacity="0.32">{o}</g>'

    def frame(t):
        o = ''
        o += rival(t)
        o += kid(t)                                    # behind the page: he leans out from behind its edge
        o += page(t)
        o += strip(PCX - PW / 2 + 10, PCY + PH / 2 - 20, 'YELLOW JOURNALISM', 54, prog=(step12(t) - T_YJ) / 0.35, rot=-3)
        kk = smooth(t, T_KID + 0.15, 0.35)
        if kk > 0:
            lx = PCX + PW / 2 + 150
            o += txt(lx, 500, 'THE YELLOW KID, 1896', 30, 'Inter8', '#ffd84a', op=kk)
            o += txt(lx, 542, 'AFTER R. F. OUTCAULT', 28, 'Plex', BONE_D, op=kk)
        return {'t': {'BG': cam.layer(t, 0.5), 'FG': cam.layer(t, 1.0)}, 'h': {'ov': o}}

    print(f'ex_headline: clip {dur:.2f} s, narration slot {slot:.2f} s, overrun {dur - slot:+.2f} s; zoom max {cam.zmax(0, dur):.3f}')
    print('plates:', 'kid' if KID else 'kid MISSING (placeholder)', '/', 'drawing' if DRAW else 'drawing MISSING (placeholder)')
    R.check(dur)
    return S, frame, a, b, dur, slot, dict(T_RUM=T_RUM, T_BIGGER=T_BIGGER, T_KID=T_KID)


def back_ease(u, s=0.9):
    return back_out(clamp(u), s)


if __name__ == '__main__':
    S, frame, a, b, dur, slot, T = build()
    ts = [3.0, T['T_RUM'] + 0.9, T['T_BIGGER'] + 1.4, dur - 0.15]
    if '--stills' in sys.argv:
        print(still_only(S, frame, ts))
    else:
        finish(S, frame, STEM, a, b, ts)
