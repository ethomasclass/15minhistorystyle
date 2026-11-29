"""The Ep 2 quote card (port of ep1/tools/qcard.py). One spec per card in CARDS below.

How it plays: a halftone newspaper cutout (Flow, on flat #00FF00, keyed here) is laid on the desk like a clipping: it
drops or slides in with a soft shadow that tightens as it lands, sits at a slight angle, and breathes a little on holds.
The name lands on the orange strip (bone in the quiet palette) with the source line under it; then the quote builds word
by word on the narrator's own timing, with teal underlines drawing under key words as they are said. Optional teal
handwritten note, a credit line, and a slow push over the whole card.

Layouts (layout=...):
  'desk'       (Ep 1 grammar) the cutout lands at centre, then glides left; the quote builds in big type beside it
  'letter'     the cutout lands on the left, a letter sheet slides in beside it. Either the quote builds on the sheet in
               ink (parts=[...]: each part builds, and on the next part the earlier ones shrink up the sheet and stay
               readable), or doc=dict(...) sets an excerpt on the sheet that is read, not spoken, and marks=[...] underline
               phrases of it as the narrator says them
  'broadside'  no portrait: a printed broadside stamps down on the desk and the slogan stamps on, word by word
  'songsheet'  no portrait: a flat music-hall sheet-music cover drops on the desk and the lyric builds on it

Reading time (ex_style rules, with Ellis's Nov 28 change): every text is logged in a Reads ledger. With
READ_FROM = 'first_word' a word-by-word quote's reading time counts from its first spoken word (the viewer reads along),
but the quote always stays at least MIN_AFTER s after its last word; set READ_FROM = 'shown' (or read_from='shown' on one
card) to count from the last word again. Text that is not built on the voice (a doc excerpt, a note) counts from when it
is fully shown. If the card runs past the narration slot (`slot_end`), it runs long, the narration stops at the slot end
(the next line is not laid under the hold), and the overrun is printed.

  python qcard.py                           render every card (mp4 + stills each) to OUT_Q, one at a time
  python qcard.py hay garcia_letter         render those cards
  python qcard.py --test hay 2 5 9          a few test frames into ep2/build/qc_hay/test/

ADDING A CARD: copy a spec. Needed: stem, start (first narrated words of the slot; the card opens `lead` s before),
slot_end (the first words after the slot; None = the chapter's end), name/name_at, source/source_at, credit, and either
quote=... (one part) or parts=[dict(text=..., underline=[...]), ...], plus cut=dict(path=...) for a portrait. Phrases are
matched to the words.json with Ep 1's Words rules (case and punctuation ignored); the quote's words may skip narrated
words between them ("I lived in the monster," he wrote, "and I know..."). A '|' in source breaks its line by hand.
"""
import math, os, shutil, subprocess, sys, json, hashlib
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from scipy.spatial import cKDTree

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_maps import *                         # noqa: F401,F403  palette, Words2, tw, T, strip, Reads, g, lerp, mix, ...
from ex_maps import KIT, EP2, BUILD, read_time
from ex_two_cards import paper_texture
from kit import note, FPS
import vkit as _vk

FLOW = os.path.join(EP2, 'flow', 'in')
PARTS = os.path.join(BUILD, 'qcard_parts')
OUT_Q = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/quotes'
os.makedirs(PARTS, exist_ok=True)

READ_FROM = 'first_word'      # 'first_word' (read along with the voice) or 'shown' (from the last word): one switch
MIN_AFTER = 1.5               # a quote always stays at least this long after its last word


def HT(name):
    return os.path.join(FLOW, f'qc_{name}_halftone.jpg')


CARDS = {
    'hay': dict(stem='ch07_a_splendid_little_war', start='From London', slot_end='The city of Santiago', layout='desk', bg='coral',
                quote='It has been a splendid little war.', underline=['splendid little war'],
                cut=dict(path=HT('hay'), rot=-2.2, enter='drop'),
                name='JOHN HAY', name_at='John Hay',
                source='LETTER TO THEODORE ROOSEVELT,|JULY 27, 1898', source_at='letter to Roosevelt',
                credit='PORTRAIT AFTER A PHOTOGRAPH OF JOHN HAY (HALFTONE)'),
    'garcia_letter': dict(stem='ch10_two_letters', start='This was his answer', slot_end='The other letter', layout='letter', quiet=True,
                          parts=[dict(text='We are not savages, ignoring the rules of civilized warfare.', underline=['not savages']),
                                 dict(text=('We are a poor, ragged army, as ragged and as poor as was the army of your forefathers '
                                            'in their noble war for independence.'), underline=['your forefathers'])],
                          # the forehead scar: Flow drew it as a pale drop; re-screened dot by dot to the skin's tone, with a
                          # small healed mark drawn back in (box and scar line in the Flow image's own pixels)
                          cut=dict(path=HT('garcia'), rot=-1.6, enter='slide', open_bottom=True,
                                   retouch=dict(box=(1176, 322, 1290, 474),
                                                scar=[(1224, 362), (1231, 374), (1228, 388), (1235, 401), (1232, 416), (1236, 424)])),
                          name='GEN. CALIXTO GARCÍA', name_at='This was', source='LETTER TO GEN. SHAFTER,|JULY 17, 1898',
                          source_at='his answer', credit='PORTRAIT AFTER A PHOTOGRAPH OF CALIXTO GARCÍA (HALFTONE)'),
    'hearst': dict(stem='ch04_the_newspaper_war', start='Hearst supposedly answered', slot_end='The line first appeared', layout='desk', bg='teal',
                   quote='You furnish the pictures, and I’ll furnish the war.', underline=['I’ll furnish the war'],
                   note=dict(text='probably never said', at="There's no proof", to='proof'),
                   cut=dict(path=HT('hearst'), rot=-2.0, enter='drop'),
                   name='WILLIAM RANDOLPH HEARST', name_at='Hearst supposedly', source='ATTRIBUTED, c. 1897', source_at='supposedly',
                   credit='PORTRAIT AFTER A PHOTOGRAPH OF W. R. HEARST (HALFTONE)'),
    'delome': dict(stem='ch05_pushed', start='It was a private letter', slot_end='Cubans working for independence', layout='letter',
                   # the stolen letter (official 1898 State Department translation, FACTS.md 10); read, not spoken
                   doc=dict(text=('\u2026it once more shows what McKinley is, weak and a bidder for the admiration of the crowd '
                                  'besides being a would-be politician\u2026'),
                            at='private letter', foot='STATE DEPARTMENT TRANSLATION, 1898'),
                   marks=[('weak', 'weak'), ('a bidder for the admiration of the crowd', 'a bidder for the admiration of the crowd')],
                   # the insult in 2026 terms (Ep 1's 'translation:' gloss), written once the second phrase is underlined
                   note=dict(text='in 2026 terms: weak, and a total clout-chaser', after='admiration of the crowd', delay=0.2,
                             dur=1.4, left=True, chars=24),
                   cut=dict(path=HT('delome'), rot=-1.8, enter='slide'),
                   name='ENRIQUE DUPUY DE LÔME', name_at='written by', source='PRIVATE LETTER, PUBLISHED|FEBRUARY 9, 1898',
                   source_at='top diplomat', credit='PORTRAIT AFTER A PHOTOGRAPH OF E. DUPUY DE LÔME (HALFTONE)'),
    'maine_slogan': dict(stem='ch06_the_maine', start='A slogan went around', slot_end="There's a word for", layout='broadside',
                         bg='coral', quote='Remember the Maine! To hell with Spain!', italic=['Maine!'],
                         lines=[['Remember'], ['the', 'Maine!'], ['To', 'hell'], ['with', 'Spain!']],
                         name='A SLOGAN OF 1898', name_at='slogan went around', source=None,
                         credit='BROADSIDE TYPESET FOR THIS VIDEO'),
    'jingo': dict(stem='ch06_the_maine', start='a British music hall song', slot_end='The person who moved', layout='songsheet', bg='teal',
                  quote='We don’t want to fight, but by jingo, if we do.', underline=['by jingo'],
                  lines=[['We', 'don’t', 'want'], ['to', 'fight,'], ['but', 'by', 'jingo,'], ['if', 'we', 'do.']],
                  cover=dict(top='A PATRIOTIC SONG', bottom='LONDON \u00b7 1878'),
                  note=dict(text='by jingo = by golly', at='By jingo was a polite', to='golly'),
                  name='A BRITISH MUSIC HALL SONG', name_at='music hall song', source='1878, TWENTY YEARS BEFORE THE MAINE',
                  source_at='twenty years earlier',
                  credit='SHEET-MUSIC COVER TYPESET FOR THIS VIDEO'),
    'proctor': dict(stem='ch06_the_maine', start='Proctor told the Senate', slot_end='and children whose arms', layout='desk', quiet=True,
                    quote='foul earth, foul air, foul water, and foul food, or none.', slow=True, breaks=[2, 2, 2, 3, 2],
                    cut=dict(path=HT('proctor'), rot=-1.8, enter='drop'),
                    name='SEN. REDFIELD PROCTOR', name_at='Proctor told', source='SPEECH TO THE SENATE,|MARCH 17, 1898',
                    source_at='told the Senate', credit='PORTRAIT AFTER A PHOTOGRAPH OF REDFIELD PROCTOR (HALFTONE)'),
    # Proctor's second line, then (one scene, cut in two at "Translation:") the teal translation note under his name
    'proctor2': dict(stem='ch06_the_maine', start='He said the strongest', slot_end='In April of', layout='letter', quiet=True,
                     parts=[dict(text='not the barbarity practiced by Weyler nor the loss of the Maine,', underline=['the loss of the Maine']),
                            dict(text='the spectacle of a million and a half of people… struggling for freedom.',
                                 underline=['struggling for freedom'])],
                     note=dict(text='Translation: don’t do this for the ship. Do it for the people.', at='Translation', to='the people',
                               left=True, chars=30),
                     cut=dict(path=HT('proctor'), rot=-1.8, enter='drop'),
                     name='SEN. REDFIELD PROCTOR', name_at='He said', source='SPEECH TO THE SENATE,|MARCH 17, 1898',
                     source_at='strongest reason', credit='PORTRAIT AFTER A PHOTOGRAPH OF REDFIELD PROCTOR (HALFTONE)'),
    # the rough cut's slot opens on the quote ('I lived in'); the card opens 2.2 s early so the clipping has landed
    'marti': dict(stem='ch10_two_letters', start='I lived in', lead=2.2, slot_end=None, layout='desk', quiet=True,
                  quote='I lived in the monster, and I know its insides.', underline=['the monster'], slow=True,
                  breaks=[3, 2, 3, 2],
                  cut=dict(path=HT('marti'), rot=-2.0, enter='drop'),
                  name='JOSÉ MARTÍ', name_at='islands of', source='LETTER TO MANUEL MERCADO,|MAY 18, 1895 (TRANSLATED)',
                  source_at='Caribbean', credit='PORTRAIT AFTER A PHOTOGRAPH OF JOSÉ MARTÍ (HALFTONE)'),
}

