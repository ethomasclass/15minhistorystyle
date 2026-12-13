"""qcard4: the Ep 4 kinetic quote card (a port of ep3/tools/qcard2.py + qv2.py's build), Dec 4, 2026.

Ellis (Dec 4): keep Ep 3's quote cards, but in the CHANNEL COLOURS (black, coral, teal, orange), and make the animation
beside the text more relevant to the quote: simple flat illustrations of objects, buildings and anonymous people.

What a card is (same grammar as Ep 3):
  * a solid colour field (FIELDS: black / teal / coral / orange; a whisper of paper tooth);
  * the speaker's name big on the narrator's frame sentence, then it tucks up under the tab as the words start;
  * the words come in ONE AT A TIME on their own times, Inter 800; key words in the accent colour: on black they are
    orange with an orange bar swiping under them (Ep 3), on the bright fields the bar is an ink tape that swipes in
    behind the word and the word turns accent (orange on teal/coral, teal on orange) so it stays readable;
  * a flat vector illustration beside the text (600 x 600 box, centred at IX, IY), animated on the words (draw-on,
    slide, pop), in the same limited palette;
  * the speaker's duotone cutout top right (agent D's ep4/img/portraits/<name>_duo.png), or a neutral placeholder
    until it exists; no drawn likeness of real people anywhere;
  * a credit line at the foot; testimony credits end "· READ ALOUD".

Timing: never typed by hand. The narration comes from ex_style4.Words4 (the chapter's words.json once recorded, else the
script estimate at 178 wpm / 1.10). Testimony comes from its take's words.json (public/audio/*<voice>.words.json) once
recorded, else an estimate at 150 wpm with small pauses at punctuation. Re-render when the audio lands and every card
re-times itself (qv4.py --refresh).

The card timeline (testimony): the frame sentence from the chapter WAV, 0.6 s, the take(s), then (optional) the
narrator's "Translation:" line from the chapter WAV, then HOLD. Narrator quotes (Taft): everything from the chapter WAV.
Reading time (0.3 s a word + 1.2 s, floor 2.5): the quote must be on screen read_time s from its first word; if that
runs past the voice + hold, the card runs long and qv4 reports the overrun.

Rendering: the series' SVG stage (ep3/tools/pv2_svg.py -> Hawaii_Samples/tools/anim_render.mjs, Chromium screenshots)
+ ffmpeg; PIL/numpy for fields and sizes. No Blender.
"""
import os, sys, json, math, re, glob, subprocess, time, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ex_style4 import EP4, AUDIO, out_dir, no_d, read_time, Words4, wav as chap_wav, PORTRAITS
import pv2_svg
pv2_svg.BUILD = os.path.join(EP4, 'build', 'quote')
os.makedirs(pv2_svg.BUILD, exist_ok=True)
from pv2_svg import Stage, W, H, FPS, clamp, ease, ease_out, back_out, lerp, esc, text_w, SHADOW, field_png

BUILDQ = pv2_svg.BUILD
OUTQ = out_dir('quote')
TSTILLS = os.path.join(BUILDQ, '_stills')
os.makedirs(TSTILLS, exist_ok=True)

# ---------------------------------------------------------------- channel palette
INK, CREAM = '#111111', '#F4EFE6'
TEAL, TEAL_D, TEAL_DD = '#2FE0C4', '#1BA892', '#0d5a4e'
CORAL, CORAL_D, CORAL_DD = '#FF6F61', '#d4514a', '#8f2f29'
ORANGE, ORANGE_D = '#FF9F1C', '#c97508'
BLACK = '#141311'
SILVER = '#d9dcd6'
FIELDS = {
    # bg, text, accent, tape (bright fields: key words sit on an ink tape), mark (name bar / quote mark), tab colours
    'black': dict(bg=BLACK, fg=CREAM, acc=ORANGE, tape=False, mark=ORANGE, tab_bg=ORANGE, tab_fg=INK),
    'teal': dict(bg=TEAL, fg=INK, acc=ORANGE, tape=True, mark=INK, tab_bg=INK, tab_fg=TEAL),
    'coral': dict(bg=CORAL, fg=INK, acc=ORANGE, tape=True, mark=INK, tab_bg=INK, tab_fg=CORAL),
    'orange': dict(bg=ORANGE, fg=INK, acc=TEAL, tape=True, mark=INK, tab_bg=INK, tab_fg=ORANGE),
}

LEAD = 0.3            # card opens this long before the frame sentence's first word
VOICE_PAD = 0.6       # narration end -> testimony (the [pause] slot)
GAP = 0.6             # between takes (Péralte's [pause] marks)
POST_GAP = 0.45       # take end -> the narrator's "Translation:" line
TEST_WPM = 150.0

TX, TW, LH = 120, 1060, 1.14
IX, IY, IS = 1450, 650, 0.86


# ---------------------------------------------------------------- words
def norm(w):
    return re.sub(r"[^\w']", '', w.lower().replace('’', "'"))


def find(ws, phrase, after=0.0):
    """(first, last) indices of `phrase` in a words list at or after `after` s; tolerant of numbers voiced as words"""
    toks = [norm(x) for x in phrase.split()]
    toks = [x for x in toks if x]
    cand = [(i, norm(w['w'])) for i, w in enumerate(ws) if w['s'] >= after - 1e-6]
    cand = [c for c in cand if c[1]]

    def go(tk):
        for j in range(len(cand) - len(tk) + 1):
            if all(cand[j + k][1] == tk[k] for k in range(len(tk))):
                return cand[j][0], cand[j + len(tk) - 1][0]
        return None
    r = go(toks)
    if r is None:                       # "1911" may be voiced "nineteen eleven": match the part after the last number
        dig = [k for k, x in enumerate(toks) if re.search(r'\d', x)]
        if dig and len(toks) - dig[-1] - 1 >= 2:
            r = go(toks[dig[-1] + 1:])
        if r is None and dig and dig[0] >= 2:
            r = go(toks[:dig[0]])
    if r is None:
        raise KeyError(phrase)
    return r


def estimate_take(text, wpm=TEST_WPM):
    """words.json-shaped list for a VOICE line not recorded yet: wpm on average, pauses at punctuation"""
    words = text.split()
    total = len([w for w in words if norm(w)]) / wpm * 60.0
    wts = []
    for w in words:
        n = len(norm(w))
        pause = 0.0
        if re.search(r'[.!?]["”’]?$', w):
            pause = 1.6
        elif re.search(r'[;:…]["”’]?$', w):
            pause = 1.0
        elif re.search(r',["”’]?$', w):
            pause = 0.5
        wts.append((0.55 + 0.09 * n, pause))
    unit = total / sum(a + b for a, b in wts)
    out, t = [], 0.12
    for w, (a, b) in zip(words, wts):
        out.append({'w': w, 's': round(t, 3), 'e': round(t + a * unit, 3)})
        t += (a + b) * unit
    return out


def take_file(voice):
    """the recorded take for a VOICE line: public/audio/<anything>voice.words.json (+ .wav), or None"""
    hits = [h for h in sorted(glob.glob(os.path.join(AUDIO, f'*{voice}.words.json')))
            if not os.path.basename(h).startswith('ch')]
    return hits[0][:-len('.words.json')] if hits else None


def load_take(voice, text):
    stem = take_file(voice)
    if stem:
        ws = json.load(open(stem + '.words.json', encoding='utf-8'))['words']
        if len(ws) != len(text.split()):
            print(f'  WARNING: take {os.path.basename(stem)} has {len(ws)} words, the card text {len(text.split())}: '
                  'times mapped by position')
            ws = (ws + ws[-1:] * len(text.split()))[:len(text.split())]
        wv = stem + '.wav'
        return ws, (wv if os.path.exists(wv) else None), False
    return estimate_take(text), None, True


