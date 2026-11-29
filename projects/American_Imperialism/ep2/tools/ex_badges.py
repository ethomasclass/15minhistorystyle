"""Ep 2 badges: Ep 1's pitch badges (tools/vec_test.py badge(): the cut-corner slab, its shade, the flat icon, the orange
label strip) plus three new ones drawn the same way, and the two explainers that use them.

  badges        MARKETS / the Businessman (Ep 1, coins on orange)      NAVY / the Admiral (Ep 1, anchor on teal)
                READER  / ordinary Americans (new: a man in a plain cap reading the paper, ink on cream)
                PAPER   / the newspapers (new: a shouting front page on newsprint yellow)
                MAINE   / the Maine (new: the white battleship, a burst and a question mark, on steel grey)
                CUBA    / the Cuban flag on the same slab (only ever shown unlit)
  #6  badges_why    ch 5 "Plenty of Americans did want a war ... naval bases in the Caribbean": over a flat map of Cuba
                    the Businessman lands on the sugar belt (SUGAR), the Admiral drops an anchor on the Caribbean (BASES).
      badges_why_b  ch 5 "A lot of ordinary Americans had a simpler reason ... somebody ought to stop it": the same map
                    after Roosevelt's desk piece; the reader lands on Florida, HORROR AT THE CAMPS, the camps mark Cuba.
  #15 badges_return ch 11 "The war with Spain started with something real ... what should happen next": Ep 1's dark row,
                    each badge lighting on its words; the Cuban flag slab arrives at the end of the row and stays unlit.

  python tools/ex_badges.py [sheet] [why] [why_b] [return]       (default: all three explainers)
  python tools/ex_badges.py --stills why 3 6 9                    stills only (times in s into the piece)
Frames: ep2/build/ex_<name>/; clips and review stills: OUT (the USB SSD). The map is the episode's
one Caribbean sheet from ep2/tools/ex_maps.py (explainers A), imported, not edited.
"""
import json, math, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_style import *          # noqa: F401,F403
import ex_style as XS
import vkit as _vk
from kit import Stage, Camera, COMMON_DEFS, FPS, note   # noqa: F401
import vec_test as VT            # Ep 1's badge(), coins(), anchor()

KIT = _vk.KIT
NOTES = os.path.join(BUILD, 'EXPLAINERS_C_NOTES.md')

# ---------------------------------------------------------------- the badges (Ep 1 construction, unchanged)
DARK, DARK_D, DARK_I = '#2b2721', '#1f1c17', '#3b362e'          # Ep 1 tools/badges.py: the unlit slab
SIL = ('<filter id="sil"><feColorMatrix type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.21  0 0 0 0 0.18  0 0 0 1 0"/></filter>')
DIMF = ('<filter id="dimflag"><feColorMatrix type="matrix" values="0.07 0.07 0.07 0 0.026  0.065 0.065 0.065 0 0.023  '
        '0.058 0.058 0.058 0 0.019  0 0 0 1 0"/></filter>')
YEL, YEL_D = '#F2C14E', '#c8962a'          # newsprint yellow (the yellow press), only on the newspaper badge
STEEL, STEEL_D = '#9fb0b3', '#728488'      # the Maine's slab: navy steel grey
PAPER_W = '#fbf7ee'


def tablet(w, h, c):
    return VT.tablet(w, h, c)


def reader():
    """ordinary Americans: a man in a plain flat cap, the open paper held up in front of him (ink on cream)"""
    o = (f'<path d="M-92,112 Q-92,40 -40,26 L40,26 Q92,40 92,112 z" fill="{INK}"/>'                         # shoulders
         f'<rect x="-14" y="-6" width="28" height="36" fill="{INK}"/>'                                         # neck
         f'<circle cx="0" cy="-34" r="38" fill="{INK}"/>'                                                     # head
         f'<path d="M-36,-52 Q-38,-104 0,-106 Q38,-104 36,-52 z" fill="{INK}"/>'                               # a plain derby
         f'<path d="M-60,-46 Q-58,-58 -36,-56 L36,-56 Q58,-58 60,-46 Q40,-50 0,-50 Q-40,-50 -60,-46 z" fill="{INK}"/>'
         f'<path d="M-35,-60 L35,-60" stroke="#4a4a4a" stroke-width="7"/>'                                   # the band
         f'<path d="M-22,-70 Q-20,-96 2,-98" fill="none" stroke="#3a3a3a" stroke-width="5" stroke-linecap="round"/>')
    # the paper: two pages, fold down the middle, top edge tipped toward us, held at the top corners
    pg = 'M-104,6 L0,0 L104,6 L98,104 L0,98 L-98,104 z'
    o += (f'<path d="{pg}" fill="{PAPER_W}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
          f'<path d="M0,0 L0,98" stroke="{INK}" stroke-width="5"/>')
    for sx in (-1, 1):                                                                                   # headline + columns
        x0, x1 = (-88, -12) if sx < 0 else (12, 88)
        o += f'<path d="M{x0},{18 if sx < 0 else 14} L{x1},{14 if sx < 0 else 18}" stroke="{INK}" stroke-width="12"/>'
        for k in range(4):
            y = 40 + k * 15
            o += f'<path d="M{x0 + 2},{y + (2 if sx < 0 else 0)} L{x1 - (14 if k % 2 else 2)},{y + (0 if sx < 0 else 2)}" stroke="#8d877c" stroke-width="6"/>'
    o += f'<circle cx="-104" cy="12" r="13" fill="{INK}"/><circle cx="104" cy="12" r="13" fill="{INK}"/>'   # the hands
    return f'<g transform="translate(0,-8) scale(0.92)">{o}</g>'


