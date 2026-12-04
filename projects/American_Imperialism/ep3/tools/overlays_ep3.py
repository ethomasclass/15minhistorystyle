"""Ep 3 overlays (owner C, Dec 2, 2026; NEW): small 2D graphics laid over 3D shots, rendered TRANSPARENT through Ep 2's
ex_overlay.mjs (imported as is) and written as ProRes 4444 with alpha to C:/15minhistory_renders/ep3/renders/2d/overlay/.
Every time is a word time from the chapter's words.json (Words3), so re-voicing moves them. Each clip starts at the
slot's start (`a`, printed); the edit lays it on the 3D shot from that narration time. A contact sheet shows the overlay
over a mid-grey plate.

  #34 ov_two_thirds  ch 6   2/3 NEEDED, upper right, on "two-thirds of the Senate", held to the chapter's end
  #36 ov_tally       ch 7   YEA 57 / NAY 27, then NEEDED 56 beside the 57, lower third
  #37 cap_two_days   ch 7   TWO DAYS EARLIER, Special Elite, centred (for S4's black)
  #57 ov_borrinaga   ch 10  credit card, lower left: ROLANDO BORRINAGA / Filipino historian
  #63 ov_christmas   ch 11  a paper calendar card turns to DEC 25; tape MOVE INSIDE, OR LOSE THEM
  #82 ov_june12      ch 15  JUNE 12 in the title face on K6's sky; tape PROCLAMATION NO. 28, 1962

  python -X utf8 overlays_ep3.py [name ...]
"""
import os, shutil, subprocess, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex_style3 as X3
from ex_maps import *            # noqa: F401,F403  T, strip, strip_w, tw, card_label, g, pop, ease_out, clamp, Reads ...
import ex_maps as _XM
from kit import Stage, COMMON_DEFS, FPS
from PIL import Image

X3.retarget(_XM, 'overlay')
OUT = X3.out_dir('overlay')
OVJS = os.path.join(X3.EP2T, 'ex_overlay.mjs')


def ov_stage(name, dur):
    S = Stage(name, dur, bg='transparent', press=False, grain=0.0)
    S.dir = os.path.join(X3.BUILD, name)
    shutil.rmtree(S.dir, ignore_errors=True)
    os.makedirs(S.dir, exist_ok=True)
    S.defs.append(COMMON_DEFS.replace('stdDeviation="14"', 'stdDeviation="10"'))
    S.over.append('<g id="ov"></g>')
    return S


def fin(t, dur, d=0.35):
    """1 -> 0 over the last d s"""
    return 1 - ease_out(clamp((t - (dur - d)) / d))


def card(x, y, lines, size, fill=CREAM, ink=INK, edge=None):
    body, w, h = card_label(lines, size=size, fill=fill, ink=ink, edge=edge)
    return body, w, h


# ---------------------------------------------------------------- the pieces: each returns (S, frame, stem, a, b, stills)
def ov_two_thirds():
    stem = 'ch06_the_anti_imperialists'
    W0 = X3.Words3(stem)
    a = W0.at('which needed two-thirds') - 0.3
    W = X3.Words3(stem, a)
    t0 = W.at('two-thirds')
    dur = X3.duration(stem) - a + 0.2
    S = ov_stage('ov_two_thirds', dur)
    body, w, h = card_label(['2/3 NEEDED'], size=54, edge=ORANGE)

    def frame(t):
        s = pop(t, t0 - 0.05, 0.34)
        o = g(1824 - w / 2 - 10, 54 + h / 2 + 30, s, body, rot=2.0, op=fin(t, dur)) if s > 0 else ''
        return {'h': {'ov': o}}
    return S, frame, stem, a, a + dur, [t0 + 0.5, dur - 0.5]


