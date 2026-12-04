"""Ep 3 rough cut v2 MIX: Ellis's Suno cues (one per chunk, click to click), the logo clicks, the ambience/hits stems,
the phone-safe duck / EQ / master, the phone check and the join scan. (Ep 2's draft_cut.py build_audio, made a separate
step: draft_cut3.py writes the narration-only cut + timeline, sfx_bed3.py the ambience + hits stems, this lays the rest.)

  python -X utf8 tools/mix3.py plan        print each chunk's span, its cue and the edit chosen (no audio written)
  python -X utf8 tools/mix3.py             build the mix -> ep3_roughcut_v2.mp4 (+ _phone.mp4, report)
  python -X utf8 tools/mix3.py phone       only the phone copy (640x360, ~140k video, AAC 48k, < 30 MB)

Chunks: the stretches between logo clicks (the click is BREAK_CLICK s into break.mp4). Ch 1 runs from 0:00; ch 2 starts
under the title card (the intro has its own jingle); ch 8's chunk includes the content note; ch 11+12 share one; ch 15
carries on at level through the end screen. Each cue starts on its click and ends on the next one:
  - a cue longer or shorter than its chunk gets ONE splice: cue[0:a] + cue[b:], b - a = (cue - chunk) rounded to whole
    beats (the beat from the cue's onset autocorrelation), a/b where the music around them matches best (band spectra of
    2 s either side), 1.0 s equal-power crossfade; the sub-beat rest is taken off the head (or left as the cue's own tail);
  - so every cue keeps its own opening and its own ending, landing on the next click (short 0.3 s fade at the click);
  - Ally (ch 3) is joined from Ellis's three Suno clips (see ALLY) so the march sits under Kawit independence and Part C
    under the mock battle.
Levels: each cue level-matched by its measured LUFS to BED_LUFS, EQ'd (less low end, a dip at 2.5 kHz for the voice),
envelope-ducked MUSIC_DUCK_DB under the voice (recovering in pauses); ambience/hits ducked as sfx_bed3 does; logo clicks
level-matched by their loudest 400 ms and not ducked; master two-pass loudnorm to -14 LUFS + limiter.
Never D:. Nothing committed.
"""
import functools, json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sfx_bed3 as sb  # noqa: E402

EP3 = os.path.abspath(os.path.join(HERE, '..'))
MUS = os.path.join(EP3, 'music', 'imp3 music')
CUT = 'C:/15minhistory_renders/ep3/previews/cut/'
VER = 'final'                  # frozen: v2 mix3_v2.py, v3/v4 mix3_v4.py, v5 mix3_v5.py, v6 mix3_v6.py, v7 mix3_v7.py
# FINAL (Dec 3): the v7 mix, unchanged in its cues / edits / levels / duck / EQ, on the 1080 final picture, with a lossless
# chain: the narration is read from draft_cut3's float voice WAV (v2-v7 decoded it from the _vo.mp4's 160k AAC), the master
# is written 24-bit (ep3_final_master.wav, 48 kHz) and encoded once to AAC 320k with a 20 kHz cutoff; the phone copy is
# made from the master mp4 and touches nothing else.
FINALMODE = VER == 'final'
if FINALMODE:
    CUT = 'C:/15minhistory_renders/ep3/finals/'
    TL, VO = CUT + 'ep3_final_timeline.json', CUT + 'ep3_final_vo.mp4'
    FINAL, PHONE = CUT + 'ep3_final_1080.mp4', CUT + 'ep3_final_phone.mp4'
    WORK, REPORT, PHONECHECK = CUT + 'work_final/mix/', CUT + 'ep3_mix_final_report.txt', CUT + 'ep3_final_phonecheck.txt'
    MASTER = CUT + 'ep3_final_master.wav'
else:
    TL = CUT + f'ep3_roughcut_{VER}_timeline.json'
    VO = CUT + f'ep3_roughcut_{VER}_vo.mp4'
    FINAL = CUT + f'ep3_roughcut_{VER}.mp4'
    PHONE = CUT + f'ep3_roughcut_{VER}_phone.mp4'
    WORK = CUT + f'work_{VER}/mix/'
    REPORT = CUT + f'ep3_mix_{VER}_report.txt'
    PHONECHECK = CUT + f'ep3_roughcut_{VER}_phonecheck.txt'
    MASTER = WORK + 'master.wav'
