"""Ep 3 final: re-render every 3D clip the v7 cut uses at 100 % (1920x1080), same scene switches / env / frame ranges as
the preview it replaces, then encode <preview>_1080.mp4 next to the preview (H.264 crf 15, yuv420p, 24 fps) and
ffprobe-check it against the preview's frame count. One Blender at a time; one clip's frames on disk at a time.

  python -X utf8 finals3d.py list                 the jobs, preview frame counts, done / to do
  python -X utf8 finals3d.py spot [job ...]       render one mid frame per job (kept in the job's frame folder, so the
                                                  full render reuses it) and copy it to finals/spot/<job>.png
  python -X utf8 finals3d.py full [job ...]       render + encode + verify + delete frames; skips jobs whose _1080.mp4
                                                  already verifies (resume); progress in finals/render_log.md

Frames: C:/15minhistory_renders/ep3/finals/frames/<job>/ (deleted once the mp4 checks out). Never D:, never git.
"""
import os, sys, subprocess, shutil, time, json, glob, datetime

REPO = 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep3-plan-068eb9'
BL = 'C:/Users/ellis/Downloads/blender-4.1.1-windows-x64/blender-4.1.1-windows-x64/blender.exe'
RND = 'C:/15minhistory_renders/ep3'
PREV = RND + '/previews'
FIN = RND + '/finals'
FRAMES = FIN + '/frames'
SPOT = FIN + '/spot'
LOG = FIN + '/render_log.md'
TOOLS = os.path.dirname(os.path.abspath(__file__))
for p_ in (RND, FIN):
    assert not p_.upper().startswith('D:')

UTF8, HOOK, LV2 = 'render/utf8.py', 'render/cards_hook.py', 'ep3/blender/look_v2.py'
B = 'ep3/blender/'


def seg(sub, a, b, frames_env=False, **env):
    """one Blender run: frames a..b (inclusive) land in <job>/<sub>/NNNN.png"""
    return dict(sub=sub, a=a, b=b, frames_env=frames_env, env=env)


def J(name, preview, script, env, segs, look=True, post=None, order=None, spot=None):
    return dict(name=name, preview=preview, script=script, env=env, segs=segs, look=look, post=post, order=order, spot=spot)


CO = dict(CARDS='1')                                   # cold open r5 (Nov 30): no look v2, 32 samples (scene default)
KW = dict(CARDS='1', SAMPLES='32')                     # kawit (Nov 30): no look v2, 32 samples
LV = dict(LOOK_V2='all', CARDS='1')
C10 = dict(CH10='1', CARDS='1', LOOK_V2='all')
A12 = 'cardlight,levels,rim,grade'

