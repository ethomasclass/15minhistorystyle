"""Shared rules for the Ep 2 explainers (import this; don't copy it). Built on Ep 1's vector kit (ep1/tools/vkit.py,
Hawaii_Samples/tools/kit.py): same desk, same flat look, same renderer (anim_render.mjs).

  from ex_style import *          # palette, Words2 (Ep 2 narration timings), read_time(), hold_until(), OUT, BUILD

COLOUR (series rule, kept from Ep 1): TEAL = the United States and anything that explains; CORAL = the people the
episode is about, here Cuba (and later the Philippines, Puerto Rico, Guam as places taken); SPAIN = faded ochre
(not the orange of the label strips); ORANGE strips = labels and dates; BONE/CREAM = paper things; grey = neutral.

READING TIME (Ellis, Nov 27: "ensure concepts and definitions appear on screen for enough time for viewers to read
them"): every piece of on-screen text must stay fully visible for at least read_time(text) seconds after it has
finished appearing. Never clear a label just because the narration moved on. If an explainer's narration slot is too
short for its text, let the explainer run long and report the overrun; the edit will hold. Definitions and the key
claim of a beat get at least 4 s. Body text at 1080p is 36 px or larger, labels 28 px or larger, all inside the 5%
safe frame (96 px left/right, 54 px top/bottom).
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP2 = os.path.abspath(os.path.join(HERE, '..'))
EP1T = os.path.abspath(os.path.join(EP2, '..', 'ep1', 'tools'))
sys.path.insert(0, EP1T)
from vkit import *          # noqa: F401,F403  (stage, desk, Words, palette, kit helpers)
import vkit as _vk

# where things go: frames in ep2/build/<name>/ (not committed), finished clips on the USB SSD (renders never in git)
BUILD = os.path.join(EP2, 'build')
OUT = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/explainers'

# palette (Ep 1's, plus Spain)
TEAL, TEAL_D = _vk.TE, _vk.TE_D
CORAL, CORAL_D = _vk.CO, _vk.CO_D
ORANGE, ORANGE_D = _vk.OR, _vk.OR_D
SPAIN, SPAIN_D = '#C9A24B', '#9c7c33'
CREAM, BONE, BONE_D, INK = _vk.CREAM, _vk.BONE, _vk.BONE_D, _vk.INK
GREY, GREY_D = '#8d877c', '#5f5a52'

SAFE = dict(x0=96, x1=1920 - 96, y0=54, y1=1080 - 54)
MIN_BODY_PX, MIN_LABEL_PX = 36, 28


def read_time(text, floor=2.5):
    """seconds a text must stay fully on screen: about 0.3 s a word plus 1.2 s to find it, never under `floor`"""
    n = len(re.findall(r"[\w'’$,.%]+", text))
    return max(floor, 0.3 * n + 1.2)


def hold_until(t_shown, text, floor=2.5):
    """the earliest time a text that finished appearing at t_shown may start to leave"""
    return t_shown + read_time(text, floor)


class Words2(_vk.Words):
    """Ep 2 narration word timings: Words2('ch03_cuba_s_war', t0)"""

    def __init__(self, stem, t0=0.0):
        self.w = json.load(open(os.path.join(EP2, 'public', 'audio', stem + '.words.json'), encoding='utf-8'))['words']
        self.t0 = t0
        self.stem = stem


def stage2(name, dur, grain=0.35, bg=True):
    """vkit.stage, but building into ep2/build/<name>/"""
    S = _vk.stage(name, dur, grain=grain, bg=bg)
    S.dir = os.path.join(BUILD, name)
    os.makedirs(S.dir, exist_ok=True)
    return S
