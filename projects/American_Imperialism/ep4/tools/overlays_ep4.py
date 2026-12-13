"""Ep 4 overlays (Dec 12, 2026): place tags, lower thirds and the Veracruz counters, TRANSPARENT ProRes 4444 over the 3D
shots. Copied from ep3/tools/overlays_ep3.py (same look). Every clip starts with its shot (draft_cut4: ov=[(file, offset)]).
  python -X utf8 tools/overlays_ep4.py [name ...]
-> C:/15minhistory_renders/ep4/renders/2d/overlay/<name>.mov + overlays_contact.jpg
"""
import os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex_style4 as X3
sys.modules['ex_style3'] = X3
from ex_maps import *            # noqa: F401,F403
import ex_maps as _XM
from kit import Stage, COMMON_DEFS, FPS
from PIL import Image
X3.retarget(_XM, 'overlay')
OUT = X3.out_dir('overlay')
OVJS = os.path.join(X3.EP2T, 'ex_overlay.mjs')


def ov_stage(name, dur):
    S = Stage(name, dur, bg='transparent', press=False, grain=0.0)
    S.dir = os.path.join(X3.BUILD, 'overlay', name)
    shutil.rmtree(S.dir, ignore_errors=True)
    os.makedirs(S.dir, exist_ok=True)
    S.defs.append(COMMON_DEFS.replace('stdDeviation="14"', 'stdDeviation="10"'))
    S.over.append('<g id="ov"></g>')
    return S


fin = lambda t, dur, d=0.35: 1 - ease_out(clamp((t - (dur - d)) / d))


def tag_piece(name, place, date, dur=None):
    """place (highlighter strip) over a date, lower left"""
    def piece():
        d_ = dur or max(3.0, X3.read_time(f'{place} {date}') + 0.8)
        S = ov_stage(name, d_)
        size = 46
        cw = max(strip_w(place, size), tw(date, 28, 'Plex', 3)) + 70

        def frame(t):
            k, u = fin(t, d_), ease_out(clamp((t - 0.1) / 0.4))
            o = (f'<g opacity="{u * k:.3f}" transform="translate({-30 * (1 - u):.1f},0)">'
                 f'<rect x="150" y="856" width="{cw:.0f}" height="132" rx="8" fill="#14120e" opacity="0.82"/>'
                 f'<rect x="150" y="856" width="10" height="132" rx="3" fill="{TEAL}"/></g>')
            if t >= 0.25:
                o += f'<g opacity="{k:.3f}">' + strip(186, 922, place, size, (t - 0.25) / 0.27, rot=-1.5, safe=False) + '</g>'
            o += T(190, 966, date, 28, 'Plex', '#d8cfbd', ls=3, op=k * ease_out(clamp((t - 0.5) / 0.4)))
            return {'h': {'ov': o}}
        return S, frame, d_, 1.5
    return piece


def lower_third(name, head, lines, dur, t0=0.1):
    """the deadpan lower third: a plain dark panel, the name, then the facts"""
    def piece():
        S = ov_stage(name, dur)
        w = max([tw(head, 48, 'Abril')] + [tw(x, 34, 'Plex', 1) for x in lines]) + 110
        h = 100 + 50 * len(lines)
        y0 = 1000 - h

        def frame(t):
            k, u = fin(t, dur, 0.3), ease_out(clamp((t - t0) / 0.3))
            o = (f'<g opacity="{u * k:.3f}"><rect x="150" y="{y0}" width="{w:.0f}" height="{h}" rx="6" fill="#14120e" opacity="0.88"/>'
                 f'<rect x="150" y="{y0}" width="12" height="{h}" rx="3" fill="{ORANGE}"/>'
                 + T(196, y0 + 64, head, 48, 'Abril', '#f4efe6') + '</g>')
            for i, x in enumerate(lines):
                o += T(196, y0 + 116 + 50 * i, x, 34, 'Plex', '#d8cfbd', ls=1, op=k * ease_out(clamp((t - t0 - 0.3 - 0.25 * i) / 0.3)))
            return {'h': {'ov': o}}
        return S, frame, dur, dur * 0.6
    return piece