def newspaper():
    """the papers: a front page shouting (headline bars, a picture box with a burst), a second sheet behind it"""
    o = (f'<g transform="rotate(7)"><rect x="-74" y="-92" width="148" height="186" fill="#d9cfb9" stroke="{INK}" stroke-width="6"/></g>'
         f'<g transform="rotate(-5)"><rect x="-80" y="-98" width="160" height="196" fill="{PAPER_W}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
         f'<rect x="-64" y="-84" width="128" height="20" fill="{INK}"/>'                                    # masthead
         f'<rect x="-64" y="-58" width="128" height="4" fill="{INK}"/>'
         f'<rect x="-64" y="-46" width="128" height="22" fill="{INK}"/>'                                    # the big headline
         f'<rect x="-64" y="-18" width="96" height="16" fill="{INK}"/>'
         f'<rect x="-64" y="6" width="70" height="62" fill="none" stroke="{INK}" stroke-width="6"/>'         # picture box
         f'<path d="M-29,14 L-24,28 L-10,22 L-18,36 L-4,44 L-20,46 L-18,60 L-29,50 L-40,60 L-38,46 L-54,44 L-40,36 L-48,22 L-34,28 z" fill="{OR}"/>'
         + ''.join(f'<rect x="16" y="{8 + k * 12}" width="{48 - (k % 2) * 12}" height="6" fill="#8d877c"/>' for k in range(5))
         + f'<rect x="-64" y="76" width="128" height="6" fill="#8d877c"/></g>')
    return o


def maine_ship(hull=CREAM, ink=INK):
    """the Maine side-on, bow to the left: white hull, buff funnels drawn in ink, two military masts, ram bow"""
    return (f'<path d="M-104,10 L104,10 L96,34 L-86,34 Q-100,30 -104,10 z" fill="{hull}" stroke="{ink}" stroke-width="5" stroke-linejoin="round"/>'
            f'<rect x="-90" y="26" width="184" height="8" fill="{ink}"/>'                                       # boot topping
            f'<rect x="-62" y="-8" width="120" height="20" fill="{hull}" stroke="{ink}" stroke-width="5"/>'      # superstructure
            f'<rect x="-50" y="-4" width="26" height="12" fill="{ink}"/><rect x="26" y="-4" width="24" height="12" fill="{ink}"/>'  # turrets
            f'<rect x="-14" y="-40" width="14" height="34" fill="{ink}"/><rect x="8" y="-40" width="14" height="34" fill="{ink}"/>'  # funnels
            f'<rect x="-40" y="-62" width="6" height="56" fill="{ink}"/><rect x="40" y="-56" width="6" height="50" fill="{ink}"/>'   # masts
            f'<rect x="-46" y="-40" width="18" height="8" fill="{ink}"/><rect x="34" y="-36" width="18" height="8" fill="{ink}"/>')  # fighting tops


def maine():
    """an explosion nobody understood: the ship on the water, a burst over it with a question mark"""
    burst = ' '.join(f'{(54 if k % 2 == 0 else 30) * math.cos(k * math.pi / 8):.1f},{(54 if k % 2 == 0 else 30) * math.sin(k * math.pi / 8):.1f}'
                     for k in range(16))
    return (f'<g transform="translate(18,-58)"><polygon points="{burst}" fill="{OR}"/>'
            f'<text x="0" y="17" font-family="\'Inter8\'" font-size="50" fill="{INK}" text-anchor="middle">?</text></g>'
            f'<g transform="translate(0,34)">{maine_ship()}</g>'
            f'<path d="M-96,84 Q-80,76 -64,84 T-32,84 T0,84 T32,84 T64,84 T96,84" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')


def cuba_face():
    """the Cuban flag on the slab's face: five stripes, the triangle at the hoist, the white star (clipped to the slab)"""
    cid = 'cubaclip'
    o = f'<clipPath id="{cid}"><path d="{tablet(124, 124, 30)}"/></clipPath><g clip-path="url(#{cid})">'
    for i in range(5):
        o += f'<rect x="-124" y="{-124 + i * 49.6:.1f}" width="248" height="50.6" fill="{"#2d4f96" if i % 2 == 0 else CREAM}"/>'
    o += '<path d="M-124,-124 L64,0 L-124,124 z" fill="#d23a2f"/>'
    star = ' '.join(f'{(30 if k % 2 == 0 else 12) * math.sin(k * math.pi / 5):.1f},{-(30 if k % 2 == 0 else 12) * math.cos(k * math.pi / 5):.1f}'
                    for k in range(10))
    o += f'<polygon points="{star}" fill="{CREAM}" transform="translate(-62,2)"/></g>'
    o += f'<path d="M124,-94 L124,94 L94,124 L-94,124 Z" fill="#000" opacity="0.12"/>'
    return o


# fill, shade, icon, label for the strip
BADGES = {
    'markets': (OR, OR_D, VT.coins()),          # Ep 1: the Businessman
    'navy': (TE, TE_D, VT.anchor()),            # Ep 1: the Admiral
    'reader': (CREAM, BONE_D, reader()),        # new: ordinary Americans
    'paper': (YEL, YEL_D, newspaper()),         # new: the newspapers
    'maine': (STEEL, STEEL_D, maine()),         # new: the Maine
}


