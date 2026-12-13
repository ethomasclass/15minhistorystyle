"""Ep 4 ROUGH CUT ("America's Backyard"). Copied from ep3/tools/draft_cut3_v7.py (Dec 12, 2026; Ep 3's file untouched) with a
new table, 3D clips picked up BY NAME (the newest preview of each clip, else a labelled slate), quote cards placed on their
own clock (qcard4.timeline: lead narration, the take, the narration back on the card's post line) and overlays per shot.

  python -X utf8 tools/draft_cut4.py [v1] [plan]     build (segments cached) / plan only
  python -X utf8 tools/draft_cut4.py clean           delete the work folder
3D drop-in: put <clip>_rN.mp4 (or setNN_<clip>.mp4) anywhere under previews/ (or renders/3d/): next build uses it. All 3D
clips carry 1 s handles: inp 1.0 = the first body frame; vo = clip time of the line's first word.
Out: C:/15minhistory_renders/ep4/previews/cut/ep4_roughcut_<ver>_vo.mp4 (voice only; mix4.py lays music, sound, logo clicks)
"""
import csv, functools, glob, hashlib, json, os, re, shutil, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
AUD = os.path.join(EP3, 'public', 'audio')
R = 'C:/15minhistory_renders/ep4/'
PV = R + 'previews/'
D2 = R + 'renders/2d/'
VER = next((a for a in sys.argv[1:] if re.fullmatch(r'v\d+', a)), 'v1')                         # frozen: v1 _v1, v2 _v2, v3/v4 _v4, v6 _v6 (draft_cut3_vN.py); v5 = v6 minus its 'v6' changes
MASTER = 'master' in sys.argv                      # Dec 13: the 1080p master: 3D only from finals/, written to master/
CUTDIR = (R + 'master/') if MASTER else (PV + 'cut/')
OUT = CUTDIR + f'work_{VER}/'
# v2: this script writes the NARRATION-ONLY cut (_vo.mp4) + the timeline (brand beats, chunk spans) for mix3.py, which lays
# the music, ambience/hits (sfx_bed3.py stems) and the logo clicks and writes ep4_roughcut_v2.mp4
FINAL = CUTDIR + f'ep4_roughcut_{VER}_vo.mp4'
TIMELINE = CUTDIR + f'ep4_roughcut_{VER}_timeline.json'
# v2 dead-air rule (FIXES_V2 A7): a 2D piece's play-out after its line is at most HOLD_CAP s; past that the piece is cut
# where its last real event has settled (+SETTLE s: the slow desk push after it is not missed) and/or sped up (<= MAX_SPEED)
# over the end of its line. Deliberate breaths are set per shot (breath=, tail=) and listed in NOTES_cut.md.
HOLD_CAP, MAX_SPEED, SETTLE = 0.4, 1.3, 0.5
JCUT = 0.6
nx_src = lambda shots, k: str(shots[k + 1]['src']) if k + 1 < len(shots) else ''     # a definition starts being read at once: never late
TV_IN, TV_GAP, TV_OUT = 0.35, 0.35, 0.4   # testimony voices: after the narration stops / between lines / before it resumes
CSV = CUTDIR + f'ep4_roughcut_{VER}_shots.csv'
EDL = CUTDIR + f'ep4_roughcut_{VER}_EDL.md'
SHEET = CUTDIR + f'ep4_roughcut_{VER}_contact.jpg'
W, H, FPS, SR = (1920, 1080, 24, 48000) if MASTER else (1280, 720, 24, 48000)
for p in (R, OUT, FINAL):
    assert not p.upper().startswith('D:'), 'never D:'

# ---- sources
sys.path.insert(0, HERE)
BLACK = 'BLACK'
SUB_MID = os.path.join(AUD, 'sub_mid.wav')
CLOCKS = {}
BODY = dict(s01_01=6, s01_02=5, s01_03=4.5, s01_04=4.5, s02_01=5.5, s02_02=6.5, s02_03=8, s03_01=7.5, s03_02=5.5, s03_03=6, s6b_01=6.5,
            s6b_02=5.5, s6b_03=9, s6b_04=8, s07_01=7, s07_02=4.5, s07_03=6.5, s08_01=5, s08_02=6, s08_03=8, s09_01=8, s09_02=6, s09_03=6.5,
            s09_04=7.5, s10_01=9, s10_02=8, s11_15=2.8)
WHAT = dict(s02_01='Havana 1902: the American flag comes down', s02_02='Havana 1902: the Cuban flag goes up, hats', s02_03='Havana 1902: crane up to the harbour',
            s03_01='Colon 1903: the wharf, the searchlight sweep', s03_02='Colon 1903: the cold engine', s03_03='Colon 1903: the beam into the lens',
            s6b_01='The Great White Fleet: the bow, the salute', s6b_02='The Fleet: TR from behind on the Mayflower', s6b_03='The Fleet: the rise over sixteen ships',
            s6b_04='The Fleet in the Strait of Magellan, 1908', s07_01='Corinto 1912: stepping ashore', s07_02='Corinto 1912: the pier, down the lens',
            s07_03='Corinto 1912: boarding the train', s08_01='Veracruz 1914: boats under the guns', s08_02='Veracruz 1914: in the tow', s08_03='Veracruz 1914: the waterfront, after',
            s09_01='Chihuahua 1916: the column, long lens', s09_02='Chihuahua 1916: wheels and hooves', s09_03='Chihuahua 1916: the plane over the column',
            s09_04='Chihuahua 1916: the lone biplane', s10_01='Bizoton 1915: boats on pink water', s10_02='Port-au-Prince 1915: the column and the city')


@functools.lru_cache(None)
def C3D(clip):
    """the newest rendered preview of a clip, by file name; a slate when there is none"""
    dirs = (R + 'finals/',) if MASTER else (PV, R + 'renders/3d/', R + 'finals/')
    fs = [f.replace('\\', '/') for d in dirs for f in glob.glob(d + '**/*.mp4', recursive=True)
          if re.fullmatch(r'(set\w+?_)?' + clip + r'(_r\d+|_1080)?', os.path.splitext(os.path.basename(f))[0]) and '/cut/' not in f.replace('\\', '/')]
    if MASTER:
        fs = [f for f in fs if f.endswith('_1080.mp4')]
        assert fs, 'master: no final for ' + clip
    fs = [f for f in fs if '/r3/' not in f]
    return max(fs, key=os.path.getmtime) if fs else f'SLATE:{clip}|{WHAT.get(clip, "3D shot not rendered yet")}'


_2D = {}
for _f in glob.glob(D2 + '**/*.mp4', recursive=True):
    _2D.setdefault(os.path.splitext(os.path.basename(_f))[0], _f.replace('\\', '/'))


def S(name, at, **k):
    """name: BLACK | a 3D clip (s01_01) | a 2D piece (desk_tr, ex_cuba_90, decl_mark1, term_coup)"""
    if name == BLACK:
        return dict(src=BLACK, at=at, **k)
    if re.fullmatch(r's\d+b?_\d+b?', name):
        if not ('c0' in k or 'vo' in k):
            k.setdefault('inp', 1.0)
        return dict(src=C3D(name), at=at, clip=name, **k)
    if name not in _2D:
        return dict(src=f'SLATE:PENDING {name}|2D piece not rendered', at=at if at is not None else '', **k)
    k.setdefault('v2', True)
    return dict(src=_2D[name], at=at, **k)


