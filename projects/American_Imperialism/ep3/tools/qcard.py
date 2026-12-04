"""The Ep 3 quote and testimony card (port of ep2/tools/qcard.py, Dec 2, 2026; Ep 2's file is untouched): Ep 3
narration (Words3), ep3/build, renders on C: (renders/2d/quote/), and two new things:
  * layout='hearing': a two-speaker testimony card. A hearing page (typeset from the printed record when no scan is in
    hand) lies on the dark desk; the exchange builds on it turn by turn, each turn led by the speaker's name as the
    record prints it ("Senator RAWLINS."), while the speakers' strips at the left light in turn. Caption "· read aloud".
  * testimony timing: a part with voice=... takes its word times from Ellis's testimony recording
    (ep3/public/audio/<voice>.words.json) once it exists; until then from an estimate (150 wpm, commas held), so the
    card can be built and judged now and re-timed by re-running when the voice lands.
  (still to add for Ep 3: the halftone cutout made in code from a REAL photograph; no Flow-drawn portraits)

The Ep 2 notes follow. One spec per card in CARDS below.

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
import ex_style3 as X3                       # first: puts ep3/tools ahead of ep2/tools on sys.path
from ex_maps import *                         # noqa: F401,F403  palette, tw, T, strip, Reads, g, lerp, mix, ... (Ep 2's)
import ex_maps as _XM
from ex_maps import KIT, read_time
from ex_two_cards import paper_texture
from kit import note, FPS
import vkit as _vk

FLOW = os.path.join(X3.EP2, 'flow', 'in')     # the series' Flow textures stay in Ep 2
X3.retarget(_XM, 'quote')                     # Ep 2's map module: Ep 3 narration, ep3/build, C: only
Words2 = X3.Words3                            # Ep 3 narration under every name the Ep 2 code uses
stage2 = X3.stage3
EP2 = X3.EP3                                  # (only used here for public/audio)
BUILD = X3.BUILD
PARTS = os.path.join(BUILD, 'qcard_parts')
OUT_Q = X3.out_dir('quote')                   # C:/15minhistory_renders/ep3/renders/2d/quote (never D:)
os.makedirs(PARTS, exist_ok=True)
READ_FROM = 'first_word'      # 'first_word' (read along with the voice) or 'shown' (from the last word): one switch
MIN_AFTER = 1.5               # a quote always stays at least this long after its last word


def HT(name):
    return os.path.join(FLOW, f'qc_{name}_halftone.jpg')


CARDS = {
    # #44 q_hearing (ch 8, V2-V5): the Rawlins / Hughes exchange, Senate Committee on the Philippines, March 3, 1902,
    # Affairs in the Philippine Islands (S. Doc. 331, 57th Cong., 1st sess.), part 1, p. 559 (FACTS_testimony T3; the
    # hearing reads "Those people", not "These"). The narration sets it up ("A senator asked him about the women and
    # children."); the voices are Ellis's (VOICE_SLOTS 2-5), laid in the 0.6 s gap after "children".
    'hearing': dict(stem='ch08_the_war_nobody_named', start='A senator asked him', lead=0.6, voice_after='women and children',
                    layout='hearing', quiet=True,
                    speakers={'R': ('SEN. JOSEPH RAWLINS', 'UTAH · ASKING', 'Senator RAWLINS.'),
                              'H': ('GEN. ROBERT HUGHES', 'TESTIFYING', 'General HUGHES.')},
                    context=[('R', 'The punishment in that case would fall, not upon the men, who could go elsewhere, but '
                                   'mainly upon the women and little children.')],
                    parts=[dict(who='R', voice='v02_rawlins', text='But is that within the ordinary rules of civilized warfare?'),
                           dict(who='H', voice='v03_hughes', text='Those people are not civilized.', underline=['not civilized']),
                           dict(who='R', voice='v04_rawlins', text='Then I understand you to say it is not civilized warfare?'),
                           dict(who='H', voice='v05_hughes', text='No; I think it is not.')],
                    page_head='AFFAIRS IN THE PHILIPPINE ISLANDS.', page_no='559',
                    name='SENATE HEARING', name_at='A senator asked', source='AFFAIRS IN THE|PHILIPPINE ISLANDS,|MARCH 3, 1902',
                    source_at='asked him',
                    credit='U.S. SENATE HEARING, MARCH 3, 1902 · READ ALOUD · PAGE SET FROM S. DOC. 331, P. 559'),
}

# ---------------------------------------------------------------- owner C, Dec 2 (added; the hearing spec above is unchanged)
# Narrator quote cards (#27-#33) build on the narrator's words; testimony cards (#41, #45, #47, #59, #64, #78) build on
# Ellis's takes (voice='vNN_name' -> public/audio/vNN_name.words.json/.wav), estimated at VOICE_WPM until they exist.
# Portraits are REAL photographs screened in code (cut=dict(photo=..., crop=...): halftone_cut), never Flow drawings.
# Backgrounds vary per card (teal / dark / coral / quiet). tab= is the League's index tab (#26) in the corner.
_P = X3.ARC3
CARDS.update({
    # #27 the League's principle: broadside (an organization, no portrait), teal field, the parchment's teal underline
    'principle': dict(stem='ch06_the_anti_imperialists', start="The League's statement", slot_end='Andrew Carnegie, the steel',
                      layout='broadside_u', bg='teal', tab='PRINCIPLE',
                      quote='governments derive their just powers from the consent of the governed.',
                      underline=['consent of the governed.'],
                      lines=[['governments'], ['derive', 'their', 'just', 'powers'], ['from', 'the', 'consent'],
                             ['of', 'the', 'governed.']],
                      name='ANTI-IMPERIALIST LEAGUE', name_at="League's statement", source=None,
                      credit='BROADSIDE TYPESET FOR THIS VIDEO · THE LEAGUE QUOTED THE DECLARATION OF INDEPENDENCE'),
    # #28 Carnegie: desk layout, dark desk, halftone from the real 1905 photograph (the only free one; credit says so)
    'carnegie': dict(stem='ch06_the_anti_imperialists', start='Andrew Carnegie, the steel', slot_end='Mark Twain proposed',
                     layout='desk', tab='MONEY',
                     quote='Trade does not follow the flag.', underline=['not follow the flag.'],
                     cut=dict(photo=_P('ch06_andrew_carnegie_1905.jpg'), crop=(170, 40, 720, 730), rot=-2.0, enter='drop', w=500),
                     name='ANDREW CARNEGIE', name_at='Andrew Carnegie', source='STEEL MILLIONAIRE ·|NORTH AMERICAN REVIEW, AUG. 1898',
                     source_at='steel millionaire',
                     credit='PORTRAIT: HALFTONE FROM A PHOTOGRAPH BY F. B. JOHNSTON, 1905 · LIBRARY OF CONGRESS'),
    # #29 Twain: letter layout, quiet; his own sentence set on the sheet, the spoken part marked as it is said
    'twain': dict(stem='ch06_the_anti_imperialists', start='Mark Twain proposed', slot_end='The labor leader', layout='letter',
                  quiet=True, tab='CONSCIENCE',
                  doc=dict(text=('We can have just our usual flag, with the white stripes painted black and the stars replaced '
                                 'by the skull and cross-bones.'),
                           at='proposed a new flag', foot='“TO THE PERSON SITTING IN DARKNESS,” FEB. 1901'),
                  marks=[('with the white stripes painted black and the stars replaced by the skull and cross-bones.',
                          'with the white stripes painted black and the stars replaced by the skull and cross-bones')],
                  cut=dict(photo=_P('ch05_mark_twain_1902.jpg'), crop=(950, 380, 2250, 2000), rot=-1.8, enter='slide', w=520),
                  name='MARK TWAIN', name_at='Mark Twain', source='NORTH AMERICAN REVIEW,|FEBRUARY 1901', source_at='new flag',
                  credit='PORTRAIT: HALFTONE FROM A PHOTOGRAPH OF MARK TWAIN, 1902 · LIBRARY OF CONGRESS'),
    # #31 Gompers: desk layout, coral field; his words in ink (not the show's voice: no teal underline)
    'gompers': dict(stem='ch06_the_anti_imperialists', start='The labor leader', slot_end='Senator Ben Tillman', layout='desk',
                    bg='coral', tab='JOBS',
                    quote='swarm into the United States and engulf our people and our civilization.',
                    cut=dict(photo=_P('ch05_samuel_gompers_c1911.jpg'), crop=(150, 90, 1010, 1160), rot=-2.2, enter='drop', w=480),
                    name='SAMUEL GOMPERS', name_at='Samuel Gompers', source='LABOR LEADER, AFL ·|SPEECH, 1898',
                    source_at='less noble',
                    credit='PORTRAIT: HALFTONE FROM A PHOTOGRAPH OF SAMUEL GOMPERS, c. 1911 · LIBRARY OF CONGRESS'),
    # #32 Tillman: real c. 1905 photograph (LoC) screened small; his speech set as a page, the spoken words marked, then the teal translation
    'tillman': dict(stem='ch06_the_anti_imperialists', start='Senator Ben Tillman', slot_end='Black Americans saw', layout='record',
                    tab='RACE', page_head='SPEECH OF SENATOR TILLMAN, FEBRUARY 7, 1899.', page_no='',
                    doc=dict(text=('Why do we as a people want to incorporate into our citizenship ten millions more of '
                                   'different or of differing races, three or four of them?'),
                             at='Tillman asked why', foot='SENATE, THE DAY AFTER THE TREATY VOTE'),
                    marks=[('to incorporate into our citizenship ten millions more of different or of differing races,',
                            'to incorporate into our citizenship ten millions more of different or of differing races')],
                    note=dict(text='Translation: he didn’t want Filipinos to become Americans.', at='Translation',
                              to='become Americans', left=True, chars=24),
                    cut=dict(photo=_P('ch06_ben_tillman_c1905.jpg'), crop=(0, 300, 1500, 2175), rot=-1.8, enter='slide', w=360),
                    name='SEN. BEN TILLMAN', name_at='Ben Tillman', source='SOUTH CAROLINA ·|SENATE SPEECH, FEB. 7, 1899',
                    source_at='South Carolina',
                    credit='SEN. BEN TILLMAN · PORTRAIT: G. V. BUCK, c. 1905, LOC · PAGE SET FROM “REPUBLIC OR EMPIRE?” (1899)'),
    # #33 the Boston open letter: no portrait (an organization), quiet; the spoken phrase marked on the letter's sentence
    'open_letter': dict(stem='ch06_the_anti_imperialists', start='Black Americans saw', slot_end="The anti-imperialists' best",
                        layout='record', quiet=True, tab='HOME', page_head='OPEN LETTER TO PRESIDENT McKINLEY.', page_no='',
                        doc=dict(text=('…for the liberation of alien islanders and the subjugation of others, is powerless '
                                       'to guarantee to certain of its citizens at home their inalienable right to life…'),
                                 at='Black citizens in Boston', foot='COLORED NATIONAL LEAGUE, BOSTON, OCT. 3, 1899'),
                        marks=[('for the liberation of alien islanders', 'for the liberation of alien islanders')],
                        name='BLACK CITIZENS OF BOSTON', name_at='Black citizens', source='OPEN LETTER TO McKINLEY,|OCTOBER 3, 1899',
                        source_at='asked President',
                        credit='COLORED NATIONAL LEAGUE OF BOSTON, OPEN LETTER, 1899 · PAGE SET FROM THE PAMPHLET'),
    # ---------------- testimony (Ellis's voices; room tone only, no music; quiet palette)
    # #41 Conley (V1, ch 8 28.70)
    'conley': dict(stem='ch08_the_war_nobody_named', start='about the trenches', lead=0.6, voice_after='about the trenches',
                   layout='record', quiet=True, page_head='SOLDIERS’ LETTERS.', page_no='',
                   parts=[dict(voice='v01_conley', text='They are lying everywhere. The trenches are full of them.')],
                   name='THEODORE CONLEY', name_at='about the trenches', source='KANSAS VOLUNTEER,|LETTER HOME, 1899',
                   source_at='about the trenches',
                   credit='THEODORE CONLEY, KANSAS VOLUNTEER, LETTER, 1899 · READ ALOUD · PAGE SET FROM “SOLDIERS’ LETTERS” (1899)'),
    # #45 Riley (V6, ch 8 70.18): the letter as the 1902 pamphlet prints it
    'riley': dict(stem='ch08_the_war_nobody_named', start='on the island of Panay', lead=0.6, voice_after='island of Panay',
                  layout='record', quiet=True, page_head='MARKED SEVERITIES IN PHILIPPINE WARFARE.', page_no='48',
                  context=[(None, 'The presidente evaded some questions, and was soon bound and given the ‘water cure.’')],
                  parts=[dict(voice='v06_riley', text=('This was done by throwing him on his back beneath a tank of water '
                                                       'and running a stream into his mouth.'))],
                  name='SGT. CHARLES RILEY', name_at='island of Panay', source='26TH U.S. VOLUNTEERS,|LETTER, NOV. 25, 1900',
                  source_at='island of Panay',
                  credit='SGT. CHARLES RILEY, LETTER, 1900 · READ ALOUD · PAGE SET FROM “MARKED SEVERITIES” (1902), P. 48'),
    # #47 McDonald (V7, after ch 8's last word): the question as printed, then his answer; a held beat of silence
    'mcdonald': dict(stem='ch08_the_war_nobody_named', start='In 1902, under oath', voice_after='whether he’d seen it',
                     layout='record', quiet=True, hold=1.5, page_head='AFFAIRS IN THE PHILIPPINE ISLANDS.', page_no='2753',
                     context=[('Q.', 'Did you see the administration of the water cure yourself?')],
                     parts=[dict(prefix='A.', voice='v07_mcdonald', text='I did; yes, sir.')],
                     name='CAPT. FRED McDONALD', name_at='own captain', source='26TH U.S. VOLUNTEERS,|UNDER OATH, 1902',
                     source_at='under oath',
                     credit='CAPT. FRED McDONALD, SWORN, 1902 · READ ALOUD · PAGE SET FROM S. DOC. 331, PART 3, P. 2753'),
    # #59 Waller (V8, ch 11 13.08): the court-martial record; his real (later) photograph screened small at the left
    'waller': dict(stem='ch11_the_howling_wilderness', start='to the answer', lead=0.6, voice_after='to the answer',
                   layout='record', quiet=True, page_head='TRIAL OF BRIG. GEN. JACOB H. SMITH.', page_no='',
                   parts=[dict(prefix='A.', voice='v08_waller',
                               text='He said all capable of bearing arms should be killed… and he gave the instruction of ten years.',
                               underline=['ten years.'])],
                   cut=dict(photo=_P('ch11_littleton_waller_portrait.jpg'), crop=(150, 250, 2550, 3250), rot=-1.6, enter='slide', w=360),
                   name='MAJ. LITTLETON WALLER', name_at='to the answer', source='U.S. MARINE CORPS,|TESTIFYING, 1902',
                   source_at='to the answer',
                   credit='MAJ. L. W. T. WALLER, TESTIFYING, 1902 · READ ALOUD · PAGE SET FROM S. DOC. 213 · LATER PHOTO'),
    # #64 Bell (V9, ch 11 37.01): his circular as printed
    'bell': dict(stem='ch11_the_howling_wilderness', start='in his orders', lead=0.6, voice_after='in his orders',
                 layout='record', quiet=True, page_head='TELEGRAPHIC CIRCULAR No. 3.', page_no='',
                 context=[(None, 'Batangas, December 9, 1901.')],
                 parts=[dict(voice='v09_bell', text=('Neutrality should not be tolerated. Every inhabitant of this brigade should '
                                                     'either be an active friend or be classed as an enemy.'),
                             underline=['an active friend or be classed as an enemy.'])],
                 cut=dict(photo=_P('ch11_gen_j_franklin_bell_c1900.jpg'), crop=(560, 450, 1860, 2050), rot=-1.8, enter='slide', w=360),
                 name='GEN. J. FRANKLIN BELL', name_at='in his orders', source='ORDERS, BATANGAS,|DECEMBER 1901',
                 source_at='in his orders',
                 credit='GEN. J. FRANKLIN BELL, ORDERS, DEC. 1901 · READ ALOUD · PAGE SET FROM “MARKED SEVERITIES” (1902)'),
    # #78 Wu (V10, ch 15 35.71): "door is wide open" in teal, "slammed in the face of her people" in porcelain blue
    'wu': dict(stem='ch15_back_to_the_question', start='had written about that door', lead=0.6, voice_after='about that door',
               layout='record', page_head='MUTUAL HELPFULNESS.', page_no='9',
               context=[(None, 'China does not ask for special favors. All she wants is enjoyment of the same privileges '
                               'accorded other nationalities.')],
               parts=[dict(voice='v10_wu', text=('Her door is wide open to the people of the United States, but their door is '
                                                 'slammed in the face of her people.'),
                           underline=['door is wide open', 'slammed in the face of her people.'], ucols=['#1fae98', X3.CHINA_D])],
               cut=dict(photo=_P('ch10_wu_tingfang_washington_1900.jpg'), crop=(1080, 0, 2080, 1250), rot=-1.8, enter='slide', w=360),
               name='WU TINGFANG', name_at='about that door', source='CHINA’S MINISTER|IN WASHINGTON, 1900',
               source_at='about that door',
               credit='WU TINGFANG, NORTH AMERICAN REVIEW, JULY 1900 · READ ALOUD · PAGE SET FROM THE ARTICLE'),
})
TESTIMONY = ['conley', 'hearing', 'riley', 'mcdonald', 'waller', 'bell', 'wu']   # re-run these once Ellis's takes exist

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
    if c.get('photo'):                                     # Ep 3 (owner C): a real photograph, screened in code
        return halftone_cut(key_, c, scale)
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
    if c.get('voice_after'):                 # testimony: the narration stops at the gap the voices go into
        slot_end = W0.end(c['voice_after']) + 0.25
    elif c.get('slot_end'):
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
    t_voice = slot_end - a + VOICE_PAD             # testimony: the first voice starts just after the narration stops
    for p in parts:
        p['words'] = p['text'].split()
        if p.get('voice'):
            p['wt'], p['we'], p['_vsrc'] = voice_times(p, t_voice)
            t_voice = p['we'][-1] + VOICE_GAP
        else:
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
    for i, (_, s_) in enumerate(c.get('context', [])):   # the record's own lines before the exchange (read, not voiced)
        R.add(s_, 1.0 + 0.3 * i)
    for k_, (nm_, sub_, _) in c.get('speakers', {}).items():
        first = min(p['wt'][0] for p in parts if p.get('who') == k_)
        R.add(nm_ + ' ' + sub_, first - 0.2)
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
    fn = dict(desk=build_desk, letter=build_letter, broadside=build_broadside, songsheet=build_songsheet,
              hearing=build_hearing, record=build_record, broadside_u=build_broadside_u)[c.get('layout', 'desk')]
    frame = with_tab(c, fn(c, quiet, Wd, parts, CW, CH, dur, S))      # owner C: record, broadside_u, tab (added)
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


# ================================================================ testimony: timing and the two-speaker hearing card
VOICE_PAD = 0.35              # the first testimony voice starts this long after the narration stops
VOICE_GAP = 0.7               # between two speakers' turns (estimate; the real takes set their own)
VOICE_WPM = 150               # estimate until Ellis's testimony takes exist


def voice_times(p, t0):
    """word start/end times (card time) of a testimony part that starts at t0: from its recording's words.json
    (ep3/public/audio/<voice>.words.json, Ellis's take) if it exists, else an estimate at VOICE_WPM with commas and
    semicolons held. Returns (wt, we, 'take' | 'estimate')."""
    wj = os.path.join(X3.AUDIO, p['voice'] + '.words.json')
    words = p['words']
    if os.path.exists(wj):
        ws = json.load(open(wj, encoding='utf-8'))['words']
        if len(ws) == len(words):
            s0 = ws[0]['s']
            return [t0 + w['s'] - s0 for w in ws], [t0 + w['e'] - s0 for w in ws], 'take'
        print(f"  {p['voice']}: take has {len(ws)} words, card has {len(words)}: estimating instead")
    per = 60.0 / VOICE_WPM
    wt, we, t = [], [], t0
    for w in words:
        d = per * (0.55 + 0.45 * min(2.0, len(w.strip('.,;?!')) / 4.5))
        wt.append(t)
        we.append(t + d * 0.9)
        t += d + (0.28 if w[-1] in ',;' else 0.0)
    return wt, we, 'estimate'


def build_hearing(c, quiet, Wd, parts, CW, CH, dur, S):
    """the printed hearing page on the dark desk; the record's lines before the exchange sit on it in soft ink; then each
    voiced turn builds in ink, led by the speaker's name as the record prints it, and stays (a transcript, nothing
    shrinks); the two speakers' strips at the left light while each one speaks"""
    SX, SY, SW, SH = 650.0, 70.0, 1150.0, 850.0
    pad = 78
    colw = SW - 2 * pad
    head = (T(pad, 70, c['page_head'], 26, 'Fell', INK_SOFT, ls=2) + T(SW - pad, 70, c['page_no'], 26, 'Fell', INK_SOFT, 'end')
            + f'<rect x="{pad}" y="86" width="{colw}" height="1.6" fill="{INK_SOFT}" opacity="0.6"/>')
    sheet_def(S, 'hsheet', SW, SH, 29, head)
    BODY, CTX = 46, 30
    lh, clh = BODY * 1.34, CTX * 1.4
    sp_name = {k: v[2] for k, v in c['speakers'].items()}
    # the context paragraph(s): soft ink, the speaker's name first, as printed
    y = 150.0
    ctx_svg = ''
    for who, txt in c.get('context', []):
        words = [sp_name[who]] + txt.split()
        lines, sp = wrap(words, CTX, 'Noto', colw)
        for (i, w, x, yy, ww) in place_lines(lines, sp, CTX, clh, pad, y):
            ctx_svg += T(x, yy, w, CTX, 'Fell' if i == 0 else 'Noto', INK_SOFT)
        y += len(lines) * clh + 22
    y += 14
    # the voiced turns: the name in Fell (soft), then the words in Playfair, building
    turns = []
    for p in parts:
        name = sp_name[p['who']]
        nw = tw(name, BODY * 0.78, 'Fell') + BODY * 0.45
        lines, sp = wrap([' ' * 0] + p['words'] if False else p['words'], BODY, 'Playfair7', colw - nw)
        # first line indented by the name; later lines run the full measure (as the record sets them)
        first_n = len(lines[0])
        rest = p['words'][first_n:]
        lines2 = [lines[0]]
        if rest:
            more, _ = wrap(rest, BODY, 'Playfair7', colw)
            lines2 += [[(i + first_n, w, ww) for (i, w, ww) in ln] for ln in more]
        pos = []
        for li, ln in enumerate(lines2):
            x = pad + (nw if li == 0 else 0)
            for i, w, ww in ln:
                pos.append((i, w, x, y + BODY * 0.9 + li * lh, ww))
                x += ww + sp
        turns.append(dict(p=p, name=name, y=y + BODY * 0.9, pos=sorted(pos)))
        y += len(lines2) * lh + 26
    # left column: the strip, the source, the two speakers
    LX = 120.0
    order = []
    for p in parts:
        if p['who'] not in order:
            order.append(p['who'])
    spk_y = {k: 520 + 150 * j for j, k in enumerate(order)}
    span = {k: [(p['wt'][0] - 0.15, p['we'][-1] + 0.25) for p in parts if p['who'] == k] for k in order}
    first = {k: min(a_ for a_, _ in span[k]) for k in order}

    def active(k, t):
        return max([clamp(min((t - a_) / 0.25, (b_ - t) / 0.35 + 1)) if a_ - 0.25 < t < b_ + 0.35 else 0.0
                    for a_, b_ in span[k]] + [0.0])

    def frame(t):
        tq = step12(t)
        o = ''
        us = lay(t, 0.1, 0.95)
        ls = 1 - ease_io(clamp((t - 0.1) / 0.95))
        srot = 0.9 + 4 * (1 - us) + 0.12 * math.sin(t * 0.4 + 1) * clamp((t - 2) / 2)
        inner = ''
        cu = ease_out(clamp((t - 0.9) / 0.6))
        if cu > 0:
            inner += f'<g opacity="{cu:.3f}">{ctx_svg}</g>'
        for tr in turns:
            p = tr['p']
            if t < p['wt'][0] - 0.3:
                continue
            nu = ease_out(clamp((t - p['wt'][0] + 0.3) / 0.3))
            inner += f'<g opacity="{nu:.3f}">' + T(pad, tr['y'], tr['name'], BODY * 0.78, 'Fell', '#5b4f3d') + '</g>'
            for (i, w, x, y_, ww) in tr['pos']:
                uu = word_in(t, p['wt'][i], True)
                if uu > 0:
                    inner += (f'<g opacity="{clamp(uu * 2):.3f}" transform="translate({x:.1f},{y_ + 10 * (1 - uu):.1f})">'
                              + T(0, 0, w, BODY, 'Playfair7', INK_P) + '</g>')
            inner += underlines(t, p['unders'], tr['pos'], p['wt'], p['we'], BODY, TEAL_D)
        o += (f'<g transform="translate({SX + SW / 2 + 900 * (1 - us):.1f},{SY + SH / 2:.1f}) rotate({srot:.3f}) translate({-SW / 2},{-SH / 2})">'
              f'{clipping("hsheet", SW, SH, ls)}{inner}</g>')
        # the label block: strip + source, top left
        o += label_block(c, quiet, LX + 4, 210, tq, Wd, 440)
        # the speakers: each strip lands when the speaker first speaks, then lights while they speak
        for k in order:
            if t < first[k] - 0.2:
                continue
            nm, sub, _ = c['speakers'][k]
            a_ = active(k, t)
            op = 0.5 + 0.5 * a_
            sy = spk_y[k]
            body = strip(0, 0, nm, fit_name(nm, 440, 40, 30), (tq - first[k] + 0.2) / 0.27, rot=-1.5, fill=BONE, safe=False)
            body += T(4, 50, sub, SRC_PX, 'Plex', TAG, ls=1.5, op=ease_out(clamp((t - first[k]) / 0.4)))
            if a_ > 0.01:                       # a small teal bar marks who is speaking now
                body += f'<rect x="-26" y="-40" width="8" height="{60 * a_:.1f}" rx="3" fill="{TEAL}" opacity="{a_:.3f}"/>'
            o += f'<g transform="translate({LX + 6 * a_:.1f},{sy})" opacity="{op:.3f}">{body}</g>'
        return finish_frame(c, t, dur, o)
    return frame


