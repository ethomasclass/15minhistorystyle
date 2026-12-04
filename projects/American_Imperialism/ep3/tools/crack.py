"""#70 crack (TRANSITIONS #5), ch 12 "That was what a king did to America. In the Philippines, Americans did it to their
allies." + a 2 s hold. NEW tool (owner B2).

The Liberty Bell print's last frame (desk_b2.desk_liberty_bell, camera on the crack) is the plate. A jagged split runs
down the frame from the crack; the halves part a little; on "That was what a king did" the LEFT half fills with A3
(Allentown 1777, the ch 12 portrait half render); on "In the Philippines" the RIGHT half fills with the Balangiga
lowering (ch 10 B7's crack-right half). Small tapes ALLENTOWN, 1777 / BALANGIGA, 1901. Hold 2 s (ropes only), then
the crack closes back onto the plate. Half renders follow the framing contract in scenes/ch12_SHOTS.md (1056x1080 each,
bleed on the inner edge).

  python -X utf8 crack.py                          default inputs (see LEFT / RIGHT)
  python -X utf8 crack.py --left a.mp4 --right b.mp4   (a video or a still image for either half)
  python -X utf8 crack.py --stills

Until the finals exist: LEFT = the A3 preview (previews/ch12/ch12_crackL_r2.mp4, 528x540, upscaled); RIGHT = a STAND-IN,
the real c. 1901 photograph of Company C, 9th Infantry with a Balangiga bell (ch09_balangiga_bell_9th_infantry_c1901.jpg),
toned, with a slow push. Re-run with --right <B7 crack-right render> when it exists.
"""
import os, sys, json, subprocess, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import cv2
from PIL import Image
import desk_b2 as DB
from desk_kit import (tabletop, tape_card, clamp, ease, ease_out, W, H, FPS, ARC, BUILD, screen_text, _tone, slot, wav3, out_dir,
                      contact_sheet, CORAL, ORANGE)

LEFT = 'C:/15minhistory_renders/ep3/previews/ch12/ch12_crackL_r2.mp4'
RIGHT = ARC('ch09_balangiga_bell_9th_infantry_c1901.jpg')
HW, HB = 1056, 96                 # half width incl. bleed


class Source:
    """frames of a half (1056x1080 float RGB) at 30 fps from a video or a still (with a slow push)"""

    def __init__(self, path, crop_x=None):
        self.path, self.still = path, path.lower().endswith(('.jpg', '.png', '.tif'))
        self.p, self.last = None, None
        if self.still:
            im = Image.open(path).convert('RGB')
            w, h = im.size
            cw = int(h * HW / H)
            x0 = int((crop_x if crop_x is not None else 0.5) * w - cw / 2)
            x0 = max(0, min(w - cw, x0))
            im = im.crop((x0, 0, x0 + cw, h)).resize((HW, H), Image.LANCZOS)
            self.img = _tone(np.asarray(im), 'sepia').astype(np.float32)

    def frame(self, t):
        if self.still:
            z = 1.0 + 0.05 * t / 8.0
            M = cv2.getRotationMatrix2D((HW / 2, H * 0.62), 0, z)
            return cv2.warpAffine(self.img, M, (HW, H), borderMode=cv2.BORDER_REFLECT)
        if self.p is None:
            self.p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', self.path, '-vf', f'fps={FPS},scale={HW}:{H}:flags=lanczos',
                                       '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
        buf = self.p.stdout.read(HW * H * 3)
        if len(buf) == HW * H * 3:
            self.last = np.frombuffer(buf, np.uint8).reshape(H, HW, 3).astype(np.float32)
        return self.last if self.last is not None else np.zeros((H, HW, 3), np.float32)


def seam(seed=7):
    """the split's x per row: the crack's jagged walk (sharp turns every 30-90 px), around x = 960"""
    rng = np.random.default_rng(seed)
    pts, y = [(0, 960.0)], 0
    while y < H:
        y += rng.integers(30, 90)
        pts.append((min(y, H), 960 + rng.uniform(-26, 26)))
    ys = np.arange(H)
    return np.interp(ys, [p[0] for p in pts], [p[1] for p in pts]).astype(np.float32)