LEAD = 0.5                    # the card opens this long before the first narrated word of its slot (moving from frame 0)
PUSH = 0.03                   # the slow push over the whole card
CUT_W = 560                   # the cutout's display width
INK_P = '#2a2418'             # ink on paper
INK_SOFT = '#6b5d48'          # the unspoken part of a document
SRC_PX, CREDIT_PX, NAME_PX = 30, 28, 50

# coloured fields for variety, as in Ep 1 (bg='teal' / 'coral'; none = the dark desk). On colour: ink type, cream marks,
# underlines, name strip and note; dark source and credit lines. Quiet cards stay on the dark desk.
BGS = {'teal': ('#2bd3b8', '#179b86'), 'coral': ('#ff6f61', '#d94c40')}


def pal(c):
    bg, quiet = c.get('bg'), c.get('quiet', False)
    if bg:
        return dict(bg=bg, txt=INK, mark=CREAM, line=CREAM, strip=CREAM, tag='#2a2522', credit='#3a302c', note=CREAM)
    return dict(bg=None, txt=BONE if quiet else CREAM, mark=TEAL if quiet else ORANGE, line=TEAL,
                strip=BONE if quiet else ORANGE, tag=TAG, credit='#8d857a', note=TEAL)


# ================================================================ the cutout: key the green, no fringe
def key(a):
    """Flow green screen (float rgb array) -> rgb, alpha (from tests/lookdev/cut_sets.py)"""
    a = a.copy()
    r, g_, b = a[..., 0], a[..., 1], a[..., 2]
    green = g_ - np.maximum(r, b)
    alpha = np.clip(1.0 - (green - 0.10) / 0.22, 0, 1)
    a[..., 1] = np.clip(g_ - np.clip(green, 0, 1) * 0.65, 0, 1)
    return a, alpha


def clean_edges(rgb, alpha):
    """(from ep2/tools/cut_cards_ep2.py) clamp green spill, pull the alpha in a pixel, and fill transparent pixels with
    their nearest solid colour so the browser's filtering never blends the screen green into the edge"""
    rgb = rgb.copy()
    r, g_, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    rgb[..., 1] = np.minimum(g_, np.maximum(r, b))
    alpha = nd.grey_erosion(alpha, size=(3, 3))
    solid = alpha > 0.6
    _, (iy, ix) = nd.distance_transform_edt(~solid, return_indices=True)
    rgb = np.where(solid[..., None], rgb, rgb[iy, ix])
    return rgb, alpha


