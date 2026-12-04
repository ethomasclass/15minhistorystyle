"""Pilot v2 (Dec 2, 2026): existing desk pieces re-rendered on grid paper (FIXES_V2 items 11-13), samples for Ellis.

Nothing in desk_kit / desk_b1 / desk_b2 is edited: this file imports them and swaps, at run time,
  * the ground: desk_kit.tabletop -> pv2_grid.grid_array(colourway) (or the wood with the act's colour wash)
  * photos of people -> pv2_cut's halftone cutouts (the Ep 2 Hay treatment), by file name (PEOPLE)
  * on the orange colourway the orange label tape turns cream (orange on orange would vanish)
  * 24 fps, output to C:/15minhistory_renders/ep3/renders/2d/pilot_v2/
and adds desk_hongkong_pesos: #11 with the typed 400,000 PESOS slip replaced by stacks of 1897 silver pesos and a
count running up to 400,000.

  python -X utf8 pv2_desk.py aguinaldo:orange cixi:black taft_president:teal kipling:wood-orange hongkong_pesos:orange
  python -X utf8 pv2_desk.py --stills cixi:black
"""
import os, sys, time, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import desk_kit
import desk_b1, desk_b2
import pv2_grid, pv2_cut, pv2_pesos
from desk_kit import Scene, Card, read_time, stamp, ink_card, tape_card, ORANGE, CREAM, INK, clamp, ease_out, hexrgb
from PIL import Image

FPS = 24
OUT = desk_kit.no_d('C:/15minhistory_renders/ep3/renders/2d/pilot_v2')
STILLS = os.path.join(OUT, 'stills')
os.makedirs(STILLS, exist_ok=True)
CELL = 75                       # world px per grid cell (~48 px on screen at the usual 3000 px view)

# archival file -> cutout name (pv2_cut.PORTRAITS)
PEOPLE = {'ch04_aguinaldo_portrait_c1901.jpg': 'aguinaldo', 'ch09_cixi_portrait_c1903.jpg': 'cixi',
          'ch15_taft_president_1909.jpg': 'taft', 'ch03_aguinaldo_seated_1898.jpg': 'aguinaldo98',
          'ch05_mark_twain_1902.jpg': 'twain', 'ch06_andrew_carnegie_1905.jpg': 'carnegie'}
_photo = desk_kit.photo
_tabletop = desk_kit.tabletop
SCALE = {'cixi': 1.08, 'taft': 1.3, 'aguinaldo98': 0.78}               # a bust cutout is smaller than the whole print it replaces
DECAL_XY = {'aguinaldo': (60, 380)}               # stamps re-aimed onto the cutout (the print's spot is off the figure)


def photo_or_cut(path, width=1300, crop=None, seed=1, **k):
    n = PEOPLE.get(os.path.basename(path))
    if n is None:
        return _photo(path, width=width, crop=crop, seed=seed, **k)
    c = pv2_cut.cut_card(n, width=int(width * 0.92 * SCALE.get(n, 1.0)), seed=seed)
    if n in DECAL_XY:
        _dec = c.decal
        c.decal = lambda img, xy, t, **k: _dec(img, DECAL_XY[n], t, **k)
    return c


def setup(ground):
    """ground: 'orange' / 'black' / 'teal' (grid paper) or 'wood-<colourway>' (the wood with that act's wash)"""
    desk_kit.FPS = FPS
    if ground.startswith('wood'):
        way = ground.split('-')[1]
        table = pv2_grid.wash_wood(_tabletop(), way)
        desk_kit.tabletop = lambda: table
        people = False
    else:
        g = pv2_grid.grid_array(ground, desk_kit.WW, desk_kit.WH, cell=CELL)
        desk_kit.tabletop = lambda: g
        people = True
    for m in (desk_b1, desk_b2):
        m.photo = photo_or_cut if people else _photo
    fill = CREAM if ground == 'orange' else ORANGE
    tape_card.__defaults__ = (54, 5, fill, INK, 'Abril', None)
    d = list(desk_b2.tape_at.__defaults__)
    d[4] = fill
    desk_b2.tape_at.__defaults__ = tuple(d)


