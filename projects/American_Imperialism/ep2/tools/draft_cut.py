"""Ep 2 DRAFT CUT: every finished piece joined on the recorded narration, with the full sound mix.

  python -X utf8 tools/draft_cut.py            build everything (segments are cached: a re-run only re-encodes what changed)
  python -X utf8 tools/draft_cut.py plan       print the timeline and write the EDL only (no encoding)
  python -X utf8 tools/draft_cut.py audio      rebuild the sound (stems + mix) and re-mux
  python -X utf8 tools/draft_cut.py small      the 640x360 phone copy of the last full build

Out (never in git): D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/
  ep2_draft_v1.mp4 (1920x1080, 30 fps, AAC), ep2_draft_v1_small.mp4 (640x360, < 30 MB), ep2_draft_v1_EDL.md,
  draft_v1/ (segments, stems, contact sheet).

HOW THE TABLE WORKS (CUT below). Each chapter is a list of shots in order. A shot names its picture and where it starts:
  at='words'   the shot starts on the line beginning with these words (word start - 0.15 s, as rough_cut_v2)
  at=12.3      a chapter time in seconds          at=None   (2D pieces) start on the piece's own first frame
2D pieces (explainers, quote cards, desk, terms) carry the narration they were built on: draft_cut finds where each one
sits in the chapter by cross-correlating its sound with the chapter WAV (its 'anchor'), so its picture stays in sync with
the master voice wherever it is cut in. The master chapter WAVs are the voice track; the pieces' own audio is not used.
What happens when a 2D piece runs past the next shot's start (mode):
  'hold'  (2D default) the piece plays to its end; silence is put into the narration at the cut, everything after shifts
  'over'  the piece plays to its end over the next line(s); the next shot comes in late, still in sync (or is dropped)
  'cut'   cut it at the next shot (3D default; a 3D clip shorter than its slot holds its last frame)
inp=s  in-point in the clip at the shot's start (3D default: 1 s for the Santiago / Havana clips, which carry 1 s handles)
pre=s  a silent insert before the shot's line (no narration: picture runs, music and ambience carry); voice='file' plays
       an extra voice line in it (the mid-video subscribe line); stretch=True slows the clip to fill its whole span;
       overlay=(file, t) lays a clip with alpha over the shot from t s; fade_out=('white'|'black', s).
To swap a piece: change its path in the table (or overwrite the file) and re-run; only changed segments re-encode.
"""
import glob, hashlib, json, os, re, subprocess, sys, wave, functools
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
EP2 = os.path.abspath(os.path.join(HERE, '..'))
AUD = os.path.join(EP2, 'public', 'audio')
MUS = os.path.join(EP2, 'music')
SFX = os.path.join(EP2, 'sfx')
P = 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/ep2_preview/'
R = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/'
E1 = 'D:/15minhistory_renders/Imperialism-Video/renders_cut/'
VER = 'v2'
OUT = R + f'draft_{VER}/'
FINAL, SMALL, EDL = R + f'ep2_draft_{VER}.mp4', R + f'ep2_draft_{VER}_small.mp4', R + f'ep2_draft_{VER}_EDL.md'
W, H, FPS, SR = 1920, 1080, 30, 48000
VOICE_LUFS, BED_LUFS, AMB_LUFS, MASTER_LUFS = -18.0, -23.5, -35.0, -14.0
MUSIC_DUCK_DB, AMB_DUCK_DB = 6.5, 4.0     # how far the beds dip under the voice (envelope duck, see build_audio)

S3 = lambda set_, shot: P + f'{set_}/motion/{shot}.mp4'          # 3D motion clips
EX = lambda n: R + f'explainers/ex_{n}.mp4'
QC = lambda n: R + f'quotes/qc_{n}.mp4'
DK = lambda n: R + f'desk/{n}.mp4'
TM = lambda n: R + f'terms/term_{n}.mp4'
BR = lambda n: R + f'brand/{n}'
# swap slots for pieces still being fixed (just overwrite the file, or point these somewhere else)
WIRE_RIDE = P + 'transitions/wire_ride_slow.mp4'                   # ch 3 "the Butcher" -> ch 4 "how Americans found out"
BLAST_NEWSPRINT = P + 'transitions/blast_newsprint.mp4'         # ch 6 0 s: blast, burn, sink, dip to white, newsprint, press
MINE_FRONTPAGE = P + 'transitions/mine_frontpage.mp4'
BLAST_FLASH = 1.208                                             # the flash, s into BLAST_NEWSPRINT (NOTES_maine_blast)


def S(src, at, **k):
    return dict(src=src, at=at, **k)


