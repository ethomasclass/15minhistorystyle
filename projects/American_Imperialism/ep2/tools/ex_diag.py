"""Shared pieces for the Ep 2 DIAGRAM explainers (#4 one_in_ten, #5 headline, #9 maine, #12 bars, #13 two_accounts).
Built on ex_style (palette, Words2, read_time) and Ep 1's kit, without touching either.

  from ex_diag import *

  Reads        a register of every on-screen text: when it has fully appeared, when it starts to leave; .check() prints
               the reading-time table and returns the earliest time the clip may end
  layers       the desk (BG) and the pieces on it (FG) move with one camera, the desk a little less (parallax)
  paper()      a sheet lying on the desk with a soft two-part shadow (contact + lift)
  strip()      the orange label strip, measured with the real font so the strip fits the words
  finish()     frames -> mp4 (kit finish + its sfx), the chapter narration from a to b laid under it (silence after b if
               the clip runs long), plus review stills, all on the USB SSD
"""
import math, os, shutil, subprocess, sys
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_style import *          # noqa: F401,F403
import ex_style as XS
import vkit as _vk
from kit import Stage, COMMON_DEFS, fam, FPS, W, H   # noqa: F401
from PIL import ImageFont

KIT = _vk.KIT
FONTDIR = os.path.abspath(os.path.join(KIT, '..', 'fonts'))
FONTFILE = {'Abril': 'AbrilFatface-full.ttf', 'Inter8': 'Inter-800-full.ttf', 'Inter': 'Inter-600-full.ttf',
            'Plex': 'IBMPlexMono-full.ttf', 'Playfair': 'PlayfairDisplay-900-full.ttf', 'Elite': 'SpecialElite.ttf'}
_FC = {}


def font(family, size):
    k = (family, int(size))
    if k not in _FC:
        _FC[k] = ImageFont.truetype(os.path.join(FONTDIR, FONTFILE[family]), int(size))
    return _FC[k]


def tw(s, family, size, spacing=0.0):
    """the real width of a line of text in px"""
    return font(family, size).getlength(s) + spacing * max(0, len(s) - 1)


def wrap(s, family, size, width):
    """greedy line breaks for one paragraph at a given width, then balanced so the last line isn't a lone word"""
    words = s.split()

    def go(wd):
        lines, cur = [], ''
        for w_ in words:
            t = (cur + ' ' + w_).strip()
            if cur and tw(t, family, size) > wd:
                lines.append(cur); cur = w_
            else:
                cur = t
        lines.append(cur)
        return lines
    lines = go(width)
    n, wd = len(lines), width
    while wd > 200:
        tr = go(wd - 10)
        if len(tr) > n:
            break
        lines, wd = tr, wd - 10
    return lines


# ---------------------------------------------------------------- reading time
class Reads:
    """every text on screen: name, words, t_in (fully appeared), t_out (starts to leave; None = stays to the end)"""

    def __init__(self):
        self.items = []

    def add(self, text, t_in, t_out=None, key=False, size=None, kind='label'):
        self.items.append(dict(text=text, t_in=t_in, t_out=t_out, key=key, size=size, kind=kind))
        return t_in

    def need(self, it):
        return max(read_time(it['text']), 4.0 if it['key'] else 0.0)

    def min_end(self):
        """the clip may not end before every text that stays to the end has had its reading time"""
        return max([it['t_in'] + self.need(it) for it in self.items if it['t_out'] is None] + [0])

    def check(self, dur, log=None):
        bad = []
        rows = []
        for it in self.items:
            out = dur if it['t_out'] is None else it['t_out']
            have, need = out - it['t_in'], self.need(it)
            ok = have >= need - 1e-3
            if it['size'] is not None:
                lim = MIN_BODY_PX if it['kind'] == 'body' else MIN_LABEL_PX
                if it['size'] < lim:
                    ok = False
            rows.append(f"  {'ok ' if ok else 'BAD'} {have:5.2f}s >= {need:4.2f}s  {it['size'] or '':>4}px  {it['text']}")
            if not ok:
                bad.append(it['text'])
        print('reading time:\n' + '\n'.join(rows))
        if log is not None:
            log.extend(rows)
        if bad:
            raise SystemExit('reading-time rule broken: ' + '; '.join(bad))


# ---------------------------------------------------------------- stage, desk, camera
SHADOW_DEFS = ('<filter id="sh3" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3"/></filter>'
               '<filter id="sh10" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10"/></filter>'
               '<filter id="sh22" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="22"/></filter>'
               '<filter id="paperfx" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="7" result="n"/>'
               '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0.35  0 0 0 0 0.3  0 0 0 0 0.22  0 0 0 0.07 0"/></filter>'
               '<radialGradient id="pool" cx="50%" cy="46%" r="62%"><stop offset="0" stop-color="#fff6e0" stop-opacity="0.075"/>'
               '<stop offset="1" stop-color="#fff6e0" stop-opacity="0"/></radialGradient>')