def ov_tally():
    stem = 'ch07_the_first_shot'
    W0 = X3.Words3(stem)
    a = W0.at('fifty-seven') - 0.4
    W = X3.Words3(stem, a)
    t57, t27, t56 = W.at('fifty-seven'), W.at('twenty-seven'), W.at('one vote more')
    dur = max(W.end('more than it needed') + 0.4, t56 + 2.8)
    S = ov_stage('ov_tally', dur)
    rows = [('YEA', '57', t57, TEAL), ('NAY', '27', t27, CREAM), ('NEEDED', '56', t56, ORANGE)]

    def frame(t):
        o = ''
        k = fin(t, dur)
        u = ease_out(clamp(t / 0.35))
        x0, y0 = 200, 790
        o += (f'<g opacity="{u * k:.3f}"><rect x="{x0 + 8}" y="{y0 + 12}" width="620" height="200" rx="10" fill="#000" opacity="0.45" filter="url(#soft)"/>'
              f'<rect x="{x0}" y="{y0}" width="620" height="200" rx="10" fill="#14120e" opacity="0.88"/>'
              f'<rect x="{x0}" y="{y0}" width="12" height="200" rx="4" fill="{TEAL}"/>'
              + T(x0 + 40, y0 + 46, 'THE SENATE · FEB. 6, 1899', 26, 'Plex', TAG, ls=2) + '</g>')
        for i, (lab, num, ti, col) in enumerate(rows):
            if t < ti - 0.05:
                continue
            p = ease_out(clamp((t - ti + 0.05) / 0.3))
            x = x0 + 40 + i * 200
            n = int(round(int(num) * clamp((t - ti + 0.05) / 0.45)))
            o += (f'<g opacity="{p * k:.3f}" transform="translate(0,{14 * (1 - p):.1f})">'
                  + T(x, y0 + 100, lab, 28, 'Plex', TAG, ls=2) + T(x, y0 + 172, str(n), 72, 'Abril', col) + '</g>')
        return {'h': {'ov': o}}
    return S, frame, stem, a, a + dur, [t27 + 0.6, t56 + 0.8, dur - 0.5]


def cap_two_days():
    stem = 'ch07_the_first_shot'
    W0 = X3.Words3(stem)
    a = W0.end('more than it needed') + 0.05
    dur = 2.5
    S = ov_stage('cap_two_days', dur)

    def frame(t):
        op = ease_out(clamp((t - 0.15) / 0.4)) * fin(t, dur, 0.4)
        return {'h': {'ov': T(960, 560, 'TWO DAYS EARLIER', 84, 'Elite', '#f2ede2', 'middle', ls=4, op=op)}}
    return S, frame, stem, a, a + dur, [1.2]


def ov_borrinaga():
    stem = 'ch10_back_to_balangiga'
    W0 = X3.Words3(stem)
    a = W0.at('According to the Filipino historian') - 0.1
    W = X3.Words3(stem, a)
    dur = max(W.end("destroyed the town's rice") + 0.4, read_time('ROLANDO BORRINAGA FILIPINO HISTORIAN') + 0.6)
    S = ov_stage('ov_borrinaga', dur)
    t_name = W.at('Rolando Borrinaga')

    def frame(t):
        k = fin(t, dur)
        u = ease_out(clamp((t - 0.1) / 0.4))
        o = (f'<g opacity="{u * k:.3f}" transform="translate({-30 * (1 - u):.1f},0)">'
             f'<rect x="150" y="866" width="560" height="120" rx="8" fill="#14120e" opacity="0.85"/>'
             f'<rect x="150" y="866" width="10" height="120" rx="3" fill="{CORAL}"/></g>')
        o += strip(186, 930, 'ROLANDO BORRINAGA', 44, (t - t_name + 0.4) / 0.27, rot=-1.5, safe=False) if t >= t_name - 0.4 else ''
        o += T(190, 968, 'FILIPINO HISTORIAN', 26, 'Plex', '#d8cfbd', ls=3, op=u * k * ease_out(clamp((t - t_name) / 0.4)))
        return {'h': {'ov': o}}
    return S, frame, stem, a, a + dur, [t_name + 0.8, dur - 0.5]


def ov_christmas():
    stem = 'ch11_the_howling_wilderness'
    W0 = X3.Words3(stem)
    a = W0.at('by Christmas Day') - 0.6
    W = X3.Words3(stem, a)
    t_day, t_lose = W.at('Christmas Day'), W.at('or lose them')
    dur = max(W.end('in his orders') + 0.1, t_lose + read_time('MOVE INSIDE, OR LOSE THEM') + 0.2)
    S = ov_stage('ov_christmas', dur)
    X, Y, CW, CH = 150, 90, 250, 270

    def page(num, col):
        return (f'<rect width="{CW}" height="{CH}" rx="8" fill="{CREAM}"/>'
                f'<rect width="{CW}" height="70" rx="8" fill="{col}"/><rect y="56" width="{CW}" height="14" fill="{col}"/>'
                + T(CW / 2, 48, 'DEC. 1901', 30, 'Plex', '#fff', 'middle', ls=3)
                + T(CW / 2, 210, num, 130, 'Abril', INK, 'middle'))

    def frame(t):
        k = fin(t, dur)
        u = ease_out(clamp(t / 0.4))
        o = f'<g opacity="{u * k:.3f}" transform="translate({X},{Y + 20 * (1 - u):.1f}) rotate(-3)">'
        o += f'<rect x="8" y="14" width="{CW}" height="{CH}" rx="8" fill="#000" opacity="0.45" filter="url(#soft)"/>'
        o += page('25', CORAL)                                      # the page under
        f = clamp((t - t_day) / 0.45)
        if f < 1:                                                    # the leaf on top flips up and away
            sy = math.cos(f * math.pi / 2)
            o += f'<g transform="translate(0,{70 * (1 - sy):.1f}) scale(1,{sy:.3f})" opacity="{1 - f * 0.3:.3f}">{page("9", ORANGE)}</g>'
        o += '</g>'
        if t >= t_lose - 0.1:
            o += strip(X - 10, Y + CH + 90, 'MOVE INSIDE, OR LOSE THEM', 40, (t - t_lose + 0.1) / 0.27, rot=-2, safe=False).replace('<g transform', f'<g opacity="{k:.3f}" transform', 1)
        return {'h': {'ov': o}}
    return S, frame, stem, a, a + dur, [t_day - 0.2, t_day + 0.8, t_lose + 1.0]


