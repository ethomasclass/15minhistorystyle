"""#10 manila (ch 7 "The war between the United States and Spain ... in a single morning"): the 3D map swing from the
render repo (ep2/blender/map_ep2.py manila: Caribbean, the Pacific, the Philippines lit coral, the dive to Manila Bay at
dawn, Spain's ships going dark one by one) with the 2D type laid over it here: CUBA, THE PHILIPPINES and MANILA BAY
riding on the 3D anchors, a small legend for the two squadrons, and the date tag MAY 1, 1898.

  python tools/ex_manila.py <f3d_dir>        compose the 3D frames + overlay, finish (kit grain/vignette), narration, OUT
Also the shared composer for #16 (ex_philippines.py).
"""
import json, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_style import *          # noqa: F401,F403
import ex_style as XS
import vkit as _vk
from kit import Stage, COMMON_DEFS, FPS
import ex_maps as XM            # place names and strips with measured widths (explainers A's module, imported only)
from ex_badges import Reads
from PIL import Image

KIT = _vk.KIT
HERE = os.path.dirname(os.path.abspath(__file__))


def overlay_stage(name, dur):
    S = Stage(name, dur, bg='transparent', press=False, grain=0.3)
    S.dir = os.path.join(BUILD, name)
    for sub in ('ov', 'f'):
        shutil.rmtree(os.path.join(S.dir, sub), ignore_errors=True)
    os.makedirs(S.dir, exist_ok=True)
    S.defs.append(COMMON_DEFS.replace('stdDeviation="14"', 'stdDeviation="10"'))
    S.over.append('<g id="ov"></g>')
    return S


def compose(S, frame, f3d, stem, a, audio_b, stills, fade_in=0.0, fade_out=0.0, extra=None):
    """overlay frames (transparent) over the 3D frames (any scale, resized to 1080p), the kit finish, the narration"""
    S.write(frame)
    html = open(os.path.join(S.dir, 'base.html'), encoding='utf-8').read().replace('background:transparent', 'background:transparent')
    open(os.path.join(S.dir, 'base.html'), 'w', encoding='utf-8').write(html)
    r = subprocess.run(['node', os.path.join(HERE, 'ex_overlay.mjs'), S.dir], capture_output=True, text=True)
    print(r.stdout[-400:], r.stderr[-800:])
    if r.returncode:
        raise SystemExit('overlay render failed')
    os.makedirs(os.path.join(S.dir, 'f'), exist_ok=True)
    n = int(round(S.dur * FPS))
    for i in range(n):
        src = extra(i) if extra else os.path.join(f3d, f'{min(i, len(os.listdir(f3d)) - 1):04d}.png')
        bg = Image.open(src).convert('RGB')
        if bg.size != (1920, 1080):
            bg = bg.resize((1920, 1080), Image.LANCZOS)
        ov = Image.open(os.path.join(S.dir, 'ov', f'{i:04d}.png')).convert('RGBA')
        im = bg.convert('RGBA')
        im.alpha_composite(ov)
        k = 1.0
        if fade_in and i / FPS < fade_in:
            k = (i / FPS) / fade_in
        if fade_out and (S.dur - i / FPS) < fade_out:
            k = min(k, (S.dur - i / FPS) / fade_out)
        im = im.convert('RGB')
        if k < 1:
            im = Image.eval(im, lambda v: int(v * k))
        im.save(os.path.join(S.dir, 'f', f'{i:04d}.png'))
    silent = os.path.join(S.dir, 'silent.mp4')
    subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), S.dir, silent], check=True, capture_output=True)
    os.makedirs(OUT, exist_ok=True)
    out = os.path.join(OUT, S.name + '.mp4')
    wav = os.path.join(XS.EP2, 'public', 'audio', stem + '.wav')
    fl = f'[1:a]atrim=0:{audio_b - a:.3f},asetpts=N/SR/TB,afade=t=out:st={max(0, audio_b - a - 0.25):.3f}:d=0.25,apad[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-ss', f'{a:.3f}', '-i', wav, '-filter_complex', fl,
                    '-map', '0:v', '-map', '[v]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{S.dur:.3f}', out], check=True)
    for ts in stills:
        k = min(int(round(ts * FPS)), n - 1)
        shutil.copy(os.path.join(S.dir, 'f', f'{k:04d}.png'), os.path.join(OUT, f'{S.name}_{ts:05.2f}.png'))
    print('clip', out, round(S.dur, 2), 's', flush=True)
    return out


