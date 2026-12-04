"""Pilot v2 (Dec 2, 2026): portrait cutouts on grid paper (FIXES_V2 item 12). Real archival photographs only, cut out
with the Ep 2 Hay halftone treatment (pv2_cut), laid on the act's grid paper with a soft drop shadow and a slow push.
4.5 s each, silent (they sit under narration in the edit).

  python -X utf8 pv2_portraits.py [names]     -> C:/15minhistory_renders/ep3/renders/2d/pilot_v2/pt_<name>.mp4
"""
import os, sys, math, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pv2_svg import *            # noqa: F401,F403
import pv2_cut, pv2_grid

STILLS = os.path.join(OUT, 'stills')
DUR = 4.5
CREAM, INK, ORANGE = '#F4EFE6', '#111111', '#FF9F1C'

PIECES = {
    'aguinaldo': dict(way='orange', name='EMILIO AGUINALDO', sub='PHOTOGRAPHED c. 1901', h=800, x=720),
    'twain': dict(way='orange', name='MARK TWAIN', sub='PHOTOGRAPHED 1902', h=760, x=740),
    'cixi': dict(way='black', name='EMPRESS DOWAGER CIXI', sub='PHOTOGRAPHED c. 1903', h=760, x=730),
    'taft': dict(way='teal', name='WILLIAM HOWARD TAFT', sub='PHOTOGRAPHED 1909', h=760, x=740),
}


def build(key):
    c = PIECES[key]
    S = Stage(f'pt_{key}', DUR)
    S.defs.append('<filter id="soft" x="-20%" y="-20%" width="150%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="16"/>'
                  '<feOffset dx="16" dy="26" result="o"/><feComponentTransfer in="o" result="s"><feFuncA type="linear" slope="0.5"/>'
                  '</feComponentTransfer><feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>'
                  '<filter id="tight" x="-20%" y="-20%" width="150%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="5"/>'
                  '<feOffset dx="6" dy="9" result="o"/><feComponentTransfer in="o" result="s"><feFuncA type="linear" slope="0.55"/>'
                  '</feComponentTransfer><feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    bg = pv2_grid.grid_png(c['way'], 2112, 1188, cell=53)
    p, cw, ch = pv2_cut.cut_png(key, 1100)
    dh = c['h']
    dw = dh * cw / ch
    href = S.img(p)
    S.static.append(f'<g id="PUSH"><image href="{S.img(bg)}" x="-96" y="-54" width="2112" height="1188"/>'
                    f'<g id="CUT"><image id="CI" href="{href}" x="{-dw / 2:.1f}" y="{-dh / 2:.1f}" width="{dw:.1f}" height="{dh}" '
                    f'filter="url(#tight)"/></g></g>')
    # a faint vignette (as the desk renders have)
    S.defs.append('<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/>'
                  '<stop offset="100%" stop-color="#000" stop-opacity="0.32"/></radialGradient>')
    S.static.append(f'<rect width="{W}" height="{H}" fill="url(#vig)"/>')
    S.dyn('LAB')
    strip = CREAM if c['way'] == 'orange' else ORANGE
    nsz = 70 if text_w(c['name'], 70, 'Abril') < 600 else int(70 * 600 / text_w(c['name'], 70, 'Abril'))
    nw = text_w(c['name'], nsz, 'Abril') + 56
    credit = pv2_cut.PORTRAITS[key]['credit']

    def frame(t):
        fr = {'t': {}, 'o': {}, 'h': {}}
        z = 1 + 0.07 * ease(t / DUR) * 0.6 + 0.07 * 0.4 * t / DUR
        fr['t']['PUSH'] = f'translate({W / 2 - 40 * t / DUR:.2f},{H / 2 + 10 * t / DUR:.2f}) scale({z:.5f}) translate({-W / 2},{-H / 2})'
        u = clamp(t / 0.55)
        e = ease_out(u, 3)
        y = 560 - 70 * (1 - e)
        s = lerp(1.08, 1.0, e)
        rot = lerp(-6.5, -2.0, e)
        fr['t']['CUT'] = f'translate({c["x"]},{y:.1f}) rotate({rot:.2f}) scale({s:.4f})'
        fr['o']['CUT'] = f'{clamp(u * 3):.3f}'
        fr['a'] = {'CI': {'filter': 'url(#soft)' if u < 0.75 else 'url(#tight)'}}
        lab = ''
        ul = ease_out(clamp((t - 0.6) / 0.3))
        if ul > 0:
            x0 = min(1180, W - 130 - nw)
            lab += (f'<g transform="translate({x0 + 60 * (1 - ul):.1f},600) rotate(-1.5)" opacity="{ul:.3f}">'
                    f'<rect x="0" y="-{nsz * 1.05:.0f}" width="{nw:.0f}" height="{nsz * 1.45:.0f}" fill="{strip}"/>'
                    f'<text x="28" y="{nsz * 0.12:.0f}" font-family="Abril" font-size="{nsz}" fill="{INK}">{esc(c["name"])}</text></g>')
            lab += (f'<text x="{x0 + 8}" y="700" font-family="Plex" font-size="34" fill="{INK if c['way'] == 'orange' else CREAM}" opacity="{ul:.3f}">{esc(c["sub"])}</text>')
        uc = clamp((t - 0.8) / 0.4)
        if uc > 0:
            cwid = text_w(credit, 26, 'Plex') + 28
            lab += (f'<rect x="92" y="986" width="{cwid:.0f}" height="44" fill="#000" opacity="{0.45 * uc:.3f}"/>'
                    f'<text x="106" y="1016" font-family="Plex" font-size="26" fill="#e8dfcc" opacity="{0.9 * uc:.3f}">{esc(credit)}</text>')
        fr['h']['LAB'] = lab
        return fr

    S.write(frame)
    return S


def render(key):
    t0 = time.time()
    S = build(key)
    out = S.render(os.path.join(OUT, f'pt_{key}.mp4'), audio=None, chunks=3)
    for ts in (0.3, 2.2, DUR - 0.05):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1',
                        os.path.join(STILLS, f'pt_{key}_{ts:04.2f}.png')], check=True)
    import shutil
    shutil.rmtree(os.path.join(S.dir, 'f'), ignore_errors=True)
    msg = f'pt_{key}: {DUR:.2f} s, silent, render {time.time() - t0:.0f} s -> {out}'
    print(msg, flush=True)
    open(os.path.join(BUILD, 'render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    for k in sys.argv[1:] or list(PIECES):
        render(k)
