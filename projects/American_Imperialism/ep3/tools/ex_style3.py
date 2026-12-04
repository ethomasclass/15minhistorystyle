"""Shared rules for the Ep 3 ("The Road to China") 2D pieces. Every Ep 3 2D script imports this first:

  from ex_style3 import *        # palette (+ CHINA), Words3 (Ep 3 narration timings), read_time(), hold_until(),
                                 # EP3, BUILD, OUT_2D, out_dir(kind), stage3(), slot3(), retarget(), no_d()

Built on Ep 1's vector kit (ep1/tools/vkit.py -> Hawaii_Samples/tools/kit.py) like Ep 2's ex_style.py, which it mirrors
(Ep 2's file is not edited). What changes for Ep 3:

  * narration: ep3/public/audio/chNN_*.words.json (Words3); never type a time by hand, Words3 finds it
  * build intermediates: ep3/build/<name>/ (not committed)
  * renders: C:/15minhistory_renders/ep3/renders/2d/<kind>/  (kind = desk, map, quote, term, decl, brand, bubble,
    overlay, explainer, samples). NEVER D: (the USB SSD is corrupted); no_d() refuses any path on it.
  * colour: CHINA = porcelain blue #5D7FD6 (PROVISIONAL, pending Ellis); the five other powers in China are greys, each
    with its own hatch, so they read as outsiders without new hues.

COLOUR (series rule): TEAL = the United States and anything that explains; CORAL = the Philippines (and the places
taken: Guam, Hawaii, Cuba in callbacks); SPAIN = faded ochre; ORANGE strips = labels and dates; BONE/CREAM = paper.

READING TIME (Ellis, Nov 27): every text stays fully visible at least read_time(text) s (0.3 s a word + 1.2 s, floor
2.5 s; definitions and key claims 4 s). A piece whose text needs longer than its slot runs long and reports the
overrun; keep overruns to about 2 s. Body text 36 px+, labels 28 px+, inside 96/54 px of the edge.
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
PROJ = os.path.abspath(os.path.join(EP3, '..'))
EP2 = os.path.join(PROJ, 'ep2')
EP2T = os.path.join(EP2, 'tools')
EP1T = os.path.join(PROJ, 'ep1', 'tools')
for _p in (EP1T, EP2T, HERE):            # ep3/tools first, so an Ep 3 port shadows the Ep 2 file of the same name
    if _p in sys.path:
        sys.path.remove(_p)
    sys.path.insert(0, _p)
from vkit import *          # noqa: F401,F403  (stage, desk, Words, palette, kit helpers)
import vkit as _vk

# ---------------------------------------------------------------- where things go
BUILD = os.path.join(EP3, 'build')
RENDERS = 'C:/15minhistory_renders/ep3/renders'
OUT_2D = RENDERS + '/2d'
AUDIO = os.path.join(EP3, 'public', 'audio')
ARC3 = lambda f: os.path.join(EP3, 'img', 'archival', f)            # Ep 3's real images
ARC2 = lambda f: os.path.join(EP2, 'img', 'archival', f)            # Ep 2's (reuse, no download)
FLOW2 = os.path.join(EP2, 'flow', 'in')                             # the series' Flow textures (paper, card, parchment)
os.makedirs(BUILD, exist_ok=True)


def no_d(path):
    """refuse any path on the corrupted D: drive (renders, caches, anything)"""
    p = str(path).replace('\\', '/').lower()
    if p.startswith('d:') or p.startswith('/d/') or p.startswith('//?/d:'):
        raise SystemExit(f'refusing to write to D: ({path}): the D: SSD is corrupted; Ep 3 renders go to {OUT_2D}')
    return path


def out_dir(kind):
    """C:/15minhistory_renders/ep3/renders/2d/<kind>/, made if missing"""
    d = no_d(f'{OUT_2D}/{kind}')
    os.makedirs(d, exist_ok=True)
    return d


# ---------------------------------------------------------------- palette (Ep 1's, plus Spain, plus China)
TEAL, TEAL_D = _vk.TE, _vk.TE_D
CORAL, CORAL_D = _vk.CO, _vk.CO_D
ORANGE, ORANGE_D = _vk.OR, _vk.OR_D
SPAIN, SPAIN_D = '#C9A24B', '#9c7c33'
CREAM, BONE, BONE_D, INK = _vk.CREAM, _vk.BONE, _vk.BONE_D, _vk.INK
GREY, GREY_D = '#8d877c', '#5f5a52'
CHINA, CHINA_D = '#5D7FD6', '#3F5DB0'          # porcelain blue: PROVISIONAL, Ellis to approve
# the five other powers in China: greys (warm to cool), each with its own hatch pattern and a small flag card
POWERS = {
    'britain': dict(fill='#9a948a', hatch='diag'),
    'france': dict(fill='#8a8f96', hatch='dots'),
    'germany': dict(fill='#7d7870', hatch='cross'),
    'russia': dict(fill='#a3a7ad', hatch='horiz'),
    'japan': dict(fill='#b0a99c', hatch='vert'),
}

SAFE = dict(x0=96, x1=1920 - 96, y0=54, y1=1080 - 54)
MIN_BODY_PX, MIN_LABEL_PX = 36, 28


def read_time(text, floor=2.5):
    """seconds a text must stay fully on screen: about 0.3 s a word plus 1.2 s to find it, never under `floor`"""
    n = len(re.findall(r"[\w'’$,.%]+", text))
    return max(floor, 0.3 * n + 1.2)


def hold_until(t_shown, text, floor=2.5):
    """the earliest time a text that finished appearing at t_shown may start to leave"""
    return t_shown + read_time(text, floor)


# ---------------------------------------------------------------- narration
class Words3(_vk.Words):
    """Ep 3 narration word timings: Words3('ch03_the_ally', t0). .at(phrase) / .end(phrase) relative to t0"""

    def __init__(self, stem, t0=0.0):
        self.w = json.load(open(os.path.join(AUDIO, stem + '.words.json'), encoding='utf-8'))['words']
        self.t0 = t0
        self.stem = stem


def duration(stem):
    return json.load(open(os.path.join(AUDIO, stem + '.words.json'), encoding='utf-8'))['duration']


def wav(stem):
    return os.path.join(AUDIO, stem + '.wav')


def slot3(stem, first, last=None, pre=0.15):
    """(stem, a, b): from just before the first word of `first` to the end of the last word of `last` (or the
    chapter's end) in that chapter's WAV, in seconds. The plan's slots (EXPLAINERS_EP3.md) are written this way."""
    W0 = Words3(stem)
    a = max(0.0, W0.at(first) - pre)
    b = W0.end(last) if last else duration(stem)
    return stem, a, b


def stage3(name, dur, grain=0.35, bg=True):
    """vkit.stage, building into ep3/build/<name>/"""
    S = _vk.stage(name, dur, grain=grain, bg=bg)
    S.dir = os.path.join(BUILD, name)
    os.makedirs(S.dir, exist_ok=True)
    return S


def retarget(mod, kind=None):
    """point an imported Ep 1/Ep 2 module at Ep 3 without editing it: its narration (Words2/Words, EP2/EP for the
    audio folder), its build folder and, if `kind` is given, its OUT folder on C:. Returns the module."""
    for k in ('Words2', 'Words'):
        if hasattr(mod, k):
            setattr(mod, k, Words3)
    for k in ('EP2', 'EP'):
        if hasattr(mod, k):
            setattr(mod, k, EP3)
    if hasattr(mod, 'BUILD'):
        mod.BUILD = BUILD
    if hasattr(mod, 'stage2'):
        mod.stage2 = stage3
    if kind:
        for k in ('OUT', 'OUT_Q', 'OUT_DESK'):
            if hasattr(mod, k):
                setattr(mod, k, out_dir(kind))
    for k in ('OUT', 'OUT_Q', 'OUT_DESK', 'OUT_TERMS'):
        if isinstance(getattr(mod, k, None), str) and getattr(mod, k).replace('\\', '/').lower().startswith('d:'):
            setattr(mod, k, out_dir(kind or 'misc'))
    return mod


def contact_sheet(paths, out, cols=3, w=640, labels=None):
    """a contact sheet of stills (PNG paths) with an optional caption under each (time, what)"""
    from PIL import Image, ImageDraw, ImageFont
    no_d(out)
    ims = [Image.open(p).convert('RGB') for p in paths]
    h = int(w * 9 / 16)
    lab_h = 34 if labels else 0
    rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (w * cols, (h + lab_h) * rows), (12, 11, 9))
    f = ImageFont.truetype(os.path.join(PROJ, '..', 'Hawaii_Samples', 'fonts', 'IBMPlexMono-full.ttf'), 20)
    d = ImageDraw.Draw(sh)
    for i, im in enumerate(ims):
        x, y = (i % cols) * w, (i // cols) * (h + lab_h)
        sh.paste(im.resize((w, h), Image.LANCZOS), (x, y))
        if labels:
            d.text((x + 10, y + h + 6), labels[i], font=f, fill=(216, 207, 189))
    sh.save(out, quality=88)
    return out
