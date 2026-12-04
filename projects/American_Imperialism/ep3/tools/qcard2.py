"""qcard2: the Ep 3 kinetic quote (pilot v2, Dec 2, 2026; FIXES_V2 item 14). A sample for Ellis, not yet the roll-out.

Crash Course-style, our spin: a solid colour field from the series palette (varied per quote), the speaker's name big
on the lead-in, then it tucks up into the corner label as the quote starts; the quote comes in ONE WORD AT A TIME on the
narrator's own word times (public/audio/<stem>.words.json), big Inter 800 in cream, key words in the accent orange with
a bar swiping under them; a small flat vector animation beside the text plays the quote's meaning; the speaker's
halftone cutout (pv2_cut, the Ep 2 Hay treatment, real photographs only) sits small in the top-right corner.

Timing: the card opens LEAD s before the slot's first word and ends MIN_AFTER s after the quote's last word, or at the
slot's end if that is later (Ellis's new rule: holds of 0.4 s or less; the viewer reads along with the voice).

  python -X utf8 qcard2.py                     render principle, carnegie, gompers (the ch 6 League pilot)
  python -X utf8 qcard2.py carnegie --test 3 6 render a few stills only
Renders: C:/15minhistory_renders/ep3/renders/2d/pilot_v2/qc2_<key>.mp4 (+ stills/qc2_<key>_<t>.png)
"""
import os, sys, json, math, re, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pv2_svg import *            # noqa: F401,F403
import pv2_cut

AUDIO = os.path.join(EP3, 'public', 'audio')
STILLS = os.path.join(OUT, 'stills')
os.makedirs(STILLS, exist_ok=True)
LEAD, MIN_AFTER = 0.3, 0.8
CREAM, INK, ACCENT = '#F4EFE6', '#111111', '#FF9F1C'
TEAL, CORAL, CORAL_D = '#2FE0C4', '#FF6F61', '#d4514a'


# ---------------------------------------------------------------- narration
def norm(w):
    return re.sub(r"[^\w']", '', w.lower().replace('’', "'"))


class Words:
    def __init__(self, stem):
        self.w = json.load(open(os.path.join(AUDIO, stem + '.words.json'), encoding='utf-8'))['words']
        self.n = [norm(x['w']) for x in self.w]

    def find(self, phrase, after=0.0):
        p = [norm(x) for x in phrase.split()]
        for i in range(len(self.w) - len(p) + 1):
            if self.w[i]['s'] >= after - 1e-6 and self.n[i:i + len(p)] == p:
                return i
        raise KeyError(phrase)

    def at(self, phrase, after=0.0):
        return self.w[self.find(phrase, after)]['s']

    def end(self, phrase, after=0.0):
        i = self.find(phrase, after)
        return self.w[i + len(phrase.split()) - 1]['e']


