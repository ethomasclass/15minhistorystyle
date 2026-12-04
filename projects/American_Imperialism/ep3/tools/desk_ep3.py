"""Ep 3 desk pieces (owner B), on desk_kit (the Ep 3 port): real photographs as prints dropping onto Ep 1's wooden
tabletop, ink stamps pressed into the paper or the desk, the orange label tape, the teal hand, a slow push with
parallax. Each piece is keyed to its narration slot by words (desk_kit.slot -> ex_style3.slot3), never by typed times.

  python -X utf8 desk_ep3.py                     render every piece (mp4 + review stills) to renders/2d/desk/
  python -X utf8 desk_ep3.py aguinaldo           render that one
  python -X utf8 desk_ep3.py --stills aguinaldo  quick stills only (ep3/build/desk_kit/)
  python -X utf8 desk_ep3.py aguinaldo --out samples    into renders/2d/samples/ (+ a contact sheet)
"""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_kit import *   # noqa: F401,F403
from desk_kit import _wear

# real images in ep3/img/archival (crops as fractions of the file: x0, y0, x1, y1)
CROPS = dict(
    aguinaldo=('ch04_aguinaldo_portrait_c1901.jpg', (0.035, 0.115, 0.965, 0.93)),         # white suit, waist up, plate number off
    kawit_home=('ch03_aguinaldo_home_stereo_c1900.jpg', (0.098, 0.115, 0.488, 0.855)),  # the stereo's left half
)
INK_DARK = (52, 40, 32)
INK_BLUE = (40, 52, 92)


def P(key, width=1100, seed=1, **k):
    f, c = CROPS[key]
    return photo(ARC(f), width=width, crop=c, seed=seed, **k)


def credit(sc, text, t0=0.6, dur=4.0):
    """the small mono source line, bottom left inside the safe frame, on a dark plate (Ep 2's)"""
    def ov(fr, t, cam):
        op = 0.9 * clamp((t - t0) / 0.5) * (1 - clamp((t - t0 - dur) / 0.6))
        if op > 0.01:
            w = font('Plex', 28).getlength(text) + 28
            fr[984:1030, 92:int(min(1828, 92 + w))] *= 1 - 0.6 * op
            screen_text(fr, 106, 990, [text], 28, 'Plex', '#d8cfbd', op=op, shadow=False)
    sc.overlays.append(ov)


def hand(text, size=64, color=INK_TEAL, rot=-3, lines=None):
    return text_img(text, int(size * 1.9), 'Pen', color, rot=rot, lines=lines)


def note(sc, text, at, t, size=66, write=0.9, rot=-3):
    """the teal hand on the dark desk, written on, with a soft dark halo so it reads on wood"""
    it = sc.add(ink_card(hand(text, size, TEAL_HAND, rot=rot)), at=at, t=t)
    it.write = write
    it.halo = True
    return it


PIECES = {}


def piece(fn):
    PIECES[fn.__name__] = fn
    return fn