def badge_lit(key):
    fill, shade, icon = BADGES[key]
    return VT.badge(fill, shade, icon)


def badge_dark(key):
    """Ep 1's unlit badge: the dark slab and the icon as a flat dark silhouette of itself"""
    if key == 'cuba':
        return (f'<path d="{tablet(124, 124, 30)}" fill="{DARK_D}" transform="translate(6,8)"/>'
                f'<g style="filter:url(#dimflag)">{cuba_face()}</g>'
                f'<path d="{tablet(124, 124, 30)}" fill="none" stroke="{DARK_D}" stroke-width="3"/>')
    icon = BADGES[key][2]
    return VT.badge(DARK, DARK_D, f'<g opacity="0.9" style="filter:url(#sil)">{icon}</g>')


def badge_at(key, lit):
    """lit 0..1: the dark slab crossfades to the badge's colour (Ep 1 badges.badge_at)"""
    if key == 'cuba' or lit <= 0:
        return badge_dark(key)
    if lit >= 1:
        return badge_lit(key)
    return badge_dark(key) + f'<g opacity="{lit:.3f}">{badge_lit(key)}</g>'


# ---------------------------------------------------------------- reading-time register
class Reads:
    def __init__(self):
        self.items = []

    def add(self, text, t_in, t_out=None, key=False, size=38):
        self.items.append(dict(text=text, t_in=t_in, t_out=t_out, key=key, size=size))

    def need(self, it):
        return max(read_time(it['text']), 4.0 if it['key'] else 0.0)

    def min_end(self):
        return max([it['t_in'] + self.need(it) for it in self.items if it['t_out'] is None] + [0.0])

    def table(self, dur):
        rows, bad = [], []
        for it in self.items:
            out = dur if it['t_out'] is None else it['t_out']
            have, need = out - it['t_in'], self.need(it)
            ok = have >= need - 1e-3 and it['size'] >= MIN_LABEL_PX
            rows.append(f"| {it['text']} | {it['size']} px | {have:.2f} s | {need:.2f} s{' (key)' if it['key'] else ''} | {'ok' if ok else 'SHORT'} |")
            if not ok:
                bad.append(it['text'])
        if bad:
            raise SystemExit('reading-time rule broken: ' + '; '.join(bad))
        return rows


# ---------------------------------------------------------------- stage and finish
EXTRA_DEFS = ('<filter id="bsh" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="9"/></filter>'
              '<filter id="bsh2" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="3"/></filter>'
              '<radialGradient id="pool" cx="50%" cy="46%" r="62%"><stop offset="0" stop-color="#fff6e0" stop-opacity="0.06"/>'
              '<stop offset="1" stop-color="#fff6e0" stop-opacity="0"/></radialGradient>')


def stage_c(name, dur, desk=True):
    S = Stage(name, dur, bg='#16140f', press=False, grain=0.35)
    S.dir = os.path.join(BUILD, name)
    if os.path.isdir(os.path.join(S.dir, 'f')):
        shutil.rmtree(os.path.join(S.dir, 'f'))
    os.makedirs(S.dir, exist_ok=True)
    S.defs += [COMMON_DEFS.replace('stdDeviation="14"', 'stdDeviation="10"'), _vk.DESK_GRAD, SIL, DIMF, EXTRA_DEFS]
    if desk:
        S.world.append(_vk.desk())
    return S


def finish(S, frame, stem, a, b, still_ts, audio_fade=0.25):
    """frames -> the kit finish -> the narration stem[a:b] under it (silence after b if the clip runs long) -> OUT, stills"""
    S.write(frame)
    print('render', S.name, flush=True)
    subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), S.dir], check=True, capture_output=True)
    silent = os.path.join(S.dir, 'silent.mp4')
    subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), S.dir, silent], check=True, capture_output=True)
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, S.name + '.mp4')
    wav = os.path.join(XS.EP2, 'public', 'audio', stem + '.wav')
    fl = f'[1:a]atrim=0:{b - a:.3f},asetpts=N/SR/TB,afade=t=out:st={max(0, b - a - audio_fade):.3f}:d={audio_fade},apad[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-ss', f'{a:.3f}', '-i', wav, '-filter_complex', fl,
                    '-map', '0:v', '-map', '[v]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{S.dur:.3f}', out], check=True)
    for ts in still_ts:
        k = min(int(round(ts * FPS)), int(round(S.dur * FPS)) - 1)
        shutil.copy(os.path.join(S.dir, 'f', f'{k:04d}.png'), os.path.join(OUT, f'{S.name}_{ts:05.2f}.png'))
    print('clip', out, round(S.dur, 2), 's', flush=True)
    return out


def still_only(S, frame, ts):
    S.write(frame)
    fn = os.path.join(S.dir, 'frames.ndjson')
    lines = open(fn).read().splitlines()
    open(fn, 'w').write('\n'.join(lines[min(len(lines) - 1, int(round(t * FPS)))] for t in ts) + '\n')
    subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), S.dir], check=True, capture_output=True)
    outs = []
    for i, t in enumerate(ts):
        p = os.path.join(S.dir, f'still_{t:05.2f}.png')
        shutil.move(os.path.join(S.dir, 'f', f'{i:04d}.png'), p)
        outs.append(p)
    return outs