def retouch(rgb, box, scar, scar_w=9.0, lighten=0.75, tone=1.0, seed=5):
    """Re-screen a flaw in a halftone, dot by dot. The print's dot lattice is fitted to the real dots in a ring around the
    ellipse in `box` (x0, y0, x1, y1); each real dot's size is measured and the sizes are filled smoothly across the
    ellipse, then every lattice cell whose centre falls inside it is redrawn as one dot of that size (whole cells, so no
    half dots or doubled dots at the seam). Along `scar` (a polyline) the dots shrink irregularly: a small healed mark,
    lighter but still screened."""
    x0, y0, x1, y1 = box
    m = 90
    H0, W0, _ = rgb.shape
    X0, Y0, X1, Y1 = max(0, x0 - m), max(0, y0 - m), min(W0, x1 + m), min(H0, y1 + m)
    sub = rgb[Y0:Y1, X0:X1].copy()
    H, W, _ = sub.shape
    L = sub.mean(2)
    G = sub[..., 1] - np.maximum(sub[..., 0], sub[..., 2]) > 0.12
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx, cy, rx, ry = (x0 + x1) / 2 - X0, (y0 + y1) / 2 - Y0, (x1 - x0) / 2, (y1 - y0) / 2
    e = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    lp = L[~G]
    paper = np.median(sub[~G][lp > np.percentile(lp, 90)], axis=0)
    ink = np.median(sub[~G][lp < np.percentile(lp, 8)], axis=0)
    dark = np.clip((paper.mean() - L) / (paper.mean() - ink.mean()), 0, 1) * ~G
    # 1) lattice from the isolated dots in a ring around the hole
    ring = (e > 1.3) & (e < 4.0) & ~G
    d = (dark > 0.5) & ring
    lab, n = nd.label(d)
    cs = np.array(nd.center_of_mass(d, lab, range(1, n + 1)))
    sz = nd.sum(d, lab, range(1, n + 1))
    cs = cs[(sz > 2) & (sz < 45)]
    _, ii = cKDTree(cs).query(cs, k=5)
    v = np.concatenate([cs[ii[:, j]] - cs for j in range(1, 5)])
    v = v[np.hypot(*v.T) < 13]
    v[v[:, 0] < 0] *= -1
    B = np.array([v[v[:, 1] > 0].mean(0), v[v[:, 1] <= 0].mean(0)]).T            # columns: lattice steps (dy, dx)
    Binv = np.linalg.inv(B)
    f = (Binv @ cs.T).T
    ph = np.angle(np.exp(2j * np.pi * f).mean(0)) / (2 * np.pi)
    cell = abs(np.linalg.det(B))
    # nearest lattice node for every pixel
    fy = Binv[0, 0] * yy + Binv[0, 1] * xx - ph[0]
    fx = Binv[1, 0] * yy + Binv[1, 1] * xx - ph[1]
    gy, gx = np.round(fy), np.round(fx)
    ny_ = B[0, 0] * (gy + ph[0]) + B[0, 1] * (gx + ph[1])          # node centre (y, x) for each pixel
    nx_ = B[1, 0] * (gy + ph[0]) + B[1, 1] * (gx + ph[1])
    # 2) each node's ink (sum of darkness in its cell) outside the hole -> filled smoothly across the hole
    node_id = (gy - gy.min()) * (gx.max() - gx.min() + 1) + (gx - gx.min())
    ids, inv = np.unique(node_id, return_inverse=True)
    inv = inv.reshape(H, W)
    ink_sum = np.bincount(inv.ravel(), dark.ravel())
    cnt = np.bincount(inv.ravel())
    covn = ink_sum / np.maximum(cnt, 1)                              # coverage per cell
    node_e = np.bincount(inv.ravel(), e.ravel()) / np.maximum(cnt, 1)
    node_g = np.bincount(inv.ravel(), G.ravel().astype(float)) > 0
    cov_px = covn[inv]
    holeN = node_e <= 1.0
    # Shepard (inverse-distance) fill from the cells in a ring just outside the hole
    ringN = (node_e > 1.08) & (node_e < 1.6) & ~node_g & (cnt > cell * 0.5)
    ncy = np.bincount(inv.ravel(), yy.ravel()) / np.maximum(cnt, 1)
    ncx = np.bincount(inv.ravel(), xx.ravel()) / np.maximum(cnt, 1)
    ky, kx, kv = ncy[ringN], ncx[ringN], covn[ringN]
    fill = np.zeros(len(ids))
    for j in np.where(node_e <= 1.15)[0]:
        wgt = 1.0 / np.maximum(np.hypot(ky - ncy[j], kx - ncx[j]), 1) ** 4
        fill[j] = (wgt * kv).sum() / wgt.sum() * tone
    Tc = np.where(node_e <= 1.15, fill, covn)[inv].astype(np.float32)
    # 3) the scar: shrink dots along a short irregular line
    rng = np.random.default_rng(seed)
    pts = np.array(scar, float) - [X0, Y0]
    seg = np.concatenate([np.linspace(pts[i], pts[i + 1], 40) for i in range(len(pts) - 1)])
    sc = np.zeros((H, W), np.float32)
    wob = np.cumsum(rng.normal(0, 0.25, len(seg)))
    for k, (px, py) in enumerate(seg):
        w = scar_w * (0.35 + 0.65 * np.sin(np.pi * (k + 0.5) / len(seg)) ** 0.6) * (0.75 + 0.5 * rng.random())
        sc = np.maximum(sc, np.clip(1.2 - np.hypot(xx - px - wob[k], yy - py) / w, 0, 1))
    sc = np.clip(sc, 0, 1)
    lip = np.clip(nd.shift(sc, (0, -scar_w * 0.9), order=1) - sc, 0, 1)      # a faint raised lip on one side
    scn = (np.bincount(inv.ravel(), sc.ravel()) / np.maximum(cnt, 1))          # per dot, so whole dots shrink
    lipn = (np.bincount(inv.ravel(), lip.ravel()) / np.maximum(cnt, 1))
    scn = np.clip(scn * 2.2, 0, 1)[inv]
    lipn = np.clip(lipn * 2.2, 0, 1)[inv]
    tgt = Tc * (1 - lighten * scn) * (1 + 0.45 * lipn)
    # 4) draw: one round dot per hole cell at its node, area = coverage * cell, soft edge like the print
    r = np.sqrt(np.clip(tgt, 0, 0.95) * cell / np.pi)
    hsh = np.sin(gy * 12.9898 + gx * 78.233) * 43758.5453
    jr = (hsh - np.floor(hsh)) - 0.5
    dd = np.hypot(yy - ny_ - 0.4 * jr, xx - nx_ + 0.3 * jr)
    a = np.clip((r * (1 + 0.12 * jr) - dd) * 1.6 + 0.5, 0, 1)
    a = nd.gaussian_filter(a, 0.35)
    grain = nd.gaussian_filter(rng.normal(0, 0.012, (H, W)), 0.8)[..., None]
    synth = (paper + grain) * (1 - a[..., None]) + ink * a[..., None]
    inside = holeN[inv]
    out = np.where(inside[..., None], synth, sub)
    res = rgb.copy()
    res[Y0:Y1, X0:X1] = out
    return res


def cutout(key_, c, scale=1.5):
    """the keyed clipping as a PNG at `scale` x its display width; returns (path, display w, display h). Cached by spec."""
    dw = c.get('w', CUT_W)
    sig = hashlib.md5(json.dumps({k: v for k, v in c.items() if k not in ('rot', 'enter')}, sort_keys=True).encode()
                      + str(os.path.getmtime(c['path'])).encode() + b'v5').hexdigest()[:10]
    out = os.path.join(PARTS, f'{key_}_cut_{sig}.png')
    if os.path.exists(out):
        im = Image.open(out)
        return out, dw, dw * im.height / im.width
    raw = np.asarray(Image.open(c['path']).convert('RGB')).astype(np.float32) / 255
    if c.get('retouch'):
        raw = retouch(raw, **c['retouch'])
    rgb, alpha = clean_edges(*key(raw))
    m = alpha > 0.5
    lab, n = nd.label(m)                                   # keep the clipping, drop any specks of noise on the screen
    if n > 1:
        sizes = nd.sum(m, lab, range(1, n + 1))
        keep = 1 + int(np.argmax(sizes))
        alpha = np.where(nd.binary_dilation(lab == keep, iterations=3), alpha, 0)
    ys, xs = np.where(alpha > 0.02)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    rgb, alpha = rgb[y0:y1, x0:x1], alpha[y0:y1, x0:x1]
    if c.get('open_bottom') and (alpha[-1] > 0.5).mean() > 0.05:
        # the clipping runs off the bottom of the Flow frame: close it with a strip of its own paper border, deckled
        Bh = max(14, int(rgb.shape[1] * 0.018))
        border = alpha > 0.6
        inner = nd.binary_erosion(border, iterations=Bh)
        paper = np.median(rgb[border & ~inner].reshape(-1, 3), axis=0) if (border & ~inner).any() else np.array([0.93, 0.88, 0.78])
        rgb[-Bh:] = np.where(alpha[-Bh:, :, None] > 0.5, paper, rgb[-Bh:])
        rng = np.random.default_rng(3)
        rim = np.clip(np.cumsum(rng.normal(0, 0.8, rgb.shape[1])), -4, 4).astype(int)
        H_ = rgb.shape[0]
        for x in range(rgb.shape[1]):
            alpha[H_ - (3 + rim[x]):, x] = 0
    im = Image.fromarray((np.dstack([rgb, alpha]) * 255).clip(0, 255).astype(np.uint8), 'RGBA')
    dh = dw * im.height / im.width
    im = im.resize((int(dw * scale), int(dh * scale)), Image.LANCZOS)
    for f in os.listdir(PARTS):                            # drop stale versions of this card's cutout
        if f.startswith(f'{key_}_cut_'):
            os.remove(os.path.join(PARTS, f))
    im.save(out)
    return out, dw, dh


SHADOW_DEFS = (
    '<filter id="cs_lift" x="-25%" y="-25%" width="150%" height="150%"><feColorMatrix type="matrix" '
    'values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.45 0"/><feGaussianBlur stdDeviation="22"/></filter>'
    '<filter id="cs_rest" x="-15%" y="-15%" width="130%" height="130%"><feColorMatrix type="matrix" '
    'values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.62 0"/><feGaussianBlur stdDeviation="7"/></filter>')


def clipping(uid, w, h, lift):
    """a paper thing laid on the desk, top-left at 0,0: soft drop shadow that tightens and darkens as `lift` goes 1 -> 0"""
    dx, dy = lerp(10, 30, lift), lerp(14, 46, lift)
    o = ''
    if lift < 0.999:
        o += f'<use href="#{uid}" transform="translate({dx:.1f},{dy:.1f})" filter="url(#cs_rest)" opacity="{1 - lift:.3f}"/>'
    if lift > 0.001:
        o += f'<use href="#{uid}" transform="translate({dx:.1f},{dy:.1f})" filter="url(#cs_lift)" opacity="{lift:.3f}"/>'
    return o + f'<use href="#{uid}"/>'


