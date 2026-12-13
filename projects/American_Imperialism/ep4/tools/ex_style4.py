"""Shared rules for the Ep 4 ("America's Backyard") 2D pieces. Every Ep 4 2D script imports this first:

  from ex_style4 import *        # palette (+ COUNTRY hues), Words4 (Ep 4 narration timings, real or estimated),
                                 # read_time(), hold_until(), EP4, BUILD, OUT_2D, out_dir(kind), stage4(), slot4(),
                                 # retarget(), no_d(), contact_sheet(), portrait(name)

Same API as ep3/tools/ex_style3.py (which it mirrors; Ep 3's file is not edited). The Ep 3 names are kept as aliases
(Words3, stage3, slot3, EP3, ARC3) so a copied Ep 3 tool runs after `from ex_style4 import *` with no renames. What changes
for Ep 4:

  * narration: ep4/public/audio/chNN_*.words.json, found by CHAPTER NUMBER (any stem that starts chNN_). While a chapter
    is not recorded yet, Words4 builds an ESTIMATE from script/SCRIPT.md: narration paragraphs only (VOICE lines are
    separate testimony files), 178 wpm divided by the 1.10 atempo speed-up = 0.3064 s a word, +0.55 s for [beat],
    +0.25 s between paragraphs, first word at 0.50 s. `W.estimated` says which one you got. Never type a time by hand.
  * build intermediates: ep4/build/<name>/ (not committed)
  * renders: C:/15minhistory_renders/ep4/renders/2d/<kind>/. NEVER D: (the USB SSD is corrupted); no_d() refuses it.
  * colour roles (Ep 4): TEAL = the United States (and anything that explains); CORAL = the places acted on.
    COUNTRY gives each Caribbean/Central American country a distinct but in-palette treatment (coral, its tints and
    hatches, greys) for the maps where several show at once. PROPOSED, Ellis to approve (EXPLAINERS_EP4.md).
  * portraits: portrait(name) -> ep4/img/portraits/<name>_ht.png (pv4_cut halftone), else None (draw a placeholder).

READING TIME (Ellis, Nov 27): every text stays fully visible at least read_time(text) s (0.3 s a word + 1.2 s, floor
2.5 s; definitions and key claims 4 s). A piece whose text needs longer than its slot runs long and reports the overrun.
Body text 36 px+, labels 28 px+, inside 96/54 px of the edge.
"""
import glob, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
EP4 = os.path.abspath(os.path.join(HERE, '..'))
PROJ = os.path.abspath(os.path.join(EP4, '..'))
EP3_DIR = os.path.join(PROJ, 'ep3')          # the real Ep 3 folder (EP3 itself is aliased to EP4 below)
EP3T = os.path.join(EP3_DIR, 'tools')
EP2 = os.path.join(PROJ, 'ep2')
EP2T = os.path.join(EP2, 'tools')
EP1T = os.path.join(PROJ, 'ep1', 'tools')
for _p in (EP1T, EP2T, EP3T, HERE):      # ep4/tools first, then ep3, so a port shadows the older file of the same name
    if _p in sys.path:
        sys.path.remove(_p)
    sys.path.insert(0, _p)
from vkit import *          # noqa: F401,F403  (stage, desk, Words, palette, kit helpers)
import vkit as _vk

# ---------------------------------------------------------------- where things go
BUILD = os.path.join(EP4, 'build')
RENDERS = 'C:/15minhistory_renders/ep4/renders'
OUT_2D = RENDERS + '/2d'
AUDIO = os.path.join(EP4, 'public', 'audio')
SCRIPT = os.path.join(EP4, 'script', 'SCRIPT.md')
PORTRAITS = os.path.join(EP4, 'img', 'portraits')
ARC4 = lambda f: os.path.join(EP4, 'img', 'archival', f)            # Ep 4's real images
ARC3 = lambda f: os.path.join(EP3_DIR, 'img', 'archival', f)            # Ep 3's (reuse, no download)
ARC2 = lambda f: os.path.join(EP2, 'img', 'archival', f)
FLOW2 = os.path.join(EP2, 'flow', 'in')                             # the series' Flow textures (paper, card, parchment)
EP3_BUILD = os.path.join(EP3_DIR, 'build')                              # Ep 3's sea textures (carib_sea_*.png) live here
os.makedirs(BUILD, exist_ok=True)
os.makedirs(os.path.join(BUILD, 'logs'), exist_ok=True)


