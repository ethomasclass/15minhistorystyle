"""key_duo.py <raw.jpg> <out.png>: Flow duotone cutout on flat green -> RGBA (green dominance alpha, 1px choke, despill,
largest connected blob only, cropped with a small margin). Based on thumbs/ep3/thumb_ep3.py key()."""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd
a = np.asarray(Image.open(sys.argv[1]).convert('RGB'), np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
dom = g - np.maximum(r, b)
alpha = np.clip(1 - (dom - 25) / 60, 0, 1)
# keep the largest solid blob (drops stray specks), fill holes inside it
solid = alpha > 0.5
lab, n = nd.label(solid)
if n > 1:
    sizes = nd.sum(solid, lab, range(1, n + 1)); keep = lab == (1 + int(np.argmax(sizes)))
    keep = nd.binary_fill_holes(keep)
    alpha = np.where(nd.binary_dilation(keep, iterations=3), alpha, 0)
al = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
g2 = np.minimum(g, np.maximum(r, b) + 4)
rgb = np.clip(np.stack([r, g2, b], -1), 0, 255).astype(np.uint8)
im = Image.fromarray(rgb).convert('RGBA'); im.putalpha(al)
bb = im.getbbox(); m = 8
im = im.crop((max(bb[0] - m, 0), max(bb[1] - m, 0), min(bb[2] + m, im.width), min(bb[3] + m, im.height)))
im.save(sys.argv[2]); print(sys.argv[2], im.size)
