"""Pilot v2 (Dec 2, 2026): grid-paper grounds, one colourway per act, and the act colour wash for the wood desks.

  ACT I   The Promise + The Decision (ch 1-6)   'orange'
  ACT II  The War + Back to the Bells (ch 7-13) 'black'
  ACT III The Reckoning (ch 14-15)              'teal'
(the mapping is a proposal for Ellis.)

Flat colour in the series palette, a fine grid with a heavier line every 5 cells, a little paper tooth (fibre grain,
slow mottling) and nothing else: no lamp pool, no gradient beyond a faint vignette added by the renderers.

  from pv2_grid import grid_png, grid_array, wash_wood
  grid_png('teal', 1920, 1080, cell=48)  -> cached PNG path        grid_array('black', 4400, 2600, cell=75) -> float RGB
  wash_wood(table_float_rgb, 'orange')   -> the wood with the act's light colour wash

  python -X utf8 pv2_grid.py      -> ep3/build/pilot_v2/grid_<colour>.png (1920x1080) for a look
"""
import os
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
OUTB = os.path.join(EP3, 'build', 'pilot_v2')
os.makedirs(OUTB, exist_ok=True)

# base, minor line, major line (RGB), line alphas
WAYS = {
    'orange': dict(base=(240, 140, 38), line=(150, 70, 10), a=(0.20, 0.36), act='I'),
    'black': dict(base=(29, 28, 26), line=(244, 239, 230), a=(0.07, 0.15), act='II'),
    'teal': dict(base=(27, 150, 132), line=(8, 70, 60), a=(0.22, 0.38), act='III'),
}
ACT_OF = {'orange': 'ACT I · THE PROMISE, THE DECISION', 'black': 'ACT II · THE WAR', 'teal': 'ACT III · THE RECKONING'}


def grid_array(way, W, H, cell=48, seed=3):
    c = WAYS[way]
    rng = np.random.default_rng(seed)
    base = np.array(c['base'], np.float32)
    img = np.ones((H, W, 3), np.float32) * base
    # tooth: fine fibre grain + slow mottling, a few per cent
    grain = nd.gaussian_filter(rng.normal(0, 1, (H, W)), 0.8).astype(np.float32)
    mott = nd.gaussian_filter(nd.zoom(rng.normal(0, 1, (H // 256 + 2, W // 256 + 2)), 256, order=1), 90)[:H, :W].astype(np.float32)
    mott = (mott - mott.mean()) / (mott.std() + 1e-6)
    lum = 1 + 0.018 * grain + 0.014 * mott
    img *= lum[..., None]
    # the grid: anti-aliased lines, minor every cell, major every 5 cells, a little ink wobble in their strength
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    off = cell * 0.37

    def lines(coord, period, width):
        d = np.abs(((coord - off) % period) - period / 2)
        d = period / 2 - d
        return np.clip(width / 2 + 0.5 - d, 0, 1)

    lw = max(1.2, cell / 34)
    minor = np.maximum(lines(xx, cell, lw), lines(yy, cell, lw))
    major = np.maximum(lines(xx, cell * 5, lw * 2.0), lines(yy, cell * 5, lw * 2.0))
    wob = 0.85 + 0.15 * np.clip(nd.zoom(rng.random((H // 128 + 2, W // 128 + 2)), 128, order=1)[:H, :W], 0, 1)
    a = np.maximum(minor * c['a'][0], major * c['a'][1]) * wob
    line = np.array(c['line'], np.float32)
    img = img * (1 - a[..., None]) + line * a[..., None]
    return np.clip(img, 0, 255)


def grid_png(way, W=1920, H=1080, cell=48):
    p = os.path.join(OUTB, f'grid_{way}_{W}x{H}_{cell}.png')
    if not os.path.exists(p):
        Image.fromarray(grid_array(way, W, H, cell).astype(np.uint8)).save(p)
    return p


WASH = {'orange': (255, 150, 40), 'black': (70, 80, 92), 'teal': (40, 200, 180)}


def wash_wood(table, way, k=0.22):
    """a light colour wash over the wood (soft-light-ish: the grain stays, the hue leans to the act)"""
    col = np.array(WASH[way], np.float32)
    lum = table.mean(-1, keepdims=True)
    tinted = lum / 128.0 * col
    return np.clip(table * (1 - k) + tinted * k, 0, 255)


if __name__ == '__main__':
    for w in WAYS:
        print(grid_png(w))