AAC = ['-c:a', 'aac', '-b:a', '320k', '-cutoff', '20000'] if FINALMODE else ['-c:a', 'aac', '-b:a', '192k']
LIMIT = float(os.environ.get('MIX_LIMIT', '0.80'))
SR = 48000
for p in (CUT, WORK):
    assert not p.upper().startswith('D:'), 'never D:'

BREAK_CLICK = 0.45             # the click's onset in break.mp4 (its loudest 10 ms is at 0.50)
VOICE_LUFS, BED_LUFS, MASTER_LUFS = -18.0, -24.0, -14.0
MUSIC_DUCK_DB = 6.5
CLICK_MMAX = {'break.mp4': -21.0, 'intro.mp4': -17.0, 'title.mp4': -22.0}   # loudest 400 ms (momentary) of each beat
MUSIC_CHAIN = ('highpass=f=70,equalizer=f=110:t=q:w=0.9:g=-3,equalizer=f=320:t=q:w=1.0:g=-2,'
               'equalizer=f=2500:t=q:w=1.2:g=-2.5')
XF = 1.0

# chunk -> cue (Ellis's file names); start/end are resolved from the timeline in chunks()
CUES = [
    ('ch 1', 'Bell - 4.mp3'),
    ('ch 2', 'The Question (3) - 3.mp3'),
    ('ch 3', 'ALLY'),
    ('ch 4', 'Stepping Stones.mp3'),
    ('ch 5', 'Keep Them.mp3'),
    ('ch 6', 'Anti-Imperialists.mp3'),
    ('ch 7', 'First Shot.mp3'),
    ('ch 8', 'The War Nobody Named.mp3'),
    ('ch 9', 'Siege.mp3'),
    ('ch 10', 'Back to Balangiga.mp3'),
    ('ch 11+12', 'Howling He Has.mp3'),
    ('ch 13', 'Over.mp3'),
    ('ch 14', 'Bells 2.mp3'),
    ('ch 15+end', 'Back to the Question.mp3'),
]
# Ally: three Suno clips (not joined by Suno). By ear-proxy: 'Ally - 2' = A, the rondalla build (59.6 s, centroid ~1.3 kHz,
# rising); 'Ally - 1' = B, the march (brightest ~2.0 kHz, loudest -13.1 LUFS); 'Ally Part C' = C, the aftermath (quiet
# -16.4 LUFS, dark ~1.0 kHz, snare roll). All 99.4 bpm (beat 0.604 s). No audio is shared between the clips (cross-
# correlation peaks <= 0.16), so the joins are found by spectral continuity: B continues A at 47.68 s (band-spectrum
# distance 0.25 vs a median 0.95: the Suno extend point); C matches nowhere in B (best 1.18 vs 1.66), so C goes in on a
# phrase end of the march with a 1 s equal-power crossfade.
ALLY = dict(A='Ally - 2.mp3', B='Ally - 1.mp3', C='Ally Part C.mp3', a_ext=47.68,
            march_at=('3', 'at his house'),          # the march lands here (A's extend point)
            b_end=14.47,                              # B: 1.5 phrases (24 beats from its first beat), ends on "It didn't come"
            )


# ================================================================================================ helpers
def ff(*a):
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)


@functools.lru_cache(None)
def pcm(path, start=0.0, length=None, af=''):
    a = ['ffmpeg', '-loglevel', 'error', '-ss', f'{start:.3f}', '-i', path]
    if length:
        a += ['-t', f'{length:.3f}']
    if af:
        a += ['-af', af]
    a += ['-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']
    return np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2)


def lufs_of(x):
    tmp = WORK + '_lufs.wav'
    write(tmp, x)
    return sb.lufs.__wrapped__(tmp)


def mmax(x):
    """loudest momentary (400 ms) loudness, approx. (K-weighting skipped: RMS in dBFS - 0.7)"""
    m = x.mean(1)
    n = int(0.4 * SR)
    if len(m) < n:
        return 20 * np.log10(np.sqrt((m ** 2).mean()) + 1e-9) - 0.7
    c = np.concatenate([[0], np.cumsum(m.astype(np.float64) ** 2)])
    return 10 * np.log10((c[n:] - c[:-n]).max() / n + 1e-12) - 0.7