def lay(t, t0, d=0.8):
    """0 -> 1 as a clipping is laid down: eased, no bounce (paper does not bounce)"""
    return ease_out(clamp((t - t0) / d), 3) if t >= t0 else 0.0


def sheet_def(S, uid, w, h, seed, extra=''):
    """a paper sheet (the series' paper texture) as a <g id=uid> in defs, top-left at 0,0"""
    tex = S.img(paper_texture(os.path.join(BUILD, f'qc_paper_{int(w)}x{int(h)}_{seed}.png'), int(w), int(h), seed=seed))
    S.defs.append(f'<g id="{uid}"><image href="{tex}" width="{w}" height="{h}"/>{extra}</g>')


# ================================================================ type
def wrap(words, size, family, width):
    """greedy wrap, then narrow the measure while the line count holds (no lone word on the last line)"""
    sp = tw(' ', size, family)

    def go(wd):
        lines, cur, cw = [], [], 0.0
        for i, w in enumerate(words):
            ww = tw(w, size, family)
            if cur and cw + sp + ww > wd:
                lines.append(cur); cur, cw = [], 0.0
            cur.append((i, w, ww)); cw += (sp if len(cur) > 1 else 0) + ww
        lines.append(cur)
        return lines
    lines = go(width)
    n0, wd = len(lines), width
    while wd > 200:
        trial = go(wd - 10)
        if len(trial) > n0:
            break
        lines, wd = trial, wd - 10
    return lines, sp


def place_lines(lines, sp, size, lh, x0=0.0, y0=0.0):
    """[(i, word, x, baseline y, width)] from wrapped lines"""
    pos = []
    for li, line in enumerate(lines):
        x = x0
        for i, w, ww in line:
            pos.append((i, w, x, y0 + li * lh, ww))
            x += ww + sp
    return sorted(pos)


def tag_lines(s, size, width):
    """mono caps wrapped to width, then balanced (no lone date on the last line); a '|' in s sets the breaks by hand"""
    if '|' in s:
        return s.split('|')

    def go(wd):
        lines, cur = [], ''
        for w in s.split():
            if cur and tw(cur + ' ' + w, size, 'Plex', 0.5) > wd:
                lines.append(cur); cur = w
            else:
                cur = (cur + ' ' + w).strip()
        return lines + [cur]
    lines = go(width)
    wd = width
    while len(lines) > 1 and wd > 120:
        trial = go(wd - 10)
        if len(trial) > len(lines):
            break
        lines, wd = trial, wd - 10
    return lines


def _norm(w):
    return _vk._norm(w)


def find_unders(words, phrases):
    out = []
    for ph in phrases:
        uw = [_norm(x) for x in ph.split()]
        for k in range(len(words) - len(uw) + 1):
            if [_norm(w) for w in words[k:k + len(uw)]] == uw:
                out.append((k, k + len(uw) - 1))
                break
        else:
            raise KeyError(f'underline {ph!r} not in quote')
    return out


def underlines(t, unders, pos, wt, we, size, color, scale_w=1.0):
    """teal strokes drawn while the words are spoken (one per line they cross)"""
    o = ''
    for k0, k1 in unders:
        if t < wt[k0]:
            continue
        p = ease_io(clamp((t - wt[k0]) / max(0.35, we[k1] - wt[k0])))
        segs = {}
        for (i, w, x, y, ww) in pos:
            if k0 <= i <= k1:
                s0, s1 = segs.get(y, (x, x + ww))
                segs[y] = (min(s0, x), max(s1, x + ww))
        total = sum(s1 - s0 for s0, s1 in segs.values())
        done = p * total
        for y, (s0, s1) in sorted(segs.items()):
            L = min(s1 - s0, done)
            done -= L
            if L > 1:
                uy = y + size * 0.2
                o += (f'<path d="M{s0:.1f},{uy:.1f} Q{(s0 + s1) / 2:.1f},{uy + size * 0.09:.1f} {s1:.1f},{uy - size * 0.03:.1f}" fill="none" '
                      f'stroke="{color}" stroke-width="{max(6, size * 0.085) * scale_w:.1f}" stroke-linecap="round" stroke-dasharray="{L:.1f} 4000"/>')
    return o


def word_times(Wd, words, skip=4, after=None):
    """the narrator's start/end for each quote word. The quote's words are matched in order; up to `skip` narrated words
    may sit between two of them (an interjection like 'he wrote'). `after` (s, card time): match only narration that
    starts after it (a second part that opens with the same words as the first, 'We are ...')"""
    toks = [_norm(x['w']) for x in Wd.w]
    head = [_norm(x) for x in words[:3]]
    t_min = Wd.t0 - 0.05 if after is None else Wd.t0 + after
    i0 = next((i for i in range(len(toks) - len(head) + 1)
               if Wd.w[i]['s'] >= t_min and toks[i:i + len(head)] == head), None)
    if i0 is None:
        raise KeyError(' '.join(words[:3]))
    idx, i = [], i0
    for w in words:
        for j in range(i, min(len(toks), i + skip + 1)):
            if toks[j] == _norm(w):
                idx.append(j); i = j + 1
                break
        else:
            raise ValueError(f'quote word {w!r} not found in the narration near {Wd.w[i]["w"]!r}')
    return [Wd.w[j]['s'] - Wd.t0 for j in idx], [Wd.w[j]['e'] - Wd.t0 for j in idx]


def fit_name(name, maxw, size=NAME_PX, floor=34):
    return max(floor, min(size, size * maxw / strip_w(name, size)))


def label_block(c, quiet, x, y, tq, Wd, maxw):
    """the name strip and the source line under it (screen space, x = left edge)"""
    o = ''
    tn = Wd.at(c['name_at'])
    if tq >= tn:
        o += strip(x, y, c['name'], fit_name(c['name'], maxw), (tq - tn) / 0.27, rot=-2, fill=pal(c)['strip'], safe=False)
    if c.get('source'):
        ts = Wd.at(c['source_at'])
        if tq >= ts:
            op = ease_out(clamp((tq - ts) / 0.4))
            for k, ln in enumerate(tag_lines(c['source'], SRC_PX, maxw)):
                o += T(x + 4, y + 58 + k * SRC_PX * 1.3 + 8 * (1 - op), ln, SRC_PX, 'Plex', pal(c)['tag'], ls=0.5, op=op)
    return o


def note_svg(c, t, tq, Wd, x, y, width_chars=34):
    """the teal handwritten note (a gloss, 'probably never said'), written as it is said"""
    n = c.get('note')
    if not n:
        return ''
    t0, t1 = note_times(n, Wd)
    if t < t0:
        return ''
    parts, cur = [], ''
    for w in n['text'].split():
        if cur and len(cur) + 1 + len(w) > width_chars:
            parts.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    parts.append(cur)
    done = (tq - t0) / max(0.4, t1 - t0) * sum(len(s) for s in parts)
    o = ''
    for li, s in enumerate(parts):
        pp = clamp(done / len(s))
        done -= len(s)
        if pp > 0:
            o += note(x, y + li * 62, s, 36, pal(c)['note'], prog=pp)
    return o


def note_times(n, Wd):
    """(start, end) of a note's writing: as a phrase is said (at/to), or, for a gloss that is not spoken, starting
    `delay` s after the phrase `after` ends and taking `dur` s"""
    if n.get('after'):
        t0 = Wd.end(n['after']) + n.get('delay', 0.3)
        return t0, t0 + n.get('dur', 1.6)
    return Wd.at(n['at']), Wd.end(n['to'])


def finish_frame(c, t, dur, o):
    z = 1 + PUSH * clamp(t / dur)
    o = f'<g transform="translate(960,540) scale({z:.4f}) translate(-960,-540)">{o}</g>'
    op = ease_out(clamp((t - 0.4) / 0.5))
    o += T(SAFE_X0 + 16, 1012, c['credit'], CREDIT_PX, 'Plex', pal(c)['credit'], ls=0.5, op=op)
    return {'h': {'ov': o}}


