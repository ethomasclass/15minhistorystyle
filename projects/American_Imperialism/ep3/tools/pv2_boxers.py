"""#50 desk_boxers, v3 (Dec 2, 2026): the Boxers as animated cut-out cards on the act II black grid (replaces the stereo-card
piece; the old render is kept as desk_boxers_old.mp4). Ellis: "a visualization of the Boxers ... just a cutout that's doing
some moving against a black background".

  * ground: the act II black grid (pv2_grid 'black'), pushed deeper (DESK_DIM), and a low red-orange glow that rises
    behind the figures on "a movement rose"
  * cards from the round 7 sets (tests/lookdev/assets/sprites/c_boxer00, c_boxer00b in the render repo):
      - the young Boxer (front, hero) cycles the drill stances pa1 horse stance > pa2 lunge > pa3 spear raised > pa4 knee
        raised, snapped on twos, each change on a stressed word; his rear (image-left) foot stays planted
      - two marching files in profile on the ea walk (contact / down / passing, one half-cycle looped): feet pinned (the
        support heel, then the rear toe at the next contact), so the step length IS the travel (264 px per step at card
        size); drawings held 3 / 3 / 6 frames so the body's speed is even. Mid file (7 men, ~390 px) and far file (~190 px,
        darker, always crossing). Each man has his own phase and a +-3 % size
      - the older Boxer (c_boxer00b s000) stands behind the hero, watching the drill
  * silhouette to colour: everyone starts as a dark card with a warm rim from the glow; the hero lights up on "the Boxers",
    the older man just after, the mid file on "martial arts", the far file only a little (depth)
  * labels as before: 1899, THE BOXERS / WHAT THE WEST CALLED THEM, "= martial arts", "attacked:" + the four targets;
    the real stereo half (LOC) sits small top-left at the start and lifts off before the targets list
  * no violence: they drill and march in the air; the hero faces the empty right of frame, away from every label

  python -X utf8 pv2_boxers.py            render -> C:/15minhistory_renders/ep3/renders/2d/v2/desk_boxers/desk_boxers.mp4
  python -X utf8 pv2_boxers.py --stills   stills only (ep3/build/desk_kit/)
"""
import os, sys, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cv2
from PIL import Image
import desk_kit
import rollout_v2
import desk_b2
from desk_kit import Scene, tape_card, ink_card, clamp, ease, W, H

SPR = os.environ.get('BOXER_SPRITES', 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep3-plan-068eb9/'
                     'tests/lookdev/assets/sprites')
if not os.path.isdir(os.path.join(SPR, 'c_boxer00')):
    SPR = 'C:/Imperialism-Video/tests/lookdev/assets/sprites'
OUT = rollout_v2.OUT
DESK_DIM = 0.42
GLOW_A, GLOW_B = np.array((255, 118, 42), np.float32), np.array((150, 28, 18), np.float32)   # core, edge
SIL = np.array((13, 9, 9), np.float32)
RIM = np.array((255, 128, 60), np.float32)
VIEW = 2900                        # world px across the frame (static camera): tapes at the usual desk size
WSC = W / VIEW

# ---------------------------------------------------------------- cards
_CACHE = {}


def cell(set_, name, s):
    """(rgb float, alpha float, rim mask float) of a cell at scale s (cached)"""
    k = (set_, name, round(s, 3))
    if k not in _CACHE:
        im = Image.open(os.path.join(SPR, set_, name + '.png')).convert('RGBA')
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.LANCZOS)
        a = np.asarray(im).astype(np.float32)
        al = a[..., 3] / 255
        rgb = a[..., :3]
        r = max(1, int(round(3 * s)))
        er = cv2.erode(al, np.ones((2 * r + 1, 2 * r + 1), np.uint8))
        rim = np.clip(al - er, 0, 1)
        rim = cv2.GaussianBlur(rim, (0, 0), max(0.6, r * 0.5)) * al
        _CACHE[k] = (rgb, al, rim)
    return _CACHE[k]