def no_d(path):
    """refuse any path on the corrupted D: drive (renders, caches, anything)"""
    p = str(path).replace('\\', '/').lower()
    if p.startswith('d:') or p.startswith('/d/') or p.startswith('//?/d:'):
        raise SystemExit(f'refusing to write to D: ({path}): the D: SSD is corrupted; Ep 4 renders go to {OUT_2D}')
    return path


def out_dir(kind):
    """C:/15minhistory_renders/ep4/renders/2d/<kind>/, made if missing"""
    d = no_d(f'{OUT_2D}/{kind}')
    os.makedirs(d, exist_ok=True)
    return d


# ---------------------------------------------------------------- palette (the channel's, plus Ep 4 roles)
TEAL, TEAL_D = _vk.TE, _vk.TE_D            # #2FE0C4  the United States; anything that explains
CORAL, CORAL_D = _vk.CO, _vk.CO_D          # #FF6F61  the places acted on
ORANGE, ORANGE_D = _vk.OR, _vk.OR_D        # #FF9F1C  labels and dates (tape strips)
BLACK = '#111111'
SPAIN, SPAIN_D = '#C9A24B', '#9c7c33'      # faded ochre (callbacks only)
CREAM, BONE, BONE_D, INK = _vk.CREAM, _vk.BONE, _vk.BONE_D, _vk.INK
GREY, GREY_D = '#8d877c', '#5f5a52'
CORAL_L, CORAL_LL = '#FF9C92', '#FFC7C0'   # coral tints
TEAL_L = '#8FF0E0'
CHINA, CHINA_D = '#5D7FD6', '#3F5DB0'      # kept so Ep 3 imports still resolve (not used in Ep 4)
POWERS = {                                 # Europe's navies (Venezuela 1902, Haiti's creditors): greys + hatches
    'britain': dict(fill='#9a948a', hatch='diag'),
    'germany': dict(fill='#7d7870', hatch='cross'),
    'italy': dict(fill='#a3a7ad', hatch='horiz'),
    'france': dict(fill='#8a8f96', hatch='dots'),
}
# PROPOSED (Ellis to approve): every country the U.S. acts on is coral-family, told apart by tint and hatch, so the
# "acted on" role holds on every map. Colombia is the one that is NOT acted on directly in Panama's story -> warm grey,
# then Panama splits off it in coral. Mexico is big, so it gets the lightest tint to keep the map from going all coral.
COUNTRY = {
    'cuba':      dict(fill=CORAL,    hatch=None,    edge=CORAL_D),
    'puerto_rico': dict(fill=CORAL,  hatch=None,    edge=CORAL_D),
    'panama':    dict(fill=CORAL,    hatch=None,    edge=CORAL_D),
    'nicaragua': dict(fill=CORAL_L,  hatch='diag',  edge=CORAL_D),
    'haiti':     dict(fill=CORAL,    hatch='dots',  edge=CORAL_D),
    'dominican': dict(fill=CORAL_L,  hatch='horiz', edge=CORAL_D),
    'mexico':    dict(fill=CORAL_LL, hatch='vert',  edge=CORAL_D, ink=0.15, lw=0.55, sp=1.35),   # Dec 7: the big one, quiet hatch
    'colombia':  dict(fill='#b3aa9a', hatch=None,   edge=GREY_D),
    'venezuela': dict(fill=CORAL_LL, hatch=None,    edge=CORAL_D),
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


# ---------------------------------------------------------------- narration: real words.json, else an estimate
WPM, SPEEDUP = 178.0, 1.10
SEC_PER_WORD = 60.0 / WPM / SPEEDUP          # 0.3064 s
BEAT, PARA_GAP, LEAD_IN, TAIL = 0.55, 0.25, 0.50, 0.40
TESTIMONY_WPM = 150.0


def _chap_num(stem):
    m = re.match(r'ch(\d+)', str(stem))
    if not m:
        raise KeyError(f'not a chapter stem: {stem!r} (want chNN or chNN_name)')
    return int(m.group(1))


def real_stem(stem):
    """the recorded stem for a chapter (any ep4/public/audio/chNN_*.words.json), or None while it isn't recorded"""
    n = _chap_num(stem)
    exact = os.path.join(AUDIO, f'{stem}.words.json')
    if os.path.exists(exact):
        return stem
    hits = sorted(glob.glob(os.path.join(AUDIO, f'ch{n:02d}_*.words.json')))
    return os.path.basename(hits[0])[:-len('.words.json')] if hits else None


def script_chapters(path=SCRIPT):
    """{n: [paragraph, ...]} narration only, same rules as script/count_words.py; plus {n: [(after_para_idx, text)]}
    for the VOICE lines"""
    paras, voice, cur = {}, {}, None
    for line in open(path, encoding='utf-8').read().splitlines():
        m = re.match(r'## (\d+) \| (.+)', line)
        if m:
            cur = int(m.group(1))
            paras[cur], voice[cur] = [], []
            continue
        if line.startswith('## '):
            cur = None
            continue
        if cur is None or not line.strip():
            continue
        if line[0] in '>|#`-' or line.startswith('**') or line.strip() == '---':
            continue
        if line.startswith('VOICE'):
            voice[cur].append((len(paras[cur]), line.split(':', 1)[1].strip()))
            continue
        if line.strip() in ('[pause]', '[beat]'):
            if paras[cur]:
                paras[cur][-1] += ' [beat]'
            continue
        paras[cur].append(line.strip())
    return paras, voice


def estimate_words(n, path=SCRIPT):
    """a words.json-shaped dict for chapter n from the script: {'words': [{'w','s','e'}], 'duration', 'estimated': True}"""
    paras, _ = script_chapters(path)
    if n not in paras:
        raise KeyError(f'chapter {n} not in {path}')
    t, out = LEAD_IN, []
    for pi, p in enumerate(paras[n]):
        if pi:
            t += PARA_GAP
        p = re.sub(r'[*{}]', '', p)
        for tok in re.findall(r'\[(?:beat|pause)\]|\S+', p):
            if tok.startswith('['):
                t += BEAT
                continue
            out.append({'w': tok, 's': round(t, 3), 'e': round(t + SEC_PER_WORD * 0.92, 3)})
            t += SEC_PER_WORD
    return {'words': out, 'duration': round(t + TAIL, 3), 'estimated': True}


def _load(stem):
    rs = real_stem(stem)
    if rs:
        d = json.load(open(os.path.join(AUDIO, rs + '.words.json'), encoding='utf-8'))
        d['estimated'] = False
        d['stem'] = rs
        return d
    d = estimate_words(_chap_num(stem))
    d['stem'] = None
    return d


class Words4(_vk.Words):
    """Ep 4 narration word timings: Words4('ch04', t0) or Words4('ch04_big_stick'). .at(phrase) / .end(phrase) relative
    to t0. Real words.json when the chapter is recorded, else the script estimate (self.estimated True)."""

    def __init__(self, stem, t0=0.0):
        d = _load(stem)
        self.w = d['words']
        self.t0 = t0
        self.stem = d['stem'] or stem
        self.estimated = d['estimated']
        self.dur = d['duration']


def duration(stem):
    return _load(stem)['duration']


def is_estimated(stem):
    return real_stem(stem) is None


def wav(stem):
    """the chapter WAV, or None while it isn't recorded (tools then lay a silent track)"""
    rs = real_stem(stem)
    return os.path.join(AUDIO, rs + '.wav') if rs else None


def slot4(stem, first, last=None, pre=0.15):
    """(stem, a, b): from just before the first word of `first` to the end of the last word of `last` (or the
    chapter's end) in that chapter's WAV (or the estimate), in seconds. EXPLAINERS_EP4.md's slots are written this way."""
    W0 = Words4(stem)
    a = max(0.0, W0.at(first) - pre)
    b = W0.end(last) if last else W0.dur
    return stem, a, b


def testimony_len(text):
    """estimated seconds of a VOICE line at 150 wpm (until the testimony take exists)"""
    return len(re.findall(r"[\w'’-]+", text)) / TESTIMONY_WPM * 60.0


def stage4(name, dur, grain=0.35, bg=True):
    """vkit.stage, building into ep4/build/<name>/"""
    S = _vk.stage(name, dur, grain=grain, bg=bg)
    S.dir = os.path.join(BUILD, name)
    os.makedirs(S.dir, exist_ok=True)
    return S


def portrait(name):
    """the halftone cutout ep4/img/portraits/<name>_ht.png (pv4_cut.py, Dec 7), or None (caller draws a placeholder).
    The Flow duotones (<name>_duo.png) stay on disk, unused (a thumbnail option)."""
    p = os.path.join(PORTRAITS, f'{name}_ht.png')
    return p if os.path.exists(p) else None


def retarget(mod, kind=None):
    """point an imported Ep 1/2/3 module at Ep 4 without editing it: its narration (Words3/Words2/Words), its EP folder,
    its build folder and, if `kind` is given, its OUT folder on C:. Returns the module."""
    for k in ('Words3', 'Words2', 'Words'):
        if hasattr(mod, k):
            setattr(mod, k, Words4)
    for k in ('EP3', 'EP2', 'EP'):
        if hasattr(mod, k):
            setattr(mod, k, EP4)
    if hasattr(mod, 'BUILD'):
        mod.BUILD = BUILD
    for k in ('stage2', 'stage3'):
        if hasattr(mod, k):
            setattr(mod, k, stage4)
    if hasattr(mod, 'out_dir'):
        mod.out_dir = out_dir
    if kind:
        for k in ('OUT', 'OUT_Q', 'OUT_DESK'):
            if hasattr(mod, k):
                setattr(mod, k, out_dir(kind))
    for k in ('OUT', 'OUT_Q', 'OUT_DESK', 'OUT_TERMS', 'OUT_2D'):
        v = getattr(mod, k, None)
        if isinstance(v, str) and ('ep3' in v.replace('\\', '/') or v.replace('\\', '/').lower().startswith('d:')):
            setattr(mod, k, out_dir(kind or 'misc') if k != 'OUT_2D' else OUT_2D)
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
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sh.save(out, quality=88)
    return out


# ---------------------------------------------------------------- Ep 3 names, so copied Ep 3 tools run unchanged
Words3 = Words4
stage3 = stage4
slot3 = slot4
EP3 = EP4                 # ex_style3's EP3 meant 'this episode's folder'; the real Ep 3 folder is EP3_DIR
CHAPTER_STEMS = {1: 'ch01_the_order', 2: 'ch02_the_question', 3: 'ch03_the_promise_rewritten', 4: 'ch04_big_stick',
                 5: 'ch05_the_ditch', 6: 'ch06_the_police', 7: 'ch07_dollars', 8: 'ch08_morals', 9: 'ch09_haiti',
                 10: 'ch10_he_has_we_have', 11: 'ch11_peralte', 12: 'ch12_back_to_the_question', 13: 'ch13_end_screen'}


if __name__ == '__main__':          # python ex_style4.py [n]  -> the estimated (or real) word times of chapter n
    ns = [int(a) for a in sys.argv[1:]] or list(range(1, 14))
    for n in ns:
        W = Words4(f'ch{n:02d}')
        print(f'ch{n:02d} {"EST" if W.estimated else W.stem} {W.dur:.2f} s, {len(W.w)} words')