def Q(key, **k):
    """a testimony card on its own clock: card time 0 = chapter time a"""
    import qv4
    tl = qv4.Q.timeline(qv4.CARDS[key])
    takes = [x for x in tl['segs'] if os.path.basename(x[0]).startswith('v')]
    post = tl['post']
    return dict(src=_2D['q_' + key], at=float(tl['a']), c0=float(tl['a']), v2=True, note='testimony',
                card=dict(lead_end=tl['a'] + tl['nar_end'], takes=takes, dur=tl['dur'], last=max(p['we'][-1] for p in tl['parts']),
                          post=post['wt'][0] if post else None), **k)


OV = lambda n: D2 + f'overlay/{n}.mov'
FOOT = 'footsteps'
CUT = {
 1: dict(tail=0.0, shots=[
     S(BLACK, '', free=True, length=1.5, note='black: footsteps on stone, the debate behind a door'),
     S('s11_01', 'An American officer', pre=0.5, vo=1.7),
     S('s11_02', 'In his hand'),
     S('s11_03', "It's an order", free=True, length=2.2, inp=1.4, note='doors open; no narration'),
     S('s11_04', "It's an order", free=True, length=2.8, inp=1.6),
     S('s11_05', "It's an order", free=True, length=1.9, inp=0.9),
     S('s11_06', "It's an order", free=True, length=3.2, note='the pen stops: let it play'),
     S('s11_07', "It's an order", pre=0.4, vo=1.5),
     S('s11_08', 'Haiti a country', free=True, length=2.0),
     S('s11_10', 'Haiti a country', free=True, length=2.4, inp=2.0),
     S('s11_11', 'Haiti a country', free=True, length=1.0, inp=0.9),
     S('s11_12', 'Haiti a country', free=True, length=3.0, note='the empty chamber: hold'),
     S('s11_13', 'Haiti a country', pre=0.4, vo=1.4, ov=[(OV('tag_port_au_prince'), 0.6)]),
     Q('wilson_democracy', maxhold=0.9),
     S('s11_12', 'END', free=True, length=1.3, inp=3.6, note='hard cut: the closed doors; silence')]),
 2: dict(tail=0.3, shots=[S('decl_consent', None), S('ex_teller', None, breath=1.2), S('desk_three_presidents', None), S('ex_series_pullback', None, breath=1.2),
                          S('desk_come_back', None)]),
 3: dict(tail=0.5, shots=[
     S('ex_cuba_90', None), S('desk_platt', None), S('desk_platt_articles', None, breath=1.0), S('desk_convention_vote', None, breath=1.2),
     S('decl_mark1', "A country that's independent", free=True, note='line 1 of 3'),
     S('term_protectorate', None), S('ex_guantanamo', None, breath=1.8),
     S('s02_01', 'On May 20th', pre=0.9, vo=1.9, ov=[(OV('tag_havana'), 0.3)]),
     S('s02_02', 'and the Cuban flag', hold_to=6.0, breath=3.4, note='the hats: payoff'),
     S('s02_03', "Puerto Rico Spain's", free=True, length=4.0),
     S('ex_puerto_rico', None)]),
 4: dict(tail=0.5, shots=[
     S('desk_tr', None, breath=1.0), S('term_diplomacy', None), Q('tr_stick'), S('ex_canal_wants', None, breath=1.6),
     S('s01_01', 'With no shortcut', free=True, length=3.5, inp=1.6, ov=[(OV('tag_magellan'), 0.2)]),
     S('s01_02', 'With no shortcut', free=True, length=2.0), S('s01_03', 'With no shortcut', free=True, length=2.5, inp=1.9, note='the binocular raise'),
     S('ex_oregon_route', 'With no shortcut', breath=1.4),     # s01_04 dropped (SET 1 r4): the storm hands straight to the route
     S('ex_route_vs_horn', 'The best place to dig', free=True),
     S('ex_panama_colombia', None, breath=1.0), S('ex_nashville', None),
     S('s03_01', 'Colombian soldiers landed', pre=0.6, vo=1.6, ov=[(OV('tag_colon'), 0.3)]),
     S('s03_02', 'Navy had orders', hold_to=5.8, breath=2.4, at_off=0),
     S('s03_03', 'Three days later', free=True, length=3.0),
     S('ex_panama_splits', None, breath=1.2), S('desk_bunau_varilla', None, breath=1.0), S('desk_treaty_night', None, breath=1.0),
     S('decl_mark2', 'Years later Roosevelt', free=True, note='line 2 of 3'),
     Q('tr_took', maxhold=0.9)]),
 5: dict(tail=0.5, shots=[
     S('s04_01', '', inp=2.9, ov=[(OV('tag_culebra'), 0.3)]), S('s04_03', 'and the hardest part', vo=1.0),
     S('s04_02', 'The first enemy', free=True, length=2.9, inp=2.6), S('desk_steam_shovel', 'The first enemy', free=True), S('s04_04', 'The first enemy', free=True, length=2.5, inp=1.5),
     S('desk_mosquito', None), S('ex_islands_workers', None),
     S('s05_01', 'The canal had two', ov=[(OV('tag_payday'), 0.3)]), S('s05_02', 'in American gold', vo=1.0), S('s05_03', 'and they lived in', inp=1.0, hold_to=6.2, breath=2.6, note='barracks, then the swing to the bungalows'),
     S('s04_05', 'Alfred Dottin a carpenter', inp=0.4, ov=[(OV('tag_dottin'), 0.1)], at_off=0),
     Q('dottin'), S('ex_deaths_5600', None, breath=1.0),
     S('s06_01', 'The canal opened', pre=0.8, vo=1.8, ov=[(OV('tag_locks1914'), 0.3)]), S('s06_02', 'and the first ship', hold_to=4.6, breath=1.5),
     S('s06_04', 'Two weeks earlier', free=True, length=6.0, inp=2.0, note='no music: the hold, the water falls'),
     S('s06_03', 'Two weeks earlier'),
     S('ex_mahan_chain', None, breath=1.6)]),
 6: dict(tail=0.6, shots=[
     S('desk_monroe', None, breath=0.6), S('term_monroe_doctrine', 'That warning is'), S('ex_venezuela', None, breath=1.0), S('q_tr_police', None, breath=0.9),
     S('ex_corollary', None, breath=1.0), Q('tr_boa', maxhold=0.9), S('ex_customs_house', None, breath=1.0),
     S('s6b_01', "Roosevelt's big stick", free=True, length=4.0, inp=1.0, ov=[(OV('tag_hampton'), 0.3)], note='the salute: air'),
     S('s6b_02', "Roosevelt's big stick"), S('s6b_03', 'Sixteen American battleships', hold_to=9.6, breath=0.7),
     S('ex_fleet_route', None, mode='cut'), S('s6b_04', 'There was still no', vo=1.6, hold_to=5.6, breath=1.6, ov=[(OV('tag_magellan1908'), 0.3)]),
     Q('tr_fleet')]),
 7: dict(tail=0.5, shots=[
     S('s6b_02', '', free=True, length=2.6, inp=3.4, voice=SUB_MID, ov=[(D2 + 'brand/sub_button.mov', 0.0)], note='the subscribe line'),
     S('s6b_03', '', free=True, length=2.9, inp=5.5, note='the subscribe line: "not sixteen battleships"'),
     S('desk_taft', None, breath=1.0), S('ex_dollars_flow', None), S('q_taft_dollars', None, breath=0.9), S('ex_nicaragua', None),
     S('s07_01', 'In 1912 Nicaraguans', inp=1.0, ov=[(OV('tag_corinto'), 0.3)]),
     *([] if 'SLATE' in C3D('s07_02') else [S('s07_02', 'and Taft sent in')]),          # drops in when it lands
     S('s07_03', 'One of their officers', free=True, length=4.2, ov=[(OV('cap_nicaragua'), 0.0)], note='the deadpan caption'),
     S('desk_butler', None)]),
 8: dict(tail=0.5, shots=[
     S('desk_wilson', None), S('term_moral_diplomacy', "It's known as"), Q('wilson_foot'),
     S('s08_01', 'Mexico the country', free=True, length=4.0, ov=[(OV('cap_six_months'), 0.0)], note='hard cut, no music'),
     S('ex_mexico_huerta', None, breath=1.0), S('desk_recognize', None, breath=1.0), S('ex_tampico_veracruz', None, breath=1.0),
     S('s08_03', 'Seventeen Americans', pre=0.3, vo=1.3, hold_to=8.8, breath=0.9, ov=[(OV('ov_veracruz_counters'), 0.0)]),
     S('desk_villa', None, breath=1.0),
     S('s09_01', 'Wilson sent more', pre=0.5, vo=1.5, ov=[(OV('tag_chihuahua'), 0.3)]), S('s09_02', 'with trucks and'), S('s09_03', 'They chased Villa'),
     S('s09_04', 'They never caught', hold_to=7.0, breath=2.0, note='the 1.5 s hold and the empty sky'),
     S('ex_every_pin', None, breath=1.8), S('term_intervention', None), S('ex_three_columns', None, breath=1.4)]),
 9: dict(tail=0.5, shots=[
     S('ex_hispaniola', None), S('desk_july1915', None),
     S('s10_01', 'U.S. Marines landed', pre=0.8, vo=1.8, ov=[(OV('tag_bizoton'), 0.3)]), S('s10_02', 'It also worried', hold_to=8.2, breath=0.8),
     S('desk_haiti_treaty', None)]),
 10: dict(tail=0.0, shots=[
     S('decl_he_has', None), S('s11_04', 'The room at the', inp=1.6, note='s11_15: the cold open again'), S('desk_constitution', 'In 1917 American'),
     S('desk_butler_order', None, breath=1.2), S('decl_we_have', None, breath=1.2),
     S('s11_16', 'END', free=True, length=4.8, note='the empty chamber: no narration'),
     S('decl_mark3', 'END', free=True, note='line 3 of 3: the circle'),
     S(BLACK, 'END', free=True, length=1.6, note='2 s of silence with the dip')]),
 11: dict(tail=0.0, fade_out=0.6, shots=[
     S('desk_peralte', None), Q('peralte', maxhold=1.2),
     S('comic_peralte', 'In the fall of', c0=23.90, mode='cut', hold_to=7.24, breath=1.3, note='the breath between the panels'),
     S('comic_peralte', 'The Marines tied', c0=22.70, breath=1.2),
     S(BLACK, 'END', free=True, length=0.8)]),
 12: dict(tail=0.0, shots=[
     S('s06_05', ''), S('desk_presidents_return', None), S('badges_return4', None), Q('butler'),
     S('decl_answer', None), S('ledger4', None, breath=4.2, note='all four rows, 4 s'),
     S('s06_06', 'The United States ran', pre=0.6, vo=1.6, ov=[(OV('tag_locks1999'), 0.3)]),
     S('s06_07', '1999 when a treaty', hold_to=7.5, breath=3.0, note="Panama's flag: payoff"),
     S('desk_fourteen_points', None, breath=1.4),
     S('decl_final', 'END', free=True, note='the consent line, no narration')]),
 13: dict(tail=8.6, shots=[S('endscreen', None)]),
}
OVER = {}
BRK = ('brand', D2 + 'brand/break.mp4', 0.0, 1.17)
ORDER = [1, BRK, ('brand', D2 + 'brand/intro.mp4', 0.55, None), 2, ('brand', D2 + 'brand/title.mp4', 0.0, None),
         3, BRK, 4, BRK, 5, BRK, 6, BRK, 7, BRK, 8, BRK, 9, BRK, 10, 11, 12, 13]