# ---------------------------------------------------------------- #11 with pesos
def desk_hongkong_pesos():
    """desk_b1.desk_hongkong, same layout and timings, with the slip swapped for five peso stacks dropping on
    "four hundred thousand pesos" and a count 0 -> 400,000 pinned above them; SPENT ON GUNS stamps the desk beside them"""
    from desk_b1 import (slot, flag_card2, note, PH, tape_at, ticket_card, hold_for, credit)
    stem, a, b = slot('ch03_the_ally', 'By the end of 1897', 'spent on guns')
    sc = Scene('desk_hongkong_pesos', stem, a, b)
    Wd = sc.W()
    t_nei, t_win, t_paid, t_sail, t_brit, t_400, t_spent = (Wd.at('neither side'), Wd.at('could win'), Wd.at('Spain paid'),
                                                           Wd.at('sailed to'), Wd.at('a British colony'),
                                                           Wd.at('four hundred thousand'), Wd.at('spent on guns'))
    sc.add(flag_card2('spain', 600, seed=91), at=(1180, 820), rot=-3, t=t_nei - 0.45, enter='slide', fall=0.8, slide=(-1500, 60))
    sc.add(flag_card2('kkk', 600, seed=92), at=(1880, 840), rot=2.5, t=t_nei - 0.45, enter='slide', fall=0.8, slide=(1700, -40))
    note(sc, 'stalemate, 1897', (1530, 1270), t_win - 0.05, 72, 0.8)
    sc.add(desk_b1.PH('ch03_aguinaldo_seated_1898.jpg', (0.1, 0.03, 0.9, 0.6), 720, seed=93, tone='silver'), at=(2900, 960),
           rot=2.5, t=t_paid - 0.35)
    tape_at(sc, 'PAID TO LEAVE', (2880, 1530), t_paid + 0.45, 56, seed=94, sub='SPAIN’S TERMS, DEC. 1897')
    sc.add(ticket_card(820, seed=95), at=(1350, 1640), rot=-4, t=t_sail - 0.35)
    tape_at(sc, 'A BRITISH COLONY', (1400, 1960), t_brit + 0.1, 50, seed=96, sub='ON THE COAST OF CHINA', rot=1)
    # the pesos: five stacks drop one after another as the number is said, the count runs up over them
    stacks = [(9, 1), (14, 2), (6, 3), (11, 4), (17, 5)]
    xs = [2180, 2500, 2820, 3140, 3460]
    t0 = t_400 - 0.25
    for i, ((n, s), x) in enumerate(zip(stacks, xs)):
        im = Image.open(pv2_pesos.stack_png(n, s))
        im = np.asarray(im.resize((int(im.width * 1.5), int(im.height * 1.5)), Image.LANCZOS)).astype(np.float32)
        c = Card(im[..., :3], im[..., 3] / 255, curl=0.0, seed=300 + i, thick=0.5)
        sc.add(c, at=(x, 2380 - c.h / 2), rot=0, t=t0 + i * 0.14, fall=0.32, hop=0.4)
    t_c = t0 + 0.1
    d_c = Wd.end('pesos') - t_c + 0.2
    desk_b2.wtext(sc, 2820, 1640, lambda t: desk_b2.counter(t, t_c, d_c, 400000), 170, t_c - 0.05, anchor='ma', fade=0.15)
    desk_b2.wtext(sc, 2820, 1830, 'SILVER PESOS', 62, t_c + 0.3, family='Plex', anchor='ma')
    t_st = t_spent + 0.15
    sc.add(ink_card(stamp('GUNS', top='SPENT ON', size=120, rot=-9, seed=98, color=(74, 30, 22))), at=(3780, 1700), t=t_st)
    sc.shake.append((t_st, 7))
    sc.dur = max(sc.dur, hold_for(t_st + 0.1, 'SPENT ON GUNS'))
    sc.cam([(0, 1560, 1100, 2700), (t_win + 0.6, 1600, 1130, 2800), (t_paid - 0.2, 2150, 1200, 3400),
            (t_sail + 0.2, 2150, 1330, 3450), (t_400 - 0.3, 2400, 1700, 3550), (sc.dur, 2420, 1720, 3450)])   # v2: wider and further left (the ticket/tape were cut)
    credit(sc, 'EMILIO AGUINALDO, c. 1898 (LOC) · FLAGS, TICKET AND 1897 PESOS DRAWN FOR THIS VIDEO', t0=t_paid + 0.4, dur=sc.dur)
    st = [t_win + 0.3, t_paid + 1.2, t_400 + 0.5, t_400 + 1.6, t_st + 0.4, sc.dur - 0.1]
    return sc, st, ['flags meet', 'PAID TO LEAVE', 'pesos dropping', '400,000', 'SPENT ON GUNS', 'end hold']


def get_piece(name):
    if name == 'hongkong_pesos':
        return desk_hongkong_pesos()
    key = 'desk_' + name
    if key in desk_b1.PIECES or hasattr(desk_b1, key):
        return getattr(desk_b1, key)()
    return getattr(desk_b2, key)()


def run(spec, stills_only=False):
    name, ground = spec.split(':')
    setup(ground)
    sc, st, labels = get_piece(name)
    tag = ground.replace('wood-', 'wood_')
    sc.name = f'desk_{name}_{tag}'
    sc.out = STILLS
    if stills_only:
        return sc.render(stills=st, still_only=True)
    t0 = time.time()
    tmp = sc.render(stills=st, log=[])
    final = os.path.join(OUT, os.path.basename(tmp))
    os.replace(tmp, final)
    silent = os.path.join(desk_kit.BUILD, sc.name + '_silent.mp4')
    if os.path.exists(silent):
        os.remove(silent)
    msg = f'{sc.name}: {sc.dur:.2f} s vs slot {sc.b - sc.a:.2f} s ({sc.dur - (sc.b - sc.a):+.2f}), render {time.time() - t0:.0f} s -> {final}'
    print(msg, flush=True)
    open(os.path.join(desk_kit.EP3, 'build', 'pilot_v2', 'render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    return final


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    for s in args:
        print(run(s, stills_only='--stills' in sys.argv))