def stage3(name, dur, grain=0.35):
    """Ep 1's stage (fonts, desk gradient, soft filters) building into ep2/build/<name>/, without touching ep1/build"""
    S = Stage(name, dur, bg='#16140f', press=False, grain=grain)
    S.dir = os.path.join(BUILD, name)
    if os.path.isdir(os.path.join(S.dir, 'f')):
        shutil.rmtree(os.path.join(S.dir, 'f'))
    os.makedirs(S.dir, exist_ok=True)
    S.defs.append(COMMON_DEFS.replace('stdDeviation="14"', 'stdDeviation="10"'))
    S.defs.append(_vk.DESK_GRAD)
    S.defs.append(SHADOW_DEFS)
    return S


def desk2(props=True):
    """Ep 1's warm dark desk, a soft pool of lamp light, and (optionally) a few out-of-focus things at the edges so the
    parallax reads: the corner of a blotter, a pencil, a sheet of paper"""
    o = _vk.desk() + '<rect width="1920" height="1080" fill="url(#pool)"/>'
    if props:
        o += ('<g opacity="0.55" filter="url(#sh3)">'
              '<path d="M-60,820 L330,880 L280,1200 L-110,1140 z" fill="#2c2a24"/>'
              '<path d="M-60,820 L330,880 L326,904 L-64,844 z" fill="#3a372f"/>'
              '<g transform="translate(1700,-40) rotate(14)"><rect x="0" y="0" width="420" height="300" fill="#2f2c26"/>'
              '<rect x="0" y="0" width="420" height="300" fill="none" stroke="#3d3a32" stroke-width="4"/>'
              + ''.join(f'<rect x="40" y="{80 + k * 34}" width="{300 - (k % 3) * 60}" height="10" fill="#3b3830"/>' for k in range(6)) + '</g>'
              '</g>')
    return o


class Cam:
    """one calm camera: keys (t, cx, cy, zoom) splined (kit Camera, no wobble); layer(t, k) is the transform for a layer
    with parallax depth k (1 = moves with the camera, 0.5 = half as much)"""

    def __init__(self, keys):
        from kit import Camera
        self.c = Camera(keys, wobble=0.0)

    def layer(self, t, k=1.0):
        x, y, z, _ = self.c.at(t)
        zk = z ** k
        x = 960 + (x - 960) * k
        y = 540 + (y - 540) * k
        return f'translate(960 540) scale({zk:.5f}) translate({-x:.2f} {-y:.2f})'

    def zmax(self, t0, t1):
        return max(self.c.at(t0 + (t1 - t0) * i / 200)[2] for i in range(201))


def layers(S, bg, mid=''):
    """the scene tree: BG (desk), MID (static things on the desk, drawn once), FG with the per-frame group ov"""
    S.world.append(f'<g id="BG">{bg}</g><g id="MID">{mid}</g><g id="FG"><g id="ov"></g></g>')


# ---------------------------------------------------------------- pieces
def paper(w, h, fill=CREAM, lift=1.0, edge=None, c=0, grain=True, body=''):
    """a sheet centred on 0,0, lying on the desk: a tight contact shadow and a wider soft one that grows with lift"""
    p = f'M{-w / 2 + c},{-h / 2} L{w / 2 - c},{-h / 2} L{w / 2},{-h / 2 + c} L{w / 2},{h / 2 - c} L{w / 2 - c},{h / 2} L{-w / 2 + c},{h / 2} L{-w / 2},{h / 2 - c} L{-w / 2},{-h / 2 + c} z' if c else \
        f'M{-w / 2},{-h / 2} h{w} v{h} h{-w} z'
    o = (f'<path d="{p}" fill="#000" opacity="{0.28 + 0.12 * lift:.2f}" filter="url(#sh22)" transform="translate({10 * lift:.1f},{18 * lift:.1f})"/>'
         f'<path d="{p}" fill="#000" opacity="0.45" filter="url(#sh3)" transform="translate(2,3)"/>'
         f'<path d="{p}" fill="{fill}"/>')
    if grain:                     # a faint warm light-to-shade across the sheet (noise is too slow per frame)
        o += f'<path d="{p}" fill="url(#sheetshade)"/>'
    if edge:
        o += f'<path d="{p}" fill="none" stroke="{edge}" stroke-width="3"/>'
    return o + body


SHEET_SHADE = ('<linearGradient id="sheetshade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0.10"/>'
               '<stop offset="0.55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#5a4a30" stop-opacity="0.14"/></linearGradient>')
SHADOW_DEFS += SHEET_SHADE