# ---------------------------------------------------------------- svg helpers for the illustrations
def drawn(d, u, stroke, w, extra=''):
    """a path drawn on (u 0..1)"""
    if u <= 0:
        return ''
    return (f'<path d="{d}" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="{1 - clamp(u):.4f}" fill="none" '
            f'stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def poly(pts, fill, extra=''):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" fill="{fill}" {extra}/>'


def bump(t, t0, d=0.5):
    """0 -> 1 -> 0 over d seconds from t0 (a tap)"""
    u = clamp((t - t0) / d)
    return math.sin(math.pi * u) if 0 < u < 1 else 0.0


def ripple(x, y, t, t0, col, r1=120, d=0.9, w=6):
    u = clamp((t - t0) / d)
    if u <= 0 or u >= 1:
        return ''
    o = ''
    for k in range(2):
        uk = clamp(u * 1.3 - 0.3 * k)
        if 0 < uk < 1:
            o += (f'<ellipse cx="{x}" cy="{y}" rx="{r1 * ease_out(uk):.1f}" ry="{r1 * 0.45 * ease_out(uk):.1f}" fill="none" '
                  f'stroke="{col}" stroke-width="{w}" opacity="{1 - uk:.3f}"/>')
    return o


# a small Caribbean (box coords): Florida, Cuba, Jamaica, Hispaniola, Puerto Rico, the mainland across the foot
CARIB = {
    'florida': [(-196, -380), (-136, -380), (-140, -300), (-128, -228), (-146, -186), (-172, -214), (-190, -262)],
    'cuba': [(-262, -128), (-200, -146), (-130, -140), (-62, -120), (0, -100), (48, -78), (42, -66), (-12, -78), (-74, -98),
             (-140, -112), (-204, -116), (-258, -112)],
    'jamaica': [(-70, -40), (-30, -48), (4, -40), (-8, -28), (-50, -26)],
    'hispaniola': [(74, -84), (124, -96), (176, -86), (184, -62), (146, -50), (112, -54), (82, -56), (68, -70)],
    'puerto_rico': [(204, -70), (246, -72), (250, -58), (208, -56)],
    'central': [(-330, -150), (-268, -156), (-258, -96), (-282, -58), (-246, -10), (-204, 30), (-164, 64), (-124, 96),
                (-88, 120), (-54, 132), (-22, 126), (8, 142), (40, 150), (44, 178), (10, 172), (-24, 158), (-58, 166),
                (-98, 154), (-142, 128), (-192, 100), (-242, 66), (-292, 34), (-330, 24)],
    'south': [(40, 150), (84, 138), (136, 142), (184, 126), (236, 132), (286, 116), (360, 122), (360, 300), (290, 318),
              (220, 290), (150, 314), (96, 286), (62, 232)],
}


def carib(land, edge=None, ew=4, only=None, shade=None):
    o = ''
    for k, pts in CARIB.items():
        if only and k not in only:
            continue
        if shade:
            o += poly([(x + 8, y + 10) for x, y in pts], shade)
        o += poly(pts, land, f'stroke="{edge}" stroke-width="{ew}" stroke-linejoin="round"' if edge else '')
    return o


# ================================================================ the illustrations (600 x 600 box centred on 0,0)
def illo_capitol_doors(t, T):
    """Wilson 1917 (black): the Capitol draws itself in cream line; on "democracy" its chamber doors swing shut and the
    latch drops (Ep 4's cold open: Haiti's lawmakers sent home while the war was fought for democracy)"""
    o = []
    ud = ease(clamp((t - 0.15) / 1.8))
    uf = clamp((t - 1.6) / 0.6)
    col = CREAM
    # the dome: drum, dome, lantern, the statue's spike
    dome = 'M -120 -60 Q -122 -236 0 -244 Q 122 -236 120 -60'
    drum = 'M -150 -60 L 150 -60 L 150 -10 L -150 -10 Z'
    base = 'M -280 -10 L 280 -10 L 280 140 L -280 140 Z'
    lantern = 'M -22 -244 L -22 -282 L 22 -282 L 22 -244'
    if uf > 0:
        o.append(f'<g opacity="{uf:.3f}"><path d="{base}" fill="#2a2824"/><path d="{drum}" fill="#2a2824"/>'
                 f'<path d="{dome} Z" fill="#33302b"/></g>')
    for d in (base, drum, dome, lantern, 'M 0 -282 L 0 -312'):
        o.append(drawn(d, ud, col, 7))
    # ribs on the dome, columns on the drum and the wings
    for k in range(-3, 4):
        x = k * 34
        o.append(drawn(f'M {x * 0.95:.1f} -64 Q {x * 0.72:.1f} -200 {x * 0.2:.1f} -238', ud * 1.2 - 0.2, col, 3))
    for k in range(-6, 7):
        o.append(drawn(f'M {k * 22} -54 L {k * 22} -16', ud * 1.3 - 0.3, col, 4))
    for side in (-1, 1):
        for k in range(4):
            x = side * (110 + k * 44)
            o.append(drawn(f'M {x} 6 L {x} 124', ud * 1.4 - 0.4, col, 6))
    o.append(drawn('M -300 140 L 300 140 M -250 158 L 250 158 M -200 176 L 200 176', ud * 1.2 - 0.2, col, 5))
    # the flag on the lantern
    if ud > 0.95:
        w = math.sin(t * 4.0)
        o.append(f'<path d="M 0 -312 L 46 {-306 + 4 * w:.1f} L 0 -290 Z" fill="{CORAL}"/>')
    # the chamber doors: open = leaves folded back (thin), warm light spilling; shut on "democracy"
    us = ease(clamp((t - T['shut']) / 0.55))
    dx0, dy0, dw, dh = -66, 0, 132, 140
    o.append(f'<rect x="{dx0 - 8}" y="{dy0 - 8}" width="{dw + 16}" height="{dh + 8}" fill="{col}"/>')
    o.append(f'<rect x="{dx0}" y="{dy0}" width="{dw}" height="{dh}" fill="{ORANGE}"/>')
    glow = 1 - us
    if glow > 0.01:
        o.append(f'<path d="M {dx0} {dh} L {dx0 - 120} 300 L {dx0 + dw + 120} 300 L {dx0 + dw} {dh} Z" fill="{ORANGE}" '
                 f'opacity="{0.28 * glow:.3f}"/>')
    k = lerp(0.18, 1.0, us)
    for sx, x0 in ((1, dx0), (-1, dx0 + dw)):
        g = (f'<rect x="0" y="0" width="{dw / 2:.0f}" height="{dh}" fill="{TEAL_D}"/>'
             f'<rect x="10" y="12" width="{dw / 2 - 20:.0f}" height="52" fill="none" stroke="{TEAL_DD}" stroke-width="5"/>'
             f'<rect x="10" y="76" width="{dw / 2 - 20:.0f}" height="52" fill="none" stroke="{TEAL_DD}" stroke-width="5"/>')
        o.append(f'<g transform="translate({x0},{dy0}) scale({sx * k:.3f},1)">{g}</g>')
    ul = clamp((t - T['shut'] - 0.55) / 0.25)
    if ul > 0:
        y = 40 - 70 * (1 - ease_out(ul, 2))
        o.append(f'<rect x="-62" y="{y + 20:.1f}" width="124" height="14" rx="3" fill="{CREAM}"/>'
                 f'<rect x="-62" y="{y + 20:.1f}" width="124" height="14" rx="3" fill="none" stroke="{INK}" stroke-width="3"/>')
        o.append(ripple(0, 140, t, T['shut'] + 0.5, CREAM, 160, 0.8, 4))
    return ''.join(o)


def illo_big_stick(t, T):
    """TR 1901 (teal): a small Caribbean; a speech bubble whispers on "Speak softly", then a big stick swings in from the
    right and taps the map on "stick" (Cuba) and again on "far" (Panama), rings spreading"""
    o = [carib(CREAM, INK, 4, shade=TEAL_D)]
    o.append(f'<text x="70" y="40" font-family="Plex" font-size="30" fill="{TEAL_DD}" letter-spacing="4">CARIBBEAN</text>')
    # the whisper
    ub = clamp((t - T['speak'] + 0.1) / 0.3)
    fade = 1 - clamp((t - T['stick'] + 0.2) / 0.4)
    if ub > 0 and fade > 0:
        s = back_out(ub)
        dots = ''.join(f'<circle cx="{-26 + 26 * k}" cy="0" r="7" fill="{INK}" opacity="{0.35 + 0.65 * (0.5 + 0.5 * math.sin(t * 6 - k))}"/>'
                       for k in range(3))
        o.append(f'<g transform="translate(150,-230) scale({s:.3f})" opacity="{fade:.3f}"><rect x="-70" y="-40" width="140" height="80" rx="36" '
                 f'fill="{CREAM}" stroke="{INK}" stroke-width="5"/><path d="M -20 36 L -46 70 L 6 38 Z" fill="{CREAM}" stroke="{INK}" '
                 f'stroke-width="5" stroke-linejoin="round"/><rect x="-24" y="28" width="34" height="12" fill="{CREAM}"/>{dots}</g>')
    # the stick: pivots at the hand (off the box, right), rests raised, taps Cuba then Panama
    P = (300, -120)
    L = 392
    a_rest, a_cuba, a_pan = 128.0, 86.0, 49.0
    ue = ease_out(clamp((t - T['carry']) / 0.5))
    if ue > 0:
        b1 = bump(t, T['stick'] - 0.18, 0.6)
        b2 = bump(t, T['far'] - 0.18, 0.6)
        after1 = clamp((t - T['stick'] - 0.12) / 0.6)
        a_mid = lerp(a_rest, 112.0, after1)               # after the first tap it hangs a little lower, ready
        ang = a_mid + (a_cuba - a_mid) * b1 + (a_pan - a_mid) * b2 + 2.5 * math.sin(t * 1.7)
        ang += (1 - ue) * 40
        g = (f'<path d="M -16 0 L 16 0 L 26 {L - 30} Q 0 {L + 14} -26 {L - 30} Z" fill="{ORANGE_D}"/>'
             f'<path d="M -16 0 L 16 0 L 26 {L - 30} Q 0 {L + 14} -26 {L - 30} Z" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>'
             f'<path d="M -6 30 L 2 {L - 60}" stroke="{ORANGE}" stroke-width="7" stroke-linecap="round"/>'
             f'<ellipse cx="18" cy="{L * 0.45:.0f}" rx="11" ry="7" fill="{INK}"/><ellipse cx="-16" cy="{L * 0.7:.0f}" rx="10" ry="6" fill="{INK}"/>'
             f'<rect x="-22" y="-6" width="44" height="64" rx="8" fill="{INK}"/>'
             + ''.join(f'<rect x="-22" y="{6 + 14 * k}" width="44" height="5" fill="{CREAM}" opacity="0.6"/>' for k in range(4)))
        o.append(f'<g transform="translate({P[0]},{P[1]}) rotate({ang:.2f})">{g}</g>')
        for tt, tgt in ((T['stick'], (-80, -95)), (T['far'], (0, 140))):
            o.append(ripple(tgt[0], tgt[1], t, tt, INK, 130, 1.0, 6))
    return ''.join(o)


def illo_isthmus(t, T):
    """TR 1911 (black): Panama between two seas; on "took" the isthmus lifts off the map; on "canal" a teal line cuts
    across it; on "debate" bubbles of talk pop up over it; on "me" they all turn orange and point at the top"""
    o = []
    top = [(-300, -44), (-220, -64), (-140, -40), (-70, -74), (-6, -96), (56, -76), (118, -44), (178, -34), (240, -14)]
    bot = [(240, 58), (180, 38), (120, 28), (60, 8), (0, -22), (-62, -2), (-132, 28), (-206, 18), (-300, 38)]
    o.append(poly([(-330, -40), (-300, -44), (-300, 38), (-330, 40)], '#3a3833'))
    o.append(poly([(240, -14), (330, -26), (330, 330), (130, 330), (200, 90), (240, 58)], '#3a3833'))
    o.append(f'<text x="250" y="230" font-family="Plex" font-size="30" fill="{CREAM}" opacity="0.55" text-anchor="middle">COLOMBIA</text>')
    o.append(f'<text x="-150" y="-170" font-family="Plex" font-size="28" fill="{CREAM}" opacity="0.4">CARIBBEAN</text>'
             f'<text x="-170" y="170" font-family="Plex" font-size="28" fill="{CREAM}" opacity="0.4">PACIFIC</text>')
    ul = ease(clamp((t - T['took']) / 0.6))
    lift = -46 * ul
    # the hole it leaves
    if ul > 0:
        o.append(poly(top + bot, '#24221e', f'stroke="{CREAM}" stroke-width="3" stroke-dasharray="10 8" opacity="{ul:.3f}"'))
    sh = 0.5 * ul
    o.append(f'<g transform="translate({-10 * ul:.1f},{-lift * 0.1:.1f})">{poly([(x + 14, y + 22) for x, y in top + bot], "#000", f"opacity=\"{sh:.3f}\"")}</g>')
    g = poly(top + bot, CORAL, f'stroke="{CORAL_DD}" stroke-width="4"')
    g += f'<text x="-272" y="12" font-family="Inter8" font-size="34" fill="{INK}">PANAMA</text>'
    uc = ease(clamp((t - T['canal']) / 0.7))
    g += drawn('M -16 -92 Q 8 -60 28 -14', uc, TEAL, 12)
    rot = -3 * ul + 1.2 * ul * math.sin(t * 1.4)
    o.append(f'<g transform="translate(0,{lift:.1f}) rotate({rot:.2f})">{g}</g>')
    # the talk
    um = clamp((t - T['me'] + 0.05) / 0.3)
    for k, (bx, by, tt) in enumerate(((-170, -250, 0.0), (10, -278, 0.25), (180, -236, 0.5))):
        ub = clamp((t - T['debate'] - tt) / 0.3)
        if ub <= 0:
            continue
        s = back_out(ub)
        jit = 3 * math.sin(t * 9 + k * 2)
        fill = ORANGE if um > 0.5 else CREAM
        sq = ''.join(f'<path d="M {-44 + 30 * j} 0 l 8 -10 l 8 10 l 8 -10" stroke="{INK}" stroke-width="5" fill="none"/>' for j in range(3))
        o.append(f'<g transform="translate({bx},{by + jit:.1f}) scale({s * (1 + 0.1 * bump(t, T["me"], 0.4)):.3f})">'
                 f'<rect x="-66" y="-36" width="132" height="72" rx="30" fill="{fill}"/>'
                 f'<path d="M {-10 + 20 * (k - 1)} 30 L {(k - 1) * 30} 64 L {14 + 20 * (k - 1)} 30 Z" fill="{fill}"/>{sq}</g>')
    return ''.join(o)


def illo_silver_window(t, T):
    """Dottin (coral, quiet): the Culebra Cut's stepped banks behind, a small dirt train crossing slowly on a terrace;
    in front, the SILVER pay window, a single silver coin sliding onto its counter. Nothing violent drawn."""
    o = []
    # the cut: stepped banks either side of a V
    for side in (-1, 1):
        for k in range(5):
            y0 = -300 + k * 46
            x_in = side * (40 + k * 46)
            pts = [(side * 330, y0), (x_in, y0), (x_in + side * 14, y0 + 46), (side * 330, y0 + 46)]
            o.append(poly(pts, CORAL_D if k % 2 == 0 else '#c4483f'))
    o.append(poly([(-40, -300), (40, -300), (270, -70), (-270, -70)], '#b13f37', 'opacity="0.0"'))
    o.append(f'<rect x="-330" y="-70" width="660" height="10" fill="{CORAL_DD}"/>')
    # the train on the third terrace (slow, looping, from the left)
    yt = -300 + 2 * 46 - 2
    xt = -300 + ((t * 34) % 760)
    tr = (f'<rect x="0" y="-30" width="56" height="30" fill="{INK}"/><rect x="40" y="-46" width="14" height="18" fill="{INK}"/>'
          f'<rect x="6" y="-44" width="26" height="16" fill="{INK}"/>')
    for c in range(4):
        tr += f'<rect x="{-74 - 70 * c}" y="-16" width="64" height="16" fill="{INK}"/><rect x="{-70 - 70 * c}" y="-26" width="56" height="10" fill="{CORAL_DD}"/>'
    for c in range(-4, 1):
        for w_ in (12, 44):
            o_x = 70 * c + w_ if c == 0 else -70 * (-c) + w_ - 64
            tr += f'<circle cx="{o_x}" cy="2" r="6" fill="{INK}"/>'
    o.append(f'<g transform="translate({xt:.1f},{yt}) scale(1.25)">{tr}</g>')
    puff = ((t * 0.5) % 1.0)
    o.append(f'<circle cx="{xt + 20 + 30 * puff:.1f}" cy="{yt - 56 - 50 * puff:.1f}" r="{10 + 18 * puff:.1f}" fill="{CREAM}" opacity="{0.45 * (1 - puff):.3f}"/>')
    # the pay booth
    o.append(f'<rect x="-230" y="-20" width="460" height="330" fill="{INK}"/>')
    o.append(f'<rect x="-230" y="-20" width="460" height="22" fill="#2a2724"/>')
    for k in range(9):
        o.append(f'<rect x="{-226 + k * 52}" y="10" width="4" height="300" fill="#24211e"/>')
    o.append(f'<rect x="-130" y="40" width="260" height="150" fill="#3a1d19"/>')
    o.append(f'<rect x="-130" y="40" width="260" height="150" fill="none" stroke="{CREAM}" stroke-width="6"/>')
    for k in range(1, 6):
        o.append(f'<rect x="{-130 + k * 43.3:.1f}" y="40" width="5" height="150" fill="{CREAM}" opacity="0.85"/>')
    o.append(f'<rect x="-150" y="186" width="300" height="20" fill="{CREAM}"/>')
    o.append(f'<rect x="-118" y="-4" width="236" height="44" rx="3" fill="{SILVER}"/>'
             f'<text x="0" y="31" font-family="Inter8" font-size="34" fill="{INK}" text-anchor="middle" letter-spacing="6">SILVER</text>')
    # the coin slides out under the bars, slowly
    uc = ease(clamp((t - T['coin']) / 1.6))
    if uc > 0:
        x = lerp(-40, 40, uc)
        o.append(f'<g transform="translate({x:.1f},176)"><ellipse cx="0" cy="0" rx="34" ry="10" fill="#8d908a"/>'
                 f'<ellipse cx="0" cy="-5" rx="34" ry="10" fill="{SILVER}"/><ellipse cx="0" cy="-5" rx="22" ry="5" fill="none" stroke="#8d908a" stroke-width="3"/></g>')
    return ''.join(o)


def illo_police(t, T):
    """TR 1904, the Corollary (teal): a whistle shrills on "flagrant", then a police badge stamps down on the Caribbean on
    "police", rings spreading out over the islands"""
    o = [carib(CREAM, INK, 4, shade=TEAL_D)]
    # whistle, top right
    uw = ease_out(clamp((t - T['whistle'] + 0.4) / 0.4))
    if uw > 0:
        shake = 6 * bump(t, T['whistle'], 0.9) * math.sin(t * 60)
        g = (f'<path d="M -70 -26 L 40 -26 A 40 40 0 1 1 40 54 A 40 40 0 0 1 2 14 L -70 14 Z" fill="{INK}"/>'
             f'<circle cx="40" cy="14" r="20" fill="{SILVER}"/><rect x="-70" y="-26" width="20" height="40" fill="#333"/>'
             f'<path d="M 80 14 Q 120 40 96 90" stroke="{INK}" stroke-width="5" fill="none"/>')
        o.append(f'<g transform="translate(170,{-250 + shake:.1f}) rotate(-14) scale({uw:.3f})">{g}</g>')
        bl = bump(t, T['whistle'], 1.0)
        if bl > 0:
            for k in range(3):
                a = math.radians(-160 + k * 22)
                r0, r1 = 110, 110 + 50 * bl
                o.append(f'<path d="M {100 + r0 * math.cos(a):.1f} {-250 + r0 * math.sin(a):.1f} L {100 + r1 * math.cos(a):.1f} '
                         f'{-250 + r1 * math.sin(a):.1f}" stroke="{INK}" stroke-width="7" stroke-linecap="round" opacity="{bl:.3f}"/>')
    # the badge
    ub = clamp((t - T['police'] + 0.2) / 0.3)
    if ub > 0:
        y = -40 - 260 * (1 - ease_out(ub, 2))
        s = 1 + 0.18 * bump(t, T['police'] + 0.1, 0.3)
        star = ' '.join(f'{(38 if k % 2 == 0 else 16) * math.cos(math.radians(-90 + 36 * k)):.1f},'
                        f'{-8 + (38 if k % 2 == 0 else 16) * math.sin(math.radians(-90 + 36 * k)):.1f}' for k in range(10))
        g = (f'<path d="M 0 -120 Q 50 -96 104 -104 Q 112 0 0 116 Q -112 0 -104 -104 Q -50 -96 0 -120 Z" fill="#0c0c0b" transform="translate(10,14)" opacity="0.35"/>'
             f'<path d="M 0 -120 Q 50 -96 104 -104 Q 112 0 0 116 Q -112 0 -104 -104 Q -50 -96 0 -120 Z" fill="{ORANGE}" stroke="{INK}" stroke-width="7"/>'
             f'<path d="M 0 -94 Q 40 -76 82 -82 Q 86 -4 0 88 Q -86 -4 -82 -82 Q -40 -76 0 -94 Z" fill="none" stroke="{INK}" stroke-width="3"/>'
             f'<polygon points="{star}" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="-62" y="36" width="124" height="38" rx="4" fill="{INK}"/>'
             f'<text x="0" y="66" font-family="Inter8" font-size="30" fill="{ORANGE}" text-anchor="middle">U.S.</text>')
        o.append(f'<g transform="translate(-30,{y:.1f}) scale({s:.3f})">{g}</g>')
        o.append(ripple(-30, 70, t, T['police'] + 0.05, INK, 230, 1.2, 6))
    return ''.join(o)


def illo_boa(t, T):
    """TR's boa constrictor (black): a flat snake, very round in the middle on "gorged"; a porcupine pops up on
    "porcupine" and turns its quills toward the snake on "wrong-end-to"; the snake's eye goes wide"""
    o = []
    ug = ease_out(clamp((t - T['gorged']) / 0.8))
    r = 34 + 96 * ug
    path = 'M -280 190 C -200 120 -150 230 -60 160 C 20 100 -20 20 60 10 C 140 0 150 -80 210 -110'
    # body (the bulge sits at the middle of the path)
    bx, by = -24, 110
    o.append(f'<path d="{path}" stroke="{TEAL_DD}" stroke-width="64" fill="none" stroke-linecap="round" transform="translate(6,10)" opacity="0.5"/>')
    o.append(f'<path d="{path}" stroke="{TEAL}" stroke-width="56" fill="none" stroke-linecap="round"/>')
    if r > 36:
        o.append(f'<ellipse cx="{bx}" cy="{by}" rx="{r * 1.18:.1f}" ry="{r:.1f}" fill="{TEAL}" transform="rotate(-30 {bx} {by})"/>')
        for k in range(5):
            a = -60 + k * 30
            px = bx + r * 0.6 * math.cos(math.radians(a))
            py = by + r * 0.55 * math.sin(math.radians(a)) * 0.9
            o.append(f'<path d="M {px - 12:.1f} {py:.1f} L {px:.1f} {py - 10:.1f} L {px + 12:.1f} {py:.1f} L {px:.1f} {py + 10:.1f} Z" fill="{TEAL_D}"/>')
    o.append(f'<path d="{path}" stroke="{TEAL_D}" stroke-width="14" fill="none" stroke-dasharray="16 30" stroke-linecap="round"/>')
    # head and eye (wide on wrong-end-to), tongue flicks
    uw = clamp((t - T['wrong'] - 0.2) / 0.25)
    eye = 9 + 7 * uw
    tong = bump((t * 0.8) % 2.0, 0.0, 0.5)
    o.append(f'<g transform="translate(222,-118) rotate(-24)"><ellipse cx="0" cy="0" rx="58" ry="38" fill="{TEAL}"/>'
             f'<circle cx="16" cy="-12" r="{eye + 6:.1f}" fill="{CREAM}"/><circle cx="{18 + 2 * uw:.1f}" cy="-12" r="{eye * 0.55:.1f}" fill="{INK}"/>'
             f'<path d="M 56 6 L {56 + 34 * tong:.1f} 6 l 10 -8 M {56 + 34 * tong:.1f} 6 l 10 8" stroke="{CORAL}" stroke-width="5" fill="none" opacity="{1 if tong > 0.05 else 0}"/></g>')
    if uw > 0:
        o.append(f'<path d="M 272 -190 q 10 18 0 26 q -10 -8 0 -26 Z" fill="{CREAM}" opacity="{uw:.3f}"/>')
    # the porcupine (pops in on "porcupine", flips on "wrong-end-to")
    up = clamp((t - T['porc'] + 0.1) / 0.35)
    if up > 0:
        fl = ease(clamp((t - T['wrong']) / 0.35))
        sx = lerp(1, -1, fl)
        qu = ''.join(f'<path d="M {-62 + 9 * k} {-22 + 0.4 * k} L {-128 + 11 * k + 6 * math.sin(k)} {-76 - 10 * math.cos(k * 0.9)}" '
                     f'stroke="{CREAM}" stroke-width="6" stroke-linecap="round"/>' for k in range(14))
        g = (qu + f'<ellipse cx="0" cy="0" rx="78" ry="46" fill="{CORAL_D}"/>'
             f'<ellipse cx="58" cy="10" rx="26" ry="20" fill="{CORAL}"/><circle cx="80" cy="6" r="6" fill="{INK}"/>'
             f'<circle cx="60" cy="0" r="5" fill="{INK}"/><rect x="-40" y="36" width="14" height="16" fill="{CORAL_DD}"/>'
             f'<rect x="20" y="36" width="14" height="16" fill="{CORAL_DD}"/>')
        o.append(f'<g transform="translate(170,186) scale({back_out(up) * 1.45:.3f}) scale({sx:.3f},1)">{g}</g>')
    return ''.join(o)


def illo_fleet(t, T):
    """TR 1913 (teal): a globe; a dashed orange route draws around it on "round the world"; below, a column of small white
    battleships slides across on "fleet", one after another, bobbing on the swell"""
    o = []
    # globe
    o.append(f'<circle cx="0" cy="-110" r="150" fill="{CREAM}" stroke="{INK}" stroke-width="6"/>')
    o.append(f'<path d="M -150 -110 Q 0 -60 150 -110 M -150 -110 Q 0 -160 150 -110" stroke="{TEAL_D}" stroke-width="2" fill="none"/>'
             f'<ellipse cx="0" cy="-110" rx="60" ry="150" stroke="{TEAL_D}" stroke-width="2" fill="none"/>')
    land = [(-98, -180), (-50, -200), (-30, -160), (-60, -120), (-40, -60), (-70, -20), (-96, -80), (-120, -130)]
    land2 = [(30, -200), (100, -190), (120, -140), (80, -110), (60, -60), (24, -90), (40, -150)]
    o.append(poly(land, TEAL) + poly(land2, TEAL))
    ur = ease(clamp((t - T['round']) / 1.4))
    o.append(drawn('M -170 -100 A 170 70 0 1 0 170 -100 A 170 70 0 1 0 -170 -100', ur, ORANGE, 8,
                   ''))
    if 0 < ur < 1:
        a = math.pi + 2 * math.pi * ur
        o.append(f'<circle cx="{170 * math.cos(a):.1f}" cy="{-100 - 70 * math.sin(a):.1f}" r="12" fill="{ORANGE}" stroke="{INK}" stroke-width="3"/>')
    # sea
    sea = 'M -300 150 ' + ' '.join(f'L {x} {150 + 6 * math.sin(x / 30 + t * 2):.1f}' for x in range(-300, 301, 20)) +         ' L 300 270 Q 300 300 270 300 L -270 300 Q -300 300 -300 270 Z'
    o.append(f'<path d="{sea}" fill="{TEAL_D}"/>')
    # ships
    for k in range(5):
        uk = clamp((t - T['fleet'] - 0.2 * k + 0.4) / 0.6)
        if uk <= 0:
            continue
        x = -250 + 112 * k + 30 * ease_out(uk) + 8 * (t - T['fleet'])
        y = 150 + 6 * math.sin(x / 30 + t * 2) - 6
        bob = 2.5 * math.sin(t * 2.2 + k)
        g = (f'<path d="M -40 0 L 40 0 L 30 16 L -34 16 Z" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="-22" y="-14" width="40" height="14" fill="{CREAM}" stroke="{INK}" stroke-width="3"/>'
             f'<rect x="-12" y="-30" width="9" height="16" fill="{ORANGE}" stroke="{INK}" stroke-width="2"/>'
             f'<rect x="4" y="-30" width="9" height="16" fill="{ORANGE}" stroke="{INK}" stroke-width="2"/>'
             f'<path d="M -30 -14 L -30 -40 M 24 -14 L 24 -36" stroke="{INK}" stroke-width="3"/>')
        o.append(f'<g transform="translate({x:.1f},{y + bob:.1f}) scale({1.35 * ease_out(uk):.3f})">{g}</g>')
    return ''.join(o)


def illo_dollars_bullets(t, T):
    """Taft 1912 (orange): two slots and a swap arrow on "substituting"; coins drop into a stack on "dollars"; a bullet
    pops up on "bullets" and an ink cross strikes it out"""
    o = []
    us = ease(clamp((t - T['sub'] + 0.2) / 0.6))
    o.append(drawn('M -150 -150 Q 0 -260 150 -150', us, INK, 9))
    o.append(drawn('M 150 -110 Q 0 -10 -150 -110', clamp(us * 1.2 - 0.2), INK, 9))
    if us > 0.9:
        o.append(f'<path d="M 132 -176 L 160 -146 L 120 -138" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
                 f'<path d="M -132 -84 L -160 -114 L -120 -122" fill="none" stroke="{INK}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>')
    o.append(f'<ellipse cx="-150" cy="232" rx="120" ry="20" fill="{ORANGE_D}"/><ellipse cx="150" cy="232" rx="100" ry="18" fill="{ORANGE_D}"/>')
    # coins
    for k in range(7):
        uk = clamp((t - T['dollars'] - 0.11 * k + 0.1) / 0.28)
        if uk <= 0:
            continue
        y = 210 - 30 * k - 320 * (1 - ease_out(uk, 2))
        o.append(f'<g transform="translate({-150 + (3 if k % 2 else -3)},{y:.1f})"><rect x="-90" y="-4" width="180" height="26" fill="#bfb7a6"/>'
                 f'<ellipse cx="0" cy="22" rx="90" ry="16" fill="#bfb7a6" stroke="{INK}" stroke-width="4"/>'
                 f'<rect x="-90" y="-4" width="180" height="26" fill="#d8d0bf"/>'
                 f'<path d="M -90 -4 L -90 22 M 90 -4 L 90 22" stroke="{INK}" stroke-width="4"/>'
                 f'<ellipse cx="0" cy="-4" rx="90" ry="16" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
                 + (f'<text x="0" y="8" font-family="Inter8" font-size="30" fill="{INK}" text-anchor="middle">$</text>' if k == 6 else '') + '</g>')
    # the bullet
    ub = clamp((t - T['bullets'] + 0.1) / 0.3)
    if ub > 0:
        s = back_out(ub)
        g = (f'<path d="M -46 60 L -46 -60 Q -46 -150 0 -190 Q 46 -150 46 -60 L 46 60 Z" fill="#7a7468"/>'
             f'<path d="M -46 -60 Q -46 -150 0 -190 Q 46 -150 46 -60 Z" fill="#9b948a" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-52" y="-60" width="104" height="270" rx="6" fill="#d9b56a" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-58" y="190" width="116" height="22" rx="4" fill="#c49a4a" stroke="{INK}" stroke-width="6"/>'
             f'<rect x="-34" y="-50" width="12" height="230" fill="{CREAM}" opacity="0.5"/>')
        o.append(f'<g transform="translate(150,{20 + 30 * (1 - ub):.1f}) scale({0.8 * s:.3f})">{g}</g>')
        ux = clamp((t - T['bullets'] - 0.45) / 0.3)
        if ux > 0:
            o.append(drawn('M 70 -110 L 230 170', ux, INK, 18) + drawn('M 230 -110 L 70 170', clamp(ux * 1.6 - 0.6), INK, 18))
    return ''.join(o)


def illo_foot(t, T):
    """Wilson 1913 (teal): a border between two countries; a boot hovers over the line and pulls back on "never again";
    a one-foot ruler slides along the border on "foot"; a flag pin waiting on the far side lifts away on "conquest\""""
    o = []
    # lands
    o.append(f'<path d="M -300 62 L 0 40 L 0 280 L -270 280 Q -300 280 -300 250 Z" fill="{CREAM}"/>'
             f'<path d="M 0 40 L 300 66 L 300 250 Q 300 280 270 280 L 0 280 Z" fill="{CORAL}"/>')
    o.append(f'<path d="M 0 40 L 0 280" stroke="{INK}" stroke-width="7" stroke-dasharray="22 14"/>')
    o.append(f'<text x="-170" y="250" font-family="Plex" font-size="32" fill="{INK}" text-anchor="middle">U.S.</text>'
             f'<text x="170" y="250" font-family="Plex" font-size="32" fill="{INK}" text-anchor="middle">NEIGHBOR</text>')
    # the boot: hovers over the line, lifts back on "never"
    un = ease(clamp((t - T['never']) / 0.6))
    hov = 8 * math.sin(t * 2.4) * (1 - un)
    bx, by = lerp(-20, -190, un), lerp(-60, -230, un) + hov
    rot = lerp(8, -12, un)
    boot = (f'<path d="M -40 -150 L 30 -150 L 30 -20 L 110 -6 Q 130 0 130 24 L 130 36 L -40 36 Z" fill="{INK}"/>'
            f'<rect x="-40" y="28" width="170" height="10" fill="{CREAM}" opacity="0.7"/>'
            f'<rect x="-44" y="-156" width="78" height="18" fill="#2b2b2b"/>')
    o.append(f'<g transform="translate({bx:.1f},{by:.1f}) rotate({rot:.2f})">{boot}</g>')
    # the ruler
    ur = ease_out(clamp((t - T['foot']) / 0.5))
    if ur > 0:
        x0 = lerp(400, -120, ur)
        ticks = ''.join(f'<rect x="{k * 20}" y="0" width="3" height="{26 if k % 4 == 0 else 14}" fill="{INK}"/>' for k in range(1, 12))
        o.append(f'<g transform="translate({x0:.1f},96) rotate(-2)"><rect x="0" y="0" width="240" height="56" rx="4" fill="{ORANGE}" '
                 f'stroke="{INK}" stroke-width="5"/>{ticks}<text x="120" y="46" font-family="Inter8" font-size="30" fill="{INK}" '
                 f'text-anchor="middle">1 FOOT</text></g>')
    # the flag pin on the far side, lifts away on "conquest"
    uc = ease(clamp((t - T['conquest']) / 0.7))
    if uc < 1:
        y = 160 - 300 * uc
        w = math.sin(t * 4)
        o.append(f'<g transform="translate(200,{y:.1f})" opacity="{1 - clamp((uc - 0.6) / 0.4):.3f}"><rect x="-3" y="-120" width="6" height="120" fill="{INK}"/>'
                 f'<path d="M 3 -120 L 80 {-108 + 4 * w:.1f} L 3 -86 Z" fill="{CREAM}" stroke="{INK}" stroke-width="4"/>'
                 f'<circle cx="0" cy="0" r="9" fill="{INK}"/></g>')
    return ''.join(o)


def illo_hillside(t, T):
    """Péralte 1919 (coral, quiet): layered hills, mist and birds; a lone small figure on the far ridge; a folded letter
    settles in front on the first line, opens and its lines write on through the second, and on the third the rows of
    signatures fill in under it (more than a hundred signed with him) and his own name is signed last"""
    o = []
    o.append(f'<path d="M -330 -60 Q -200 -170 -80 -110 Q 40 -50 140 -150 Q 240 -230 330 -150 L 330 330 L -330 330 Z" fill="#ff8a7e"/>')
    # mist band 1
    for k in range(3):
        x = -400 + ((t * 14 + k * 300) % 900)
        o.append(f'<ellipse cx="{x:.1f}" cy="{-90 + 30 * k}" rx="160" ry="16" fill="{CREAM}" opacity="0.22"/>')
    o.append(f'<path d="M -330 20 Q -220 -60 -100 -20 Q 20 20 120 -60 Q 200 -110 330 -70 L 330 330 L -330 330 Z" fill="{CORAL_D}"/>')
    # the figure on the ridge (anonymous silhouette)
    fx, fy = 150, -66
    o.append(f'<g transform="translate({fx},{fy})"><circle cx="0" cy="-58" r="10" fill="{INK}"/>'
             f'<path d="M -9 -46 L 9 -46 L 12 -12 L 6 -12 L 5 14 L 1 14 L 0 -8 L -1 14 L -5 14 L -6 -12 L -12 -12 Z" fill="{INK}"/>'
             f'<rect x="-16" y="-70" width="32" height="5" fill="{INK}"/><rect x="-8" y="-78" width="16" height="10" fill="{INK}"/>'
             f'<path d="M 12 -40 L 26 -4" stroke="{INK}" stroke-width="3"/></g>')
    o.append(f'<path d="M -330 120 Q -180 40 -40 90 Q 100 140 330 60 L 330 330 L -330 330 Z" fill="{CORAL_DD}"/>')
    for k in range(2):
        x = -420 + ((t * 22 + k * 450) % 900)
        o.append(f'<ellipse cx="{x:.1f}" cy="{70 + 50 * k}" rx="200" ry="18" fill="{CREAM}" opacity="0.18"/>')
    for k in range(3):                         # birds
        x = -260 + ((t * 26 + k * 70) % 600)
        y = -230 + 18 * k + 6 * math.sin(t * 1.5 + k)
        f = 6 * math.sin(t * 7 + k)
        o.append(f'<path d="M {x - 14:.1f} {y + f:.1f} Q {x - 6:.1f} {y - 4:.1f} {x:.1f} {y:.1f} Q {x + 6:.1f} {y - 4:.1f} {x + 14:.1f} {y + f:.1f}" '
                 f'stroke="{INK}" stroke-width="3" fill="none"/>')
    # the letter
    ul = ease_out(clamp((t - T['p1']) / 0.9))
    if ul > 0:
        uo = ease(clamp((t - T['p2'] + 0.3) / 0.8))
        hgt = lerp(150, 300, uo)
        y = 10 + 60 * (1 - ul)
        g = f'<rect x="8" y="10" width="260" height="{hgt:.1f}" fill="#000" opacity="0.25"/>'
        g += f'<rect x="0" y="0" width="260" height="{hgt:.1f}" fill="{CREAM}"/>'
        if uo < 0.98:
            g += f'<path d="M 0 {hgt * 0.5:.1f} L 260 {hgt * 0.5:.1f}" stroke="#cfc6b4" stroke-width="3"/>'
        g += f'<text x="20" y="34" font-family="Plex" font-size="20" fill="{INK}" opacity="{uo:.3f}">1919</text>'
        # lines of writing (through p2 and p3)
        n_lines = 8
        for k in range(n_lines):
            uk = clamp((t - T['p2'] - 0.45 * k) / 0.5) if k < 4 else clamp((t - T['p3'] - 0.5 * (k - 4)) / 0.5)
            if uk > 0 and uo > 0.5:
                wl = 210 if k % 3 else 170
                g += f'<rect x="22" y="{50 + 18 * k}" width="{wl * uk:.1f}" height="6" fill="#6b6357"/>'
        # signatures: rows of small marks, then his
        us = clamp((t - T['p3sig']) / 3.0)
        if us > 0 and uo > 0.9:
            nmax = int(48 * us)
            for k in range(nmax):
                r_, c_ = divmod(k, 8)
                x = 22 + c_ * 29
                yy = 210 + r_ * 14
                g += f'<path d="M {x} {yy} q 5 -7 10 0 t 10 0" stroke="#3a3631" stroke-width="2" fill="none"/>'
            usig = clamp((t - T['p3end'] + 0.4) / 0.8)
            if usig > 0:
                g += (f'<text x="250" y="{hgt - 14:.1f}" font-family="Pen" font-size="40" fill="{INK}" text-anchor="end" '
                      f'opacity="{usig:.3f}">M. Peralte</text>')
        o.append(f'<g transform="translate(-280,{y:.1f}) rotate(-4)" opacity="{min(1, ul * 1.4):.3f}">{g}</g>')
    return ''.join(o)


def illo_register(t, T):
    """Butler 1935 (black): a cash register; a Marine helmet drops onto it on "muscle"; its keys go down and the
    window counts up on "Big Business", "Wall Street", "bankers"; the drawer opens and coins drop in; on "racketeer"
    the bell rings and the window flashes $$$$"""
    o = []
    # register body
    o.append(f'<path d="M -230 40 L 230 40 L 260 260 L -260 260 Z" fill="{CREAM}"/>')
    o.append(f'<path d="M -170 -110 L 170 -110 L 210 40 L -210 40 Z" fill="#e6dccb"/>')
    o.append(f'<rect x="-120" y="-200" width="240" height="96" rx="8" fill="{INK}"/>')
    hits = [T['biz'], T['wall'], T['bank']]
    n = sum(1 for h in hits if t >= h)
    racket = t >= T['racket']
    disp = '$$$$' if racket else ('$' * n if n else '0.00')
    flash = racket and (int((t - T['racket']) * 6) % 2 == 0) and t - T['racket'] < 1.2
    o.append(f'<text x="0" y="-132" font-family="Inter8" font-size="56" fill="{CREAM if flash else ORANGE}" text-anchor="middle">{disp}</text>')
    # keys: 3 rows of 5, the hit keys go down
    for r_ in range(3):
        for c_ in range(5):
            idx = r_ * 5 + c_
            down = 0
            for hi, h in enumerate(hits):
                if idx == [2, 6, 12][hi]:
                    down = 8 * bump(t, h - 0.05, 0.35)
            if racket and idx == 14:
                down = 8 * bump(t, T['racket'] - 0.05, 0.35)
            x = -150 + c_ * 66 + r_ * 8
            y = -80 + r_ * 38 + down
            col = ORANGE if idx in (2, 6, 12, 14) else '#3a3833'
            o.append(f'<rect x="{x}" y="{y:.1f}" width="50" height="26" rx="6" fill="{col}" stroke="{INK}" stroke-width="3"/>')
    # drawer: opens on bankers
    ud = ease_out(clamp((t - T['bank'] - 0.1) / 0.4))
    dy = 70 * ud
    o.append(f'<rect x="-200" y="{150 + dy:.1f}" width="400" height="80" fill="#d8ccb6" stroke="{INK}" stroke-width="4"/>'
             f'<rect x="-30" y="{180 + dy:.1f}" width="60" height="12" rx="6" fill="{INK}"/>')
    o.append(f'<path d="M -230 40 L 230 40 L 260 260 L -260 260 Z" fill="none" stroke="{INK}" stroke-width="5"/>')
    # coins falling into the drawer
    if ud > 0:
        for k in range(6):
            uk = clamp((t - T['bank'] - 0.25 - 0.14 * k) / 0.4)
            if uk <= 0:
                continue
            x = -120 + 48 * k
            y = lerp(-260, 175 + dy - 6 * (k % 2), ease_out(uk, 2))
            o.append(f'<ellipse cx="{x}" cy="{y:.1f}" rx="22" ry="{8 + 14 * (1 - uk):.1f}" fill="{ORANGE}" stroke="{INK}" stroke-width="3"/>')
    # bell on racketeer
    if racket:
        bl = bump(t, T['racket'], 0.8)
        for k in range(4):
            a = math.radians(-150 + k * 40)
            r0, r1 = 150, 150 + 60 * bl
            o.append(f'<path d="M {r0 * math.cos(a):.1f} {-150 + r0 * math.sin(a):.1f} L {r1 * math.cos(a):.1f} {-150 + r1 * math.sin(a):.1f}" '
                     f'stroke="{ORANGE}" stroke-width="8" stroke-linecap="round" opacity="{bl:.3f}"/>')
    # the helmet (M1917 style dish) drops onto the register top on "muscle"
    uh = clamp((t - T['muscle'] + 0.1) / 0.35)
    if uh > 0:
        y = -232 - 320 * (1 - ease_out(uh, 2))
        sq = 1 - 0.1 * bump(t, T['muscle'] + 0.2, 0.25)
        g = (f'<ellipse cx="0" cy="0" rx="150" ry="26" fill="#55604a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M -88 -4 Q -86 -92 0 -96 Q 86 -92 88 -4 Z" fill="#6b7a5a" stroke="{INK}" stroke-width="5"/>'
             f'<path d="M -50 -60 Q 0 -80 50 -60" stroke="#8c9b78" stroke-width="7" fill="none" stroke-linecap="round"/>')
        o.append(f'<g transform="translate(0,{y:.1f}) scale(1,{sq:.3f})">{g}</g>')
    return ''.join(o)


# ================================================================ layout
def clean(w):
    return w.replace('"', '').replace('“', '').replace('”', '')


def wrap(words, size, width):
    sp = text_w(' ', size)
    lines, cur, cw = [], [], 0
    for i, w in enumerate(words):
        ww = text_w(clean(w), size)
        if cur and cw + sp + ww > width:
            lines.append(cur)
            cur, cw = [], 0
        cur.append((i, clean(w), ww))
        cw += (sp if len(cur) > 1 else 0) + ww
    lines.append(cur)
    return lines, sp


def fit_size(word_lists, width, max_lines, s0=100, smin=64, max_h=520):
    for size in range(s0, smin - 1, -2):
        nl = sum(len(wrap(ws, size, width)[0]) for ws in word_lists)
        if nl <= max_lines and nl * size * LH <= max_h:
            return size
    return smin


def block(words, keys, size, x0, width):
    lines, sp = wrap(words, size, width)
    kn = [norm(k) for k in keys]
    out = []
    for li, ln in enumerate(lines):
        x = x0
        for i, w, ww in ln:
            out.append((w, x, li, norm(words[i]) in kn, ww))
            x += ww + sp
    return out, len(lines)


def find_portrait(names):
    for n in names or []:
        p = os.path.join(PORTRAITS, f'{n}_ht.png')       # pv4_cut halftones (Dec 7); the duotones are unused
        if os.path.exists(p):
            return p
    return None


# ================================================================ build one card
def timeline(c):
    """word times for every part, the post line, audio segments, and the card length; nothing typed by hand"""
    ch = c['ch']
    Wd = Words4(f'ch{ch:02d}')
    ws = Wd.w
    i0, _ = find(ws, c['lead'][0])
    t_first = ws[i0]['s']
    a = t_first - LEAD
    _, i1 = find(ws, c['lead'][1], t_first)
    nar_end = ws[i1]['e'] - a
    cw = chap_wav(f'ch{ch:02d}')
    segs = []                                  # (wav, src_a, src_b, at)
    est = [Wd.estimated]
    parts = []
    if c.get('quote'):                         # narrator reads the quote (Taft)
        q0, q1 = find(ws, c['quote']['text'], t_first)
        words = c['quote']['text'].split()
        idx = list(range(q0, q1 + 1))
        if len(idx) != len(words):
            idx = (idx + idx[-1:] * len(words))[:len(words)]
        parts.append(dict(c['quote'], words=words, wt=[ws[k]['s'] - a for k in idx], we=[ws[k]['e'] - a for k in idx]))
        last = parts[0]['we'][-1]
        post_after = ws[q1]['s']
        post_off = 0.0
        nar_b = None
    else:
        tv = nar_end + VOICE_PAD
        for p in c['parts']:
            tws, twav, test = load_take(p['voice'], p['text'])
            est.append(test)
            s0 = tws[0]['s']
            words = p['text'].split()
            wt = [tv + w['s'] - s0 for w in tws]
            we = [tv + w['e'] - s0 for w in tws]
            parts.append(dict(p, words=words, wt=wt, we=we, est=test))
            if twav:
                segs.append((twav, max(0.0, s0 - 0.08), tws[-1]['e'] + 0.2, tv - 0.08 if s0 >= 0.08 else tv - s0))
            tv = we[-1] + p.get('gap', GAP)
        last = parts[-1]['we'][-1]
        post_after = ws[i1]['s']
        nar_b = a + nar_end + 0.25
    post = None
    if c.get('post'):
        j0, j1 = find(ws, c['post']['text'], post_after)
        if not c.get('quote'):
            post_off = (last + POST_GAP) - (ws[j0]['s'] - a)
        pw = c['post']['text'].split()
        idx = list(range(j0, j1 + 1))
        if len(idx) != len(pw):
            idx = (idx + idx[-1:] * len(pw))[:len(pw)]
        post = dict(c['post'], words=pw, wt=[ws[k]['s'] - a + post_off for k in idx], we=[ws[k]['e'] - a + post_off for k in idx])
        if cw and not c.get('quote'):
            segs.append((cw, ws[j0]['s'] - 0.1, ws[j1]['e'] + 0.25, ws[j0]['s'] - 0.1 - a + post_off))
        last = max(last, post['we'][-1])
    if cw:
        b = nar_b if nar_b is not None else a + last + 0.25
        segs.insert(0, (cw, a, b, 0.0))
    hold = c.get('hold', 0.5 if not c.get('quote') else 0.4)
    natural = last + hold
    qtext = ' '.join(' '.join(p['words']) for p in parts)
    need = parts[0]['wt'][0] + read_time(qtext)
    if post:
        need = max(need, post['wt'][0] + read_time(post['text']))
    dur = max(natural, need)
    t_name = (ws[find(ws, c['name_at'], t_first)[0]]['s'] - a) if c.get('name_at') else LEAD + 0.05
    return dict(a=a, parts=parts, post=post, segs=segs, dur=dur, natural=natural, overrun=dur - natural, t_name=t_name,
                nar_end=nar_end, estimated=any(est), nar_est=Wd.estimated, take_est=any(est[1:]), chapter_wav=cw)


def build(key, c):
    F = FIELDS[c['field']]
    fg, acc, tape, mark = F['fg'], F['acc'], F['tape'], F['mark']
    quiet = c.get('quiet', False)
    tl = timeline(c)
    parts, post, dur, t_name = tl['parts'], tl['post'], tl['dur'], tl['t_name']
    multi = len(parts) > 1
    T = c['events'](lambda pi, k: parts[pi]['wt'][k],
                    lambda pi, w, n=0: [parts[pi]['wt'][i] for i, x in enumerate(parts[pi]['words']) if norm(x) == norm(w)][n],
                    tl)
    t_tuck = max(t_name + 0.9, parts[0]['wt'][0] - 0.55)

    # ---- text layout
    width = TW
    if multi:
        size = c.get('size', 70)
    else:
        size = fit_size([parts[0]['words']], width, 6 if not c.get('quote') else 5, max_h=430 if post else 520)
    lh = size * LH
    blocks = [block(p['words'], p.get('keys', []), size, TX, width) for p in parts]
    if not multi:
        nl = blocks[0][1]
        hgt = nl * lh + (110 if post else 0)
        y_top = max(230 + 1.22 * size, 600 - hgt / 2)
        y_q = y_top + size * 0.8
        y_post = y_q + (nl - 1) * lh + 104
    ps = 52

    S = Stage(f'q_{key}', dur, bg=F['bg'])
    S.defs.append(SHADOW.format(b=10, dx=8, dy=14, a=0.45))
    S.defs.append('<clipPath id="illoclip" clipPathUnits="userSpaceOnUse"><rect x="-340" y="-370" width="680" height="720" rx="24"/></clipPath>')
    S.static.append(f'<image href="{S.img(field_png(F["bg"], "q4_" + c["field"]))}" width="{W}" height="{H}"/>')
    S.dyn('NAME')
    S.dyn('QUOTE')
    S.dyn('ILLO', f'transform="translate({c.get("ix", IX)},{c.get("iy", IY)}) scale({c.get("is_", IS)})" clip-path="url(#illoclip)"')
    # ---- the cutout (agent D's duotone) or a neutral placeholder
    pth = find_portrait(c.get('portrait'))
    cut_dh = 0
    if c.get('portrait'):
        if pth:
            from PIL import Image
            im = Image.open(pth)
            cw_, ch_ = im.size
            dw = 250
            cut_dh = dw * ch_ / cw_
            if cut_dh > 330:
                dw *= 330 / cut_dh
                cut_dh = 330
            S.static.append(f'<g id="CUT" opacity="0"><image href="{S.img(pth)}" x="{-dw / 2:.1f}" y="{-cut_dh / 2:.1f}" width="{dw:.1f}" '
                            f'height="{cut_dh:.1f}" filter="url(#dshadow)"/></g>')
        else:
            cut_dh = 280
            ini = ''.join(w[0] for w in c['name'].replace('.', '').split() if w[0].isalpha())[:2]
            S.static.append(f'<g id="CUT" opacity="0"><rect x="-105" y="-140" width="210" height="280" rx="14" fill="{fg}" opacity="0.10"/>'
                            f'<rect x="-105" y="-140" width="210" height="280" rx="14" fill="none" stroke="{fg}" stroke-width="3" '
                            f'stroke-dasharray="12 9" opacity="0.4"/><circle cx="0" cy="-34" r="50" fill="{fg}" opacity="0.14"/>'
                            f'<path d="M -80 120 Q -80 30 0 30 Q 80 30 80 120 Z" fill="{fg}" opacity="0.14"/>'
                            f'<text x="0" y="-16" font-family="Inter8" font-size="48" fill="{fg}" opacity="0.5" text-anchor="middle">{esc(ini)}</text>'
                            f'<text x="0" y="118" font-family="Plex" font-size="20" fill="{fg}" opacity="0.5" text-anchor="middle">PORTRAIT</text></g>')
    S.dyn('LAB')

    def word_svg(w, x, y, iskey, ww, t0, t, last, pop):
        fade = 0.3 if quiet else 0.16
        u = clamp((t - t0 + 0.05) / fade)
        if u <= 0:
            return ''
        e = ease_out(u)
        q = ''
        col = fg
        sc = 1.0
        if iskey:
            if last:
                ww = text_w(clean(w[:-1] + '.' if w.endswith(',') else w) + '”', size)
            ub = ease_out(clamp((t - t0 - 0.02) / 0.3))
            if tape:
                q += (f'<rect x="{x - 10:.1f}" y="{y - size * 0.80:.1f}" width="{(ww + 20) * ub:.1f}" height="{size * 1.0:.1f}" '
                      f'rx="4" fill="{INK}"/>')
                col = acc if ub > 0.35 else fg
                if ub <= 0.35:
                    col = fg
            else:
                q += f'<rect x="{x:.1f}" y="{y + size * 0.14:.1f}" width="{ww * ub:.1f}" height="{size * 0.09:.1f}" fill="{acc}"/>'
                col = acc
            if pop:
                sc = 1 + 0.12 * math.sin(math.pi * clamp((t - t0 + 0.05) / 0.3))
        word = esc(w)
        if last:
            word = esc(w[:-1] + '.' if w.endswith(',') else w) + '”'
        tr = '' if sc == 1.0 else (f' transform="translate({x + ww / 2:.1f},{y - size * 0.35:.1f}) scale({sc:.3f}) '
                                   f'translate({-(x + ww / 2):.1f},{-(y - size * 0.35):.1f})"')
        return (q + f'<text x="{x:.1f}" y="{y + 22 * (1 - e):.1f}" font-family="Inter8" font-size="{size}" fill="{col}" '
                f'opacity="{e:.3f}"{tr}>{word}</text>')

    def frame(t):
        fr = {'h': {}, 't': {}, 'o': {}}
        z = 1 + 0.025 * t / dur
        fr['t']['CAM'] = f'translate({W / 2},{H / 2}) scale({z:.5f}) translate({-W / 2},{-H / 2})'
        ut = ease_out(clamp((t - 0.05) / 0.35))
        tw = text_w(c['tab'], 28, 'Plex') + 36
        lab = (f'<g transform="translate({TX},{60 - 70 * (1 - ut):.1f})"><rect width="{tw:.0f}" height="46" rx="4" fill="{F["tab_bg"]}"/>'
               f'<text x="18" y="32" font-family="Plex" font-size="28" fill="{F["tab_fg"]}" font-weight="700">{esc(c["tab"])}</text></g>')
        uc = clamp((t - t_name - 0.4) / 0.4)
        if uc > 0:
            lab += (f'<text x="{TX}" y="1036" font-family="Plex" font-size="24" fill="{fg}" opacity="{0.75 * uc:.3f}">'
                    f'{esc(c["credit"])}</text>')
        fr['h']['LAB'] = lab
        un = ease_out(clamp((t - t_name + 0.1) / 0.35))
        uu = ease(clamp((t - t_tuck) / 0.45))
        if un > 0:
            x, y = TX, lerp(560, 170, uu)
            sc = lerp(1.0, 0.42, uu)
            sub_op = un * (1 - clamp(uu / 0.5))
            ns = 120 if text_w(c['name'], 120) < 1000 else int(120 * 1000 / text_w(c['name'], 120))
            g = (f'<text x="0" y="0" font-family="Inter8" font-size="{ns}" fill="{fg}">{esc(c["name"])}</text>'
                 f'<rect x="2" y="30" width="{110 * un:.0f}" height="10" fill="{mark}"/>'
                 f'<text x="4" y="96" font-family="Plex" font-size="40" fill="{fg}" opacity="{sub_op:.3f}">{esc(c["sub"])}</text>')
            fr['h']['NAME'] = f'<g transform="translate({x},{y + 30 * (1 - un):.1f}) scale({sc:.4f})" opacity="{un:.3f}">{g}</g>'
        else:
            fr['h']['NAME'] = ''
        q = ''
        if not multi:
            p = parts[0]
            bl, nl = blocks[0]
            if t >= p['wt'][0] - 0.1:
                uq = ease_out(clamp((t - p['wt'][0] + 0.08) / 0.2))
                q += (f'<text x="{TX - 12}" y="{y_q - size * 0.92:.1f}" font-family="Inter8" font-size="{int(size * 1.5)}" '
                      f'fill="{mark}" opacity="{uq:.3f}">“</text>')
            for k, (w, x, li, iskey, ww) in enumerate(bl):
                q += word_svg(w, x, y_q + li * lh, iskey, ww, p['wt'][k], t, k == len(bl) - 1, not quiet)
        else:
            # the letter's lines, one at a time: each builds centred; when the next one starts, the old one rises and fades
            for k, p in enumerate(parts):
                if t < p['wt'][0] - 0.3:
                    continue
                nxt = parts[k + 1]['wt'][0] if k + 1 < len(parts) else 1e9
                uo = ease(clamp((t - nxt + 0.45) / 0.45))
                if uo >= 1:
                    continue
                bl, nl = blocks[k]
                y1 = max(230 + 1.22 * size, 600 - nl * lh / 2) + size * 0.8 - 70 * uo
                q += f'<g opacity="{1 - uo:.3f}">'
                uq = ease_out(clamp((t - p['wt'][0] + 0.08) / 0.2))
                q += (f'<text x="{TX - 12}" y="{y1 - size * 0.92:.1f}" font-family="Inter8" font-size="{int(size * 1.5)}" '
                      f'fill="{mark}" opacity="{uq:.3f}">“</text>')
                for i, (w, x, li, iskey, ww) in enumerate(bl):
                    q += word_svg(w, x, y1 + li * lh, iskey, ww, p['wt'][i], t, i == len(bl) - 1, False)
                q += '</g>'
        if post:
            pbl, _ = block(post['words'], post.get('keys', []), ps, TX, width)
            for k, (w, x, li, iskey, ww) in enumerate(pbl):
                u = clamp((t - post['wt'][k] + 0.05) / 0.16)
                if u <= 0:
                    continue
                e = ease_out(u)
                col = fg
                if iskey:
                    if tape:
                        q += f'<rect x="{x - 6:.1f}" y="{y_post + li * ps * 1.2 - ps * 0.8:.1f}" width="{ww + 12:.1f}" height="{ps:.1f}" rx="3" fill="{INK}" opacity="{e:.3f}"/>'
                    col = acc
                fam = 'Inter'
                q += (f'<text x="{x:.1f}" y="{y_post + li * ps * 1.2 + 12 * (1 - e):.1f}" font-family="{fam}" font-size="{ps}" '
                      f'fill="{col}" opacity="{e * (1.0 if iskey else 0.9):.3f}">{esc(w)}</text>')
        fr['h']['QUOTE'] = q
        ui = ease_out(clamp(t / 0.5))
        fr['h']['ILLO'] = f'<g transform="translate(0,{40 * (1 - ui):.1f})" opacity="{ui:.3f}">{c["illo"](t, T)}</g>'
        if c.get('portrait'):
            ud = clamp((t - t_name + 0.15) / 0.4)
            y = 46 + cut_dh / 2 - 60 * (1 - ease_out(ud)) + 3 * math.sin(t * 1.3)
            rot = -3 + 4 * (1 - ease_out(ud))
            fr['t']['CUT'] = f'translate({1730},{y:.1f}) rotate({rot:.2f}) scale({lerp(1.08, 1.0, ease_out(ud)):.3f})'
            fr['o']['CUT'] = f'{ease_out(ud):.3f}'
        return fr

    S.write(frame)
    return S, tl, pth


def mix_audio(out, segs, dur, room=False):
    """lay the narration and take segments (wav, src_a, src_b, at) over silence; room tone (very low brown noise) for
    the cards that get no music"""
    ins, flt, labels = [], [], []
    for k, (wv, sa, sb, at) in enumerate(segs, 1):
        ins += ['-i', wv]
        d = max(0.05, sb - sa)
        flt.append(f'[{k}:a]atrim=start={sa:.3f}:end={sb:.3f},asetpts=PTS-STARTPTS,aresample=48000,'
                   f'aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.12):.3f}:d=0.12,'
                   f'adelay={int(max(0, at) * 1000)}:all=1[s{k}]')
        labels.append(f'[s{k}]')
    n = len(segs)
    src = [f'anullsrc=r=48000:cl=stereo,atrim=duration={dur:.3f}[z]']
    if room:
        src.append(f'anoisesrc=color=brown:amplitude=0.02:r=48000:d={dur:.3f},lowpass=f=900,highpass=f=60,volume=-34dB,'
                   f'aformat=channel_layouts=stereo[rt]')
        labels.append('[rt]')
    fl = ';'.join(src + flt) + ';[z]' + ''.join(labels) + f'amix=inputs={1 + len(labels)}:normalize=0:duration=first[a]'
    tmp = out[:-4] + '_mix.mp4'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out] + ins + ['-filter_complex', fl, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', f'{dur:.3f}', tmp], check=True)
    os.replace(tmp, out)


def render(key, c, test=None):
    S, tl, pth = build(key, c)
    parts = tl['parts']
    q0, qe = parts[0]['wt'][0], parts[-1]['we'][-1]
    if test:
        stills = test
        lines = open(os.path.join(S.dir, 'frames.ndjson')).read().splitlines()
        sel = [lines[min(len(lines) - 1, int(round(ts * FPS)))] for ts in stills]
        open(os.path.join(S.dir, 'frames.ndjson'), 'w').write('\n'.join(sel) + '\n')
        S.nf = len(sel)
        fdir = S.frames(1)
        outs = []
        for i, ts in enumerate(stills):
            p = os.path.join(TSTILLS, f'q_{key}_{ts:05.2f}.png')
            os.replace(os.path.join(fdir, f'{i:04d}.png'), p)
            outs.append(p)
        return outs, tl, pth
    out = os.path.join(OUTQ, f'q_{key}.mp4')
    S.render(out, audio=None, chunks=4)
    mix_audio(out, tl['segs'], tl['dur'], room=c.get('room', False) and '--roomtone' in sys.argv)
    shutil.rmtree(os.path.join(S.dir, 'f'), ignore_errors=True)
    return out, tl, pth
