"""Ep 3 ROUGH CUT ("The Road to China"): every rendered piece joined on the recorded narration, for Ellis to review end to end.
Started as a copy of Ep 2's tools/draft_cut.py (same idea: one shot table per chapter, 2D pieces synced to the master
narration by cross-correlating their own sound, holds put into the narration in a real breath). Ep 2's file is untouched.
This is a REVIEW cut: no music, no ambience, hard cuts, the testimony slots silent with the card on screen.

  python -X utf8 tools/draft_cut3.py            build everything (segments cached: a re-run only re-encodes what changed)
  python -X utf8 tools/draft_cut3.py plan       print the timeline and write the shot list only (no encoding)
  python -X utf8 tools/draft_cut3.py clean      delete the work folder (segments, picture, sound) after checking the mp4

Out (never in git, never D:): C:/15minhistory_renders/ep3/previews/cut/
  ep3_roughcut_v1.mp4 (1280x720, 24 fps, H.264 + AAC), ep3_roughcut_v1_shots.csv, ep3_roughcut_v1_EDL.md,
  ep3_roughcut_v1_contact.jpg (one frame every 20 s); work_v1/ (segments, anchors, voice wav).

THE TABLE (CUT below). Each chapter is a list of shots in order; a shot names its picture and where it starts:
  at=None      (2D) the piece's own first frame, found by its narration (its 'anchor')
  at='words'   starts on the line beginning with these words (word start - 0.15 s, moved to the quietest point of the
               nearest pause);  at=12.3  a chapter time;  at=('end', 'words')  just after these words
3D shots: c0 = the chapter time of the clip's frame 0 (from the scene's *_edit.py: VO-timed scenes give it exactly; the
  178-wpm scenes (ch 3, Kawit, ch 4-5) give it as 'the line's first word starts vo= s into the clip'), so the picture
  stays in sync wherever it is cut in. inp = a fixed in-point instead. A clip shorter than its slot holds its last frame.
Modes: 2D default 'hold' (plays to its end; the narration stops at the next cut for the rest: testimony slots open this
  way to each card's length); 3D default 'cut'; hold_to=s keeps a 3D clip up until that clip time (silence put in).
  maxhold caps a hold. pre=s = a silent insert before the shot's line (its picture runs); free=True = a silent insert of the
  clip itself (length=); voice='file' plays a line in the insert. 'SLATE:...' = a dark slate naming a missing piece.
Overlays (alpha .mov) are laid by chapter time (OVER) in one pass over the joined picture.
"""
import csv, functools, glob, hashlib, json, os, re, shutil, subprocess, sys, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
AUD = os.path.join(EP3, 'public', 'audio')
R = 'C:/15minhistory_renders/ep3/'
PV = R + 'previews/'
D2 = R + 'renders/2d/'
VER = 'final'                      # frozen: v1 _v1, v2 _v2, v3/v4 _v4, v6 _v6, v7 _v7 (draft_cut3_vN.py); v5 = v6 minus its 'v6' changes
# FINAL (Dec 3, Ellis approved v7): the v7 cut exactly (same table, syncs, timings: the plan runs on the preview clips) at
# 1920x1080: every 3D clip's picture comes from its 100 % re-render <preview>_1080.mp4 (finals3d.py; same frame count), the
# 2D v2 pieces at their native 1080, high-quality intermediates; outputs in finals/ as ep3_final_*.
FINALMODE = VER == 'final'
CUTDIR = PV + 'cut/' if not FINALMODE else R + 'finals/'
OUT = CUTDIR + f'work_{VER}/'
STEM = f'ep3_roughcut_{VER}' if not FINALMODE else 'ep3_final'
# v2: this script writes the NARRATION-ONLY cut (_vo.mp4) + the timeline (brand beats, chunk spans) for mix3.py, which lays
# the music, ambience/hits (sfx_bed3.py stems) and the logo clicks and writes ep3_roughcut_v2.mp4
FINAL = CUTDIR + f'{STEM}_vo.mp4'
TIMELINE = CUTDIR + f'{STEM}_timeline.json'
# v2 dead-air rule (FIXES_V2 A7): a 2D piece's play-out after its line is at most HOLD_CAP s; past that the piece is cut
# where its last real event has settled (+SETTLE s: the slow desk push after it is not missed) and/or sped up (<= MAX_SPEED)
# over the end of its line. Deliberate breaths are set per shot (breath=, tail=) and listed in NOTES_cut.md.
HOLD_CAP, MAX_SPEED, SETTLE = 0.4, 1.3, 0.5
TV_IN, TV_GAP, TV_OUT = 0.35, 0.35, 0.4   # testimony voices: after the narration stops / between lines / before it resumes
CSV = CUTDIR + f'{STEM}_shots.csv'
EDL = CUTDIR + f'{STEM}_EDL.md'
SHEET = CUTDIR + f'{STEM}_contact.jpg'
W, H, FPS, SR = (1920, 1080, 24, 48000) if FINALMODE else (1280, 720, 24, 48000)
# encodes: review cut (veryfast segments, crf 21 picture) / final (near-transparent segments, crf 16 slow High picture)
SEG_Q = ['-crf', '12', '-preset', 'fast'] if FINALMODE else ['-crf', '20', '-preset', 'veryfast']
PIC_Q = (['-crf', '16', '-preset', 'slow', '-profile:v', 'high', '-pix_fmt', 'yuv420p'] if FINALMODE
         else ['-crf', '21', '-preset', 'medium'])