def word_in(t, t0, quiet, slow=False):
    """0 -> 1 as a word arrives (eased; quiet and slow cards arrive more gently)"""
    d = 0.7 if slow else 0.45 if quiet else 0.38
    return ease_out(clamp((t - t0 + 0.05) / d)) if t >= t0 - 0.05 else 0.0


# ================================================================ the card
def build(key_):
    c = CARDS[key_]
    quiet = c.get('quiet', False)
    W0 = Words2(c['stem'])
    a = W0.at(c['start']) - c.get('lead', LEAD)
    if c.get('slot_end'):
        slot_end = W0.at(c['slot_end']) - 0.06
    else:
        slot_end = json.load(open(os.path.join(EP2, 'public', 'audio', c['stem'] + '.words.json'), encoding='utf-8'))['duration']
    Wd = Words2(c['stem'], t0=a)
    if c.get('parts'):
        parts = c['parts']
    elif c.get('quote'):
        parts = [dict(text=c['quote'], underline=c.get('underline', []))]
    else:
        parts = []
    after = None
    for p in parts:
        p['words'] = p['text'].split()
        p['wt'], p['we'] = word_times(Wd, p['words'], after=after)
        after = p['we'][-1]
        p['unders'] = find_unders(p['words'], p.get('underline', []))
    c['_parts'] = parts

    # reading-time ledger: the card ends when the last text has had its time (and never before the slot ends)
    read_from = c.get('read_from', READ_FROM)
    R = Reads('qc_' + key_)
    ends = [slot_end - a]
    R.add(c['name'], Wd.at(c['name_at']) + 0.3)
    if c.get('source'):
        R.add(c['source'].replace('|', ' '), Wd.at(c['source_at']) + 0.4)
    R.add(c['credit'], 0.4)
    for p in parts:
        t_full = p['wt'][0] if read_from == 'first_word' else p['we'][-1] + 0.1
        R.add(p['text'], t_full, key=True)
        ends.append(p['we'][-1] + MIN_AFTER)
        ends.append(p['we'][-1] + c.get('hold', 0.0))
    if c.get('doc'):
        c['_doc_t'] = Wd.at(c['doc']['at']) + 0.5           # the excerpt is set on the sheet once it has landed
        R.add(c['doc']['text'], c['_doc_t'] + 0.8, key=True)
        R.add(c['doc']['foot'], c['_doc_t'] + 1.0)
        for _, spoken in c.get('marks', []):
            ends.append(Wd.end(spoken) + MIN_AFTER)
    if c.get('cover'):
        for s in c['cover'].values():
            R.add(s, 1.0)
    if c.get('note'):
        n0, n1 = note_times(c['note'], Wd)
        # a written-on gloss is read as it writes (same rule as the quotes), but stays MIN_AFTER past its last stroke
        R.add(c['note']['text'], n0 if read_from == 'first_word' else n1 + 0.2)
        ends.append(n1 + MIN_AFTER)
    ends.append(max(it[1] + read_time(it[0], 4.0 if it[3] else 2.5) for it in R.items) + 0.15)
    dur = round(max(ends), 2)

    S = stage2('qc_' + key_, dur, grain=0.3)
    if c.get('bg'):                      # a flat field of colour with a soft darker edge, instead of the desk (Ep 1)
        S.world.clear()
        hi, lo = BGS[c['bg']]
        S.defs.append(f'<radialGradient id="cbg" cx="50%" cy="45%" r="75%"><stop offset="0" stop-color="{hi}"/>'
                      f'<stop offset="0.75" stop-color="{hi}"/><stop offset="1" stop-color="{lo}"/></radialGradient>')
        S.world.append('<rect width="1920" height="1080" fill="url(#cbg)"/>')
    S.defs.append(SHADOW_DEFS)
    CW = CH = 0
    if c.get('cut'):
        png, CW, CH = cutout(key_, c['cut'])
        S.defs.append(f'<g id="cut"><image href="{S.img(png)}" width="{CW:.1f}" height="{CH:.1f}"/></g>')
    S.over.append('<g id="ov"></g>')
    fn = dict(desk=build_desk, letter=build_letter, broadside=build_broadside, songsheet=build_songsheet)[c.get('layout', 'desk')]
    frame = fn(c, quiet, Wd, parts, CW, CH, dur, S)
    return S, frame, c, a, slot_end - a, R, dur


def cut_motion(c, t, t_in, X, Y, CW, CH):
    """transform + lift for the clipping resting with its centre at X, Y"""
    u = lay(t, t_in, 0.85)
    rot0 = c['cut'].get('rot', -2)
    drift = 0.25 * math.sin(t * 0.55) * clamp((t - t_in - 0.85) / 1.5)          # paper breathing on the hold
    if c['cut'].get('enter') == 'slide':
        dx, dy, sc, rot = -720 * (1 - u), 30 * (1 - u), 1.0 + 0.04 * (1 - u), rot0 - 7 * (1 - u)
    else:                                       # drop: from above the lens onto the desk
        dx, dy, sc, rot = 30 * (1 - u), -90 * (1 - u), 1.0 + 0.16 * (1 - u), rot0 - 6 * (1 - u)
    lift = 1 - ease_io(clamp((t - t_in) / 0.85))
    op = clamp((t - t_in) / 0.18) if c['cut'].get('enter') != 'slide' else 1.0
    return (f'translate({X + dx:.1f},{Y + dy:.1f}) rotate({rot + drift:.3f}) scale({sc:.4f}) translate({-CW / 2:.1f},{-CH / 2:.1f})', lift, op)


def build_desk(c, quiet, Wd, parts, CW, CH, dur, S):
    """Ep 1 grammar: the clipping lands at centre, the name and source land under it, the group glides left, the quote
    builds in big type beside it (quiet: bone type, teal marks, words rise gently)"""
    p = parts[0]
    words, wt, we = p['words'], p['wt'], p['we']
    slow = c.get('slow', False)
    has_note = bool(c.get('note'))
    for size in (120, 108, 96, 86, 76, 68, 60, 54, 48, 44, 40):
        if c.get('breaks'):                       # lines set by hand: words per line
            sp = tw(' ', size, 'Inter8')
            lines, k = [], 0
            for nw in c['breaks']:
                lines.append([(i, words[i], tw(words[i], size, 'Inter8')) for i in range(k, k + nw)])
                k += nw
            assert k == len(words), 'breaks must add up to the quote words'
            fits = max(sum(ww for _, _, ww in ln) + sp * (len(ln) - 1) for ln in lines) <= 860
        else:
            lines, sp = wrap(words, size, 'Inter8', 860)
            fits = True
        if fits and len(lines) * size * 1.2 <= (560 if has_note else 680) and len(lines) <= 7:
            break
    lh = size * 1.2
    qw = max(sum(ww for _, _, ww in ln) + sp * (len(ln) - 1) for ln in lines) + size * 0.62
    gap = max(140.0, strip_w(c['name'], fit_name(c['name'], max(CW + 100, 560))) - CW + 70)   # the quote clears the name strip
    block = CW + gap + qw
    PX = max(150.0, (1920 - block) / 2)
    QL = PX + CW + gap
    qh = len(lines) * lh + (110 if has_note else 0)
    top = 470 - qh / 2 + size * 0.8
    pos = place_lines(lines, sp, size, lh, QL, top)
    PY = max(110.0, 455 - (CH + 150) / 2)
    CX1, CY1 = PX + CW / 2, PY + CH / 2
    t_in = 0.0
    t_q = wt[0]
    t_slide = max(t_in + 1.1, t_q - 0.95)
    P = pal(c)
    mark, txt = P['mark'], P['txt']

    def frame(t):
        tq = step12(t)
        o = ''
        u = ease_io((t - t_slide) / 0.9)
        cx, cy = lerp(960, CX1, u), lerp(CY1 + 20, CY1, u)
        tf, lift, op = cut_motion(c, t, t_in, cx, cy, CW, CH)
        o += f'<g transform="{tf}" opacity="{op:.3f}">{clipping("cut", CW, CH, lift)}</g>'
        o += label_block(c, quiet, cx - CW / 2 + 4, cy + CH / 2 + 92, tq, Wd, max(CW + 100, 560))
        tm = t_q - 0.35                                   # the opening mark settles in just before the first word
        if t >= tm:
            uu = ease_out(clamp((t - tm) / 0.45))
            o += (f'<g opacity="{clamp(uu * 2):.3f}" transform="translate({QL - 70},{top - size * 0.95 - 40 * (1 - uu):.1f}) rotate({-14 * (1 - uu):.2f})">'
                  f'<text x="-40" y="{size * 1.3:.0f}" font-family="\'Abril\'" font-size="{size * 2.3:.0f}" fill="{mark}">“</text></g>')
        for (i, w, x, y, ww) in pos:
            uu = word_in(t, wt[i], quiet, slow)
            if uu > 0:
                dx, dy = (0, 14 * (1 - uu)) if quiet else (34 * (1 - uu), 0)
                o += (f'<g opacity="{clamp(uu * 2.2):.3f}" transform="translate({x + dx:.1f},{y + dy:.1f}) scale({0.94 + 0.06 * uu if quiet else 0.9 + 0.1 * uu:.4f})">'
                      + T(0, 0, w, size, 'Inter8', txt) + '</g>')
        _, _, xl, yl, wl = pos[-1]
        if t >= we[-1] - 0.1:
            uu = ease_out(clamp((t - we[-1] + 0.1) / 0.4))
            o += (f'<g opacity="{clamp(uu * 2):.3f}" transform="translate({xl + wl + 8:.1f},{yl + 20 * (1 - uu):.1f})"><text x="0" y="{size * 0.1:.0f}" '
                  f'font-family="\'Abril\'" font-size="{size * 1.25:.0f}" fill="{mark}">”</text></g>')
        o += underlines(t, p['unders'], pos, wt, we, size, P['line'])
        o += note_svg(c, t, tq, Wd, QL, top + (len(lines) - 1) * lh + 120)
        return finish_frame(c, t, dur, o)
    return frame