JOBS = [
    # ---- cold open (balangiga.py, r5) ----
    J('bell2018', 'coldopen/bell2018_r5.mp4', B + 'balangiga.py', dict(CO, ERA='2018', CAM='bell2018'),
      [seg('2018_bell2018', 0, 137)], look=False),
    J('crowd2018', 'coldopen/crowd2018_r5.mp4', B + 'balangiga.py', dict(CO, ERA='2018', CAM='crowd2018'),
      [seg('2018_crowd2018', 0, 124)], look=False),
    J('slip_2018', 'coldopen/slip_2018_r5.mp4', B + 'balangiga.py', dict(CO, ERA='2018', CAM='slip'),
      [seg('2018_slip', 0, 71)], look=False),
    J('slip_1901', 'coldopen/slip_1901_r5.mp4', B + 'balangiga.py', dict(CO, ERA='1901', CAM='slip'),
      [seg('1901_slip', 72, 249)], look=False),
    J('breakfast', 'coldopen/breakfast_r5.mp4', B + 'balangiga.py', dict(CO, ERA='1901', CAM='breakfast'),
      [seg('1901_breakfast', 0, 148)], look=False),
    J('belfry_empty', 'coldopen/belfry_empty_r5.mp4', B + 'balangiga.py', dict(CO, ERA='1901_empty', CAM='belfry_empty'),
      [seg('1901_empty_belfry_empty', 24, 263)], look=False),
    # ---- Kawit (kawit.py) ----
    J('kawit_k0', 'kawit/kawit_k0.mp4', B + 'kawit.py', dict(KW, CAM='k0'), [seg('k0', 0, 119)], look=False),
    J('kawit_k1', 'kawit/kawit_k1.mp4', B + 'kawit.py', dict(KW, CAM='k1'), [seg('k1', 0, 162)], look=False),
    J('kawit_k2', 'kawit/kawit_k2.mp4', B + 'kawit.py', dict(KW, CAM='k2'), [seg('k2', 0, 195)], look=False),
    J('kawit_k4', 'kawit/kawit_k4.mp4', B + 'kawit.py', dict(KW, CAM='k4'), [seg('k4', 0, 194)], look=False),
    J('kawit_k6_ch15', 'kawit/kawit_k6_ch15.mp4', B + 'kawit.py', dict(KW, CAM='k6'),
      [seg('k6', 24, 313, frames_env=True)], look=False),
    # ---- ch 3 (ch3.py, r2: look v2, 24 samples) ----
] + [J(f'ch3_{c}', f'ch3/ch3_{c}_r2.mp4', B + 'ch3.py', dict(LV, CAM=c, SAMPLES='24'), [seg(c, 0, n - 1)])
     for c, n in (('hk1', 136), ('m1', 251), ('m2', 367), ('m3', 189), ('m4', 130), ('m5', 209))] + [
    # ---- ch 4-5 (ch45.py) ----
    J('ch45_cs1', 'ch45/ch45_cs1_r2.mp4', B + 'ch45.py', dict(LV, CAM='cs1', SAMPLES='24'), [seg('cs1', 0, 155)]),
    J('ch45_cs2', 'ch45/ch45_cs2_r3.mp4', B + 'ch45.py', dict(LV, CAM='cs2', SAMPLES='48'), [seg('cs2', 0, 172)]),
    J('ch45_sh1', 'ch45/ch45_sh1.mp4', B + 'ch45.py', dict(CARDS='1', CAM='sh1', SAMPLES='48'), [seg('sh1', 0, 150)], look=False),
    J('ch45_mb1', 'ch45/ch45_mb1.mp4', B + 'ch45.py', dict(CARDS='1', CAM='mb1', SAMPLES='24'), [seg('mb1', 0, 242)], look=False),
    J('ch45_mb2', 'ch45/ch45_mb2.mp4', B + 'ch45.py', dict(CARDS='1', CAM='mb2', SAMPLES='24'), [seg('mb2', 0, 173)], look=False),
    # ---- ch 6-7 (ch67.py, look v2) ----
    J('ch67_b1', 'ch67/ch67_b1_r2.mp4', B + 'ch67.py', dict(LV, CAM='b1', SAMPLES='24'), [seg('b1', 0, 160)]),
    J('ch67_b2', 'ch67/ch67_b2_r3.mp4', B + 'ch67.py', dict(LV, CAM='b2', SAMPLES='128'), [seg('b2', 0, 193)]),
    J('ch67_s1', 'ch67/ch67_s1_r4.mp4', B + 'ch67.py', dict(LV, CAM='s1', SAMPLES='24'), [seg('s1', 0, 275)]),
    J('ch67_s3', 'ch67/ch67_s3_r5.mp4', B + 'ch67.py', dict(LV, SAMPLES='24'),
      [seg('s3', 0, 163, frames_env=True, CAM='s3'), seg('s4a', 164, 226, frames_env=True, CAM='s4a')],
      post='gavel', order=[('s3', 0, 163), ('s4a', 164, 226), ('s4b', 227, 304)], spot=('s3', 80)),
    J('ch67_n1', 'ch67/ch67_n1_r3.mp4', B + 'ch67.py', dict(LV, CAM='n1', SAMPLES='24'), [seg('n1', 0, 237)]),
    J('ch67_n2', 'ch67/ch67_n2_r4.mp4', B + 'ch67.py', dict(LV, CAM='n2', SAMPLES='24'), [seg('n2', 0, 103)]),
    J('ch67_n3', 'ch67/ch67_n3_r2.mp4', B + 'ch67.py', dict(LV, CAM='n3', SAMPLES='24'), [seg('n3', 0, 94)]),
    J('ch67_n4', 'ch67/ch67_n4_r3.mp4', B + 'ch67.py', dict(LV, CAM='n4', SAMPLES='24'), [seg('n4', 0, 76)]),
    J('ch67_n5', 'ch67/ch67_n5_r3.mp4', B + 'ch67.py', dict(LV, CAM='n5', SAMPLES='24'), [seg('n5', 0, 294)]),
    # ---- ch 8 ----
    J('ch8_a1', 'ch8/ch8_a1_r2.mp4', B + 'ch8_trench.py', dict(LV, CAM='a1', SAMPLES='24'), [seg('a1', 0, 261)]),
    J('ch8_a2', 'ch8/ch8_a2_r2.mp4', B + 'ch8_trench.py', dict(LV, CAM='a2', SAMPLES='24'), [seg('a2', 0, 299)]),
    J('ch8_bv', 'ch8/ch8_bv_r3.mp4', B + 'ph_town3.py', dict(LV, WAR='0', CH8V='1', VOLCANO='0', CAM='ch8v', SAMPLES='24'),
      [seg('bv', 0, 216, FLEE='1', LOOK='morning', F0='0', F1='216', MOVEDIR='bv'),
       seg('bv2', 180, 540, BURNED='1', LOOK='ash', F0='180', F1='540', MOVEDIR='bv2')],
      post='flash', order=[('bv', 0, 189), ('flash', 0, 3), ('bv2', 194, 540)], spot=('bv2', 330)),
    # ---- ch 9 (ch9_wall.py, look v2; preview 16 samples) ----
] + [J(f'ch9_{c}', f'ch9/ch9_{c}_r2.mp4', B + 'ch9_wall.py', dict(LV, CAM=c, SAMPLES='24'), [seg(c, 0, n - 1)])
     for c, n in (('w1', 215), ('w2', 138), ('w3', 187), ('w4', 240))] + [
    # ---- ch 10-11 (balangiga.py CH10 / batangas.py; run10.sh envs) ----
    J('ch1011_arrive10', 'ch1011/ch1011_arrive10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901', LOOK='hot', CAM='arrive10'), [seg('arrive10', 0, 174)]),
    J('ch1011_beach10', 'ch1011/ch1011_beach10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901', LOOK='hot', CAM='beach10'), [seg('beach10', 0, 216)]),
    J('ch1011_tents10', 'ch1011/ch1011_tents10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901', LOOK='hot', CAM='tents10'), [seg('tents10', 0, 240)]),
    J('ch1011_sweep10', 'ch1011/ch1011_sweep10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901', LOOK='hot', CAM='sweep10'), [seg('sweep10', 0, 193)]),
    J('ch1011_breakfast10', 'ch1011/ch1011_breakfast10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901', LOOK='dawn', CAM='breakfast10'), [seg('breakfast10', 0, 347)]),
    J('ch1011_forest10', 'ch1011/ch1011_forest10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901', LOOK='dawn', CAM='forest10'), [seg('forest10', 0, 106)]),
    J('ch1011_after10', 'ch1011/ch1011_after10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901_empty', LOOK='grey', CAM='after10'), [seg('after10', 0, 155)]),
    J('ch1011_lower10', 'ch1011/ch1011_lower10_r2.mp4', B + 'balangiga.py', dict(C10, ERA='1901_empty', LOOK='grey', VOLD='0.004', SHAFTD='0.05', CAM='lower10'), [seg('lower10', 0, 197)]),
    J('ch1011_line', 'ch1011/ch1011_line_r2.mp4', B + 'batangas.py', dict(C10, CAM='line', SAMPLES='24'), [seg('line', 0, 238)]),
    J('ch1011_pass', 'ch1011/ch1011_pass_r2.mp4', B + 'batangas.py', dict(C10, CAM='pass', SAMPLES='24'), [seg('pass', 0, 250)]),
    # ---- ch 12 (allentown.py; scene-built cards, interior look switches) ----
    J('ch12_door', 'ch12/ch12_door_r2.mp4', B + 'allentown.py', dict(LOOK_V2=A12, CAM='door'), [seg('door', 0, 150)]),
    J('ch12_lower', 'ch12/ch12_lower_r2.mp4', B + 'allentown.py', dict(LOOK_V2=A12 + ',fgdark', CAM='lower'), [seg('lower', 0, 175)]),
    J('ch12_samar12', 'ch12/ch12_samar12_r2.mp4', B + 'allentown.py', dict(LOOK_V2=A12, CAM='samar12'), [seg('samar12', 0, 227)]),
    # ---- ch 15 opener (balangiga.py CH15, r3; 2-frame card cross-fade -> 48) ----
    J('ch15_open', 'ch15/ch15_open_r3.mp4', B + 'balangiga.py',
      dict(CH15='1', ERA='2018', CAM='ch15', LOOK='evening', CARDS='1', LOOK_V2='all', SAMPLES='48'), [seg('2018_ch15', 0, 167)]),
]
BYNAME = {j['name']: j for j in JOBS}