# ================================================================ #7 ch 3: Aguinaldo, MAYOR OF KAWIT, AGE 25
@piece
def aguinaldo():
    """#7 desk_aguinaldo (ch 3 "Emilio Aguinaldo grew up in Kawit, a small town on Manila Bay, and at twenty-five he
    became its mayor."): the portrait (the print #5 reveals) is already on the desk and the camera settles on it; the
    name tape lands; on "Kawit" a print of his family's house in Kawit drops beside it (the Keystone stereo, one half),
    tape KAWIT, ON MANILA BAY; on "twenty-five" a coral stamp hits the desk: MAYOR OF KAWIT / AT AGE 25. The portrait
    is c. 1901 (he is about 32 in it): the tape says so."""
    stem, a, b = slot('ch03_the_ally', 'Emilio Aguinaldo grew up', 'became its mayor')
    sc = Scene('desk_aguinaldo', stem, a, b)
    Wd = sc.W()
    t_name, t_kawit, t_bay, t_25, t_mayor = (Wd.at('Emilio Aguinaldo'), Wd.at('Kawit'), Wd.at('Manila Bay'),
                                             Wd.at('twenty-five'), Wd.at('its mayor'))
    # the portrait lies at left of centre; the house print and its tape to the right; the stamp between them, low
    PX, PY = 1700, 1270
    p = sc.add(P('aguinaldo', 1180, seed=34, tone='silver'), at=(PX, PY), rot=-2.5, t=-0.6)
    sc.add(tape_card('EMILIO AGUINALDO', 58, seed=4, sub='PHOTOGRAPHED c. 1901'), at=(PX - 60, PY + 640), rot=-2.0,
           t=t_name + 0.35, fall=0.25)
    h = sc.add(P('kawit_home', 1000, seed=37, tone='sepia', damage=0.9), at=(2840, 1130), rot=3.2, t=t_kawit - 0.35)
    h.depth = 1.08                                   # it lies on top of a stack: a touch more parallax
    sc.add(tape_card('KAWIT, ON MANILA BAY', 54, seed=6, sub='HIS HOME TOWN'), at=(2900, 1745), rot=1.8,
           t=t_bay - 0.05, fall=0.25)
    # the stamp is pressed into the portrait's paper, low right, over the white suit (coral ink reads on it)
    t_st = t_25 + 0.12
    p.decal(stamp('MAYOR', top='OF KAWIT', bottom='AT AGE 25', size=112, rot=-8, seed=9), (250, 330), t=t_st, press=0.1)
    sc.shake.append((t_st, 7))
    # the camera: on the portrait (the match from #5), then out and over to take in the house print, then a slow
    # settle onto the stamp
    sc.cam([(0, PX + 40, PY + 40, 2900), (t_kawit - 0.5, PX + 100, PY + 40, 3000), (t_kawit + 0.9, 2280, 1330, 3400),
            (t_25 - 0.2, 2270, 1330, 3350), (t_25 + 0.6, 2230, 1345, 3200)])
    sc.dur = max(sc.dur, t_st + 0.1 + read_time('MAYOR OF KAWIT AT AGE 25'))
    sc.cam(sc.keys + [(sc.dur, 2220, 1350, 3120)])
    credit(sc, 'EMILIO AGUINALDO, c. 1901 (BAIN COLL., LOC) · THE HOME OF AGUINALDO, KEYSTONE STEREO (LOC)', dur=sc.dur)
    stills = [0.5, t_name + 1.0, t_kawit + 0.9, t_bay + 0.9, t_st + 0.5, sc.dur - 0.1]
    labels = ['the portrait (from #5)', 'name tape', 'Kawit: the house print drops', 'KAWIT, ON MANILA BAY',
              'MAYOR stamp hits', 'end hold']
    return sc, stills, labels


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    kind = None
    if '--out' in sys.argv:
        kind = sys.argv[sys.argv.index('--out') + 1]
        args = [x for x in args if x != kind]
    names = args or list(PIECES)
    log = []
    for n in names:
        sc, st, labels = PIECES[n]()
        if kind:
            sc.out = out_dir(kind)
        if '--stills' in sys.argv:
            print(sc.render(stills=st, still_only=True))
            continue
        import time
        t0 = time.time()
        out = sc.render(stills=st, log=log, splits=getattr(sc, 'splits', None))
        print(f'{n}: rendered in {time.time() - t0:.0f} s -> {out}')
        paths = [os.path.join(sc.out, f'{sc.name}_{ts:05.2f}.png') for ts in st]
        cs = contact_sheet(paths, os.path.join(sc.out, f'{sc.name}_contact.jpg'), cols=3, w=640,
                           labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(st, labels)])
        print('contact', cs)
    if log:
        os.makedirs(BUILD, exist_ok=True)
        open(os.path.join(BUILD, 'render_log.txt'), 'a').write('\n'.join(log) + '\n')