def build_letter(c, quiet, Wd, parts, CW, CH, dur, S):
    """the clipping slides in on the left, a letter sheet slides in beside it; either the quote builds on the sheet in ink
    (parts) or a document excerpt is set on it with its spoken phrases marked as they are said (doc + marks)"""
    PX, PY = 140.0, 120.0
    CX, CY = PX + CW / 2, PY + CH / 2
    SX, SY, SW, SH = 790.0, 96.0, 1000.0, 860.0              # the sheet (inside the safe frame after the push)
    pad = 82
    colw = SW - 2 * pad
    sheet_def(S, 'sheet', SW, SH, 17,
              f'<rect x="0" y="{SH * 0.5:.0f}" width="{SW}" height="2" fill="#000" opacity="0.06"/>'
              f'<rect x="0" y="{SH * 0.5 + 2:.0f}" width="{SW}" height="3" fill="#fff" opacity="0.10"/>')
    t_sheet = 0.25
    if c.get('doc'):
        inner_fn = doc_on_sheet(c, Wd, colw, SH, pad)
    else:
        inner_fn = parts_on_sheet(c, parts, colw, SH, pad, quiet)

    def frame(t):
        tq = step12(t)
        o = ''
        tf, lift, op = cut_motion(c, t, 0.0, CX, CY, CW, CH)
        o += f'<g transform="{tf}">{clipping("cut", CW, CH, lift)}</g>'
        us = lay(t, t_sheet, 0.95)
        ls = 1 - ease_io(clamp((t - t_sheet) / 0.95))
        sdx = 1000 * (1 - us)
        srot = 1.1 + 5 * (1 - us) + 0.15 * math.sin(t * 0.45 + 1) * clamp((t - 2) / 2)
        o += (f'<g transform="translate({SX + SW / 2 + sdx:.1f},{SY + SH / 2:.1f}) rotate({srot:.3f}) translate({-SW / 2},{-SH / 2})">'
              f'{clipping("sheet", SW, SH, ls)}{inner_fn(t, tq)}</g>')
        o += label_block(c, quiet, PX + 4, PY + CH + 92, tq, Wd, CW + 40)
        if c.get('note', {}).get('left'):
            nsrc = len(tag_lines(c['source'], SRC_PX, CW + 40)) if c.get('source') else 0
            o += note_svg(c, t, tq, Wd, PX + 4, PY + CH + 92 + 58 + nsrc * SRC_PX * 1.3 + 34, width_chars=c['note'].get('chars', 26))
        else:
            o += note_svg(c, t, tq, Wd, SX + pad, SY + SH - 60)
        return finish_frame(c, t, dur, o)
    return frame


def parts_on_sheet(c, parts, colw, SH, pad, quiet):
    BIG, KEEP, LH = 60, 42, 1.32
    lay_ = []
    for k, p in enumerate(parts):
        size = BIG if k == 0 else 54
        while True:
            lines, sp = wrap(p['words'], size, 'Playfair7', colw)
            if len(lines) <= 6 or size <= 40:
                break
            size -= 2
        lay_.append((size, lines, sp))
    GAP = 50
    final = []                                     # (top baseline, scale) for each part once all parts are on
    y = 0.0
    for k, (size, lines, sp) in enumerate(lay_):
        sc = KEEP / size if k < len(parts) - 1 else 1.0
        final.append([y + size * sc * 0.9, sc])
        y += len(lines) * size * LH * sc + GAP
    y_kept = max(pad + 20, (SH - (y - GAP)) / 2 - 10)      # the finished page is centred on the sheet
    for f in final:
        f[0] += y_kept
    # the earlier text shrinks up as soon as it is finished (or just before the next part, if that comes first);
    # the next part's words wait until the shrink has cleared their lines, so nothing overlaps
    SHRINK = 0.55
    t_shrink = [min(parts[k + 1]['wt'][0] - 0.25, parts[k]['we'][-1] + 0.05) for k in range(len(parts) - 1)]
    show = [list(p['wt']) for p in parts]
    for k in range(1, len(parts)):
        show[k] = [max(x, t_shrink[k - 1] + SHRINK - 0.12) for x in show[k]]

    def part_state(k, t):
        size, lines, sp = lay_[k]
        h = len(lines) * size * LH
        if k > 0:
            return final[k][0], final[k][1], INK_P
        y_build = SH * 0.44 - h / 2 + size * 0.9
        if len(parts) == 1:
            return y_build, 1.0, INK_P
        u = ease_io((t - t_shrink[0]) / SHRINK)
        return lerp(y_build, final[0][0], u), lerp(1.0, final[0][1], u), mix(INK_P, '#5b4f3d', u)

    def inner(t, tq):
        o = ''
        for k, p in enumerate(parts):
            if t < show[k][0] - 0.1:
                continue
            size, lines, sp = lay_[k]
            yy, sc, ink = part_state(k, t)
            pos = place_lines(lines, sp, size, size * LH, 0, 0)
            body = ''
            for (i, w, x, y_, ww) in pos:
                uu = word_in(t, show[k][i], True, c.get('slow', False))
                if uu > 0:
                    wtxt = ('“' if (k == 0 and i == 0) else '') + w + ('”' if (k == len(parts) - 1 and i == len(pos) - 1) else '')
                    xo = -tw('“', size, 'Playfair7') if (k == 0 and i == 0) else 0
                    body += (f'<g opacity="{clamp(uu * 2):.3f}" transform="translate({x + xo:.1f},{y_ + 12 * (1 - uu):.1f})">'
                             + T(0, 0, wtxt, size, 'Playfair7', ink) + '</g>')
            body += underlines(t, p['unders'], pos, p['wt'], p['we'], size, TEAL_D)
            o += f'<g transform="translate({pad},{yy:.1f}) scale({sc:.4f})">{body}</g>'
        return o
    return inner


