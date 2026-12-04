"""Ep 3 ambience beds, spots and synced hits, laid on the rough cut's timeline (adapted from ep2/tools/sfx_bed.py and
draft_cut.py's numpy bed loop / envelope duck / phone check).

It reads the cut agent's shot list (`<cut>_shots.csv` beside the rough cut: out_in, out_out, kind, source, src_in per
row) and never imports or edits draft_cut3.py. Only rows of kind 3D get ambience; 2D, desk, quote, map, brand, slate
and black rows get none (each bed run is cut at the 3D span with 0.4 s fades, and a 3D mask is multiplied over the
whole bed + spot track so nothing leaks). Synced HITS (the bell, the one rifle shot, the coal throw) are their own track.

  python -X utf8 tools/sfx_bed3.py plan  [v1]     # print the per-row plan (beds, spots, hits with output times)
  python -X utf8 tools/sfx_bed3.py stem  [v1]     # -> <cut dir>/ep3_amb_stem_v1.wav (beds+spots, pre-duck) + ep3_hits_stem_v1.wav
  python -X utf8 tools/sfx_bed3.py mix   [v1]     # stem + duck under the cut's narration -> ep3_roughcut_v1_amb.mp4 (video copied)
  python -X utf8 tools/sfx_bed3.py phone [v1]     # the phone-speaker check on the last mix

Clip time <-> cut time: a row shows its source from src_in (negative = a held first frame) at speed `rate` (1, or
"slowed to fill": the rest of the clip stretched over the row). An event at clip time e lands at o0 + (e - src_in)/rate.

Levels (playbook section 6 + Ellis's notes): voice as in the cut (-18 LUFS narration); each shot's main bed layer at
VOICE - 13 LU (about -31 LUFS), extra layers below it, gain-matched from each (spike-levelled) loop's loudness; beds ducked
AMB_DUCK_DB while the voice talks (envelope, word gaps < 0.45 s bridged, 120 ms look-ahead, 150 ms down / 700 ms up);
bell and other hits on their own track (HIT_LUFS below, ducked 3 dB). Highpass 90 Hz + light compression on the
beds (phones can't play the low end and it muddies the voice).
"""
import csv, functools, json, os, re, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
SFX = os.path.join(EP3, 'sfx')
RENDERS = 'C:/15minhistory_renders/ep3/'
CUT = RENDERS + 'previews/cut/'
FINALS = RENDERS + 'finals/'      # v 'final' (Dec 3): the v7 cut at 1080 (draft_cut3.py VER final): its files live here


def cutname(v, suffix):
    """<cut>_shots.csv / _vo.mp4 / ... of a cut version ('final' = finals/ep3_final*)"""
    return FINALS + f'ep3_final{suffix}' if v == 'final' else CUT + f'ep3_roughcut_{v}{suffix}'
SR, FPS = 48000, 24
FADE = 0.4
AMB_REL_VOICE = -13.0          # main bed layer, LU relative to the narration's integrated loudness (v1 phone check:
                               # at -15 the beds sat 24 dB under the voice in the phone band, too faint)
AMB_DUCK_DB, HIT_DUCK_DB = 4.0, 3.0
LEV_CAP = 6.0                  # loops: 100 ms level squeezed above median + LEV_CAP dB (gusts, a cheer inside a bed)
COMP = 'highpass=f=90,acompressor=threshold=0.05:ratio=4:attack=5:release=200:knee=4'

