"""Pilot v2 (Dec 2, 2026): an 1890s silver peso, flat vector, and stacks of them (FIXES_V2 item 13, desk_hongkong).

The coin face is the 1897 Philippine peso's REVERSE (crowned Spanish arms between the Pillars of Hercules, FILIPINAS
1897, UN PESO), simplified to flat shapes: no portrait (the obverse carries the boy king Alfonso XIII; no likenesses).
Three tones per surface (lit / shade / dark), the series' flat-shading rule.

  from pv2_pesos import coin_svg, stack_png
  stack_png(n_coins, seed)   -> transparent PNG of a hand-stacked pile (via svg_png.mjs, cached in build/pilot_v2/pesos/)
  python -X utf8 pv2_pesos.py   -> a check sheet
"""
import os, math, subprocess, hashlib
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
OUTP = os.path.join(EP3, 'build', 'pilot_v2', 'pesos')
os.makedirs(OUTP, exist_ok=True)

LIT, MID, SHADE, DARK, HI = '#e3e6e6', '#c3c8ca', '#9aa2a6', '#5a6267', '#f7f8f6'
R, TH, FS = 120, 15, 0.40          # coin radius, thickness, foreshortening of the face


def face(uid='f'):
    """the reverse, in a circle of radius R at 0,0 (unforeshortened)"""
    o = [f'<circle r="{R}" fill="{LIT}"/>',
         f'<circle r="{R - 7}" fill="none" stroke="{SHADE}" stroke-width="3"/>']
    for k in range(64):                                              # the beaded border
        a = k / 64 * 2 * math.pi
        o.append(f'<circle cx="{(R - 15) * math.cos(a):.1f}" cy="{(R - 15) * math.sin(a):.1f}" r="2.6" fill="{SHADE}"/>')
    # the legend on an arc
    o.append(f'<defs><path id="{uid}t" d="M {-(R - 34)} 0 A {R - 34} {R - 34} 0 0 1 {R - 34} 0"/>'
             f'<path id="{uid}b" d="M {-(R - 22)} 0 A {R - 22} {R - 22} 0 0 0 {R - 22} 0"/></defs>')
    o.append(f'<text font-family="Inter8" font-size="19" letter-spacing="3" fill="{DARK}"><textPath href="#{uid}t" '
             f'startOffset="50%" text-anchor="middle">FILIPINAS 1897</textPath></text>')
    o.append(f'<text font-family="Inter8" font-size="19" letter-spacing="4" fill="{DARK}"><textPath href="#{uid}b" '
             f'startOffset="50%" text-anchor="middle">UN PESO</textPath></text>')
    for sx in (-1, 1):
        cx, cy = sx * (R - 28), 4
        pts = ' '.join(f'{cx + (6 if j % 2 == 0 else 2.6) * math.sin(j * math.pi / 6):.1f},{cy - (6 if j % 2 == 0 else 2.6) * math.cos(j * math.pi / 6):.1f}' for j in range(12))
        o.append(f'<polygon points="{pts}" fill="{DARK}"/>')
    # the pillars
    for sx in (-1, 1):
        x = sx * 54
        o.append(f'<rect x="{x - 6}" y="-30" width="12" height="62" fill="{SHADE}"/>'
                 f'<rect x="{x - 10}" y="-36" width="20" height="7" fill="{DARK}"/><rect x="{x - 10}" y="31" width="20" height="7" fill="{DARK}"/>'
                 f'<path d="M {x - 14} -6 q {sx * 0} -8 28 0 q -14 10 -28 0z" fill="{MID}" stroke="{DARK}" stroke-width="2"/>')
        # roll-out v2: each pillar crowned, the PLUS / ULTRA scroll wound across it (as on the coin)
        o.append(f'<path d="M {x - 9} -38 l 2 -8 l 4 4 l 3 -6 l 3 6 l 4 -4 l 2 8 z" fill="{SHADE}" stroke="{DARK}" stroke-width="1.6"/>'
                 f'<text x="{x}" y="{-12 if sx < 0 else 18}" font-family="Inter8" font-size="7.5" fill="{DARK}" text-anchor="middle">'
                 f'{"PLUS" if sx < 0 else "ULTRA"}</text>')
    # the crowned shield, quartered
    o.append(f'<path d="M -30 -22 h 60 v 30 q 0 26 -30 34 q -30 -8 -30 -34z" fill="{MID}" stroke="{DARK}" stroke-width="3"/>'
             f'<path d="M 0 -22 v 64 M -30 6 h 60" stroke="{DARK}" stroke-width="2.4"/>'
             f'<rect x="-21" y="-14" width="12" height="13" fill="{SHADE}"/><rect x="9" y="12" width="12" height="13" fill="{SHADE}"/>'
             f'<circle cx="15" cy="-8" r="5" fill="{SHADE}"/><circle cx="-15" cy="18" r="5" fill="{SHADE}"/>'
             # Granada (the pomegranate point at the base) and the Bourbon escutcheon in the centre
             + f'<path d="M -12 30 q 12 -10 24 0 q -12 12 -24 0z" fill="{SHADE}" stroke="{DARK}" stroke-width="1.6"/>'
             + f'<ellipse cx="0" cy="6" rx="8" ry="10" fill="{LIT}" stroke="{DARK}" stroke-width="2"/>'
             + f'<circle cx="-3" cy="2" r="1.6" fill="{DARK}"/><circle cx="3" cy="2" r="1.6" fill="{DARK}"/><circle cx="0" cy="9" r="1.6" fill="{DARK}"/>')
    o.append(f'<path d="M -28 -26 l 6 -18 l 10 10 l 12 -16 l 12 16 l 10 -10 l 6 18 z" fill="{SHADE}" stroke="{DARK}" stroke-width="2.4"/>'
             f'<circle cy="-50" r="5" fill="{DARK}"/>')
    # a flat highlight sweep (the lit side)
    o.append(f'<path d="M {-R + 10} -30 A {R - 10} {R - 10} 0 0 1 -30 {-R + 10}" fill="none" stroke="{HI}" stroke-width="5" opacity="0.8"/>')
    return ''.join(o)