for p in (R, OUT, FINAL):
    assert not p.upper().startswith('D:'), 'never D:'

# ---- sources (the LATEST round of each 3D shot)
CO = lambda n: PV + f'coldopen/{n}_r5.mp4'
KW = lambda n: PV + f'kawit/kawit_{n}.mp4'
C3 = lambda n: PV + f'ch3/ch3_{n}_r2.mp4'
C45 = lambda n: PV + f'ch45/ch45_{n}.mp4'
C67 = lambda n, r: PV + f'ch67/ch67_{n}{r}.mp4'
C8 = lambda n: PV + f'ch8/ch8_{n}_r2.mp4'
C9 = lambda n: PV + f'ch9/ch9_{n}_r2.mp4'
C10 = lambda n: PV + f'ch1011/ch1011_{n}_r2.mp4'
C12 = lambda n: PV + f'ch12/ch12_{n}_r2.mp4'
P2 = lambda n: D2 + f'{n}/{n}.mp4'               # 2D piece in its own folder
DC = lambda n: D2 + f'decl/{n}.mp4'
QC = lambda n: D2 + f'quote/qc_{n}.mp4'
TM = lambda n: D2 + f'term/term_{n}.mp4'
OV = lambda n: D2 + f'overlay/{n}.mov'
TG = lambda n: D2 + f'tags/tag_{n}.mov'
BR = lambda n: D2 + f'brand/{n}'
BLACK = 'BLACK'
SUB_MID = os.path.join(AUD, 'sub_mid.wav')


def hd(src):
    """FINAL: the picture file for a source: a 3D preview -> its 1920x1080 re-render (<preview>_1080.mp4, same frames).
    The plan (timings, holds, clamps) always runs on the preview, so the final cut times are v7's exactly."""
    if FINALMODE and isinstance(src, str) and src.startswith(PV) and src.endswith('.mp4') and '/cut/' not in src:
        return src[:-4] + '_1080.mp4'
    return src


# v3: the 2D agent's v2 look (renders/2d/v2/<piece>/<piece>.mp4, same names; list v2/v2_pieces.csv): used wherever one
# exists. They are fitted to their slots (each ends within 0.42 s of its line), so they are never sped up or cut early.
# The testimony cards carry their take mixed in ("take from X s" in the CSV): the card's own sound plays in the slot.
V2DIR = D2 + 'v2/'