# ================================================================ owner C additions (Dec 2): real-photo halftone, record page,
# broadside with underline, index tab, testimony takes mixed in, Twain's flag flip
def halftone_cut(key_, c, scale=1.5):
    """a newspaper clipping made in code from a REAL photograph (no Flow portrait): the crop is levelled, screened as a
    45-degree dot halftone on newsprint inside a soft oval vignette (the 1900 newspaper portrait), and cut out with
    slightly ragged scissor edges. Returns (png path, display w, display h); cached by spec."""
    dw = c.get('w', CUT_W)
    sig = hashlib.md5(json.dumps({k: v for k, v in c.items() if k not in ('rot', 'enter')}, sort_keys=True).encode()
                      + str(os.path.getmtime(c['photo'])).encode() + b'ht2').hexdigest()[:10]
    out = os.path.join(PARTS, f'{key_}_ht_{sig}.png')
    x0, y0, x1, y1 = c['crop']
    dh = dw * (y1 - y0) / (x1 - x0)
    if os.path.exists(out):
        return out, dw, dh
    W, H = int(dw * scale), int(dh * scale)
    im = Image.open(c['photo']).convert('L').crop(c['crop']).resize((W, H), Image.LANCZOS)
    gq = np.asarray(im, np.float32) / 255
    lo, hi = np.percentile(gq, 1.5), np.percentile(gq, 98.5)
    gq = np.clip((gq - lo) / max(0.05, hi - lo), 0, 1) ** c.get('gamma', 0.9)
    dark = 1 - gq
    dark = np.clip(dark + 0.5 * (dark - nd.gaussian_filter(dark, 3)), 0, 1)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    e = np.hypot((xx - W / 2) / (W * 0.47), (yy - H * 0.48) / (H * 0.49))
    vig = np.clip((1.0 - e) / 0.16, 0, 1)
    dark *= vig * vig * (3 - 2 * vig)
    p = c.get('pitch', 6.5) * scale / 1.5
    ca, sa = math.cos(math.pi / 4), math.sin(math.pi / 4)
    u, v = (xx * ca + yy * sa) / p, (-xx * sa + yy * ca) / p
    ui, vi = np.round(u), np.round(v)
    cx, cy = (ui * ca - vi * sa) * p, (ui * sa + vi * ca) * p
    blur = nd.gaussian_filter(dark, p * 0.45)
    cov = np.clip(nd.map_coordinates(blur, [np.clip(cy, 0, H - 1), np.clip(cx, 0, W - 1)], order=1) * 0.97, 0, 0.93)
    r = p * np.sqrt(cov / math.pi) * 1.08
    ink = np.clip(r - np.hypot(xx - cx, yy - cy) + 0.5, 0, 1)
    rng = np.random.default_rng(7)
    paper = np.array([236, 228, 207], np.float32) + nd.gaussian_filter(rng.normal(0, 5, (H, W)), 1.2)[..., None]
    paper -= 10 * nd.gaussian_filter(rng.random((H, W)), 18)[..., None]
    inkc = np.array([36, 31, 26], np.float32)
    rgb = paper * (1 - ink[..., None] * 0.94) + inkc * ink[..., None] * 0.94
    # scissor-cut edge: each side a slow random walk of a few px
    al = np.ones((H, W), np.float32)
    m = int(W * 0.02)
    for side in range(4):
        n = W if side < 2 else H
        walk = np.clip(np.cumsum(rng.normal(0, 0.6, n)), -4, 4) + m
        for i in range(n):
            d = max(1, int(walk[i]))
            if side == 0: al[:d, i] = 0
            elif side == 1: al[H - d:, i] = 0
            elif side == 2: al[i, :d] = 0
            else: al[i, W - d:] = 0
    al = nd.gaussian_filter(al, 0.6)
    edge = nd.distance_transform_edt(al > 0.5)
    rgb *= (0.9 + 0.1 * np.clip(edge / 30, 0, 1))[..., None]          # a little age at the cut edge
    Image.fromarray(np.dstack([np.clip(rgb, 0, 255), al * 255]).astype(np.uint8), 'RGBA').save(out)
    return out, dw, dh