# ================================================================================================ timing helpers
norm = lambda w: re.sub(r"[^a-z0-9]", '', w.lower())


@functools.lru_cache(None)
def words(ch):
    f = glob.glob(os.path.join(AUD, f'ch{ch:02d}_*.words.json'))[0]
    d = json.load(open(f, encoding='utf-8'))
    return d['words'], d['duration'], f.replace('.words.json', '.wav')


def find(ch, phrase, after=0.0, end=False, raw=False):
    ws = words(ch)[0]
    p = [norm(x) for x in phrase.split()]
    n = [norm(w['w']) for w in ws]
    for i in range(len(n) - len(p) + 1):
        if n[i:i + len(p)] == p and ws[i]['s'] >= after - 0.2:
            if end:
                return ws[i + len(p) - 1]['e'] + 0.05
            return ws[i]['s'] if raw else max(0.0, ws[i]['s'] - 0.15)
    raise SystemExit(f'ch{ch}: words not found after {after:.1f}: {phrase!r}')


@functools.lru_cache(None)
def vpcm(ch):
    return pcm(words(ch)[2], 16000, 1)


@functools.lru_cache(None)
def safe_split(ch, t):
    """the quietest point of the pause between words nearest t (a hold put into the voice never clips a word)"""
    ws, wdur, _ = words(ch)
    pauses = [(0.0, ws[0]['s'])] + [(ws[i]['e'], ws[i + 1]['s']) for i in range(len(ws) - 1)] + [(ws[-1]['e'], wdur)]
    dist = lambda p: 0.0 if p[0] <= t <= p[1] else min(abs(t - p[0]), abs(t - p[1]))
    real = [p for p in pauses if p[1] - p[0] >= 0.15 and dist(p) <= 0.7]
    a, b = min(real or pauses, key=dist)
    x = vpcm(ch)
    lo, hi = int((a + 0.01) * 16000), int((b - 0.01) * 16000)
    if hi - lo < 320:
        return (a + b) / 2
    win = 160
    e = np.convolve(x[lo:hi] ** 2, np.ones(win) / win, mode='valid')
    return (lo + int(np.argmin(e)) + win // 2) / 16000


def probe(path, entries):
    return subprocess.run(['ffprobe', '-v', 'error', '-show_entries', entries, '-of', 'csv=p=0', path],
                          capture_output=True, text=True).stdout


@functools.lru_cache(None)
def dur(path):
    return float(probe(path, 'format=duration'))


@functools.lru_cache(None)
def has_audio(path):
    return 'audio' in probe(path, 'stream=codec_type')


def pcm(path, sr=SR, ch=2, start=0.0, length=None):
    a = ['ffmpeg', '-loglevel', 'error', '-ss', f'{start:.3f}', '-i', path]
    if length:
        a += ['-t', f'{length:.3f}']
    a += ['-f', 'f32le', '-ac', str(ch), '-ar', str(sr), '-']
    x = np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32)
    return x.reshape(-1, ch) if ch > 1 else x