# ------------------------------------------------------------------------------------------------ BEDS
# regex on the source file name -> [(sound, dB rel. to the main layer[, ramp])]; first match wins.
# ramp = ('in'|'out', seconds): that layer fades in/out across the row (the cold-open wipe).
_DAWN = [('bal_dawn_village_loop', 0), ('beach_wash_loop', -9)]
BEDS = [
    # cold open (Balangiga 2018 / 1901)
    (r'bell2018', [('crowd2018_roof_loop', -2), ('tropic_breeze_loop', -10)]),
    (r'crowd2018', [('crowd2018_roof_loop', -2), ('tropic_breeze_loop', -10)]),
    (r'slip_2018', [('crowd2018_roof_loop', -2, ('out', 3.0)), ('bal_dawn_village_loop', -2, ('in', 3.0))]),
    (r'slip_1901', _DAWN),
    (r'coldopen/breakfast', _DAWN + [('breakfast_camp_loop', -5)]),
    (r'belfry_empty', [('belfry_wind_loop', 0)]),
    # ch 3 Kawit + Hong Kong + Manila
    (r'kawit_k0', [('village_morning_loop', 0), ('bay_open_swell_loop', -6)]),
    (r'kawit_k1', [('kawit_yard_crowd_loop', -2), ('tropic_breeze_loop', -10)]),
    (r'kawit_k2|kawit_k6', [('kawit_yard_crowd_loop', -2), ('rally_crowd_loop', -12), ('flag_rope_loop', -12)]),
    (r'kawit_k4', [('kawit_yard_crowd_loop', -3), ('bay_open_swell_loop', -6)]),
    (r'ch3_hk1', [('harbor_hull_loop', 0), ('bay_open_swell_loop', -6)]),
    (r'ch3_m1', [('paddy_cicadas_loop', 0)]),
    (r'ch3_m2', [('tropic_breeze_loop', 0), ('flag_rope_loop', -4)]),
    (r'ch3_m3', [('tropic_breeze_loop', 0), ('paddy_cicadas_loop', -8)]),
    (r'ch3_m4', [('tropic_breeze_loop', -2), ('paddy_cicadas_loop', -10)]),
    (r'ch3_m5', [('march_boots_loop', 0), ('paddy_cicadas_loop', -4)]),
    # ch 4-5 coaling, stokehold, Manila Bay
    (r'ch45_cs', [('coaling_pier_loop', 0), ('harbor_hull_loop', -4)]),
    (r'ch45_sh1', [('stokehold_furnace_loop', 0)]),
    (r'ch45_mb', [('bay_open_swell_loop', 0), ('halyards_slap_loop', -6)]),
    # ch 6-7 Faneuil, Senate, Santa Mesa
    (r'ch67_b[12]', [('hall_meeting_loop', -2)]),
    (r'ch67_s[13]', [('senate_chamber_loop', 0)]),
    (r'ch67_n5', [('night_tent_crickets_loop', 0), ('paddy_frogs_evening_loop', -6), ('battle_far_loop', 2)]),
    (r'ch67_n', [('night_tent_crickets_loop', 0), ('paddy_frogs_evening_loop', -6)]),
    # ch 8
    (r'ch8_a[12]', [('bamboo_wind_loop', 0)]),
    (r'ch8_b3', [('embers_smoulder_loop', 0), ('open_wind_loop', -6)]),
    (r'ch8_c3', [('dawn_birds_loop', 0), ('village_morning_loop', -6)]),
    (r'ch8_c', [('night_tent_crickets_loop', 0)]),
    # ch 9 Peking: wind on the wall; the moat is "almost no water", one faint ripple layer far under the wind
    (r'ch9_w3', [('wall_wind_dusk_loop', 0), ('relief_column_loop', -1), ('bay_open_swell_loop', -16)]),
    (r'ch9_w4', [('wall_wind_dusk_loop', 0), ('relief_column_loop', -8), ('bay_open_swell_loop', -16)]),
    (r'ch9_w', [('wall_wind_dusk_loop', 0), ('bay_open_swell_loop', -16)]),
    # ch 10 Balangiga 1901
    (r'arrive10|beach10', [('beach_wash_loop', 0), ('tropic_breeze_loop', -8)]),
    (r'tents10', [('tropic_breeze_loop', 0), ('flag_rope_loop', -6), ('beach_wash_loop', -10)]),
    (r'sweep10', [('broom_sweep_loop', 0), ('tropic_breeze_loop', -6)]),
    (r'breakfast10', _DAWN + [('breakfast_camp_loop', -5)]),
    (r'forest10', _DAWN),
    (r'after10', [('embers_smoulder_loop', 0), ('open_wind_loop', -6)]),
    (r'lower10', [('belfry_wind_loop', 0), ('rope_block_creak_loop', -2)]),
    # ch 11 Batangas
    (r'ch1011_line|ch1011_pass', [('cart_road_loop', 0), ('paddy_cicadas_loop', -5)]),
    (r'ch1011_dusk', [('zone_dusk_loop', 0), ('crowd_guarded_town_loop', -8), ('night_tent_crickets_loop', -10)]),
    # ch 12 Allentown 1777, Samar
    (r'ch12_door', [('horses_harness_loop', 0), ('night_tent_crickets_loop', -8)]),
    (r'ch12_lower', [('straw_lantern_room_loop', 0), ('rope_block_creak_loop', -1)]),
    # ch 15 opener (v6): Balangiga 2018 evening (not yet heard by Ellis; fallback: paddy_frogs_evening low under tropic_breeze)
    (r'ch15_open', [('bal2018_evening_loop', 0)]),
    (r'ch12_samar', [('embers_smoulder_loop', 0), ('open_wind_loop', -4), ('beach_wash_loop', -12)]),
]