def tab_svg(c, t):
    """the League's index tab (#26's six tabs) in the top right corner: slides down from the top"""
    s = c.get('tab')
    if not s:
        return ''
    u = ease_out(clamp((t - 0.7) / 0.5))
    if u <= 0:
        return ''
    w = tw(s, 30, 'Plex', 3) + 56
    x, y = 1824 - w, 62 - 50 * (1 - u)
    return (f'<g opacity="{u:.3f}" transform="rotate(1.5 {x + w / 2:.0f} {y:.0f})">'
            f'<rect x="{x + 5:.1f}" y="{y + 7:.1f}" width="{w:.1f}" height="54" rx="6" fill="#000" opacity="0.4" filter="url(#soft4)"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="54" rx="6" fill="{CREAM}"/>'
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="9" rx="3" fill="{ORANGE}"/>'
            + T(x + w / 2, y + 42, s, 30, 'Plex', INK, 'middle', ls=3) + '</g>')


def build_record(c, quiet, Wd, parts, CW, CH, dur, S):
    """a printed page set on the dark desk (the hearing card's look, generalised): page head, the record's own lines in
    soft ink (context, read not voiced), then each part builds in ink on its voice (prefix 'Q.'/'A.' as printed, optional),
    with underlines (ucols: a colour per underline). Or doc=...: an excerpt set on the page, the spoken phrase marked.
    Left column: an optional real-photo halftone, the name strip and source, an optional teal note."""
    SX, SY, SW, SH = 650.0, 70.0, 1150.0, 850.0
    pad = 78
    colw = SW - 2 * pad
    head = (T(pad, 70, c['page_head'], 26, 'Fell', INK_SOFT, ls=2) + T(SW - pad, 70, c.get('page_no', ''), 26, 'Fell', INK_SOFT, 'end')
            + f'<rect x="{pad}" y="86" width="{colw}" height="1.6" fill="{INK_SOFT}" opacity="0.6"/>')
    sheet_def(S, 'rsheet', SW, SH, 29, head)
    BODY, CTX = 52, 32
    lh, clh = BODY * 1.34, CTX * 1.42
    inner_doc = doc_on_sheet(c, Wd, colw, SH, pad) if c.get('doc') else None
    ctx_svg, turns = '', []
    if not inner_doc:
        nctx = sum(len(wrap(txt.split(), CTX, 'Noto', colw)[0]) for _, txt in c.get('context', []))
        ntl = sum(len(wrap(p['words'], BODY, 'Playfair7', colw - 60)[0]) for p in parts)
        y = max(150.0, (SH - (nctx * clh + ntl * lh + 60)) / 2)
        for pre, txt in c.get('context', []):
            words = ([pre] if pre else []) + txt.split()
            lines, sp = wrap(words, CTX, 'Noto', colw)
            for (i, w, x, yy, ww) in place_lines(lines, sp, CTX, clh, pad, y):
                ctx_svg += T(x, yy, w, CTX, 'Noto', INK_SOFT)
            y += len(lines) * clh + 22
        y += 24
        for p in parts:
            pre = p.get('prefix')
            nw = (tw(pre, BODY * 0.78, 'Fell') + BODY * 0.45) if pre else 0
            lines, sp = wrap(p['words'], BODY, 'Playfair7', colw - nw)
            first_n = len(lines[0])
            rest = p['words'][first_n:]
            lines2 = [lines[0]]
            if rest:
                more, _ = wrap(rest, BODY, 'Playfair7', colw)
                lines2 += [[(i + first_n, w, ww) for (i, w, ww) in ln] for ln in more]
            pos = []
            for li, ln in enumerate(lines2):
                x = pad + (nw if li == 0 else 0)
                for i, w, ww in ln:
                    pos.append((i, w, x, y + BODY * 0.9 + li * lh, ww))
                    x += ww + sp
            turns.append(dict(p=p, pre=pre, y=y + BODY * 0.9, pos=sorted(pos)))
            y += len(lines2) * lh + 26
    LX = 130.0
    has_cut = bool(c.get('cut'))
    CX, CY = LX + CW / 2, 100 + CH / 2
    lab_y = (100 + CH + 86) if has_cut else 230

    def frame(t):
        tq = step12(t)
        o = ''
        us = lay(t, 0.1, 0.95)
        ls = 1 - ease_io(clamp((t - 0.1) / 0.95))
        srot = 0.9 + 4 * (1 - us) + 0.12 * math.sin(t * 0.4 + 1) * clamp((t - 2) / 2)
        if inner_doc:
            inner = inner_doc(t, tq)
        else:
            inner = ''
            cu = ease_out(clamp((t - 0.9) / 0.6))
            if cu > 0:
                inner += f'<g opacity="{cu:.3f}">{ctx_svg}</g>'
            for tr in turns:
                p = tr['p']
                if t < p['wt'][0] - 0.3:
                    continue
                if tr['pre']:
                    nu = ease_out(clamp((t - p['wt'][0] + 0.3) / 0.3))
                    inner += f'<g opacity="{nu:.3f}">' + T(pad, tr['y'], tr['pre'], BODY * 0.78, 'Fell', '#5b4f3d') + '</g>'
                for (i, w, x, y_, ww) in tr['pos']:
                    uu = word_in(t, p['wt'][i], True)
                    if uu > 0:
                        inner += (f'<g opacity="{clamp(uu * 2):.3f}" transform="translate({x:.1f},{y_ + 10 * (1 - uu):.1f})">'
                                  + T(0, 0, w, BODY, 'Playfair7', INK_P) + '</g>')
                cols = p.get('ucols') or []
                for k, un in enumerate(p['unders']):
                    inner += underlines(t, [un], tr['pos'], p['wt'], p['we'], BODY, cols[k] if k < len(cols) else TEAL_D)
        o += (f'<g transform="translate({SX + SW / 2 + 900 * (1 - us):.1f},{SY + SH / 2:.1f}) rotate({srot:.3f}) translate({-SW / 2},{-SH / 2})">'
              f'{clipping("rsheet", SW, SH, ls)}{inner}</g>')
        if has_cut:
            tf, lift, op = cut_motion(c, t, 0.0, CX, CY, CW, CH)
            o += f'<g transform="{tf}">{clipping("cut", CW, CH, lift)}</g>'
        o += label_block(c, quiet, LX + 4, lab_y, tq, Wd, 440)
        if c.get('note'):
            nsrc = len(tag_lines(c['source'], SRC_PX, 440)) if c.get('source') else 0
            o += note_svg(c, t, tq, Wd, LX + 4, lab_y + 58 + nsrc * SRC_PX * 1.3 + 50, width_chars=c['note'].get('chars', 22))
        return finish_frame(c, t, dur, o)
    return frame