def strip(x, y, s, size=44, prog=1.0, fill=ORANGE, ink=INK, rot=-1.5, anchor='start', family='Abril', pad=None):
    """the channel's label strip (orange tape, torn edges) sized to the words with real metrics; wipes on left to right.
    y is the text baseline. Returns svg."""
    if prog <= 0:
        return ''
    pad = size * 0.32 if pad is None else pad
    wt = tw(s, family, size) + 2 * pad
    hh = size * 1.2
    x0 = x if anchor == 'start' else (x - wt if anchor == 'end' else x - wt / 2)
    p = clamp(prog)
    cid = f'st{abs(hash((x, y, s))) % 10 ** 8}'
    o = (f'<g transform="rotate({rot} {x0 + wt / 2:.1f} {y - size * 0.35:.1f})"><clipPath id="{cid}"><rect x="{x0 - 12:.1f}" y="{y - hh * 1.2:.1f}" '
         f'width="{(wt + 24) * p:.1f}" height="{hh * 1.8:.1f}"/></clipPath><g clip-path="url(#{cid})">'
         f'<rect x="{x0 + 4:.1f}" y="{y - hh * 0.8 + 6:.1f}" width="{wt:.1f}" height="{hh:.1f}" fill="#000" opacity="0.35" filter="url(#sh3)"/>'
         f'<rect x="{x0:.1f}" y="{y - hh * 0.8:.1f}" width="{wt:.1f}" height="{hh:.1f}" fill="{fill}" filter="url(#tear)"/>'
         f'<text x="{x0 + pad:.1f}" y="{y:.1f}" font-family="{fam(family)}" font-size="{size}" fill="{ink}" xml:space="preserve">{escape(s)}</text></g></g>')
    return o


def txt(x, y, s, size, family='Inter8', fill=CREAM, anchor='start', op=1.0, spacing=0, extra=''):
    if op <= 0.001:
        return ''
    ls = f' letter-spacing="{spacing}"' if spacing else ''
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{fam(family)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"'
            f' opacity="{op:.3f}"{ls} xml:space="preserve" {extra}>{escape(s)}</text>')


def smooth(t, t0, d):
    """0..1 eased (in-out) from t0 over d seconds"""
    return _vk.ease_io((t - t0) / d) if d > 0 else float(t >= t0)


def qpop(t, t0, d=0.5, s=0.9):
    """a calm pop on twos with a small overshoot"""
    return _vk.back_out((_vk.step12(t) - t0) / d, s) if t >= t0 else 0.0


def settle(t, t0, d=0.45, drop=26):
    """a sheet or card set down on the desk: returns (alpha, dy, lift) eased, smooth (not on twos)"""
    if t < t0:
        return 0.0, drop, 1.6
    u = clamp((t - t0) / d)
    e = _vk.ease_out(u, 3)
    return clamp(u * 2.5), drop * (1 - e), 1.0 + 0.6 * (1 - e)


def stamp_svg(top, word, color=CORAL, size=72, rot=-6, seed=3):
    """a rubber stamp: a double-ruled box, the date over the word, ink slightly broken. Centred on 0,0."""
    w = max(tw(word, 'Abril', size), tw(top, 'Inter8', size * 0.5, 4)) + size * 0.9
    h = size * 2.05
    o = (f'<g transform="rotate({rot})" filter="url(#tear)"><g opacity="0.92">'
         f'<rect x="{-w / 2:.1f}" y="{-h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="10" fill="none" stroke="{color}" stroke-width="8"/>'
         f'<rect x="{-w / 2 + 13:.1f}" y="{-h / 2 + 13:.1f}" width="{w - 26:.1f}" height="{h - 26:.1f}" rx="5" fill="none" stroke="{color}" stroke-width="3"/>'
         f'<text x="0" y="{-h / 2 + size * 0.78:.1f}" font-family="{fam("Inter8")}" font-size="{size * 0.5:.0f}" fill="{color}" text-anchor="middle" letter-spacing="4">{escape(top)}</text>'
         f'<text x="0" y="{h / 2 - size * 0.42:.1f}" font-family="{fam("Abril")}" font-size="{size}" fill="{color}" text-anchor="middle">{escape(word)}</text>'
         f'</g></g>')
    return o, w, h


def stamp_in(t, t0, d=0.22):
    """a stamp coming down: (scale, alpha); slams from 1.5x to 1 with a tiny settle"""
    if t < t0:
        return 0, 0
    u = (t - t0) / d
    if u < 1:
        return 1.5 - 0.5 * u * u, clamp(u * 3)
    v = u - 1
    return 1 + 0.03 * math.exp(-v * 3) * math.sin(v * 6), 1.0


# ---------------------------------------------------------------- finish
NOTES = os.path.join(BUILD, 'EXPLAINERS_B_NOTES.md')