# ===================================================================================================== the shot table
# chapter: dict(lead = s of picture before the first narration sample, tail = s after the WAV ends,
#               fade_in / fade_out = dip from / to black at the chapter's edges, shots = [...])
CUT = {
 1: dict(lead=2.0, tail=0.12, fade_out=0.35, shots=[
     S(P + 'santiago_long/santiago_open_long_960.mp4', '', inp=0.0)]),
 2: dict(tail=1.0, fade_out=0.35, shots=[
     S(EX('title'), None, mode='over'),                     # its nudge lands on "Cubans aren't in that name": runs over it
     S(DK('desk_cubans'), "Cubans aren't in"),
     S(DK('decl_consent'), None),
     S(S3('santiago', 'gate_noon'), 'So when America'),
     S(S3('santiago', 'wide_noon'), "We'll come back")]),
 3: dict(tail=3.0, fade_in=0.3, tail_voice=(os.path.join(AUD, 'wire_line.wav'), 0.2), shots=[
     S(EX('cuba_spain'), None),
     S(DK('desk_garcia'), None),
     S(S3('countryside', 'surround_ring'), 'When Spanish soldiers'),
     S(DK('desk_marti'), None),
     S(S3('countryside', 'tent_close'), 'The night before'),
     S(S3('countryside', 'tent_desk'), "You'll hear what"),
     S(EX('farms'), None, mode='over'),                     # the emptying farms run over "He ordered people..." (notes A #3)
     S(S3('countryside', 'burning_road'), 'He ordered people'),
     S(TM('reconcentration'), None, mode='over'),           # approved: RECONCENTRATION holds over the next shot
     S(S3('countryside', 'burning_far'), 'Spanish soldiers burned'),
     S(S3('countryside', 'town_wire'), 'Inside the guarded'),
     S(S3('countryside', 'town_high'), "There wasn't enough"),
     S(EX('one_in_ten'), None),
     S(DK('desk_weyler'), None),
     S(WIRE_RIDE, ('end', 'Butcher'), inp=0.0, mode='cut', key='wire')]),
 4: dict(tail=0.6, fade_out=0.35, shots=[
     S(WIRE_RIDE, '', inp='continue'),                      # the ride carries on across the join
     S(S3('parkrow', 'dome'), 'how Americans found', inp=0.0),
     S(S3('parkrow', 'tiltdown'), 'In the 1890s'),
     S(DK('desk_papers'), None),
     S(S3('parkrow', 'run'), 'Both cost a'),
     S(EX('headline'), None, mode='cut'),
     S(TM('yellow'), None, mode='cut'),                     # synced from "People called it yellow journalism"
     S(EX('headline'), 'The most famous', free=True, inp=12.2, length=2.6),   # the Yellow Kid peeks out (notes v1)
     S(DK('desk_telegram'), None, mode='cut'),
     S(QC('hearst'), None),                                 # approved: the Hearst card covers the NO PROOF overlap
     S(DK('desk_noproof'), 'The line first appeared'),
     S(S3('countryside', 'town_tower'), 'So the yellow')]),
 5: dict(tail=3.0, fade_in=0.3, fade_out=0.35, shots=[
     S(DK('desk_neutral'), None),
     S(EX('badges_why'), None, overlay_at=(BR('bubble_roosevelt.mov'), 'Theodore Roosevelt')),
     S(EX('pressure'), None),
     S(P + 'havana/maine_arrival.mp4', 'The battleship was', inp=1.0),
     S(DK('desk_delome'), None, mode='cut'),                # envelope + letter until the quote is read
     S(QC('delome'), 'and it called President', maxhold=2.8),   # holds just long enough for the 2026 callout
     S(DK('desk_delome'), 'Cubans working for'),
     # the mid-video reminder: its 7.4 s line goes in before "Six days after", over the calm ship (slowed to cover it)
     S(P + 'maine_blast/maine_calm.mp4', 'Six days after', inp=0.0, pre=7.75, voice=os.path.join(AUD, 'sub_mid.wav'),
       stretch=True, overlay=(BR('sub_button.mov'), 0.0))]),
 6: dict(tail=2.0, fade_in=0.0, fade_out=0.35, shots=[
     S(BLAST_NEWSPRINT, '', inp=0.0, key='blast'),          # blast, burn, sink, white, newsprint, press room
     S(MINE_FRONTPAGE, 'that the Maine had been', inp=0.0, min_len=8.4),   # holds on the newsboy's face (notes v1)
     S(QC('maine_slogan'), 'A slogan'),                     # after the sentence ends (v2 notes)
     S(S3('parkrow', 'rally'), "There's a word"),
     S(TM('jingoism'), None),
     S(QC('jingo'), 'The word "jingo"'),                    # approved: fills the "By Jingo" song-sheet slot
     S(DK('desk_remington'), None, mode='cut'),             # Remington's Cuba replaces Ep 1's Senate (notes v1)
     S(QC('proctor'), None),
     S(DK('desk_proctor_saw'), None),                       # the 1898 starving-children pages (Ellis, v2)
     S(QC('proctor_reason'), None),
     S(QC('translation'), None),
     S(EX('two_cards'), None),
     S(EX('maine'), None)]),
 7: dict(tail=2.0, fade_in=0.3, fade_out=0.35, shots=[
     S(EX('manila'), None),
     S(EX('guam'), None),
     S(EX('why_pacific'), 'Then the war', free=True, voice=os.path.join(AUD, 'why_pacific.wav')),
     S(S3('hills', 'ridge_morning'), 'Then the war'),
     S(S3('hills', 'beach_morning'), 'had his soldiers'),
     S(DK('desk_roughriders'), None),
     S(S3('hills', 'road_noon'), "There wasn't room"),
     S(S3('hills', 'climb_noon'), "The Rough Riders didn't"),
     S(DK('desk_buffalo'), None),
     S(DK('desk_president'), None),
     S(DK('desk_traincar'), None),
     S(EX('bars'), None, maxhold=1.2),
     S(S3('hills', 'ward_rain'), 'From London', pre=1.6),   # the fever ward follows the disease numbers (notes v1)
     S(S3('hills', 'cots_rain'), 'summed up the'),
     S(QC('hay'), '"It has been'),
     S(S3('santiago', 'reverse_noon'), 'The city of')]),
 8: dict(lead=2.0, tail=1.0, fade_in=0.3, fade_out=0.35, shots=[
     S(S3('santiago', 'wide_afternoon'), '', inp=2.0),
     S(S3('santiago', 'high_noon'), 'the American flag is'),
     S(S3('santiago', 'profile_noon'), "Calixto García isn't"),
     S(EX('two_accounts'), None),                           # built through "Both accounts agree" (its gate line)
     S(EX('paris'), None)]),
 9: dict(tail=1.5, fade_in=0.3, shots=[
     S(DK('decl_armies'), None),
     S(P + 'havana/morro_flags.mp4', 'On January 1st', inp=1.0)]),
 10: dict(tail=4.0, fade_out=0.35, shots=[
     S(DK('desk_garcia_letter'), None, mode='cut'),
     S(QC('garcia_letter'), None),
     S(S3('countryside', 'tent_desk'), 'The other letter'),
     S(QC('marti'), None)]),
 11: dict(lead=2.0, tail=1.0, fade_in=0.3, shots=[
     S(S3('santiago', 'wide_evening'), '', inp=2.0),
     S(EX('badges_return'), None),
     S(DK('desk_ledger'), None),                            # the Ledger runs on through "America said it..."
     S(EX('philippines'), None, mode='cut'),                # the map swing; the Philippine town replaces its stand-in
     S(P + 'ph_town/ph_town_wide_move_960.mp4', 'Within three years', inp=0.0),
     S(P + 'ph_town/ph_town_gate_move_960.mp4', 'This time', inp=0.0)]),
}

# the running order: chapters and brand pieces ('break' = the logo snap, cut before its trailing black;
# a third value trims that many seconds off the head: the intro's first 0.7 s are black and silent)
ORDER = [1, ('brand', 'intro_title.mp4', 0.55), 2, ('brand', 'break.mp4'), 3, 4, ('brand', 'break.mp4'), 5, ('brand', 'break.mp4'),
         6, ('brand', 'break.mp4'), 7, ('brand', 'break.mp4'), 8, ('brand', 'break.mp4'), 9, 10, ('brand', 'break.mp4'),
         11, ('brand', 'endscreen.mp4')]
CLICK_ONLY = [(3, 'end')]          # the snap's sound without its picture: in the wire ride's tunnel at the ch 3 / 4 join

