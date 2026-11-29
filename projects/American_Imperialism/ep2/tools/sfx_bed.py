"""Ep 2 ambience beds: reads rough_cut_v2's CUT and the narration timings, lays the matching ambience (ep2/sfx/, made by
sfx_gen.py) under every 3D shot, and writes one ambience stem per chapter. Explainers, slates and quote cards get none.

  python -X utf8 tools/sfx_bed.py stems [CH ...]          -> build/sfx_stems/chNN_amb.wav (all chapters by default)
  python -X utf8 tools/sfx_bed.py test1 | test4 | test7   -> preview mixes in D:/.../ep2/renders/ (voice + cue + ambience)

Levels (Ep 1 mix rules, LESSONS_EP1 section 7, plus the ambience):
  voice -18 LUFS (as recorded), music bed -32 LUFS, ambience: each shot's main layer -36 LUFS, extra layers below it
  (gain-matched from each file's measured loudness); music and ambience both ducked ~6 dB under the voice by the same
  sidechain, its key padded with apad so nothing cuts out when the voice stops; master loudnorm -14 LUFS.
Joins: each shot's bed fades in and out over FADE s, overlapping the cut by half of that, so there is never a hard start.
A loop's in-point is the chapter time modulo its length, so two shots of the same set cross-fade on the same material.
The stem is the bed BEFORE ducking (the duck needs the voice); mix() applies it.
"""
import functools, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import rough_cut_v2 as rc                                     # CUT, words(), at(), FPS

EP2 = os.path.abspath(os.path.join(HERE, '..'))
SFX = os.path.join(EP2, 'sfx')
STEMS = os.path.join(EP2, 'build', 'sfx_stems')
RENDERS = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders'
VOICE_LUFS, BED_LUFS, AMB_LUFS, MASTER_LUFS = -18.0, -32.0, -36.0, -14.0
FADE = 0.5                # seconds of fade at each cut (centred on the cut)
HEAD, TAIL = 1.0, 1.5     # fade in at the start of the chapter, fade out at its end
SR = 48000
COMP = 'acompressor=threshold=0.05:ratio=6:attack=2:release=150:knee=4'

# visual file name (regex on the path) -> [(sound, dB relative to the -36 LUFS main layer), ...]; first match wins
BEDS = [
    (r'santiago', [('santiago_breeze_loop', 0), ('santiago_column_loop', -3), ('santiago_flag_loop', -7)]),
    (r'countryside_surround_ring', [('countryside_ring_wind_loop', 0)]),
    (r'countryside_tent', [('countryside_tent_night_loop', 0)]),
    (r'countryside_burning', [('countryside_fire_loop', 0), ('countryside_ring_wind_loop', -8)]),
    (r'countryside_town', [('countryside_town_loop', 0), ('countryside_ring_wind_loop', -8)]),
    (r'parkrow_(dome|frontpage)', [('parkrow_press_loop', 0), ('parkrow_street_loop', -8)]),
    (r'parkrow_rally', [('parkrow_rally_loop', 0), ('parkrow_street_loop', -8)]),
    (r'parkrow_(tiltdown|run)', [('parkrow_street_loop', 0), ('parkrow_newsboys_loop', -4)]),
    (r'parkrow', [('parkrow_street_loop', 0), ('parkrow_newsboys_loop', -6)]),
    (r'hills_beach', [('hills_surf_loop', 0), ('hills_ridge_morning_loop', -10)]),
    (r'hills_ridge', [('hills_ridge_morning_loop', 0)]),
    (r'hills_(road|march)', [('hills_march_loop', 0), ('hills_ridge_morning_loop', -6)]),
    (r'hills_(climb|charge|crest)', [('hills_battle_far_loop', 0), ('hills_ridge_morning_loop', -6)]),
    (r'hills_trail', [('hills_ridge_morning_loop', 0), ('hills_battle_far_loop', -8)]),
    (r'hills_(ward|cots)', [('hills_rain_canvas_loop', 0)]),
    (r'ph_town', [('ph_town_rice_loop', 0)]),
    (r'maine_blast|havana|harbor', [('harbor_night_loop', 0)]),   # Ep 1 Havana harbor clips (no sound of their own)
]

# one-shots: chapter -> [(sound, words it lands on ('' = chapter time 0), seconds after that, dB rel. to -36 LUFS)]
# The word times are narration times; the test mixes shift them with the voice.
# hits: sound effects synced to the picture, on their own track (Ep 1 rule: sfx skip the duck), so a boom can stand
# well above the beds. chapter -> [(sound, shot index, event time inside the shot, onset inside the sound, LUFS)]
# maine_blast.mp4: the flash is frame 36 (1.20 s; mean luma 61 -> 201). The boom file starts on its hit (onset 0.0).
# Mostly below 150 Hz (above 1 kHz it is ~17 dB down), so it sits under the voice rather than over it.
HITS = {
    6: [('harbor_maine_blast_spot', 0, 1.20, 0.0, -22.0)],
}