def _v2_table():
    out = {}
    f = V2DIR + 'v2_pieces.csv'
    if os.path.exists(f):
        for r in csv.DictReader(open(f, encoding='utf-8')):
            m = re.search(r'take from ([\d.]+) s', r['kind'])
            out[r['piece']] = float(m.group(1)) if m else None
            m = re.search(r'take ends ([\d.]+) s', r['kind'])
            if m:
                V2END[r['piece']] = float(m.group(1))       # v6: a card that holds on past its take (O'Brien)
    return out


V2END = {}


V2P = _v2_table()


def v2(src):
    n = os.path.splitext(os.path.basename(src))[0] if isinstance(src, str) and src.startswith(D2) else None
    p = V2DIR + f'{n}/{n}.mp4' if n else None
    return p if n in V2P and os.path.exists(p) else src


WC = D2 + 'v2/comic_watercure/comic_watercure.mp4'
CH15_OPEN = PV + 'ch15/ch15_open_r3.mp4'        # v7: r3 (v6 r2, prep r1)
CLOCKS = {'wc': dict(src=WC), 'ob': dict(src=D2 + 'v2/qc_obrien/qc_obrien.mp4')}       # a piece that runs on its own clock across several shots (v5: the water-cure comic)


def S(src, at, **k):
    src = v2(src)
    if isinstance(src, str) and src.startswith(D2) and not os.path.exists(src):
        # v6: a 2D piece still being made (another agent): a slate until it lands (it is picked up by v2() then)
        src = 'SLATE:PENDING  ' + os.path.splitext(os.path.basename(src))[0] + '|not rendered yet (v2/v2_pieces.csv)'
        at = at if at is not None else ''
    if src.startswith(V2DIR):
        k['v2'] = True
        if k.get('free'):
            k.pop('speed', None)            # Dec 3: v2 free inserts (decl_mark1-3) are cut to their slot: play at 1.0x
        nm = os.path.splitext(os.path.basename(src))[0]
        if V2P.get(nm) is not None and k.get('tvoice'):
            k['take_at'] = V2P[nm]          # the card carries its own take from this clip time
            if nm in V2END:
                k['take_end'] = V2END[nm]
    return dict(src=src, at=at, **k)


