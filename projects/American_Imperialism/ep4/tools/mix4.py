"""Ep 4 MIX: the cues on disk (chosen from Ep 1-3's Suno files; SOUND_EP4.md), logo clicks, ambience and hits, duck, EQ, master.
Helpers (splice, fit, phone check, join scan) imported from ep3/tools/mix3_v7.py, not edited. Music-free by design: ch 1 up to
the last word of Wilson's line, the Dottin card to the end of the locks hold (ch 5), SIX MONTHS LATER (ch 8), the 2 s after the circle,
all of ch 11.
  python -X utf8 tools/mix4.py [v1] [plan]    -> <cut>/ep4_roughcut_v1.mp4 (+ _phone.mp4, ep4_mix_v1_report.txt)
"""
import glob, json, os, re, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, '..', '..', 'ep3', 'tools'))
import mix3_v7 as M  # noqa: E402
import sfx_bed4 as sb  # noqa: E402
P = os.path.abspath(os.path.join(HERE, '..', '..'))
VER = next((a for a in sys.argv[1:] if re.fullmatch(r'v\d+', a)), 'v1')
CUT = sb.CUT
VO, FINAL = CUT + f'ep4_roughcut_{VER}_vo.mp4', CUT + f'ep4_roughcut_{VER}.mp4'
M.EP3, M.CUT, M.VER, M.WORK = os.path.join(P, 'ep4'), CUT, VER, CUT + f'work_{VER}/mix/'
M.PHONECHECK, M.FINAL, M.PHONE = CUT + f'ep4_roughcut_{VER}_phonecheck.txt', FINAL, CUT + f'ep4_roughcut_{VER}_phone.mp4'
SR = M.SR
GAIN = {'1 last word': -8.0}  # master v2: the Gate Open head's 371-394 Hz pad read as a mosquito whine over the doors and brand break
BED_LUFS = -23.6              # the series value; ducked 6.5 dB under the voice = -30.5 (phone gap 15 dB: v1 at -25 measured 16.4)
E1, E2, E3 = 'ep1/public/audio/New Cues/', 'ep2/music/', 'ep3/music/imp3 music/'


def cue_table(T, R):
    """(name, file, t0, t1, mode, fade_in, fade_out): mode fit = the cue's own start and end on t0/t1 (one beat-aligned splice),
    head = its opening only"""
    clicks = [b['o0'] + M.BREAK_CLICK for b in T['brand'] if b['src'].endswith('break.mp4')]
    sp = {n: (a, b) for n, a, b in T['spans'] if n.startswith('ch')}
    first = lambda s, ch=None: next(r['o0'] for r in R if s in r['src'])
    j0, j1 = M.audible(next(b for b in T['brand'] if b['src'].endswith('intro.mp4')))
    ws = next(x for x in T['extra_voice'] if 'v01_wilson' in x[0])
    dem = ws[1] + ws[2] - 0.2 - 0.75                                # "democracy": the last word of the take
    c = clicks                                                        # after ch 1, 3, 4, 5, 6, 7, 8, 9
    return [
        ('1 last word', E2 + 'Gate Open.mp3', dem, j0 + 0.7, 'head', 0.25, 1.4),
        ('2 the question', E3 + 'The Question (3) - 3.mp3', j1 - 0.3, sp['ch 3'][0] + 0.3, 'fit', 1.2, 0.5),   # master v2: slow entry (416-467 Hz tone)
        ('3 Platt', E3 + 'Keep Them.mp3', sp['ch 3'][0] - 0.35, c[1], 'fit', 0.02, 0.3),
        ('4 the canal', E1 + 'Heist.mp3', c[1], c[2], 'fit', 0.02, 0.3),
        ('5a the ditch', E2 + 'Camps - 5.mp3', c[2], first('q_dottin') + 0.2, 'fit', 0.02, 1.2),
        ('5b the chain', E1 + 'Same Islands.mp3', first('ex_mahan_chain'), c[3], 'head', 0.3, 0.6),
        ('6 the police', E2 + 'A Splendid Little War - 5.mp3', c[3], c[4], 'fit', 0.02, 0.3),
        ('7 dollars', E3 + 'Anti-Imperialists.mp3', c[4], c[5], 'fit', 0.02, 0.3),
        ('8a the promise', E2 + 'Jingo - 1.mp3', c[5], first('s08_01'), 'fit', 0.02, 0.04),
        ('8b the war', E3 + 'The War Nobody Named.mp3', first('ex_mexico_huerta'), c[6], 'fit', 0.3, 0.3),
        ('9 Haiti', E3 + 'First Shot.mp3', c[6], c[7], 'fit', 0.02, 0.3),
        ('10 He has, We have', E3 + 'Howling He Has.mp3', c[7], first('decl_mark3') + 0.8, 'fit', 0.02, 0.5),
        ('12 back to the question', E3 + 'Back to the Question.mp3', sp['ch 12'][0], T['total'], 'fit', 0.3, 0.5),
    ]


