"""compare every <preview>_1080.mp4 with its preview frame by frame (both at 240x135 grey): mean |diff| per frame,
reports the worst frame and any frame-offset suspicion (a shifted clip matches its neighbour frame better)"""
import sys, subprocess, numpy as np
sys.argv = sys.argv[:1] + sys.argv[1:]
import finals3d as F
def dec(p):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-vf', 'scale=240:136,format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 136, 240).astype(np.float32)
names = sys.argv[1:] or [j['name'] for j in F.JOBS]
for n in names:
    j = F.BYNAME[n]
    if not F.verified(j):
        continue
    a, b = dec(F.PREV + '/' + j['preview']), dec(F.out_path(j))
    d = np.abs(a - b).mean((1, 2))
    sh = np.abs(a[1:] - b[:-1]).mean((1, 2))
    print(f'{n:22s} frames {len(a)}/{len(b)} mean diff {d.mean():5.2f} worst {d.max():5.2f} @f{int(d.argmax())}  (vs shifted-by-1 {sh.mean():5.2f})', flush=True)