# ===================================================================================================== the shot table
# chapter: dict(tail = s of picture after the WAV ends (the last shot runs on), fade_in / fade_out = dips, shots = [...])
CUT = {
 1: dict(tail=1.0, shots=[
     S(BLACK, '', free=True, length=1.5, note='opening black: the bell strike (v2: 1.5 s)'),
     S(CO('bell2018'), '', c0=1.12),                                   # ends on the cut to the crowd; rope pull on the clock
     S(CO('crowd2018'), "It's December", inp=0.0),
     S(CO('slip_2018'), 'The last time', free=True, length=3.0, note='BREATH: the wipe (v6: 1.0x, 3.0 s; v2-v5 1.3x)'),
     S(CO('slip_1901'), 'The last time', inp=0.0, hold_to=7.42),       # the 1901 pull-back: v2 hold capped at HOLD_CAP
     S(CO('breakfast'), 'American soldiers are eating', inp=0.0),
     S(BLACK, 'Within three weeks', free=True, length=1.5, note='BREATH: hard cut to black on a ring, 1.5 s ring-out'),
     S(CO('belfry_empty'), 'Within three weeks', inp=0.0, stretch=True)]),
 2: dict(tail=0.3, shots=[
     S(DC('decl_consent'), None),
     S(P2('ex_philippines'), None),
     S(DC('decl_question'), None),
     S(P2('desk_come_back'), None)]),
 3: dict(tail=1.5, shots=[
     # v2 (A9): K0 carries the whole first line ("Emilio Aguinaldo grew up in Kawit ... became its mayor"), its 5 s
     # slowed to fill (locked-off camera: the yard's life runs ~0.7x, no freeze)
     # (the desk piece's narration IS that line: term_katipunan's own line follows straight on, so no desk_aguinaldo in v2)
     S(KW('k0'), '', inp=0.0, stretch=True, note='K0 over the whole Kawit line (slowed to fill)'),
     S(TM('katipunan'), None),
     S(P2('ex_cavite'), None),
     S(P2('desk_hongkong'), None),
     S(P2('ex_two_routes'), None),
     S(C3('hk1'), 'and an American ship', vo=1.4),
     S(P2('ex_luzon'), None, v2=True),                                  # v6: never sped (no v2 version): cut at the line end
     S(KW('k1'), 'and on June 12th', vo=1.25),
     S(KW('k2'), 'Philippines declared its', vo=1.3),                  # K2-K3 one push, ends on the flag's sun
     S(P2('decl_two_declarations'), None),                             # Dec 3: the Acta + 1776 flat cards (decl_v2.py; was a slate)
     S(KW('k4'), 'The American Navy', vo=1.25),
     S(C3('m1'), 'By August', vo=1.3),
     S(C3('m2'), 'The governor wanted', vo=1.2),
     S(P2('desk_play'), None),
     S(C3('m3'), 'On August 13th', vo=1.2),
     S(C3('m4'), 'and then the Spanish raised', vo=1.1),               # v2 (A4): the cap_ceasefire insert is cut
     S(C3('m5'), 'The American commander ordered', vo=1.3)]),
 4: dict(tail=0.4, shots=[
     S(PV + 'ch45/ch45_cs1_r2.mp4', '', c0=-1.08),                     # v7: cs1 r2 (same 156 f)
     S(PV + 'ch45/ch45_cs2_r3.mp4', 'Look at the Pacific', vo=1.2),     # v7: cs2 r3 (same 173 f, tip on "1898" 5.67 s)
     S(C45('sh1'), 'Steamships burned coal', vo=1.2),                   # v2: no hold (it was mid-sentence, after "coal,")
     S(P2('ex_stepping_stones'), None),
     S(P2('ex_spheres'), None),
     S(P2('term_sphere'), None),
     S(P2('desk_hay'), None)]),
 5: dict(tail=0.4, shots=[
     S(P2('ex_paris3'), None),                                          # v2 (Dec 3): no lower third, fitted at 1.0x
     S(DC('decl_mark1'), ('end', 'nobody asked the Filipinos'), free=True, speed=1.3),
     S(P2('desk_mckinley'), None),
     S(C45('mb1'), 'and that if America left', c0=14.38 - 1.3),
     S(C45('mb2'), 'German warships', vo=1.2),
     S(P2('desk_kipling'), None)]),
 6: dict(tail=0.4, shots=[
     S(C67('b1', '_r2'), '', c0=-1.0),
     S(C67('b2', '_r3'), 4.70, c0=3.70),
     S(P2('desk_league'), None),
     S(QC('principle'), None),
     S(QC('carnegie'), None),
     # v2 (A8): no Twain text card: the flag piece under the narration from the start of the line (the flag turns on
     # "proposed a new flag"), its last frame up to Gompers
     S(QC('twain_flag'), 'Mark Twain proposed', mode='cut', c0='st'),
     S(QC('gompers'), None),
     S(QC('tillman'), None),
     S(QC('open_letter'), None),
     S(C67('s1', '_r4'), 86.40, c0=85.40)]),                           # v5: the Senate rebuild (round 5 render, 276 f, same sync)
 7: dict(tail=1.5, shots=[                       # BREATH: the war starts
     # the mid-video subscribe reminder: its line over a pre-roll of S3 (S3's first frame holds), the button over it
     S(C67('s3', '_r5'), '', c0=-1.0,                                   # v5: r5 (roll call 0-163, tally 164-226, 2D gavel 227-304,
       # black from 276); the strike, clip frame 270 = 11.25 s, lands on the onset of "needed" (ch 7 10.26 s)
       pre=5.97, voice=SUB_MID, pre_overlay=BR('sub_button.mov'),
       note='sub_mid reminder over the S3 pre-roll'),
     S(C67('n1', '_r3'), 10.72, c0=8.32, pre=1.4, note='1.4 s gap: S4 black, TWO DAYS EARLIER, the lantern'),
     S(C67('n2', '_r4'), 17.22, c0=16.22),                              # v3: N2 r4 (walk fix)
     S(C67('n3', '_r2'), 19.56, c0=18.56),
     S(C67('n4', '_r3'), 21.50, c0=20.50),
     S(C67('n5', '_r3'), 22.72, c0=21.72)]),
 8: dict(tail=0.5, shots=[
     S(P2('desk_insurrection'), None),
     S(C8('a1'), 12.95, c0=11.95),
     # v5: comic_otis replaces desk_otis: its frame 0 where desk_otis started (ch 8 20.797), the FULL 4.686 s (hold 0.86 s
     # after "dead."), ambience from comic_otis_amb.wav (sfx_bed3)
     S(D2 + 'v2/comic_otis/comic_otis.mp4', 20.797, c0='st', nosnap=True, mode='hold', v2=True, breath=0.9),
     S(C8('a2'), 24.62, c0=23.62),
     S(QC('conley'), 28.70, slot=True, tvoice=['v01_conley']),                                # V1: the card from the slot (testimony: full)
     S(P2('ex_guerrilla'), None),
     S(TM('guerrilla'), None),                                          # B1's breath follows
     S(PV + 'ch8/ch8_bv_r3.mp4', 43.25, c0=36.94,                       # v3: bv r3 (walk fix; B1 = frames 0-189)
       pre=2.5, note='BREATH: B1 / B2 (one clip), 2.5 s before "The American answer"'),
     S(C8('b3'), 54.85, c0=53.85),
     S(QC('hearing'), 57.25, slot=True, tvoice=['v02_rawlins', 'v03_hughes', 'v04_rawlins', 'v05_hughes']),                               # V2-V5
     # v5: comic_watercure (20.33 s) replaces C1, C1b and the Riley card: one continuous piece on its own clock (pic='wc')
     # from where C1 started, through the Riley slot (the voice is still the v2 card's own take, laid as in v3/v4: the
     # comic's timing was built on it; the card's picture is not used, its sound once) and 0.67 s into desk_long_bow,
     # which now starts at its src 0.07
     # v6: the O'Brien beat (insert_lines.py put 9.45 s into ch08 at 57.75 s: "A corporal, Richard O'Brien ... December
     # 1899. [pause] His captain called the story false."): the qc_obrien card from its narration lead, its own take in
     # the slot (64.19 s), then it stays up under "His captain called the story false." on its own clock ('ob')
     S(QC('obrien'), 57.40, slot=True, tvoice=['v11_obrien'], slot_at=64.19, pic='ob'),
     S(WC, 'Some soldiers also', c0='st', mode='cut', pic='wc'),
     S(QC('riley'), 79.63, slot=True, tvoice=['v06_riley'], pic='wc'),             # v6: 70.18 + 9.45                       # V6 (sound only)
     S(P2('desk_long_bow'), None, cover_to=0.07, cover_pic='wc'),
     S(QC('mcdonald'), 91.91, slot=True, tvoice=['v07_mcdonald'])]),        # V7 at the chapter's end; v2 (A6): no C3, the card covers the voice
 9: dict(tail=2.5, shots=[                       # BREATH (v1 5.9 s: W4's door ran on to its logo frame)
     S(P2('ex_to_china'), None),
     S(P2('ex_north_china'), None),
     S(P2('desk_boxers'), None),
     S(P2('desk_cixi'), None),
     S(C9('w1'), 'For fifty-five days', c0=42.58),
     S(C9('w2'), 50.54, c0=49.54),
     S(P2('ex_eight_armies'), None),
     S(C9('w3'), 'The soldiers came to rescue', c0=59.20),
     S(P2('ex_indemnity'), None),
     S(P2('desk_doorstep'), None),
     S(C9('w4'), 87.60, c0=86.60, nosnap=True)]),                       # the door opens from T0; logo at its frame 192
 10: dict(tail=1.5, shots=[                      # BREATH: after Balangiga
     S(P2('desk_captured_taft'), None),
     S(P2('ex_samar_dive'), None),
     S(C10('arrive10'), ('end', 'island of Samar'), c0=14.50),         # gap 4: B1 from "Samar."
     S(C10('beach10'), 20.80, c0=19.80),
     S(C10('tents10'), 27.85, c0=26.85),
     S(C10('sweep10'), 35.90, c0=34.90),
     S(C10('breakfast10'), 42.00, c0=41.00),
     S(C10('forest10'), 54.50, c0=53.50),
     S(BLACK, 56.95, note='planned black (ch1011_edit)'),
     S(C10('after10'), 61.95, c0=60.95),
     S(C10('lower10'), 66.45, c0=65.45)]),
 11: dict(tail=0.0, shots=[
     S(P2('desk_smith_waller'), None),
     S(QC('waller'), 13.08, slot=True, tvoice=['v08_waller']),                                # V8
     S(P2('desk_howling'), None),
     S(P2('ex_batangas'), None),                                        # gap 2: the map first
     S(C10('line'), 'Bell ordered country', inp=1.0),                   # Z1 moved to 29.06, start of its move
     S(C10('pass'), 'by Christmas Day', c0=27.85),                      # Z2 in sync
     S(QC('bell'), 37.01, slot=True, tvoice=['v09_bell']),                                  # V9
     # v5: comic_zones replaces Z3 dusk: frame 0 where dusk started, the FULL 7.487 s (a 1.50 s pause after "spread.")
     S(D2 + 'v2/comic_zones/comic_zones.mp4', 'Inside the zones', c0='st', mode='hold', v2=True, breath=1.6),
     S(TM('reconcentration'), None),
     S(DC('decl_mark2'), ('end', 'to stop it'), free=True, speed=1.3),
     S(P2('ex_toll'), None)]),                                          # its own dip to black
 12: dict(tail=0.0, fade_in=0.5, shots=[
     S(DC('decl_he_has'), None),
     S(C12('door'), 12.30, c0=11.30),
     S(C12('lower'), 16.60, c0=15.60),
     S(P2('desk_liberty_bell'), None),
     S(P2('crack'), None),
     # v2 (A5): no decl_we_have parchment: straight to the burned Samar town, its silent lead-in 8.5 -> 3 s
     S(C12('samar12'), ('end', 'to their allies'), free=True, inp=1.0, length=3.0, note='BREATH: S1, the burned town (3 s)')]),
 13: dict(tail=0.0, shots=[
     S(P2('desk_over'), None),
     S(P2('desk_washington'), None),
     S(DC('decl_mark3'), ('end', 'chosen in Washington'), free=True, speed=1.3)]),
 14: dict(tail=0.0, fade_out=0.5, shots=[
     S(P2('desk_bells'), None, breath=2.0)]),                            # BREATH: chapter end
 15: dict(tail=0.3, shots=[
     # v6: the ch 15 opener (Balangiga 2018, evening), its 0.3 s head (frames 0-6) skipped. r1 now; the final v6 uses r2
     # (same 7.00 s and head): swap CH15_OPEN below
     S(CH15_OPEN, '', inp=0.3, note='ch 15 opener (Balangiga 2018, evening)'),
     S(P2('badges_return3'), None),
     S(P2('desk_closed_door'), None),
     S(QC('wu'), 35.71, slot=True, tvoice=['v10_wu']),                                    # V10
     S(DC('decl_answer'), None),
     S(DC('ledger3'), None),
     S(P2('desk_1946'), None),
     S(KW('k6_ch15'), 'In 1962', vo=0.3),
     S(P2('desk_taft_president'), None),
     S(P2('ex_to_caribbean'), None)]),
 16: dict(tail=0.0, shots=[
     S(BR('endscreen.mp4'), None, slot=True)]),                         # the full 20 s end screen
}

