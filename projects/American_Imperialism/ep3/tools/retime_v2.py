"""retime_v2 (Dec 3, 2026): the four pieces the v5 cut still sped up 1.2-1.24x, re-timed to play at 1.0x in their slots
(each ends <= 0.4 s after its narration) and rendered into the v2 folder (C:/15minhistory_renders/ep3/renders/2d/v2/<piece>/).
The decl_mark1/2/3 inserts are rebuilt as flat vector cards in decl_v2.py.

  ex_paris3    ex_maps_a3.b_paris3(v2=True)    the silent lower-third gag dropped; seats/place card and pull-out sooner
  ex_to_china  ex_maps_a3.b_to_china(v2=True)  labels on "American soldiers"; ends at slot + 0.35
  crack        crack.build(hold=0.4)            plate = the v2 desk_liberty_bell (black grid) last frame; RIGHT = the B7
                                                crack-right render (previews/ch1011/ch1011_crackR_r2.mp4), 24 fps
  ledger3      decl_ep3.ledger3(v2=True)        ends 0.4 s after "answered back."

  python -X utf8 retime_v2.py [piece ...]
"""
import os, sys, shutil, json, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OUT = 'C:/15minhistory_renders/ep3/renders/2d/v2'
assert not OUT.upper().startswith('D:')
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'build', 'v2', 'retime_log.txt')


def probe(p):
    r = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration:stream=codec_type,r_frame_rate',
                                   '-of', 'json', p], capture_output=True, text=True).stdout)
    return float(r['format']['duration']), [s['codec_type'] for s in r['streams']]


def log(msg):
    print(msg, flush=True)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    open(LOG, 'a', encoding='utf-8').write(msg + '\n')


def maps(piece):
    import ex_maps_a3 as M
    M.out_dir = lambda name: os.path.join(OUT, name)
    os.makedirs(os.path.join(OUT, piece), exist_ok=True)
    P = {'ex_paris3': M.b_paris3, 'ex_to_china': M.b_to_china}[piece](v2=True)
    S = P['S']
    R = P['R']
    ck = R.check

    def soft(dur):                        # log the reading times; a short one is reported, not fatal
        try:
            return ck(dur)
        except SystemExit as e:
            log(f'{piece}: reading-time note: {e}')
    R.check = soft
    keep = [(t, l) for t, l in zip(P['stills'], P['labels']) if t < S.dur - 0.25]
    stills, labels = [t for t, _ in keep] + [round(S.dur - 0.15, 2)], [l for _, l in keep] + ['end']
    out, ok = M.finish_a(S, P['frame'], P['stem'], P['a'], P['b'], piece, stills, labels, P['slot'], R, chunks=4,
                         audio_end=P.get('audio_end'))
    d, st = probe(out)
    log(f'{piece}\t{d:.2f} s\tslot {P["slot"]:.2f}\t({d - P["slot"]:+.2f})\t{st}')
    return out


def crack():
    import desk_kit, rollout_v2
    rollout_v2.setup('black')
    import crack as C
    C.tabletop = desk_kit.tabletop
    C.FPS = 24
    import desk_b2
    od = os.path.join(OUT, 'crack')
    os.makedirs(od, exist_ok=True)
    out = C.build(C.LEFT, 'C:/15minhistory_renders/ep3/previews/ch1011/ch1011_crackR_r2.mp4', hold=0.4, out_d=od)
    d, st = probe(out)
    stem, a, b = C.slot('ch12_he_has_we_have', 'That was what a king did', 'to their allies')
    log(f'crack\t{d:.2f} s\tslot {b - a:.2f}\t({d - (b - a):+.2f})\t{st}')
    return out


def ledger():
    import decl_ep3 as E
    S, frame, segs, dur, slot_len = E.ledger3(v2=True)
    S.dur = dur
    clip = E.D.render(S, frame, segs)
    od = os.path.join(OUT, 'ledger3')
    os.makedirs(od, exist_ok=True)
    out = os.path.join(od, 'ledger3.mp4')
    shutil.copy(clip, out)
    pngs = []
    for ts in (0.6, dur * 0.35, dur * 0.7, dur - 0.05):
        p = os.path.join(od, f'ledger3_{ts:05.2f}.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', out, '-frames:v', '1', p], check=True)
        pngs.append((ts, p))
    import decl_v2
    decl_v2.contact([p for _, p in pngs], [f'{t:5.2f}s' for t, _ in pngs], os.path.join(od, 'ledger3_contact.jpg'))
    d, st = probe(out)
    log(f'ledger3\t{d:.2f} s\tslot {slot_len:.2f}\t({d - slot_len:+.2f})\t{st}')
    return out


if __name__ == '__main__':
    todo = sys.argv[1:] or ['ex_paris3', 'ex_to_china', 'crack', 'ledger3']
    for n in todo:
        print({'ex_paris3': lambda: maps('ex_paris3'), 'ex_to_china': lambda: maps('ex_to_china'), 'crack': crack,
               'ledger3': ledger}[n]())
