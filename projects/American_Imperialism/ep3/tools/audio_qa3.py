"""Ep 3 final audio QA (Ellis: "not crackly or muffled"): numbers for finals/audio_qa.md.

  python -X utf8 audio_qa3.py [final.mp4]     default C:/15minhistory_renders/ep3/finals/ep3_final_1080.mp4

Reads the final mp4 (its AAC decoded), the 24-bit master WAV, the voice WAV (draft_cut3 FINAL) and the mix stems
(finals/work_final/mix/stem_*.wav). Prints / writes finals/audio_qa_numbers.json:
  - loudness: integrated, LRA, true peak (ebur128 peak=true) of the master and of the decoded AAC
  - clipping: sample peak, runs of >= 3 samples at |x| >= 0.999, 4x-oversampled (inter-sample) peak of the decoded AAC
  - discontinuities: single-sample steps (2nd difference far above its +-5 ms neighbourhood) in every stem and the master,
    with the nearest edit join (shot cut, voice run edge, music start/splice)
  - spectrum: voice-active passages, raw narration vs master vs decoded AAC: bands relative to 300 Hz-1 kHz
  - spectrograms (ffmpeg showspectrumpic) of narration-heavy passages, voice WAV vs final
"""
import os, sys, json, re, subprocess, csv
import numpy as np
from scipy.signal import resample_poly, welch

FIN = 'C:/15minhistory_renders/ep3/finals/'
MP4 = sys.argv[1] if len(sys.argv) > 1 else FIN + 'ep3_final_1080.mp4'
MASTER = FIN + 'ep3_final_master.wav'
TL = json.load(open(FIN + 'ep3_final_timeline.json'))
VOICE = TL['voice_wav']
MIX = FIN + 'work_final/mix/'
SR = 48000
OUT = FIN + 'audio_qa/'
os.makedirs(OUT, exist_ok=True)


def pcm(path, ch=2):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-map', '0:a:0', '-f', 'f32le', '-ac', str(ch), '-ar', str(SR), '-'],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32)
    return x.reshape(-1, ch)


def ebur(path):
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-map', '0:a:0', '-af', 'ebur128=peak=true',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    tail = e[e.rindex('Summary'):]
    g = lambda k: float(re.search(k + r':\s+(-?[\d.]+|-inf)', tail).group(1))
    return dict(I=g('I'), LRA=g('LRA'), TP=g('Peak'))


