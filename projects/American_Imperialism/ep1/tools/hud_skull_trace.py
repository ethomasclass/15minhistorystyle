"""Trace the HUD skull (Nov 26) from the public-domain Commons drawing "Human skull side simplified (bones).svg"
(Mariana Ruiz Villarreal / LadyofHats, public domain), rendered at 1920 px. The labels and their red leader lines are
removed; what's kept is the outline and the seams between the bones, as a line mask for lab_hud.py.

  python tools/hud_skull_trace.py <skull.png>  -> build/lab_hud/skull_lines.png (white lines on transparent, cropped)
"""
import os, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
OUTD = os.path.join(HERE, '..', 'build', 'lab_hud')
os.makedirs(OUTD, exist_ok=True)
im = np.asarray(Image.open(sys.argv[1]).convert('RGBA')).astype(np.float32)
rgb, al = im[..., :3], im[..., 3] / 255
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
red = (r > 150) & (g < 90) & (b < 90) & (al > 0.3)
dark = (rgb.max(-1) < 70) & (al > 0.3)
solid = (al > 0.5) & ~red & (rgb.min(-1) < 235)
# the silhouette: open away the thin text and leader lines, keep the biggest piece, fill its holes
sil = nd.binary_closing(solid | dark, iterations=4)
sil = nd.binary_opening(sil, iterations=5)
lab, n = nd.label(sil)
sizes = nd.sum(sil, lab, range(1, n + 1))
sil = lab == (1 + int(np.argmax(sizes)))
sil = nd.binary_fill_holes(sil)
# the inner lines: the drawing's own black outlines (the bone seams, the eye, the teeth) inside the silhouette
inner = dark & nd.binary_erosion(sil, iterations=5)
inner[715:810, 930:1160] = False                                  # the 'Temporal' label
lab, n = nd.label(inner)
sizes = nd.sum(inner, lab, range(1, n + 1))
inner = np.isin(lab, 1 + np.nonzero(sizes > 40)[0])
outline = sil & ~nd.binary_erosion(sil, iterations=4)
lines = np.zeros(sil.shape, np.float32)
lines[inner] = 0.55
lines[outline] = 1.0
lines = nd.gaussian_filter(lines, 0.7)
ys, xs = np.nonzero(sil)
y0, y1, x0, x1 = ys.min() - 8, ys.max() + 8, xs.min() - 8, xs.max() + 8
crop = np.clip(lines[y0:y1, x0:x1] * 255, 0, 255).astype(np.uint8)
out = np.dstack([np.full(crop.shape + (3,), 255, np.uint8), crop])
Image.fromarray(out, 'RGBA').save(os.path.join(OUTD, 'skull_lines.png'))
Image.fromarray((sil[y0:y1, x0:x1] * 255).astype(np.uint8)).save(os.path.join(OUTD, 'skull_fill.png'))
print('skull', crop.shape)
# (Nov 26, cartoon pass) separate masks: a thick outline, the seams a little bolder, and the solid fill
for nm_, m_ in (('skull_outline', sil & ~nd.binary_erosion(sil, iterations=9)),
                ('skull_inner', nd.binary_dilation(inner, iterations=2)),
                ('skull_solid', sil)):
    a_ = nd.gaussian_filter(m_[y0:y1, x0:x1].astype(np.float32), 0.8)
    Image.fromarray(np.clip(a_ * 255, 0, 255).astype(np.uint8)).save(os.path.join(OUTD, nm_ + '.png'))