# alpha overlays: chapter -> [(file, chapter time it starts)]  (lay times from NOTES_2d.md and ownerC_overlays.log)
OVER = {
    1: [(TG('balangiga2018'), 0.40), (TG('balangiga1901'), 15.08)],
    3: [(OV('bubble_aguinaldo'), 17.06), (TG('hongkong'), 43.32), (TG('kawit'), 49.40), (TG('manila'), 65.28)],
    4: [(D2 + 'chunk_stepping/chunk_stepping.mov', 0.0)],
    6: [(TG('faneuil'), 0.38), (TG('senate'), 87.72), (OV('ov_two_thirds'), 89.22)],
    7: [(OV('cap_two_days'), 10.63), (TG('santa_mesa'), 10.76)],      # v5: no ov_tally (S3 r5 writes the totals itself)
    9: [(TG('peking'), 45.82)],
    10: [(OV('ov_borrinaga'), 35.86)],
    11: [(OV('bubble_bell'), 23.82), (TG('batangas'), 28.96), (OV('ov_christmas'), 30.72)],
    12: [(TG('allentown'), 12.42)],
    15: [(OV('ov_june12'), 72.18)],
}

# running order: chapters and brand beats ('break' = the logo snap, cut before its trailing black; trim = s off the head)
BRK = ('brand', BR('break.mp4'), 0.0, 1.17)
ORDER = [1, BRK, ('brand', BR('intro.mp4'), 0.55, None), ('brand', D2 + 'title/title.mp4', 0.0, None),
         2, BRK, 3, BRK, 4, BRK, 5, BRK, 6, BRK, 7, BRK,
         ('brand', D2 + 'content_note/content_note.mp4', 0.0, None), 8, BRK, 9, BRK, 10, BRK,
         11, 12, BRK, 13, BRK, 14, BRK, 15, 16]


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