def fmt(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


def db(x):
    return 20 * np.log10(max(float(x), 1e-12))


def clips(x, thr=0.999, run=3):
    out = []
    for c in range(x.shape[1]):
        m = np.abs(x[:, c]) >= thr
        if not m.any():
            continue
        idx = np.flatnonzero(np.diff(np.concatenate([[0], m.astype(np.int8), [0]])))
        for a, b in zip(idx[::2], idx[1::2]):
            if b - a >= run:
                out.append((a / SR, int(b - a), c))
    return out


def steps(x, k=12.0, floor=2e-3, win=480):
    """single-sample discontinuities: |2nd diff| > k x the mean |2nd diff| of the +-5 ms around it (and > floor)"""
    from scipy.ndimage import uniform_filter1d
    m = x.mean(1).astype(np.float64)
    d = np.abs(m[2:] - 2 * m[1:-1] + m[:-2])
    loc = (uniform_filter1d(d, win, mode='nearest') * win - d) / (win - 1)
    cand = np.flatnonzero((d > floor) & (d > k * np.maximum(loc, 1e-7)))
    out = []
    for i in cand:
        if out and i - out[-1][0] < SR // 50:
            if d[i] > out[-1][1]:
                out[-1] = (i, d[i], loc[i])
        else:
            out.append((i, d[i], loc[i]))
    return [(int(i + 1) / SR, v, l) for i, v, l in out]


def join_check(x, J, near_ms=2.0, ctx_ms=40.0, order=16):
    """at every edit join: a 16-pole linear predictor fitted on the +-40 ms around the join; the largest prediction
    residual within +-2 ms of the join against the 99th percentile of the residual elsewhere in that window. Speech,
    sibilants, music and noise beds are predicted about equally well everywhere (ratio ~1-2); a step or click is not
    (one sample of large residual: ratio well above 3)."""
    m = x.mean(1).astype(np.float64)
    n0, n1 = int(near_ms * SR / 1000), int(ctx_ms * SR / 1000)
    res = []
    for t, lab in J:
        i = int(round(t * SR))
        if i - n1 - order < 0 or i + n1 >= len(m):
            continue
        seg = m[i - n1 - order:i + n1]
        if np.abs(seg).max() < 1e-4:
            res.append((t, lab, 0.0, 0.0))
            continue
        X = np.stack([seg[order - k - 1:len(seg) - k - 1] for k in range(order)], 1)
        y = seg[order:]
        a, *_ = np.linalg.lstsq(X, y, rcond=None)
        e = np.abs(y - X @ a)
        c = n1                                     # index of the join in e
        near = e[c - n0:c + n0].max()
        ctx = np.concatenate([e[:c - n0], e[c + n0:]])
        res.append((t, lab, near / max(np.percentile(ctx, 99), 1e-9), near))
    return res


def joins():
    J = []
    for r in csv.DictReader(open(FIN + 'ep3_final_shots.csv', encoding='utf-8')):
        m, s = r['out_in'].split(':')
        J.append((int(m) * 60 + float(s), 'cut #' + r['#']))
    for b in TL['brand']:
        J.append((b['o0'], 'brand ' + os.path.basename(b['src'])))
    for ch, maps in TL['chmaps'].items():
        for a, b, o in maps:
            J.append((o, f'voice run ch{ch} in'))
            J.append((o + b - a, f'voice run ch{ch} out'))
    for f, t, ln, a0 in TL['extra_voice']:
        J.append((t, 'take ' + os.path.basename(f)))
    rep = FIN + 'ep3_mix_final_report.txt'
    if os.path.exists(rep):
        for m in re.finditer(r'(\d+):(\d\d\.\d\d)', open(rep, encoding='utf-8').read()):
            J.append((int(m.group(1)) * 60 + float(m.group(2)), 'mix event'))
    return sorted(J)


def near(J, t):
    best = min(J, key=lambda j: abs(j[0] - t))
    return f'{best[1]} at {fmt(best[0])} ({t - best[0]:+.3f} s)'


def bands(x, act):
    """PSD over voice-active 0.5 s blocks; band levels relative to 300 Hz-1 kHz"""
    m = x.mean(1)
    n = int(0.5 * SR)
    blocks = [m[i:i + n] for i in range(0, len(m) - n, n) if act[i:i + n].mean() > 0.9]
    f, P = welch(np.concatenate(blocks), SR, nperseg=8192)
    ref = P[(f >= 300) & (f < 1000)].mean()
    B = {'2-5 kHz presence': (2000, 5000), '5-8 kHz': (5000, 8000), '8-12 kHz air': (8000, 12000),
         '12-16 kHz': (12000, 16000), '16-20 kHz': (16000, 20000), '20-24 kHz': (20000, 23900)}
    return {k: round(10 * np.log10(P[(f >= a) & (f < b)].mean() / ref + 1e-30), 1) for k, (a, b) in B.items()}, (f, P)


def spectrogram(src, t, d, out, title):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-t', f'{d:.2f}', '-i', src, '-vn', '-lavfi',
                    f'aformat=channel_layouts=mono,showspectrumpic=s=1200x400:legend=1:fscale=lin:scale=log:stop=24000:'
                    f'color=intensity',
                    out], check=True)


