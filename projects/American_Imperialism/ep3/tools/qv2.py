"""qv2: Ep 3 roll-out v2 of the kinetic quote (qcard2's approved pilot look) for all 12 quote pieces (Twain excluded).

Narrator quotes (principle, carnegie, gompers, tillman, open_letter) time each word to the chapter narration; testimony
cards (conley, hearing, riley, mcdonald, waller, bell, wu) keep v1's structure: a short narration lead from the chapter
WAV (qcard.CARDS anchors `start`/`lead`/`voice_after`), then Ellis's recorded takes (public/audio/vNN_*.wav +
.words.json), words placed one at a time on the take's own word times, the takes mixed under the clip.
Testimony: quiet deep fields, slow restrained illustrations, nothing violent drawn (paper, ink, seals, rulers, doors).

Fit: narrator cards end at max(last quote word + 0.4, slot end - 0.05), never past slot end + 0.4; testimony cards end
HOLD s after the take's last word.

  python -X utf8 qv2.py conley wu                 render (-> C:/15minhistory_renders/ep3/renders/2d/v2/qc_<key>/qc_<key>.mp4)
  python -X utf8 qv2.py conley --test 2 5         stills only (-> ep3/build/v2/quotes/_stills/)
"""
import os, sys, json, math, re, subprocess, time, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pv2_svg
pv2_svg.BUILD = os.path.join(pv2_svg.EP3, 'build', 'v2', 'quotes')
os.makedirs(pv2_svg.BUILD, exist_ok=True)
from pv2_svg import Stage, W, H, FPS, clamp, ease, ease_out, back_out, lerp, esc, text_w, SHADOW, field_png, no_d, EP3
import pv2_cut
from qcard2 import Words, norm, illo_ledger, illo_gate

AUDIO = os.path.join(EP3, 'public', 'audio')
OUTROOT = no_d('C:/15minhistory_renders/ep3/renders/2d/v2')
BUILDQ = pv2_svg.BUILD
TSTILLS = os.path.join(BUILDQ, '_stills')
os.makedirs(TSTILLS, exist_ok=True)
LOG = os.path.join(EP3, 'build', 'v2', 'quotes_log.txt')
CREAM, INK, ACCENT = '#F4EFE6', '#111111', '#FF9F1C'
ACC_Q = '#E8A04E'                 # the testimony accent: the orange, a touch quieter
TEAL, CORAL_D, CHINA = '#2FE0C4', '#d4514a', '#5D7FD6'
VOICE_PAD, GAP = 0.35, 0.55


def arc_pts(A, B, sag, n=600):
    xs = [lerp(A[0], B[0], i / n) for i in range(n + 1)]
    ys = [lerp(A[1], B[1], i / n) + sag * math.sin(math.pi * i / n) for i in range(n + 1)]
    cl = [0.0]
    for j in range(1, n + 1):
        cl.append(cl[-1] + math.hypot(xs[j] - xs[j - 1], ys[j] - ys[j - 1]))
    return xs, ys, cl


def at_len(xs, ys, cl, s):
    """point and angle at arc length s (binary search + interpolation)"""
    lo, hi = 0, len(cl) - 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        if cl[m] < s:
            lo = m
        else:
            hi = m
    f = (s - cl[lo]) / max(1e-6, cl[hi] - cl[lo])
    x, y = lerp(xs[lo], xs[hi], f), lerp(ys[lo], ys[hi], f)
    return x, y, math.degrees(math.atan2(ys[hi] - ys[lo], xs[hi] - xs[lo]))