# music: (file, start, end, note); start/end = ('ch', n, chapter time) | ('brand', index in ORDER, s into it)
# Each bed is level-matched to -32 LUFS, fades in 0.6 s (1.5 s when it crosses another) and out over 2 s; a file
# shorter than its span ends on its own (fade on its last 2 s) and the gap is listed in the EDL.
CHARGE = os.path.join(EP2, '..', 'ep1', 'public', 'audio', 'New Cues', 'Charge.mp3')
MUSIC = [
    ('Gate Open.mp3', ('ch', 1, -2.0), ('ch', 1, 'end'), 'E2_T1a'),
    ('Question - 2.mp3', ('ch', 2, 0.0), ('brand', 3, 0.45), 'E2_T1b'),
    ('Cubas War - 1.mp3', ('brand', 3, 0.3), ('ch', 3, 49.78), 'E2_T2a'),
    ('Camps - 5.mp3', ('ch', 3, 49.6), ('ch', 4, 0.4), 'E2_T2b, through the wire ride'),
    ('Newspaper Wars - 4.mp3', ('ch', 4, -0.4), ('ch', 4, 67.38), 'E2_T3a'),
    ('Camps - 5.mp3@48', ('ch', 4, 67.1), ('brand', 6, 0.45), 'E2_T3b NOT MADE: the end of Camps stands in'),
    ('Pushed - 3.mp3', ('brand', 6, 0.3), ('ch', 5, 'end'), 'E2_T4'),
    ('The Maine - 2.mp3', ('ch', 6, BLAST_FLASH + 0.5), ('ch', 6, 31.04), 'E2_T5a, 0.5 s after the flash'),
    ('Jingo - 1.mp3', ('ch', 6, 30.84), ('ch', 6, 52.3), 'E2_T5b'),
    ('Camps - 5.mp3', ('ch', 6, 52.3), ('ch', 6, 112.5), 'E2_T5c NOT MADE: Camps stands in under Proctor'),
    ('The Maine - 2.mp3', ('ch', 6, 112.3), ('brand', 10, 0.45), 'E2_T5c NOT MADE: The Maine reprised'),
    ('A Splendid Little War - 5.mp3', ('brand', 10, 0.3), ('ch', 7, 87.2), 'E2_T6a'),
    ('The Cost - 4.mp3', ('ch', 7, 87.0), ('brand', 12, 0.45), 'E2_T6b'),
    ('Return To Gate - 3.mp3', ('brand', 12, 0.3), ('brand', 14, 0.45), 'E2_T7'),
    (CHARGE, ('brand', 14, 0.3), ('ch', 9, 'end'), 'E2_T8a, Ep 1 Charge (reuse)'),
    ('The Letters - 2.mp3', ('ch', 10, -0.5), ('brand', 17, 0.45), 'E2_T8b'),
    ('Back to the Question - 1.mp3', ('brand', 17, 0.3), ('brand', 19, 0.0), 'E2_T9a/b, runs on into the end screen'),
]
END_CUE_IN = 67.08                 # brand_beats.py: the end screen's baked music starts this far into Back to the Question

# ambience: 3D clip -> the key sfx_bed.BEDS matches on (sfx_bed's BEDS / SPOTS / HITS are reused)
def amb_key(src):
    b = src.replace('\\', '/')
    if 'santiago' in b:
        return 'santiago'
    m = re.search(r'/(countryside|hills|parkrow)/motion/(\w+)\.mp4', b)
    if m:
        return f'{m.group(1)}_{m.group(2)}'
    if 'ph_town' in b:
        return 'ph_town'
    if 'maine_blast' in b or 'havana/' in b:
        return 'harbor'
    if 'blast_newsprint' in b or 'wire_ride' in b:
        return 'harbor'          # (the boom is a hit; the press room part is short)
    if 'mine_frontpage' in b:
        return 'parkrow_frontpage'
    return None


# beds that aren't in sfx_bed.BEDS, and clips whose bed changes partway (source-second ranges -> amb key)
EXTRA_BEDS = {'wire': [('wire_hum_loop', 0)],
              'street_news': [('parkrow_street_loop', 0), ('parkrow_newsboys_loop', -2)]}
AMB_SPLIT = {
    'wire_ride.mp4': [(0, 99, 'wire')], 'wire_ride_slow.mp4': [(0, 99, 'wire')],      # no water in the cable (notes v1)
    'blast_newsprint.mp4': [(0, 14.0, 'harbor'), (16.6, 99, 'parkrow_dome')],          # harbor, (quiet paper), press room
    'mine_frontpage.mp4': [(4.4, 99, 'street_news')],                                  # the newsboy's street
}
VOICE_CHAIN = ('highpass=f=75,deesser=i=0.35:m=0.5:f=0.5,'
               'acompressor=threshold=-26dB:ratio=2.5:attack=10:release=150:knee=6:makeup=1,'
               'equalizer=f=180:t=q:w=1.0:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=1.5')
MUSIC_CHAIN = 'highpass=f=55,equalizer=f=120:t=q:w=0.9:g=-2,equalizer=f=350:t=q:w=1.0:g=-2,equalizer=f=2200:t=q:w=1.0:g=2.5'


# ================================================================================================ timing helpers
norm = lambda w: re.sub(r"[^a-z0-9]", '', w.lower())


@functools.lru_cache(None)
def words(ch):
    f = glob.glob(os.path.join(AUD, f'ch{ch:02d}_*.words.json'))[0]
    d = json.load(open(f, encoding='utf-8'))
    return d['words'], d['duration'], f.replace('.words.json', '.wav')


def find(ch, phrase, after=0.0, end=False):
    ws = words(ch)[0]
    p = [norm(x) for x in phrase.split()]
    n = [norm(w['w']) for w in ws]
    for i in range(len(n) - len(p) + 1):
        if n[i:i + len(p)] == p and ws[i]['s'] >= after - 0.2:
            return ws[i + len(p) - 1]['e'] + 0.05 if end else max(0.0, ws[i]['s'] - 0.15)
    raise SystemExit(f'ch{ch}: words not found after {after:.1f}: {phrase!r}')


@functools.lru_cache(None)
def vpcm(ch):
    return pcm(words(ch)[2], 16000, 1)


@functools.lru_cache(None)
def safe_split(ch, t):
    """the quietest point of the pause between words nearest t (so a gap put into the voice never clips a word or a
    breath onset: the v1 blip at 5:34 was a cut 20 ms before a word)"""
    ws, wdur, _ = words(ch)
    pauses = [(0.0, ws[0]['s'])] + [(ws[i]['e'], ws[i + 1]['s']) for i in range(len(ws) - 1)] + [(ws[-1]['e'], wdur)]
    dist = lambda p: 0.0 if p[0] <= t <= p[1] else min(abs(t - p[0]), abs(t - p[1]))
    # prefer a real breath (>= 0.15 s) within 0.7 s over the hairline gap between two words (v2: a hold went in
    # between "nobody had" and "seen")
    real = [p for p in pauses if p[1] - p[0] >= 0.15 and dist(p) <= 0.7]
    a, b = min(real or pauses, key=dist)
    x = vpcm(ch)
    lo, hi = int((a + 0.01) * 16000), int((b - 0.01) * 16000)
    if hi - lo < 320:
        return (a + b) / 2
    win = 160
    e = np.convolve(x[lo:hi] ** 2, np.ones(win) / win, mode='valid')
    return (lo + int(np.argmin(e)) + win // 2) / 16000


@functools.lru_cache(None)
def dur(path):
    return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path],
                                capture_output=True, text=True).stdout)


@functools.lru_cache(None)
def has_audio(path):
    return 'audio' in subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', path],
                                     capture_output=True, text=True).stdout


@functools.lru_cache(None)
def width(path):
    return int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width', '-of',
                               'csv=p=0', path], capture_output=True, text=True).stdout.split()[0])