# a clip whose bed changes part-way: source-second ranges -> a BEDS key to match instead of the file name
SPLIT = {
    'ch8_bv_r2.mp4': [(0.0, 8.0, 'ch8_village_before'), (8.0, 99.0, 'ch8_village_burned')],   # the flash at BV 192
    'ch8_bv_r3.mp4': [(0.0, 8.0, 'ch8_village_before'), (8.0, 99.0, 'ch8_village_burned')],   # v3: same timing as r2
    'kawit_k4.mp4': [(0.0, 4.33, 'kawit_k4'), (4.33, 99.0, 'kawit_k4_bay')],                   # the drift finds the bay
}
BEDS = [(r'ch8_village_before', [('village_morning_loop', 0), ('open_wind_loop', -12)]),
        (r'ch8_village_burned', [('open_wind_loop', 0), ('embers_smoulder_loop', -3)]),
        (r'kawit_k4_bay', [('bay_open_swell_loop', 0), ('kawit_yard_crowd_loop', -9)])] + BEDS

# ------------------------------------------------------------------------------------------------ SPOTS
# regex on the source -> [(sound, clip time (s, frame 0 of the mp4), dB rel. to the main layer)]; placed only if the
# clip time is on screen in that row (a 0.3 s lead is allowed). They ride with the beds (masked to 3D, ducked).
SPOTS = {
    r'bell2018': [('pigeons_takeoff_spot', 49 / FPS - 0.05, -1)],          # the truss burst on the first strike
    r'kawit_k1': [('church_bell_far_spot', 1.6, -4)],
    r'kawit_k2': [('kawit_cheer_spot', 2.0, -5)],                           # raise_ 1.92-2.42, hats 2.37
    r'kawit_k6': [('kawit_cheer_spot', 0.6, -4)],
    r'ch3_m1': [('bugle_far_spot', 3.0, -8)],
    r'ch3_m2': [('sentry_boots_spot', 2.0, -4)],
    # ch3_m3's cannons moved to HITS in v2 (FIXES_V2 A3: closer, heavier, +6 dB, ducked less, an echo across the bay)
    r'ch45_cs1': [('ships_bell_far_spot', 2.4, -8)],
    r'ch45_mb1': [('ships_bell_far_spot', 3.0, -6)],
    r'ch45_mb2': [('bugle_far_spot', 3.6, -8)],
    r'ch67_b2': [('paper_rustle_spot', 3.0, -2)],
    # v5: no gavel tap under S1 (the r4 render shows none; the gavel now strikes once, on S3 r5's frame 270: HITS)
    r'ch67_n1': [('sentry_boots_spot', 5.2, -6)],                          # 'shift' 5.28
    r'ch67_n2': [('night_footsteps_far_spot', 1.0, -3)],
    r'ch8_a1': [('church_bell_far_spot', 120 / FPS, -6)],                  # BEATS a1 bell = frame 120
    r'ch8_bv': [('carabao_spot', 4.6, -8)],
    r'ch8_c1': [('horse_shift_spot', 3.5, -6)],
    r'ch8_c2': [('faucet_drip_spot', (30 + 48 * i) / FPS, -10) for i in range(6)],   # drip0 30, every 48 frames
    r'ch9_w1': [('bugle_far_spot', 2.4, -10)],
    r'ch9_w4': [('paper_rustle_spot', 0.9, -2)],
    r'forest10': [('conch_far_spot', 1.1, -7)],
    r'after10': [('bugle_far_spot', 2.2, -10)],
    r'lower10': [('bell_knock_stone_spot', 4.2, 0)],
    r'ch1011_line': [('carabao_spot', 3.0, -6)],
    r'ch1011_pass': [('paper_rustle_spot', 4.0, -3)],
    r'ch1011_dusk': [('cough_spot', 2.4, -6)],
    r'ch12_door': [('horse_shift_spot', 2.0, -2)],
    r'ch12_lower': [('bell_knock_stone_spot', 5.8, -3)],
}
# a bed dip (the crickets stop for a beat when Grayson calls): regex -> [(clip time, seconds, dB)]
DIPS = {r'ch67_n3': [(2.04, 0.9, -12)]}

# ------------------------------------------------------------------------------------------------ HITS
# The bell's master clock (render repo ep3/blender/coldopen_edit.py + tests/ep3_preview/balangiga/r5/frames/*/
# strikes.txt 'global' lines): G = global frame, G 0 = bell2018's first frame. Each clip's frame 0 = its edit 'in' G.
CO_CLIPS = {'bell2018': 0, 'crowd2018': 138, 'slip_2018': 263, 'slip_1901': 335, 'breakfast': 513}
CO_STRIKES = [(49, 1, 2.66), (58, -1, 3.52), (68, 1, 2.35), (85, -1, 1.57), (100, 1, 1.89), (116, -1, 1.77), (132, 1, 1.81)] + \
             [(g, s, 1.8) for g, s in zip([147, 163, 178, 194, 210, 225, 241, 256, 272, 288, 303, 319, 334, 350, 366, 381, 397,
                                           412, 428, 444, 459, 475, 490, 506, 522, 537, 553, 568, 584, 600, 615, 631, 646],
                                          [-1, 1] * 17)]