ANCHORS_F = OUT + 'anchors.json'
_anchors = {}


def anchor(path, ch):
    """chapter time of the clip's frame 0, from its narration (cross-correlation at 4 kHz); cached by file mtime"""
    key = f'{path}|{os.path.getmtime(path):.0f}|{ch}'
    if key in _anchors:
        return _anchors[key]
    sr = 4000
    clip = pcm(path, sr, 1, 0.0, min(dur(path), 14.0))
    # a chapter with a re-voiced sentence (revoice_line.py, same timings) is matched on its original take: the 2D pieces
    # carry the original narration
    wv = words(ch)[2]
    orig = os.path.join(AUD, 'old', os.path.basename(wv).replace('.wav', '.take1.wav'))
    if 'revoiced' in json.load(open(wv.replace('.wav', '.words.json'), encoding='utf-8')) and os.path.exists(orig):
        wv = orig
    voice = pcm(wv, sr, 1)
    n = 1 << int(np.ceil(np.log2(len(voice) + len(clip))))
    c = np.fft.irfft(np.fft.rfft(voice, n) * np.conj(np.fft.rfft(clip, n)), n)
    c = np.concatenate([c[n - len(clip):], c[:len(voice)]])        # lags -len(clip) .. len(voice)
    vp = np.concatenate([np.zeros(len(clip)), voice ** 2, np.zeros(len(clip))])
    cs = np.concatenate([[0.0], np.cumsum(vp)])
    lags = np.arange(-len(clip), len(voice))
    i0 = lags + len(clip)
    e = np.sqrt(np.maximum(cs[i0 + len(clip)] - cs[i0], 0) + 1e-9)
    score = c / (e * np.sqrt((clip ** 2).sum()) + 1e-9)
    k = int(np.argmax(score))
    _anchors[key] = (lags[k] / sr, float(score[k]))
    return _anchors[key]


EVENTS_F = OUT + 'events.json'
_events = {}


def last_event(path):
    """clip time where a 2D piece's last real change settles: frame differences (96x54 grey, 12 fps) above 3x the piece's
    own 20th-percentile difference (its grain / slow desk push); a slow push after the last event is not 'cut off'"""
    key = f'{path}|{os.path.getmtime(path):.0f}'
    if not _events and os.path.exists(EVENTS_F):
        _events.update(json.load(open(EVENTS_F)))
    if key not in _events:
        r = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, '-vf', 'fps=12,scale=96:54,format=gray', '-f',
                            'rawvideo', '-'], capture_output=True, check=True).stdout
        x = np.frombuffer(r, np.uint8).reshape(-1, 54, 96).astype(np.float32)
        d = np.abs(np.diff(x, axis=0)).mean((1, 2))
        mv = np.where(d > max(0.25, 3 * np.percentile(d, 20)))[0]
        _events[key] = float((mv[-1] + 1) / 12) if len(mv) else 0.0
        os.makedirs(OUT, exist_ok=True)
        json.dump(_events, open(EVENTS_F, 'w'), indent=0)
    return _events[key]


CHMAPS = {}          # chapter -> [(chapter a, chapter b, output a)] sync stretches (for mix3.py: phrase -> output time)


def is2d(src):
    return src.startswith(D2) and src.endswith('.mp4') and has_audio(src)


def kind(src):
    if src == BLACK:
        return 'black'
    if src.startswith('SLATE:'):
        return 'slate'
    if src.startswith(D2 + 'brand/'):
        return 'brand'
    return '2D' if src.startswith(D2) else '3D'


def clip_len(src):
    return None if src == BLACK or src.startswith('SLATE:') else dur(src)