def pcm(path, sr=SR, ch=2, start=0.0, length=None, af=None):
    a = ['ffmpeg', '-loglevel', 'error', '-ss', f'{start:.3f}', '-i', path]
    if length:
        a += ['-t', f'{length:.3f}']
    if af:
        a += ['-af', af]
    a += ['-f', 'f32le', '-ac', str(ch), '-ar', str(sr), '-']
    x = np.frombuffer(subprocess.run(a, capture_output=True, check=True).stdout, np.float32)
    return x.reshape(-1, ch) if ch > 1 else x


@functools.lru_cache(None)
def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


ANCHORS_F = OUT + 'anchors.json'
_anchors = {}


def anchor(path, ch):
    """chapter time of the clip's frame 0, from its narration (cross-correlation at 4 kHz); cached by file mtime"""
    key = f'{path}|{os.path.getmtime(path):.0f}|{ch}'
    if key in _anchors:
        return _anchors[key]
    sr = 4000
    clip = pcm(path, sr, 1, 0.0, min(dur(path), 14.0))
    voice = pcm(words(ch)[2], sr, 1)
    n = 1 << int(np.ceil(np.log2(len(voice) + len(clip))))
    c = np.fft.irfft(np.fft.rfft(voice, n) * np.conj(np.fft.rfft(clip, n)), n)[:len(voice)]
    cs = np.concatenate([[0.0], np.cumsum(np.concatenate([voice ** 2, np.zeros(len(clip))]))])
    e = np.sqrt(cs[len(clip):len(clip) + len(voice)] - cs[:len(voice)] + 1e-9)
    score = c / (e * np.sqrt((clip ** 2).sum()) + 1e-9)
    k = int(np.argmax(score))
    _anchors[key] = (k / sr, float(score[k]))
    return _anchors[key]


# ================================================================================================ the plan
def plan():
    """-> timeline: list of items in output order, each a dict(kind, t0, t1, segs=[picture], voice=[...], ...)"""
    if os.path.exists(ANCHORS_F):
        _anchors.update({k: tuple(v) for k, v in json.load(open(ANCHORS_F)).items()})
    T, items, warn, chmap = 0.0, [], [], {}
    carry = {}
    for oi, o in enumerate(ORDER):
        if isinstance(o, tuple):
            f = BR(o[1])
            trim = o[2] if len(o) > 2 else 0.0
            d = dur(f) - trim
            if o[1] == 'break.mp4':
                d = break_len(f)
            items.append(dict(kind='brand', name=o[1], t0=T, t1=T + d, src=f, oi=oi, trim=trim))
            T += d
            continue
        ch = o
        C = CUT[ch]
        ws, wdur, wav = words(ch)
        lead, tail = C.get('lead', 0.0), C.get('tail', 0.6)
        if C.get('tail_voice'):
            tail = max(tail, C['tail_voice'][1] + dur(C['tail_voice'][0]) + 0.4)
        E = wdur + tail
        shots = []
        for s in C['shots']:
            s = dict(s)
            is2d = s['src'].startswith(R) and has_audio(s['src'])
            s['is2d'] = is2d
            s['mode'] = s.get('mode', 'hold' if is2d else 'cut')
            if s.get('free'):
                s['mode'] = 'cut'
                L = s.get('length') or dur(s['src']) - s.get('inp', 0.0)
                s['pre'] = L
            elif is2d:
                a, sc = anchor(s['src'], ch)
                s['anchor'], s['score'] = a, sc
                if sc < 0.35:
                    warn.append(f'ch{ch} {os.path.basename(s["src"])}: weak sync match ({sc:.2f}); placed by its words')
            shots.append(s)
        # nominal starts in chapter time
        t = 0.0
        for k, s in enumerate(shots):
            at = s['at']
            if k == 0 and at in ('', None) and not s['is2d']:
                st = 0.0
            elif at is None:
                st = s['anchor']
            elif isinstance(at, (int, float)):
                st = float(at)
            elif isinstance(at, tuple):
                st = find(ch, at[1], t, end=True)
            elif at == '':
                st = 0.0
            else:
                st = find(ch, at, t)
            if k == 0:
                st = 0.0 if st < 1.5 else st
            if k > 0 and st < wdur:
                st = safe_split(ch, st)
            s['st'] = max(st, t)
            t = s['st']
            if s.get('free'):
                s['src_in'] = s.get('inp', 0.0)
            elif s['is2d']:
                s['src_in'] = s['st'] - s['anchor']
            else:
                v = s.get('inp')
                if v is None:
                    p = s['src']
                    v = 1.0 if ('/santiago/motion/' in p or '/havana/' in p) else 0.0
                s['src_in'] = v
        # resolve 'over' (pushes later shots) and gaps ('hold')
        seq, gaps = [], []      # seq: (shot, start, end) in chapter time; gaps: (chapter time, seconds)
        k = 0
        n = len(shots)
        cur_min = 0.0
        while k < n:
            s = shots[k]
            st = max(s['st'], cur_min)
            if s.get('free'):
                pass
            elif st > s['st'] and not s['is2d']:
                s['src_in'] = (s['src_in'] if isinstance(s['src_in'], float) else 0.0) + (st - s['st'])
            elif st > s['st'] and s['is2d']:
                s['src_in'] = st - s['anchor']
            nxt = shots[k + 1]['st'] if k + 1 < n else E
            end = max(nxt, st)
            clip_end = None
            if s['is2d'] and not s.get('free'):
                clip_end = s['anchor'] + dur(s['src'])
            if s['mode'] == 'over' and clip_end and clip_end > nxt:
                end = min(safe_split(ch, clip_end) if clip_end < wdur else clip_end, E)
                cur_min = end
                # drop shots that are fully covered
                j = k + 1
                while j < n and (shots[j + 1]['st'] if j + 1 < n else E) <= end + 0.5:
                    warn.append(f'ch{ch} {os.path.basename(shots[j]["src"])} ("{shots[j]["at"]}") dropped: covered by '
                                f'{os.path.basename(s["src"])} running over')
                    j += 1
                seq.append((s, st, end))
                k = j
                continue
            seq.append((s, st, end))
            if not s['is2d'] and s.get('min_len') and end - st < s['min_len']:
                gaps.append((end, s['min_len'] - (end - st), s))
            if s['mode'] == 'hold' and clip_end and clip_end > end + 0.05:
                g = min(clip_end - end, s.get('maxhold', 99.0))
                cut_at = end
                gaps.append((cut_at, g, s))
            k += 1
        # pre-inserts (silent holds before a shot's line)
        for s, st, en in seq:
            if s.get('pre'):
                gaps.append((safe_split(ch, st), s['pre'], s))
        gaps.sort(key=lambda g: g[0])

        # chapter time -> output time (the gap sits at its cut point: times >= the point move by it)
        def to_out(tc, gaps=gaps, T0=T + lead):
            return T0 + tc + sum(g for (p, g, _) in gaps if tc >= p - 1e-6)
        # picture segments
        segs = []
        for i, (s, st, en) in enumerate(seq):
            def start_out(j):
                sj = seq[j][1]
                if j == 0:
                    return T
                return to_out(sj) - sum(seq[m][0].get('pre', 0.0) for m in range(j, len(seq)) if abs(seq[m][1] - sj) < 1e-6)
            o0 = start_out(i)
            o1 = start_out(i + 1) if i + 1 < len(seq) else T + lead + E + sum(g for (_, g, _) in gaps)
            si = s['src_in']
            if si == 'continue':
                si = carry.get('wire', 0.0)
            if i == 0 and lead:
                si = si - lead
            seg = dict(src=s['src'], o0=o0, o1=o1, src_in=si, shot=s, is2d=s['is2d'], ch=ch,
                       label=s['at'] if isinstance(s['at'], str) else (s['at'][1] if isinstance(s['at'], tuple) else s['at']))
            for kk in ('stretch', 'overlay', 'fade_out_to'):  # (overlay_at is resolved below, once to_out exists)
                if s.get(kk):
                    seg[kk] = s[kk]
            segs.append(seg)
            if s.get('key') == 'wire':
                carry['wire'] = None
        Tend = T + lead + E + sum(g for (_, g, _) in gaps)
        segs[-1]['o1'] = Tend
        for sg in segs:
            if sg['shot'].get('key') == 'wire' and sg['shot']['src_in'] != 'continue':
                carry['wire'] = (sg['o1'] - sg['o0']) + sg['src_in']
        # voice pieces: split the WAV at the gap points
        cuts = sorted(set([0.0] + [p for (p, _, _) in gaps] + [wdur]))
        voice = []
        for a, b in zip(cuts, cuts[1:]):
            if b > a:
                voice.append((wav, a, b, to_out(a)))
        extra = []
        for (p, g, s) in gaps:
            if s.get('voice'):
                extra.append((s['voice'], to_out(p) - g + 0.15))
        if C.get('tail_voice'):
            extra.append((C['tail_voice'][0], to_out(wdur) + C['tail_voice'][1]))
        for sg in segs:
            if sg['shot'].get('overlay_at'):
                f, ph = sg['shot']['overlay_at']
                sg['overlay'] = (f, round(to_out(find(ch, ph) + 0.15) - sg['o0'], 3))
        items.append(dict(kind='ch', ch=ch, t0=T, t1=Tend, segs=segs, voice=voice, extra=extra, gaps=gaps,
                          to_out=to_out, lead=lead, fade_in=C.get('fade_in', 0.0), fade_out=C.get('fade_out', 0.0), oi=oi))
        chmap[ch] = items[-1]
        T = Tend
    os.makedirs(OUT, exist_ok=True)
    json.dump({k: list(v) for k, v in _anchors.items()}, open(ANCHORS_F, 'w'), indent=0)
    return items, warn, chmap, T