CO_CUT_BLACK_G = 662            # the strike on the hard cut to black (ring-out 1.5 s)
CO_CLOSE = ('bell2018', 'slip_2018', 'slip_1901')
# ch 10 B4 (breakfast10): the same swing solved so the first strike is render frame 232 + 24 (handle) = mp4 frame 256;
# the swing then follows the master clock's spacing from its first strike (G 49).
B4_FIRST = 256
# hit levels, LUFS of the strike file as placed (each strike, before tail trimming)
# (v1 phone check: at close -21 / far -25 the bell sat 3 dB OVER the voice in the 300 Hz-5 kHz band; now ~8 dB under)
HIT_LUFS = {'gavel': -25.0, 'sting': -19.0, 'cannon': -23.0, 'cannon2': -25.0, 'close': -30.0, 'far': -33.0, 'far10': -34.5, 'black': -24.0, 'map': -27.0, 'rifle': -26.0,
            'coal': -27.0}


# ================================================================================================ helpers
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


def lev(name):
    """a loop with its spikes levelled (sfx/lev/, cached): 100 ms RMS above median + LEV_CAP dB is pulled down 85 %,
    gain smoothed over 0.3 s, so a gust or a shout inside a bed can't jump out once the bed is gain-matched."""
    src = wav(name)
    if not name.endswith('_loop'):
        return src
    out = os.path.join(SFX, 'lev', name + '.wav')
    if os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(src):
        return out
    x = np.array(pcm(src))
    hop = SR // 10
    k = len(x) // hop + 1
    xx = np.pad(x.mean(1), (0, k * hop - len(x)))
    e = 20 * np.log10(np.sqrt((xx.reshape(k, hop) ** 2).mean(1)) + 1e-9)
    cap = np.median(e) + LEV_CAP
    g = np.minimum(0, cap - e) * 0.85
    g = np.convolve(np.pad(g, 2, mode='wrap'), np.ones(3) / 3, 'same')[2:-2]       # 0.3 s, wraps (it's a loop)
    gs = np.interp(np.arange(len(x)) / hop - 0.5, np.arange(k), g).astype(np.float32)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    write(out, x * (10 ** (gs / 20))[:, None])
    return out


@functools.lru_cache(None)
def pcm(path, af=''):
    r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-af', (af + ',' if af else '') + f'aresample={SR}',
                        '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True, check=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2)


def write(path, x, bits=16):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype('<i2').tobytes())


def add(buf, x, t):
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    x = x[:max(0, len(buf) - i)]
    buf[i:i + len(x)] += x


def ramp(x, a, b):
    x = x.copy()
    na, nb = min(len(x), int(a * SR)), min(len(x), int(b * SR))
    if na:
        x[:na] *= np.linspace(0, 1, na, dtype=np.float32)[:, None]
    if nb:
        x[-nb:] *= np.linspace(1, 0, nb, dtype=np.float32)[:, None]
    return x


def tc(s):
    s = s.strip()
    m, sec = s.split(':')
    return int(m) * 60 + float(sec)