def ov_june12():
    stem = 'ch15_back_to_the_question'
    W0 = X3.Words3(stem)
    a = W0.at('to June 12th') - 0.3
    W = X3.Words3(stem, a)
    t_j, t_p = W.at('June 12th'), W.at('not dependent upon')
    dur = max(W.end('discretion of another') + 0.3, t_p + read_time('PROCLAMATION NO. 28, 1962') + 0.2)
    S = ov_stage('ov_june12', dur)

    def frame(t):
        k = fin(t, dur, 0.4)
        o = ''
        if t >= t_j - 0.05:
            w = strip_w('JUNE 12', 150)
            o += f'<g opacity="{k:.3f}">' + strip(960 - w / 2, 330, 'JUNE 12', 150, (t - t_j + 0.05) / 0.27, rot=-2, safe=False) + '</g>'
        if t >= t_p:
            s = 'PROCLAMATION NO. 28, 1962'
            u = ease_out(clamp((t - t_p) / 0.35))
            o += T(960, 440 + 10 * (1 - u), s, 40, 'Plex', '#f2ede2', 'middle', ls=4, halo='#0d0c09', hw=8, op=u * k)
        return {'h': {'ov': o}}
    return S, frame, stem, a, a + dur, [t_j + 0.6, t_p + 1.0]


# ---------------------------------------------------------------- Finishing pass (Dec 2): #17 and #87
def chunk_stepping():
    """#17, the only chapter title (Ellis): STEPPING STONES in the TitleCard look (orange highlighter, Abril), smaller,
    centred on CS1's clear upper-third sky. On from 0.3 s, held through "Philippines?" and out into CS2 (read floor 2.5 s)."""
    stem = 'ch04_stepping_stones'
    a = 0.0
    W = X3.Words3(stem, a)
    t_on = 0.3
    dur = max(W.at('Look at the Pacific') + 0.5, t_on + read_time('STEPPING STONES') + 0.4)
    S = ov_stage('chunk_stepping', dur)
    size = 112
    w = strip_w('STEPPING STONES', size)

    def frame(t):
        if t < t_on:
            return {'h': {'ov': ''}}
        k = fin(t, dur, 0.4)
        o = f'<g opacity="{k:.3f}">' + strip(960 - w / 2, 250, 'STEPPING STONES', size, (t - t_on) / 0.3, rot=-1.5, safe=False) + '</g>'
        return {'h': {'ov': o}}
    return S, frame, stem, a, a + dur, [0.2, t_on + 0.5, 2.0, dur - 0.3]


# #87 place tags: the first frame of each new 3D place, lower left (EXPLAINERS #87 list; Ellis: yes, Dec 2). Each clip
# starts on the anchor phrase (the shot's first VO word) and holds the tag's reading time (>= 3 s).
TAGS = [  # name, stem, anchor phrase (the shot's first words), place, date
    ('tag_balangiga2018', 'ch01_the_bell', None, 'BALANGIGA, SAMAR', 'DEC. 15, 2018'),
    ('tag_balangiga1901', 'ch01_the_bell', 'September of 1901', 'BALANGIGA', 'SEPT. 28, 1901'),
    ('tag_hongkong', 'ch03_the_ally', 'and an American ship', 'HONG KONG', 'MAY 1898'),
    ('tag_kawit', 'ch03_the_ally', 'on June 12th', 'KAWIT', 'JUNE 12, 1898'),
    ('tag_manila', 'ch03_the_ally', 'By August', 'MANILA', 'AUG. 1898'),
    ('tag_faneuil', 'ch06_the_anti_imperialists', 'Plenty of Americans', 'FANEUIL HALL, BOSTON', '1898'),
    ('tag_senate', 'ch06_the_anti_imperialists', "best chance was the treaty", 'U.S. SENATE', 'JAN. 1899'),
    ('tag_santa_mesa', 'ch07_the_first_shot', 'Two nights before', 'SANTA MESA, MANILA', 'FEB. 4, 1899'),
    ('tag_peking', 'ch09_the_siege', 'For fifty-five days', 'PEKING', 'SUMMER 1900'),
    ('tag_batangas', 'ch11_the_howling_wilderness', 'Bell ordered', 'BATANGAS', 'DEC. 1901'),
    ('tag_allentown', 'ch12_he_has_we_have', 'In 1777', 'ALLENTOWN, PA.', 'SEPT. 1777'),
]