# ================================================================================================ the plan
def plan():
    """-> segs (picture, in output order), voice pieces, extra voice, overlays (output time), chapter spans, warnings"""
    if os.path.exists(ANCHORS_F):
        _anchors.update({k: tuple(v) for k, v in json.load(open(ANCHORS_F)).items()})
    T, segs, voice, extra, overlays, spans, warn, gaps_all = 0.0, [], [], [], [], [], [], []
    for c in CLOCKS.values():
        c['out0'] = None
    for o in ORDER:
        if isinstance(o, tuple):
            _, f, trim, length = o
            d = (length or dur(f)) - trim
            segs.append(dict(src=f, o0=T, o1=T + d, src_in=trim, kind='brand', ch=None, label=os.path.basename(f),
                             covers='brand beat (its own sound: laid by mix3.py)', gap=True))
            spans.append((os.path.basename(f), T, T + d))
            T += d
            continue
        ch = o
        C = CUT[ch]
        ws, wdur, wav = words(ch)
        E = wdur + C.get('tail', 0.6)
        shots = []
        prev = 0.0
        for i, s in enumerate(C['shots']):
            s = dict(s)
            s['kind'] = kind(s['src'])
            s['is2d'] = s['kind'] == '2D' and is2d(s['src'])
            if s['kind'] == 'brand' and s['src'].endswith('endscreen.mp4'):
                s['is2d'] = True
            s.setdefault('mode', 'hold' if s['is2d'] and not s.get('free') else 'cut')
            if s['is2d'] and not s.get('free'):
                a, sc = anchor(s['src'], ch)
                s['anchor'], s['score'] = a, sc
                if sc < 0.35:
                    warn.append(f'ch{ch} {os.path.basename(s["src"])}: weak sync match ({sc:.2f})')
            at = s['at']
            snap = not s.get('nosnap')
            if at is None:
                st = s['anchor']
            elif at == '':
                st, snap = 0.0, False
            elif at == 'END':
                st, snap = wdur, False
            elif isinstance(at, (int, float)):
                st = max(0.0, float(at))
            elif isinstance(at, tuple):
                st = find(ch, at[1], max(0.0, prev - 5.0), end=True)
            else:
                st = find(ch, at, prev)
                if 'vo' in s:
                    s['c0'] = find(ch, at, prev, raw=True) - s['vo']
            if i == 0 and st < 1.5:
                st, snap = 0.0, False
            if snap and 0 < st < wdur:
                st = safe_split(ch, st)
            if s.get('take_at') is not None and isinstance(at, (int, float)):
                # v3 testimony card with its own take: frame 0 so the take starts TV_IN after the narration stops
                sa_ = s.get('slot_at', at)        # v6: a slot inside the shot (O'Brien)
                we = max([w['e'] for w in ws if w['e'] <= sa_ + 0.05] or [0.0])
                s['c0'] = we + TV_IN - s['take_at']
                st = max(s['c0'], 0.0)
            s['st'] = max(st, prev)
            prev = s['st']
            if s.get('c0') == 'st':
                s['c0'] = s['st']
            if s.get('card'):
                cd = s['card']
                cd['split'] = safe_split(ch, cd['lead_end'] + 0.1)
            shots.append(s)

        # walk the chapter: sync stretches (narration runs) and gaps (narration paused, picture runs)
        tc = 0.0                       # chapter cursor
        cmap = []                      # (chapter a, chapter b, output a) for sync stretches

        def clip_t(s, t):
            """clip time of shot s at chapter time t (sync)"""
            if s.get('free'):
                return s.get('inp', 0.0) + s.get('length', clip_len(s['src']) or 0) + (t - s['st'])
            if 'c0' in s:
                return t - s['c0']
            if s['is2d']:
                return t - s['anchor']
            return s.get('inp', 0.0) + (t - s['st'])

        def emit(s, src_in, length, gap, covers, note='', speed=None, pic=None):
            nonlocal T
            if length <= 1e-4:
                return
            src, knd = s['src'], s['kind']
            pic = pic or s.get('pic')
            if pic:                       # the picture is a clock piece: its frame = output time since its frame 0
                c = CLOCKS[pic]
                if c['out0'] is None:
                    c['out0'] = T - src_in
                src, knd, src_in, speed = c['src'], '2D', T - c['out0'], None
            segs.append(dict(src=src, o0=T, o1=T + length, src_in=src_in, kind=knd, ch=ch, gap=gap,
                             label=s['at'] if isinstance(s['at'], str) else str(s['at']), covers=covers,
                             note=note or s.get('note', ''), stretch=s.get('stretch'), shot=s, speed=speed))
            T += length

        def sync(s, a, b, src_in):
            if b - a <= 1e-4:
                return
            cmap.append((a, b, T))
            if a < wdur:
                voice.append((wav, a, min(b, wdur), T))
            if s.get('cover_to') is not None and src_in < s['cover_to'] - 1e-3:
                d = min(b - a, s['cover_to'] - src_in)     # the clock piece covers the head of this shot
                emit(s, src_in, d, False, spoken(ch, a, a + d), pic=s['cover_pic'])
                a, src_in = a + d, src_in + d
            emit(s, src_in, b - a, False, spoken(ch, a, b))

        for k, s in enumerate(shots):
            for f_, dt_ in s.get('ov', []):
                overlays.append((f_, T + dt_))
            nxt = shots[k + 1]['st'] if k + 1 < len(shots) else E
            st = s['st']
            L = clip_len(s['src'])
            if s.get('free'):
                ln = s.get('length') or (L - s.get('inp', 0.0))
                k = s.get('speed') or None
                if k:
                    ln = ln / k
                gaps_all.append((ch, st, ln, os.path.basename(s['src']) if s['kind'] != 'black' else 'black'))
                if s.get('voice'):
                    extra.append((s['voice'], T, None, 0.0))
                emit(s, s.get('inp', 0.0), ln, True, f'silent insert ({ln:.2f} s' + (f', {k:.2f}x)' if k else ')'), speed=k)
                sync(s, st, nxt, clip_t(s, st))
                continue
            if s.get('pre'):
                p = s['pre']
                si = clip_t(s, st) - p
                o_ins = T
                gaps_all.append((ch, st, p, os.path.basename(s['src'])))
                emit(s, si, p, True, f'silent insert ({p:.2f} s)')
                if s.get('voice'):
                    extra.append((s['voice'], o_ins, None, 0.0))
                if s.get('pre_overlay'):
                    overlays.append((s['pre_overlay'], o_ins))
            if s.get('card'):
                # the testimony card on its own clock: lead narration, the take(s) while the narration waits, then (if the
                # card has a post line) the narration back exactly where the card's own post words are
                cd = s['card']
                m = cd['split']
                sync(s, st, m, clip_t(s, st))
                ct = clip_t(s, m)
                ns = [w['s'] for w in ws if w['s'] >= m - 0.02]
                if cd['post'] is not None:
                    resume = cd['post'] - (ns[0] - m)
                else:
                    resume = min(cd['dur'], cd['last'] + s.get('maxhold', 0.6))
                g = max(0.0, resume - ct)
                for wv, sa, sb, at_ in cd['takes']:
                    extra.append((wv, T + (at_ - ct), sb - sa, sa))
                gaps_all.append((ch, m, g, os.path.basename(s['src']) + ' (its take)'))
                emit(s, ct, g, True, f'testimony: the take (+{g:.2f} s, narration waits)')
                s['c0'] = m - resume
                sync(s, m, nxt, resume)
                continue
            si = clip_t(s, st) if s['kind'] not in ('black', 'slate') else 0.0
            end = nxt
            # 'over': the 2D runs on over the next line(s); the next shots come in late (still in sync)
            if s['mode'] == 'over' and L and s['is2d']:
                ce = s['anchor'] + L
                if ce > nxt:
                    end = min(safe_split(ch, ce) if ce < wdur else ce, E)
                    for j in range(k + 1, len(shots)):
                        if shots[j]['st'] < end:
                            shots[j]['st'] = end
            if s.get('slot_at') is not None:
                # v6: the slot sits inside this shot (the card stays up after it, on its clock): sync to the slot, the
                # gap, then the rest of its stretch after the walk below
                sa = safe_split(ch, s['slot_at'])
                if st < sa < end:
                    s['_after'], end = end, sa
            sync(s, st, end, si)
            # hold: the piece plays to its end; the narration waits. v2: testimony slots (slot=True) keep the full card;
            # everything else holds at most HOLD_CAP (or its breath=/maxhold=): the piece is cut where its last event has
            # settled, and what still runs over is absorbed by speeding the end of its line up (<= MAX_SPEED)
            if L and s['kind'] in ('2D', 'brand') and s['mode'] == 'hold':
                if s.get('tvoice'):
                    # the testimony voices (Ellis's, -18 LUFS like the narration): the first starts TV_IN s after the
                    # narration stops, lines of one exchange TV_GAP apart, the narration back TV_OUT s after the last;
                    # the card holds (last frame) or is cut to cover them
                    pw = [w for w in ws if w['e'] <= end + 0.05]
                    nw = [w for w in ws if w['s'] >= end - 0.05]
                    we, ns = (pw[-1]['e'] if pw else 0.0), (nw[0]['s'] if nw else None)
                    T0, j = T, len(segs) - 1
                    while j >= 0 and segs[j]['gap'] and segs[j].get('ch') == ch and abs(segs[j]['o1'] - T0) < 1e-6:
                        T0, j = segs[j]['o0'], j - 1
                    t = T0 - (end - we) + TV_IN
                    if s.get('take_at') is not None:
                        # v3: the card carries the take: its clip time take_at lands TV_IN after the narration stops
                        # (c0 set in the walk below), its own sound from there is the voice; narration back as the
                        # card ends (it ends ~0.4 s after the take)
                        ta = s['take_at']
                        extra.append((s['src'], t, None, ta))
                        cend = s['take_end'] + TV_OUT if s.get('take_end') else L     # narration back here (card time)
                        g = max(0.0, (cend - clip_t(s, end)) - (ns - end if ns is not None else 0.0))
                        gaps_all.append((ch, end, g, os.path.basename(s['src']) + ' (its own take)'))
                        emit(s, clip_t(s, end), g, True, f'testimony: the card own take (+{g:.2f} s, narration waits)')
                        if s.get('_after'):
                            sync(s, end, s.pop('_after'), clip_t(s, end))   # the card stays up (its clock) under the next line
                        continue
                    for nm in s['tvoice']:
                        tw = json.load(open(os.path.join(AUD, nm + '.words.json'), encoding='utf-8'))['words']
                        w0, w1 = tw[0]['s'], tw[-1]['e']
                        extra.append((os.path.join(AUD, nm + '.wav'), t - w0, w1 + 0.08, 0.0))     # trailing silence trimmed
                        t += (w1 - w0) + TV_GAP
                    vend = t - TV_GAP
                    g = max(0.0, vend + TV_OUT - (ns - end if ns is not None else 0.0) - T)
                    gaps_all.append((ch, end, g, os.path.basename(s['src']) + ' + ' + ', '.join(s['tvoice'])))
                    emit(s, clip_t(s, end), g, True, 'testimony: ' + ', '.join(s['tvoice']) + f' (+{g:.2f} s, narration waits)')
                    if L - clip_t(s, end) < g - 0.3:
                        segs[-1]['note'] = (segs[-1].get('note') or '') + f'card holds its last frame {g - (L - clip_t(s, end)):.1f} s'
                elif s.get('slot'):
                    rem = L - clip_t(s, end)
                    if rem > 0.05:
                        g = min(rem, s.get('maxhold', 99.0))
                        gaps_all.append((ch, end, g, os.path.basename(s['src'])))
                        emit(s, clip_t(s, end), g, True, f'testimony slot: the card holds (+{g:.2f} s, narration waits)')
                else:
                    Le = min(L, last_event(s['src']) + SETTLE) if s['is2d'] and not s.get('v2') else L
                    rem = Le - clip_t(s, end)
                    cap = s.get('maxhold', s.get('breath', HOLD_CAP))
                    pw = [w['w'] for w in ws if w['e'] <= end + 0.05]
                    midsent = bool(pw) and not re.search(r'[.?!]["”]?$', pw[-1]) and end < wdur - 0.1
                    if midsent:
                        cap = 0.0               # never a hold mid-sentence: speed up, and cut what still runs over
                    if s.get('v2'):
                        cap = 0.0 if midsent else max(cap, 0.6)
                        if rem > cap + 0.25:
                            warn.append(f'ch{ch} {os.path.basename(s["src"])}: cut {rem - cap:.2f} s before its end (mid-sentence {midsent})')   # fitted pieces: hold their (<= 0.42 s) tail, no speed-up
                    last = segs[-1] if segs and segs[-1].get('shot') is s and not segs[-1]['gap'] else None
                    if rem > cap + 0.05 and last is not None and not s.get('v2'):
                        h, Wmax = cap, last['o1'] - last['o0']
                        W = min(Wmax, max(0.0, (rem - 1.2 * h) / 0.2))          # aim at 1.2x
                        k = (W + rem) / (W + h) if W + h > 0 else MAX_SPEED
                        if k > MAX_SPEED:
                            k = MAX_SPEED
                            h = 0.0 if midsent else (W + rem) / k - W
                            if midsent:
                                warn.append(f'ch{ch} {os.path.basename(s["src"])}: mid-sentence, cut {(W + rem) - W * k:.2f} s short at {k:.2f}x')
                            else:
                                warn.append(f'ch{ch} {os.path.basename(s["src"])}: still holds {h:.2f} s at {k:.2f}x')
                        if W > 0.05:
                            last['o1'] -= W
                            T -= W
                            emit(s, last['src_in'] + (last['o1'] - last['o0']), W, False, last['covers'] + f' (sped {k:.2f}x)',
                                 speed=k)
                        si0 = clip_t(s, end) if W <= 0.05 else segs[-1]['src_in'] + W * k
                        if h > 0.05:
                            gaps_all.append((ch, end, h, os.path.basename(s['src']) + f' ({k:.2f}x)'))
                            emit(s, si0, h, True, f'hold: the piece plays out (+{h:.2f} s at {k:.2f}x)', speed=k)
                        if Le < L - 0.05:
                            segs[-1]['note'] = (segs[-1].get('note') or '') + f'; cut at {Le:.1f} of {L:.1f} s (settled)'
                    elif rem > 0.05:
                        g = min(rem, cap)
                        # v2 (main's note: trim silent picture, never below the reading rule): a held card of 0.85 s+ gives its last
                        # JCUT s to the next line: the narration comes back while the card is still up, the next picture JCUT s late.
                        # The card stays on screen exactly as long. Not before a free / pre / testimony / voice shot.
                        nx = shots[k + 1] if k + 1 < len(shots) else None
                        j = min(JCUT, g - 0.3) if (s.get('v2') and g >= 0.55 and '/term_' not in nx_src(shots, k) and nx is not None and not midsent and end < E - 1 and not s.get('nojcut')
                                     and not any(nx.get(q) for q in ('free', 'pre', 'card', 'slot', 'kind_black'))) else 0.0
                        g -= j
                        if j:                                # the card's whole reading time: what the hold does not give, the next line does
                            j = min(max(j, rem - g), 1.2)
                        gaps_all.append((ch, end, g, os.path.basename(s['src'])))
                        emit(s, clip_t(s, end), g, True, f'hold: the piece plays out (+{g:.2f} s, narration waits)')
                        if j:
                            si2 = clip_t(s, end) + g
                            sync(s, end, end + j, si2)
                            nx['st'] = end + j
            if s.get('hold_to'):
                rem = min(min(s['hold_to'], L or 99) - clip_t(s, end), s.get('breath', HOLD_CAP))
                if rem > 0.05:
                    gaps_all.append((ch, end, rem, os.path.basename(s['src'])))
                    emit(s, clip_t(s, end), rem, True, f'3D hold (+{rem:.2f} s, narration waits)')
        # (the tail is the last shot's sync stretch to E; a 2D last piece holds on past it above)

        def to_out(t, cmap=cmap):
            for a, b, o in cmap:
                if a - 1e-6 <= t < b:
                    return o + (t - a)
            return cmap[-1][2] + (cmap[-1][1] - cmap[-1][0])
        for f, t in OVER.get(ch, []):
            overlays.append((f, to_out(t)))
        # chapter fades
        mine = [g for g in segs if g.get('ch') == ch]
        if C.get('fade_in'):
            mine[0]['fade_in'] = C['fade_in']
        if C.get('fade_out'):
            mine[-1]['fade_out'] = C['fade_out']
        spans.append((f'ch {ch}', mine[0]['o0'], T))
        CHMAPS[ch] = [list(c) for c in cmap]
    os.makedirs(OUT, exist_ok=True)
    json.dump({k: list(v) for k, v in _anchors.items()}, open(ANCHORS_F, 'w'), indent=0)
    for s in segs:
        s['f0'], s['f1'] = round(s['o0'] * FPS), round(s['o1'] * FPS)
    segs = [s for s in segs if s['f1'] > s['f0']]
    return segs, voice, extra, overlays, spans, warn, gaps_all, T


