"""Ep 4 master QA: python -X utf8 master_qa4.py <master.mp4> <shots csv of the master> <v4 preview cut.mp4>
 - ffprobe; duration vs the EDL
 - black frames (blackdetect) anywhere
 - each cut: is the first frame after the cut identical to the last before it (a duplicate frame across a cut)?
 - each 3D row: SSIM of the master frame against the 720p preview cut at the same time (the right shot, the right frame)
 - each 3D row: detail ratio (Laplacian energy of the frame vs the same frame through 960x540 and back): ~1.0 = upscaled source
"""
import csv, subprocess, sys, json
import numpy as np
M, CSV, PV = sys.argv[1:4]
tc = lambda s: sum(float(x) * 60 ** i for i, x in enumerate(reversed(s.split(':'))))
fmt = lambda t: f'{int(t // 60)}:{t % 60:05.2f}'


def frame(path, t, w=1920, h=1080):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.3f}', '-i', path, '-frames:v', '1', '-vf', f'scale={w}:{h},format=gray',
                        '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(h, w).astype(np.float32) if len(r) == w * h else None


def lap(a):
    return float(np.mean(np.abs(4 * a[1:-1, 1:-1] - a[:-2, 1:-1] - a[2:, 1:-1] - a[1:-1, :-2] - a[1:-1, 2:])))


def ssim(a, b):
    mu_a, mu_b = a.mean(), b.mean()
    va, vb, cov = a.var(), b.var(), ((a - mu_a) * (b - mu_b)).mean()
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    return ((2 * mu_a * mu_b + c1) * (2 * cov + c2)) / ((mu_a ** 2 + mu_b ** 2 + c1) * (va + vb + c2))


p = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,profile,width,height,r_frame_rate,pix_fmt,bit_rate:format=duration',
                               '-of', 'json', M], capture_output=True, text=True).stdout)
print('ffprobe', [{k: s.get(k) for k in ('codec_name', 'profile', 'width', 'height', 'r_frame_rate', 'pix_fmt', 'bit_rate')} for s in p['streams']], p['format']['duration'])
R = list(csv.DictReader(open(CSV, encoding='utf-8-sig')))
end = tc(R[-1]['out_out'])
print(f'EDL end {fmt(end)}  file {float(p["format"]["duration"]):.2f} s  diff {float(p["format"]["duration"]) - end:+.2f} s')
e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', M, '-vf', 'blackdetect=d=0.2:pic_th=0.97', '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
print('black:', [l.split('black_start:')[1].split(' black_dur')[0] + ' +' + l.split('black_duration:')[1].strip() for l in e.splitlines() if 'black_start' in l])
dup, low, soft = [], [], []
prev_src = None
for r in R:
    t0, t1 = tc(r['out_in']), tc(r['out_out'])
    if t0 > 0.1 and r['source'] != prev_src:
        f0 = round(t0 * 24)
        a, b = frame(M, (f0 - 0.5) / 24), frame(M, (f0 + 0.5) / 24)
        if a is not None and b is not None and np.mean(np.abs(a - b)) < 0.3:
            dup.append(fmt(t0) + ' ' + r['source'][-30:])
    prev_src = r['source']
    if r['kind'] == '3D' and t1 - t0 > 0.4:
        t = t0 + 0.2
        a = frame(M, t)
        b = frame(PV, t)
        if a is None or b is None:
            continue
        s = ssim(a[::2, ::2], b[::2, ::2])
        if s < 0.6:
            low.append(f'{fmt(t)} {r["source"][-34:]} ssim {s:.2f}')
        small = np.array(__import__('PIL.Image', fromlist=['Image']).fromarray(a.astype(np.uint8)).resize((960, 540)).resize((1920, 1080)), np.float32)
        k = lap(a) / max(lap(small), 1e-3)
        if k < 1.25:
            soft.append(f'{fmt(t)} {r["source"][-34:]} detail ratio {k:.2f}')
print('duplicate frame across a cut:', dup or 'none')
print('3D frames unlike the preview (SSIM < 0.6):', low or 'none')
print('3D frames with no detail above half resolution (ratio < 1.25):', soft or 'none')
srcs = sorted({r['source'] for r in R if r['kind'] == '3D'})
print('3D sources:', len(srcs), 'all from finals/:', all('finals/' in s for s in srcs))