def ov_counters():
    """Veracruz: AMERICANS KILLED 17 / MEXICANS KILLED 150+, side by side, centred; then HUERTA FORCED OUT. Over s08_03"""
    W0 = X3.Words4('ch08')
    a = W0.at('Seventeen Americans') - 0.6
    W = X3.Words4('ch08', a)
    t1, t2, t3 = W.at('Seventeen Americans'), W.at('more than a hundred'), W.at('That summer')
    dur = round(max(W.end('forced out') + 1.0, t3 + 2.9), 2)
    S = ov_stage('ov_veracruz_counters', dur)
    BW, GAP_ = 560, 60
    x0 = 960 - BW - GAP_ / 2

    def box(x, lab, num, t, ti, col):
        if t < ti - 0.1:
            return ''
        u = ease_out(clamp((t - ti + 0.1) / 0.3))
        n = int(round(num * clamp((t - ti) / 0.8)))
        s = f'{n}+' if num > 100 and n == num else str(n)
        return (f'<g opacity="{u:.3f}" transform="translate(0,{16 * (1 - u):.1f})"><rect x="{x}" y="610" width="{BW}" height="220" rx="10" fill="#14120e" opacity="0.88"/>'
                f'<rect x="{x}" y="610" width="{BW}" height="10" fill="{col}"/>'
                + T(x + BW / 2, 676, lab, 32, 'Plex', '#e6dccb', 'middle', ls=2) + T(x + BW / 2, 800, s, 120, 'Abril', col, 'middle') + '</g>')

    def frame(t):
        k = fin(t, dur)
        o = box(x0, 'AMERICANS KILLED', 17, t, t1, TEAL) + box(x0 + BW + GAP_, 'MEXICANS KILLED', 150, t, t2, CORAL)
        if t >= t3:
            s = 'HUERTA FORCED OUT, JULY 1914'
            o += strip(960 - strip_w(s, 50) / 2, 930, s, 50, (t - t3) / 0.27, rot=-1, safe=False)
        return {'h': {'ov': f'<g opacity="{k:.3f}">{o}</g>'}}
    print('ov_veracruz_counters starts at ch08', round(a, 2))
    return S, frame, dur, t3 + 1.0


PIECES = {
    'tag_port_au_prince': tag_piece('tag_port_au_prince', 'PORT-AU-PRINCE, HAITI', 'JUNE 1917', 5.5),
    'tag_havana': tag_piece('tag_havana', 'HAVANA, CUBA', 'MAY 20, 1902'),
    'tag_magellan': tag_piece('tag_magellan', 'STRAIT OF MAGELLAN', 'USS OREGON, APRIL 1898'),
    'tag_colon': tag_piece('tag_colon', 'COLÓN, PANAMA', 'NOV. 3, 1903'),
    'tag_culebra': tag_piece('tag_culebra', 'CULEBRA CUT, PANAMA', 'c. 1912'),
    'tag_payday': tag_piece('tag_payday', 'PAYDAY, CANAL ZONE', 'c. 1912'),
    'tag_dottin': tag_piece('tag_dottin', 'ALFRED DOTTIN, CARPENTER', 'ARRIVED 1909 ON THE S.S. ANCON', 4.6),
    'tag_locks1914': tag_piece('tag_locks1914', 'MIRAFLORES LOCKS', 'AUG. 15, 1914'),
    'tag_hampton': tag_piece('tag_hampton', 'HAMPTON ROADS, VIRGINIA', 'DEC. 16, 1907'),
    'tag_magellan1908': tag_piece('tag_magellan1908', 'STRAIT OF MAGELLAN', 'FEB. 1908'),
    'tag_corinto': tag_piece('tag_corinto', 'CORINTO, NICARAGUA', 'AUG. 1912'),
    'tag_chihuahua': tag_piece('tag_chihuahua', 'CHIHUAHUA, MEXICO', 'SPRING 1916'),
    'tag_bizoton': tag_piece('tag_bizoton', 'BIZOTON, OUTSIDE PORT-AU-PRINCE', 'JULY 28, 1915'),
    'tag_locks1999': tag_piece('tag_locks1999', 'MIRAFLORES LOCKS', 'NOON, DEC. 31, 1999'),
    'cap_nicaragua': lower_third('cap_nicaragua', 'DOLLAR DIPLOMACY', ['Nicaragua, 1912', 'Marines and sailors: over 2,000'], 4.2),
    'cap_six_months': lower_third('cap_six_months', 'SIX MONTHS LATER', ['Veracruz, Mexico · April 21, 1914'], 3.8),
    'ov_veracruz_counters': ov_counters,
}


def render(name):
    S, frame, dur, still = PIECES[name]()
    S.write(frame)
    r = subprocess.run(['node', OVJS, S.dir], capture_output=True, text=True)
    if r.returncode:
        print(r.stdout[-800:], r.stderr[-2000:])
        raise SystemExit('overlay render failed')
    mov = os.path.join(OUT, name + '.mov')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(S.dir, 'ov', '%04d.png'),
                    '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', mov], check=True)
    d = os.path.join(S.dir, 'ov')
    n = len(os.listdir(d))
    im = Image.new('RGBA', (1920, 1080), (96, 96, 92, 255))
    im.alpha_composite(Image.open(os.path.join(d, f'{min(n - 1, int(still * FPS)):04d}.png')).convert('RGBA'))
    sd = os.path.join(X3.BUILD, 'overlay', '_stills')
    os.makedirs(sd, exist_ok=True)
    im.convert('RGB').save(os.path.join(sd, name + '.png'))
    shutil.rmtree(d, ignore_errors=True)
    print(f'{name}: {dur:.2f} s', flush=True)


if __name__ == '__main__':
    for n in sys.argv[1:] or list(PIECES):
        render(n)