def finish(S, frame, stem, a, b, still_ts, slot=None, audio_fade=0.25):
    """render every frame, encode with the kit finish (grain, vignette, sfx from events.json), lay the narration
    stem[a:b] under it (padded with silence if the clip runs past b), save stills; returns the mp4 path"""
    S.write(frame)
    print('render', S.name, flush=True)
    subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), S.dir], check=True, capture_output=True)
    silent = os.path.join(S.dir, 'silent.mp4')
    subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), S.dir, silent], check=True, capture_output=True)
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, S.name + '.mp4')
    wav = os.path.join(XS.EP2, 'public', 'audio', stem + '.wav')
    has_sfx = bool(S.sounds)
    fl = (f'[1:a]atrim=0:{b - a:.3f},asetpts=N/SR/TB,afade=t=out:st={b - a - audio_fade:.3f}:d={audio_fade},apad[v]')
    if has_sfx:
        fl += ';[0:a]volume=0.55[s];[v][s]amix=inputs=2:normalize=0:duration=first[m]'
        amap = '[m]'
    else:
        amap = '[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-ss', f'{a:.3f}', '-i', wav, '-filter_complex', fl,
                    '-map', '0:v', '-map', amap, '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{S.dur:.3f}', out], check=True)
    for ts in still_ts:
        k = min(int(round(ts * FPS)), int(round(S.dur * FPS)) - 1)
        shutil.copy(os.path.join(S.dir, 'f', f'{k:04d}.png'), os.path.join(OUT, f'{S.name}_{ts:05.2f}.png'))
    print('clip', out, round(S.dur, 2), 's', flush=True)
    return out


def still_only(S, frame, ts):
    """quick look: write the scene, keep only the frames at times ts, render them in one pass; returns PNG paths"""
    S.write(frame)
    fn = os.path.join(S.dir, 'frames.ndjson')
    lines = open(fn).read().splitlines()
    open(fn, 'w').write(''.join(lines[min(len(lines) - 1, int(round(t * FPS)))] + '\n' for t in ts))
    subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), S.dir], check=True, capture_output=True)
    outs = []
    for i, t in enumerate(ts):
        p = os.path.join(S.dir, f'still_{t:05.2f}.png')
        shutil.move(os.path.join(S.dir, 'f', f'{i:04d}.png'), p)
        outs.append(p)
    return outs


# ---------------------------------------------------------------- flat redraw of a flat plate, in the palette
def trace_palette(path, crop, cmap, width, work=1000, eps=0.9, min_area=10, bg_key=None, med=5):
    """redraw a flat-colour plate as palette vector shapes: every pixel goes to its nearest source colour in cmap
    ({'#src': '#dst' or None}); regions mapped to None are dropped; if bg_key is given, only the part of that colour
    that touches the border is dropped (so dark shapes inside the drawing stay). Returns (svg, (w, h), k) with k the
    scale from crop pixels to svg pixels."""
    import cv2
    import numpy as np
    im = cv2.imread(path)
    x0, y0, x1, y1 = crop
    im = im[y0:y1, x0:x1]
    s = work / im.shape[1]
    im = cv2.resize(im, (work, int(im.shape[0] * s)), interpolation=cv2.INTER_AREA)
    im = cv2.bilateralFilter(im, 7, 30, 7)
    srcs = list(cmap)
    cen = np.array([[int(c[5:7], 16), int(c[3:5], 16), int(c[1:3], 16)] for c in srcs], np.float32)
    lab = np.argmin(((im[:, :, None, :].astype(np.float32) - cen[None, None]) ** 2).sum(-1), -1).astype(np.uint8)
    lab = cv2.medianBlur(lab, med)
    keep = np.ones(lab.shape, bool)
    if bg_key is not None:
        bi = srcs.index(bg_key)
        m = (lab == bi).astype(np.uint8)
        n, cc = cv2.connectedComponents(m)
        border = set(np.unique(np.concatenate([cc[0], cc[-1], cc[:, 0], cc[:, -1]]))) - {0}
        keep &= ~np.isin(cc, list(border))
    k = width / work
    out = ''
    for i, src in enumerate(srcs):
        dst = cmap[src]
        if dst is None:
            continue
        m = ((lab == i) & keep).astype(np.uint8) * 255
        if not m.any():
            continue
        d = _vk_path(m, k, eps, min_area)
        out += f'<path d="{d}" fill="{dst}" stroke="{dst}" stroke-width="1.4" stroke-linejoin="round" fill-rule="evenodd"/>'
    return out, (width, int(lab.shape[0] * k)), k * s


def _vk_path(mask, k, eps, min_area):
    from vtrace import _path
    return _path(mask, k, eps, min_area)
