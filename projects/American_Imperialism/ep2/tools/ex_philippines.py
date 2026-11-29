"""#16 philippines (ch 11 "And the Philippines ... the soldiers at the gate were American."): the 3D map swing again,
slower and in quieter light (render repo ep2/blender/map_ep2.py phil), the Philippines coral, down over central Luzon;
cut on "Within three years" to the guarded town (ep2/blender/map_ep2_town.py: the countryside set's town with the
American flag of 1901 on the tower and an American sentry), 'high' with a slow push, then 'tower' on "This time", the
clip ending just after "American" (the end screen grows out of this last picture).
Overlay: THE PHILIPPINES on the map, the date 1901 on the town.
  python tools/ex_philippines.py <map_dir> <town_dir>
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_manila import *          # noqa: F401,F403  (compose, overlay_stage, fade, XM, Reads, Words2...)
import ex_manila as XN


def build(mdir, tdir):
    ms = json.load(open(os.path.join(mdir, 'shot.json')))
    ts = json.load(open(os.path.join(tdir, 'shot.json')))
    A = json.load(open(os.path.join(mdir, 'anchors.json')))
    stem, a = ms['stem'], ms['t0']
    t_cut = ts['t0'] - a                               # clip time of the cut to the town
    dur = ts['end'] - a
    Wd = Words2(stem, t0=a)
    T_PH = Wd.at('Philippines')
    R = Reads()
    R.add('THE PHILIPPINES', T_PH + 0.4, t_cut, size=34)
    R.add('1901', t_cut + 0.6 + 0.27, size=56)
    S = XN.overlay_stage('ex_philippines', dur)

    def frame(t):
        tq = step12(t)
        o = ''
        if t < t_cut:
            i = min(int(round(t * FPS)), len(A) - 1)
            x, y, z = A[i]['luzon']
            op = fade(t, T_PH + 0.1)
            if op > 0 and z > 0:
                o += XM.place(x, y - 10, 'THE PHILIPPINES', 34, op=op, ls=5)
        elif t >= t_cut + 0.6:
            o += XM.strip(150, 175, '1901', 56, (tq - t_cut - 0.6) / 0.27)
        return {'h': {'ov': o}}

    nm = len([f for f in os.listdir(mdir) if f.endswith('.png')])
    nt = len([f for f in os.listdir(tdir) if f.endswith('.png')])

    def src(i):
        t = i / FPS
        if t < t_cut:
            return os.path.join(mdir, f'{min(i, nm - 1):04d}.png')
        k = int(round((t - t_cut) * FPS))
        return os.path.join(tdir, f'{min(k, nt - 1):04d}.png')
    info = dict(slot=dur, dur=dur, reads=R.table(dur), a=a, b=a + dur, t_cut=t_cut)
    return S, frame, stem, a, info, src


if __name__ == '__main__':
    S, frame, stem, a, info, src = build(sys.argv[1], sys.argv[2])
    d = info['dur']
    compose(S, frame, None, stem, a, a + d, [round(x, 2) for x in (2.0, info['t_cut'] - 0.4, info['t_cut'] + 3.0, d - 0.2)],
            extra=src)
    print('\n'.join(info['reads']))