def cam_tf(cam, t):
    x, y, z, r = cam.at(t)
    return f'translate(960 540) rotate({r:.3f}) scale({z:.5f}) translate({-x:.2f} {-y:.2f})'


# ---------------------------------------------------------------- the map: the episode's one Caribbean sheet (ex_maps.py)
import ex_maps as XM            # explainers A's module (the shared sheet, its camera, place names, strips); not edited here


def landed(x, y, s, body, lift, rot=0.0, op=1.0):
    """a badge over the map: lift 1 = in the air (bigger, the shadow wide and far), 0 = down (a tight contact shadow)"""
    if s <= 0.001 or op <= 0.001:
        return ''
    k = s * (1 + 0.22 * lift)
    sh = (f'<path d="{tablet(124, 124, 30)}" fill="#000" opacity="{0.5 - 0.2 * lift:.3f}" filter="url(#bsh)" '
          f'transform="translate({x + 10 + 50 * lift:.1f},{y + 16 + 70 * lift:.1f}) scale({s * (1 + 0.1 * lift):.4f})"/>')
    return f'<g opacity="{op:.3f}">' + sh + g(x, y, k, body, rot=rot) + '</g>'


def flight(tq, t0, p0, p1, d=0.75):
    """position, lift and tilt of a badge flying p0 -> p1 from t0 (stepped time), landing with a small settle"""
    u = clamp((tq - t0) / d)
    e = _vk.ease_io(u)
    x = p0[0] + (p1[0] - p0[0]) * e
    y = p0[1] + (p1[1] - p0[1]) * e - 90 * math.sin(math.pi * e)
    lift = 1.0 if u < 0.7 else 1 - ease_out((u - 0.7) / 0.3)
    rot = 8 * (1 - e) - 3 * math.sin(math.pi * e)
    land_t = tq - (t0 + d)
    bump = 1.0 if land_t < 0 else 1 - 0.06 * math.exp(-land_t * 9) * math.cos(land_t * 30)
    return x, y, lift, rot, bump


def sugar_hatch(m, cuba_d):
    """the sugar belt (Matanzas to Santa Clara and Cienfuegos): orange hatching clipped to the island (world px)"""
    x0, y0 = m.xy(-82.1, 23.4)
    x1, y1 = m.xy(-79.1, 21.6)
    sp = 5.4
    lines = ''.join(f'<line x1="{x0 + i * sp:.1f}" y1="{y1:.1f}" x2="{x0 + i * sp + (y1 - y0) * 0.5:.1f}" y2="{y0:.1f}"/>'
                    for i in range(-14, int((x1 - x0) / sp) + 2))
    return (f'<clipPath id="sugarclip"><path d="{cuba_d}"/></clipPath><g id="sugarh" opacity="0" clip-path="url(#sugarclip)">'
            f'<g stroke="{OR}" stroke-width="1.9">{lines}</g></g>')


def anchor_pin(c=TE):
    """a small anchor standing on the water (Ep 1's anchor drawn in teal, on a dark disc)"""
    return f'<circle r="44" fill="#1e1c18" stroke="{c}" stroke-width="5"/><g transform="scale(0.42)">{VT.anchor(c)}</g>'


def qline(p0, c, p1, prog, color=TE, w=7, dash='16 12'):
    """a dashed teal line along a quadratic curve, drawn on up to prog"""
    if prog <= 0:
        return ''
    n = max(2, int(40 * clamp(prog)))
    pts = []
    for i in range(n + 1):
        u = clamp(prog) * i / n
        pts.append(((1 - u) ** 2 * p0[0] + 2 * u * (1 - u) * c[0] + u * u * p1[0], (1 - u) ** 2 * p0[1] + 2 * u * (1 - u) * c[1] + u * u * p1[1]))
    pl = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return (f'<polyline points="{pl}" fill="none" stroke="#0d0c09" stroke-width="{w + 6}" stroke-dasharray="{dash}" '
            f'stroke-linecap="round" opacity="0.6"/>'
            f'<polyline points="{pl}" fill="none" stroke="{color}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round"/>')


def camp_icon():
    """a guarded camp: a dark square inside a dotted fence, a watchtower post at one corner"""
    return (f'<rect x="-21" y="-21" width="42" height="42" fill="#0d0c09" opacity="0.35" transform="translate(3,4)"/>'
            f'<rect x="-21" y="-21" width="42" height="42" fill="none" stroke="{CREAM}" stroke-width="3.5" stroke-dasharray="5 4"/>'
            f'<rect x="-14" y="-14" width="28" height="28" fill="{INK}"/>'
            + ''.join(f'<rect x="{-10 + i * 8}" y="-6" width="5" height="12" fill="{CORAL_D}"/>' for i in range(3))
            + f'<rect x="16" y="-34" width="6" height="22" fill="{INK}"/><rect x="11" y="-38" width="16" height="7" fill="{INK}"/>')


W5 = 'ch05_pushed'
LL_SUGAR, LL_ADM, LL_ANCH, LL_READ = (-80.75, 22.45), (-80.6, 19.3), (-78.4, 19.15), (-80.95, 26.35)
CAMPS = [(-83.70, 22.42), (-82.36, 23.13), (-81.58, 23.04), (-79.44, 21.93), (-77.92, 21.38)]
VIEW = (-79.6, 23.0, 2.3)                     # lon, lat, zoom: Florida to Hispaniola, Cuba in the middle


