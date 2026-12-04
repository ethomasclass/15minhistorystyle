"""Ep 3 finishing pass, the two desk pieces that waited on Ellis (Dec 2, 2026), on desk_kit / desk_ep3 / desk_b2
(imported, not edited):

  #60 desk_howling   ch 11 "General Smith also wanted no prisoners ... a howling wilderness."  Ellis: use the
                     cartoon as printed. The whole Evening Journal editorial page (masthead, caption, Davenport's
                     drawing, the "Criminals because..." line) lies on the desk as a document; a calm push; the court
                     record's words type onto a slip beside it in sync with the voice.
  #54 desk_doorstep  ch 9 "The Philippines was the doorstep to China, and the United States had just" (83.54-87.60,
                     scenes/ch9_BUILDSPEC.md): Puck's "The Open Door" (the stand-in for Hay's note, as #21) and the
                     door card standing up; an accelerating push into it that lands on CH9-4's T0 frame: the doorway
                     at x 0.31-0.69, y 0.12-0.90, leaves shut. CH9-4 opens them from T0 (f24, C 87.60).

  python -X utf8 desk_finish.py [desk_howling desk_doorstep]     render (narration under it, stills, contact, ffprobe)
  python -X utf8 desk_finish.py --stills desk_doorstep            stills only (ep3/build/desk_kit/)
"""
import os, sys, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from desk_ep3 import *          # noqa: F401,F403
from desk_kit import _wear
import desk_b2
from desk_b2 import DoorCard, tape_at, hold_for, ffprobe

PIECES = {}


def piece(fn):
    PIECES[fn.__name__] = fn
    return fn


def typed(text, size=64, color=INK_DARK):
    return text_img(text, size, 'Elite', color)


# ================================================================ #60 ch 11: the Journal page, as printed
@piece
def desk_howling():
    stem, a, b = slot('ch11_the_howling_wilderness', 'General Smith also wanted', 'howling wilderness')
    sc = Scene('desk_howling', stem, a, b, dark=0.12)
    Wd = sc.W()
    t_gen, t_np, t_int, t_must, t_how = (Wd.at('General Smith'), Wd.at('no prisoners'), Wd.at('the interior'),
                                         Wd.at('must be made'), Wd.at('a howling'))
    PX, PY, PW = 1500, 1300, 1900
    page = sheet(ARC('ch11_ny_journal_kill_every_one_over_ten_1902.jpg'), width=PW, seed=180, mult=0.95, damage=0.5, curl=0.35)
    sc.add(page, at=(PX, PY), rot=-1.2, t=-0.6)
    ph_ = page.h
    # the court record's words, typed onto a slip on the desk beside the page as they are spoken
    SW = 1050
    slip = desk_b2.typed_slip(['SMITH’S ORDERS, AS FOUND BY', 'HIS COURT-MARTIAL, 1902', ' ', ' ', ' ', ' '], width=SW, size=40,
                              seed=181, color=(120, 104, 88))
    sl = sc.add(slip, at=(3020, 1420), rot=1.8, t=t_int - 0.45, fall=0.4)
    lines = [('“THE INTERIOR OF SAMAR', t_int, 0.75), ('MUST BE MADE A', t_must, 0.55), ('HOWLING WILDERNESS.”', t_how, 0.6)]
    y0 = -slip.h / 2 + 64 + 40 * 1.38 * 2 + 40
    for i, (s, t0, wr) in enumerate(lines):
        f = font('Elite', 64)
        col = INK_CORAL if i == 2 else INK_DARK
        sl.decal(typed(s, 64, col), (-SW / 2 + 64 + f.getlength(s) / 2, y0 + i * 84), t=t0 + 0.05, write=wr, op=0.95)
    # reading: typed in sync with the voice, so it counts from the first typed word; and the last line gets 1.2 s
    t_full = t_how + 0.05 + 0.6
    sc.dur = max(sc.dur, t_int + read_time('THE INTERIOR OF SAMAR MUST BE MADE A HOWLING WILDERNESS'), t_full + 1.2)
    # the camera: the whole page, a calm push toward the caption and masthead on "no prisoners", then out and over to
    # take in the slip with the whole page still in frame
    top = PY - ph_ / 2
    sc.push = 0.02
    sc.cam([(0, PX, PY + 10, 3100), (t_np - 0.3, PX, top + ph_ * 0.34, 2450), (t_int - 0.5, PX + 60, top + ph_ * 0.36, 2400),
            (t_must, 2040, PY + 10, 3450), (sc.dur, 2060, PY + 15, 3400)])
    credit(sc, 'NEW YORK EVENING JOURNAL, MAY 5, 1902, EDITORIAL PAGE · CARTOON BY HOMER DAVENPORT (WIKIMEDIA COMMONS)',
           t0=0.4, dur=t_must - 0.9)
    credit(sc, 'SMITH’S ORDERS: S. DOC. 213, 57TH CONG., 2D SESS. (HIS COURT-MARTIAL RECORD)', t0=t_must + 0.2, dur=sc.dur)
    st = [0.4, t_np + 0.6, t_int - 0.4, t_must + 0.6, t_full + 0.2, sc.dur - 0.05]
    return sc, st, ['the whole page', 'push to the caption', 'masthead + caption', 'the slip types', 'HOWLING WILDERNESS',
                    'end hold']