def write(path, x):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())


def write_f32(path, x):
    """float WAV (no clipping in the stems before the master)"""
    import struct
    data = np.ascontiguousarray(x, dtype='<f4').tobytes()
    with open(path, 'wb') as f:
        f.write(b'RIFF' + struct.pack('<I', 36 + len(data)) + b'WAVEfmt ' + struct.pack('<IHHIIHH', 16, 3, 2, SR, SR * 8, 8, 32)
                + b'data' + struct.pack('<I', len(data)) + data)


def add(buf, x, t):
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    x = x[:max(0, len(buf) - i)]
    buf[i:i + len(x)] += x


def fmt(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


# ================================================================================================ music analysis
HOP, NF = 512, 4096


def bands(x):
    """log band spectra (30 bands 150 Hz-10 kHz), level-normalised per frame, at SR/HOP fps"""
    m = x.mean(1) if x.ndim > 1 else x
    n = max(0, (len(m) - NF) // HOP)
    idx = np.arange(NF)[None, :] + HOP * np.arange(n)[:, None]
    S = np.abs(np.fft.rfft(m[idx] * np.hanning(NF), axis=1))
    f = np.fft.rfftfreq(NF, 1 / SR)
    e = np.geomspace(150, 10000, 31)
    B = np.stack([S[:, (f >= e[i]) & (f < e[i + 1])].mean(1) for i in range(30)], 1)
    L = np.log(B + 1e-6)
    return L, L - L.mean(1, keepdims=True)


def beat_period(L):
    o = np.maximum(0, np.diff(L, axis=0)).sum(1)
    o = o - o.mean()
    ac = np.correlate(o, o, 'full')[len(o) - 1:]
    fps = SR / HOP
    lags = np.arange(len(ac))
    bpm = 60 * fps / np.maximum(lags, 1)
    m = (bpm > 70) & (bpm < 150)
    return lags[m][np.argmax(ac[m])] / fps


def eff_len(x, floor=-40.0):
    """the cue's length to where its tail falls under floor dBFS (Suno files end in a fade / silence)"""
    m = x.mean(1)
    hop = SR // 20
    k = len(m) // hop
    r = 20 * np.log10(np.sqrt((m[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
    on = np.where(r > floor)[0]
    return (on[-1] + 1) * hop / SR if len(on) else len(m) / SR


def best_splice(x, d, lo_frac=0.2, hi_margin=6.0, avoid=()):
    """-> (a, b, score): cue[0:a] + cue[b:], b - a = d (s, + skips, - repeats). Searched on a 0.05 s grid; the score is
    the mean distance of the level-normalised band spectra over 2 s either side of a and b (lower = more alike)"""
    L, Ln = bands(x)
    fps = SR / HOP
    dur = len(x) / SR
    w = int(2.0 * fps)
    best = None
    for a in np.arange(max(4.0, dur * lo_frac), dur - hi_margin, 0.05):
        b = a + d
        if b < 4.0 or b > dur - 4.0 or any(p0 <= a <= p1 for p0, p1 in avoid):
            continue
        ia, ib = int(a * fps), int(b * fps)
        if ia - w < 0 or ib - w < 0 or ia + w > len(Ln) or ib + w > len(Ln):
            continue
        sc = np.sqrt(((Ln[ia - w:ia + w] - Ln[ib - w:ib + w]) ** 2).mean())
        # loudness jump across the join counts too
        lj = abs(L[ia - w // 2:ia].mean() - L[ib:ib + w // 2].mean())
        sc = sc + 0.3 * lj
        if best is None or sc < best[2]:
            best = (float(a), float(b), float(sc))
    return best


def splice(x, a, b, xf=XF):
    """x[0:a] + x[b:] with an equal-power crossfade of xf s centred on the join"""
    n = int(xf * SR)
    ia, ib = int(a * SR), int(b * SR)
    h = n // 2
    k = np.linspace(0, np.pi / 2, n, dtype=np.float32)[:, None]
    head = x[:ia - h]
    mid = x[ia - h:ia - h + n] * np.cos(k) + x[ib - h:ib - h + n] * np.sin(k)
    tail = x[ib - h + n:]
    return np.concatenate([head, mid, tail])


def fit(x, need, name, log):
    """make cue x exactly need s: one beat-aligned splice; the sub-beat rest off the head (or left to the tail)"""
    E = eff_len(x)
    dur = len(x) / SR
    L, _ = bands(x)
    P = beat_period(L)
    d = E - need
    if abs(d) < 0.25:
        log.append(f'  {name}: cue {E:.1f} s vs chunk {need:.1f} s: no edit')
        y = x
    else:
        db = round(d / P) * P
        if abs(db) < 1e-6:
            db = P * np.sign(d)
        if db < 0 and -db > E * 0.55:
            # far too short: loop the middle repeatedly (crossfaded), each pass one splice of up to half the cue
            y, total = x, 0.0
            while E - need < -0.25:
                step = -min(-(E - need), E * 0.45)
                stepb = round(step / P) * P or -P
                a, b, sc = best_splice(y, stepb)
                y = splice(y, a, b)
                E = eff_len(y)
                total += -stepb
                log.append(f'  {name}: LOOPED {-stepb:.1f} s (repeat {b:.1f} -> {a:.1f} s, match {sc:.2f})')
            return y[:int(need * SR)], P
        # try the whole-beat shifts at and up to 2 beats under the exact one (the rest comes off the head): best match wins
        cands = []
        for kb in range(0, 3):
            dd = db - kb * P if db > 0 else db - kb * P
            if db > 0 and dd <= 0:
                continue
            r = best_splice(x, dd)
            if r:
                cands.append((r[2], dd, r))
        _, db, (a, b, sc) = min(cands)
        y = splice(x, a, b)
        kind = 'trimmed' if db > 0 else 'LOOPED (repeat)'
        log.append(f'  {name}: cue {E:.1f} s vs chunk {need:.1f} s: {kind} {abs(db):.1f} s = {abs(db) / P:.0f} beats '
                   f'(beat {P:.3f} s): {fmt(a)} -> {fmt(b)} in the cue, match {sc:.2f}')
        E = eff_len(y)
    r = E - need
    if r > 0:
        y = y[int(r * SR):]                       # the sub-beat rest off the head (a fade-in covers it)
        if r > 0.05:
            log.append(f'    head trimmed {r:.2f} s (0.12 s fade-in)')
        y = y.copy()
        n = int(0.12 * SR)
        y[:n] *= np.linspace(0, 1, n, dtype=np.float32)[:, None]
    elif r < -0.05:
        log.append(f'    the cue\'s own tail fills the last {-r:.2f} s (under -40 dBFS from there)')
    return y, P


def build_ally(t0, t1, march_t, log):
    """A[0..a_ext] (+ a whole-beat repeat inside A so the march lands on march_t) + B[0..b_end] + C (its head trimmed on
    a beat so its ending lands on the click)"""
    A, B, C = (pcm(os.path.join(MUS, ALLY[k])) for k in 'ABC')
    P = 0.604
    a_need = march_t - t0
    ext = ALLY['a_ext']
    hA = A[:int((ext + XF) * SR)]                 # A up to its extend point (+ the crossfade's reach)
    d = ext - a_need                              # >0: A too long for its slot, <0: repeat a little of A
    db = round(d / P) * P
    if abs(db) > 0.01:
        a, b, sc = best_splice(A[:int((ext - 1.0) * SR)], db, lo_frac=0.25, hi_margin=4.0)
        hA = splice(hA, a, b)
        log.append(f'  ally A: {"repeat" if db < 0 else "skip"} {abs(db):.2f} s ({abs(db) / P:.0f} beats) at {fmt(a)}/{fmt(b)}, match {sc:.2f}')
    lenA = len(hA) / SR - XF                       # where B[0] goes (A's extend point)
    # A -> B at the Suno extend point: a short 60 ms equal-power seam (it is a continuation, not a new phrase)
    n = int(0.06 * SR)
    k = np.linspace(0, np.pi / 2, n, dtype=np.float32)[:, None]
    iA = int(lenA * SR)
    bpart = B[:int((ALLY['b_end'] + XF) * SR)]
    ab = np.concatenate([hA[:iA - n // 2], hA[iA - n // 2:iA - n // 2 + n] * np.cos(k) + bpart[:n] * np.sin(k), bpart[n:]])
    j_bc = lenA - n / 2 / SR + ALLY['b_end'] + n / 2 / SR     # output time (cue clock) of the B -> C join
    c_need = (t1 - t0) - j_bc
    Ec = eff_len(C)
    c_in = Ec - c_need
    c_in = 0.046 + np.ceil((c_in - 0.046) / P) * P            # on C's beat (rounded up: C's own ending lands by the click)
    cpart = C[int(max(0.0, c_in - XF / 2) * SR):]
    h = int(XF / 2 * SR)
    nx = int(XF * SR)
    kx = np.linspace(0, np.pi / 2, nx, dtype=np.float32)[:, None]
    ib = int(j_bc * SR)
    out = np.concatenate([ab[:ib - h], ab[ib - h:ib - h + nx] * np.cos(kx) + cpart[:nx] * np.sin(kx), cpart[nx:]])
    log.append(f'  ally: A 0-{ALLY["a_ext"]:.2f} s (march on {fmt(march_t)}, A->B seam at cue {fmt(lenA)}, out {fmt(t0 + lenA)}), '
               f'B 0-{ALLY["b_end"]:.2f} s, C from {c_in:.2f} s (1 s crossfade at out {fmt(t0 + j_bc)}); '
               f'C ends {fmt(t0 + len(out) / SR)} vs click {fmt(t1)}')
    return out, P, {'march_out': t0 + lenA, 'bc_out': t0 + j_bc}


# ================================================================================================ the timeline
def timeline():
    T = json.load(open(TL))
    return T


def out_time(T, ch, phrase):
    import glob
    ws = json.load(open(glob.glob(os.path.join(EP3, 'public', 'audio', f'ch{int(ch):02d}_*.words.json'))[0], encoding='utf-8'))['words']
    norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    p = [norm(x) for x in phrase.split()]
    n = [norm(w['w']) for w in ws]
    t = next(ws[i]['s'] for i in range(len(n)) if n[i:i + len(p)] == p)
    for a, b, o in T['chmaps'][str(int(ch))]:
        if a - 1e-6 <= t < b:
            return o + t - a
    raise SystemExit(f'{phrase!r} is not in a sync stretch')


def audible(b, floor=-45.0):
    """(first, last) output time a brand beat's own sound is above floor dBFS (100 ms RMS)"""
    x = pcm(b['src'], b['src_in'], b['o1'] - b['o0']).mean(1)
    hop = SR // 10
    k = len(x) // hop
    r = 20 * np.log10(np.sqrt((x[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
    on = np.where(r > floor)[0]
    # v3: the jingle's last loud phrase ends before a short quiet run and a soft tail: the end = the start of the last
    # quiet run of 0.3 s+ (ch 2's cue comes in there, so no gap inside the intro)
    last = (on[-1] + 1) / 10
    q = np.where(r[:on[-1]] <= floor)[0]
    if len(q):
        runs = np.split(q, np.where(np.diff(q) > 1)[0] + 1)
        long = [g for g in runs if len(g) >= 3 and g[0] > on[0]]
        if long:
            last = long[-1][0] / 10 - 0.2
    return b['o0'] + on[0] / 10, b['o0'] + last


def chunks(T):
    """(name, cue, start, end, ring): ring = s the cue may ring on past its end (ch 1 rings out under the gap after the
    click until the intro's jingle starts); ch 2 starts where the jingle ends (under the rest of the intro and the title)"""
    clicks = [b['o0'] + BREAK_CLICK for b in T['brand'] if b['src'].endswith('break.mp4')]
    intro = next(b for b in T['brand'] if b['src'].endswith('intro.mp4'))
    j0, j1 = audible(intro)
    total = T['total']
    starts = [0.0, j1 - 0.3] + clicks[1:]
    ends = [clicks[0]] + clicks[1:] + [total]
    rings = [max(0.0, j0 - clicks[0])] + [0.15] * (len(CUES) - 1)
    assert len(starts) == len(CUES) == len(ends), (len(starts), len(CUES), len(ends))
    return [(nm, f, a, b, r) for (nm, f), a, b, r in zip(CUES, starts, ends, rings)]


def plan_music(T, log):
    out = []
    for nm, f, t0, t1, ring in chunks(T):
        log.append(f'{nm}: {fmt(t0)} - {fmt(t1)} ({t1 - t0:.1f} s): {f}')
        if f == 'ALLY':
            x, P, info = build_ally(t0, t1, out_time(T, *ALLY['march_at']), log)
            log.append(f'    march from {fmt(info["march_out"])} ("at his house in the town of Kawit"), Part C from {fmt(info["bc_out"])}')
            g_src = x
        else:
            path = os.path.join(MUS, f)
            x0 = pcm(path)
            x, P = fit(x0, t1 - t0, f, log)
            g_src = x0
        out.append(dict(name=nm, file=f, t0=t0, t1=t1, ring=ring, x=x, lufs=lufs_of(g_src)))
    return out


# ================================================================================================ the mix
def build(T, log):
    os.makedirs(WORK, exist_ok=True)
    total = T['total']
    N = int(total * SR) + SR
    music = np.zeros((N, 2), np.float32)
    clicks = np.zeros((N, 2), np.float32)
    joins = []
    for m in plan_music(T, log):
        g = BED_LUFS - m['lufs']
        # the cue runs to the click (+ its ring: 0.15 s, or ch 1's ring-out to the jingle), the fade ends there
        x = m['x'][:int((m['t1'] - m['t0'] + m['ring']) * SR)].copy() * np.float32(10 ** (g / 20))
        n = int(max(0.3, m['ring']) * SR)
        x[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None] 
        if m['t0'] > 0:
            k = int(0.02 * SR)
            x[:k] *= np.linspace(0, 1, k, dtype=np.float32)[:, None]
        add(music, x, m['t0'])
        log.append(f'    level: {m["lufs"]:.1f} LUFS -> {BED_LUFS:.1f} ({g:+.1f} dB)')
        joins.append(m['t0'])
    # the brand beats' own sound (A2), level-matched by their loudest 400 ms, not ducked
    for b in T['brand']:
        nm = os.path.basename(b['src'])
        if nm not in CLICK_MMAX:
            continue
        x = pcm(b['src'], b['src_in'], b['o1'] - b['o0']).copy()
        g = CLICK_MMAX[nm] - mmax(x)
        n = int(0.03 * SR)
        x[-n:] *= np.linspace(1, 0, n, dtype=np.float32)[:, None]
        add(clicks, x * np.float32(10 ** (g / 20)), b['o0'])
        log.append(f'click/brand {nm} at {fmt(b["o0"])}: {g:+.1f} dB (loudest 400 ms -> {CLICK_MMAX[nm]:.0f})')
    # v3: the empty belfry's wind carries on over the first logo click into the intro jingle (v2 had ~1 s of near-silence
    # there: ch 1's cue ends on its own last note, the jingle starts 1.4 s after the click)
    c1 = T['brand'][0]['o0'] + BREAK_CLICK
    j0, _ = audible(next(b for b in T['brand'] if b['src'].endswith('intro.mp4')))
    wf = sb.lev('belfry_wind_loop')
    a0, a1 = c1 - 1.0, j0 + 0.5
    wx = np.array(pcm(wf))
    wx = wx[(np.arange(int((a1 - a0) * SR)) + int(a0 * SR)) % len(wx)] * np.float32(10 ** ((VOICE_LUFS + sb.AMB_REL_VOICE - 1 - sb.lufs(wf)) / 20))
    ni, no = int(1.0 * SR), int(0.6 * SR)
    wx[:ni] *= np.linspace(0, 1, ni, dtype=np.float32)[:, None]
    wx[-no:] *= np.linspace(1, 0, no, dtype=np.float32)[:, None]
    add(clicks, wx, a0)
    log.append(f'belfry wind over the first click: {fmt(a0)}-{fmt(a1)} (jingle starts {fmt(j0)})')
    # stems
    vo = np.array(pcm(T['voice_wav'] if FINALMODE else VO))
    if FINALMODE:
        vo = vo[:int(round(T['total'] * SR))]      # the voice WAV carries 1 s of spare silence past the end
    am = np.array(pcm(CUT + f'ep3_amb_stem_{VER}.wav'))
    ht = np.array(pcm(CUT + f'ep3_hits_stem_{VER}.wav'))
    n = len(vo)
    fitn = lambda x: np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
    music, clicks, am, ht = fitn(music), fitn(clicks), fitn(am), fitn(ht)
    write_f32(WORK + 'music_raw.wav', music)
    ff('-i', WORK + 'music_raw.wav', '-af', MUSIC_CHAIN, '-c:a', 'pcm_f32le', WORK + 'music_eq.wav')
    me = fitn(np.array(pcm(WORK + 'music_eq.wav')))
    d, act, hop = sb.duck_env(vo)
    md = me * (10 ** (-MUSIC_DUCK_DB * d / 20))[:, None]
    amd = am * (10 ** (-sb.AMB_DUCK_DB * d / 20))[:, None]
    htd = ht * (10 ** (-sb.HIT_DUCK_DB * d / 20))[:, None]
    mix = vo + md + amd + htd + clicks
    if FINALMODE:                    # the opening strike is laid from before 0:00 (cut mid-ring): 10 ms in / out at the file edges
        k = int(0.010 * SR)
        mix[:k] *= np.linspace(0, 1, k, dtype=np.float32)[:, None]
        mix[-k:] *= np.linspace(1, 0, k, dtype=np.float32)[:, None]
    pre = WORK + 'premix.wav'
    write_f32(pre, mix)
    for nm, x in (('music', md), ('amb', amd), ('hits', htd), ('clicks', clicks)):
        write_f32(WORK + f'stem_{nm}.wav', x)
    phone_check(vo, md, amd, act, hop, log)
    # master: two-pass loudnorm (linear) to -14 LUFS, then a limiter
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', pre, '-af',
                        f'loudnorm=I={MASTER_LUFS}:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    ln = (f'loudnorm=I={MASTER_LUFS}:TP=-1.5:LRA=11:measured_I={j["input_i"]}:measured_TP={j["input_tp"]}:'
          f'measured_LRA={j["input_lra"]}:measured_thresh={j["input_thresh"]}:offset={j["target_offset"]}:linear=true')
    # v3: the limiter runs 4x oversampled at 0.80 (a sibilant in ch 10 decoded from AAC at +3.2 dBFS with the plain 0.85)
    ff('-i', pre, '-af', f'{ln},aresample=192000,alimiter=limit={LIMIT}:attack=2:release=60:level=false{":latency=1" if FINALMODE else ""},aresample={SR}',
       '-c:a', 'pcm_s24le' if FINALMODE else 'pcm_s16le', MASTER)
    tmp = FINAL[:-4] + '.part.mp4'
    ff('-i', VO, '-i', MASTER, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', *AAC,
       '-ar', str(SR), '-t', f'{T["total"]:.3f}', '-movflags', '+faststart', tmp)
    os.replace(tmp, FINAL)
    log.append(f'master {MASTER} (limiter {LIMIT})')
    log.append(f'wrote {FINAL}')
    scan(joins, T, log)


def phone_check(vo, md, amd, act, hop, log):
    """voice vs music inside 300 Hz - 5 kHz (what a phone speaker plays): while the voice talks / in pauses"""
    def band(x):
        x = x[::4].mean(1).astype(np.float64)
        X = np.fft.rfft(x)
        f = np.fft.rfftfreq(len(x), 4 / SR)
        X[(f < 300) | (f > 5000)] = 0
        return np.fft.irfft(X, len(x))
    bv, bm, ba = band(vo), band(md), band(amd)
    on = np.repeat(act, hop)[::4]
    L = min(len(on), len(bv))
    on, bv, bm, ba = on[:L] > 0.5, bv[:L], bm[:L], ba[:L]
    lv = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
    hm = np.abs(bm) > 1e-5
    gap = lv(bv[on]) - lv(bm[on & hm])
    # worst seconds (short-term music nearest the voice)
    sps = SR // 4
    k = L // sps
    rv = np.sqrt((bv[:k * sps].reshape(k, sps) ** 2).mean(1)) + 1e-12
    rm = np.sqrt((bm[:k * sps].reshape(k, sps) ** 2).mean(1)) + 1e-12
    onk = on[:k * sps].reshape(k, sps).mean(1) > 0.8
    g = 20 * np.log10(rv / rm)
    worst = np.argsort(np.where(onk, g, 99))[:6]
    lines = [f'phone check {VER} (300 Hz-5 kHz):',
             f'  voice while talking {lv(bv[on]):.1f} dB; music under the voice {lv(bm[on & hm]):.1f} dB '
             f'(gap {gap:.1f} dB, target 12-15); music in pauses {lv(bm[~on & hm]):.1f} dB',
             f'  ambience under the voice {lv(ba[on & (np.abs(ba) > 1e-5)]):.1f} dB',
             '  closest seconds (gap dB @ time): ' + ', '.join(f'{g[i]:.1f} @ {fmt(i * sps * 4 / SR)}' for i in sorted(worst))]
    open(PHONECHECK, 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    log += lines


def scan(joins, T, log):
    """drop-outs: silencedetect over the master, and RMS every 0.1 s across each chunk join"""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', MASTER, '-af', 'silencedetect=n=-50dB:d=0.3',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    sil = re.findall(r'silence_start: ([\d.]+)[\s\S]*?silence_end: ([\d.]+)', r)
    log.append(f'silencedetect (-50 dB, 0.3 s): {len(sil)} run(s)' + ''.join(f'\n  {fmt(float(a))}-{fmt(float(b))}' for a, b in sil))
    x = np.array(pcm(MASTER)).mean(1)
    m = np.array(pcm(WORK + 'stem_music.wav')).mean(1)
    hop = SR // 10
    worst = []
    for t in joins[1:]:
        i0, i1 = int((t - 1.0) * SR), int((t + 1.0) * SR)
        seg = x[i0:i1]
        k = len(seg) // hop
        r1 = 20 * np.log10(np.sqrt((seg[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
        ms = m[i0:i1]
        r2 = 20 * np.log10(np.sqrt((ms[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
        worst.append((t, r1.min(), r2.min()))
    log.append('joins (min RMS of the mix / of the music, 0.1 s windows, +-1 s around each click): ' +
               ', '.join(f'{fmt(t)} {a:.0f}/{b:.0f} dB' for t, a, b in worst))
    # music drop-outs anywhere inside a chunk (the music stem under -60 dB for 0.3 s+, after the first 0.5 s)
    k = len(m) // hop
    r = 20 * np.log10(np.sqrt((m[:k * hop].reshape(k, hop) ** 2).mean(1)) + 1e-9)
    low = r < -60
    runs, i = [], 5
    while i < k:
        if low[i]:
            j = i
            while j < k and low[j]:
                j += 1
            if j - i >= 3:
                runs.append((i / 10, j / 10))
            i = j
        else:
            i += 1
    log.append(f'music stem drop-outs (< -60 dB for 0.3 s+): {len(runs)}' + ''.join(f'\n  {fmt(a)}-{fmt(b)}' for a, b in runs))


def phone_copy():
    ff('-i', FINAL, '-vf', 'scale=640:360:flags=lanczos', '-c:v', 'libx264', '-preset', 'slow', '-b:v', '140k',
       '-maxrate', '200k', '-bufsize', '400k', '-c:a', 'aac', '-b:a', '48k', '-ac', '2', '-movflags', '+faststart', PHONE)
    print('wrote', PHONE, f'{os.path.getsize(PHONE) / 1e6:.1f} MB')


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'phone':
        return phone_copy()
    T = timeline()
    os.makedirs(WORK, exist_ok=True)
    log = []
    if cmd == 'plan':
        plan_music(T, log)
        print('\n'.join(log))
        return
    build(T, log)
    open(REPORT, 'w', encoding='utf-8').write('\n'.join(log) + '\n')
    print('\n'.join(log))
    phone_copy()


if __name__ == '__main__':
    main()