def out_path(j):
    p = os.path.join(PREV, j['preview']).replace('\\', '/')
    return p[:-4] + '_1080.mp4'


def probe(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                        'stream=width,height,r_frame_rate,nb_read_packets,pix_fmt', '-of', 'json', path],
                       capture_output=True, text=True)
    try:
        s = json.loads(r.stdout)['streams'][0]
        return int(s['width']), int(s['height']), s['r_frame_rate'], int(s['nb_read_packets']), s.get('pix_fmt')
    except Exception:
        return None


def nframes(j):
    if j['order']:
        return sum(b - a + 1 for _, a, b in j['order'])
    return sum(s['b'] - s['a'] + 1 for s in j['segs'])


def verified(j):
    p = out_path(j)
    if not os.path.exists(p):
        return False
    pr, pv = probe(p), probe(os.path.join(PREV, j['preview']))
    return bool(pr and pv and pr[0] == 1920 and pr[1] == 1080 and pr[2] == '24/1' and pr[3] == pv[3] and pr[4] == 'yuv420p')


def log(line):
    new = not os.path.exists(LOG)
    with open(LOG, 'a', encoding='utf-8') as fh:
        if new:
            fh.write('# Ep 3 final 3D renders (1920x1080)\n\nTool: `ep3/tools/finals3d.py` (style repo). Re-run '
                     '`python -X utf8 finals3d.py full` to resume: a job whose `_1080.mp4` verifies is skipped.\n\n'
                     '| when | job | frames | samples | time | status |\n|---|---|---|---|---|---|\n')
        fh.write(line + '\n')