# ================================================================ illustrations (600 x 600 box centred on 0,0)
def illo_flag_chain(t, T):
    """the League: the flag waves; on "consent of the governed" it shrinks away and a chain takes its place. v2: the links
    are spaced evenly by arc length and sized to the pitch, face and side links alternating end to end (no bunching)."""
    u = ease(clamp((t - T['morph']) / T['morph_d']))
    o = ['<rect x="-212" y="-262" width="14" height="560" rx="4" fill="#e9dfcc"/>'
         '<rect x="-206" y="-262" width="8" height="560" rx="3" fill="#cdbf9f"/>'
         '<circle cx="-205" cy="-272" r="15" fill="#FF9F1C"/><circle cx="-209" cy="-276" r="6" fill="#ffc567"/>'
         '<rect x="-240" y="290" width="70" height="16" rx="4" fill="#e9dfcc"/>']
    s = 1 - 0.92 * u
    op = 1 - clamp((u - 0.55) / 0.35)
    if op > 0.01:
        fw, fh, x0, y0, amp = 400, 250, -198, -250, 16
        g = []
        for k in range(13):
            ya, yb = y0 + k * fh / 13, y0 + (k + 1) * fh / 13
            top, bot = [], []
            for j in range(21):
                x = x0 + fw * j / 20
                d = amp * math.sin(2 * math.pi * (j / 20 * 1.1) - t * 3.2) * (j / 20)
                top.append(f'{x:.1f},{ya + d:.1f}')
                bot.append(f'{x:.1f},{yb + d + 0.6:.1f}')
            g.append(f'<polygon points="{" ".join(top + bot[::-1])}" fill="{CORAL_D if k % 2 == 0 else CREAM}"/>')
        cw, ch = fw * 0.42, fh * 7 / 13
        pts = []
        for j in range(9):
            x = x0 + cw * j / 8
            d = amp * math.sin(2 * math.pi * (cw * j / 8 / fw * 1.1) - t * 3.2) * (cw * j / 8 / fw)
            pts.append((x, y0 + d))
        poly = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' ' + ' '.join(f'{x:.1f},{y + ch:.1f}' for x, y in pts[::-1])
        g.append(f'<polygon points="{poly}" fill="#2b3a6e"/>')
        for r in range(4):
            for c in range(5):
                x = x0 + 18 + c * (cw - 36) / 4
                d = amp * math.sin(2 * math.pi * ((x - x0) / fw * 1.1) - t * 3.2) * ((x - x0) / fw)
                g.append(f'<circle cx="{x:.1f}" cy="{y0 + 20 + r * (ch - 40) / 3 + d:.1f}" r="6" fill="{CREAM}"/>')
        o.append(f'<g transform="translate({x0},{y0}) scale({s:.4f}) translate({-x0},{-y0})" opacity="{op:.3f}">{"".join(g)}</g>')
    A, B = (-196, -238), (196, 228)
    xs, ys, cl = arc_pts(A, B, 110)
    L = cl[-1]
    pitch = 46.0
    N = int(L // pitch)
    pitch = L / N
    lw = pitch * 1.42                       # a link's outer length: neighbours overlap by their end loops (interlocked)
    for i in range(N):
        ui = clamp((u - 0.15 - 0.62 * i / N) / 0.16)
        if ui <= 0:
            continue
        x, y, ang = at_len(xs, ys, cl, (i + 0.5) * pitch)
        sc = back_out(ui, 1.8)
        if i % 2 == 0:
            link = (f'<rect x="{-lw / 2:.1f}" y="-17" width="{lw:.1f}" height="34" rx="17" fill="none" stroke="#2a2a28" stroke-width="14"/>'
                    f'<rect x="{-lw / 2:.1f}" y="-17" width="{lw:.1f}" height="34" rx="17" fill="none" stroke="#d6d9d4" stroke-width="8"/>')
        else:
            link = (f'<rect x="{-lw / 2:.1f}" y="-7" width="{lw:.1f}" height="14" rx="7" fill="#2a2a28"/>'
                    f'<rect x="{-lw / 2 + 4:.1f}" y="-3.5" width="{lw - 8:.1f}" height="7" rx="3.5" fill="#aeb3ad"/>')
        o.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({sc:.3f})">{link}</g>')
    ur = clamp((u - 0.82) / 0.15)
    if ur > 0:
        o.append(f'<g transform="translate({B[0] + 26},{B[1] + 14}) scale({back_out(ur):.3f})"><rect x="-8" y="0" width="16" height="70" fill="#2a2a28"/>'
                 f'<circle r="28" fill="none" stroke="#2a2a28" stroke-width="15"/><circle r="28" fill="none" stroke="#d6d9d4" stroke-width="8"/></g>')
    return ''.join(o)


def _sheet(w, h, rot=0, fill='#e7dfcc', x=0, y=0):
    return (f'<g transform="translate({x},{y}) rotate({rot})"><rect x="{-w / 2 + 8}" y="{-h / 2 + 12}" width="{w}" height="{h}" fill="#000" opacity="0.28"/>'
            f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" fill="{fill}"/>')


def _lines(x0, y0, n, step, widths, u_list, col='#3a3631', h=7, op=1.0):
    o = ''
    for k in range(n):
        u = u_list[k] if k < len(u_list) else 1
        if u <= 0:
            continue
        o += f'<rect x="{x0}" y="{y0 + k * step}" width="{widths[k % len(widths)] * u:.1f}" height="{h}" rx="3" fill="{col}" opacity="{op:.3f}"/>'
    return o


W8 = [300, 340, 280, 330, 250, 320, 290, 200]


def illo_conley(t, T):
    """a letter home on ruled paper: the lines write themselves slowly; on "trenches" a trench line is drawn in ink
    across the sheet (an empty ruled zigzag, nothing in it); on "full" the writing fades back"""
    o = [_sheet(440, 520, -2.5)]
    for k in range(11):
        o.append(f'<line x1="-190" y1="{-190 + k * 40}" x2="190" y2="{-190 + k * 40}" stroke="#a9b8bf" stroke-width="2"/>')
    o.append('<line x1="-160" y1="-240" x2="-160" y2="250" stroke="#d99c94" stroke-width="2"/>')
    fade = 1 - 0.6 * ease(clamp((t - T['full']) / 1.6))
    uw = [clamp((t - 0.2 - k * 0.35) / 0.7) for k in range(6)]
    for k in range(6):
        u = uw[k]
        if u <= 0:
            continue
        y = -200 + k * 40
        w = W8[k] * 0.98
        d = ' '.join(f'{-150 + j * w / 40:.1f},{y + 4 * math.sin(j * 1.7 + k):.1f}' for j in range(int(41 * u)))
        if d.count(',') > 1:
            o.append(f'<polyline points="{d}" fill="none" stroke="#2b3550" stroke-width="4" stroke-linejoin="round" opacity="{fade:.3f}"/>')
    ut = ease_out(clamp((t - T['trench']) / 1.4), 2)
    if ut > 0:
        zz = 'M -170 120 L -120 120 L -100 150 L -40 150 L -20 120 L 30 120 L 50 150 L 110 150 L 130 120 L 175 120'
        o.append(f'<path d="{zz}" pathLength="1" stroke="#1d1d1b" stroke-width="9" fill="none" stroke-linejoin="round" '
                 f'stroke-dasharray="1 1" stroke-dashoffset="{1 - ut:.4f}"/>')
        o.append(f'<path d="{zz}" pathLength="1" transform="translate(0,22)" stroke="#6d6a63" stroke-width="3" fill="none" '
                 f'stroke-dasharray="1 1" stroke-dashoffset="{1 - ut:.4f}"/>')
    o.append('<circle cx="-100" cy="212" r="38" fill="none" stroke="#7a6f86" stroke-width="3" opacity="0.8"/>'
             '<text x="-100" y="208" font-family="Plex" font-size="15" fill="#7a6f86" text-anchor="middle">KANSAS</text>'
             '<text x="-100" y="228" font-family="Plex" font-size="15" fill="#7a6f86" text-anchor="middle">1899</text>')
    o.append('</g>')
    return ''.join(o)


def illo_hearing(t, T):
    """the printed record: two speaker tabs at its edge, the speaking one slides out and lights; each turn adds a few
    set lines to the page"""
    turn = T['turn'](t)
    o = []
    for i, (lab, y) in enumerate((('RAWLINS', -130), ('HUGHES', 10))):
        on = T['on'](t, 'R' if i == 0 else 'H')
        x = -360 - 26 * on
        o.append(f'<rect x="{x:.1f}" y="{y}" width="150" height="62" rx="6" fill="{ACC_Q if on > 0.5 else "#5b6170"}" opacity="{0.6 + 0.4 * on:.3f}"/>'
                 f'<text x="{x + 16:.1f}" y="{y + 40}" font-family="Plex" font-size="24" font-weight="700" fill="{INK if on > 0.5 else "#d8d4ca"}">{lab}</text>')
    o.append(_sheet(420, 540, 0, '#e8e0cc'))
    o.append('<text x="0" y="-228" font-family="Plex" font-size="15" fill="#5a544a" text-anchor="middle">AFFAIRS IN THE PHILIPPINE ISLANDS.</text>'
             '<text x="170" y="-228" font-family="Plex" font-size="15" fill="#5a544a" text-anchor="end"></text>'
             '<rect x="-180" y="-214" width="360" height="2" fill="#8a8273"/>')
    o.append(_lines(-180, -190, 4, 30, [360, 340, 350, 220], [1] * 4, '#b9b1a0', 6))
    rows = [(-50, 3), (60, 2), (130, 3), (230, 2)]
    for k, (y0, n) in enumerate(rows):
        u0 = T['tstart'][k]
        us = [clamp((t - u0 - j * 0.4) / 0.6) for j in range(n)]
        col = '#2f3a5a' if k % 2 == 0 else '#5a2f2a'
        o.append(_lines(-180, y0, n, 28, [350, 330, 200][:n], us, col, 8))
    o.append('<text x="0" y="262" font-family="Plex" font-size="15" fill="#5a544a" text-anchor="middle">559</text></g>')
    return ''.join(o)


def illo_riley(t, T):
    """his letter as printed: set lines; from "tank of water" a red censor bar slides across each line in turn (the
    words withheld, nothing drawn)"""
    o = [_sheet(440, 520, 2.0, '#e6dece')]
    o.append('<text x="-180" y="-212" font-family="Plex" font-size="16" fill="#6b6357">LETTER, NOV. 25, 1900</text>'
             '<rect x="-180" y="-200" width="360" height="2" fill="#9a907f"/>')
    n = 10
    o.append(_lines(-180, -176, n, 38, [360, 330, 350, 300, 360, 340, 280, 350, 320, 200], [1] * n, '#4a443c', 9))
    for k in range(4):
        u = ease_out(clamp((t - T['bar'] - k * 0.45) / 0.7))
        if u > 0:
            w = [360, 300, 340, 280][k]
            o.append(f'<rect x="-186" y="{-176 + (3 + k) * 38 - 9}" width="{(w + 12) * u:.1f}" height="27" fill="#8e2f2b"/>')
    o.append('</g>')
    return ''.join(o)


def illo_oath(t, T):
    """a sworn statement: the card, its ribbon seal; SWORN is stamped on "did", a gavel taps once on "sir" """
    o = [_sheet(470, 360, -1.5, '#e8e0cc', 0, -40)]
    o.append('<text x="0" y="-122" font-family="Abril" font-size="34" fill="#2c2a26" text-anchor="middle">SWORN TESTIMONY</text>'
             '<rect x="-190" y="-108" width="380" height="2" fill="#8a8273"/>')
    o.append(_lines(-190, -80, 5, 30, [380, 350, 370, 300, 180], [1] * 5, '#8f877a', 7))
    o.append('<g transform="translate(-160,90)"><polygon points="-14,0 -30,60 -8,48 0,66 8,48 30,60 14,0" fill="#7a2a28"/>'
             '<circle r="36" fill="#b08a3e"/><circle r="27" fill="none" stroke="#7e6128" stroke-width="3"/></g>')
    us = clamp((t - T['did'] + 0.05) / 0.22)
    if us > 0:
        sc = lerp(1.5, 1.0, ease_out(us, 2))
        o.append(f'<g transform="translate(70,40) rotate(-8) scale({sc:.3f})" opacity="{0.9 * us:.3f}"><rect x="-120" y="-44" width="240" height="88" rx="8" '
                 f'fill="none" stroke="#a8463e" stroke-width="7"/><text x="0" y="22" font-family="Abril" font-size="62" fill="#a8463e" '
                 f'text-anchor="middle">SWORN</text></g>')
    o.append('</g>')
    # the gavel and its block
    ug = t - T['sir']
    if ug < -0.25:
        ang = -38
    elif ug < 0:
        ang = lerp(-38, 0, ease(clamp((ug + 0.25) / 0.25)) ** 2)
    else:
        ang = -10 * math.exp(-ug * 6) * abs(math.sin(ug * 14))
    o.append('<rect x="70" y="250" width="200" height="34" rx="6" fill="#5a3b22"/><rect x="90" y="236" width="160" height="18" rx="5" fill="#7a5532"/>')
    o.append(f'<g transform="translate(290,228) rotate({ang:.2f})"><rect x="-150" y="-8" width="150" height="16" rx="6" fill="#8a6038"/>'
             f'<rect x="-210" y="-34" width="74" height="60" rx="10" fill="#6d4628"/><rect x="-216" y="-30" width="10" height="52" rx="3" fill="#b08a3e"/>'
             f'<rect x="-140" y="-30" width="10" height="52" rx="3" fill="#b08a3e"/></g>')
    return ''.join(o)


def illo_white_flag(t, T):
    """O'Brien (v6): the printed record, his testimony set line by line; a small white flag on a thin pole in front of it,
    stirring gently. On "white flag" it lifts and catches the light; on "shot down" it stops stirring and sinks slowly
    behind the sheet's edge. Nothing violent drawn."""
    o = [_sheet(440, 520, -1.5, '#e8e0cc', 20, -20)]
    o.append('<text x="-160" y="-238" font-family="Plex" font-size="16" fill="#6b6357">SENATE COMMITTEE, MAY 19, 1902</text>'
             '<text x="200" y="-238" font-family="Plex" font-size="16" fill="#6b6357" text-anchor="end">2550</text>'
             '<rect x="-160" y="-226" width="360" height="2" fill="#9a907f"/>')
    n = 11
    us = [clamp((t - 0.3 - k * 0.55) / 0.6) for k in range(n)]
    o.append(_lines(-160, -200, n, 36, [360, 330, 350, 300, 360, 340, 280, 350, 320, 300, 180], us, '#4a443c', 9))
    o.append('</g>')
    up = ease_out(clamp((t - T['flag'] + 0.2) / 0.8))
    dn = ease(clamp((t - T['down']) / 2.2))
    stir = (1 - ease(clamp((t - T['down']) / 0.8)))
    h = 250 + 50 * up - 230 * dn                      # pole height above the base
    x0, yb = -262, 290
    yt = yb - h
    fw, fh = 120, 74
    pts = []
    for j in range(13):
        u = j / 12
        wv = stir * 7 * math.sin(t * 3.1 - u * 5.2) * u
        pts.append((x0 + fw * u, yt + wv + 6 * u * dn))
    top = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    bot = ' '.join(f'{x:.1f},{y + fh - 4 * (1 - stir) * (x - x0) / fw:.1f}' for x, y in reversed(pts))
    col = '#f4f1ea' if up > 0.5 and dn < 0.5 else '#d9d4c8'
    o.append(f'<g opacity="{1 - 0.35 * dn:.3f}"><rect x="{x0 - 5}" y="{yt - 8:.1f}" width="7" height="{h + 8:.1f}" rx="3" fill="#6d5a44"/>'
             f'<polygon points="{top} {bot}" fill="{col}" stroke="#bdb6a8" stroke-width="2"/></g>')
    # the base: a strip of the card's field colour, so the sinking flag goes behind the edge
    o.append(f'<rect x="{x0 - 60}" y="{yb}" width="220" height="120" fill="{T["field"]}"/>')
    return ''.join(o)


def illo_ruler(t, T):
    """an age ruler, 0 to 20 years: on "ten years" a pin drops at 10 and the span from 10 up shades in"""
    ui = ease_out(clamp((t - 0.3) / 0.8))
    o = [f'<g transform="translate({-60 * (1 - ui):.1f},0)" opacity="{ui:.3f}">']
    o.append('<text x="-270" y="-90" font-family="Plex" font-size="28" fill="#d8d4ca">AGE, IN YEARS</text>')
    o.append('<rect x="-280" y="-50" width="560" height="110" rx="6" fill="#e6dcc4"/>')
    us = ease(clamp((t - T['ten'] - 0.25) / 1.2))
    if us > 0:
        o.append(f'<rect x="0" y="-50" width="{270 * us:.1f}" height="110" fill="#7a2f2a" opacity="0.85"/>')
        o.append(f'<path d="M {270 * us:.1f} -50 l 26 55 l -26 55" fill="#7a2f2a" opacity="{0.85 * clamp(us * 3 - 2):.3f}"/>')
    for yr in range(21):
        x = -250 + yr * 25
        hgt = 34 if yr % 5 == 0 else 18
        o.append(f'<rect x="{x - 1.5}" y="-50" width="3" height="{hgt}" fill="#2a2620"/>')
        if yr % 5 == 0:
            o.append(f'<text x="{x}" y="108" font-family="Inter8" font-size="34" fill="#e6dcc4" text-anchor="middle">{yr}</text>')
    up = clamp((t - T['ten'] + 0.1) / 0.3)
    if up > 0:
        y = -170 * (1 - ease_out(up, 2))
        o.append(f'<g transform="translate(0,{y:.1f})"><path d="M -18 -110 L 18 -110 L 0 -60 Z" fill="{ACC_Q}"/>'
                 f'<text x="0" y="-126" font-family="Inter8" font-size="34" fill="{ACC_Q}" text-anchor="middle">10</text></g>')
    o.append('</g>')
    return ''.join(o)


def illo_columns(t, T):
    """Batangas as a square of dots: NEUTRAL is struck out, the dots part into FRIEND and ENEMY with nothing between"""
    o = ['<rect x="-270" y="-250" width="540" height="500" rx="8" fill="none" stroke="#8f96a3" stroke-width="3"/>'
         '<text x="-255" y="-264" font-family="Plex" font-size="22" fill="#8f96a3">BATANGAS, DEC. 1901</text>']
    heads = [(-170, 'FRIEND', '#4fae9c'), (0, 'NEUTRAL', '#9aa0aa'), (170, 'ENEMY', '#c0564c')]
    for x, s, col in heads:
        o.append(f'<text x="{x}" y="-205" font-family="Inter8" font-size="30" fill="{col}" text-anchor="middle">{s}</text>')
    uk = ease_out(clamp((t - T['neutral']) / 0.6))
    if uk > 0:
        w = text_w('NEUTRAL', 30)
        o.append(f'<rect x="{-w / 2 - 6:.1f}" y="-218" width="{(w + 12) * uk:.1f}" height="6" fill="#d8d4ca"/>')
    rng = [(c, r) for r in range(6) for c in range(5)]
    for k, (c, r) in enumerate(rng):
        x0, y0 = -80 + c * 40, -130 + r * 52
        side = 'L' if (k * 7) % 10 < 5 else 'R'
        idx = sum(1 for j in range(k) if ((j * 7) % 10 < 5) == (side == 'L'))
        tx = (-205 if side == 'L' else 135) + (idx % 3) * 35
        ty = -140 + (idx // 3) * 60
        t0 = T['friend'] if side == 'L' else T['enemy']
        u = ease(clamp((t - t0 - 0.03 * idx) / 0.9))
        col = '#e6e0d2' if u < 0.5 else ('#4fae9c' if side == 'L' else '#c0564c')
        o.append(f'<circle cx="{lerp(x0, tx, u):.1f}" cy="{lerp(y0, ty, u):.1f}" r="12" fill="{col}"/>')
    return ''.join(o)


def _door(x, label, lab_col, leaf_col, k, glow):
    """a door frame at x (centre), leaf hinged on its left edge; k = 1 shut, ~0.1 wide open"""
    o = (f'<text x="{x}" y="-218" font-family="Inter8" font-size="28" fill="{lab_col}" text-anchor="middle">{label}</text>'
         f'<rect x="{x - 105}" y="-190" width="210" height="350" fill="#0d1220"/>')
    if glow > 0:
        o += (f'<rect x="{x - 95}" y="-180" width="190" height="340" fill="#ffd27a" opacity="{0.8 * glow:.3f}"/>'
              f'<polygon points="{x - 95},160 {x + 95},160 {x + 150},240 {x - 150},240" fill="#ffd27a" opacity="{0.3 * glow:.3f}"/>')
    o += f'<rect x="{x - 115}" y="-200" width="230" height="12" fill="#cfc6b3"/><rect x="{x - 115}" y="-200" width="12" height="362" fill="#cfc6b3"/>' \
         f'<rect x="{x + 103}" y="-200" width="12" height="362" fill="#cfc6b3"/>'
    o += (f'<g transform="translate({x - 103},0) scale({k:.3f},1)"><rect x="0" y="-188" width="206" height="348" fill="{leaf_col}"/>'
          f'<rect x="18" y="-168" width="170" height="130" fill="none" stroke="#000" stroke-opacity="0.25" stroke-width="5"/>'
          f'<rect x="18" y="-14" width="170" height="150" fill="none" stroke="#000" stroke-opacity="0.25" stroke-width="5"/>'
          f'<circle cx="182" cy="-20" r="9" fill="#e8d9a8"/></g>')
    return o


def illo_doors(t, T):
    """Wu: China's door swings wide open (teal) on "wide open"; America's door slams shut (porcelain blue) on "slammed" """
    uo = ease(clamp((t - T['open']) / 0.9))
    us = clamp((t - T['slam']) / 0.22)
    ks = lerp(0.15, 1.0, us ** 2)
    sh = 0.0
    if us >= 1:
        dt = t - T['slam'] - 0.22
        sh = 6 * math.exp(-dt * 9) * math.sin(dt * 60)
    o = [_door(-150, 'CHINA', '#4fd1bd', '#1f8f80', lerp(1.0, 0.12, uo), uo)]
    o.append(f'<g transform="translate({sh:.2f},0)">' + _door(150, 'U.S.', '#8aa4e6', CHINA, ks, 1 - us) + '</g>')
    if 0 < t - T['slam'] < 0.9 and us >= 1:
        f = clamp((t - T['slam'] - 0.22) / 0.6)
        for k in (-1, 1):
            o.append(f'<path d="M {150 + k * 125} {-60 - 40 * f:.1f} l {k * 30} -20 M {150 + k * 125} 0 l {k * 36} 0 M {150 + k * 125} {60 + 40 * f:.1f} l {k * 30} 20" '
                     f'stroke="#cfd8f2" stroke-width="5" stroke-linecap="round" opacity="{1 - f:.3f}"/>')
    o.append('<rect x="-290" y="160" width="580" height="8" fill="#3a4258"/>')
    return ''.join(o)


def illo_boom(t, T):
    """Tillman: a citizenship certificate; the count 10,000,000 runs on "ten millions"; a striped boom barrier swings down
    across it on "races" """
    o = [_sheet(500, 340, -1.5, '#ece4d2', 0, -60)]
    o.append('<rect x="-232" y="-152" width="464" height="304" fill="none" stroke="#7a6a4a" stroke-width="3"/>'
             '<rect x="-224" y="-144" width="448" height="288" fill="none" stroke="#7a6a4a" stroke-width="1.5"/>'
             '<text x="0" y="-86" font-family="Abril" font-size="46" fill="#2c2a26" text-anchor="middle">CITIZENSHIP</text>'
             '<text x="0" y="-52" font-family="Plex" font-size="18" fill="#5a544a" text-anchor="middle">OF THE UNITED STATES</text>')
    o.append(_lines(-180, -20, 4, 30, [360, 330, 350, 200], [1] * 4, '#9a917f', 6))
    o.append('<circle cx="160" cy="100" r="40" fill="#b08a3e"/><circle cx="160" cy="100" r="30" fill="none" stroke="#7e6128" stroke-width="3"/></g>')
    uc = clamp((t - T['ten']) / 1.0)
    if uc > 0:
        v = int(round(10_000_000 * ease_out(uc, 2), -4))
        o.append(f'<text x="0" y="235" font-family="Inter8" font-size="64" fill="{CREAM}" text-anchor="middle" opacity="{min(1, uc * 4):.3f}">{v:,}</text>')
    ub = ease_out(clamp((t - T['races']) / 0.6), 2)
    ang = lerp(-82, 0, ub) + (3 * math.exp(-(t - T['races'] - 0.6) * 7) * math.sin((t - T['races'] - 0.6) * 30) if ub >= 1 else 0)
    o.append('<rect x="-298" y="-90" width="36" height="200" rx="4" fill="#2a2620"/>')
    seg = ''.join(f'<rect x="{k * 60}" y="-15" width="60" height="30" fill="{"#d4514a" if k % 2 == 0 else CREAM}"/>' for k in range(9))
    o.append(f'<g transform="translate(-280,-70) rotate({ang:.2f})">{seg}<rect x="0" y="-15" width="540" height="30" fill="none" stroke="#2a2620" stroke-width="3"/></g>')
    o.append('<circle cx="-280" cy="-70" r="16" fill="#2a2620"/>')
    return ''.join(o)


def illo_letter_home(t, T):
    """the open letter: the envelope to the President lands; a dashed line reaches across the world to the islands; on
    "home" the small house beside it lights"""
    ue = clamp((t - T['pres'] + 0.15) / 0.45)
    o = []
    # the islands far off (top right) and the house at home (top left)
    o.append('<g transform="translate(205,-215)" opacity="0.9"><path d="M -40 10 q 15 -26 40 -14 q 16 10 2 22 q -22 10 -42 -8 z" fill="#3f8f7f"/>'
             '<path d="M 18 -30 q 14 -10 24 2 q -4 14 -24 -2 z" fill="#3f8f7f"/><path d="M 30 26 q 10 -8 20 2 q -8 10 -20 -2 z" fill="#3f8f7f"/></g>')
    uh = ease(clamp((t - T['home']) / 0.5))
    o.append(f'<g transform="translate(-200,-200)"><path d="M -60 0 L 0 -50 L 60 0 Z" fill="#5a5f73"/><rect x="-48" y="0" width="96" height="70" fill="#5a5f73"/>'
             f'<rect x="-14" y="22" width="28" height="48" fill="{ACCENT}" opacity="{0.15 + 0.85 * uh:.3f}"/>'
             f'<rect x="20" y="14" width="20" height="20" fill="{ACCENT}" opacity="{0.15 + 0.85 * uh:.3f}"/>'
             f'<circle cx="0" cy="40" r="{60 * uh:.1f}" fill="{ACCENT}" opacity="{0.18 * uh:.3f}"/></g>')
    ua = ease_out(clamp((t - T['reach']) / 1.4), 2)
    if ua > 0:
        n = max(2, int(80 * ua))
        pts = []
        for i in range(n + 1):
            s = ua * i / n
            x = (1 - s) ** 2 * -40 + 2 * (1 - s) * s * 60 + s * s * 175
            y = (1 - s) ** 2 * -10 + 2 * (1 - s) * s * -330 + s * s * -225
            pts.append(f'{x:.1f},{y:.1f}')
        o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{CREAM}" stroke-width="6" stroke-dasharray="18 12" opacity="0.85"/>')
    if ue > 0:
        y = 80 - 140 * (1 - ease_out(ue, 2))
        o.append(f'<g transform="translate(0,{y:.1f}) rotate({-3 + 4 * (1 - ue):.2f})" opacity="{min(1, ue * 2):.3f}">'
                 f'<rect x="-226" y="-136" width="460" height="280" fill="#000" opacity="0.28"/>'
                 f'<rect x="-234" y="-146" width="460" height="280" fill="#e9e1cf"/>'
                 f'<path d="M -234 -146 L -4 20 L 226 -146" fill="none" stroke="#b3a88f" stroke-width="3"/>'
                 f'<rect x="150" y="-130" width="60" height="70" fill="#a8463e"/><rect x="156" y="-124" width="48" height="58" fill="none" stroke="#e9e1cf" stroke-width="2"/>'
                 f'<text x="-40" y="60" font-family="Plex" font-size="24" fill="#2c2a26" font-weight="700">TO THE PRESIDENT</text>'
                 f'<text x="-40" y="92" font-family="Plex" font-size="20" fill="#2c2a26">WASHINGTON, D.C.</text>'
                 f'<text x="-210" y="112" font-family="Plex" font-size="15" fill="#6b6357">BOSTON, OCT. 3, 1899</text></g>')
    return ''.join(o)


# ================================================================ the cards
S6, S8, S11, S15 = 'ch06_the_anti_imperialists', 'ch08_the_war_nobody_named', 'ch11_the_howling_wilderness', 'ch15_back_to_the_question'
CARDS = {
    'principle': dict(stem=S6, start="The League's statement", slot_end='Andrew Carnegie, the steel',
                      quote='governments derive their just powers from the consent of the governed.',
                      keys=['consent', 'governed.'], field='#0f6b5e', tab='PRINCIPLE',
                      name='ANTI-IMPERIALIST LEAGUE', name_at="League's statement", sub='PLATFORM, 1899 · QUOTING 1776',
                      cut=None, illo=illo_flag_chain,
                      events=lambda N, NE, P: dict(morph=N('consent') - 0.1, morph_d=NE('governed') - N('consent') + 0.5),
                      credit='ANTI-IMPERIALIST LEAGUE PLATFORM, CHICAGO, 1899 · QUOTING THE DECLARATION OF INDEPENDENCE'),
    'carnegie': dict(stem=S6, start='Andrew Carnegie, the steel', slot_end='Mark Twain proposed',
                     quote='Trade does not follow the flag,', keys=['not', 'follow'], field='#1b1a17', tab='MONEY',
                     name='ANDREW CARNEGIE', name_at='Andrew Carnegie', sub='STEEL MILLIONAIRE', cut='carnegie', illo=illo_ledger,
                     events=lambda N, NE, P: dict(cost=N('cost more'), earn=N('earn'), flag=N('flag', 4)),
                     credit='CARNEGIE, NORTH AMERICAN REVIEW, AUG. 1898 · PORTRAIT: F. B. JOHNSTON, 1905 (LOC)'),
    'gompers': dict(stem=S6, start='The labor leader', slot_end='Senator Ben Tillman',
                    quote='swarm into the United States and engulf our people and our civilization.',
                    keys=['swarm', 'engulf'], field='#8c3a31', tab='JOBS',
                    name='SAMUEL GOMPERS', name_at='Samuel Gompers', sub='LABOR LEADER, AFL', cut='gompers', illo=illo_gate,
                    events=lambda N, NE, P: dict(shut=N('swarm into') - 0.1, shut_d=NE('United States') - N('swarm into') + 0.3,
                                                 lock=N('civilization') + 0.1),
                    credit='GOMPERS, "IMPERIALISM: ITS DANGERS AND WRONGS," SPEECH, 1898 · PORTRAIT c. 1911 (LOC)'),
    'tillman': dict(stem=S6, start='Senator Ben Tillman', slot_end='Black Americans saw',
                    quote='to incorporate into our citizenship ten millions more of different or of differing races.',
                    keys=['citizenship', 'differing'], field='#4a3018', tab='RACE',
                    name='SEN. BEN TILLMAN', name_at='Ben Tillman', sub='SOUTH CAROLINA · SENATE, FEB. 7, 1899', cut='tillman',
                    illo=illo_boom,
                    post=dict(text='Translation: he didn’t want Filipinos to become Americans.', col=TEAL, keys=[]),
                    events=lambda N, NE, P: dict(ten=N('ten millions'), races=N('races')),
                    credit='SEN. BEN TILLMAN, SENATE SPEECH, FEB. 7, 1899 · PORTRAIT: G. V. BUCK, c. 1905 (LOC)'),
    'open_letter': dict(stem=S6, start='Black Americans saw', slot_end="The anti-imperialists' best",
                        quote='for the liberation of alien islanders', keys=['liberation', 'alien'], field='#232c52', tab='HOME',
                        name='BLACK CITIZENS OF BOSTON', name_at='Black Americans saw', sub='OPEN LETTER TO McKINLEY, OCT. 3, 1899',
                        cut=None, illo=illo_letter_home,
                        post=dict(text='…couldn’t stop lynchings at home.', col=CREAM, keys=['home.']),
                        events=lambda N, NE, P: dict(pres=N('President McKinley'), reach=N('reach across'), home=N('home')),
                        credit='COLORED NATIONAL LEAGUE OF BOSTON, OPEN LETTER TO PRESIDENT McKINLEY, OCT. 3, 1899'),
    # ---------------- testimony: Ellis's takes, quiet fields
    'conley': dict(stem=S8, start='about the trenches', lead=0.6, voice_after='about the trenches', field='#1d262e', tab='LETTER',
                   parts=[dict(voice='v01_conley', text='They are lying everywhere. The trenches are full of them.', keys=['everywhere.'])],
                   name='THEODORE CONLEY', name_at='about the trenches', sub='KANSAS VOLUNTEER, LETTER HOME, 1899', cut=None,
                   illo=illo_conley, events=lambda N, NE, P: dict(trench=P[0][5] - 0.1, full=P[0][7]),
                   credit='THEODORE CONLEY, KANSAS VOLUNTEER, LETTER, 1899 · READ ALOUD · FROM “SOLDIERS’ LETTERS” (1899)'),
    'hearing': dict(stem=S8, start='A senator asked him', lead=0.6, voice_after='women and children', field='#18213a', tab='HEARING',
                    parts=[dict(who='R', voice='v02_rawlins', text='But is that within the ordinary rules of civilized warfare?', keys=[]),
                           dict(who='H', voice='v03_hughes', text='Those people are not civilized.', keys=['not', 'civilized.']),
                           dict(who='R', voice='v04_rawlins', text='Then I understand you to say it is not civilized warfare?', keys=[]),
                           dict(who='H', voice='v05_hughes', text='No; I think it is not.', keys=['not.'])],
                    labels={'R': 'SEN. RAWLINS:', 'H': 'GEN. HUGHES:'}, ix=1530, is_=0.78,
                    name='SENATE HEARING', name_at='A senator asked', sub='MARCH 3, 1902 · RAWLINS ASKS, HUGHES ANSWERS', cut=None,
                    illo=illo_hearing, events=lambda N, NE, P: dict(),
                    credit='SEN. JOSEPH RAWLINS, GEN. ROBERT HUGHES · U.S. SENATE, MARCH 3, 1902 · READ ALOUD · S. DOC. 331, P. 559'),
    'riley': dict(stem=S8, start='on the island of Panay', lead=0.6, voice_after='island of Panay', field='#33171a', tab='LETTER',
                  parts=[dict(voice='v06_riley', text=('This was done by throwing him on his back beneath a tank of water '
                                                       'and running a stream into his mouth.'), keys=['water'])],
                  name='SGT. CHARLES RILEY', name_at='island of Panay', sub='26TH U.S. VOLUNTEERS, LETTER, 1900', cut=None,
                  illo=illo_riley, events=lambda N, NE, P: dict(bar=P[0][11]),
                  credit='SGT. CHARLES RILEY, LETTER, NOV. 25, 1900 · READ ALOUD · FROM “MARKED SEVERITIES” (1902), P. 48'),
    'mcdonald': dict(stem=S8, start='In 1902, under oath', lead=0.3, voice_after='whether he’d seen it', field='#161513', tab='UNDER OATH',
                     hold=1.0, context=('Q. Did you see the administration of the water cure yourself?', 'own captain'),
                     parts=[dict(voice='v07_mcdonald', text='I did; yes, sir.', keys=['did;'], label='A.')],
                     name='CAPT. FRED McDONALD', name_at='own captain', sub='26TH U.S. VOLUNTEERS, UNDER OATH, 1902', cut=None,
                     illo=illo_oath, events=lambda N, NE, P: dict(did=P[0][1], sir=P[0][3] + 0.15),
                     credit='CAPT. FRED McDONALD, SWORN, 1902 · READ ALOUD · S. DOC. 331, PART 3, P. 2753'),
    # v6 (Dec 3, Ellis approved). Fact note, keep with the card: the town was La Nog, Panay; the record leaves the date
    # uncertain, so the narration says only "December 1899"; Capt. Fred McDonald denied it on May 26, 1902 (S. Doc. 331,
    # pt 3, pp. 2752-66). Quote verbatim from S. Doc. 331, pt 3, p. 2550 (the take reads it without the ellipsis words).
    # hold: the card stays up under "His captain called the story false." (0.4 s after the take + that line + 0.3 s).
    'obrien': dict(stem=S8, start='A corporal, Richard', lead=0.6, voice_after='in December 1899', field='#1c2422', tab='TESTIMONY',
                   hold=2.8,
                   parts=[dict(voice='v11_obrien', text=('After that two old men came out, hand in hand. …probably between 50 '
                                                         'and 70 years old. They had a white flag. They were shot down.'),
                               keys=['white', 'flag.', 'shot', 'down.'])],
                   name='CPL. RICHARD T. O’BRIEN', name_at='Richard O’Brien', sub='CO. M, 26TH U.S. VOLUNTEERS · SWORN, 1902',
                   cut=None, illo=illo_white_flag,
                   events=lambda N, NE, P: dict(flag=P[0][20], down=P[0][24], field='#1c2422'),
                   credit='CPL. RICHARD T. O’BRIEN, CO. M, 26TH U.S. VOLUNTEER INFANTRY · SENATE COMMITTEE ON THE PHILIPPINES, MAY 19, 1902'),
    'waller': dict(stem=S11, start='to the answer', lead=0.6, voice_after='to the answer', field='#252818', tab='TESTIMONY',
                   parts=[dict(voice='v08_waller', text='He said all capable of bearing arms should be killed… and he gave the instruction of ten years.',
                               keys=['ten', 'years.'])],
                   name='MAJ. LITTLETON WALLER', name_at='to the answer', sub='U.S. MARINE CORPS, TESTIFYING, 1902', cut='waller',
                   illo=illo_ruler, is_=0.95, events=lambda N, NE, P: dict(ten=P[0][16]),
                   credit='MAJ. L. W. T. WALLER, TESTIFYING, 1902 · READ ALOUD · S. DOC. 213 · LATER PHOTO (LOC)'),
    'bell': dict(stem=S11, start='in his orders', lead=0.6, voice_after='in his orders', field='#1b2330', tab='ORDERS',
                 parts=[dict(voice='v09_bell', text=('Neutrality should not be tolerated. Every inhabitant of this brigade should '
                                                     'either be an active friend or be classed as an enemy.'), keys=['friend', 'enemy.'])],
                 name='GEN. J. FRANKLIN BELL', name_at='in his orders', sub='ORDERS, BATANGAS, DECEMBER 1901', cut='bell',
                 illo=illo_columns, events=lambda N, NE, P: dict(neutral=P[0][3], friend=P[0][14], enemy=P[0][19]),
                 credit='GEN. J. FRANKLIN BELL, TELEGRAPHIC CIRCULAR No. 3, DEC. 9, 1901 · READ ALOUD · PORTRAIT c. 1900 (LOC)'),
    'wu': dict(stem=S15, start='had written about that door', lead=0.6, voice_after='about that door', field='#152039', tab='THE DOOR',
               parts=[dict(voice='v10_wu', text=('Her door is wide open to the people of the United States, but their door is '
                                                 'slammed in the face of her people.'), keys=['wide', 'open', 'slammed'],
                           keycols={'wide': '#4fd1bd', 'open': '#4fd1bd', 'slammed': '#8aa4e6'})],
               name='WU TINGFANG', name_at='about that door', sub='CHINA’S MINISTER IN WASHINGTON, 1900', cut='wu',
               illo=illo_doors, events=lambda N, NE, P: dict(open=P[0][3], slam=P[0][16]),
               credit='WU TINGFANG, “MUTUAL HELPFULNESS,” NORTH AMERICAN REVIEW, JULY 1900 · READ ALOUD · PORTRAIT 1900 (LOC)'),
}
TESTIMONY = ['conley', 'hearing', 'obrien', 'riley', 'mcdonald', 'waller', 'bell', 'wu']

TX, TW = 120, 1060
LH = 1.14
IX, IY, IS = 1450, 640, 0.86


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


def fit_size(word_lists, width, max_lines, s0=100, smin=72, max_h=520):
    for size in range(s0, smin - 1, -2):
        nl = sum(len(wrap(ws, size, width)[0]) for ws in word_lists)
        if nl <= max_lines and nl * size * LH <= max_h:
            return size
    return smin


def block(words, keys, keycols, size, x0, width):
    """[(word, x, line, iskey, ww, col)], nlines"""
    lines, sp = wrap(words, size, width)
    kn = [norm(k) for k in keys]
    kc = {norm(k): v for k, v in (keycols or {}).items()}
    out = []
    for li, ln in enumerate(lines):
        x = x0
        for i, w, ww in ln:
            n = norm(words[i])
            out.append((w, x, li, n in kn, ww, kc.get(n)))
            x += ww + sp
    return out, len(lines)


def build(key):
    c = CARDS[key]
    testimony = key in TESTIMONY
    Wd = Words(c['stem'])
    i0 = Wd.find(c['start'])
    t_first = Wd.w[i0]['s']
    a = t_first - c.get('lead', 0.3)
    N = lambda ph, plus=0.0: Wd.at(ph, t_first + plus) - a
    NE = lambda ph, plus=0.0: Wd.end(ph, t_first + plus) - a
    parts = []
    if testimony:
        nar_end = NE(c['voice_after']) + 0.25
        tv = nar_end + VOICE_PAD
        for p in c['parts']:
            ws = json.load(open(os.path.join(AUDIO, p['voice'] + '.words.json'), encoding='utf-8'))['words']
            words = p['text'].split()
            assert len(ws) == len(words), (p['voice'], len(ws), len(words))
            s0 = ws[0]['s']
            wt = [tv + w['s'] - s0 for w in ws]
            we = [tv + w['e'] - s0 for w in ws]
            parts.append(dict(p, words=words, wt=wt, we=we, off=tv - s0))
            tv = we[-1] + GAP
        last = parts[-1]['we'][-1]
        dur = last + c.get('hold', 0.5)
        t_slot = dur
        audio_end = nar_end
        t_test = parts[0]['wt'][0]
    else:
        words = c['quote'].split()
        qi = Wd.find(c['quote'], t_first)
        wt = [Wd.w[qi + k]['s'] - a for k in range(len(words))]
        we = [Wd.w[qi + k]['e'] - a for k in range(len(words))]
        parts.append(dict(text=c['quote'], words=words, wt=wt, we=we, keys=c['keys']))
        t_slot = N(c['slot_end'])
        dur = min(max(we[-1] + 0.4, t_slot - 0.05), t_slot + 0.4)
        audio_end = min(dur, t_slot - 0.05)
        t_test = None
        if c.get('post'):
            pw = c['post']['text'].split()
            pi = Wd.find(' '.join(x.strip('…') for x in pw), Wd.w[qi]['s'])
            c['_post'] = dict(words=pw, wt=[Wd.w[pi + k]['s'] - a for k in range(len(pw))])
    P = [p['wt'] for p in parts]
    T = c['events'](N, NE, P)
    t_name = N(c['name_at'])
    t_tuck = max(t_name + 0.9, parts[0]['wt'][0] - 0.55)

    # ---- text layout
    multi = len(parts) > 1
    width = TW
    if multi:
        size = 76
    else:
        lists = [parts[0]['words']]
        size = fit_size(lists, width - (text_w(parts[0]['label'] + ' ', 100) if parts[0].get('label') else 0),
                        6 if testimony else 5, max_h=420 if (c.get('post') or c.get('context')) else 520)
    lh = size * LH
    blocks = []
    for p in parts:
        lw_ = text_w(p['label'] + ' ', size) if p.get('label') else 0
        bl, nl = block(p['words'], p.get('keys', []), p.get('keycols'), size, TX + lw_, width - lw_)
        blocks.append((bl, nl))
    ctx = c.get('context')
    post = c.get('_post')
    if not multi:
        nl = blocks[0][1]
        ctx_lines = wrap(ctx[0].split(), 42, width)[0] if ctx else []
        ch_ = len(ctx_lines) * 52 + 40 if ctx else 0
        hgt = nl * lh + ch_ + (90 if post else 0)
        y_top = max((250 if ctx else 230 + 1.22 * size), 600 - hgt / 2)
        y_ctx = y_top + 30
        y_q = y_top + ch_ + size * 0.8
        y_post = y_q + (nl - 1) * lh + 100
    else:
        y_q = None

    S = Stage(f'qc_{key}', dur, bg=c['field'])
    S.defs.append(SHADOW.format(b=10, dx=8, dy=14, a=0.45))
    S.static.append(f'<image href="{S.img(field_png(c["field"], "v2_" + key))}" width="{W}" height="{H}"/>')
    S.dyn('NAME')
    S.dyn('QUOTE')
    S.dyn('ILLO', f'transform="translate({c.get("ix", IX)},{IY}) scale({c.get("is_", IS)})"')
    cut_dh = 0
    cutname = c['cut'] if c['cut'] in pv2_cut.PORTRAITS else None
    if c['cut'] and not cutname:
        print(f"  WARNING: cutout '{c['cut']}' not traced yet: card built without it")
    c['_cut'] = cutname
    if cutname:
        pth, cw_, ch_ = pv2_cut.cut_png(cutname, 520)
        dw = 250
        cut_dh = dw * ch_ / cw_
        if cut_dh > 330:
            dw *= 330 / cut_dh
            cut_dh = 330
        S.static.append(f'<g id="CUT" opacity="0"><image href="{S.img(pth)}" x="{-dw / 2:.1f}" y="{-cut_dh / 2:.1f}" width="{dw:.1f}" '
                        f'height="{cut_dh:.1f}" filter="url(#dshadow)"/></g>')
    S.dyn('LAB')
    acc = ACC_Q if testimony else ACCENT

    # hearing helpers for the illustration
    if multi:
        starts = [p['wt'][0] for p in parts]
        ends = [p['we'][-1] for p in parts]

        def turn(t):
            k = -1
            for i, s in enumerate(starts):
                if t >= s - 0.3:
                    k = i
            return k

        def on(t, who):
            v = 0.0
            for i, p in enumerate(parts):
                if p['who'] == who:
                    v = max(v, clamp((t - starts[i] + 0.3) / 0.25) * (1 - clamp((t - ends[i] - 0.15) / 0.25)))
            return v
        T.update(turn=turn, on=on, tstart=starts)

    def word_svg(w, x, y, iskey, ww, kcol, t0, t, last, popk):
        u = clamp((t - t0 + 0.05) / 0.16)
        if u <= 0:
            return ''
        e = ease_out(u)
        col = (kcol or acc) if iskey else CREAM
        q = ''
        sc = 1.0
        if iskey:
            if popk:
                sc = 1 + 0.12 * math.sin(math.pi * clamp((t - t0 + 0.05) / 0.3))
            ub = ease_out(clamp((t - t0 - 0.05) / 0.3))
            q += f'<rect x="{x:.1f}" y="{y + size * 0.14:.1f}" width="{ww * ub:.1f}" height="{size * 0.09:.1f}" fill="{col}"/>'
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
        lab = (f'<g transform="translate({TX},{60 - 70 * (1 - ut):.1f})"><rect width="{tw:.0f}" height="46" rx="4" fill="{acc}"/>'
               f'<text x="18" y="32" font-family="Plex" font-size="28" fill="{INK}" font-weight="700">{esc(c["tab"])}</text></g>')
        uc = clamp((t - t_name - 0.4) / 0.4)
        if uc > 0:
            lab += (f'<text x="{TX}" y="1036" font-family="Plex" font-size="24" fill="{CREAM}" opacity="{0.72 * uc:.3f}">'
                    f'{esc(c["credit"])}</text>')
        fr['h']['LAB'] = lab
        un = ease_out(clamp((t - t_name + 0.1) / 0.35))
        uu = ease(clamp((t - t_tuck) / 0.45))
        if un > 0:
            x, y = TX, lerp(560, 170, uu)
            sc = lerp(1.0, 0.42, uu)
            sub_op = un * (1 - clamp(uu / 0.5))
            ns = 120 if text_w(c['name'], 120) < 1000 else int(120 * 1000 / text_w(c['name'], 120))
            g = (f'<text x="0" y="0" font-family="Inter8" font-size="{ns}" fill="{CREAM}">{esc(c["name"])}</text>'
                 f'<rect x="2" y="30" width="{110 * un:.0f}" height="10" fill="{acc}"/>'
                 f'<text x="4" y="96" font-family="Plex" font-size="40" fill="{CREAM}" opacity="{sub_op:.3f}">{esc(c["sub"])}</text>')
            fr['h']['NAME'] = f'<g transform="translate({x},{y + 30 * (1 - un):.1f}) scale({sc:.4f})" opacity="{un:.3f}">{g}</g>'
        else:
            fr['h']['NAME'] = ''
        q = ''
        if not multi:
            p = parts[0]
            bl, nl = blocks[0]
            if ctx:
                uq = ease_out(clamp((t - max(N(ctx[1]), t_tuck + 0.3)) / 0.4))
                if uq > 0:
                    for li, ln in enumerate(ctx_lines):
                        q += (f'<text x="{TX}" y="{y_ctx + li * 52:.1f}" font-family="Inter" font-size="42" fill="{CREAM}" opacity="{0.62 * uq:.3f}">'
                              f'{esc(" ".join(w for _, w, _ in ln))}</text>')
            if t >= p['wt'][0] - 0.1:
                uq = ease_out(clamp((t - p['wt'][0] + 0.08) / 0.2))
                if p.get('label'):
                    q += (f'<text x="{TX}" y="{y_q:.1f}" font-family="Inter8" font-size="{size}" fill="{CREAM}" opacity="{0.45 * uq:.3f}">'
                          f'{esc(p["label"])}</text>')
                else:
                    q += (f'<text x="{TX - 12}" y="{y_q - size * 0.92:.1f}" font-family="Inter8" font-size="{int(size * 1.5)}" '
                          f'fill="{acc}" opacity="{uq:.3f}">“</text>')
            for k, (w, x, li, iskey, ww, kcol) in enumerate(bl):
                q += word_svg(w, x, y_q + li * lh, iskey, ww, kcol, p['wt'][k], t, k == len(bl) - 1 and not p.get('label'), not testimony)
            if post:
                ps = 52
                pbl, _ = block(post['words'], c['post']['keys'], None, ps, TX, width)
                for k, (w, x, li, iskey, ww, _k) in enumerate(pbl):
                    u = clamp((t - post['wt'][k] + 0.05) / 0.16)
                    if u <= 0:
                        continue
                    e = ease_out(u)
                    col = acc if iskey else c['post']['col']
                    q += (f'<text x="{x:.1f}" y="{y_post + li * ps * 1.2 + 12 * (1 - e):.1f}" font-family="Inter" font-size="{ps}" '
                          f'fill="{col}" opacity="{e:.3f}">{esc(w)}</text>')
        else:
            # the exchange: each turn a block with its speaker label; the newest sits low, older ones ride up and dim
            gapb = 46 + 30
            hs = [nl * lh + gapb + 34 for _, nl in blocks]
            base = 905
            for k, p in enumerate(parts):
                if t < p['wt'][0] - 0.35:
                    continue
                # vertical position: bottom of the newest visible block at `base`
                off = 0.0
                for j in range(k + 1, len(parts)):
                    uj = ease(clamp((t - parts[j]['wt'][0] + 0.45) / 0.4))
                    off += hs[j] * uj
                ytop = base - hs[k] - off
                newer = sum(1 for j in range(k + 1, len(parts)) if t >= parts[j]['wt'][0] - 0.45)
                dim = 1.0 if newer == 0 else 0.45
                vis = 1 - clamp((225 - ytop) / 60)
                if vis <= 0:
                    continue
                op = dim * vis
                ul = ease_out(clamp((t - p['wt'][0] + 0.35) / 0.3))
                lcol = acc if p['who'] == 'H' else '#9fb0d6'
                q += f'<g opacity="{op:.3f}"><text x="{TX}" y="{ytop + 34:.1f}" font-family="Plex" font-size="32" font-weight="700" fill="{lcol}" opacity="{ul:.3f}">{esc(c["labels"][p["who"]])}</text>'
                bl, nl = blocks[k]
                y1 = ytop + gapb + size * 0.8
                for i, (w, x, li, iskey, ww, kcol) in enumerate(bl):
                    q += word_svg(w, x, y1 + li * lh, iskey, ww, kcol, p['wt'][i], t, False, False)
                q += '</g>'
        fr['h']['QUOTE'] = q
        ui = ease_out(clamp(t / 0.5))
        fr['h']['ILLO'] = f'<g transform="translate(0,{40 * (1 - ui):.1f})" opacity="{ui:.3f}">{c["illo"](t, T)}</g>'
        if cutname:
            ud = clamp((t - t_name + 0.15) / 0.4)
            y = 46 + cut_dh / 2 - 60 * (1 - ease_out(ud)) + 3 * math.sin(t * 1.3)
            rot = -3 + 4 * (1 - ease_out(ud))
            fr['t']['CUT'] = f'translate({1730},{y:.1f}) rotate({rot:.2f}) scale({lerp(1.08, 1.0, ease_out(ud)):.3f})'
            fr['o']['CUT'] = f'{ease_out(ud):.3f}'
        return fr

    S.write(frame)
    return S, c, a, audio_end, dur, parts, t_slot, t_test


def mix(out, parts):
    ins, flt = [], []
    for k, p in enumerate(parts, 1):
        ins += ['-i', os.path.join(AUDIO, p['voice'] + '.wav')]
        off = p['off']
        if off >= 0:
            flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={int(off * 1000)}:all=1[t{k}]')
        else:
            flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={-off:.3f},asetpts=PTS-STARTPTS[t{k}]')
    n = len(parts)
    tmp = out[:-4] + '_mix.mp4'
    fl = ';'.join(flt) + ';[0:a]aresample=48000[n];[n]' + ''.join(f'[t{k}]' for k in range(1, n + 1)) + \
        f'amix=inputs={n + 1}:normalize=0:duration=first[a]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', out] + ins + ['-filter_complex', fl, '-map', '0:v', '-map', '[a]',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', tmp], check=True)
    os.replace(tmp, out)


def render(key, test=None):
    S, c, a, b_end, dur, parts, t_slot, t_test = build(key)
    testimony = key in TESTIMONY
    we = parts[-1]['we'][-1]
    if testimony:
        msg = (f'qc_{key}: {dur:.2f} s (narration lead {b_end:.2f} s + take(s), testimony starts {t_test:.2f} s, '
               f'last take word {we:.2f} s)')
    else:
        msg = f'qc_{key}: {dur:.2f} s vs slot {t_slot:.2f} s ({dur - t_slot:+.2f}); quote {parts[0]["wt"][0]:.2f}-{we:.2f} s'
    print(msg, flush=True)
    stills = test or [max(0.4, parts[0]['wt'][0] - 0.6), (parts[0]['wt'][0] + we) / 2, we + 0.1, dur - 0.05]
    if test:
        lines = open(os.path.join(S.dir, 'frames.ndjson')).read().splitlines()
        sel = [lines[min(len(lines) - 1, int(round(ts * FPS)))] for ts in stills]
        open(os.path.join(S.dir, 'frames.ndjson'), 'w').write('\n'.join(sel) + '\n')
        S.nf = len(sel)
        fdir = S.frames(1)
        outs = []
        for i, ts in enumerate(stills):
            p = os.path.join(TSTILLS, f'qc_{key}_{ts:05.2f}.png')
            os.replace(os.path.join(fdir, f'{i:04d}.png'), p)
            outs.append(p)
        return outs
    if c['cut'] and not c['_cut'] and '--nocut' not in sys.argv:
        raise SystemExit(f'qc_{key}: cutout {c["cut"]} missing, not rendering the final')
    od = os.path.join(OUTROOT, f'qc_{key}')
    os.makedirs(od, exist_ok=True)
    t0 = time.time()
    out = S.render(os.path.join(od, f'qc_{key}.mp4'), audio=(os.path.join(AUDIO, c['stem'] + '.wav'), a, a + b_end), chunks=3)
    if testimony:
        mix(out, parts)
    for ts in stills:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1',
                        os.path.join(od, f'qc_{key}_{ts:05.2f}.png')], check=True)
    msg += f' | render {time.time() - t0:.0f} s -> {out}'
    open(LOG, 'a', encoding='utf-8').write(msg + '\n')
    shutil.rmtree(os.path.join(S.dir, 'f'), ignore_errors=True)
    return out


if __name__ == '__main__':
    args = [x for x in sys.argv[1:] if x != '--nocut']
    test = None
    if '--test' in args:
        k = args.index('--test')
        test = [float(x) for x in args[k + 1:]]
        args = args[:k]
    for key in args or list(CARDS):
        print(render(key, test))