@functools.lru_cache(None)
def break_len(f):
    """the snap is cut before its trailing black (the next chapter fades up instead)"""
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-vf', 'blackdetect=d=0.05:pix_th=0.10', '-an', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r'black_start:([\d.]+)', r)]
    st = [x for x in st if x > 0.5]
    return round((st[0] + 0.03) * FPS) / FPS if st else dur(f)


# ================================================================================================ picture
def seg_list(items):
    """flat list of picture segments on whole frames"""
    out = []
    for it in items:
        if it['kind'] == 'brand':
            out.append(dict(src=it['src'], o0=it['t0'], o1=it['t1'], src_in=it['trim'], is2d=True, ch=None, label=it['name'],
                            shot={}))
            continue
        for k, s in enumerate(it['segs']):
            s = dict(s)
            if k == 0 and it['fade_in']:
                s['fade_in'] = it['fade_in']
            if k == len(it['segs']) - 1 and it['fade_out']:
                s['fade_out'] = it['fade_out']
            out.append(s)
    for s in out:
        s['f0'], s['f1'] = round(s['o0'] * FPS), round(s['o1'] * FPS)
    return [s for s in out if s['f1'] > s['f0']]


def seg_cmd(s, path):
    n = s['f1'] - s['f0']
    d = n / FPS
    src, si = s['src'], s['src_in'] or 0.0
    vf = []
    inp = []
    if s.get('stretch'):
        k = d / max(dur(src) - si, 0.1)
        inp = ['-ss', f'{si:.3f}', '-i', src]
        vf += [f'setpts={k:.4f}*(PTS-STARTPTS)', 'fps=30', 'minterpolate=fps=30:mi_mode=blend'] if k > 1.05 else []
    elif si >= 0:
        inp = ['-ss', f'{si:.3f}', '-i', src]
    else:
        inp = ['-i', src]
        vf.append(f'tpad=start_mode=clone:start_duration={-si:.3f}')
    if width(src) != W:
        vf.append(f'scale={W}:{H}:flags=lanczos')
    vf += [f'fps={FPS}', f'tpad=stop_mode=clone:stop_duration={d + 1:.3f}', 'format=yuv420p']
    if s.get('fade_in'):
        vf.append(f'fade=t=in:st=0:d={s["fade_in"]}')
    if s.get('fade_out'):
        vf.append(f'fade=t=out:st={max(0, d - s["fade_out"]):.3f}:d={s["fade_out"]}')
    if s['shot'].get('fade_white'):
        a, b = s['shot']['fade_white']
        vf.append(f'fade=t=out:st={a:.3f}:d={b}:color=white')
    fc = '[0:v]' + ','.join(vf) + '[v]'
    if s.get('overlay'):
        ov, t0 = s['overlay']
        inp += ['-i', ov]
        fc = '[0:v]' + ','.join(vf) + '[b];' + f'[1:v]format=yuva420p,setpts=PTS-STARTPTS+{t0}/TB[o];[b][o]overlay=eof_action=pass,format=yuv420p[v]'
    return ['ffmpeg', '-y', '-loglevel', 'error', *inp, '-filter_complex', fc, '-map', '[v]', '-frames:v', str(n), '-an',
            '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-r', str(FPS), '-video_track_timescale', '15360', path]


def render_picture(segs):
    sd = OUT + 'segs/'
    os.makedirs(sd, exist_ok=True)
    jobs = []
    for i, s in enumerate(segs):
        cmd = seg_cmd(s, 'X')
        h = hashlib.md5((' '.join(cmd) + f'{os.path.getmtime(s["src"]):.0f}').encode() +
                        (f'{os.path.getmtime(s["overlay"][0]):.0f}'.encode() if s.get('overlay') else b'')).hexdigest()[:12]
        s['file'] = f'{sd}{i:03d}_{h}.mp4'
        if not os.path.exists(s['file']):
            jobs.append((s, seg_cmd(s, s['file'])))
    print(f'picture: {len(segs)} segments, {len(jobs)} to encode', flush=True)

    def run(j):
        s, cmd = j
        tmp = cmd[-1] + '.part.mp4'
        subprocess.run(cmd[:-1] + [tmp], check=True)
        os.replace(tmp, cmd[-1])
    with ThreadPoolExecutor(4) as ex:
        list(ex.map(run, jobs))
    lst = OUT + 'picture.txt'
    open(lst, 'w').write(''.join(f"file '{s['file']}'\n" for s in segs))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy',
                    OUT + 'picture.mp4'], check=True)