def coin(x, y, uid, top=True):
    """one coin seen from above at an angle: the edge band (reeded) and, on the top coin, the face"""
    e = R * FS
    o = [f'<g transform="translate({x:.1f},{y:.1f})">',
         f'<path d="M {-R} 0 v {TH} a {R} {e} 0 0 0 {2 * R} 0 v {-TH} z" fill="{SHADE}"/>',
         f'<path d="M {R * 0.35} {e * 0.94} v {TH} a {R} {e} 0 0 0 {R * 0.65} {-e * 0.94 - 0.0} v {-TH} z" fill="{DARK}" opacity="0.55"/>']
    for k in range(-R + 6, R - 4, 7):                                   # reeding on the edge
        yy = e * math.sqrt(max(0, 1 - (k / R) ** 2))
        o.append(f'<line x1="{k}" y1="{yy:.1f}" x2="{k}" y2="{yy + TH:.1f}" stroke="{DARK}" stroke-width="1.6" opacity="0.45"/>')
    if top:
        o.append(f'<g transform="scale(1,{FS})">{face(uid)}</g>')
    else:
        o.append(f'<ellipse rx="{R}" ry="{e}" fill="{MID}"/>')
    o.append(f'<ellipse rx="{R}" ry="{e}" fill="none" stroke="{DARK}" stroke-width="2.5"/></g>')
    return ''.join(o)


def stack_svg(n, seed=1):
    rng = np.random.default_rng(seed)
    Wd, Hd = 2 * R + 40, int(2 * R * FS + n * TH + 60)
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{Wd}" height="{Hd}">']
    base_y = Hd - 30 - R * FS - TH
    jit = 0.0
    for i in range(n):
        jit = float(np.clip(jit + rng.normal(0, 2.2), -9, 9))
        o.append(coin(Wd / 2 + jit, base_y - i * TH, f'c{seed}_{i}', top=(i == n - 1)))
    o.append('</svg>')
    return ''.join(o)


def stack_png(n, seed=1):
    s = stack_svg(n, seed)
    sig = hashlib.md5(s.encode()).hexdigest()[:8]
    p = os.path.join(OUTP, f'stack_{n}_{seed}_{sig}.png')
    if not os.path.exists(p):
        svg = p[:-4] + '.svg'
        open(svg, 'w', encoding='utf-8').write(s)
        subprocess.run(['node', os.path.join(HERE, 'svg_png.mjs'), svg, p], check=True)
    return p


if __name__ == '__main__':
    from PIL import Image
    ps = [stack_png(n, s) for n, s in ((9, 1), (14, 2), (6, 3), (11, 4), (17, 5))]
    ims = [Image.open(p) for p in ps]
    sh = Image.new('RGBA', (sum(i.width for i in ims) + 40, max(i.height for i in ims) + 20), (240, 140, 38, 255))
    x = 10
    for im in ims:
        sh.alpha_composite(im, (x, sh.height - im.height - 10)); x += im.width + 5
    sh.convert('RGB').save(os.path.join(OUTP, '_check.jpg'))
    print(os.path.join(OUTP, '_check.jpg'))