def build_broadside_u(c, quiet, Wd, parts, CW, CH, dur, S):
    """the broadside (build_broadside, unchanged) plus a teal underline drawn on the sheet under the marked words as they
    are said: the parchment's underline, so the League's quote reads as the Declaration's line"""
    base = build_broadside(c, quiet, Wd, parts, CW, CH, dur, S)
    p = parts[0]
    wt, we = p['wt'], p['we']
    BW, BH = 1160.0, 720.0
    BX, BY = 960 - BW / 2, 462 - BH / 2
    rows = c['lines']                                  # same row geometry as build_broadside
    colw = BW - 200
    sizes = []
    for row in rows:
        s = 230
        while tw(' '.join(row).upper(), s, 'Abril') > colw and s > 60:
            s -= 4
        sizes.append(min(s, 190))
    total = sum(s * 0.95 for s in sizes) + 40 * (len(rows) - 1)
    sa = min(1.0, (BH - 250) / total)
    sizes = [s * sa for s in sizes]
    y = (BH - (sum(s * 0.95 for s in sizes) + 40 * sa * (len(rows) - 1))) / 2
    pos, k = [], 0
    for r, row in enumerate(rows):
        s = sizes[r]
        y += s * 0.86
        sp = tw(' ', s, 'Abril')
        wds = [tw(w.upper(), s, 'Abril') for w in row]
        x = (BW - (sum(wds) + sp * (len(row) - 1))) / 2
        for w, ww in zip(row, wds):
            pos.append((k, w, x, y, ww, s))
            x += ww + sp
            k += 1
        y += s * 0.09 + 40 * sa

    def frame(t):
        fr = base(t)
        o = ''
        for k0, k1 in p['unders']:
            if t < wt[k0]:
                continue
            u = ease_io(clamp((t - wt[k0]) / max(0.35, we[k1] - wt[k0])))
            segs = {}
            for (i, w, x, y_, ww, s) in pos:
                if k0 <= i <= k1:
                    a0, a1, _ = segs.get(y_, (x, x + ww, s))
                    segs[y_] = (min(a0, x), max(a1, x + ww), s)
            tot = sum(b - a for a, b, _ in segs.values())
            done = u * tot
            for yy, (a0, a1, s) in sorted(segs.items()):
                L = min(a1 - a0, done)
                done -= L
                if L > 1:
                    uy = yy + s * 0.14
                    o += (f'<path d="M{a0:.1f},{uy:.1f} Q{(a0 + a1) / 2:.1f},{uy + 9:.1f} {a1:.1f},{uy - 3:.1f}" fill="none" stroke="{TEAL_D}" '
                          f'stroke-width="11" stroke-linecap="round" stroke-dasharray="{L:.1f} 4000"/>')
        settle = clamp((t - 0.75) / 1.5)
        drot = 0.22 * math.sin(t * 0.5) * settle
        ddx, ddy = 4 * math.sin(t * 0.37) * settle, 3 * math.sin(t * 0.29 + 1) * settle
        z = 1 + PUSH * clamp(t / dur)
        fr['h']['ov'] += (f'<g transform="translate(960,540) scale({z:.4f}) translate(-960,-540)"><g transform="translate({BX + BW / 2 + ddx:.1f},'
                          f'{BY + BH / 2 + ddy:.1f}) rotate({-1.2 + drot:.3f}) translate({-BW / 2},{-BH / 2})">{o}</g></g>')
        return fr
    return frame