def put(fr, rgb, al, rim, x0, y0, L, glow, bright=1.0, rim_k=1.0):
    """composite a card with its top-left at (x0, y0): L 0 = dark silhouette, 1 = full colour; a warm rim from the glow"""
    h, w = al.shape
    x0, y0 = int(round(x0)), int(round(y0))
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X1 <= X0 or Y1 <= Y0:
        return
    sl = (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0))
    c = rgb[sl] * (np.array((1.04, 0.98, 0.93), np.float32) * bright)
    col = SIL * (1 - L) + c * L
    rk = rim[sl][..., None] * rim_k * glow * (1 - 0.55 * L)
    col = col * (1 - rk * 0.85) + RIM * rk * 0.85
    a = al[sl][..., None]
    reg = fr[Y0:Y1, X0:X1]
    reg[:] = reg * (1 - a) + col * a


def shadow(fr, cx, gy, w, op):
    """a soft contact shadow on the ground line under the feet"""
    w = max(8, int(w))
    h = max(4, int(w * 0.09))
    x0, y0 = int(cx - w), int(gy - h * 2)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + 2 * w), min(H, y0 + 4 * h)
    if X1 <= X0 or Y1 <= Y0:
        return
    yy, xx = np.mgrid[Y0:Y1, X0:X1].astype(np.float32)
    e = np.exp(-(((xx - cx) / (w * 0.55)) ** 2 + ((yy - gy) / h) ** 2) * 1.6)[..., None] * op
    fr[Y0:Y1, X0:X1] *= 1 - e


# feet, read off the cut cells (cell px at 680 standing): see NOTES_sprites.md "boxer00"
# drill: the rear (image-left) foot's ground-contact centre x and its sole row
DRILL_FOOT = {'pa1': (71, 568), 'pa2': (37, 565), 'pa3': (98, 732), 'pa4': (61, 729)}   # ground-contact centres
# march ea1 > ea2 > ea3 > ea1: pin x of the support foot in each drawing and the support sole row
# (checked by overlaying the drawings aligned on these pins: the back of the support heel, then the toe tip; in ea3 the
# swinging toe overlaps the support heel, so the foot's outline is no guide)
# ea1 heel strike 292, ea2 heel 227, ea3 heel 163 (158 + half its longer sole); next ea1 rear toe 118 = ea3 toe 253
WALK = [('ea1', 292, 696, 3), ('ea2', 227, 699, 3), ('ea3', 163, 706, 6)]     # holds ~ the travel of each drawing
STEP = 264                         # px per step at 680: 65 + 64 + 135 (ea3's sole is drawn ~12 px longer: pin split)
STEP_F = sum(n for *_, n in WALK)  # 12 frames = 0.5 s per step


def walker(fr, t, x_start, t0, gy, s, L, glow, bright, rim_k, fps):
    """one profile marcher: feet pinned. x_start = his support heel's world x at t0 (screen px)"""
    f = int(math.floor((t - t0) * fps))
    n, u = divmod(f, STEP_F)
    acc = 0
    for name, pin, sole, hold in WALK:
        if u < acc + hold:
            break
        acc += hold
    fw = x_start + n * STEP * s
    rgb, al, rim = cell('c_boxer00', name, s)
    x0 = fw - pin * s
    if x0 > W + 20 or x0 + al.shape[1] < -20:
        return
    shadow(fr, fw + 40 * s, gy, 150 * s, 0.35 * (0.4 + 0.6 * L))
    put(fr, rgb, al, rim, x0, gy - sole * s, L, glow, bright, rim_k)