# ---------------------------------------------------------------- the illustrations (each in a 600 x 600 box at 0,0)
def illo_flag_chain(t, T):
    """the League: the flag waves on its pole; on "consent of the governed" it shrinks away and a chain takes its place"""
    u = ease(clamp((t - T['morph']) / T['morph_d']))
    o = []
    # the pole
    o.append('<rect x="-212" y="-262" width="14" height="560" rx="4" fill="#e9dfcc"/>'
             '<rect x="-206" y="-262" width="8" height="560" rx="3" fill="#cdbf9f"/>'
             '<circle cx="-205" cy="-272" r="15" fill="#FF9F1C"/><circle cx="-209" cy="-276" r="6" fill="#ffc567"/>'
             '<rect x="-240" y="290" width="70" height="16" rx="4" fill="#e9dfcc"/>')
    s = 1 - 0.92 * u
    op = 1 - clamp((u - 0.55) / 0.35)
    if op > 0.01:
        fw, fh, x0, y0 = 400, 250, -198, -250
        amp = 16
        g = []
        for k in range(13):
            ya, yb = y0 + k * fh / 13, y0 + (k + 1) * fh / 13
            top, bot = [], []
            for j in range(21):
                x = x0 + fw * j / 20
                d = amp * math.sin(2 * math.pi * (j / 20 * 1.1) - t * 3.2) * (j / 20)
                top.append(f'{x:.1f},{ya + d:.1f}')
                bot.append(f'{x:.1f},{yb + d + 0.6:.1f}')
            col = CORAL_D if k % 2 == 0 else CREAM
            g.append(f'<polygon points="{" ".join(top + bot[::-1])}" fill="{col}"/>')
        # canton (follows the wave a little) and stars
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
    # the chain: from the pole's top, sagging across to an iron ring staked in the ground
    N = 15
    A, B = (-196, -238), (210, 236)
    cf = [i / 400 for i in range(401)]
    cx_ = [lerp(A[0], B[0], f) for f in cf]
    cy_ = [lerp(A[1], B[1], f) + 120 * math.sin(math.pi * f) for f in cf]
    cl = [0.0]
    for j in range(1, 401):
        cl.append(cl[-1] + math.hypot(cx_[j] - cx_[j - 1], cy_[j] - cy_[j - 1]))
    for i in range(N):
        ui = clamp((u - 0.18 - 0.62 * i / N) / 0.16)
        if ui <= 0:
            continue
        target = (i + 0.5) / N * cl[-1]
        j = min(range(401), key=lambda q: abs(cl[q] - target))
        j0, j1 = max(0, j - 1), min(400, j + 1)
        x, y = cx_[j], cy_[j]
        ang = math.degrees(math.atan2(cy_[j1] - cy_[j0], cx_[j1] - cx_[j0]))
        sc = back_out(ui, 2.0)
        if i % 2 == 0:
            link = (f'<rect x="-34" y="-18" width="68" height="36" rx="18" fill="none" stroke="#2a2a28" stroke-width="15"/>'
                    f'<rect x="-34" y="-18" width="68" height="36" rx="18" fill="none" stroke="#d6d9d4" stroke-width="9"/>')
        else:
            link = (f'<rect x="-34" y="-7" width="68" height="14" rx="7" fill="#2a2a28"/>'
                    f'<rect x="-30" y="-3.5" width="60" height="7" rx="3.5" fill="#aeb3ad"/>')
        o.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({ang:.1f}) scale({sc:.3f})">{link}</g>')
    ur = clamp((u - 0.82) / 0.15)
    if ur > 0:
        o.append(f'<g transform="translate({B[0] + 30},{B[1] + 14}) scale({back_out(ur):.3f})"><rect x="-8" y="0" width="16" height="70" fill="#2a2a28"/>'
                 f'<circle r="30" fill="none" stroke="#2a2a28" stroke-width="16"/><circle r="30" fill="none" stroke="#d6d9d4" stroke-width="9"/></g>')
    return ''.join(o)