def doc_on_sheet(c, Wd, colw, SH, pad):
    """an excerpt set on the sheet (read, not spoken): it comes up line by line once the sheet has landed; each mark
    (excerpt phrase, narrated phrase) is inked dark and underlined while the narrator says it"""
    d = c['doc']
    words = d['text'].split()
    size = 54
    while True:
        lines, sp = wrap(words, size, 'Playfair7', colw)
        if len(lines) * size * 1.36 <= SH - 2 * pad - 90 or size <= 40:
            break
        size -= 2
    lh = size * 1.36
    top = (SH - 60 - len(lines) * lh) / 2 + size * 0.9
    pos = place_lines(lines, sp, size, lh, 0, top)
    marks = []                                     # (k0, k1, t_start, t_end)
    for doc_ph, spoken in c.get('marks', []):
        (k0, k1), = find_unders(words, [doc_ph])
        marks.append((k0, k1, Wd.at(spoken), Wd.end(spoken)))
    t0 = c['_doc_t']
    line_of = {}
    for li, ln in enumerate(lines):
        for i, _, _ in ln:
            line_of[i] = li
    wt = [0.0] * len(words)
    we = [0.0] * len(words)
    unders = []
    for k0, k1, s, e in marks:
        for i in range(k0, k1 + 1):
            wt[i] = s + (e - s) * (i - k0) / max(1, k1 - k0 + 1)
            we[i] = s + (e - s) * (i - k0 + 1) / max(1, k1 - k0 + 1)
        unders.append((k0, k1))

    def inner(t, tq):
        if t < t0:
            return ''
        o = ''
        for (i, w, x, y, ww) in pos:
            u = ease_out(clamp((t - t0 - 0.12 * line_of[i]) / 0.45))
            if u <= 0:
                continue
            col = INK_SOFT
            for k0, k1, s, e in marks:
                if k0 <= i <= k1:
                    col = mix(INK_SOFT, INK_P, clamp((t - wt[i] + 0.1) / 0.25))
            o += (f'<g opacity="{u:.3f}" transform="translate({pad + x:.1f},{y + 10 * (1 - u):.1f})">'
                  + T(0, 0, w, size, 'Playfair7', col) + '</g>')
        o += f'<g transform="translate({pad},0)">' + underlines(t, unders, pos, wt, we, size, TEAL_D) + '</g>'
        uf = ease_out(clamp((t - t0 - 0.6) / 0.4))
        if uf > 0:
            o += T(pad, SH - 70, d['foot'], CREDIT_PX, 'Plex', '#7a6c55', ls=0.5, op=uf)
        return o
    return inner


# ---------------------------------------------------------------- no portrait: printed pieces
def stamp(t, t0, d=0.22):
    """a printed thing pressed down: big and light -> slammed flat (ease-in), then still. Returns (scale, opacity, impact)"""
    if t < t0:
        return 0.0, 0.0, 0.0
    u = clamp((t - t0) / d)
    sc = 1.35 - 0.35 * u ** 2
    hit = clamp(1 - (t - t0 - d) / 0.25) if t >= t0 + d else 0.0
    return sc, clamp(u * 3), hit


def build_broadside(c, quiet, Wd, parts, CW, CH, dur, S):
    """a printed broadside slams down on the desk, then the slogan stamps on, word by word, on the voice (wood type)"""
    p = parts[0]
    words, wt, we = p['words'], p['wt'], p['we']
    BW, BH = 1160.0, 720.0
    BX, BY = 960 - BW / 2, 462 - BH / 2
    border = (f'<rect x="34" y="34" width="{BW - 68}" height="{BH - 68}" fill="none" stroke="{INK_P}" stroke-width="7"/>'
              f'<rect x="50" y="50" width="{BW - 100}" height="{BH - 100}" fill="none" stroke="{INK_P}" stroke-width="2"/>')

    # printed ornaments already on the sheet (so it is never a blank page): stars and rules at the head and foot
    def star(cx, cy, r):
        pts = ' '.join(f'{cx + (r if k % 2 == 0 else r * 0.42) * math.sin(k * math.pi / 5):.1f},'
                       f'{cy - (r if k % 2 == 0 else r * 0.42) * math.cos(k * math.pi / 5):.1f}' for k in range(10))
        return f'<polygon points="{pts}" fill="{INK_P}"/>'
    for yy_ in (88, BH - 88):
        border += ''.join(star(BW / 2 + dx, yy_, 13) for dx in (-60, 0, 60))
        border += (f'<rect x="{BW / 2 - 330}" y="{yy_ - 2}" width="230" height="4" fill="{INK_P}"/>'
                   f'<rect x="{BW / 2 + 100}" y="{yy_ - 2}" width="230" height="4" fill="{INK_P}"/>')
    sheet_def(S, 'bs', BW, BH, 23, border)
    rows = c['lines']
    italic = set(c.get('italic', []))
    # each row as large as fits the measure, Abril caps
    colw = BW - 200
    sizes, rowpos = [], []
    k = 0
    for row in rows:
        s = 230
        while tw(' '.join(row).upper(), s, 'Abril') > colw and s > 60:
            s -= 4
        sizes.append(min(s, 190))
    total = sum(s * 0.95 for s in sizes) + 40 * (len(rows) - 1)
    scale_all = min(1.0, (BH - 250) / total)
    sizes = [s * scale_all for s in sizes]
    y = (BH - (sum(s * 0.95 for s in sizes) + 40 * scale_all * (len(rows) - 1))) / 2
    for r, row in enumerate(rows):
        s = sizes[r]
        y += s * 0.86
        sp = tw(' ', s, 'Abril')
        wds = [tw(w.upper(), s, 'Abril') for w in row]
        x = (BW - (sum(wds) + sp * (len(row) - 1))) / 2
        for w, ww in zip(row, wds):
            rowpos.append((k, w, x, y, ww, s))
            x += ww + sp
            k += 1
        y += s * 0.09 + 40 * scale_all
        if r == 1:                                         # a printer's rule between the two halves
            rowpos.append((None, 'rule', BW * 0.3, y - 18 * scale_all, BW * 0.4, s))
    assert k == len(words), 'broadside rows must hold the quote words in order'
    T_BS = 0.15                                            # the sheet slams down

    def frame(t):
        tq = step12(t)
        sc, op, hit = stamp(t, T_BS, 0.3)
        shake = 3 * hit * math.sin(t * 90)
        settle = clamp((t - T_BS - 0.6) / 1.5)                     # the paper drifts a little on the hold
        drot = 0.22 * math.sin(t * 0.5) * settle
        ddx, ddy = 4 * math.sin(t * 0.37) * settle, 3 * math.sin(t * 0.29 + 1) * settle
        body = ''
        for item in rowpos:
            k_, w, x, y, ww, s = item
            if k_ is None:
                if t >= wt[2] + 0.2:
                    u = ease_out(clamp((t - wt[2] - 0.2) / 0.35))
                    body += f'<rect x="{x + ww * (1 - u) / 2:.1f}" y="{y:.1f}" width="{ww * u:.1f}" height="6" fill="{INK_P}"/>'
                continue
            ws, wo, whit = stamp(t, wt[k_] - 0.06, 0.16)
            if wo <= 0:
                continue
            cx = x + ww / 2
            skew = ' skewX(-12)' if w in italic else ''
            txt = T(-ww / 2, 0, w.upper(), s, 'Abril', INK_P)
            # pressed ink: a faint spread under the type as it hits
            body += (f'<g transform="translate({cx:.1f},{y:.1f}) scale({ws:.4f}){skew}" opacity="{wo:.3f}">'
                     + (f'<g opacity="{0.25 * whit:.3f}" transform="scale(1.03)">{txt}</g>' if whit > 0 else '') + txt + '</g>')
        o = (f'<g transform="translate({BX + BW / 2 + shake + ddx:.1f},{BY + BH / 2 + ddy:.1f}) rotate({-1.2 + drot:.3f}) scale({sc:.4f}) translate({-BW / 2},{-BH / 2})" opacity="{op:.3f}">'
             f'{clipping("bs", BW, BH, clamp((sc - 1) / 0.35))}{body}</g>')
        tn = Wd.at(c['name_at'])
        if tq >= tn:
            o += strip(BX + 30, BY + BH + 84, c['name'], 44, (tq - tn) / 0.27, rot=-2, fill=pal(c)['strip'], safe=False)
        return finish_frame(c, t, dur, o)
    return frame