def fmt(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


# ================================================================================================ the cut
def rows(v='v1'):
    out = []
    with open(cutname(v, '_shots.csv'), encoding='utf-8') as fh:
        for r in csv.DictReader(fh):
            o0, o1 = tc(r['out_in']), tc(r['out_out'])
            src = r['source'].replace('_1080.mp4', '.mp4')     # final: the 1080 re-render of a 3D clip keys as its preview
            path = RENDERS + src if src.startswith('previews/') else None
            si = float(r['src_in_s'] or 0)
            rate = 1.0
            if r['kind'] == '3D' and 'slowed' in (r['note'] or ''):
                rate = max(0.05, (dur(path) - max(si, 0)) / (o1 - o0))
            out.append(dict(i=int(r['#']), o0=o0, o1=o1, kind=r['kind'], src=src, path=path, si=si, rate=rate,
                            base=os.path.basename(src), note=r['note'], covers=r['covers']))
    return out


def at(r, e):
    """cut time of clip time e in row r (None if it isn't on screen)"""
    t = r['o0'] + (e - r['si']) / r['rate']
    return t if r['o0'] - 1e-6 <= t < r['o1'] else None


def bed(key):
    for pat, ly in BEDS:
        if re.search(pat, key):
            return [tuple(l) + ((None,) if len(l) == 2 else ()) for l in ly]
    return []


def pieces(R):
    """[(o0, o1, layers)] for every 3D row (split rows -> several pieces)"""
    P = []
    for r in R:
        if r['kind'] != '3D':
            continue
        sp = SPLIT.get(r['base'])
        if sp:
            for a, b, key in sp:
                t0 = max(r['o0'], r['o0'] + (a - r['si']) / r['rate'])
                t1 = min(r['o1'], r['o0'] + (b - r['si']) / r['rate'])
                if t1 > t0 + 0.05:
                    P.append([t0, t1, bed(key), r])
        else:
            P.append([r['o0'], r['o1'], bed(r['src']), r])
    return P


def runs(P):
    """merge neighbouring pieces with the same layers (no ramps) into one run"""
    out = []
    for t0, t1, ly, r in sorted(P, key=lambda p: p[0]):
        same = out and out[-1][2] == ly and abs(out[-1][1] - t0) < 0.05 and not any(l[2] for l in ly)
        if same:
            out[-1][1] = t1
            out[-1][3].append(r['i'])
        else:
            out.append([t0, t1, ly, [r['i']]])
    return out


# ================================================================================================ hits
def hit_list(R):
    """[(sound, cut time, LUFS, tail_s or None, pitch, label)]: the bell on its frames, the rifle, the coal throw"""
    H = []
    byclip = {}
    for r in R:
        if r['kind'] == '3D':
            byclip.setdefault(r['base'], []).append(r)

    def place(base, e):
        for r in byclip.get(base, []):
            t = at(r, e)
            if t is not None:
                return t
        return None
    # the opening: a real bell strike in the black (v2, FIXES_V2 A1: the deep sting read as a bassy thud). The close
    # strike (shot 1's bell, bright attack, long ring; its transient is 0.30 s in) on 0:00.05, with only a little low end:
    # the deep sting low-passed, 14 dB under it
    first = R[0]
    if first['kind'] == 'black':
        H.append(('bell_strike_close_spot', first['o0'] + 0.05 - 0.30, HIT_LUFS['sting'], None, 'highpass=f=110',
                  'cold open: the bell strike in black'))
        H.append(('bell_deep_sting_spot', first['o0'] + 0.05, HIT_LUFS['sting'] - 14, None, 'lowpass=f=260',
                  'cold open: a little low end under the strike'))
    # the cold open's swinging bell on the master clock
    co = []
    for g, side, v in CO_STRIKES:
        clip = max((c for c, st in CO_CLIPS.items() if st <= g), key=lambda c: CO_CLIPS[c])
        t = place(f'{clip}_r5.mp4', (g - CO_CLIPS[clip]) / FPS)
        if t is not None:
            co.append((t, clip, side, v, g))
    black = [r for r in R if r['kind'] == 'black' and r['i'] > 0 and r['o0'] < 60]
    if black:
        co.append((black[0]['o0'], 'black', 1, 1.8, CO_CUT_BLACK_G))
    for t, clip, side, v, g in co:
        kind = 'close' if clip in CO_CLOSE else 'far'
        lvk = 'black' if clip == 'black' else kind
        gain = float(np.clip(10 * np.log10(v / 1.8), -3, 2.5))
        H.append((f'bell_strike_{kind}_spot', t, HIT_LUFS[lvk] + gain, None, 1.0 if side > 0 else 0.985,
                  f'cold open G {g} ({clip})'))
    # ch 10 B4 + B5: the same swing spacing from mp4 frame 256 of breakfast10, carried on through forest10 (the bell
    # keeps ringing) and stopping at the black.
    b4 = byclip.get('ch1011_breakfast10_r2.mp4', [])
    if b4:
        r = b4[0]
        steps = [g - CO_STRIKES[0][0] for g, _, _ in CO_STRIKES]
        steps += [steps[-1] + 15.6 * k for k in range(1, 40)]
        b5 = byclip.get('ch1011_forest10_r2.mp4', [])
        end = (b5[0]['o1'] if b5 else r['o1']) - 0.2
        for k, d in enumerate(steps):
            t = r['o0'] + ((B4_FIRST + d) / FPS - r['si']) / r['rate']
            if t < r['o0'] or t >= end:
                continue
            v = CO_STRIKES[k][2] if k < len(CO_STRIKES) else 1.8
            gain = float(np.clip(10 * np.log10(v / 1.8), -3, 2.5))
            H.append(('bell_strike_far_spot', t, HIT_LUFS['far10'] + gain, None, 1.0 if k % 2 == 0 else 0.985,
                      f'ch 10 B4/B5 strike {k + 1}'))
    # ch 10: the single bell strike over the map dive to Samar (script ch 10 transition)
    for r in R:
        if 'ex_samar_dive' in r['src']:
            H.append(('bell_deep_sting_spot', r['o0'], HIT_LUFS['map'], None, 1.0, 'ch 10 map: the single strike'))
            break
    # N4: the one rifle shot on its flash (ch67_edit n4 flash 1.80 s); N5 stays far pops in its bed only
    t = place('ch67_n4_r3.mp4', 1.80)
    if t is not None:
        H.append(('rifle_crack_night_spot', t, HIT_LUFS['rifle'], None, 1.0, 'N4 flash'))
    # ch3_m3, the mock battle (v2, A3): the shot ('fired' 3.05) closer and heavier: cannon_far with cannon_answer's low
    # boom under it, +6 dB on v1, then its echo off the far shore 0.75 s later (darker, -9 dB); the answer ('back' 5.58)
    for e, lv, lab in ((2.2, 'cannon', 'm3 cannon'), (5.9, 'cannon2', 'm3 answering cannon')):
        t = place('ch3_m3_r2.mp4', e)
        if t is not None:
            H.append(('cannon_far_spot', t, HIT_LUFS[lv], None, 1.0, lab))
            H.append(('cannon_answer_spot', t + 0.02, HIT_LUFS[lv] - 3, None, 'lowpass=f=900', lab + ' (low boom)'))
            H.append(('cannon_far_spot', t + 0.75, HIT_LUFS[lv] - 9, None, 'lowpass=f=1400,highpass=f=80', lab + ' (echo)'))
    # v5: the Senate gavel (S3 r5, the 2D gavel's strike on clip frame 270 = 11.25 s, the onset of "needed"): the wooden
    # gavel_spot (its transient 0.031 s in), its hall echo cut to a short room tail
    t = place('ch67_s3_r5.mp4', 270 / FPS)
    if t is not None:
        H.append(('gavel_spot', t - 0.031, HIT_LUFS['gavel'], 0.55, 'highpass=f=120', 'S3 gavel strike (frame 270)'))
    t = place('ch45_sh1.mp4', 2.076)
    if t is not None:
        H.append(('coal_throw_spot', t - 0.12, HIT_LUFS['coal'], None, 1.0, 'SH1 throw'))
    # tails: a strike's ring is cut 1.2 s after the next strike of the same bell (exp fade), the last one rings out
    H.sort(key=lambda h: h[1])
    bells = [k for k, h in enumerate(H) if h[0].startswith('bell_strike')]
    out = list(H)
    for a, b in zip(bells, bells[1:]):
        if H[b][1] - H[a][1] < 3.0:
            h = H[a]
            out[a] = (h[0], h[1], h[2], (H[b][1] - h[1]) + 1.2, h[4], h[5])
    return out


def render_hits(R, total):
    buf = np.zeros((int(total * SR) + SR, 2), np.float32)
    for name, t, lv, tail, pitch, _ in hit_list(R):
        f = wav(name)
        af = pitch if isinstance(pitch, str) else (f'asetrate={int(SR * pitch)},aresample={SR}' if pitch != 1.0 else '')
        x = pcm(f, af) * np.float32(10 ** ((lv - lufs(f)) / 20))
        x = x.copy()
        if tail:
            n = int(tail * SR)
            if n < len(x):
                env = np.ones(len(x), np.float32)
                k = int(0.9 * SR)
                st = max(0, n - k)
                env[st:] = np.exp(-np.arange(len(x) - st) / (0.25 * SR)).astype(np.float32)
                x *= env[:, None]
        add(buf, ramp(x, 0.002, 0.2), t)
    return buf[:int(total * SR) + 1]


# ================================================================================================ the stem
def build(v='v1', amb_lufs=-33.0, verbose=True):
    R = rows(v)
    total = R[-1]['o1']
    N = int(total * SR) + 1
    amb = np.zeros((N, 2), np.float32)
    mask = np.zeros(N, np.float32)
    report = []

    @functools.lru_cache(None)
    def loop(name):
        return np.ascontiguousarray(pcm(lev(name)))

    for t0, t1, layers, ids in runs(pieces(R)):
        a, b = max(0.0, t0 - FADE / 2), min(total, t1 + FADE / 2)
        n = int((b - a) * SR)
        i0 = int(a * SR)
        mask[i0:i0 + n] = np.maximum(mask[i0:i0 + n], ramp(np.ones((n, 1), np.float32), FADE, FADE)[:, 0])
        for name, rel, rp in layers:
            if not os.path.exists(wav(name)):
                report.append(f'  MISSING {name}')
                continue
            x = loop(name)
            y = x[(np.arange(n) + i0) % len(x)] * np.float32(10 ** ((amb_lufs + rel - lufs(lev(name))) / 20))
            if rp:
                u = np.clip(np.arange(n) / max(1, int(rp[1] * SR)), 0, 1).astype(np.float32)   # 0 -> 1 over rp[1] s
                env = (1 - u) ** 1.5 if rp[0] == 'out' else u ** 0.7       # the crowd drains, the dawn comes up
                y = y * env[:, None]
            add(amb, ramp(y, FADE, FADE), a)
        report.append(f'{fmt(t0)}-{fmt(t1)} rows {ids}: ' + ', '.join(f'{nm}{r:+d}' if r else nm for nm, r, _ in layers))
    # spots
    for r in R:
        if r['kind'] != '3D':
            continue
        for pat, sp in SPOTS.items():
            if not re.search(pat, r['src']):
                continue
            for name, e, rel in sp:
                t = r['o0'] + (e - r['si']) / r['rate']
                if not (r['o0'] - 0.3 <= t < r['o1'] - 0.15) or not os.path.exists(wav(name)):
                    continue
                f = wav(name)
                add(amb, ramp(pcm(f) * np.float32(10 ** ((amb_lufs + rel - lufs(f)) / 20)), 0.02, 0.3), t)
                report.append(f'  spot {name} at {fmt(t)} ({r["base"]} {e:.2f} s)')
        for pat, dips in DIPS.items():
            if re.search(pat, r['src']):
                for e, d, db in dips:
                    t = at(r, e)
                    if t is not None:
                        i, n = int(t * SR), int(d * SR)
                        env = 1 - (1 - 10 ** (db / 20)) * np.sin(np.linspace(0, np.pi, n)) ** 0.5
                        amb[i:i + n] *= env[:, None].astype(np.float32)
    amb *= mask[:, None]                 # nothing under 2D / desk / quote / map / brand / black
    # v5: the comics carry their own ambience (renders/2d/v2/comic_*/comic_*_amb.wav, built to the piece's frame 0 at its own
    # level): laid from the piece's frame 0 over the rows it covers, 0.1 s fades at both edges
    comics = {}
    for r in R:
        m = re.search(r'(comic_\w+)\.mp4$', r['src'])
        if m and r['kind'] == '2D':
            comics.setdefault(r['src'], []).append(r)
    for src, rr in comics.items():
        f = RENDERS + 'renders/' + src.replace('.mp4', '_amb.wav')
        if not os.path.exists(f):
            report.append(f'  MISSING {f}')
            continue
        t0 = rr[0]['o0'] - rr[0]['si']                       # output time of the piece's frame 0
        a, b = rr[0]['o0'], max(x['o1'] for x in rr)
        x = pcm(f)
        y = x[int((a - t0) * SR):int((b - t0) * SR)]
        add(amb, ramp(y, 0.1, 0.1), a)
        report.append(f'{fmt(a)}-{fmt(b)} {os.path.basename(f)} (frame 0 at {fmt(t0)}, {lufs(f):.1f} LUFS as built)')
    hits = render_hits(R, total)
    if verbose:
        print('\n'.join(report))
        for h in hit_list(R):
            print(f'  HIT {h[0]} at {fmt(h[1])} {h[2]:.1f} LUFS{" tail %.2f s" % h[3] if h[3] else ""}  ({h[5]})')
    return R, amb, hits, mask, report


def narration(v='v1'):
    vo = cutname(v, '_vo.mp4')                     # v2+: draft_cut3.py writes the narration-only cut here (mix3.py mixes)
    return vo if os.path.exists(vo) else cutname(v, '.mp4')


def stem(v='v1'):
    mp4 = narration(v)
    vl = lufs(mp4) if os.path.exists(mp4) else -18.0
    if os.environ.get('NARR_LUFS'):                 # final: pin the reference to v7's measured -18.2 (same bed levels)
        vl = float(os.environ['NARR_LUFS'])
    amb_l = vl + AMB_REL_VOICE
    print(f'narration {vl:.1f} LUFS -> main bed layer {amb_l:.1f} LUFS', flush=True)
    R, amb, hits, mask, _ = build(v, amb_l)
    raw = CUT + f'ep3_amb_stem_{v}_raw.wav'
    write(raw, amb)
    out = CUT + f'ep3_amb_stem_{v}.wav'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', COMP, '-c:a', 'pcm_s16le', out], check=True)
    os.remove(raw)
    write(CUT + f'ep3_hits_stem_{v}.wav', hits)
    print('wrote', out, f'{lufs(out):.1f} LUFS (integrated over the whole cut, gated)', flush=True)
    print('wrote', CUT + f'ep3_hits_stem_{v}.wav', flush=True)
    return out


def duck_env(vo):
    """draft_cut.py's envelope: 1 while the voice talks, 0 in pauses (bridged, look-ahead, 150 ms / 700 ms)"""
    n = len(vo)
    hop = SR // 100
    k = n // hop
    r = np.sqrt((vo[:k * hop].mean(1).reshape(k, hop) ** 2).mean(1))
    act = (20 * np.log10(r + 1e-9) > -42).astype(np.float32)
    act = (np.convolve(act, np.ones(45), 'same') > 0).astype(np.float32)
    act = np.concatenate([act[12:], np.zeros(12, np.float32)])
    d = np.zeros(k, np.float32)
    up, dn, y = 1 - np.exp(-1 / 15.0), 1 - np.exp(-1 / 70.0), 0.0
    for i in range(k):
        y += (act[i] - y) * (up if act[i] > y else dn)
        d[i] = y
    return np.interp(np.arange(n) / hop, np.arange(k), d).astype(np.float32), act, hop


def mix(v='v1'):
    mp4 = narration(v)
    vo = np.array(pcm(mp4))
    am = np.array(pcm(CUT + f'ep3_amb_stem_{v}.wav'))
    ht = np.array(pcm(CUT + f'ep3_hits_stem_{v}.wav'))
    n = len(vo)
    am = np.pad(am, ((0, max(0, n - len(am))), (0, 0)))[:n]
    ht = np.pad(ht, ((0, max(0, n - len(ht))), (0, 0)))[:n]
    d, act, hop = duck_env(vo)
    am_d = am * (10 ** (-AMB_DUCK_DB * d / 20))[:, None]
    ht_d = ht * (10 ** (-HIT_DUCK_DB * d / 20))[:, None]
    m = vo + am_d + ht_d
    pre = CUT + f'ep3_amb_premix_{v}.wav'
    write(pre, m / max(1.0, float(np.abs(m).max()) / 0.98))
    out = CUT + f'ep3_roughcut_{v}_amb.mp4'
    tmp = out.replace('.mp4', '_building.mp4')
    # no loudness change to the voice: a true-peak limiter only
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', mp4, '-i', pre, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', 'alimiter=limit=0.89:attack=2:release=60:level=false', '-c:a', 'aac',
                    '-b:a', '192k', '-ar', str(SR), '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    os.remove(pre)
    print('wrote', out, f'{lufs(out):.1f} LUFS (voice alone {lufs(mp4):.1f})', flush=True)
    phone(v, vo, am_d, ht_d, act, hop)


def phone(v='v1', vo=None, am=None, ht=None, act=None, hop=None):
    """voice vs ambience inside 300 Hz - 5 kHz (what a phone speaker plays), as draft_cut.py does for music"""
    if vo is None:
        vo = np.array(pcm(narration(v)))
        am = np.array(pcm(CUT + f'ep3_amb_stem_{v}.wav'))[:len(vo)]
        ht = np.array(pcm(CUT + f'ep3_hits_stem_{v}.wav'))[:len(vo)]
        d, act, hop = duck_env(vo)
        am = am * (10 ** (-AMB_DUCK_DB * d / 20))[:, None]

    def band(x):
        x = x[::4].mean(1)
        X = np.fft.rfft(x)
        f = np.fft.rfftfreq(len(x), 4 / SR)
        X[(f < 300) | (f > 5000)] = 0
        return np.fft.irfft(X, len(x))
    bv, ba, bh = band(vo), band(am), band(ht)
    on = np.repeat(act, hop)[::4][:len(bv)] > 0.5
    L = min(len(on), len(bv), len(ba), len(bh))
    bv, ba, bh, on = bv[:L], ba[:L], bh[:L], on[:L]
    lv = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
    has = np.abs(ba) > 1e-5
    # per-second short-term ratio for the worst second (ambience nearest the voice)
    sps = SR // 4
    k = L // sps
    rv = np.sqrt((bv[:k * sps].reshape(k, sps) ** 2).mean(1)) + 1e-12
    ra = np.sqrt((ba[:k * sps].reshape(k, sps) ** 2).mean(1)) + 1e-12
    onk = on[:k * sps].reshape(k, sps).mean(1) > 0.8
    gap = 20 * np.log10(rv / ra)
    worst = np.argsort(np.where(onk, gap, 99))[:5]
    hpk = 20 * np.log10(np.abs(bh).max() + 1e-12)
    vpk = 20 * np.log10(np.abs(bv).max() + 1e-12)
    lines = [f'phone check (300 Hz-5 kHz), {v}:',
             f'  voice while talking {lv(bv[on]):.1f} dB; ambience under voice {lv(ba[on & has]):.1f} dB '
             f'(gap {lv(bv[on]) - lv(ba[on & has]):.1f} dB); ambience in pauses {lv(ba[~on & has]):.1f} dB '
             f'(vs voice {lv(bv[on]) - lv(ba[~on & has]):.1f} dB down)',
             f'  closest seconds (gap dB @ time): ' + ', '.join(f'{gap[i]:.1f} @ {fmt(i * sps * 4 / SR)}' for i in sorted(worst)),
             f'  hits peak {hpk:.1f} dBFS vs voice peak {vpk:.1f} dBFS (in band)']
    print('\n'.join(lines), flush=True)
    open(CUT + f'ep3_amb_phonecheck_{v}.txt', 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    return lines


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'plan'
    v = sys.argv[2] if len(sys.argv) > 2 else 'v1'
    if v == 'final':
        CUT = FINALS                   # stems (ep3_amb_stem_final.wav, ep3_hits_stem_final.wav) beside the final
    if cmd == 'plan':
        build(v)
    elif cmd == 'stem':
        stem(v)
    elif cmd == 'mix':
        mix(v)
    elif cmd == 'phone':
        phone(v)
    elif cmd == 'all':
        stem(v)
        mix(v)