def make_tag(name, stem, anchor, place, date):
    def piece():
        W0 = X3.Words3(stem)
        a = max(0.0, (W0.at(anchor) if anchor else W0.w[0]['s']) - 0.1)
        dur = max(3.0, read_time(f'{place} {date}') + 0.8)
        S = ov_stage(name, dur)
        size = 46
        sw = strip_w(place, size)
        dw = tw(date, 28, 'Plex', 3)
        cw = max(sw, dw) + 70

        def frame(t):
            k = fin(t, dur)
            u = ease_out(clamp((t - 0.1) / 0.4))
            o = (f'<g opacity="{u * k:.3f}" transform="translate({-30 * (1 - u):.1f},0)">'
                 f'<rect x="150" y="856" width="{cw:.0f}" height="132" rx="8" fill="#14120e" opacity="0.82"/>'
                 f'<rect x="150" y="856" width="10" height="132" rx="3" fill="{TEAL}"/></g>')
            if t >= 0.25:
                o += f'<g opacity="{k:.3f}">' + strip(186, 922, place, size, (t - 0.25) / 0.27, rot=-1.5, safe=False) + '</g>'
            o += T(190, 966, date, 28, 'Plex', '#d8cfbd', ls=3, op=k * ease_out(clamp((t - 0.5) / 0.4)))
            return {'h': {'ov': o}}
        return S, frame, stem, a, a + dur, [0.2, 1.2, dur - 0.2]
    return piece


TAG_PIECES = {n: make_tag(n, *rest) for n, *rest in TAGS}


PIECES = dict(ov_two_thirds=ov_two_thirds, ov_tally=ov_tally, cap_two_days=cap_two_days, ov_borrinaga=ov_borrinaga,
              ov_christmas=ov_christmas, ov_june12=ov_june12)
PIECES.update(chunk_stepping=chunk_stepping, **TAG_PIECES)
OUT_FOR = dict({'chunk_stepping': 'chunk_stepping'}, **{n: 'tags' for n in TAG_PIECES})   # finishing pass: <piece> folders


def render(name):
    S, frame, stem, a, b, stills = PIECES[name]()
    S.write(frame)
    r = subprocess.run(['node', OVJS, S.dir], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-800:], r.stderr[-2000:])
        raise SystemExit('overlay render failed')
    od = X3.out_dir(OUT_FOR[name]) if name in OUT_FOR else OUT
    mov = os.path.join(od, name + '.mov')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(S.dir, 'ov', '%04d.png'),
                    '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', mov], check=True)
    paths = []
    n = len(os.listdir(os.path.join(S.dir, 'ov')))
    for ts in stills:
        i = min(n - 1, int(round(ts * FPS)))
        im = Image.new('RGBA', (1920, 1080), (96, 96, 92, 255))
        im.alpha_composite(Image.open(os.path.join(S.dir, 'ov', f'{i:04d}.png')).convert('RGBA'))
        p = os.path.join(S.dir, f'still_{ts:05.2f}.png')
        im.convert('RGB').save(p)
        paths.append(p)
    X3.contact_sheet(paths, os.path.join(od, name + '_contact.jpg'), cols=max(1, len(paths)), w=640,
                     labels=[f'{x:5.2f}s (over grey)' for x in stills])
    msg = f'{name}: {S.dur:.2f} s, lay at {stem} {a:.2f} s (narration {a:.2f}-{b:.2f} s)'
    print(mov, '\n' + msg, flush=True)
    if name in OUT_FOR:
        shutil.rmtree(S.dir, ignore_errors=True)      # finishing pass: intermediates deleted
    return msg


if __name__ == '__main__':
    msgs = [render(n) for n in (sys.argv[1:] or list(PIECES))]
    print('\n'.join(msgs))
