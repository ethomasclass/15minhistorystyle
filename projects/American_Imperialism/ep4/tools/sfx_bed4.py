"""Ep 4 ambience beds, spots and hits on the rough cut's own shot list (rules and levels of ep3/tools/sfx_bed3_v7.py, whose
helpers are imported, not edited). Ambience only under 3D rows; nothing under 2D, quotes, maps, brand, slates.
  python -X utf8 tools/sfx_bed4.py plan|stem [v1]   -> <cut>/ep4_amb_stem_v1.wav + ep4_hits_stem_v1.wav
Keys are clip names (s11_01): a re-rendered clip keeps its sound. SPOTS times = seconds from the clip's frame 0 (1 s handles)."""
import csv, functools, os, re, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'ep3', 'tools'))
import sfx_bed3_v7 as B  # noqa: E402
EP4 = os.path.abspath(os.path.join(HERE, '..'))
B.SFX = os.path.join(EP4, 'sfx')
CUT = 'C:/15minhistory_renders/ep4/master/' if 'master' in sys.argv else 'C:/15minhistory_renders/ep4/previews/cut/'
RENDERS = 'C:/15minhistory_renders/ep4/'
SR, FADE, AMB_REL_VOICE, AMB_DUCK_DB, HIT_DUCK_DB = B.SR, B.FADE, B.AMB_REL_VOICE, B.AMB_DUCK_DB, B.HIT_DUCK_DB
lufs, pcm, add, ramp, lev, wav, fmt, tc, duck_env, write = B.lufs, B.pcm, B.add, B.ramp, B.lev, B.wav, B.fmt, B.tc, B.duck_env, B.write

BEDS = {   # clip-name regex -> [(sound, dB rel. to the main layer)]; first match wins
    r's11_0[12]': [('debate_door_loop', -3)],
    r's11_03b?|s11_04': [('chamber_murmur_loop', -2)],
    r's11_13': [('village_morning_loop', 0), ('flag_rope_loop', -9), ('tropic_breeze_loop', -8)],
    r's11_': [('chamber_empty_loop', -3)],
    r's01_02': [('stokehold_furnace_loop', 0)],
    r's01_04': [('rigging_gale_loop', -5), ('storm_sea_loop', -5)],
    r's01_': [('storm_sea_loop', 0), ('rigging_gale_loop', -3)],
    r's02_01': [('havana_hush_loop', -1), ('tropic_breeze_loop', -10)],
    r's02_0[23]': [('kawit_yard_crowd_loop', -2), ('flag_rope_loop', -10)],
    r's03_': [('colon_night_loop', 0), ('bay_open_swell_loop', -14)],
    r's04_': [('culebra_works_loop', 0)],
    r's05_03': [('crowd_guarded_town_loop', -1), ('tropic_breeze_loop', -8)],
    r's05_': [('pay_line_loop', -1)],
    r's06_0[67]': [('locks_1999_loop', -1), ('flag_rope_loop', -12)],
    r's06_': [('locks_crowd_loop', -1), ('tropic_breeze_loop', -10)],
    r's6b_04': [('open_wind_loop', 0), ('bay_open_swell_loop', -5)],
    r's6b_': [('bay_open_swell_loop', 0), ('halyards_slap_loop', -8), ('rally_crowd_loop', -14)],
    r's07_01': [('harbor_hull_loop', 0), ('march_boots_loop', -5)],
    r's07_': [('march_boots_loop', 0), ('harbor_hull_loop', -8)],
    r's08_03': [('open_wind_loop', 0), ('harbor_hull_loop', -8), ('flag_rope_loop', -8)],
    r's08_': [('harbor_hull_loop', 0), ('battle_far_loop', -3), ('open_wind_loop', -8)],
    r's09_04': [('biplane_far_loop', -2), ('open_wind_loop', -5)],
    r's09_': [('truck_column_loop', 0), ('horses_harness_loop', -5), ('open_wind_loop', -9)],
    r's10_01': [('bay_open_swell_loop', 0), ('tropic_breeze_loop', -9)],
    r's10_02': [('zone_dusk_loop', 0), ('march_boots_loop', -3)],
}
SPOTS = {  # clip -> [(sound, clip time, LUFS)]  (hits track: ducked 3 dB)
    's11_01': [], 's11_06': [('pen_stops_spot', 1.1, -33)], 's11_04': [('paper_rustle_spot', 4.2, -36)],
    's11_08': [('chairs_leave_spot', 1.1, -31)], 's11_10': [('doors_shut_spot', 2.1, -27)],
    's01_01': [('bow_slam_spot', 4.3, -24)], 's01_02': [('coal_throw_spot', 2.2, -27)],
    's02_02': [('havana_cheer_spot', 2.5, -25)], 's03_03': [('ships_bell_far_spot', 2.6, -32)],
    's04_01': [('dynamite_far_spot', 3.9, -29)], 's04_03': [('dynamite_far_spot', 4.1, -25)], 's04_04': [('earth_slide_spot', 1.5, -27)],
    's06_03': [('gates_open_spot', 1.1, -30)], 's06_04': [('ship_whistle_far_spot', 3.0, -27)], 's06_07': [('crowd_1999_cheer_spot', 3.6, -27)],
    's6b_01': [('cannon_far_spot', 1.4, -27), ('cannon_answer_spot', 2.7, -30), ('cannon_far_spot', 4.0, -26), ('cannon_far_spot', 4.25, -29), ('cannon_answer_spot', 4.9, -30)], 's6b_02': [('cannon_far_spot', 1.85, -28)], 's6b_03': [('cannon_far_spot', 3.5, -31)],
    's6b_04': [('ship_whistle_far_spot', 3.4, -32)],
    's07_03': [('loco_start_spot', 1.2, -27)], 's08_01': [('church_bell_far_spot', 1.4, -30)], 's08_03': [('church_bell_far_spot', 1.0, -34)],
    's09_03': [('biplane_pass_spot', 1.4, -28)], 's10_02': [('bugle_far_spot', 1.5, -35)],
}