def with_tab(c, frame):
    if not c.get('tab'):
        return frame

    def f2(t):
        fr = frame(t)
        fr['h']['ov'] += tab_svg(c, t)
        return fr
    return f2


def mix_takes(out, c):
    """once Ellis's testimony takes exist, lay each one under the card at its own card time (the narration stays as is).
    Nothing happens while the parts are still estimated."""
    ins, flt = [], []
    for p in c.get('_parts', []):
        if p.get('_vsrc') != 'take':
            continue
        ws = json.load(open(os.path.join(X3.AUDIO, p['voice'] + '.words.json'), encoding='utf-8'))['words']
        off = p['wt'][0] - ws[0]['s']                       # card time of the take's own 0 s
        k = len(ins) // 2 + 1
        ins += ['-i', os.path.join(X3.AUDIO, p['voice'] + '.wav')]
        if off >= 0:
            flt.append(f'[{k}:a]aresample=48000,adelay={int(off * 1000)}:all=1[t{k}]')
        else:
            flt.append(f'[{k}:a]aresample=48000,atrim=start={-off:.3f},asetpts=PTS-STARTPTS[t{k}]')
    if not ins:
        return
    n = len(ins) // 2
    tmp = out[:-4] + '_mix.mp4'
    fl = ';'.join(flt) + ';[0:a]aresample=48000[n];[n]' + ''.join(f'[t{k}]' for k in range(1, n + 1)) + \
        f'amix=inputs={n + 1}:normalize=0:duration=first[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out] + ins + ['-filter_complex', fl, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', tmp], check=True)
    os.replace(tmp, out)
    print(f'  mixed {n} testimony take(s) under {os.path.basename(out)}')