def main():
    R = {}
    R['ebur_master'] = ebur(MASTER)
    R['ebur_aac'] = ebur(MP4)
    a = pcm(MP4)
    mw = pcm(MASTER)
    R['aac_sample_peak_dbfs'] = round(db(np.abs(a).max()), 2)
    R['master_sample_peak_dbfs'] = round(db(np.abs(mw).max()), 2)
    up = resample_poly(a.astype(np.float64), 4, 1, axis=0)
    R['aac_4x_intersample_peak_dbfs'] = round(db(np.abs(up).max()), 2)
    R['aac_overs_above_minus1'] = int((np.abs(up) > 10 ** (-1 / 20)).sum())
    R['aac_clip_runs'] = [(fmt(t), n, c) for t, n, c in clips(a)]
    R['master_clip_runs'] = [(fmt(t), n, c) for t, n, c in clips(mw)]
    del up
    # format of the streams
    pr = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type,codec_name,sample_rate,channels,bit_rate,'
                         'profile,width,height,pix_fmt,r_frame_rate:format=duration', '-of', 'json', MP4],
                        capture_output=True, text=True).stdout
    R['mp4_streams'] = json.loads(pr)
    # discontinuities
    J = joins()
    v = pcm(VOICE)
    st = {'voice': v}
    for nm in ('music', 'amb', 'hits', 'clicks'):
        p = MIX + f'stem_{nm}.wav'
        if os.path.exists(p):
            st[nm] = pcm(p)
    st['master'] = mw
    st['aac'] = a
    R['joins_checked'] = len(J)
    R['join_clicks'] = {}
    for nm, x in st.items():
        jc = join_check(x, J)
        bad = sorted([r for r in jc if r[2] > 3.0 and r[3] > 2e-4], key=lambda r: -r[2])
        R['join_clicks'][nm] = [dict(t=fmt(t), at=lab, ratio=round(rt, 1), step=round(float(pk), 4)) for t, lab, rt, pk in bad[:40]]
        R['join_clicks'][nm + '_count'] = len(bad)
        R['join_clicks'][nm + '_max_ratio'] = round(max([r[2] for r in jc] or [0]), 1)
    R['steps'] = {}
    for nm, x in st.items():
        h = steps(x)
        R['steps'][nm] = [dict(t=fmt(t), size=round(float(s), 4), local=round(float(l), 5), near=near(J, t)) for t, s, l in h[:60]]
        R['steps'][nm + '_count'] = len(h)
    # voice activity from the voice wav (same rule as the duck)
    hop = SR // 100
    k = len(v) // hop
    r = np.sqrt((v[:k * hop].mean(1).reshape(k, hop) ** 2).mean(1))
    act = np.repeat((20 * np.log10(r + 1e-9) > -36).astype(np.float32), hop)
    n = min(len(act), len(mw), len(a))
    R['bands_voice'], _ = bands(v[:n], act[:n])
    R['bands_master'], _ = bands(mw[:n], act[:n])
    R['bands_aac'], _ = bands(a[:n], act[:n])
    # where the AAC's spectrum stops (whole file): highest freq within 60 dB of the 1 kHz band
    for nm, x in (('master', mw), ('aac', a)):
        f, P = welch(x.mean(1)[:SR * 300], SR, nperseg=16384)
        ref = P[(f > 800) & (f < 1200)].mean()
        live = f[10 * np.log10(P / ref + 1e-30) > -70]
        R[f'{nm}_top_freq_hz_within_70dB'] = int(live.max())
    json.dump(R, open(OUT + 'audio_qa_numbers.json', 'w'), indent=1, default=str)
    print(json.dumps({k: R[k] for k in R if k not in ('steps', 'mp4_streams')}, indent=1, default=str))
    for nm in st:
        print(nm, 'join clicks (ratio > 3):', R['join_clicks'][nm + '_count'], 'max ratio', R['join_clicks'][nm + '_max_ratio'])
        for h in R['join_clicks'][nm][:15]:
            print('   ', h)
    # spectrograms: narration-heavy passages
    for i, (t, lab) in enumerate([(66.0, 'ch2 narration over music'), (430.0, 'ch7 Senate / Santa Mesa'),
                                  (560.0, 'ch8 narration'), (995.0, 'ch15 narration')]):
        spectrogram(VOICE, t, 8.0, OUT + f'spec{i + 1}_a_voice_raw.png', f'{fmt(t)} raw narration (voice WAV) - {lab}')
        spectrogram(MP4, t, 8.0, OUT + f'spec{i + 1}_b_final_aac.png', f'{fmt(t)} final mix (decoded AAC) - {lab}')
    print('wrote', OUT)


if __name__ == '__main__':
    main()