SPOTS = {
    1: [('santiago_vultures_spot', '', 0.3, -4), ('santiago_bugle_spot', 'Their general is', -0.8, -6)],
    4: [('parkrow_streetcar_bell_spot', 'In the 1890s', 1.2, -4)],
    8: [('santiago_vultures_spot', '', 1.0, -4)],
    11: [('santiago_bugle_spot', '', 2.0, -8)],
}


@functools.lru_cache(None)
def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


@functools.lru_cache(None)
def dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True).stdout)


def wav(name):
    return os.path.join(SFX, name + '.wav')


def bed_for(vis):
    if vis[0] not in ('still', 'clip'):
        return []
    for pat, layers in BEDS:
        if re.search(pat, os.path.basename(vis[1])):
            return layers
    return []


def timeline(ch, lead=0.0, length=None):
    """[(t0, t1, layers)] for the chapter, in stem time (the narration starts at `lead`)."""
    shots = dict(rc.CUT)[ch]
    ws, d, _ = rc.words(ch)
    starts, t = [], 0.0
    for k, (phrase, vis) in enumerate(shots):
        t = 0.0 if k == 0 else rc.at(ws, phrase, t)
        starts.append(t)
    total = length if length else d + 0.6 + lead
    st = [0.0] + [s + lead for s in starts[1:]]
    st = [round(s * rc.FPS) / rc.FPS for s in st]         # the rough cut cuts on whole frames
    return [(a, b, bed_for(vis)) for (a, b, (_, vis)) in zip(st, st[1:] + [total], shots)], total, ws


def render(f, off, length, af):
    """One layer -> float32 stereo samples at SR (one input per ffmpeg call: a big amix of delayed loops can stall)."""
    n = int((length + off) / dur(f)) + 2
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-stream_loop', str(n), '-ss', f'{off:.3f}', '-i', f,
                        '-t', f'{length:.3f}', '-af', f'aresample={SR},aformat=channel_layouts=stereo,{af}',
                        '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2)


def stem(ch, lead=0.0, length=None, out=None):
    """Write the chapter's ambience stem (pre-duck) and return its path, or None if the chapter has no 3D shot."""
    shots, total, ws = timeline(ch, lead, length)
    buf = np.zeros((int(total * SR) + 1, 2), np.float32)
    any_ = False

    def add(x, t):
        i = int(round(t * SR))
        x = x[:len(buf) - i]
        buf[i:i + len(x)] += x

    for k, (t0, t1, layers) in enumerate(shots):
        first, last = t0 <= 0.0, t1 >= total - 1e-3
        a = t0 if first else t0 - FADE / 2
        b = t1 if last else t1 + FADE / 2
        fi, fo = (HEAD if first else FADE), (TAIL if last else FADE)
        for name, rel in layers:
            f = wav(name)
            g = AMB_LUFS + rel - lufs(f)
            add(render(f, a % dur(f), b - a, f'volume={g:.2f}dB,afade=t=in:d={fi},afade=t=out:st={b - a - fo:.3f}:d={fo}'), a)
            any_ = True
    for name, phrase, off, rel in SPOTS.get(ch, []):
        t = (rc.at(ws, phrase, 0) + lead if phrase else 0.0) + off
        f = wav(name)
        g = AMB_LUFS + rel - lufs(f)
        add(render(f, 0.0, dur(f), f'volume={g:.2f}dB,afade=t=in:d=0.05'), max(t, 0.0))
    if not any_:
        return None
    out = out or os.path.join(STEMS, f'ch{ch:02d}_amb.wav')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    pcm = (np.clip(buf, -1, 1) * 32767).astype('<i2')
    raw = out.replace('.wav', '_raw.wav')
    with wave.open(raw, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    # tame stray clanks/snaps so nothing in a -36 LUFS bed jumps out (peaks above -26 dBFS squeezed 6:1)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', COMP, '-c:a', 'pcm_s16le', out], check=True)
    os.remove(raw)
    used = sum(1 for s in shots if s[2])
    print(f'ch{ch:02d}: {used}/{len(shots)} shots with ambience, {total:.1f} s, peak {np.abs(buf).max():.3f} -> {out}', flush=True)
    return out


def hits(ch, lead=0.0, length=None):
    """The chapter's synced hits as their own stem (build/sfx_stems/chNN_hits.wav), or None."""
    if ch not in HITS:
        return None
    shots, total, _ = timeline(ch, lead, length)
    buf = np.zeros((int(total * SR) + 1, 2), np.float32)
    for name, k, ev, onset, lv in HITS[ch]:
        f = wav(name)
        x = render(f, 0.0, dur(f), f'volume={lv - lufs(f):.2f}dB')
        i = int(round((shots[k][0] + ev - onset) * SR))
        x = x[:len(buf) - i]
        buf[i:i + len(x)] += x
    out = os.path.join(STEMS, f'ch{ch:02d}_hits.wav')
    os.makedirs(STEMS, exist_ok=True)
    with wave.open(out, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(buf, -1, 1) * 32767).astype('<i2').tobytes())
    print(f'ch{ch:02d}: {len(HITS[ch])} hit(s), peak {np.abs(buf).max():.3f} -> {out}', flush=True)
    return out