def map_stage(name, dur, us_on=0.0):
    S = stage2(name, dur, grain=0.3, bg=False)
    if os.path.isdir(os.path.join(S.dir, 'f')):
        shutil.rmtree(os.path.join(S.dir, 'f'))
    S.defs += [SIL, DIMF, EXTRA_DEFS]
    m = XM.Carib()
    cuba = m.land_path(XM.CUBA_BOX)
    land = m.land_path()
    fills = (f'<path d="{cuba}" fill="{CORAL}" stroke="{CORAL_D}" stroke-width="1.5"/>'
             f'<clipPath id="usclip"><path d="{m.poly(XM.US_CLIP)}"/></clipPath>'
             f'<g id="usfill" opacity="{us_on}"><path d="{land}" fill="{TEAL}" clip-path="url(#usclip)"/></g>'
             + sugar_hatch(m, cuba))
    S.world.append(f'<g id="DESK">{XM.desk_big()}</g><g id="SHEET">{XM.sheet_svg(S, m, fills)}</g>')
    S.over.append('<g id="ov"></g>')
    return S, m


def map_labels(cs, m):
    fx, fy = cs.p(m.xy(-81.45, 27.55))
    cx, cy = cs.p(m.xy(-77.0, 20.75))
    return XM.place(fx + 12, fy, 'FLORIDA', 32) + XM.T(cx, cy, 'CUBA', 34, 'Plex', INK, 'middle', ls=8, op=0.85)


# ================================================================ #6 badges_why (part A)
def seg_why():
    W0 = Words2(W5)
    a = W0.at('Plenty of Americans') - 0.35
    slot_b = W0.at('The loudest voice')
    Wd = Words2(W5, t0=a)
    T_AM, T_IN = Wd.at('Americans'), Wd.at('different reasons')
    T_SUG, T_PLANT = Wd.at('sugar'), Wd.at('plantations')
    T_NAV, T_BASES = Wd.at('naval bases'), Wd.at('bases')
    R = Reads()
    R.add('FLORIDA', 0.0, size=32)
    R.add('CUBA', 0.0, size=34)
    R.add('SUGAR', T_SUG + 0.15 + 0.27, size=44)
    R.add('BASES', T_BASES + 0.27, size=44)
    dur = max(slot_b - a, R.min_end() + 0.3)
    S, m = map_stage('ex_badges_why_a', dur)
    c0 = m.xy(VIEW[0], VIEW[1])
    cam = XM.Cam([(0, c0[0] + 4, c0[1] - 6, VIEW[2]), (T_SUG, c0[0] - 4, c0[1] + 2, VIEW[2] * 1.03),
                  (dur, c0[0] - 10, c0[1] + 14, VIEW[2] * 1.07)])
    hold_m, hold_n = (1480, 330), (1680, 420)          # both badges pop in over the sea north of Hispaniola first
    start = (2060, 420)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        P = lambda ll: cs.p(m.xy(*ll))
        o = map_labels(cs, m)
        # the anchor the Admiral drops on the Caribbean
        ta = T_NAV + 0.95
        if t >= ta:
            ax, ay = P(LL_ANCH)
            u = (tq - ta) / 0.3
            dy = -70 * (1 - ease_out(clamp(u), 2))
            if 1 <= u < 3.4:
                r = 46 + (u - 1) * 22
                o += (f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="{r:.1f}" ry="{r * 0.45:.1f}" fill="none" stroke="{TE}" '
                      f'stroke-width="3" opacity="{0.8 * (1 - (u - 1) / 2.4):.3f}"/>')
            o += g(ax, ay + dy, pop(t, ta, 0.3), anchor_pin())
        for key, hold, tgo, dest in (('markets', hold_m, T_SUG - 0.25, P(LL_SUGAR)), ('navy', hold_n, T_NAV - 0.2, P(LL_ADM))):
            tin = T_IN + (0.12 if key == 'navy' else 0.0)
            if t < tin:
                continue
            e = ease_out(clamp((tq - tin) / 0.5))
            x, y = start[0] + (hold[0] - start[0]) * e, start[1] + (hold[1] - start[1]) * e
            lift, rot, bump = 1.0, 6 * (1 - e), 1.0
            if t >= tgo:
                x, y, lift, rot, bump = flight(tq, tgo, hold, dest)
            o += landed(x, y, 0.6 * bump, badge_lit(key), lift, rot)
        if t >= T_SUG + 0.15:
            x, y = P(LL_SUGAR)
            o += XM.strip(x, y + 128, 'Sugar', 44, (tq - T_SUG - 0.15) / 0.27, anchor='middle')
        if t >= T_BASES:
            x, y = P(LL_ADM)
            o += XM.strip(x, y + 128, 'Bases', 44, (tq - T_BASES) / 0.27, anchor='middle')
        return {'t': {'SHEET': cs.tf, 'DESK': XM.desk_tf(cs, 0.4, c0[0], c0[1])}, 'h': {'ov': o},
                'o': {'usfill': f'{0.30 * ease((t - T_AM + 0.1) / 0.8):.3f}', 'sugarh': f'{0.9 * ease((tq - T_PLANT + 0.35) / 0.6):.3f}'}}
    info = dict(slot=slot_b - a, dur=dur, reads=R.table(dur), a=a, b=a + dur)
    return S, frame, W5, a, a + dur, info


