"""Roll-out v2: #76 badges_return3 on the act III teal grid (ex_badges3 run as is, patched at run time).

The dark vector desk -> teal grid paper (pv2_grid), the teal hand -> cream (teal on teal would vanish), the end hold
fitted to the slot (+0.3 s), then re-encoded at 24 fps into C:/15minhistory_renders/ep3/renders/2d/v2/badges_return3/.
  python -X utf8 badges_v2.py
"""
import os, sys, shutil, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ex_badges3 as B
import pv2_grid

OUT = 'C:/15minhistory_renders/ep3/renders/2d/v2/badges_return3'
os.makedirs(OUT, exist_ok=True)
_stage3 = B.stage3


def stage3(name, dur, **k):
    S = _stage3(name, dur, bg=False)
    p = pv2_grid.grid_png('teal', 1920, 1080, 48)
    shutil.copy(p, os.path.join(S.dir, 'grid_teal.png'))
    S.world.insert(0, '<image href="grid_teal.png" width="1920" height="1080"/>')
    return S


B.stage3 = stage3
B.TE = '#F4EFE6'
B.read_time = lambda *a, **k: 0.0
B.out_dir = lambda name: OUT

if __name__ == '__main__':
    B.build()
    src = os.path.join(OUT, 'badges_return3.mp4')
    tmp = os.path.join(OUT, '_24.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vf', 'fps=24', '-c:v', 'libx264', '-crf', '18', '-pix_fmt', 'yuv420p',
                    '-c:a', 'copy', tmp], check=True)
    os.replace(tmp, src)
    print('24 fps ->', src)