def flag_svg(twain, w=620, h=360):
    """a flat 1901 U.S. flag card (13 stripes, 45 stars), or Twain's proposal: white stripes painted black, the stars
    replaced by a skull and cross-bones (as he wrote it; a flag emblem, nothing else)"""
    o = ''
    sh = h / 13
    red, white = '#b8463d', ('#1b1915' if twain else '#efe7d6')
    for i in range(13):
        o += f'<rect x="0" y="{i * sh:.1f}" width="{w}" height="{sh + 0.5:.1f}" fill="{red if i % 2 == 0 else white}"/>'
    cw, ch = w * 0.4, sh * 7
    o += f'<rect x="0" y="0" width="{cw:.1f}" height="{ch:.1f}" fill="#2b3f73"/>'
    bone = '#efe7d6'
    if not twain:
        for r in range(6):
            n = 8 if r % 2 == 0 else 7
            for k in range(n):
                cx = cw * (k + (0.5 if r % 2 == 0 else 1.0)) / 8.0
                cy = ch * (r + 0.6) / 6.3
                pts = ' '.join(f'{cx + (7 if j % 2 == 0 else 2.8) * math.sin(j * math.pi / 5):.1f},'
                               f'{cy - (7 if j % 2 == 0 else 2.8) * math.cos(j * math.pi / 5):.1f}' for j in range(10))
                o += f'<polygon points="{pts}" fill="{bone}"/>'
    else:
        cx, cy = cw / 2, ch / 2 - 6
        for ang in (35, -35):
            o += (f'<g transform="translate({cx:.1f},{cy + 22:.1f}) rotate({ang})"><rect x="-62" y="-6" width="124" height="12" rx="6" fill="{bone}"/>'
                  f'<circle cx="-62" cy="-7" r="8" fill="{bone}"/><circle cx="-62" cy="7" r="8" fill="{bone}"/>'
                  f'<circle cx="62" cy="-7" r="8" fill="{bone}"/><circle cx="62" cy="7" r="8" fill="{bone}"/></g>')
        o += (f'<ellipse cx="{cx:.1f}" cy="{cy - 14:.1f}" rx="34" ry="31" fill="{bone}"/><rect x="{cx - 20:.1f}" y="{cy + 2:.1f}" width="40" height="22" rx="7" fill="{bone}"/>'
              f'<ellipse cx="{cx - 13:.1f}" cy="{cy - 12:.1f}" rx="9" ry="10" fill="#2b3f73"/><ellipse cx="{cx + 13:.1f}" cy="{cy - 12:.1f}" rx="9" ry="10" fill="#2b3f73"/>'
              f'<path d="M{cx - 4:.1f},{cy + 4:.1f} L{cx:.1f},{cy - 4:.1f} L{cx + 4:.1f},{cy + 4:.1f} Z" fill="#2b3f73"/>'
              + ''.join(f'<rect x="{cx - 14 + 8 * j:.1f}" y="{cy + 14:.1f}" width="3" height="10" fill="#2b3f73"/>' for j in range(4)))
    return o