def seg_why_b():
    W0 = Words2(W5)
    a = W0.at('A lot of ordinary') - 0.3
    slot_b = W0.at('President McKinley tried')
    Wd = Words2(W5, t0=a)
    T_ORD = Wd.at('ordinary Americans')
    T_THEY, T_TERR = Wd.at('They thought'), Wd.at('terrible')
    T_90 = Wd.at('ninety miles')
    R = Reads()
    R.add('FLORIDA', 0.0, size=32)
    R.add('CUBA', 0.0, size=34)
    R.add('HORROR AT THE CAMPS', T_THEY + 0.3, key=True, size=44)
    dur = max(slot_b - a, R.min_end() + 0.3)
    S, m = map_stage('ex_badges_why_b', dur, us_on=0.30)
    c0 = m.xy(VIEW[0], VIEW[1])
    cam = XM.Cam([(0, c0[0] + 2, c0[1] - 4, VIEW[2] * 1.01), (T_ORD + 0.8, c0[0] - 6, c0[1] - 10, VIEW[2] * 1.04),
                  (dur, c0[0] - 16, c0[1] - 22, VIEW[2] * 1.09)])
    start = (1300, -220)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        P = lambda ll: cs.p(m.xy(*ll))
        o = map_labels(cs, m)
        # the earlier reasons stay on the map, half lit
        ax, ay = P(LL_ANCH)
        o += g(ax, ay, 1.0, anchor_pin(), op=0.55)
        o += landed(*P(LL_SUGAR), 0.6, badge_at('markets', 0.5), 0) + landed(*P(LL_ADM), 0.6, badge_at('navy', 0.5), 0)
        # the camps, one by one across the island
        for i, ll in enumerate(CAMPS):
            tc = T_TERR + i * 0.17
            if t >= tc:
                x, y = P(ll)
                o += g(x, y, pop(t, tc, 0.3), camp_icon())
        rx, ry = P(LL_READ)
        if t >= T_90:                       # ninety miles: the reader's line of sight to Havana
            hx, hy = P(XM.PL['Havana'])
            p = ease_out((tq - T_90) / 0.9)
            x0, y0, x1, y1 = rx - 30, ry + 84, hx + 4, hy - 26
            o += qline((x0, y0), ((x0 + x1) / 2 - 70, (y0 + y1) / 2), (x1, y1), p)
        if t >= T_ORD:
            x, y, lift, rot, bump = flight(tq, T_ORD, start, (rx, ry), d=0.8)
            o += landed(x, y, 0.62 * bump, badge_lit('reader'), lift, rot)
        if t >= T_THEY:
            o += XM.strip(rx + 100, ry + 14, 'Horror at the camps', 44, (tq - T_THEY) / 0.3)
        return {'t': {'SHEET': cs.tf, 'DESK': XM.desk_tf(cs, 0.4, c0[0], c0[1])}, 'h': {'ov': o}, 'o': {'sugarh': '0.35'}}
    info = dict(slot=slot_b - a, dur=dur, reads=R.table(dur), a=a, b=a + dur)
    return S, frame, W5, a, a + dur, info