def mix(video, voice, amb, cues, out, voice_at=0.0, length=None, hit=None):
    """voice + music cues (each [file, start in output, length or None]) + ambience stem, by the Ep 1 rules.
    Music and ambience are ducked by the same padded voice key; master to -14 LUFS."""
    T = length or dur(video)
    va = int(voice_at * 1000)
    ins = ['-i', video, '-i', voice, '-i', amb] + (['-i', hit] if hit else [])
    n0 = 4 if hit else 3
    fc = [f'[1:a]aresample={SR},aformat=channel_layouts=stereo,adelay={va}:all=1,apad,atrim=0:{T:.3f},asplit=3[v][k1][k2]']
    tags = []
    for j, (f, at, ln) in enumerate(cues):
        ins += ['-i', f]
        ln = min(ln or 1e9, dur(f), T - at)
        g = BED_LUFS - lufs(f)
        fc.append(f'[{n0 + j}:a]aresample={SR},aformat=channel_layouts=stereo,atrim=0:{ln:.3f},volume={g:.2f}dB,'
                  f'afade=t=in:d=0.6,afade=t=out:st={ln - 2.0:.3f}:d=2.0,adelay={int(at * 1000)}:all=1[c{j}]')
        tags.append(f'[c{j}]')
    fc.append(''.join(tags) + f'amix=inputs={len(tags)}:normalize=0,apad,atrim=0:{T:.3f}[mus]')
    fc.append(f'[2:a]aresample={SR},apad,atrim=0:{T:.3f}[amb]')
    duck = 'sidechaincompress=threshold=0.02:ratio=4:attack=80:release=600:makeup=1'
    fc.append(f'[mus][k1]{duck}[mus_d]')
    fc.append(f'[amb][k2]{duck}[amb_d]')
    if hit:
        fc.append(f'[3:a]aresample={SR},apad,atrim=0:{T:.3f}[hit]')
    fc.append(f'[v][mus_d][amb_d]{"[hit]" if hit else ""}amix=inputs={4 if hit else 3}:normalize=0,loudnorm=I={MASTER_LUFS}:TP=-1.0:LRA=11[a]')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *ins, '-filter_complex', ';'.join(fc), '-map', '0:v', '-map', '[a]',
                    '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p',
                    '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-t', f'{T:.3f}', out], check=True)
    print('wrote', out, f'{T:.1f} s, {lufs(out):.1f} LUFS', flush=True)


def voice(ch):
    return rc.words(ch)[2]


M = os.path.join(EP2, 'music')
P = rc.P


def test(ch):
    if ch == 1:      # the long open move, voice 2 s in (cue_times: E2_T1a pre 2.0), as preview_open.py
        v = P + 'santiago_long/santiago_open_long_960.mp4'
        a = stem(1, lead=2.0, length=dur(v), out=os.path.join(STEMS, 'ch01_amb_open_long.wav'))
        mix(v, voice(1), a, [(os.path.join(M, 'Gate Open.mp3'), 0.0, None)],
            f'{RENDERS}/preview_ch01_open_with_sfx.mp4', voice_at=2.0)
    elif ch == 4:    # the rough cut's ch 4 picture (stills with push-ins), voice at 0
        v = f'{RENDERS}/rough_v2/ch04.mp4'
        mix(v, voice(4), stem(4), [(os.path.join(M, 'Newspaper Wars - 4.mp3'), 0.0, None)],
            f'{RENDERS}/preview_ch04_parkrow_with_sfx.mp4')
    elif ch == 6:    # the blast and the first line; T5a "The Maine" enters 0.5 s after the flash (cue_times.json)
        v = f'{RENDERS}/rough_v2/ch06.mp4'
        mix(v, voice(6), stem(6), [(os.path.join(M, 'The Maine - 2.mp3'), 1.7, 30.84)],
            f'{RENDERS}/preview_ch06_blast_with_sfx.mp4', length=32.5, hit=hits(6))
    elif ch == 7:    # T6a "A Splendid Little War" to 87.4 s, then T6b "The Cost" (cue_times.json)
        v = f'{RENDERS}/rough_v2/ch07.mp4'
        mix(v, voice(7), stem(7), [(os.path.join(M, 'A Splendid Little War - 5.mp3'), 0.0, 87.4 + 1.0),
                                   (os.path.join(M, 'The Cost - 4.mp3'), 87.4, None)],
            f'{RENDERS}/preview_ch07_hills_with_sfx.mp4')


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'stems'
    if cmd == 'stems':
        for ch in ([int(x) for x in sys.argv[2:]] or [c for c, _ in rc.CUT]):
            stem(ch)
            hits(ch)
    elif cmd.startswith('test'):
        test(int(cmd[4:]))