def pcm(path, sr=SR, ch=2, start=0.0, length=None, hq=False):
    a = ['ffmpeg', '-loglevel', 'error', '-ss', f'{start:.3f}', '-i', path]
    if length:
        a += ['-t', f'{length:.3f}']
    if hq:                           # FINAL voice build: the 44.1 kHz narration / takes resampled with soxr (timing analysis keeps the default)
        a += ['-af', f'aresample={sr}:resampler=soxr:precision=28']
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
    if src.startswith(D2 + 'brand/') or '/title/' in src or '/content_note/' in src:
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
                st = float(at)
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
            nxt = shots[k + 1]['st'] if k + 1 < len(shots) else E
            st = s['st']
            L = clip_len(s['src'])
            if s.get('free'):
                ln = s.get('length') or (L - s.get('inp', 0.0))
                k = s.get('speed') or None
                if k:
                    ln = ln / k
                gaps_all.append((ch, st, ln, os.path.basename(s['src']) if s['kind'] != 'black' else 'black'))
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
                        cap = 0.0 if midsent else max(cap, 0.6)   # fitted pieces: hold their (<= 0.42 s) tail, no speed-up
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
                        gaps_all.append((ch, end, g, os.path.basename(s['src'])))
                        emit(s, clip_t(s, end), g, True, f'hold: the piece plays out (+{g:.2f} s, narration waits)')
            if s.get('hold_to') and L:
                rem = min(min(s['hold_to'], L) - clip_t(s, end), s.get('breath', HOLD_CAP))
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
        inp = ['-ss', f'{si:.3f}', '-i', hd(src)]
        vf += [f'setpts={k:.4f}*(PTS-STARTPTS)']
    elif s.get('speed'):
        inp = ['-ss', f'{max(si, 0):.3f}', '-i', hd(src)]
        vf += [f'setpts=(PTS-STARTPTS)/{s["speed"]:.4f}']
    elif si >= 0:
        inp = ['-ss', f'{si:.3f}', '-i', hd(src)]
    else:
        inp = ['-i', hd(src)]
        vf.append(f'tpad=start_mode=clone:start_duration={-si:.3f}')
    vf += [f'scale={W}:{H}:flags=bicubic', f'fps={FPS}', f'tpad=stop_mode=clone:stop_duration={d + 1:.3f}', 'format=yuv420p']
    if s.get('fade_in'):
        vf.append(f'fade=t=in:st=0:d={s["fade_in"]}')
    if s.get('fade_out'):
        vf.append(f'fade=t=out:st={max(0, d - s["fade_out"]):.3f}:d={s["fade_out"]}')
    return ['ffmpeg', '-y', '-loglevel', 'error', *inp, '-vf', ','.join(vf), '-frames:v', str(n), '-an', '-c:v', 'libx264',
            *SEG_Q, '-r', str(FPS), '-video_track_timescale', '12288', path]