def plate():
    """the last frame of desk_liberty_bell without its tapes (the crack centred), vignetted like the desk renders"""
    sc, _, _ = DB.PIECES['desk_liberty_bell']()
    sc.items = [it for it in sc.items if it.card.kind != 'tape']
    sc.overlays = []
    fr = sc.frame(sc.dur - 1 / FPS, tabletop())
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    vig = (1 - 0.22 * (((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) ** 1.3)[..., None]
    return fr * vig, vig


def tape_rgba(s, sub=None, seed=3):
    c = tape_card(s, 36, seed=seed, sub=sub)
    rgb, al = c.image(0)
    return rgb, al


def paste(fr, rgb, al, x, y, op=1.0):
    h, w = al.shape
    x, y = int(x), int(y)
    a = al[..., None] * op
    # a soft shadow under the tape
    sh = cv2.GaussianBlur(al, (0, 0), 6)[..., None] * 0.45 * op
    fr[y + 6:y + 6 + h, x + 4:x + 4 + w] *= 1 - sh[:max(0, min(h, H - y - 6)), :max(0, min(w, W - x - 4))]
    fr[y:y + h, x:x + w] = fr[y:y + h, x:x + w] * (1 - a) + rgb * a


def build(left=LEFT, right=RIGHT, stills=False, hold=2.0, out_d=None):
    """hold = s of picture after "allies." (v1 2.0; the v2 re-time uses 0.4, the crack closing over its last 0.5 s);
    out_d = the render folder (default renders/2d/crack)"""
    stem, a, b = slot('ch12_he_has_we_have', 'That was what a king did', 'to their allies')
    W0 = DB.Words3(stem)
    t_right = W0.at('In the Philippines') - a
    dur = (b - a) + hold
    t_close = dur - (0.6 if hold >= 1.0 else 0.5)
    P, vig = plate()
    sx = seam()
    X = np.arange(W, dtype=np.float32)[None, :]
    L, R = Source(left), Source(right, crop_x=0.47)
    tA = tape_rgba('ALLENTOWN, 1777', seed=5)
    tB = tape_rgba('BALANGIGA, 1901', seed=6)
    out_d = out_d or out_dir('crack')
    os.makedirs(BUILD, exist_ok=True)
    silent = os.path.join(BUILD, 'crack_silent.mp4')
    n = int(round(dur * FPS))
    st = [0.3, 0.9, t_right - 0.3, t_right + 0.8, dur - min(1.0, hold + 0.3), dur - 0.1]
    labels = ['the crack runs', 'left: Allentown 1777', 'before "In the Philippines"', 'right: Balangiga', 'the hold', 'closed']
    want = {min(n - 1, int(round(s * FPS))): s for s in st}
    if not stills:
        pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                               '-i', '-', '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', silent],
                              stdin=subprocess.PIPE)
    rng = np.random.default_rng(0)
    grain = [cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 0.8)[..., None] * 3.0 for _ in range(4)]
    frames = range(n) if not stills else sorted(want)
    for f in frames:
        t = f / FPS
        draw = clamp(t / 0.45)                                 # the crack runs down the frame
        opn = ease_out(clamp((t - 0.35) / 0.5)) * (1 - ease(clamp((t - t_close) / 0.5)))
        fillL = ease(clamp((t - 0.45) / 0.45)) * (1 - ease(clamp((t - t_close) / 0.5)))
        fillR = ease(clamp((t - t_right) / 0.45)) * (1 - ease(clamp((t - t_close) / 0.5)))
        gap = 3 + 16 * opn
        shift = 26 * opn
        fr = P.copy()
        # the plate's halves part
        if shift > 0.5:
            M1 = np.float32([[1, 0, -shift], [0, 1, 0]])
            M2 = np.float32([[1, 0, shift], [0, 1, 0]])
            pl = cv2.warpAffine(P, M1, (W, H), borderMode=cv2.BORDER_REFLECT)
            prr = cv2.warpAffine(P, M2, (W, H), borderMode=cv2.BORDER_REFLECT)
        else:
            pl = prr = P
        left_m = (X < (sx[:, None] - gap / 2)).astype(np.float32)[..., None]
        right_m = (X > (sx[:, None] + gap / 2)).astype(np.float32)[..., None]
        canvasL = pl
        if fillL > 0:
            lf = np.zeros_like(P)
            lf[:, :HW] = L.frame(t - 0.45) * vig[:, :HW]
            canvasL = pl * (1 - fillL) + lf * fillL
        canvasR = prr
        if fillR > 0:
            rf = np.zeros_like(P)
            rf[:, W - HW:] = R.frame(t - t_right) * vig[:, W - HW:]
            canvasR = prr * (1 - fillR) + rf * fillR
        fr = canvasL * left_m + canvasR * right_m
        # the gap itself: dark, with a thin light lip on each edge, drawn down to the crack's head
        reach = draw * H
        rows = (np.arange(H, dtype=np.float32) <= reach)[:, None, None].astype(np.float32)
        gapm = 1 - np.clip(left_m + right_m, 0, 1)
        fr = fr * (1 - gapm) + np.array([14, 11, 9], np.float32) * gapm
        lip = np.exp(-((X - (sx[:, None] - gap / 2 - 1.5)) ** 2) / 2.0) + np.exp(-((X - (sx[:, None] + gap / 2 + 1.5)) ** 2) / 2.0)
        fr += (lip[..., None] * 60 * opn)
        # before the crack has run its length, below its head the plate is still whole
        fr = fr * rows + P * (1 - rows)
        # the head of the crack while it runs: a short dark tick
        if draw < 1:
            y0 = int(reach)
            for yy in range(max(0, y0 - 40), min(H, y0)):
                x = int(sx[yy])
                fr[yy, x - 2:x + 3] *= 0.25
        opA = clamp((t - 0.9) / 0.3) * (1 - clamp((t - t_close) / 0.3))
        opB = clamp((t - t_right - 0.5) / 0.3) * (1 - clamp((t - t_close) / 0.3))
        if opA > 0:
            paste(fr, *tA, 110, 900, opA)
        if opB > 0:
            paste(fr, *tB, W - 110 - tB[1].shape[1], 900, opB)
        fr8 = np.clip(fr + grain[(f // 3) % 4], 0, 255).astype(np.uint8)
        if f in want:
            Image.fromarray(fr8).save(os.path.join(out_d, f'crack_{want[f]:05.2f}.png'))
        if not stills:
            pr.stdin.write(fr8.tobytes())
    paths = [os.path.join(out_d, f'crack_{s:05.2f}.png') for s in st]
    contact_sheet(paths, os.path.join(out_d, 'crack_contact.jpg'), labels=[f'{s:5.2f}s  {l}' for s, l in zip(st, labels)])
    if stills:
        return paths
    pr.stdin.close()
    pr.wait()
    out = os.path.join(out_d, 'crack.mp4')
    na = b - a
    fl = f'[1:a]atrim=0:{na:.3f},asetpts=N/SR/TB,afade=t=out:st={max(0, na - 0.12):.3f}:d=0.12,apad[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-ss', f'{a:.3f}', '-i', wav3(stem), '-filter_complex', fl,
                    '-map', '0:v', '-map', '[v]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{dur:.3f}', out], check=True)
    info = DB.ffprobe(out)
    d = float(info['format']['duration'])
    ok = len(info['streams']) == 2 and abs(d - dur) < 0.15
    if ok:
        os.remove(silent)
    msg = f'crack: {d:.2f} s vs slot {b - a:.2f} s (+{hold:.1f} hold), ffprobe {"ok" if ok else "FAILED"} -> {out}'
    print(msg)
    open(os.path.join(DB.EP3, 'build', 'logs', 'b2_render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    a = sys.argv
    left = a[a.index('--left') + 1] if '--left' in a else LEFT
    right = a[a.index('--right') + 1] if '--right' in a else RIGHT
    print(build(left, right, stills='--stills' in a))