# ---------------------------------------------------------------- the piece
def build():
    rollout_v2.setup('black')
    stem, a, b = desk_kit.slot('ch09_the_siege', 'In 1899, a movement', 'railway stations')
    sc = Scene('desk_boxers', stem, a, b)
    sc.out = os.path.join(OUT, 'desk_boxers')
    Wd = sc.W()
    fps = desk_kit.FPS
    T = {k: Wd.at(k) for k in ('1899', 'movement', 'rose', 'misery', 'West', 'called', 'members', 'the Boxers, because',
                               'because', 'practiced', 'martial arts', 'arts', 'The Boxers blamed', 'blamed', 'foreigners',
                               'attacked missionaries', 'missionaries', 'Chinese Christians', 'Christians', 'churches',
                               'railway stations', 'stations')}
    t_box = Wd.at('Boxers,')
    sc.dur = round(min(b - a + 0.35, b - a + rollout_v2.HOLD), 2)
    sc.push = 0.0
    sc.cam([(0, 2200, 1300, VIEW)])
    S = lambda x, y: (2200 + (x - W / 2) / WSC, 1300 + (y - H / 2) / WSC)       # screen px -> world px

    # labels (world items on the static camera)
    ph = sc.add(desk_b2.PH('ch07_company_of_boxers_tientsin_c1901.jpg', (0.105, 0.115, 0.497, 0.86), 640, seed=51, tone='sepia'),
                at=S(268, 330), rot=-3.0, t=0.05, exit=(T['blamed'] + 0.2, -1100, -200))
    ph.dim = lambda t: 0.18
    sc.add(tape_card('1899', 60, seed=3), at=S(150, 112), rot=-4, t=T['1899'] + 0.1, fall=0.25)
    desk_b2.tape_at(sc, 'THE BOXERS', S(400, 948), t_box + 0.05, 64, seed=8, sub='WHAT THE WEST CALLED THEM')
    desk_b2.note(sc, '= martial arts', S(310, 800), T['martial arts'] + 0.1, size=70)
    desk_b2.note(sc, 'attacked:', S(230, 236), T['attacked missionaries'] - 0.1, size=70, write=0.6)
    tl = [(T['missionaries'], 'MISSIONARIES'), (T['Chinese Christians'], 'CHINESE CHRISTIANS'), (T['churches'], 'CHURCHES'),
          (T['railway stations'], 'RAILWAY STATIONS')]
    for i, (t, s_) in enumerate(tl):
        desk_b2.tape_at(sc, s_, S(300 + (i % 2) * 18, 344 + i * 100), t + 0.05, 52, seed=20 + i, rot=(-1.5, 1.2, -0.8, 1.6)[i])
    desk_b2.credit(sc, 'COMPANY OF BOXERS, TIEN-TSIN, c. 1901 (LOC)', dur=3.5)

    # ---- the drill (snapped on twos at the stressed words; the rear foot planted)
    seq = [(0.0, 'pa1'), (T['movement'], 'pa2'), (T['misery'], 'pa3'), (T['West'], 'pa4'), (T['members'], 'pa1'),
           (t_box, 'pa2'), (T['practiced'], 'pa3'), (T['martial arts'], 'pa4'), (T['arts'] + 0.12, 'pa1'),
           (T['The Boxers blamed'], 'pa2'), (T['foreigners'], 'pa3'), (T['attacked missionaries'], 'pa4'),
           (T['missionaries'], 'pa1'), (T['Chinese Christians'], 'pa2'), (T['churches'], 'pa3'), (T['railway stations'], 'pa4'),
           (T['stations'] + 0.1, 'pa1')]
    seq = [(2 * round(t * fps / 2) / fps, c) for t, c in seq]
    HERO_X, HERO_G, HERO_S = 1150, 1010, 620 / 680
    OLD_X, OLD_G, OLD_S = 935, 952, 505 / 680

    def ramp(t, t0, d=0.5, lo=0.0, hi=1.0):
        return lo + (hi - lo) * ease((t - t0) / d)

    def glow_i(t):
        return 0.18 + 0.82 * ease((t - 0.2) / 2.6) + 0.08 * clamp((t - 3) / 10) + 0.025 * math.sin(t * 2.3) * math.sin(t * 0.9 + 1)

    yy, xx = np.mgrid[0:H // 4, 0:W // 4].astype(np.float32) * 4
    mid_x0 = [-260 - i * 340 for i in range(7)]
    mid_s = [390 / 680 * k for k in (1.0, 0.97, 1.03, 0.99, 1.02, 0.98, 1.01)]
    mid_t0 = [1.3 + p for p in (0.0, 0.21, 0.08, 0.29, 0.13, 0.25, 0.04)]                     # own phases (whole frames)
    far_n = 26
    far_s = [190 / 680 * (1 + 0.03 * math.sin(i * 2.1)) for i in range(far_n)]
    far_x0 = [1980 - i * 180 for i in range(far_n)]
    far_t0 = [-0.5 + 0.083 * ((i * 5) % 6) for i in range(far_n)]
    table_cache = {}

    def frame(t, table):
        if 'fr' not in table_cache:
            cx, cy, vw = sc.view(0)
            s = W / vw
            M = np.float32([[s, 0, W / 2 - cx * s], [0, s, H / 2 - cy * s]])
            table_cache['fr'] = cv2.warpAffine(table, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) * (1 - DESK_DIM)
        fr = table_cache['fr'].copy()
        # the glow: low, behind the hero, rising
        gi = glow_i(t)
        gy = 1180 - 150 * ease(t / 3.0)
        d = ((xx - 1080) / 1250) ** 2 + ((yy - gy) / 470) ** 2
        g = np.exp(-d * 1.7)
        g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
        col = GLOW_B + (GLOW_A - GLOW_B) * np.clip(g * 1.3, 0, 1)
        fr += col * g * gi * 0.62
        glow_here = clamp(gi)
        # the photo sits BEHIND every card (Ellis, Dec 2)
        cx, cy, vw = sc.view(t)
        s = W / vw
        light = (math.sin(t * 0.35) * 6, math.cos(t * 0.27) * 4)
        p = ph.pose(t)
        if p is not None:
            sc._draw(fr, ph, p, t, cx, cy, s, s, light)
        # far file: always crossing, dark, small
        Lf = ramp(t, T['blamed'] - 0.4, 1.0, 0.0, 0.28)
        for i in range(far_n):
            walker(fr, t, far_x0[i], far_t0[i], 598, far_s[i], Lf, glow_here * 0.7, 0.62, 0.7, fps)
        # mid file: enters on "movement", lit on "martial arts"
        Lm = ramp(t, T['martial arts'] - 0.1, 0.7, 0.0, 0.62)
        for i in range(7):
            walker(fr, t, mid_x0[i], mid_t0[i], 818, mid_s[i], Lm, glow_here * 0.9, 0.85, 0.85, fps)
        # the older Boxer, standing behind the hero, watching
        Lo = ramp(t, t_box + 0.25, 0.6, 0.0, 0.9)
        rgb, al, rim = cell('c_boxer00b', 's000', OLD_S)
        shadow(fr, OLD_X, OLD_G, 150 * OLD_S * 1.3, 0.45)
        put(fr, rgb, al, rim, OLD_X - al.shape[1] / 2, OLD_G - 683 * OLD_S, Lo, glow_here, 0.95, 1.0)
        # the hero: the drill
        c = [cc for tt, cc in seq if tt <= t + 1e-6][-1]
        fx, sole = DRILL_FOOT[c]
        rgb, al, rim = cell('c_boxer00', c, HERO_S)
        Lh = ramp(t, t_box - 0.1, 0.45)
        shadow(fr, HERO_X + 160 * HERO_S, HERO_G, 260 * HERO_S, 0.5)
        put(fr, rgb, al, rim, HERO_X - fx * HERO_S, HERO_G - sole * HERO_S, Lh, glow_here, 1.0, 1.0)
        # labels and overlays over the cards (the photo is already drawn behind them)
        for it in sc.items:
            if it is ph:
                continue
            p = it.pose(t)
            if p is not None:
                sc._draw(fr, it, p, t, cx, cy, s, s, light)
        for ov in sc.overlays:
            ov(fr, t, (cx, cy, s))
        return fr
    sc.frame = frame
    st = [0.6, T['misery'] + 0.2, t_box + 0.8, T['martial arts'] + 0.9, T['Chinese Christians'] + 0.3, sc.dur - 0.1]
    labels = ['silhouettes, glow rising', 'drill in silhouette', 'THE BOXERS: lit', '= martial arts', 'targets named', 'end hold']
    return sc, st, labels, seq


def run(stills_only=False):
    sc, st, labels, seq = build()
    if stills_only:
        return sc.render(stills=st, still_only=True)
    t0 = time.time()
    out = sc.render(stills=st)
    silent = os.path.join(desk_kit.BUILD, sc.name + '_silent.mp4')
    if os.path.exists(silent):
        os.remove(silent)
    msg = f'desk_boxers (v3 cards)\tblack\t{sc.dur:.2f}\t{sc.b - sc.a:.2f}\trender {time.time() - t0:.0f} s'
    print(msg, flush=True)
    open(rollout_v2.LOG, 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    print(run(stills_only='--stills' in sys.argv))