def build_songsheet(c, quiet, Wd, parts, CW, CH, dur, S):
    """a flat music-hall song-sheet cover drops onto the desk; the lyric builds on it on the voice; a note can write on"""
    p = parts[0]
    words, wt, we = p['words'], p['wt'], p['we']
    SW_, SH_ = 680.0, 860.0
    SX, SY = 330.0, 92.0
    cov = c['cover']
    deco = (f'<rect x="28" y="28" width="{SW_ - 56}" height="{SH_ - 56}" fill="none" stroke="{INK_P}" stroke-width="6"/>'
            f'<rect x="42" y="42" width="{SW_ - 84}" height="{SH_ - 84}" fill="none" stroke="{INK_P}" stroke-width="2"/>')
    for (x, y) in ((28, 28), (SW_ - 28, 28), (28, SH_ - 28), (SW_ - 28, SH_ - 28)):
        deco += f'<rect x="{x - 14}" y="{y - 14}" width="28" height="28" fill="{INK_P}"/><rect x="{x - 7}" y="{y - 7}" width="14" height="14" fill="#efe5cf"/>'
    deco += T(SW_ / 2, 118, cov['top'], 30, 'Plex', INK_P, 'middle', ls=4)
    deco += f'<rect x="{SW_ * 0.2}" y="140" width="{SW_ * 0.6}" height="3" fill="{INK_P}"/>'
    # a staff with a few notes, near the foot: the sheet-music cue
    st_y = SH_ - 250
    for i in range(5):
        deco += f'<rect x="90" y="{st_y + i * 16}" width="{SW_ - 180}" height="2" fill="{INK_P}" opacity="0.8"/>'
    for i, (nx, ny) in enumerate(((150, 3), (215, 2), (280, 4), (345, 1.5), (410, 3), (475, 2.5), (540, 0.5))):
        cy_ = st_y + ny * 16
        deco += (f'<ellipse cx="{nx}" cy="{cy_:.0f}" rx="11" ry="8" transform="rotate(-20 {nx} {cy_:.0f})" fill="{INK_P}"/>'
                 f'<rect x="{nx + 8}" y="{cy_ - 56:.0f}" width="3" height="56" fill="{INK_P}"/>')
    deco += f'<rect x="90" y="{st_y}" width="3" height="66" fill="{INK_P}"/><rect x="{SW_ - 93}" y="{st_y}" width="3" height="66" fill="{INK_P}"/>'
    deco += T(SW_ / 2, SH_ - 96, cov['bottom'], 34, 'Plex', INK_P, 'middle', ls=4)
    sheet_def(S, 'ss', SW_, SH_, 31, deco)
    rows = c['lines']
    pos = []
    k = 0
    size = 84
    while max(tw(' '.join(r), size, 'Abril') for r in rows) > SW_ - 150:
        size -= 2
    lh = size * 1.12
    y = 190 + size * 0.9
    for row in rows:
        sp = tw(' ', size, 'Abril')
        wds = [tw(w, size, 'Abril') for w in row]
        x = (SW_ - (sum(wds) + sp * (len(row) - 1))) / 2
        for w, ww in zip(row, wds):
            pos.append((k, w, x, y, ww))
            x += ww + sp
            k += 1
        y += lh
    assert k == len(words), 'songsheet rows must hold the quote words in order'

    def frame(t):
        tq = step12(t)
        u = lay(t, 0.0, 0.85)
        lift = 1 - ease_io(clamp(t / 0.85))
        rot = -1.5 - 6 * (1 - u) + 0.15 * math.sin(t * 0.5) * clamp((t - 1.5) / 1.5)
        body = ''
        for (i, w, x, y_, ww) in pos:
            uu = word_in(t, wt[i], False)
            if uu > 0:
                body += (f'<g opacity="{clamp(uu * 2.2):.3f}" transform="translate({x + ww / 2:.1f},{y_ + 10 * (1 - uu):.1f}) scale({0.9 + 0.1 * uu:.4f})">'
                         + T(-ww / 2, 0, w, size, 'Abril', INK_P) + '</g>')
        body += underlines(t, p['unders'], pos, wt, we, size, TEAL_D)
        o = (f'<g transform="translate({SX + SW_ / 2 + 20 * (1 - u):.1f},{SY + SH_ / 2 - 90 * (1 - u):.1f}) rotate({rot:.3f}) scale({1 + 0.14 * (1 - u):.4f}) translate({-SW_ / 2},{-SH_ / 2})" opacity="{clamp(t / 0.18):.3f}">'
             f'{clipping("ss", SW_, SH_, lift)}{body}</g>')
        lx = SX + SW_ + 110
        tn = Wd.at(c['name_at'])
        if tq >= tn:
            o += strip(lx, 340, c['name'], fit_name(c['name'], 1780 - lx), (tq - tn) / 0.27, rot=-2, fill=pal(c)['strip'], safe=False)
        if c.get('source'):
            ts = Wd.at(c['source_at'])
            if tq >= ts:
                op = ease_out(clamp((tq - ts) / 0.4))
                for kk, ln in enumerate(tag_lines(c['source'], SRC_PX, 640)):
                    o += T(lx + 4, 398 + kk * SRC_PX * 1.3 + 8 * (1 - op), ln, SRC_PX, 'Plex', pal(c)['tag'], ls=0.5, op=op)
        o += note_svg(c, t, tq, Wd, lx, 600, width_chars=22)
        return finish_frame(c, t, dur, o)
    return frame


# ================================================================ render
def render(key_, stills=None):
    S, frame, c, a, slot, R, dur = build(key_)
    R.check(dur)
    S.write(frame)
    d = S.dir
    shutil.rmtree(os.path.join(d, 'f'), ignore_errors=True)
    r = subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), d], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit('render failed')
    r = subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), d, os.path.join(d, 'silent.mp4')], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-3000:], r.stderr[-3000:])
        raise SystemExit('encode failed')
    stem = c['stem']
    wav = os.path.join(EP2, 'public', 'audio', stem + '.wav')
    b = a + min(dur, slot)                 # the narration stops at the slot's end: the next line is not under the hold
    os.makedirs(OUT_Q, exist_ok=True)
    out = os.path.join(OUT_Q, f'qc_{key_}.mp4')
    fo = 0.2
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, 'silent.mp4'), '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', wav,
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', f'afade=t=out:st={max(0, b - a - fo):.3f}:d={fo},apad',
                    '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    for f in os.listdir(OUT_Q):                            # replace this card's old stills
        if f.startswith(f'qc_{key_}_') and f.endswith('.png'):
            os.remove(os.path.join(OUT_Q, f))
    paths = []
    for ts in (stills or []):
        p = os.path.join(OUT_Q, f'qc_{key_}_{ts:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1', p], check=True)
        paths.append(p)
    msg = f'{key_}: {dur:.2f} s vs slot {slot:.2f} s (overrun {dur - slot:+.2f} s); narration {a:.2f}-{b:.2f} s of {stem}'
    print(f'clip {out}\n{msg}', flush=True)
    return out, paths, msg


def default_stills(key_):
    """mid-build, just after the last word, and the end of the hold"""
    S, frame, c, a, slot, R, dur = build(key_)
    Wd = Words2(c['stem'], t0=a)
    if c.get('doc'):
        sp = [Wd.end(s) for _, s in c['marks']]
        return (round(c['_doc_t'] + 1.6, 2), round(sp[-1] + 0.3, 2), round(dur - 0.4, 2))
    ps = c['_parts']
    first = (ps[0]['wt'], ps[0]['we'])
    last = (ps[-1]['wt'], ps[-1]['we'])
    if len(ps) > 1:
        return (round(first[1][-1] + 0.3, 2), round((last[0][0] + last[1][-1]) / 2 + 0.6, 2), round(dur - 0.4, 2))
    return (round((first[0][0] + first[1][-1]) / 2, 2), round(last[1][-1] + 0.3, 2), round(dur - 0.4, 2))


if __name__ == '__main__':
    args = sys.argv[1:]
    if args[:1] == ['--test']:
        k = args[1]
        S, frame, c, a, slot, R, dur = build(k)
        R.check(dur)
        print(f'{k}: {dur:.2f} s vs slot {slot:.2f} s (overrun {dur - slot:+.2f} s)')
        print('\n'.join(test_frames(S, frame, [float(x) for x in args[2:]])))
    else:
        msgs = []
        for k in args or list(CARDS):
            msgs.append(render(k, default_stills(k))[2])
        print('\n'.join(msgs))
