"""A slow camera push on a still plate (the Flow illustrations): smooth sub-pixel crop and scale per frame, eased, 30 fps.

  python tools/plate_push.py <image> <out.mp4> <seconds> [z0 z1 cx0 cy0 cx1 cy1] [--w 1920 --h 1080]

z is the zoom (1 = the whole 16:9 frame), cx, cy the centre of the view in 0..1 of the image. Defaults: 1.0 to 1.08 on
the centre. A plate that isn't 16:9 is cropped to 16:9 around its centre first.
"""
import subprocess, sys
import numpy as np
from PIL import Image

args = [a for a in sys.argv[1:] if not a.startswith('--')]
opt = {sys.argv[i][2:]: sys.argv[i + 1] for i in range(len(sys.argv) - 1) if sys.argv[i].startswith('--')}
args = [a for a in args if a not in opt.values()]
src, out, secs = args[0], args[1], float(args[2])
z0, z1, cx0, cy0, cx1, cy1 = (list(map(float, args[3:9])) + [1.0, 1.08, 0.5, 0.5, 0.5, 0.5][len(args[3:9]):])
W, H = int(opt.get('w', 1920)), int(opt.get('h', 1080))
FPS = 30
im = Image.open(src).convert('RGB')
iw, ih = im.size
if abs(iw / ih - W / H) > 0.01:                                  # crop to 16:9 around the centre
    if iw / ih > W / H:
        nw = int(ih * W / H)
        im = im.crop(((iw - nw) // 2, 0, (iw - nw) // 2 + nw, ih))
    else:
        nh = int(iw * H / W)
        im = im.crop((0, (ih - nh) // 2, iw, (ih - nh) // 2 + nh))
    iw, ih = im.size
# work from a 2x upscale so a slow push stays smooth
big = im.resize((W * 2, H * 2), Image.LANCZOS)
BW, BH = big.size
n = int(round(secs * FPS))
ease = lambda u: u * u * (3 - 2 * u)
p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-c:v', 'libx264', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
for i in range(n):
    u = 0.15 * (i / max(1, n - 1)) + 0.85 * ease(i / max(1, n - 1))   # a little linear so it never sits still
    z = z0 + (z1 - z0) * u
    cx, cy = cx0 + (cx1 - cx0) * u, cy0 + (cy1 - cy0) * u
    vw, vh = BW / z, BH / z
    x0 = min(max(cx * BW - vw / 2, 0), BW - vw)
    y0 = min(max(cy * BH - vh / 2, 0), BH - vh)
    fr = big.transform((W, H), Image.EXTENT, (x0, y0, x0 + vw, y0 + vh), Image.BICUBIC)
    p.stdin.write(np.asarray(fr).tobytes())
p.stdin.close()
p.wait()
print(out, n, 'frames')