# ================================================================================================ sound
def add(buf, x, t):
    i = int(round(t * SR))
    if i < 0:
        x, i = x[-i:], 0
    x = x[:max(0, len(buf) - i)]
    buf[i:i + len(x)] += x


def ramp(x, a=0.01, b=0.01):
    x = x.copy()
    na, nb = min(len(x), int(a * SR)), min(len(x), int(b * SR))
    if na:
        x[:na] *= np.linspace(0, 1, na)[:, None]
    if nb:
        x[-nb:] *= np.linspace(1, 0, nb)[:, None]
    return x


def wav_out(path, buf):
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(buf, -1, 1) * 32767).astype('<i2').tobytes())


def anchor_time(a, items, chmap):
    if a[0] == 'ch':
        it = chmap[a[1]]
        if a[2] == 'end':
            return it['t1']
        return it['to_out'](a[2]) if a[2] >= 0 else it['t0'] + it['lead'] + a[2]
    return items[a[1]]['t0'] + a[2]


def build_audio(items, chmap, total, report):
    import sfx_bed as sb
    N = int(total * SR) + SR
    voice, music, amb, fx = (np.zeros((N, 2), np.float32) for _ in range(4))
    # voice
    for it in items:
        if it['kind'] != 'ch':
            continue
        for (wav, a, b, t) in it['voice']:
            x = pcm(wav, start=a, length=b - a)
            add(voice, ramp(x, 0.02, 0.02), t)
        for (f, t) in it['extra']:
            add(voice, ramp(pcm(f)), t)
    # brand pieces (their own sound: jingle, snap, end screen VO + music), not ducked
    for it in items:
        if it['kind'] == 'brand':
            x = pcm(it['src'], start=it['trim'], length=it['t1'] - it['t0'])
            add(fx, ramp(x, 0.005, 0.03), it['t0'])
    for ch, where in CLICK_ONLY:
        t = chmap[ch]['t1'] - 0.3
        add(fx, pcm(BR('break.mp4'), length=1.2), t)
    # the Maine boom on the flash
    for it in items:
        for s in it.get('segs', []):
            if s['shot'].get('key') == 'blast':
                f = os.path.join(SFX, 'harbor_maine_blast_spot.wav')
                add(fx, pcm(f, af=f'volume={-22.0 - lufs(f):.2f}dB'), s['o0'] + BLAST_FLASH - (s['src_in'] or 0.0))
                report.append(f'Maine boom at {fmt(s["o0"] + BLAST_FLASH)} (the flash)')
    # music
    spans = []
    for (f, a, b, note) in MUSIC:
        fin = 0.0
        if '@' in f:
            f, fin = f.split('@')
            fin = float(fin)
        path = f if os.path.isabs(f) else os.path.join(MUS, f)
        t0, t1 = anchor_time(a, items, chmap), anchor_time(b, items, chmap)
        if 'Back to the Question' in f:       # land file 67.08 s on the end screen's first frame (its baked music goes on)
            fin = max(0.0, END_CUE_IN - (t1 - t0))
            t0 = t1 - (END_CUE_IN - fin)
        avail = dur(path) - fin
        ln = min(t1 - t0 + (0.0 if 'Back to the Question' in f else 1.0), avail)
        g = BED_LUFS - lufs(path)
        fo = 2.0 if 'Back to the Question' not in f else 0.05
        need = t1 - t0 + 1.0
        if need > avail + 0.5 and 'Back to the Question' not in f:
            # too short for its span now: loop the cue from a third of the way in, 3 s equal-power crossfades (notes v1)
            body = pcm(path, start=fin, af=f'volume={g:.2f}dB,afade=t=in:d={0.6 if fin == 0 else 1.5}').copy()
            lp = int(max(8.0, avail * 0.35) * SR)
            xf = int(3.0 * SR)
            k = np.linspace(0, np.pi / 2, xf, dtype=np.float32)[:, None]
            loops = 0
            while len(body) < need * SR:
                seg = body[lp:lp + int(avail * SR) - lp] if loops == 0 else seg
                body = np.concatenate([body[:-xf], body[-xf:] * np.cos(k) + seg[:xf] * np.sin(k), seg[xf:]])
                loops += 1
            x = body[:int(need * SR)]
            nf = int(fo * SR)
            x[-nf:] *= np.linspace(1, 0, nf, dtype=np.float32)[:, None]
            ln = need
            report.append(f'music looped: {os.path.basename(f)} ({note}) extended {need - avail:.1f} s from {lp / SR:.0f} s in')
        else:
            if t1 - t0 > avail + 0.5:
                report.append(f'music gap: {os.path.basename(f)} ({note}) ends {fmt(t0 + avail)}, {t1 - t0 - avail:.1f} s before its span ends ({fmt(t1)})')
            x = pcm(path, start=fin, length=ln, af=f'volume={g:.2f}dB,afade=t=in:d={0.6 if fin == 0 else 1.5},'
                                                   f'afade=t=out:st={max(0, ln - fo):.3f}:d={fo}')
        add(music, x, t0)
        spans.append((t0, t0 + ln, os.path.basename(f), fin, note))
    # ambience: runs of 3D shots with the same bed. 2D pieces and brand pieces get none (notes v1); each run is cut
    # to its exact length (v1 bug: sfx_bed.render with -stream_loop + -ss returned twice the length, so beds ran on
    # into the next pieces).
    def bed(key):
        if not key:
            return []
        if key in EXTRA_BEDS:
            return [l for l in EXTRA_BEDS[key] if os.path.exists(sb.wav(l[0]))]
        for pat, ly in sb.BEDS:
            if re.search(pat, key):
                return ly
        return []
    pieces = []
    for it in items:
        for s in it.get('segs', []):
            if s['is2d']:
                continue
            split = AMB_SPLIT.get(os.path.basename(s['src']))
            si = s['src_in'] if isinstance(s['src_in'], (int, float)) else 0.0
            if split:
                for a, b, key in split:                       # ranges in source seconds
                    o0, o1 = max(s['o0'], s['o0'] + a - si), min(s['o1'], s['o0'] + b - si)
                    if o1 > o0 + 0.05:
                        pieces.append((o0, o1, bed(key)))
            else:
                pieces.append((s['o0'], s['o1'], bed(amb_key(s['src']))))
    runs = []
    for o0, o1, ly in sorted(pieces, key=lambda p: p[0]):
        if runs and runs[-1][2] == ly and abs(runs[-1][1] - o0) < 0.05:
            runs[-1][1] = o1
        else:
            runs.append([o0, o1, ly])

    @functools.lru_cache(None)
    def loop_pcm(name):
        return pcm(sb.wav(name))

    def take(name, off, n, gain_db, fi, fo):
        x = loop_pcm(name)
        y = x[(np.arange(n) + int(off * SR)) % len(x)] * np.float32(10 ** (gain_db / 20))
        return ramp(y, fi, fo)
    FADE = 0.4
    for t0, t1, layers in runs:
        if not layers:
            continue
        a, b = max(0.0, t0 - FADE / 2), t1 + FADE / 2
        for name, rel in layers:
            add(amb, take(name, a % 37.0, int((b - a) * SR), AMB_LUFS + rel - sb.lufs(sb.wav(name)), FADE, FADE), a)
        report.append(f'ambience {fmt(t0)}-{fmt(t1)}: ' + ', '.join(n for n, _ in layers))
    for ch, spots in sb.SPOTS.items():
        it = chmap[ch]
        for name, phrase, off, rel in spots:
            t = (it['to_out'](find(ch, phrase) + 0.15) if phrase else it['t0']) + off
            f = sb.wav(name)
            add(amb, ramp(pcm(f, af=f'volume={AMB_LUFS + rel - sb.lufs(f):.2f}dB'), 0.05, 0.3), max(t, 0))
    sd = OUT + 'stems/'
    os.makedirs(sd, exist_ok=True)
    for nm, buf in (('voice_raw', voice), ('music_raw', music), ('amb_raw', amb), ('fx', fx)):
        wav_out(sd + nm + '.wav', buf)

    # ---- the studio pass (notes v1: music too low on a phone)
    # voice: rumble cut, gentle de-ess, light 2.5:1 levelling, a little presence; then set to VOICE_LUFS
    def chain(src, dst, af):
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-af', af, '-c:a', 'pcm_f32le', dst], check=True)
    chain(sd + 'voice_raw.wav', sd + 'voice_p.wav', VOICE_CHAIN)
    chain(sd + 'voice_p.wav', sd + 'voice.wav', f'volume={VOICE_LUFS - lufs(sd + "voice_p.wav"):.2f}dB')
    # music: less boom and mud (phones can't play it and it masks the voice), a lift where phone speakers live
    chain(sd + 'music_raw.wav', sd + 'music_eq.wav', MUSIC_CHAIN)
    chain(sd + 'amb_raw.wav', sd + 'amb_eq.wav', 'highpass=f=90,' + sb.COMP)
    v = pcm(sd + 'voice.wav')
    m, am = pcm(sd + 'music_eq.wav'), pcm(sd + 'amb_eq.wav')
    n = min(len(v), len(m), len(am), len(fx))
    v, m, am = v[:n].copy(), m[:n].copy(), am[:n].copy()
    # envelope duck: the voice's 10 ms level -> speaking / not speaking, word gaps bridged (no pumping), 120 ms
    # look-ahead, 150 ms down / 700 ms back up. Beds sit MUSIC_DUCK_DB / AMB_DUCK_DB lower while the voice talks.
    hop = SR // 100
    k = n // hop
    r = np.sqrt((v[:k * hop].mean(1).reshape(k, hop) ** 2).mean(1))
    act = (20 * np.log10(r + 1e-9) > -42).astype(np.float32)
    act = (np.convolve(act, np.ones(45), 'same') > 0).astype(np.float32)        # bridge pauses under 0.45 s
    act = np.concatenate([act[12:], np.zeros(12, np.float32)])                  # look-ahead
    d = np.zeros(k, np.float32)
    up, dn, y = 1 - np.exp(-1 / 15.0), 1 - np.exp(-1 / 70.0), 0.0
    for i in range(k):
        y += (act[i] - y) * (up if act[i] > y else dn)
        d[i] = y
    dd = np.interp(np.arange(n) / hop, np.arange(k), d).astype(np.float32)[:, None]
    m *= 10 ** (-MUSIC_DUCK_DB * dd / 20)
    am *= 10 ** (-AMB_DUCK_DB * dd / 20)
    wav_out(sd + 'music.wav', m)
    wav_out(sd + 'amb.wav', am)
    mix = v + m + am + fx[:n]
    pre = sd + 'premix.wav'
    with wave.open(pre, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(mix / max(1.0, np.abs(mix).max()), -1, 1) * 32767).astype('<i2').tobytes())
    # phone check: voice vs music inside 300 Hz - 5 kHz (what a phone speaker plays), while the voice talks / in pauses
    def band(x):
        x = x[::4].mean(1)
        X = np.fft.rfft(x)
        f = np.fft.rfftfreq(len(x), 4 / SR)
        X[(f < 300) | (f > 5000)] = 0
        return np.fft.irfft(X, len(x))
    bv, bm = band(v), band(m)
    on = np.repeat(act, hop)[::4][:len(bv)] > 0.5
    bv, bm = bv[:len(on)], bm[:len(on)]
    lv = lambda x: 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)
    has_m = np.abs(bm) > 1e-4
    report.append(f'phone check (300 Hz-5 kHz): voice {lv(bv[on]):.1f} dB, music under voice {lv(bm[on & has_m]):.1f} dB '
                  f'(gap {lv(bv[on]) - lv(bm[on & has_m]):.1f} dB), music in pauses {lv(bm[~on & has_m]):.1f} dB')
    # master: two-pass loudnorm (linear) to -14 LUFS, -1 dBTP
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', pre, '-af',
                        f'loudnorm=I={MASTER_LUFS}:TP=-1.5:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    m = json.loads(r[r.rindex('{'):r.rindex('}') + 1])
    ln = (f'loudnorm=I={MASTER_LUFS}:TP=-1.5:LRA=11:measured_I={m["input_i"]}:measured_TP={m["input_tp"]}:'
          f'measured_LRA={m["input_lra"]}:measured_thresh={m["input_thresh"]}:offset={m["target_offset"]}:linear=true')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', pre, '-af', f'{ln},alimiter=limit=0.85:attack=2:release=60:level=false,aresample={SR}', '-c:a', 'pcm_s16le',
                    sd + 'master.wav'], check=True)
    return spans