def illo_ledger(t, T):
    """Carnegie: an open ledger; on "cost" the COST column climbs, on "earn" the TRADE column barely moves; on "flag" a
    flag pin stabs the COST page and the trade arrow that tries to follow it stops short, crossed out"""
    o = []
    # the book
    o.append('<path d="M -290 -170 Q -150 -196 0 -176 Q 150 -196 290 -170 L 290 210 Q 150 186 0 206 Q -150 186 -290 210 Z" '
             'fill="#2a201a"/>')
    o.append('<path d="M -276 -182 Q -140 -206 -6 -186 L -6 196 Q -140 176 -276 200 Z" fill="#F4EFE6"/>'
             '<path d="M 276 -182 Q 140 -206 6 -186 L 6 196 Q 140 176 276 200 Z" fill="#ece4d4"/>')
    for k in range(9):                                     # ruled lines
        y = -130 + k * 36
        o.append(f'<path d="M -262 {y + 4} Q -140 {y - 18} -18 {y}" stroke="#9fd8cc" stroke-width="2" fill="none"/>'
                 f'<path d="M 18 {y} Q 140 {y - 18} 262 {y + 4}" stroke="#9fd8cc" stroke-width="2" fill="none"/>')
    o.append('<path d="M -232 -190 L -232 190 M 46 -190 L 46 190" stroke="#e6a59d" stroke-width="2.5"/>')
    o.append('<text x="-140" y="-136" font-family="Inter8" font-size="34" fill="#1f6f62" text-anchor="middle">TRADE</text>'
             '<text x="146" y="-136" font-family="Inter8" font-size="34" fill="#b03f37" text-anchor="middle">COST</text>')
    # the columns, growing from the page's foot
    hc = 300 * ease_out(clamp((t - T['cost']) / 0.9))
    he = 52 * ease_out(clamp((t - T['earn']) / 0.6))
    if hc > 1:
        o.append(f'<rect x="96" y="{170 - hc:.1f}" width="100" height="{hc:.1f}" fill="{CORAL_D}"/>'
                 f'<rect x="96" y="{170 - hc:.1f}" width="22" height="{hc:.1f}" fill="#e57066"/>')
    if he > 1:
        o.append(f'<rect x="-190" y="{170 - he:.1f}" width="100" height="{he:.1f}" fill="#1fae98"/>'
                 f'<rect x="-190" y="{170 - he:.1f}" width="22" height="{he:.1f}" fill="#43d1ba"/>')
    # the flag pin
    uf = clamp((t - T['flag'] + 0.15) / 0.3)
    if uf > 0:
        y = -320 * (1 - ease_out(uf, 2))
        top = 170 - hc - 4
        o.append(f'<g transform="translate(146,{top + y:.1f})"><rect x="-3" y="-150" width="6" height="150" fill="#2a201a"/>'
                 f'<path d="M 3 -150 L 92 -132 L 3 -110 Z" fill="{CREAM}" stroke="#2a201a" stroke-width="3"/>'
                 f'<path d="M 3 -144 L 64 -132 L 3 -120 Z" fill="{CORAL_D}"/></g>')
    # the trade arrow that does not follow
    ua = clamp((t - T['flag'] - 0.25) / 0.5)
    if ua > 0:
        x1 = lerp(-90, 20, ease_out(ua))
        o.append(f'<path d="M -90 {130 - he:.1f} L {x1:.1f} {130 - he - 60 * ease_out(ua):.1f}" stroke="#1f6f62" stroke-width="9" '
                 f'stroke-dasharray="18 12" fill="none" stroke-linecap="round"/>')
    ux = clamp((t - T['flag'] - 0.8) / 0.18)
    if ux > 0:
        s = back_out(ux, 2.2)
        o.append(f'<g transform="translate(40,{50 - he:.1f}) scale({s:.3f})"><path d="M -26 -26 L 26 26 M 26 -26 L -26 26" '
                 f'stroke="{CORAL_D}" stroke-width="15" stroke-linecap="round"/></g>')
    return ''.join(o)


