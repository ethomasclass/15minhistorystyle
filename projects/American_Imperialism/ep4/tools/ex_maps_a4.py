"""Owner A (maps) for Ep 4: every map piece in EXPLAINERS_EP4.md's owner-A list. One file, one CLI. The look is the
series sheet (ex_maps4 / Ep 2-3 ex_maps); every time comes from the narration (Words4: the real words.json once a
chapter is recorded, the script estimate until then), never typed by hand.

  python -X utf8 ex_maps_a4.py <piece> --test 1.0 4.5    quick stills into ep4/build/<piece>/test
  python -X utf8 ex_maps_a4.py <piece> [<piece> ...]       render -> C:/15minhistory_renders/ep4/renders/2d/map/<piece>.mp4
  python -X utf8 ex_maps_a4.py all                         every piece
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_maps4 import *          # noqa: F401,F403


def timeline(stem, first, last):
    """slot + a Words4 relative to the slot start"""
    _, a, b = slot4(stem, first, last)
    return a, b, b - a, Words4(stem, t0=a)


def S_(m, name, fills, **kw):
    return base_stage(name, m, fills, **kw)


def std_frame(cam, m, ov_fn, attrs=None, wm_fn=None):
    """the usual frame: sheet + desk move with the cam, ov_fn(t, cs) -> screen overlay svg, attrs(t) -> {id: {attr}}"""
    x0, y0 = cam.state(0).x, cam.state(0).y

    def frame(t):
        cs = cam.state(t)
        out = {'t': {'SHEET': cs.tf, 'DESK': desk_tf(cs, 0.4, x0, y0)}, 'h': {'ov': ov_fn(t, cs)}, 'a': attrs(t) if attrs else {}}
        if wm_fn:
            out['h']['wmarks'] = wm_fn(t, cs)
        return out
    return frame


def P(m, cs, name, dy=0.0):
    x, y = cs.p(*m.xy(*(PL4[name] if isinstance(name, str) else name)))
    return x, y + dy


def op_attr(t, t0, d=0.4, lo=0.0, hi=1.0):
    return {'opacity': f'{lerp(lo, hi, clamp((t - t0) / d)):.3f}'}


# ================================================================ #6 ex_teller (ch 2)
def b_teller():
    STEM = 'ch02'
    a, b, slot, Wd = timeline(STEM, 'In 1898, before it went', 'to its people."')
    m = carib_sheet()
    T_WAR, T_PROM, T_CUBA, T_PEOPLE = Wd.at('to war with Spain'), Wd.at('promised in writing'), Wd.at('over Cuba,'), Wd.at('to its people.')
    fills = cfill(m, 'us', 0.0) + cfill(m, 'cuba', 0.0) + cfill(m, 'puerto_rico', 0.0)
    R = Reads('ex_teller')
    R.add('THE WAR WITH SPAIN, 1898', T_WAR + 0.4)
    QUOTE = ['TELLER AMENDMENT, APRIL 1898', '"leave the government and control', 'of the Island to its people"']
    R.add(' '.join(QUOTE), T_PROM + 0.4, key=True)
    DUR = fit_dur(R, slot)
    S = S_(m, 'ex_teller', fills, dur=DUR)
    CU = m.xy(-79.5, 21.5)
    cam = Cam([(0, CU[0] - 80, CU[1] + 40, 0.62), (DUR, CU[0] + 40, CU[1] + 10, 0.72)], drift=1.0)

    def ov(t, cs):
        tq = step12(t)
        o = strip(150, 210, 'The war with Spain, 1898', 56, (tq - T_WAR - 0.1) / 0.3)
        x, y = P(m, cs, (-78.5, 21.6))
        o += place(x - 40, y + 96, 'CUBA', 36, CREAM, op=fade(t, T_CUBA, 0.3), ls=8)
        x2, y2 = P(m, cs, 'San Juan')
        o += place(x2 + 10, y2 + 50, 'PUERTO RICO', 28, CREAM, op=fade(t, T_CUBA + 0.2, 0.3), ls=4)
        if t >= T_PROM + 0.1:
            body, w, h = card_label(QUOTE[1:], size=40, fill=CREAM, family='FellI', ls=0.5)
            s = pop(t, T_PROM + 0.1)
            o += g(560, 840, s, body + strip(-w / 2 - 6, -h / 2 - 22, QUOTE[0], 34, 1.0, safe=False), -1.2)
            # the highlighter over "to its people"
            hp = clamp((t - T_PEOPLE) / 0.4)
            if hp > 0:
                o += g(560, 840, s, f'<rect x="{-w / 2 + 40:.1f}" y="8" width="{(w - 80) * hp:.1f}" height="40" fill="{TEAL}" opacity="0.35"/>', -1.2)
        return o

    def attrs(t):
        return {'cf_us': op_attr(t, 0.2, 0.6, 0, 0.3), 'cf_cuba': op_attr(t, T_CUBA - 0.2, 0.4), 'cf_puerto_rico': op_attr(t, T_CUBA, 0.4)}

    frame = std_frame(cam, m, ov, attrs)
    stills = [0.3, T_CUBA + 0.6, T_PROM + 1.0, DUR - 0.2]
    return dict(S=S, frame=frame, stem=STEM, a=a, b=b, slot=slot, R=R, stills=stills,
                labels=['the backyard', 'war with Spain', 'Teller card', 'end'])


PIECES = {
    'ex_teller': b_teller,
}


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
        run_piece(spec, kind='map', test=test)