def blender_busy():
    r = subprocess.run(['tasklist'], capture_output=True, text=True)
    return 'blender' in r.stdout.lower()


def wait_free():
    while blender_busy():
        time.sleep(30)


def run_blender(j, s, outdir, frames=None, logname='log'):
    wait_free()
    env = dict(os.environ)
    for k in ('FORCE', 'FRAMES', 'FRAME', 'STEP', 'SCALE_PCT', 'NOMB'):
        env.pop(k, None)
    env.update(j['env'])
    env.update(s['env'])
    env['MODE'] = 'move'
    if frames is not None:
        env['FRAMES'] = ','.join(str(f) for f in frames)
    elif s['frames_env']:
        env['FRAMES'] = ','.join(str(f) for f in range(s['a'], s['b'] + 1))
    py = ['--python', UTF8] + (['--python', LV2] if j['look'] else []) + ['--python', HOOK, '--python', j['script']]
    cmd = [BL, '-b'] + py + ['--', outdir, '100', 'move']
    os.makedirs(outdir, exist_ok=True)
    lp = os.path.join(outdir, f'{logname}_{s["sub"]}.txt')
    t0 = time.time()
    with open(lp, 'w', encoding='utf-8', errors='replace') as fh:
        rc = subprocess.run(cmd, cwd=REPO, env=env, stdout=fh, stderr=subprocess.STDOUT).returncode
    return rc, time.time() - t0, lp