def seg_why_full():
    """#6 final (Ellis, Nov 27: all three voices for war): "Plenty of Americans did want a war" through "somebody ought to
    stop it". SUGAR and BASES land and stay lit and labelled through Roosevelt's line (the upper right is left clear for
    his desk photo), then the ordinary-Americans badge lands on Florida, HORROR AT THE CAMPS, and all three hold together."""
    W0 = Words2(W5)
    a = W0.at('Plenty of Americans') - 0.35
    b_end = W0.end('ought to stop it')
    Wd = Words2(W5, t0=a)
    T_AM, T_IN = Wd.at('Americans'), Wd.at('different reasons')
    T_SUG, T_PLANT = Wd.at('sugar'), Wd.at('plantations')
    T_NAV, T_BASES = Wd.at('naval bases'), Wd.at('bases')
    T_ORD = Wd.at('ordinary Americans')
    T_THEY, T_TERR = Wd.at('They thought'), Wd.at('terrible')
    T_90 = Wd.at('ninety miles')
    R = Reads()
    R.add('FLORIDA', 0.0, size=32)
    R.add('CUBA', 0.0, size=34)
    R.add('SUGAR', T_SUG + 0.15 + 0.27, size=44)
    R.add('BASES', T_BASES + 0.27, size=44)
    t_h = T_THEY + 0.3
    R.add('HORROR AT THE CAMPS', t_h, key=True, size=44)
    # all three together: from the moment the last is fully shown, the reading time of all three labels at once
    together = max(4.0, read_time('SUGAR BASES HORROR AT THE CAMPS'))
    R.add('SUGAR BASES HORROR AT THE CAMPS (all three together)', t_h, key=True, size=44)
    dur = max(b_end - a + 0.4, t_h + together + 0.3)
    S, m = map_stage('ex_badges_why', dur)
    c0 = m.xy(VIEW[0], VIEW[1])
    cam = XM.Cam([(0, c0[0] + 4, c0[1] - 6, VIEW[2]), (T_SUG, c0[0] - 4, c0[1] + 2, VIEW[2] * 1.03),
                  (T_BASES + 1.5, c0[0] - 8, c0[1] + 8, VIEW[2] * 1.05),
                  (T_ORD - 0.5, c0[0] - 2, c0[1] + 2, VIEW[2] * 1.04),        # Roosevelt's line: a slow, even hold
                  (T_ORD + 1.0, c0[0] - 4, c0[1] - 4, VIEW[2] * 1.045),
                  (dur, c0[0] - 8, c0[1] - 4, VIEW[2] * 1.06)])
    hold_m, hold_n = (1480, 330), (1680, 420)
    start, start_r = (2060, 420), (1300, -220)

    def frame(t):
        tq = step12(t)
        cs = cam.state(t)
        P = lambda ll: cs.p(m.xy(*ll))
        o = map_labels(cs, m)
        ta = T_NAV + 0.95
        if t >= ta:
            ax, ay = P(LL_ANCH)
            u = (tq - ta) / 0.3
            dy = -70 * (1 - ease_out(clamp(u), 2))
            if 1 <= u < 3.4:
                r = 46 + (u - 1) * 22
                o += (f'<ellipse cx="{ax:.1f}" cy="{ay:.1f}" rx="{r:.1f}" ry="{r * 0.45:.1f}" fill="none" stroke="{TE}" '
                      f'stroke-width="3" opacity="{0.8 * (1 - (u - 1) / 2.4):.3f}"/>')
            o += g(ax, ay + dy, pop(t, ta, 0.3), anchor_pin())
        for i, ll in enumerate(CAMPS):                       # the camps, under the badges
            tc = T_TERR + i * 0.17
            if t >= tc:
                x, y = P(ll)
                o += g(x, y, pop(t, tc, 0.3), camp_icon())
        rx, ry = P(LL_READ)
        if t >= T_90:
            hx, hy = P(XM.PL['Havana'])
            p = ease_out((tq - T_90) / 0.9)
            x0, y0, x1, y1 = rx - 30, ry + 84, hx + 4, hy - 26
            o += qline((x0, y0), ((x0 + x1) / 2 - 70, (y0 + y1) / 2), (x1, y1), p)
        for key, hold, tgo, dest in (('markets', hold_m, T_SUG - 0.25, P(LL_SUGAR)), ('navy', hold_n, T_NAV - 0.2, P(LL_ADM))):
            tin = T_IN + (0.12 if key == 'navy' else 0.0)
            if t < tin:
                continue
            e = ease_out(clamp((tq - tin) / 0.5))
            x, y = start[0] + (hold[0] - start[0]) * e, start[1] + (hold[1] - start[1]) * e
            lift, rot, bump = 1.0, 6 * (1 - e), 1.0
            if t >= tgo:
                x, y, lift, rot, bump = flight(tq, tgo, hold, dest)
            o += landed(x, y, 0.6 * bump, badge_lit(key), lift, rot)
        if t >= T_SUG + 0.15:
            x, y = P(LL_SUGAR)
            o += XM.strip(x, y + 128, 'Sugar', 44, (tq - T_SUG - 0.15) / 0.27, anchor='middle')
        if t >= T_BASES:
            x, y = P(LL_ADM)
            o += XM.strip(x, y + 128, 'Bases', 44, (tq - T_BASES) / 0.27, anchor='middle')
        if t >= T_ORD:
            x, y, lift, rot, bump = flight(tq, T_ORD, start_r, (rx, ry), d=0.8)
            o += landed(x, y, 0.62 * bump, badge_lit('reader'), lift, rot)
        if t >= T_THEY:
            o += XM.strip(rx + 100, ry + 14, 'Horror at the camps', 44, (tq - T_THEY) / 0.3)
        return {'t': {'SHEET': cs.tf, 'DESK': XM.desk_tf(cs, 0.4, c0[0], c0[1])}, 'h': {'ov': o},
                'o': {'usfill': f'{0.30 * ease((t - T_AM + 0.1) / 0.8):.3f}', 'sugarh': f'{0.9 * ease((tq - T_PLANT + 0.35) / 0.6):.3f}'}}
    slot = Words2(W5).at('President McKinley tried') - a
    info = dict(slot=slot, dur=dur, reads=R.table(dur), a=a, b=a + dur)
    return S, frame, W5, a, b_end, info


# ================================================================ #15 badges_return
W11 = 'ch11_back_to_the_question'
ROW15 = ['reader', 'navy', 'markets', 'paper', 'maine', 'cuba']
SP15 = 280
X15 = [960 + (i - 2.5) * SP15 for i in range(6)]
Y15, S15 = 525, 0.95