# ================================================================================================ EDL, checks
def fmt(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


def short(p):
    return p.replace(P, 'preview/').replace(R, 'renders/').replace(E1, 'ep1 renders_cut/')


def write_edl(items, segs, warn, report, spans, total):
    L = [f'# Ep 2 "Outside the Gate": draft cut {VER} EDL', '',
         f'Built by `ep2/tools/draft_cut.py`. Total **{fmt(total)}** ({total:.1f} s), 1920x1080, 30 fps.', '',
         '## Chapters', '', '| piece | in | out | length |', '|---|---|---|---|']
    for it in items:
        nm = f"ch {it['ch']}" if it['kind'] == 'ch' else it['name']
        L.append(f"| {nm} | {fmt(it['t0'])} | {fmt(it['t1'])} | {it['t1'] - it['t0']:.1f} s |")
    L += ['', '## Shots', '', 'in/out = output time; src in = seconds into the source at the shot\'s first frame; '
          'line = where it is cut in (None = the piece\'s own first frame, synced by its sound).', '',
          '| # | ch | in | out | len | source | src in | line | notes |', '|---|---|---|---|---|---|---|---|---|']
    for i, s in enumerate(segs):
        sh = s['shot']
        notes = []
        if sh.get('mode') in ('over', 'hold') and s['is2d'] and s['ch']:
            notes.append(sh['mode'])
        if s['is2d'] and s['ch']:
            notes.append(f"sync {sh.get('score', 0):.2f}")
        if sh.get('pre'):
            notes.append(f"+{sh['pre']:.2f} s silent insert")
        if sh.get('stretch'):
            notes.append('slowed to fill')
        if sh.get('overlay'):
            notes.append('sub button overlay')
        if not s['is2d'] and s['ch']:
            left = dur(s['src']) - (s['src_in'] or 0)
            if (s['o1'] - s['o0']) > left + 0.3 and not sh.get('stretch'):
                notes.append(f"holds last frame {(s['o1'] - s['o0']) - left:.1f} s")
        L.append(f"| {i} | {s['ch'] or ''} | {fmt(s['o0'])} | {fmt(s['o1'])} | {s['o1'] - s['o0']:.2f} | "
                 f"{short(s['src'])} | {(s['src_in'] or 0):.2f} | {s['label']} | {', '.join(notes)} |")
    L += ['', '## Silence put into the narration (holds and inserts)', '']
    for it in items:
        for (p, g, s) in it.get('gaps', []):
            L.append(f"- ch {it['ch']} at {p:.2f} s (out {fmt(it['to_out'](p) - g)}): +{g:.2f} s for {os.path.basename(s['src'])}")
    L += ['', '## Music', '', '| file | in | out | from s into file | cue |', '|---|---|---|---|---|']
    for t0, t1, f, fin, note in spans:
        L.append(f'| {f} | {fmt(t0)} | {fmt(t1)} | {fin:.2f} | {note} |')
    L += ['', '## Placed with a fudge / still to fix', ''] + [f'- {w}' for w in warn + report]
    open(EDL, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    print('wrote', EDL)


FUDGES = [
    'ex_philippines: the Cuban stand-in town is NOT composited out; the cut leaves the explainer on "Within three years" '
    'for ph_town wide, then ph_town gate on "This time". The explainer\'s 1901 strip on the town is lost.',
    'blast_newsprint: Ellis\'s blast -> burn -> sink -> white -> newsprint version (22 s), trimmed where mine_frontpage comes in.',
    'qc_jingo enters synced on "The word jingo", 5 s into the card (its song lyric write-on falls under the JINGOISM term card).',
    'maine_calm (4.4 s) is slowed ~3x (frame blend) to cover the 7.75 s subscribe insert plus "Six days after..." and the dip.',
    'Desk/quote/explainer audio (stamps etc.) is not used: picture only, master voice under it.',
    'santiago gate_noon is not reused in ch 8: ex_two_accounts was built through "Both accounts agree".',
    'Unused 3D clips: parkrow row, parkrow bulletin (no slot in the new ch 4/6 picture), parkrow frontpage '
    '(replaced by mine_frontpage), countryside burning_far (covered by the RECONCENTRATION hold), havana/maine_blast '
    'burn/sink singles (inside blast_newsprint).',
    'Missing pieces: the ch 8 Declaration holds ("consent of the governed" underlines, 2 x 2 s), the ch 9 "He has / We have" '
    'strike-through, a Martí-letter desk stop in ch 10 (tent_desk 3D stands in), music cues T3b and T5c (stand-ins listed under Music).',
    'Senate (ch 6) is Ep 1\'s senate.mp4 / senate_reveal.mp4 (reused, as planned).',
    'Logo snap: none at the ch 3 -> 4 join (the wire ride runs through it); its click is laid in the tunnel instead.',
]


def checks(total, items):
    print('--- checks')
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', FINAL, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    I = re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1]
    tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', r)
    b = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', FINAL, '-vf', 'blackdetect=d=0.2:pix_th=0.10', '-an',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    blacks = re.findall(r'black_start:([\d.]+) black_end:([\d.]+) black_duration:([\d.]+)', b)
    return I, tp[-1] if tp else '?', blacks


def contact(total):
    from PIL import Image, ImageDraw, ImageFont
    ts = [total * (i + 0.5) / 12 for i in range(12)]
    sd = OUT + 'contact/'
    os.makedirs(sd, exist_ok=True)
    sheet = Image.new('RGB', (4 * 480, 3 * 270), (0, 0, 0))
    fnt = ImageFont.truetype('C:/Windows/Fonts/arial.ttf', 22)
    for i, t in enumerate(ts):
        p = f'{sd}{i:02d}.png'
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{t:.2f}', '-i', FINAL, '-frames:v', '1', '-vf',
                        'scale=480:270', p], check=True)
        im = Image.open(p).convert('RGB')
        d = ImageDraw.Draw(im)
        d.rectangle([4, 4, 100, 32], fill=(0, 0, 0))
        d.text((8, 6), fmt(t), font=fnt, fill=(255, 255, 255))
        sheet.paste(im, ((i % 4) * 480, (i // 4) * 270))
    out = OUT + 'contact_sheet.jpg'
    sheet.save(out, quality=88)
    return out


def small():
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', FINAL, '-vf', 'scale=640:360:flags=lanczos', '-c:v', 'libx264',
                    '-preset', 'slow', '-b:v', '190k', '-maxrate', '260k', '-bufsize', '520k', '-c:a', 'aac', '-b:a', '64k',
                    '-ac', '2', '-movflags', '+faststart', SMALL], check=True)
    print('wrote', SMALL, f'{os.path.getsize(SMALL) / 1e6:.1f} MB')


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'small':
        return small()
    items, warn, chmap, total = plan()
    segs = seg_list(items)
    missing = sorted({s['src'] for s in segs if not os.path.exists(s['src'])})
    if missing:
        raise SystemExit('missing files:\n' + '\n'.join(missing))
    for it in items:
        print(f"{('ch %d' % it['ch']) if it['kind'] == 'ch' else it['name']:>18}  {fmt(it['t0'])} - {fmt(it['t1'])}  "
              f"{it['t1'] - it['t0']:6.1f} s")
    print('total', fmt(total))
    report = []
    if cmd == 'plan':
        write_edl(items, segs, warn + FUDGES, report, [], total)
        return
    if cmd in ('all',):
        render_picture(segs)
    else:
        for s in segs:
            pass
    spans = build_audio(items, chmap, total, report)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', OUT + 'picture.mp4', '-i', OUT + 'stems/master.wav', '-map', '0:v',
                    '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-ar', str(SR), '-t', f'{total:.3f}',
                    '-movflags', '+faststart', FINAL], check=True)
    print('wrote', FINAL)
    I, tp, blacks = checks(total, items)
    sheet = contact(total)
    report.append(f'Loudness {I} LUFS, true peak {tp} dBFS')
    for a, b, d in blacks:
        report.append(f'black {float(d):.2f} s at {fmt(float(a))}')
    write_edl(items, segs, warn + FUDGES, report, spans, total)
    small()
    print('contact sheet', sheet)
    print('\n'.join(report))


if __name__ == '__main__':
    main()