def illo_gate(t, T):
    """Gompers: a factory with its smoke; its iron gate swings shut on "swarm into the United States", a padlock on
    "civilization" (his fear for jobs, shown as a gate: no people drawn)"""
    o = []
    # factory: sawtooth roof, windows, chimney, smoke
    o.append('<path d="M -280 170 L -280 -40 L -200 -100 L -200 -40 L -120 -100 L -120 -40 L -40 -100 L -40 -40 L 40 -100 '
             'L 40 -40 L 120 -100 L 120 -40 L 280 -40 L 280 170 Z" fill="#3a1916"/>'
             '<rect x="-250" y="-250" width="56" height="215" fill="#3a1916"/><rect x="-256" y="-262" width="68" height="18" fill="#2a110f"/>')
    for r in range(2):
        for c in range(6):
            o.append(f'<rect x="{-258 + c * 88}" y="{-14 + r * 66}" width="54" height="40" fill="#FF9F1C" opacity="0.85"/>')
    for k in range(6):
        ph = ((t * 0.32 + k / 6) % 1.0)
        x = -222 - 90 * ph + 10 * math.sin(k * 2 + t)
        y = -270 - 210 * ph
        r = 22 + 46 * ph
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{CREAM}" opacity="{0.55 * (1 - ph):.3f}"/>')
    # the yard wall, the posts, the arch
    o.append('<rect x="-300" y="150" width="600" height="20" fill="#2a110f"/>')
    for sx in (-1, 1):
        o.append(f'<rect x="{sx * 200 - 18}" y="-30" width="36" height="300" fill="{CREAM}"/>'
                 f'<rect x="{sx * 200 - 26}" y="-46" width="52" height="22" fill="#d8cdb6"/>')
    o.append(f'<path d="M -200 -30 Q 0 -96 200 -30" stroke="{CREAM}" stroke-width="12" fill="none"/>'
             f'<text x="0" y="-62" font-family="Inter8" font-size="30" fill="{CREAM}" text-anchor="middle" letter-spacing="6">WORKS</text>')
    # the gate leaves: open = folded flat against the posts (a swing seen face-on), shut = meeting in the middle
    u = ease(clamp((t - T['shut']) / T['shut_d']))
    k = lerp(0.12, 1.0, u)
    for sx in (-1, 1):
        g = []
        for b in range(8):
            x = 12 + b * 23
            g.append(f'<rect x="{x}" y="0" width="9" height="230" fill="#1a1a18"/><path d="M {x - 2} 0 L {x + 4.5} -16 L {x + 11} 0 Z" fill="#1a1a18"/>')
        g.append('<rect x="6" y="30" width="182" height="10" fill="#1a1a18"/><rect x="6" y="190" width="182" height="10" fill="#1a1a18"/>')
        o.append(f'<g transform="translate({sx * 182},20) scale({sx * -k:.3f},1)">{"".join(g)}</g>')
    ul = clamp((t - T['lock']) / 0.3)
    if ul > 0:
        y = -200 * (1 - ease_out(ul, 2))
        o.append(f'<g transform="translate(0,{118 + y:.1f})"><path d="M -20 0 L -20 -24 A 20 20 0 0 1 20 -24 L 20 0" stroke="#d6d9d4" '
                 f'stroke-width="9" fill="none"/><rect x="-32" y="-4" width="64" height="52" rx="8" fill="#FF9F1C"/>'
                 f'<circle cx="0" cy="18" r="7" fill="#3a1916"/><rect x="-3" y="20" width="6" height="16" fill="#3a1916"/></g>')
    return ''.join(o)


# ---------------------------------------------------------------- the cards
STEM6 = 'ch06_the_anti_imperialists'
CARDS = {
    # #27 the League's principle: deep teal; no portrait (an organization): the corner holds the League's name only
    'principle': dict(stem=STEM6, start="The League's statement", slot_end='Andrew Carnegie, the steel',
                      quote='governments derive their just powers from the consent of the governed.',
                      keys=['consent', 'governed.'], field='#0f6b5e', tab='PRINCIPLE',
                      name='ANTI-IMPERIALIST LEAGUE', name_at="League's statement", sub='PLATFORM, 1899 · QUOTING 1776',
                      cut=None, illo=illo_flag_chain,
                      events=lambda Wd, a: dict(morph=Wd.at('consent', a) - 0.1, morph_d=Wd.end('governed', a) - Wd.at('consent', a) + 0.5),
                      credit='ANTI-IMPERIALIST LEAGUE PLATFORM, CHICAGO, 1899 · QUOTING THE DECLARATION OF INDEPENDENCE'),
    # #28 Carnegie: ink black; the ledger
    'carnegie': dict(stem=STEM6, start='Andrew Carnegie, the steel', slot_end='Mark Twain proposed',
                     quote='Trade does not follow the flag,', keys=['not', 'follow'], field='#1b1a17', tab='MONEY',
                     name='ANDREW CARNEGIE', name_at='Andrew Carnegie', sub='STEEL MILLIONAIRE',
                     cut='carnegie', illo=illo_ledger,
                     events=lambda Wd, a: dict(cost=Wd.at('cost more', a), earn=Wd.at('earn', a), flag=Wd.at('flag', a + 4)),
                     credit='CARNEGIE, NORTH AMERICAN REVIEW, AUG. 1898 · PORTRAIT: F. B. JOHNSTON, 1905 (LOC)'),
    # #31 Gompers: deep coral; the factory gate. His loaded words ("swarm", "engulf") are the ones picked out.
    'gompers': dict(stem=STEM6, start='The labor leader', slot_end='Senator Ben Tillman',
                    quote='swarm into the United States and engulf our people and our civilization.',
                    keys=['swarm', 'engulf'], field='#8c3a31', tab='JOBS',
                    name='SAMUEL GOMPERS', name_at='Samuel Gompers', sub='LABOR LEADER, AFL',
                    cut='gompers', illo=illo_gate,
                    events=lambda Wd, a: dict(shut=Wd.at('swarm into', a) - 0.1,
                                              shut_d=Wd.end('United States', a) - Wd.at('swarm into', a) + 0.3,
                                              lock=Wd.at('civilization', a) + 0.1),
                    credit='GOMPERS, "IMPERIALISM: ITS DANGERS AND WRONGS," SPEECH, 1898 · PORTRAIT c. 1911 (LOC)'),
}