def seg_return():
    W0 = Words2(W11)
    a = W0.at('The war with Spain') - 0.3
    slot_b = W0.at('So was it a betrayal')
    Wd = Words2(W11, t0=a)
    t_in = Wd.at('The war with Spain')
    LIT = {'reader': (Wd.at('read about the camps'), ['HORROR AT', 'THE CAMPS']),
           'navy': (Wd.at('bases'), ['BASES']),
           'markets': (Wd.at('markets'), ['MARKETS ']),
           'paper': (Wd.at('papers'), ['READERS ']),
           'maine': (Wd.at('explosion'), ['THE MAINE'])}
    T_CUBA, T_ASK = Wd.at('the Cubans it was'), Wd.at("weren't asked")
    T_REAL, T_PUSH = Wd.at('something real'), Wd.at('also pushed')
    R = Reads()
    for k, (tl, lines) in LIT.items():
        R.add(' '.join(lines).strip(), tl + 0.27, size=38)
    R.add('something real', T_REAL + 0.8, size=62)
    R.add('also pushed', T_PUSH + 0.7, size=62)
    dur = max(slot_b - a - 0.05, R.min_end() + 0.3)
    S = stage_c('ex_badges_return', dur)
    S.world.append('<g id="ov"></g>')

    def frame(t):
        tq = step12(t)
        o = ''
        # the row of five sits centred; when the Cuban slab comes in, the row makes room at its end
        shift = -SP15 / 2 * _vk.ease_io((tq - T_CUBA) / 0.6) if t >= T_CUBA else 0.0
        for i, key in enumerate(ROW15):
            x = X15[i] + SP15 / 2 + shift
            if key == 'cuba':
                if t < T_CUBA:
                    continue
                u = clamp((tq - T_CUBA - 0.1) / 0.6)
                e = ease_out(u)
                xx = 2140 + (x - 2140) * e
                o += g(xx, Y15, S15, badge_at('cuba', 0), rot=7 * (1 - e))
                continue
            s = pop(t, t_in + i * 0.1)
            tl, lines = LIT[key]
            lit = clamp((tq - tl) / 0.17) if t >= tl else 0.0
            if s > 0:
                bump = 1 + 0.08 * (1 - clamp((tq - tl) / 0.3)) if t >= tl else 1.0
                o += g(x, Y15, s * bump * S15, badge_at(key, lit))
            if t >= tl:
                for j, ln in enumerate(lines):
                    sz = 38
                    wch = sz * 0.62 * len(ln) + sz * 0.5
                    o += highlight(x - wch / 2, 740 + j * 52, ln, sz, prog=(tq - tl - j * 0.12) / 0.27, rot=-2)
        # what the narration sets them against, in Ep 1's teal hand above the row
        if t >= T_REAL:
            o += note(X15[0] + SP15 / 2 + shift - 124 * S15, 335, 'something real', 40, TE, prog=(tq - T_REAL) / 0.8, anchor='start')
        if t >= T_PUSH:
            o += note((X15[1] + X15[4]) / 2 + SP15 / 2 + shift, 335, 'also pushed', 40, TE, prog=(tq - T_PUSH) / 0.7, anchor='middle')
            p = ease_out((tq - T_PUSH - 0.4) / 0.5)
            if p > 0:
                x0, x1 = X15[1] + SP15 / 2 + shift - 100, X15[4] + SP15 / 2 + shift + 100
                xm = (x0 + x1) / 2
                o += (f'<path d="M{xm - (xm - x0) * p:.0f},387 L{xm + (x1 - xm) * p:.0f},387" stroke="{TE}" stroke-width="6" stroke-linecap="round"/>'
                      + ''.join(f'<path d="M{xx:.0f},387 L{xx:.0f},{387 + 18 * p:.0f}" stroke="{TE}" stroke-width="6" stroke-linecap="round"/>'
                                for xx in (x0, x1)))
        # Ep 1's calm push; once the Cuban slab is in, a touch toward the end of the row
        z = 1 + 0.025 * clamp(t / dur)
        k = ease((t - T_ASK + 0.3) / 1.6)
        z += 0.02 * k
        return {'h': {'ov': f'<g transform="translate(960,540) scale({z:.4f}) translate(-960,-540)">{o}</g>'}}
    info = dict(slot=slot_b - a, dur=dur, reads=R.table(dur), a=a, b=a + dur)
    return S, frame, W11, a, a + dur, info


# ================================================================ a sheet: Ep 1's two and the three new ones, lit and unlit
def seg_sheet():
    S = stage_c('ex_badges_sheet', 1 / FPS)
    S.world.append('<g id="ov"></g>')
    keys = ['markets', 'navy', 'reader', 'paper', 'maine', 'cuba']

    def frame(t):
        o = ''
        for i, k in enumerate(keys):
            x = 960 + (i - 2.5) * 290
            o += g(x, 300, 1.0, badge_at(k, 1))
            o += g(x, 720, 1.0, badge_at(k, 0))
        return {'h': {'ov': o}}
    return S, frame, None, 0, 0, {}


SEGS = {'why': seg_why_full, 'why_a': seg_why, 'why_b': seg_why_b, 'return': seg_return, 'sheet': seg_sheet}
STILLS = {'why': None, 'why_b': None, 'return': None}


def log(name, info, out):
    rows = info['reads']
    over = info['dur'] - info['slot']
    body = (f"\n### {name}  ({info['a']:.2f}-{info['b']:.2f} s of the chapter)\n- length {info['dur']:.2f} s, narration slot "
            f"{info['slot']:.2f} s, {'overrun ' + format(over, '.2f') + ' s' if over > 0.05 else 'within the slot'}\n- clip `{out}`\n"
            "| text | size | on screen | needs | |\n|---|---|---|---|---|\n" + '\n'.join(rows) + '\n')
    return body


if __name__ == '__main__':
    args = sys.argv[1:]
    if args and args[0] == '--stills':
        S, frame, *_ = SEGS[args[1]]()
        for p in still_only(S, frame, [float(x) for x in args[2:]]):
            print(p)
        sys.exit()
    keys = args or ['why', 'why_b', 'return']
    for k in keys:
        S, frame, stem, a, b, info = SEGS[k]()
        if k == 'sheet':
            for p in still_only(S, frame, [0.0]):
                print(p)
            continue
        d = info['dur']
        ts = [round(d * f, 2) for f in (0.25, 0.5, 0.75, 0.98)]
        out = finish(S, frame, stem, a, b, ts)
        print(log(S.name, info, out))
