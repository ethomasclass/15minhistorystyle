"""Roll-out v2 (Dec 2, 2026): every Ep 3 desk piece re-rendered in the approved pilot v2 look (FIXES_V2 section B).

  * grid paper per act: orange ch 1-6, black ch 7-13, teal ch 14-15 (pv2_grid); the wood stays only for real documents
    and pages (cap_ceasefire, desk_kipling, desk_insurrection, desk_long_bow, desk_howling), with the act's colour wash
    at WASH_K (stronger than the pilot's 0.22, which barely showed on the warm wood)
  * every photo of an individual -> pv2_cut halftone cutout (PEOPLE below; group/room photos stay prints)
  * fitted to the slot: a piece ends at most HOLD s after its narration. Longer pieces keep their timing up to
    (cap - RAMP) and the rest of the timeline is sped up to land on the cap (fit())
  * fixes: the pesos desk (labels cut at the left: camera in pv2_desk), Kipling (the McClure's page slid down clear of
    the red quote lines), the teal hand turns cream on the teal grid
  * 24 fps, output C:/15minhistory_renders/ep3/renders/2d/v2/<piece>/<piece>.mp4 (+ stills), same names as v1

  python -X utf8 rollout_v2.py desk_hay desk_otis ...      (render)     --stills (stills only)    --list
"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desk_kit, desk_ep3
import desk_b1, desk_b2, desk_finish
import pv2_desk, pv2_grid

OUT = desk_kit.no_d('C:/15minhistory_renders/ep3/renders/2d/v2')
LOG = os.path.join(desk_kit.EP3, 'build', 'v2', 'desk_log.txt')
HOLD, RAMP, WASH_K = 0.4, 2.5, 0.46

# piece: ground (grid colourway, or wood-<act colourway>)
PIECES = {
    'desk_come_back': 'orange', 'desk_aguinaldo': 'orange', 'desk_hongkong': 'orange', 'desk_play': 'orange',
    'cap_ceasefire': 'wood-orange', 'desk_hay': 'orange', 'desk_mckinley': 'orange', 'desk_kipling': 'wood-orange',
    'desk_league': 'orange',
    'desk_insurrection': 'wood-black', 'desk_otis': 'black', 'ex_guerrilla': 'black', 'desk_long_bow': 'wood-black',
    'desk_boxers': 'black', 'desk_cixi': 'black', 'ex_eight_armies': 'black', 'ex_indemnity': 'black',
    'desk_doorstep': 'black', 'desk_captured_taft': 'black', 'desk_smith_waller': 'black', 'desk_howling': 'wood-black',
    'ex_toll': 'black', 'desk_liberty_bell': 'black', 'desk_over': 'black', 'desk_washington': 'black',
    'desk_bells': 'teal', 'desk_closed_door': 'teal', 'desk_1946': 'teal', 'desk_taft_president': 'teal',
}
pv2_desk.PEOPLE.update({
    'ch06_ben_tillman_c1905.jpg': 'tillman', 'ch11_littleton_waller_portrait.jpg': 'waller',
    'ch11_gen_j_franklin_bell_c1900.jpg': 'bell', 'ch10_wu_tingfang_washington_1900.jpg': 'wu',
    'ch03_john_hay_c1902.jpg': 'hay', 'ch05_grover_cleveland_1893.jpg': 'cleveland', 'ch05_kipling_portrait_1899.jpg': 'kipling',
    'ch05_mckinley_johnston_1897.jpg': 'mckinley', 'ch06_jane_addams_c1900.jpg': 'addams', 'ch08_gen_elwell_otis_c1899.jpg': 'otis',
    'ch06_gen_jacob_h_smith_c1902.jpg': 'smith', 'ch13_theodore_roosevelt_1902.jpg': 'roosevelt',
})
_TEAL_HAND = desk_ep3.TEAL_HAND


def setup(ground):
    pv2_desk.setup(ground if not ground.startswith('wood') else 'black')     # tape colours etc.
    if ground.startswith('wood'):
        way = ground.split('-')[1]
        table = pv2_grid.wash_wood(pv2_desk._tabletop(), way, k=WASH_K)
        desk_kit.tabletop = lambda: table
        if way == 'orange':
            pv2_desk.setup.__globals__['tape_card'].__defaults__ = (54, 5, desk_kit.ORANGE, desk_kit.INK, 'Abril', None)
            d = list(desk_b2.tape_at.__defaults__); d[4] = desk_kit.ORANGE; desk_b2.tape_at.__defaults__ = tuple(d)
    for m in (desk_b1, desk_b2, desk_finish):
        m.photo = pv2_desk.photo_or_cut                 # cutouts on wood too (every photo of an individual)
    for m in (desk_b1, desk_b2, desk_finish):            # source lines fade after 3.5 s (they sat under late tapes)
        m.credit = lambda sc, text, t0=0.6, dur=4.0: desk_ep3.credit(sc, text, t0=t0, dur=min(dur, 3.5))
    desk_ep3.TEAL_HAND = (244, 239, 230) if ground == 'teal' else _TEAL_HAND


def build(name):
    if name == 'desk_hongkong':
        return pv2_desk.desk_hongkong_pesos()
    for m in (desk_b1, desk_b2, desk_finish):
        if name in m.PIECES:
            return m.PIECES[name]()
    raise KeyError(name)


def fit(sc, st):
    """end at most HOLD s after the narration: keep the timeline up to cap - RAMP, speed the rest up to land on cap"""
    slot = sc.b - sc.a
    cap = slot + HOLD
    d0 = sc.dur
    if d0 <= cap + 1e-3 or slot <= 0.05:          # silent inserts (cap_ceasefire) keep their own length
        return st, d0, 1.0
    late = max(0.0, cap - min(RAMP, cap * 0.4))
    k = (d0 - late) / (cap - late)
    finv = lambda t: t if t <= late else late + (t - late) * k
    f = lambda t: t if t <= late else late + (t - late) / k
    frame0 = sc.frame

    def frame(t, table):                 # evaluated on the original timeline (sc.dur too: dips, the push)
        sc.dur = d0
        try:
            return frame0(min(d0, finv(t)), table)
        finally:
            sc.dur = cap
    sc.frame = frame
    sc.dur = cap
    return [min(cap - 0.05, f(t)) for t in st], d0, k


def fixups(name, sc):
    if name == 'desk_kipling':
        # the McClure's page sat under the red quote lines: slide it down clear of the band
        for it in sc.items:
            if abs(it.at[0] - 2100) < 2 and abs(it.at[1] - 1450) < 2:
                it.at = (2150, 1700)
            elif abs(it.at[1] - 2140) < 2:                    # the name tape sat on the credit line
                it.at = (it.at[0], 2050)
        for it in sc.items:                                   # Kipling's cutout clear of the band too
            if abs(it.at[0] - 1100) < 2 and abs(it.at[1] - 1450) < 2:
                it.at = (1100, 1590)
    if name == 'ex_toll':
        # VIOLENCE / HUNGER / DISEASE ran into the FILIPINO SOLDIERS line: move the three tapes right
        ys = {}
        for it in sc.items:
            ys.setdefault(round(it.at[1], 1), []).append(it)
        for row in ys.values():
            xs = sorted(it.at[0] for it in row)
            if len(row) == 3 and abs((xs[1] - xs[0]) - (xs[2] - xs[1])) < 1:
                dx = (xs[1] - xs[0]) / 290 * 110
                for it in row:
                    it.at = (it.at[0] + dx, it.at[1])
    if name == 'desk_hongkong':
        # the seated Aguinaldo cutout lost its head off the top of frame once the camera went to the pesos
        for it in sc.items:
            if abs(it.at[0] - 2900) < 2 and abs(it.at[1] - 960) < 2:
                it.at = (2900, 1230)


def run(name, stills_only=False):
    ground = PIECES[name]
    setup(ground)
    sc, st, labels = build(name)
    fixups(name, sc)
    st, d0, k = fit(sc, st)
    sc.name = name
    sc.out = os.path.join(OUT, name)
    os.makedirs(sc.out, exist_ok=True)
    if stills_only:
        return sc.render(stills=st, still_only=True)
    t0 = time.time()
    out = sc.render(stills=st)
    silent = os.path.join(desk_kit.BUILD, name + '_silent.mp4')
    if os.path.exists(silent):
        os.remove(silent)
    msg = (f'{name}\t{ground}\t{sc.dur:.2f}\t{sc.b - sc.a:.2f}\twas {d0:.2f}\tspeed-up {k:.2f}x over the last '
           f'{min(RAMP, (sc.b - sc.a + HOLD) * 0.4):.1f} s\t{time.time() - t0:.0f} s')
    print(msg, flush=True)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    open(LOG, 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--list' in sys.argv:
        print('\n'.join(f'{k}\t{v}' for k, v in PIECES.items()))
    for n in args:
        print(run(n, stills_only='--stills' in sys.argv))