def frame_file(jd, sub, f):
    return os.path.join(jd, sub, f'{f:04d}.png')


def spot(names):
    os.makedirs(SPOT, exist_ok=True)
    for j in [BYNAME[n] for n in names] if names else JOBS:
        if verified(j):
            continue
        if j['spot']:
            sub, f = j['spot']
        else:
            s0 = max(j['segs'], key=lambda s: s['b'] - s['a'])
            sub, f = s0['sub'], (s0['a'] + s0['b']) // 2
        s = next(x for x in j['segs'] if x['sub'] == sub)
        jd = os.path.join(FRAMES, j['name'])
        dst = os.path.join(SPOT, f'{j["name"]}_f{f:04d}.png')
        if os.path.exists(dst):
            continue
        rc, dt, lp = run_blender(j, s, jd, frames=[f], logname='spot')
        src = frame_file(jd, sub, f)
        ok = rc == 0 and os.path.exists(src)
        if ok:
            shutil.copyfile(src, dst)
        print(f'spot {j["name"]} f{f} rc {rc} {dt:.0f} s {"OK" if ok else "FAILED (" + lp + ")"}', flush=True)
        with open(os.path.join(SPOT, 'spot_times.txt'), 'a') as fh:
            fh.write(f'{j["name"]} f{f} {dt:.1f} s rc {rc}\n')


def flash(jd):
    """ch 8: the 4-frame warm-white flash-dissolve at BV 192 (animatic_ch8.py flash_frames, same maths)"""
    from PIL import Image, ImageEnhance
    d = os.path.join(jd, 'flash')
    os.makedirs(d, exist_ok=True)
    c, n = 192, 4
    for i in range(n):
        f = c - 2 + i
        a = Image.open(frame_file(jd, 'bv', f)).convert('RGB')
        b = Image.open(frame_file(jd, 'bv2', f)).convert('RGB')
        u = (i + 0.5) / n
        m = Image.blend(a, b, u)
        m = ImageEnhance.Brightness(m).enhance(1.0 + 0.55 * (1 - abs(2 * u - 1)))
        m.save(os.path.join(d, f'{i:04d}.png'))


PLATE_DIR = RND + '/work/ch67_r6/plate_final'


def gavel_plate():
    """the S4b plate (senate_r5 GAVEL2D=1, round 6 camera), one still at 1920x1080, 48 samples (r6: 24)"""
    p = PLATE_DIR + '/ch67_s4b_f250.png'
    if os.path.exists(p):
        return True
    j = dict(BYNAME['ch67_s3'])
    j = dict(j, env=dict(LV, GAVEL2D='1', S4BA='0.86,5.77,2.19', S4BB='0.86,5.77,2.19', S4BAA='0.40,5.795,2.19',
                         S4BBA='0.40,5.795,2.19', CAM='s4b', FRAME='250', SAMPLES='48'))
    wait_free()
    env = dict(os.environ)
    for k in ('FORCE', 'FRAMES', 'STEP', 'SCALE_PCT', 'NOMB'):
        env.pop(k, None)
    env.update(j['env'])
    env['MODE'] = 'still'
    os.makedirs(PLATE_DIR, exist_ok=True)
    cmd = [BL, '-b', '--python', UTF8, '--python', LV2, '--python', HOOK, '--python', j['script'], '--', PLATE_DIR, '100', 'still']
    with open(PLATE_DIR + '/log.txt', 'w', encoding='utf-8', errors='replace') as fh:
        subprocess.run(cmd, cwd=REPO, env=env, stdout=fh, stderr=subprocess.STDOUT)
    return os.path.exists(p)


def gavel(jd):
    """ch67 S4b: the 2D gavel composite (gavel2d.py) written as 1920x1080 frames 227-304 into <jd>/s4b"""
    if not gavel_plate():
        return False
    env = dict(os.environ, GAVEL_FINAL_DIR=os.path.join(jd, 's4b'),
               GAVEL_PLATE=PLATE_DIR + '/ch67_s4b_f250.png')
    r = subprocess.run([sys.executable, '-X', 'utf8', os.path.join(TOOLS, 'gavel2d.py'), '--final'], env=env,
                       capture_output=True, text=True)
    print(r.stdout[-2000:], r.stderr[-2000:], flush=True)
    return r.returncode == 0