# ================================================================ #54 ch 9: the doorstep, into CH9-4
class Door54(DoorCard):
    """#21's paper door card (same lintel, leaves, stock), with the opening cut to CH9-4's door: width 0.866 x height,
    so that the matched frame puts it at x 0.31-0.69, y 0.12-0.90. Standing square to the lens: no curl."""

    def __init__(self, width=760, seed=182, label='THE OPEN DOOR'):
        side, top_m, bot_m = 0.10, 0.30, 0.06
        ow = width * (1 - 2 * side)
        oh = ow / 0.866
        h = int(round(width * top_m + oh + width * bot_m))
        base = texture('tex_card_stock.jpg', width, h, seed=seed)
        self.t_shut, self.d = 1e9, 0.7
        self.ox0, self.ox1 = int(round(width * side)), int(round(width * side + ow))
        self.oy0, self.oy1 = int(round(width * top_m)), int(round(width * top_m + oh))
        inside = base.copy()
        inside[self.oy0:self.oy1, self.ox0:self.ox1] = base[self.oy0:self.oy1, self.ox0:self.ox1] * 0.18 + np.array([40, 30, 22]) * 0.5
        im = Image.new('L', (width, h), 0)
        dd = ImageDraw.Draw(im)
        dd.rectangle([self.ox0 - 14, self.oy0 - 14, self.ox1 + 14, self.oy1], outline=255, width=8)
        f = font('Abril', int(width * 0.085))
        dd.text((width / 2, self.oy0 * 0.5), label, font=f, fill=255, anchor='mm')
        a = np.asarray(im).astype(np.float32)[..., None] / 255
        self.base = inside * (1 - a * 0.85) + np.array([60, 46, 34], np.float32) * a * 0.85
        lw, lh = (self.ox1 - self.ox0) // 2, self.oy1 - self.oy0
        leaf = texture('tex_card_stock.jpg', lw, lh, seed=seed + 1) * 0.92 + np.array([10, 6, 0], np.float32)
        li = Image.new('L', (lw, lh), 0)
        ld = ImageDraw.Draw(li)
        for (y0, y1) in ((0.08, 0.45), (0.55, 0.92)):
            ld.rectangle([lw * 0.15, lh * y0, lw * 0.85, lh * y1], outline=255, width=5)
        la = np.asarray(li).astype(np.float32)[..., None] / 255
        self.leaf = leaf * (1 - la * 0.5) + np.array([70, 56, 40]) * la * 0.5
        self._key = None
        Card.__init__(self, self.base.copy(), np.ones((h, width), np.float32), curl=0.0, seed=seed)
        self._compose(0.0)
        _wear(self.rgb, self.alpha, np.random.default_rng(seed), creases=(1, 2), strength=0.4, stains=False)
        self.base = self.rgb.copy()
        self._compose(0.0)

    def image(self, t):          # shut for the whole piece: CH9-4 swings the leaves from T0
        return Card.image(self, t)