def spoken(ch, a, b):
    ws = [w['w'] for w in words(ch)[0] if w['s'] >= a - 0.05 and w['e'] <= b + 0.05]
    if not ws:
        return '(no narration)'
    t = ' '.join(ws)
    return t if len(ws) <= 12 else ' '.join(ws[:6]) + ' ... ' + ' '.join(ws[-4:])


# ================================================================================================ picture
FONT = 'C:/Windows/Fonts/arial.ttf'
FONTB = 'C:/Windows/Fonts/arialbd.ttf'


def slate_png(text):
    from PIL import Image, ImageDraw, ImageFont
    p = OUT + 'slate_' + hashlib.md5(text.encode()).hexdigest()[:10] + '.png'
    if os.path.exists(p):
        return p
    im = Image.new('RGB', (W, H), (22, 23, 26))
    d = ImageDraw.Draw(im)
    head, _, body = text[len('SLATE:'):].partition('|')
    f1, f2 = ImageFont.truetype(FONTB, 30), ImageFont.truetype(FONT, 22)
    d.rectangle([W // 2 - 420, H // 2 - 70, W // 2 + 420, H // 2 + 70], outline=(255, 111, 97), width=2)
    d.text((W // 2, H // 2 - 22), head, font=f1, fill=(255, 111, 97), anchor='mm')
    d.text((W // 2, H // 2 + 24), body, font=f2, fill=(200, 200, 200), anchor='mm')
    im.save(p)
    return p


def seg_cmd(s, path):
    n = s['f1'] - s['f0']
    d = n / FPS
    src, si = s['src'], s['src_in'] or 0.0
    if src != BLACK and not src.startswith('SLATE:'):
        si = min(si, dur(src) - 2.0 / FPS)      # past the clip's end: hold its last frame (v2: a 0-frame segment broke the concat)
    vf = []
    if src == BLACK:
        inp = ['-f', 'lavfi', '-i', f'color=c=black:s={W}x{H}:r={FPS}']
    elif src.startswith('SLATE:'):
        inp = ['-loop', '1', '-framerate', str(FPS), '-i', slate_png(src)]
    elif s.get('stretch'):
        k = d / max(dur(src) - si, 0.1)
        inp = ['-ss', f'{si:.3f}', '-i', src]
        vf += [f'setpts={k:.4f}*(PTS-STARTPTS)']
    elif s.get('speed'):
        inp = ['-ss', f'{max(si, 0):.3f}', '-i', src]
        vf += [f'setpts=(PTS-STARTPTS)/{s["speed"]:.4f}']
    elif si >= 0:
        inp = ['-ss', f'{si:.3f}', '-i', src]
    else:
        inp = ['-i', src]
        vf.append(f'tpad=start_mode=clone:start_duration={-si:.3f}')
    vf += [f'scale={W}:{H}:flags=bicubic', f'fps={FPS}', f'tpad=stop_mode=clone:stop_duration={d + 1:.3f}', 'format=yuv420p']
    if s.get('fade_in'):
        vf.append(f'fade=t=in:st=0:d={s["fade_in"]}')
    if s.get('fade_out'):
        vf.append(f'fade=t=out:st={max(0, d - s["fade_out"]):.3f}:d={s["fade_out"]}')
    return ['ffmpeg', '-y', '-loglevel', 'error', *inp, '-vf', ','.join(vf), '-frames:v', str(n), '-an', '-c:v', 'libx264',
            '-crf', '16' if MASTER else '20', '-preset', 'medium' if MASTER else 'veryfast', '-r', str(FPS), '-video_track_timescale', '12288', path]


def render_picture(segs):
    sd = OUT + 'segs/'
    os.makedirs(sd, exist_ok=True)
    jobs = []
    for i, s in enumerate(segs):
        cmd = seg_cmd(s, 'X')
        mt = '' if s['src'] in (BLACK,) or s['src'].startswith('SLATE:') else f'{os.path.getmtime(s["src"]):.0f}'
        h = hashlib.md5((' '.join(cmd) + mt).encode()).hexdigest()[:12]
        s['file'] = f'{sd}{i:03d}_{h}.mp4'
        if not os.path.exists(s['file']):
            jobs.append((s, seg_cmd(s, s['file'])))
    print(f'picture: {len(segs)} segments, {len(jobs)} to encode', flush=True)

    def run(j):
        s, cmd = j
        tmp = cmd[-1][:-4] + '.part.mp4'
        subprocess.run(cmd[:-1] + [tmp], check=True)
        os.replace(tmp, cmd[-1])
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(run, jobs))
    lst = OUT + 'picture.txt'
    open(lst, 'w').write(''.join(f"file '{s['file']}'\n" for s in segs))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    OUT + 'picture.mp4'], check=True)


def lay_overlays(overlays):
    """one pass: every alpha overlay over the joined picture at its output time"""
    inp = ['-i', OUT + 'picture.mp4']
    fc, last = [], '0:v'
    for i, (f, t) in enumerate(overlays):
        inp += ['-i', f]
        fc.append(f'[{i + 1}:v]scale={W}:{H},fps={FPS},format=yuva420p,setpts=PTS-STARTPTS+{t:.3f}/TB[o{i}]')
        fc.append(f'[{last}][o{i}]overlay=eof_action=pass:repeatlast=0[v{i}]')
        last = f'v{i}'
    fc.append(f'[{last}]format=yuv420p[v]')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inp, '-filter_complex', ';'.join(fc), '-map', '[v]', '-an',
                    '-c:v', 'libx264', '-crf', '17' if MASTER else '21', '-preset', 'medium', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS), OUT + 'picture_ov.mp4'], check=True)