TX, TW = 120, 1010                 # the quote's column
SIZE0, LH = 100, 1.14
IX, IY, IS = 1420, 650, 0.95       # the illustration's centre and scale


def layout(words, keys):
    """wrap the quote into lines at the biggest size that fits 5 lines in the column; returns size, [(word, x, y, key)]"""
    shown = [w.replace('"', '').replace('“', '').replace('”', '') for w in words]
    for size in range(SIZE0, 60, -4):
        sp = text_w(' ', size)
        lines, cur, cw = [], [], 0
        for i, w in enumerate(shown):
            ww = text_w(w, size)
            if cur and cw + sp + ww > TW:
                lines.append(cur); cur, cw = [], 0
            cur.append((i, w, ww)); cw += (sp if len(cur) > 1 else 0) + ww
        lines.append(cur)
        if len(lines) <= 5:
            break
    lh = size * LH
    y0 = 600 - (len(lines) * lh) / 2 + size * 0.8
    out = []
    for li, ln in enumerate(lines):
        x = TX
        for i, w, ww in ln:
            out.append((w, x, y0 + li * lh, norm(words[i]) in [norm(k) for k in keys], ww))
            x += ww + sp
    return size, out


def build(key):
    c = CARDS[key]
    Wd = Words(c['stem'])
    i0 = Wd.find(c['start'])
    t_first = Wd.w[i0]['s']
    a = t_first - LEAD
    qwords = c['quote'].split()
    qi = Wd.find(c['quote'], t_first)
    wt = [Wd.w[qi + k]['s'] - a for k in range(len(qwords))]
    we = Wd.w[qi + len(qwords) - 1]['e'] - a
    t_slot_end = Wd.at(c['slot_end'], t_first) - a
    dur = max(t_slot_end - 0.05, we + MIN_AFTER)
    b_audio = a + min(dur, t_slot_end - 0.05)
    t_name = Wd.at(c['name_at'], t_first) - a
    T = {k: v - a for k, v in c['events'](Wd, t_first).items() if not k.endswith('_d')}
    T.update({k: v for k, v in c['events'](Wd, t_first).items() if k.endswith('_d')})
    size, L = layout(qwords, c['keys'])
    t_tuck = wt[0] - 0.55

    S = Stage(f'qc2_{key}', dur, bg=c['field'])
    S.defs.append(SHADOW.format(b=10, dx=8, dy=14, a=0.45))
    S.static.append(f'<image href="{S.img(field_png(c["field"], key))}" width="{W}" height="{H}"/>')
    S.dyn('NAME')
    S.dyn('QUOTE')
    S.dyn('ILLO', f'transform="translate({IX},{IY}) scale({IS})"')
    if c['cut']:
        p, cw_, ch_ = pv2_cut.cut_png(c['cut'], 520)
        dw = 250
        dh = dw * ch_ / cw_
        S.static.append(f'<g id="CUT" opacity="0"><image href="{S.img(p)}" x="{-dw / 2}" y="{-dh / 2}" width="{dw}" height="{dh:.1f}" '
                        f'filter="url(#dshadow)"/></g>')
        cut_dh = dh
    S.dyn('LAB')

    def frame(t):
        fr = {'h': {}, 't': {}, 'o': {}}
        # the global slow push
        z = 1 + 0.025 * t / dur
        fr['t']['CAM'] = f'translate({W / 2},{H / 2}) scale({z:.5f}) translate({-W / 2},{-H / 2})'
        # tab + credit (fixed)
        lab = ''
        ut = ease_out(clamp((t - 0.05) / 0.35))
        tw = text_w(c['tab'], 28, 'Plex') + 36
        lab += (f'<g transform="translate({TX},{60 - 70 * (1 - ut):.1f})"><rect width="{tw:.0f}" height="46" rx="4" fill="{ACCENT}"/>'
                f'<text x="18" y="32" font-family="Plex" font-size="28" fill="{INK}" font-weight="700">{esc(c["tab"])}</text></g>')
        uc = clamp((t - t_name - 0.4) / 0.4)
        if uc > 0:
            lab += (f'<text x="{TX}" y="1036" font-family="Plex" font-size="24" fill="{CREAM}" opacity="{0.72 * uc:.3f}">'
                    f'{esc(c["credit"])}</text>')
        fr['h']['LAB'] = lab
        # the speaker's name: big on the lead-in, then tucked up under the tab as the quote starts
        un = ease_out(clamp((t - t_name + 0.1) / 0.35))
        uu = ease(clamp((t - t_tuck) / 0.45))
        if un > 0:
            x, y = TX, lerp(560, 170, uu)
            sc = lerp(1.0, 0.42, uu)
            opn = un
            sub_op = un * (1 - clamp(uu / 0.5))
            nm = esc(c['name'])
            ns = 120 if text_w(c['name'], 120) < 1000 else int(120 * 1000 / text_w(c['name'], 120))
            g = (f'<text x="0" y="0" font-family="Inter8" font-size="{ns}" fill="{CREAM}">{nm}</text>'
                 f'<rect x="2" y="30" width="{110 * un:.0f}" height="10" fill="{ACCENT}"/>'
                 f'<text x="4" y="96" font-family="Plex" font-size="40" fill="{CREAM}" opacity="{sub_op:.3f}">{esc(c["sub"])}</text>')
            fr['h']['NAME'] = f'<g transform="translate({x},{y + 30 * (1 - un):.1f}) scale({sc:.4f})" opacity="{opn:.3f}">{g}</g>'
        else:
            fr['h']['NAME'] = ''
        # the quote, word by word on the voice
        q = ''
        if t >= wt[0] - 0.1:
            uq = ease_out(clamp((t - wt[0] + 0.08) / 0.2))
            q += (f'<text x="{TX - 12}" y="{L[0][2] - size * 0.92:.1f}" font-family="Inter8" font-size="{int(size * 1.5)}" '
                  f'fill="{ACCENT}" opacity="{uq:.3f}">“</text>')
        for k, (w, x, y, iskey, ww) in enumerate(L):
            u = clamp((t - wt[k] + 0.05) / 0.16)
            if u <= 0:
                continue
            e = ease_out(u)
            col = ACCENT if iskey else CREAM
            sc = 1.0
            if iskey:
                sc = 1 + 0.12 * math.sin(math.pi * clamp((t - wt[k] + 0.05) / 0.3))
                ub = ease_out(clamp((t - wt[k] - 0.05) / 0.3))
                q += f'<rect x="{x:.1f}" y="{y + size * 0.14:.1f}" width="{ww * ub:.1f}" height="{size * 0.09:.1f}" fill="{ACCENT}"/>'
            word = esc(w)
            if k == len(L) - 1:
                word = esc(w[:-1] + '.' if w.endswith(',') else w) + '”'
            q += (f'<text x="{x:.1f}" y="{y + 22 * (1 - e):.1f}" font-family="Inter8" font-size="{size}" fill="{col}" '
                  f'opacity="{e:.3f}" transform="translate({x + ww / 2:.1f},{y - size * 0.35:.1f}) scale({sc:.3f}) '
                  f'translate({-(x + ww / 2):.1f},{-(y - size * 0.35):.1f})">{word}</text>')
        fr['h']['QUOTE'] = q
        # the illustration (enters with a small rise at the card's start)
        ui = ease_out(clamp(t / 0.5))
        fr['h']['ILLO'] = f'<g transform="translate(0,{40 * (1 - ui):.1f})" opacity="{ui:.3f}">{c["illo"](t, T)}</g>'
        # the cutout: drops into the top-right corner on the name
        if c['cut']:
            ud = clamp((t - t_name + 0.15) / 0.4)
            y = 46 + cut_dh / 2 - 60 * (1 - ease_out(ud)) + 3 * math.sin(t * 1.3)
            rot = -3 + 4 * (1 - ease_out(ud))
            fr['t']['CUT'] = f'translate({1730},{y:.1f}) rotate({rot:.2f}) scale({lerp(1.08, 1.0, ease_out(ud)):.3f})'
            fr['o']['CUT'] = f'{ease_out(ud):.3f}'
        return fr

    S.write(frame)
    return S, c, a, b_audio, dur, wt, we, t_slot_end, frame