def render_flag():
    """#30 twain_flag: the CUT gag after #29, a silent insert. A flat U.S. flag card on the desk flips over to Twain's
    version; holds 1.5 s past the flip."""
    dur = 2.6
    S = stage2('qc_twain_flag', dur, grain=0.3)
    S.defs.append(SHADOW_DEFS)
    w, h = 620, 360
    S.defs.append(f'<g id="flagA">{flag_svg(False, w, h)}</g><g id="flagB">{flag_svg(True, w, h)}</g>')
    S.over.append('<g id="ov"></g>')
    T_FLIP = 0.5

    def frame(t):
        u = lay(t, 0.0, 0.5)
        lift = 1 - ease_io(clamp(t / 0.5))
        f = ease_io(clamp((t - T_FLIP) / 0.55))
        sx = max(0.02, abs(math.cos(f * math.pi)))
        lift = max(lift, 0.6 * math.sin(f * math.pi))
        face = 'flagB' if f >= 0.5 else 'flagA'
        rot = -2.5 + 0.2 * math.sin(t * 0.6)
        o = (f'<g transform="translate(960,{480 - 80 * (1 - u):.1f}) rotate({rot:.2f}) scale({sx * (1 + 0.1 * (1 - u)):.4f},{1 + 0.1 * (1 - u):.4f}) '
             f'translate({-w / 2},{-h / 2})" opacity="{clamp(t / 0.15):.3f}">{clipping(face, w, h, lift)}</g>')
        if f >= 1:
            o += strip(960 - strip_w("TWAIN'S FLAG", 50) / 2, 790, "TWAIN'S FLAG", 50, (t - T_FLIP - 0.6) / 0.27, rot=-2, safe=False)
        o += T(SAFE_X0 + 16, 1012, 'MARK TWAIN’S PROPOSAL, 1901 · FLAG DRAWN FOR THIS VIDEO', CREDIT_PX, 'Plex', '#8d857a', ls=0.5,
               op=ease_out(clamp((t - 0.4) / 0.5)))
        return {'h': {'ov': o}}
    S.write(frame)
    d = S.dir
    shutil.rmtree(os.path.join(d, 'f'), ignore_errors=True)
    subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), d], check=True, capture_output=True)
    subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), d, os.path.join(d, 'silent.mp4')], check=True, capture_output=True)
    out = os.path.join(OUT_Q, 'qc_twain_flag.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', os.path.join(d, 'silent.mp4'), '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=mono',
                    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', out], check=True)
    paths, sts = [], (0.3, 0.8, 2.4)
    for ts in sts:
        pth = os.path.join(OUT_Q, f'qc_twain_flag_{ts:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1', pth], check=True)
        paths.append(pth)
    X3.contact_sheet(paths, os.path.join(OUT_Q, 'qc_twain_flag_contact.jpg'), cols=3, w=640, labels=[f'{x:.2f}s' for x in sts])
    print('clip', out, f'\ntwain_flag: {dur:.2f} s (silent insert, free after #29)')
    return out, paths, f'twain_flag: {dur:.2f} s (silent insert)'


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
    mix_takes(out, c)                                      # owner C (added): testimony takes, once they exist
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
    if '--out' in args:                                    # e.g. --out samples -> renders/2d/samples/
        k = args.index('--out')
        OUT_Q = X3.out_dir(args[k + 1])
        args = args[:k] + args[k + 2:]
    if args[:1] == ['--test']:
        k = args[1]
        S, frame, c, a, slot, R, dur = build(k)
        R.check(dur)
        print(f'{k}: {dur:.2f} s vs slot {slot:.2f} s (overrun {dur - slot:+.2f} s)')
        print('\n'.join(test_frames(S, frame, [float(x) for x in args[2:]])))
    else:
        import time
        msgs = []
        if args == ['--testimony']:                       # owner C: re-run every testimony card (after Ellis's takes land)
            args = list(TESTIMONY)
        for k in args or list(CARDS) + ['twain_flag']:
            t0 = time.time()
            if k == 'twain_flag':                          # owner C: #30, a silent insert outside CARDS
                msgs.append(render_flag()[2])
                continue
            st = default_stills(k)
            if CARDS[k].get('layout') == 'hearing' or (CARDS[k].get('layout') == 'record' and not CARDS[k].get('doc')):
                ps = CARDS[k]['_parts']
                st = tuple([round(ps[0]['wt'][0] - 1.2, 2)] + [round(p['we'][-1] + 0.3, 2) for p in ps])
            out, paths, msg = render(k, st)
            msgs.append(msg + f' | rendered in {time.time() - t0:.0f} s')
            print('contact', X3.contact_sheet(paths, os.path.join(OUT_Q, f'qc_{k}_contact.jpg'), cols=3, w=640,
                                             labels=[f'{ts:5.2f}s' for ts in st]))
            ps = CARDS[k]['_parts']
            if any(p.get('_vsrc') == 'estimate' for p in ps):
                msgs.append(f'  {k}: testimony timing ESTIMATED ({VOICE_WPM} wpm); the voices are not recorded yet, so '
                            f'the clip is silent after the narration. Re-run when {[p["voice"] for p in ps]} exist.')
        print('\n'.join(msgs))