# ================================================================================================ sound
def build_voice(voice, extra, total):
    """the master narration only: chapter WAVs end to end, paused at every gap; the sub_mid line in its insert"""
    N = int(total * SR) + SR
    buf = np.zeros((N, 2), np.float32)
    # merge contiguous pieces of the same WAV (no ramp inside a run)
    runs = []
    for wav, a, b, t in voice:
        if runs and runs[-1][0] == wav and abs(runs[-1][2] - a) < 1e-6 and abs(runs[-1][3] + (runs[-1][2] - runs[-1][1]) - t) < 1e-6:
            runs[-1][2] = b
        else:
            runs.append([wav, a, b, t])
    for wav, a, b, t in runs + [[f, a0, (a0 + ln) if ln else None, t] for f, t, ln, a0 in extra]:
        x = pcm(wav, start=a, length=(b - a) if b else None)
        n = len(x)
        r = min(n, int(0.015 * SR))
        if r:
            x = x.copy()
            x[:r] *= np.linspace(0, 1, r)[:, None]
            x[-r:] *= np.linspace(1, 0, r)[:, None]
        i = int(round(t * SR))
        x = x[:max(0, N - i)]
        buf[i:i + len(x)] += x
    p = OUT + 'voice.wav'
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(buf, -1, 1) * 32767).astype('<i2').tobytes())
    return p, len(runs)