def lufs_x(x):
    tmp = CUT + '_lufs_tmp.wav'
    write(tmp, np.asarray(x, np.float32))
    v = lufs(tmp)
    os.remove(tmp)
    return v


def air_floor():
    """master v2: a neutral air floor (pink noise, 120 Hz-1.2 kHz, steady): no birds, no creaks. Made here, not generated."""
    p = os.path.join(B.SFX, 'air_floor_loop.wav')
    if not os.path.exists(p):
        rng = np.random.default_rng(4)
        n = 20 * SR
        f = np.fft.rfftfreq(n, 1 / SR)
        sp = (rng.normal(size=(2, len(f))) + 1j * rng.normal(size=(2, len(f)))) / np.sqrt(np.maximum(f, 20))
        sp *= ((f > 120) & (f < 1200))
        y = np.fft.irfft(sp, n).T
        write(p, (y / np.abs(y).max() * 0.3).astype(np.float32))   # periodic by construction: loops without a seam
    return 'air_floor_loop'


def rows(v):
    out = []
    for r in csv.DictReader(open(CUT + f'ep4_roughcut_{v}_shots.csv', encoding='utf-8')):
        m = re.search(r'\b(?:set\w+?_)?(s\d+b?_\d+b?)', r['source'].replace('set06b_', ''))
        out.append(dict(i=int(r['#']), o0=tc(r['out_in']), o1=tc(r['out_out']), kind=r['kind'], src=r['source'], si=float(r['src_in_s'] or 0),
                        clip=m.group(1) if m else None, note=r['note']))
    return out


def bed(c):
    return next((l for p, l in BEDS.items() if re.match(p, c)), [])