def render(key, test=None):
    S, c, a, b, dur, wt, we, se, frame = build(key)
    msg = (f'qc2_{key}: {dur:.2f} s vs slot {se:.2f} s ({dur - se:+.2f}); quote words {wt[0]:.2f}-{we:.2f} s; '
           f'narration {a:.2f}-{b:.2f} s of {c["stem"]}')
    print(msg, flush=True)
    stills = test or [max(0.5, wt[0] - 0.8), (wt[0] + we) / 2, we + 0.1, dur - 0.05]
    if test:
        # quick stills: a short ndjson with only those frames
        lines = open(os.path.join(S.dir, 'frames.ndjson')).read().splitlines()
        sel = [lines[min(len(lines) - 1, int(round(ts * FPS)))] for ts in stills]
        os.replace(os.path.join(S.dir, 'frames.ndjson'), os.path.join(S.dir, 'frames_all.ndjson'))
        open(os.path.join(S.dir, 'frames.ndjson'), 'w').write('\n'.join(sel) + '\n')
        S.nf = len(sel)
        fdir = S.frames(1)
        outs = []
        for i, ts in enumerate(stills):
            p = os.path.join(STILLS, f'qc2_{key}_test_{ts:05.2f}.png')
            os.replace(os.path.join(fdir, f'{i:04d}.png'), p)
            outs.append(p)
        return outs
    t0 = time.time()
    out = S.render(os.path.join(OUT, f'qc2_{key}.mp4'), audio=(os.path.join(AUDIO, c['stem'] + '.wav'), a, b), chunks=3)
    for ts in stills:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1',
                        os.path.join(STILLS, f'qc2_{key}_{ts:05.2f}.png')], check=True)
    msg += f' | render {time.time() - t0:.0f} s -> {out}'
    open(os.path.join(BUILD, 'render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    import shutil
    shutil.rmtree(os.path.join(S.dir, 'f'), ignore_errors=True)
    return out


if __name__ == '__main__':
    args = sys.argv[1:]
    test = None
    if '--test' in args:
        k = args.index('--test')
        test = [float(x) for x in args[k + 1:]]
        args = args[:k]
    for key in args or list(CARDS):
        print(render(key, test))