# ================================================================================================ outputs, checks
def fmt(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


def short(p):
    return p.replace(PV, 'previews/').replace(D2, '2d/')


def write_lists(segs, spans, warn, gaps, overlays, total, report):
    with open(CSV, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['#', 'out_in', 'out_out', 'length_s', 'chapter', 'kind', 'source', 'src_in_s', 'covers', 'note'])
        for i, s in enumerate(segs):
            src = s['src'] if s['src'] == BLACK else ('SLATE: ' + s['src'][6:].replace('|', ' / ') if s['src'].startswith('SLATE:') else short(s['src']))
            note = s.get('note', '')
            L = clip_len(s['src'])
            if s['kind'] == '3D' and L and not s.get('stretch'):
                over = (s['src_in'] or 0) + (s['o1'] - s['o0']) - L
                if over > 0.3:
                    note = (note + '; ' if note else '') + f'holds its last frame {over:.1f} s'
                if (s['src_in'] or 0) < -0.3:
                    note = (note + '; ' if note else '') + f'holds its first frame {-(s["src_in"]):.1f} s'
            if s.get('stretch'):
                note = (note + '; ' if note else '') + 'slowed to fill'
            if s.get('speed'):
                note = (note + '; ' if note else '') + f'sped {s["speed"]:.2f}x'
            sh = s.get('shot') or {}
            if sh.get('score') is not None and s['kind'] == '2D':
                note = (note + '; ' if note else '') + f'sync {sh["score"]:.2f}'
            w.writerow([i, fmt(s['o0']), fmt(s['o1']), f"{s['o1'] - s['o0']:.2f}", s['ch'] or '', s['kind'], src,
                        f"{(s['src_in'] or 0):.2f}", s['covers'], note])
    L = [f'# Ep 4 (Backyard): rough cut {VER}', '',
         f'Built by `ep4/tools/draft_cut4.py`. Total **{fmt(total)}** ({total:.1f} s), {W}x{H}, {FPS} fps. Narration only '
         '(no music, no ambience; the 2D pieces\' own audio muted). Shot list: `' + os.path.basename(CSV) + '`.', '',
         '## Running order', '', '| piece | in | out | length |', '|---|---|---|---|']
    for nm, a, b in spans:
        L.append(f'| {nm} | {fmt(a)} | {fmt(b)} | {b - a:.1f} s |')
    L += ['', '## Slates (missing pieces)', '']
    for s in segs:
        if s['kind'] == 'slate':
            L.append(f"- {fmt(s['o0'])}-{fmt(s['o1'])} ({s['o1'] - s['o0']:.1f} s), ch {s['ch']}: {s['src'][6:].replace('|', ' / ')}")
    L += ['', '## Silence put into the narration (holds, inserts, testimony slots)', '']
    for ch, p, g, nm in gaps:
        L.append(f'- ch {ch} at {p:.2f} s: +{g:.2f} s ({nm})')
    L += ['', '## Overlays', '']
    for f, t in overlays:
        L.append(f'- {fmt(t)} {short(f)}')
    L += ['', '## Notes and checks', ''] + [f'- {x}' for x in warn + report]
    open(EDL, 'w', encoding='utf-8').write('\n'.join(L) + '\n')


def contact(total):
    from PIL import Image, ImageDraw, ImageFont
    ts = list(np.arange(0.0, total, 20.0))
    cols, tw, th = 6, 320, 180
    rows = (len(ts) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * tw, rows * th), (0, 0, 0))
    fnt = ImageFont.truetype(FONT, 18)
    sd = OUT + 'contact/'
    os.makedirs(sd, exist_ok=True)
    for i, t in enumerate(ts):
        p = f'{sd}{i:03d}.png'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t:.2f}', '-i', FINAL, '-frames:v', '1', '-vf',
                        f'scale={tw}:{th}', p], check=True)
        im = Image.open(p).convert('RGB')
        d = ImageDraw.Draw(im)
        d.rectangle([3, 3, 74, 26], fill=(0, 0, 0))
        d.text((7, 5), fmt(t)[:-3], font=fnt, fill=(255, 255, 255))
        sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
    sheet.save(SHEET, quality=85)


def checks():
    out = probe(FINAL, 'stream=codec_type,codec_name,width,height,r_frame_rate:format=duration')
    b = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', FINAL, '-vf', 'blackdetect=d=0.5:pix_th=0.08', '-an',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    blacks = re.findall(r'black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)', b)
    return out, blacks


def main():
    cmd = next((a for a in sys.argv[1:] if not re.fullmatch(r'v\d+', a) and a != 'master'), 'all')
    if cmd == 'clean':
        shutil.rmtree(OUT, ignore_errors=True)
        print('deleted', OUT)
        return
    segs, voice, extra, overlays, spans, warn, gaps, total = plan()
    missing = sorted({s['src'] for s in segs if s['src'] != BLACK and not s['src'].startswith('SLATE:')
                      and not os.path.exists(s['src'])} | {f for f, _ in overlays if not os.path.exists(f)})
    if missing:
        raise SystemExit('missing files:\n' + '\n'.join(missing))
    for nm, a, b in spans:
        print(f'{nm:>22}  {fmt(a)} - {fmt(b)}  {b - a:6.1f} s')
    print('total', fmt(total), f'({total:.1f} s); narration', f'{sum(words(c)[1] for c in CUT):.1f} s;',
          f'gaps {sum(g for _, _, g, _ in gaps):.1f} s; brand {sum(b - a for n, a, b in spans if not n.startswith("ch")):.1f} s')
    report = []
    json.dump({'ver': VER, 'total': total, 'spans': spans,
               'brand': [dict(src=g['src'], o0=g['o0'], o1=g['o1'], src_in=g['src_in'] or 0.0) for g in segs if g['kind'] == 'brand' and g.get('ch') is None],
               'chmaps': CHMAPS, 'extra_voice': [[f, t, ln, a0] for f, t, ln, a0 in extra]}, open(TIMELINE, 'w'), indent=1)
    if cmd == 'voice':
        # Dec 13 master v2: sound-only rebuild. The narration track again on the master v1 picture (same EDL; no re-render)
        os.makedirs(OUT, exist_ok=True)
        vp, nruns = build_voice(voice, extra, total)
        tmp = FINAL[:-4] + '.part.mp4'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', CUTDIR + 'ep4_master_v1.mp4', '-i', vp, '-map', '0:v', '-map', '1:a',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', str(SR), '-t', f'{total:.3f}',
                        '-movflags', '+faststart', tmp], check=True)
        os.replace(tmp, FINAL)
        write_lists(segs, spans, warn, gaps, overlays, total, report)
        return print('wrote', FINAL)
    if cmd == 'plan':
        write_lists(segs, spans, warn, gaps, overlays, total, report)
        print('wrote', CSV, EDL)
        return
    render_picture(segs)
    print('overlays:', len(overlays), flush=True)
    lay_overlays(overlays)
    vp, nruns = build_voice(voice, extra, total)
    tmp = FINAL[:-4] + '.part.mp4'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUT + 'picture_ov.mp4', '-i', vp, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', '-ar', str(SR), '-t', f'{total:.3f}',
                    '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, FINAL)
    print('wrote', FINAL)
    pr, blacks = checks()
    report.append('ffprobe: ' + pr.replace('\n', ' | ').strip())
    for a, b, d in blacks:
        report.append(f'black {float(d):.2f} s at {fmt(float(a))}')
    contact(total)
    write_lists(segs, spans, warn, gaps, overlays, total, report)
    print('\n'.join(report))
    print('wrote', CSV, EDL, SHEET)


if __name__ == '__main__':
    main()