def build(v, amb, slates=False, verbose=True):
    R = rows(v)
    N = int(R[-1]['o1'] * SR) + 1
    A, H = np.zeros((N, 2), np.float32), np.zeros((N, 2), np.float32)
    log, run = [], []
    ok = ('3D', 'slate') if slates else ('3D',)
    for r in R:
        if r['kind'] not in ok or not r['clip']:
            continue
        ly = bed(r['clip'])
        if run and run[-1][2] == ly and abs(run[-1][1] - r['o0']) < 0.05:
            run[-1][1] = r['o1']
        else:
            run.append([r['o0'], r['o1'], ly, r['clip']])
    # the opening black: the boots come closer, the debate behind the door
    b0 = R[0]
    if b0['kind'] == 'black':
        run.insert(0, [0.0, b0['o1'] + 0.1, bed('s11_01'), 'black'])
        x = pcm(wav('boots_corridor_spot')) * np.float32(10 ** ((-26 - lufs(wav('boots_corridor_spot'))) / 20))
        add(H, ramp(x[:int((b0['o1'] + 5.6) * SR)], 0.8, 0.8), 0.15)
        log.append('boots 0:00.15')
    # room tone (never digital silence) where the music is out under 2D: the Wilson, Dottin and Peralte cards, the circle, ch 11
    quiet = []
    for r in R:
        # master v2: Peralte out of the room tone (it is the legislature's hall: birds, shutters); the black after his comic stays clean
        prev = next((p for p in R if abs(p['o1'] - r['o0']) < 0.02 and p is not r), None)
        q = any(k in r['src'] for k in ('q_wilson_democracy', 'q_dottin', 'ex_deaths_5600', 'decl_mark3')) or (
            r['kind'] == 'black' and r['i'] > 0 and not (prev and 'comic_peralte' in prev['src']))
        if q and quiet and abs(quiet[-1][1] - r['o0']) < 0.05:
            quiet[-1][1] = r['o1']
        elif q:
            quiet.append([r['o0'], r['o1']])
    run += [[a, b, [('chamber_empty_loop', -10)], 'room tone'] for a, b in quiet]
    # master v2: under the Peralte desk and quote only a neutral air floor, 20 dB under the room tone (never digital zero)
    pr = [r for r in R if 'desk_peralte' in r['src'] or 'q_peralte' in r['src']]
    if pr:
        run.append([pr[0]['o0'], pr[-1]['o1'], [(air_floor(), -30)], 'air floor'])
    blk = [r['o1'] for r in R if r['kind'] == 'black' and r['i'] > 0]
    for t0, t1, ly, c in run:
        a, b = max(0, t0 - FADE / 2), t1 + FADE / 2
        if c != 'room tone' and any(abs(t0 - e) < 0.02 for e in blk):
            a = t0                                                    # master v2: a bed after a black starts on its cut (s06_05)
        if c == 'air floor':
            a, b = t0, t1                                             # inside the Peralte rows only
        n, i0 = int((b - a) * SR), int(a * SR)
        for name, rel in ly:
            if not os.path.exists(wav(name)):
                log.append('MISSING ' + name)
                continue
            x = pcm(lev(name))
            y = x[(np.arange(n) + i0) % len(x)] * np.float32(10 ** ((amb + rel - lufs(lev(name))) / 20))
            add(A, ramp(y, 1.0 if t0 == 0 else FADE, FADE), a)   # a ramp from a, so a bed starting on its cut fades in over FADE
        log.append(f'{fmt(t0)}-{fmt(t1)} {c}: ' + ', '.join(f'{n_} {r_:+d}' for n_, r_ in ly))
    done = []
    for r in R:
        for name, e, lv in SPOTS.get(r['clip'], []) if r['kind'] in ok else []:
            t = r['o0'] + e - r['si']
            if not (r['o0'] - 0.05 <= t < r['o1'] - 0.1):
                continue
            if any(nm == name and t - tt < 5 for nm, tt in done):      # one clip cut into rows: the event once
                if 'cannon' not in name:
                    continue
            done.append((name, t))
            f = wav(name)
            x = pcm(f) * np.float32(10 ** ((lv - lufs(f)) / 20))
            end = r['o1']
            k = next((j for j, q in enumerate(R) if q is r))
            while k + 1 < len(R) and R[k + 1]['kind'] in ok:      # rings on over following 3D rows, not into 2D
                k += 1
                end = R[k]['o1']
            x = x[:int((end + 0.25 - t) * SR)]
            add(H, ramp(x, 0.004, 0.5), t)
            log.append(f'  spot {name} {fmt(t)} ({r["clip"]}) {lv} LUFS')
    # master v2: the mosquito card's whine, while the mosquito is on screen (row start to 6.97 s in, read off the frames)
    mr = next((r for r in R if 'desk_mosquito' in r['src']), None)
    if mr:
        f = wav('mosquito_pass_spot')
        x = pcm(f)[int(0.5 * SR):int((0.5 + min(6.97, mr['o1'] - mr['o0'])) * SR)]
        x = ramp(x * np.float32(10 ** ((-34 - lufs_x(x)) / 20)), 0.3, 0.3)
        add(H, x, mr['o0'])
        log.append(f'  spot mosquito_pass_spot {fmt(mr["o0"])}-{fmt(mr["o0"] + len(x) / SR)} (desk_mosquito) -34 LUFS')
    # the comic's own bed, laid on the piece's clock per row
    f = RENDERS + 'renders/2d/comic/comic_peralte_amb.wav'
    cr = [r for r in R if 'comic_peralte' in r['src']]
    if cr and os.path.exists(f):
        t0 = cr[0]['o0'] - cr[0]['si']
        x = pcm(f)[int(cr[0]['si'] * SR):int((cr[-1]['o1'] - t0) * SR)]
        add(A, ramp(x, 0.1, 0.5), cr[0]['o0'])
        log.append(f'{fmt(cr[0]["o0"])} comic bed {lufs(f):.1f} LUFS as built')
    if verbose:
        print('\n'.join(log))
    return A, H


def stem(v='v1', slates=False):
    a, h = build(v, -18.0 + AMB_REL_VOICE, slates)
    raw, out = CUT + f'ep4_amb_stem_{v}_raw.wav', CUT + f'ep4_amb_stem_{v}.wav'
    write(raw, a)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', B.COMP, '-c:a', 'pcm_s16le', out], check=True)
    os.remove(raw)
    write(CUT + f'ep4_hits_stem_{v}.wav', h)
    print('stems written', f'{lufs(out):.1f} LUFS')


if __name__ == '__main__':
    v = next((x for x in sys.argv[1:] if re.fullmatch(r'v\d+', x)), 'v1')
    stem(v, '--slates' in sys.argv) if 'stem' in sys.argv else build(v, -31.0)