def render_picture(segs):
    sd = OUT + 'segs/'
    os.makedirs(sd, exist_ok=True)
    jobs = []
    for i, s in enumerate(segs):
        cmd = seg_cmd(s, 'X')
        mt = '' if s['src'] in (BLACK,) or s['src'].startswith('SLATE:') else f'{os.path.getmtime(hd(s["src"])):.0f}'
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
                    '-c:v', 'libx264', *PIC_Q, '-r', str(FPS), OUT + 'picture_ov.mp4'], check=True)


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
        x = pcm(wav, start=a, length=(b - a) if b else None, hq=FINALMODE)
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
    if FINALMODE:                    # FINAL: 32-bit float, unclipped (mix3 reads this WAV, not the mp4's AAC)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-',
                        '-c:a', 'pcm_f32le', p], input=buf.astype('<f4').tobytes(), check=True)
        return p, len(runs)
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(buf, -1, 1) * 32767).astype('<i2').tobytes())
    return p, len(runs)


# ================================================================================================ outputs, checks
def fmt(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


def short(p):
    return hd(p).replace(PV, 'previews/').replace(D2, '2d/')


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
    L = [f'# Ep 3 "The Road to China": ' + ('FINAL cut (v7 at 1920x1080)' if FINALMODE else f'rough cut {VER}'), '',
         f'Built by `ep3/tools/draft_cut3.py`. Total **{fmt(total)}** ({total:.1f} s), {W}x{H}, {FPS} fps. Narration only '
         '(no music, no ambience; the 2D pieces\' own audio muted). Shot list: `' + os.path.basename(CSV) + '`.', '']
    if FINALMODE:
        L += ['The table, syncs and timings are v7\'s (the plan runs on the preview clips); every 3D shot\'s picture is its '
              '100 % re-render `<preview>_1080.mp4` (same frames, ep3/tools/finals3d.py), every 2D piece at its native '
              '1920x1080. The mixed master is `ep3_final_1080.mp4` (mix3.py, VER final).', '']
    L += [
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
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if cmd == 'clean':
        shutil.rmtree(OUT, ignore_errors=True)
        print('deleted', OUT)
        return
    segs, voice, extra, overlays, spans, warn, gaps, total = plan()
    missing = sorted({hd(s['src']) for s in segs if s['src'] != BLACK and not s['src'].startswith('SLATE:')
                      and not os.path.exists(hd(s['src']))} | {f for f, _ in overlays if not os.path.exists(f)})
    if missing and cmd == 'plan':
        print(f'(plan only: {len(missing)} picture files not there yet)')
        missing = []
    if missing:
        raise SystemExit('missing files:\n' + '\n'.join(missing))
    for nm, a, b in spans:
        print(f'{nm:>22}  {fmt(a)} - {fmt(b)}  {b - a:6.1f} s')
    print('total', fmt(total), f'({total:.1f} s); narration', f'{sum(words(c)[1] for c in CUT):.1f} s;',
          f'gaps {sum(g for _, _, g, _ in gaps):.1f} s; brand {sum(b - a for n, a, b in spans if not n.startswith("ch")):.1f} s')
    report = []
    json.dump({'ver': VER, 'total': total, 'spans': spans,
               'brand': [dict(src=g['src'], o0=g['o0'], o1=g['o1'], src_in=g['src_in'] or 0.0) for g in segs if g['kind'] == 'brand' and g.get('ch') is None],
               'chmaps': CHMAPS, 'extra_voice': [[f, t, ln, a0] for f, t, ln, a0 in extra],
               'voice_wav': OUT + 'voice.wav'}, open(TIMELINE, 'w'), indent=1)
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
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '320k' if FINALMODE else '160k', '-ar', str(SR), '-t', f'{total:.3f}',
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