def encode(j, jd):
    order = j['order'] or [(s['sub'], s['a'], s['b']) for s in j['segs']]
    seq = os.path.join(jd, '_seq')
    shutil.rmtree(seq, ignore_errors=True)
    os.makedirs(seq)
    k = 0
    for sub, a, b in order:
        for f in range(a, b + 1):
            src = frame_file(jd, sub, f)
            if not os.path.exists(src):
                raise RuntimeError(f'missing {src}')
            os.link(src, os.path.join(seq, f'{k:05d}.png'))
            k += 1
    out = out_path(j)
    tmp = out[:-4] + '_tmp.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '24', '-i', os.path.join(seq, '%05d.png'),
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '15', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
                    '-r', '24', '-movflags', '+faststart', tmp], check=True)
    os.replace(tmp, out)
    shutil.rmtree(seq, ignore_errors=True)
    return k


def samples(j):
    return j['env'].get('SAMPLES', '32')


def full(names):
    for j in [BYNAME[n] for n in names] if names else JOBS:
        if verified(j):
            print('done', j['name'], flush=True)
            continue
        jd = os.path.join(FRAMES, j['name'])
        t0 = time.time()
        bad = None
        for s in j['segs']:
            missing = [f for f in range(s['a'], s['b'] + 1) if not os.path.exists(frame_file(jd, s['sub'], f))]
            if not missing:
                continue
            for attempt in range(3):                       # a GPU driver hiccup: the scene resumes from the last frame
                rc, dt, lp = run_blender(j, s, jd)
                missing = [f for f in range(s['a'], s['b'] + 1) if not os.path.exists(frame_file(jd, s['sub'], f))]
                if not missing:
                    break
                print(f'{j["name"]} {s["sub"]}: rc {rc}, {len(missing)} frames missing (attempt {attempt + 1}) {lp}', flush=True)
            if missing:
                bad = f'{s["sub"]}: {len(missing)} frames missing, see {lp}'
                break
        if not bad and j['post'] == 'flash':
            flash(jd)
        if not bad and j['post'] == 'gavel' and not gavel(jd):
            bad = 'gavel2d --final failed'
        when = datetime.datetime.now().strftime('%m-%d %H:%M')
        if bad:
            log(f'| {when} | {j["name"]} | {nframes(j)} | {samples(j)} | {(time.time() - t0) / 60:.1f} min | FAILED: {bad} |')
            print('FAILED', j['name'], bad, flush=True)
            continue
        k = encode(j, jd)
        ok = verified(j)
        pr = probe(out_path(j))
        status = f'OK {os.path.basename(out_path(j))} {pr[0]}x{pr[1]} {pr[3]} f' if ok else f'VERIFY FAILED {pr}'
        log(f'| {when} | {j["name"]} | {k} | {samples(j)} | {(time.time() - t0) / 60:.1f} min | {status} |')
        print(j['name'], status, f'{(time.time() - t0) / 60:.1f} min', flush=True)
        if ok:
            shutil.rmtree(jd, ignore_errors=True)


def listing():
    tot = 0
    for j in JOBS:
        pv = probe(os.path.join(PREV, j['preview']))
        n = nframes(j)
        tot += n
        print(f'{j["name"]:22s} {n:4d} f (preview {pv[3] if pv else "?"}{"" if pv and pv[3] == n else " MISMATCH"}) '
              f'samples {samples(j):>2s} {"done" if verified(j) else ""}')
    print(len(JOBS), 'jobs', tot, 'frames')


if __name__ == '__main__':
    cmd, names = (sys.argv[1] if len(sys.argv) > 1 else 'list'), sys.argv[2:]
    {'list': lambda n: listing(), 'spot': spot, 'full': full}[cmd](names)
