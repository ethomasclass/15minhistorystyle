"""#12 bars (ch 7): "Fewer than four hundred Americans died in battle in this war. More than two thousand died of disease."
Two paper bars on the desk, to scale (VA figures: 385 killed in battle, 2,061 died of disease). The short one, IN BATTLE,
lays down first; then DISEASE, which runs past where you expect it to stop: it eases toward the first bar's length, then
keeps going, steady, to more than five times as long. Faint ticks at every 385 show the 'five times'.
  python ep2/tools/ex_bars.py            render the clip
  python ep2/tools/ex_bars.py --stills   a few stills only (build/ex_bars/still_*.png)
"""
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_diag import *   # noqa: F401,F403

STEM = 'ch07_a_splendid_little_war'
BATTLE, DISEASE = 385, 2061


def build():
    W0 = Words2(STEM)
    a = W0.at('Fewer than four hundred') - 0.35
    b = W0.at('From London') - 0.2                   # the slot: until the next sentence
    Wd = Words2(STEM, t0=a)
    T_FOUR, T_BATTLE, T_MORE, T_TWO, T_DIS = Wd.at('four hundred'), Wd.at('in battle'), Wd.at('More than'), Wd.at('two thousand', 1), Wd.at('disease')
    slot = b - a

    X0, LEN = 300, 1380                                # bar origin and the length of 2,061
    sc = LEN / DISEASE
    L1, L2 = BATTLE * sc, DISEASE * sc
    Y1, Y2, BH = 455, 690, 112                         # bar centres, bar height

    R = Reads()
    T_HEAD = 0.05 + 0.5
    R.add('AMERICANS WHO DIED, 1898', T_HEAD, size=34)
    T_L1 = T_FOUR - 0.1 + 0.35                         # labels finish their wipe 0.35 s after they start
    R.add('IN BATTLE', T_L1, size=44)
    T_N1 = T_FOUR + 0.85 + 0.3
    R.add('UNDER 400', T_N1, size=46)
    T_G2 = T_MORE - 0.05                               # bar 2 starts
    G2_D1, G2_D2 = 0.45, 1.2                          # eases to bar 1's length, then keeps on growing
    T_G2_END = T_G2 + G2_D1 + G2_D2
    T_L2 = T_DIS - 0.05 + 0.35
    R.add('DISEASE', T_L2, size=44)
    T_N2 = T_TWO + 0.3                                  # the number waits at the far end; the bar runs out to meet it
    R.add('OVER 2,000', T_N2, key=True, size=46)       # the key claim of the beat: 4 s
    T_SRC = T_HEAD
    R.add('DEPT. OF VETERANS AFFAIRS: 385 AND 2,061', T_SRC, size=28)
    dur = max(slot, R.min_end() + 0.2)
    S = stage3('ex_bars', dur)
    cam = Cam([(0, 960, 560, 1.0), (dur * 0.5, 980, 556, 1.03), (dur, 1000, 552, 1.055)])
    layers(S, desk2())

    def bar_len2(t):
        if t < T_G2:
            return 0.0
        u = t - T_G2
        if u < G2_D1:                                   # quick ease up to bar 1's length (where you'd expect it to stop)
            return L1 * 1.05 * ease_out(u / G2_D1, 2)
        v = clamp((u - G2_D1) / G2_D2)                 # then on, steady, slowing only at the very end
        e = min(1.0, 0.9 * v / 0.82) if v <= 0.82 else 0.9 + 0.1 * ease_out((v - 0.82) / 0.18, 2)
        return L1 * 1.05 + (L2 - L1 * 1.05) * e

    def bar(y, L, fill, shade, lift=1.0):
        if L <= 0.5:
            return ''
        return (f'<rect x="{X0 + 8 * lift:.1f}" y="{y - BH / 2 + 16 * lift:.1f}" width="{L:.1f}" height="{BH}" fill="#000" opacity="0.4" filter="url(#sh10)"/>'
                f'<rect x="{X0 + 1:.1f}" y="{y - BH / 2 + 3:.1f}" width="{L:.1f}" height="{BH}" fill="#000" opacity="0.5" filter="url(#sh3)"/>'
                f'<rect x="{X0}" y="{y - BH / 2:.1f}" width="{L:.1f}" height="{BH}" fill="{fill}"/>'
                f'<rect x="{X0}" y="{y + BH / 2 - 20:.1f}" width="{L:.1f}" height="20" fill="{shade}"/>'
                f'<rect x="{X0}" y="{y - BH / 2:.1f}" width="{L:.1f}" height="6" fill="#fff" opacity="0.18"/>')

    def frame(t):
        tq = step12(t)
        o = ''
        # the axis: a ruled line on the desk with the scale under it (draws on at the start)
        ap = smooth(t, 0.0, 0.7)
        AY = 800
        o += f'<rect x="{X0 - 4}" y="{Y1 - BH / 2 - 40}" width="5" height="{AY - Y1 + BH / 2 + 40}" fill="{BONE_D}" opacity="{0.8 * ap:.3f}"/>'
        o += f'<rect x="{X0}" y="{AY}" width="{(LEN + 40) * ap:.1f}" height="3" fill="{BONE_D}" opacity="0.55"/>'
        for v in (0, 500, 1000, 1500, 2000):
            x = X0 + v * sc
            op = clamp((ap * (LEN + 40) - (x - X0)) / 60)
            o += f'<rect x="{x - 1.5:.1f}" y="{AY}" width="3" height="16" fill="{BONE_D}" opacity="{0.55 * op:.3f}"/>'
            o += txt(x, AY + 54, f'{v:,}', 28, 'Plex', BONE_D, 'middle', op=0.85 * op)
        # header and source
        hp = smooth(t, 0.05, 0.5)
        o += txt(X0 - 4, 300, 'AMERICANS WHO DIED, 1898', 34, 'Inter8', BONE, op=hp, spacing=3,
                 extra=f'transform="translate(0,{8 * (1 - hp):.1f})"')
        o += txt(X0 - 4, 940, 'DEPT. OF VETERANS AFFAIRS: 385 AND 2,061', 28, 'Plex', '#9a9284', op=hp * 0.95, spacing=1)
        # bar 1: IN BATTLE, lays down from the axis on "four hundred"
        l1 = L1 * ease_out(clamp((t - T_FOUR - 0.05) / 0.6), 3)
        o += bar(Y1, l1, TEAL, TEAL_D)
        o += strip(X0 + 10, Y1 - BH / 2 - 26, 'IN BATTLE', 44, prog=(tq - (T_FOUR - 0.1)) / 0.35, rot=-1.2)
        if t >= T_FOUR + 0.85:
            k = qpop(t, T_FOUR + 0.85, 0.3)
            o += g(X0 + L1 + 34, Y1 + 16, k, txt(0, 0, 'UNDER 400', 46, 'Inter8', CREAM))
        # bar 2: DISEASE, runs on
        l2 = bar_len2(t)
        o += bar(Y2, l2, TEAL, TEAL_D)
        if l2 > 0:                                      # the ticks at every 385: the short bar, laid along the long one
            n = int(l2 // L1)
            for i in range(1, n + 1):
                x = X0 + i * L1
                if x > X0 + l2 - 6:
                    break
                tp = clamp((l2 - i * L1) / 40)
                o += f'<rect x="{x - 2:.1f}" y="{Y2 - BH / 2 + 10:.1f}" width="4" height="{BH - 20}" fill="{INK}" opacity="{0.28 * tp:.3f}"/>'
            # the leading edge: a small bright lip while it moves
            if T_G2 < t < T_G2_END:
                o += f'<rect x="{X0 + l2 - 6:.1f}" y="{Y2 - BH / 2:.1f}" width="6" height="{BH}" fill="#bffff3" opacity="0.6"/>'
        o += strip(X0 + 10, Y2 - BH / 2 - 26, 'DISEASE', 44, prog=(tq - (T_DIS - 0.05)) / 0.35, rot=-1.2)
        if t >= T_TWO:
            k = qpop(t, T_TWO, 0.3)
            o += g(X0 + L2 - 4, Y2 - BH / 2 - 26, k, txt(0, 0, 'OVER 2,000', 46, 'Inter8', CREAM, 'end'))
        return {'t': {'BG': cam.layer(t, 0.55), 'FG': cam.layer(t, 1.0)}, 'h': {'ov': o}}

    print(f'ex_bars: clip {dur:.2f} s, narration slot {slot:.2f} s, overrun {dur - slot:+.2f} s; zoom max {cam.zmax(0, dur):.3f}')
    R.check(dur)
    return S, frame, a, b, dur, slot


if __name__ == '__main__':
    S, frame, a, b, dur, slot = build()
    if '--stills' in sys.argv:
        print(still_only(S, frame, [1.5, 3.4, 5.0, dur - 0.1]))
    else:
        finish(S, frame, STEM, a, b, [1.6, 4.2, 5.4, dur - 0.2])