def main():
    os.makedirs(M.WORK, exist_ok=True)
    T = json.load(open(CUT + f'ep4_roughcut_{VER}_timeline.json'))
    R = sb.rows(VER)
    log = [f'mix {VER}: bed {BED_LUFS} LUFS, ducked {M.MUSIC_DUCK_DB} dB']
    N = int(T['total'] * SR) + SR
    music, clicks, joins = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32), []
    for nm, f, t0, t1, mode, fi, fo in cue_table(T, R):
        src = M.pcm(os.path.join(P, f))
        log.append(f'{nm}: {M.fmt(t0)}-{M.fmt(t1)} ({t1 - t0:.1f} s): {os.path.basename(f)} [{mode}]')
        x = src[:int((t1 - t0) * SR)] if mode == 'head' else M.fit(src, t1 - t0, os.path.basename(f), log)[0][:int((t1 - t0) * SR)]
        if 'plan' in sys.argv:
            continue
        l0 = M.lufs_of(x)                                             # the part used, not the whole file
        x = np.array(x) * np.float32(10 ** ((BED_LUFS + GAIN.get(nm, 0.0) - l0) / 20))
        x = sb.ramp(x, fi, fo)
        M.add(music, x, t0)
        joins.append(t0)
        log.append(f'    level {l0:.1f} -> {BED_LUFS + GAIN.get(nm, 0.0)} LUFS')
    if 'plan' in sys.argv:
        return print('\n'.join(log))
    for b in T['brand']:
        nm = os.path.basename(b['src'])
        if nm not in M.CLICK_MMAX:
            continue
        x = M.pcm(b['src'], b['src_in'], b['o1'] - b['o0']).copy()
        x = sb.ramp(x * np.float32(10 ** ((M.CLICK_MMAX[nm] - M.mmax(x)) / 20)), 0, 0.03)
        M.add(clicks, x, b['o0'])
    vo = np.array(M.pcm(VO))
    n = len(vo)
    fitn = lambda x: np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n]
    am, ht = fitn(np.array(M.pcm(CUT + f'ep4_amb_stem_{VER}.wav'))), fitn(np.array(M.pcm(CUT + f'ep4_hits_stem_{VER}.wav')))
    music, clicks = fitn(music), fitn(clicks)
    M.write_f32(M.WORK + 'music_raw.wav', music)
    M.ff('-i', M.WORK + 'music_raw.wav', '-af', M.MUSIC_CHAIN, '-c:a', 'pcm_f32le', M.WORK + 'music_eq.wav')
    me = fitn(np.array(M.pcm(M.WORK + 'music_eq.wav')))
    d, act, hop = sb.duck_env(vo)
    md, amd, htd = (x * (10 ** (-g * d / 20))[:, None] for x, g in ((me, M.MUSIC_DUCK_DB), (am, sb.AMB_DUCK_DB), (ht, sb.HIT_DUCK_DB)))
    M.write_f32(M.WORK + 'premix.wav', vo + md + amd + htd + clicks)
    for nm, x in (('music', md), ('amb', amd), ('hits', htd)):
        M.write_f32(M.WORK + f'stem_{nm}.wav', x)
    M.phone_check(vo, md, amd, act, hop, log)
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', M.WORK + 'premix.wav', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    j = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    ln = (f'loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j["input_i"]}:measured_TP={j["input_tp"]}:measured_LRA={j["input_lra"]}:'
          f'measured_thresh={j["input_thresh"]}:offset={j["target_offset"]}:linear=true')
    M.ff('-i', M.WORK + 'premix.wav', '-af', f'{ln},aresample=192000,alimiter=limit=0.80:attack=2:release=60:level=false,aresample={SR}',
         '-c:a', 'pcm_s16le', M.WORK + 'master.wav')
    tmp = FINAL[:-4] + '.part.mp4'
    M.ff('-i', VO, '-i', M.WORK + 'master.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k' if 'master' in sys.argv else '192k', '-ar', str(SR),
         '-t', f'{T["total"]:.3f}', '-movflags', '+faststart', tmp)
    os.replace(tmp, FINAL)
    M.scan(joins, T, log)
    if 'nophone' not in sys.argv:                                    # master v2 is the upload: no phone copy
        M.phone_copy()
    open(CUT + f'ep4_mix_{VER}_report.txt', 'w', encoding='utf-8').write('\n'.join(log) + '\n')
    print('\n'.join(log))


if __name__ == '__main__':
    main()