def fade(t, t0, d=0.3):
    return clamp((t - t0) / d)


def ship_chip(fill):
    return (f'<path d="M-26,-6 L22,-6 L30,0 L22,6 L-26,6 z" fill="{fill}" stroke="#0d0c09" stroke-width="3"/>'
            f'<rect x="-10" y="-14" width="16" height="8" fill="{CREAM}" stroke="#0d0c09" stroke-width="2"/>')


def legend(x, y, op):
    if op <= 0.003:
        return ''
    o = f'<g opacity="{op:.3f}"><rect x="{x - 24}" y="{y - 44}" width="330" height="118" rx="8" fill="#0d0c09" opacity="0.55"/>'
    o += f'<g transform="translate({x + 20},{y - 12})">{ship_chip(TEAL)}</g>' + XM.T(x + 66, y - 1, 'UNITED STATES', 30, 'Plex', CREAM, ls=2)
    o += f'<g transform="translate({x + 20},{y + 40})">{ship_chip(SPAIN)}</g>' + XM.T(x + 66, y + 51, 'SPAIN', 30, 'Plex', CREAM, ls=2)
    return o + '</g>'


def build(f3d):
    shot = json.load(open(os.path.join(f3d, 'shot.json')))
    A = json.load(open(os.path.join(f3d, 'anchors.json')))
    stem, a = shot['stem'], shot['t0']
    dur = shot['n'] / FPS
    W0 = Words2(stem)
    Wd = Words2(stem, t0=a)
    T_PHIL, T_MAY, T_BAY, T_FLEET = Wd.at('Philippines'), Wd.at('on May'), Wd.at('Manila Bay'), Wd.at('an American fleet')
    slot_b = W0.at('In June')
    R = Reads()
    R.add('CUBA', 0.3, 4.6, size=34)
    R.add('THE PHILIPPINES', T_PHIL + 0.35, T_BAY - 0.6, size=34)
    R.add('MAY 1, 1898', T_MAY + 0.1 + 0.27, size=56)
    R.add('MANILA BAY', T_BAY + 0.35, size=34)
    R.add('UNITED STATES', T_FLEET + 0.3, size=30)
    R.add('SPAIN', T_FLEET + 0.3, size=30)
    S = overlay_stage('ex_manila', dur)

    def frame(t):
        tq = step12(t)
        i = min(int(round(t * FPS)), len(A) - 1)
        o = ''

        def lab(key, s, t0, t1, dy=-18):
            nonlocal o
            op = fade(t, t0 - 0.3) * (1 - fade(t, t1))
            x, y, z = A[i][key]
            if op > 0 and z > 0:
                o += XM.place(x, y + dy, s, 34, op=op, ls=5)
        lab('cuba', 'CUBA', 0.0, 4.6, 0)
        lab('luzon', 'THE PHILIPPINES', T_PHIL + 0.35, T_BAY - 0.6, -10)
        lab('bay', 'MANILA BAY', T_BAY + 0.35, dur + 1, -30)
        o += legend(150, 930, fade(t, T_FLEET, 0.35))
        if t >= T_MAY + 0.1:
            o += XM.strip(150, 175, 'May 1, 1898', 56, (tq - T_MAY - 0.1) / 0.27)
        return {'h': {'ov': o}}
    info = dict(slot=slot_b - a, dur=dur, reads=R.table(dur), a=a, b=a + dur)
    return S, frame, stem, a, info


if __name__ == '__main__':
    f3d = sys.argv[1]
    S, frame, stem, a, info = build(f3d)
    d = info['dur']
    out = compose(S, frame, f3d, stem, a, a + info['slot'] - 0.05, [round(d * f, 2) for f in (0.12, 0.45, 0.72, 0.97)])
    print(info['slot'], info['dur'])
    print('\n'.join(info['reads']))