@piece
def desk_doorstep():
    stem = 'ch09_the_siege'
    _, a, _ = slot(stem, 'The Philippines was the doorstep', 'doorstep to China')
    W0 = Words3(stem)
    T0 = 87.60                       # CH9-4 f24: the cut, and the leaves start to open there (ch9_BUILDSPEC)
    sc = Scene('desk_doorstep', stem, a, T0)
    sc.dur = T0 - a
    sc.push = 0.0
    Wd = sc.W()
    t_ph, t_door, t_us = Wd.at('The Philippines was'), Wd.at('the doorstep'), Wd.at('and the United States had')
    DX, DY = 2600, 1250
    # the camera, written out (not eased keys): a log push that gathers speed and is still moving at the cut,
    # the way CH9-4's own push carries on through the door
    vw0, c0 = 3500.0, (2050.0, 1300.0)
    vw1 = None                       # solved below for the match frame

    door = Door54(760)
    # the matched frame: at t = dur, opening height 842.4 px (0.78 x 1080), centre x 0.50, centre y 0.51
    def solve():
        s0 = W / vw0
        # opening height on screen = oh * si, si = s * (s / s0) ** 0.12 (desk_kit parallax, depth 1)
        oh = door.oy1 - door.oy0
        target = 0.78 * H
        # si = s ** 1.12 / s0 ** 0.12  ->  s = (target / oh * s0 ** 0.12) ** (1 / 1.12)
        s = (target / oh * s0 ** 0.12) ** (1 / 1.12)
        si = s * (s / s0) ** 0.12
        dyc = (door.oy0 + door.oy1) / 2 - door.h / 2
        # screen y of the opening's centre = H/2 + (DY - cy) * s * (si/s) ** 0.5 + dyc * si  ->  0.51 H
        cy = DY - (0.51 * H - H / 2 - dyc * si) / (s * (si / s) ** 0.5)
        return W / s, cy
    vw1, cy1 = solve()

    t_last = (int(round(sc.dur * FPS)) - 1) / FPS     # the last frame written is the match frame

    def view(t):
        u = clamp(t / t_last)
        e = 0.35 * u + 0.65 * u ** 2.2           # slow at first (the 50 mm drift), quickening into the door
        vw = vw0 * (vw1 / vw0) ** e
        return c0[0] + (DX - c0[0]) * e, c0[1] + (cy1 - c0[1]) * e, vw
    sc.view = view
    sc.add(door, at=(DX, DY), rot=0.0, t=-0.6)
    # Hay's note is not in hand: Puck's "The Open Door" (May 1899) stands in for it, as in #21
    sc.add(photo(ARC('ch04_puck_the_open_door_1899.jpg'), width=1050, crop=(0.115, 0.07, 0.915, 0.935), seed=128,
                 tone='color', border=0.03), at=(1350, 1330), rot=-3.0, t=-0.6)
    tape_at(sc, 'THE PHILIPPINES', (DX, DY + door.h / 2 + 70), t_door + 0.1, 50, seed=183, rot=0.0, sub='THE DOORSTEP')
    credit(sc, 'J. S. PUGHE, “THE OPEN DOOR”, PUCK, MAY 1899 (LOC) · THE DOOR CARD: A PROP MADE FOR THIS VIDEO', t0=0.2,
           dur=t_us - 0.6)
    st = [0.3, t_door + 0.6, t_us + 0.3, sc.dur - 0.5, t_last]
    return sc, st, ['Puck + the door card', 'THE PHILIPPINES: the doorstep', 'the push quickens', 'into the door',
                    'last frame = CH9-4 T0 (door x .31-.69, y .12-.90)']


def run(name, stills=False):
    sc, st, labels = PIECES[name]()
    sc.out = out_dir(sc.name)
    if stills:
        return sc.render(stills=st, still_only=True)
    t0 = time.time()
    out = sc.render(stills=st, log=[])
    info = ffprobe(out)
    kinds = sorted(s['codec_type'] for s in info['streams'])
    v = [s for s in info['streams'] if s['codec_type'] == 'video'][0]
    dur = float(info['format']['duration'])
    ok = kinds == ['audio', 'video'] and v['width'] == 1920 and v['height'] == 1080 and abs(dur - sc.dur) < 0.15
    silent = os.path.join(BUILD, sc.name + '_silent.mp4')
    if ok and os.path.exists(silent):
        os.remove(silent)
    paths = [os.path.join(sc.out, f'{sc.name}_{ts:05.2f}.png') for ts in st]
    contact_sheet(paths, os.path.join(sc.out, f'{sc.name}_contact.jpg'), cols=3, w=640,
                  labels=[f'{ts:5.2f}s  {l}' for ts, l in zip(st, labels)])
    msg = (f'{sc.name}: {dur:.2f} s vs slot {sc.b - sc.a:.2f} s ({dur - (sc.b - sc.a):+.2f}), ffprobe {"ok" if ok else "FAILED"},'
           f' render {time.time() - t0:.0f} s -> {out}')
    print(msg, flush=True)
    os.makedirs(os.path.join(EP3, 'build', 'logs'), exist_ok=True)
    open(os.path.join(EP3, 'build', 'logs', 'finish_render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if not x.startswith('--')]
    for n in (args or list(PIECES)):
        print(run(n, stills='--stills' in sys.argv))
