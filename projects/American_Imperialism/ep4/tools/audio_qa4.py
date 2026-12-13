"""Ep 4 rough-cut audio QA (a small copy of ep3 audio_qa3.py for a cut: no 24-bit master yet).

  python -X utf8 audio_qa4.py v2

Prints loudness / true peak, clipped runs, single-sample steps (clicks) with the nearest picture cut, spans over 0.3 s under
-60 dBFS (digital silence), level jumps at each picture cut, and voice level per chapter. -> previews/cut/ep4_audioqa_<v>.txt
"""
import csv, re, subprocess, sys
import numpy as np
V = sys.argv[1] if len(sys.argv) > 1 else 'v2'
C = 'C:/15minhistory_renders/ep4/previews/cut/'
SR = 48000


def pcm(p, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-map', '0:a:0', '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'],
                       capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, ch)


tc = lambda s: sum(float(x) * 60 ** i for i, x in enumerate(reversed(s.split(':'))))
fmt = lambda t: f'{int(t // 60)}:{t % 60:05.2f}'
db = lambda x: 20 * np.log10(max(float(x), 1e-9))
R = list(csv.DictReader(open(C + f'ep4_roughcut_{V}_shots.csv', encoding='utf-8-sig')))
cuts = [tc(r['out_in']) for r in R]
x = pcm(C + f'ep4_roughcut_{V}.mp4')
out = []
e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', C + f'ep4_roughcut_{V}.mp4', '-map', '0:a:0', '-af', 'ebur128=peak=true',
                    '-f', 'null', '-'], capture_output=True, text=True).stderr
t = e[e.rindex('Summary'):]
out.append('loudness ' + ' '.join(re.findall(r'(?:I|LRA|Peak):\s+-?[\d.]+ \w+', t)))
out.append(f'sample peak {db(np.abs(x).max()):.2f} dBFS; samples >= 0.999: {int((np.abs(x) >= 0.999).sum())}')
m = x.mean(1)
d2 = np.abs(np.diff(m, 2))
w = 240
k = np.convolve(d2, np.ones(2 * w + 1) / (2 * w + 1), 'same')
hit = np.flatnonzero((d2 > 0.03) & (d2 > 25 * k))
last, n = -1, 0
for h in hit:
    if h - last > SR // 10:
        tt = h / SR
        near = min(cuts, key=lambda c: abs(c - tt))
        out.append(f'step {fmt(tt)} size {d2[h]:.3f} (nearest cut {fmt(near)})')
        n += 1
    last = h
out.append(f'{n} single-sample steps')
h = SR // 10
r = np.sqrt((m[:len(m) // h * h].reshape(-1, h) ** 2).mean(1) + 1e-12)
q = 20 * np.log10(r)
a = None
for i, v in enumerate(list(q) + [0]):
    if v < -60 and a is None:
        a = i
    elif v >= -60 and a is not None:
        if i - a >= 3:
            out.append(f'under -60 dBFS {fmt(a / 10)}-{fmt(i / 10)}')
        a = None
for c in cuts[1:]:
    i = int(c * 10)
    if 5 < i < len(q) - 5:
        A, B = q[i - 4:i].max(), q[i + 1:i + 5].max()
        if abs(A - B) > 26:
            out.append(f'jump at cut {fmt(c)}: {A:.0f} -> {B:.0f} dB')
open(C + f'ep4_audioqa_{V}.txt', 'w', encoding='utf-8').write('\n'.join(out))
print('\n'.join(out))
