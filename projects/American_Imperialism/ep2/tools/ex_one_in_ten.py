"""#4 one_in_ten (ch 3): "At least a hundred and fifty thousand Cubans died in Weyler's camps, which was roughly one in every
ten people on the island."
Plain and quiet. Ten flat coral figures stand in a row on the desk (silhouettes cut from the Ep 2 farm-family cards, so
they are the same people the chapter has been following); AT LEAST 150,000 above. On "one in every ten" one figure
simply greys. No death imagery. Held a beat longer than the line.
  python ep2/tools/ex_one_in_ten.py [--stills]
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_diag import *   # noqa: F401,F403
from PIL import Image

STEM = 'ch03_cuba_s_war'
SPR = 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/lookdev/assets/sprites'
# (sprite, mirror, height scale): adults and children, mixed, facing either way
ROW = [('c_farm_m/ta2', 0, 1.0), ('c_farm_w/fa1', 1, 0.98), ('c_child/fa1', 0, 0.66), ('c_farm_w/tb1', 0, 0.97),
       ('c_farm_m/fa1', 1, 1.0), ('c_child/tb1', 1, 0.64), ('c_farm_w/fa1', 0, 0.96), ('c_farm_m/ta2', 1, 0.99),
       ('c_child/fa1', 1, 0.62), ('c_farm_w/tb1', 1, 0.98)]
GREY_I = 6                       # the figure that greys (a woman, a little right of centre)


def silhouettes(d):
    """flat one-colour cut-outs of each sprite (coral, and the grey one), saved beside the frames"""
    out = []
    for i, (sp, mir, hs) in enumerate(ROW):
        im = Image.open(os.path.join(SPR, sp + '.png')).convert('RGBA')
        bb = im.getchannel('A').point(lambda v: 255 if v > 40 else 0).getbbox()
        im = im.crop(bb)
        if mir:
            im = im.transpose(Image.FLIP_LEFT_RIGHT)
        a = im.getchannel('A')
        paths = {}
        for nm, col in (('c', CORAL), ('g', GREY)):
            rgb = tuple(int(col[k:k + 2], 16) for k in (1, 3, 5))
            fl = Image.new('RGBA', im.size, rgb + (0,))
            fl.putalpha(a)
            p = os.path.join(d, f'fig{i}{nm}.png')
            fl.save(p)
            paths[nm] = os.path.basename(p)
        out.append((paths, im.size, hs))
    return out


def build():
    W0 = Words2(STEM)
    a = W0.at('At least a hundred') - 0.4
    b = W0.at('American newspapers') - 0.12
    Wd = Words2(STEM, t0=a)
    T_NUM, T_DIED, T_TEN = Wd.at('a hundred and fifty'), Wd.at('Cubans died'), Wd.at('one in every ten')
    slot = b - a

    R = Reads()
    R.add('AT LEAST 150,000', T_NUM + 0.5, key=True, size=110)
    R.add("CUBANS DIED IN WEYLER'S CAMPS", T_DIED + 0.5, size=40)
    T_GREY = T_TEN + 0.1
    R.add('ROUGHLY ONE IN EVERY TEN PEOPLE ON THE ISLAND', T_GREY + 0.6, key=True, size=40)
    dur = max(slot, R.min_end() + 0.6)               # 'held a beat longer than needed'
    S = stage3('ex_one_in_ten', dur, grain=0.3)
    figs = silhouettes(S.dir)
    cam = Cam([(0, 960, 560, 1.0), (dur, 960, 580, 1.06)])

    # the row: feet on one line, spaced evenly, a little larger than icon size so the shapes read as people
    FEET, HMAX, X0, X1 = 800, 290, 250, 1670
    xs = [X0 + (X1 - X0) * i / 9 for i in range(10)]
    mid = ''
    layers(S, desk2(), mid)

    def figure_at(i, t):
        (paths, (w, h), hs) = figs[i]
        fh = HMAX * hs
        fw = w * fh / h
        x = xs[i]
        k = smooth(t, 0.05 + i * 0.07, 0.6)          # the row fades up left to right, quietly
        if k <= 0:
            return ''
        dy = 10 * (1 - k)
        o = (f'<ellipse cx="{x:.1f}" cy="{FEET + 4}" rx="{fw * 0.42:.1f}" ry="9" fill="#000" opacity="{0.45 * k:.3f}" filter="url(#sh3)"/>'
             f'<image href="{paths["c"]}" x="{x - fw / 2:.1f}" y="{FEET - fh + dy:.1f}" width="{fw:.1f}" height="{fh:.1f}" opacity="{k:.3f}"/>')
        if i == GREY_I:
            gk = smooth(t, T_GREY, 1.4)
            if gk > 0:
                o += f'<image href="{paths["g"]}" x="{x - fw / 2:.1f}" y="{FEET - fh + dy:.1f}" width="{fw:.1f}" height="{fh:.1f}" opacity="{gk:.3f}"/>'
        return o

    def frame(t):
        o = ''
        for i in range(10):
            o += figure_at(i, t)
        # the number: quiet, bone, no strip; slides up a little as it fades in
        k = smooth(t, T_NUM, 0.5)
        o += txt(960, 300 + 14 * (1 - k), 'AT LEAST 150,000', 110, 'Abril', BONE, 'middle', op=k)
        k2 = smooth(t, T_DIED, 0.5)
        o += txt(960, 372 + 10 * (1 - k2), "CUBANS DIED IN WEYLER'S CAMPS", 40, 'Inter8', BONE_D, 'middle', op=k2, spacing=3)
        # under the row: the share, with a thin rule that draws under the grey figure first
        k3 = smooth(t, T_GREY + 0.1, 0.5)
        if k3 > 0:
            gx = xs[GREY_I]
            o += f'<rect x="{gx - 60 * k3:.1f}" y="{FEET + 30}" width="{120 * k3:.1f}" height="4" fill="{GREY}" opacity="{k3:.3f}"/>'
        o += txt(960, FEET + 112 + 10 * (1 - k3), 'ROUGHLY ONE IN EVERY TEN PEOPLE ON THE ISLAND', 40, 'Inter8', CREAM, 'middle', op=k3, spacing=2)
        return {'t': {'BG': cam.layer(t, 0.5), 'FG': cam.layer(t, 1.0)}, 'h': {'ov': o}}

    print(f'ex_one_in_ten: clip {dur:.2f} s, narration slot {slot:.2f} s, overrun {dur - slot:+.2f} s; zoom max {cam.zmax(0, dur):.3f}')
    R.check(dur)
    return S, frame, a, b, dur, slot


if __name__ == '__main__':
    S, frame, a, b, dur, slot = build()
    if '--stills' in sys.argv:
        print(still_only(S, frame, [1.0, 3.6, 6.4, dur - 0.1]))
    else:
        finish(S, frame, STEM, a, b, [1.2, 3.8, 6.6, dur - 0.2])
