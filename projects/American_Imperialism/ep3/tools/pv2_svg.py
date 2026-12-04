"""Pilot v2 (Dec 2, 2026): a small SVG stage for the flat 2D pieces at 24 fps (qcard2, portraits).

Same machinery as the series' vector kit (Hawaii_Samples/tools/anim_render.mjs, used as is): base.html holds the static
parts (field, pictures, filters), frames.ndjson sets per frame the innerHTML of dynamic groups ('h'), transforms ('t')
and opacities ('o'); Playwright Chromium screenshots each frame. Then ffmpeg encodes at 24 fps with a light grain and
(optionally) the chapter narration under it.

  S = Stage('qc2_carnegie', dur)            # builds in ep3/build/pilot_v2/<name>/
  S.static.append('<image .../>'); S.defs.append('<filter .../>'); S.dyn('TXT')   # a dynamic group id
  S.write(lambda t: {'h': {'TXT': svg}, 't': {...}, 'o': {...}})
  S.render(out_mp4, audio=(wav, a, b) or None, chunks=3)
"""
import os, sys, json, shutil, subprocess, pathlib
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
HS = os.path.abspath(os.path.join(EP3, '..', '..', 'Hawaii_Samples'))
KIT = os.path.join(HS, 'tools')
FONTDIR = os.path.join(HS, 'fonts')
BUILD = os.path.join(EP3, 'build', 'pilot_v2')
OUT = 'C:/15minhistory_renders/ep3/renders/2d/pilot_v2'
W, H, FPS = 1920, 1080, 24
FONTS = {'Inter8': 'Inter-800-full.ttf', 'Inter': 'Inter-600-full.ttf', 'Plex': 'IBMPlexMono-full.ttf',
         'Abril': 'AbrilFatface-full.ttf', 'Pen': 'NanumPenScript-full.ttf', 'Playfair': 'PlayfairDisplay-900-full.ttf'}


def no_d(p):
    q = str(p).replace('\\', '/').lower()
    if q.startswith('d:') or q.startswith('/d/'):
        raise SystemExit(f'refusing to write to D: ({p})')
    return p


class Stage:
    def __init__(self, name, dur, bg='#111'):
        self.name, self.dur, self.bg = name, dur, bg
        self.dir = no_d(os.path.join(BUILD, name))
        os.makedirs(self.dir, exist_ok=True)
        self.defs, self.static, self.n = [], [], 0

    def img(self, path):
        """copy a picture into the build folder, return its href"""
        self.n += 1
        dst = f'i{self.n}{os.path.splitext(path)[1]}'
        shutil.copy(path, os.path.join(self.dir, dst))
        return dst

    def dyn(self, gid, extra=''):
        self.static.append(f'<g id="{gid}" {extra}></g>')

    def write(self, frame_fn):
        faces = ''.join(f"@font-face{{font-family:'{k}';src:url('{pathlib.Path(FONTDIR, v).as_uri()}')}}" for k, v in FONTS.items())
        html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{faces}html,body{{margin:0;background:{self.bg}}}'
                f'svg{{display:block}}</style></head><body><svg id="stage" xmlns="http://www.w3.org/2000/svg" width="{W}" '
                f'height="{H}" viewBox="0 0 {W} {H}"><defs>{"".join(self.defs)}</defs><g id="CAM">{"".join(self.static)}</g>'
                f'</svg>'
                # warm the fonts so the first frames use them
                + ''.join(f'<span style="font-family:{k};position:absolute;left:-999px">Aa1</span>' for k in FONTS)
                + '</body></html>')
        open(os.path.join(self.dir, 'base.html'), 'w', encoding='utf-8').write(html)
        self.nf = int(round(self.dur * FPS))
        with open(os.path.join(self.dir, 'frames.ndjson'), 'w') as fh:
            for f in range(self.nf):
                fh.write(json.dumps(frame_fn(f / FPS)) + '\n')

    def frames(self, chunks=3):
        fdir = os.path.join(self.dir, 'f')
        shutil.rmtree(fdir, ignore_errors=True)
        n = self.nf
        k = max(1, chunks)
        rng = [(i * n // k, (i + 1) * n // k - 1) for i in range(k)]

        def go(r):
            p = subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), self.dir, str(r[0]), str(r[1])],
                               capture_output=True, text=True, cwd=KIT)
            if p.returncode:
                raise RuntimeError(p.stderr[-2000:])
        with ThreadPoolExecutor(k) as ex:
            list(ex.map(go, rng))
        return fdir

    def still(self, t, out):
        """render one frame (by time) to a PNG via a one-line ndjson"""
        return out

    def render(self, out, audio=None, chunks=3, grain=True):
        no_d(out)
        fdir = self.frames(chunks)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', os.path.join(fdir, '%04d.png')]
        if audio:
            wav, a, b = audio
            cmd += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', wav]
            af = f'afade=t=out:st={max(0, b - a - 0.15):.3f}:d=0.15,apad'
        else:
            cmd += ['-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo']
            af = 'anull'
        vf = 'noise=alls=5:allf=t,format=yuv420p' if grain else 'format=yuv420p'
        cmd += ['-map', '0:v', '-map', '1:a', '-vf', vf, '-af', af, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium',
                '-r', str(FPS), '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', '-t', f'{self.dur:.3f}']
        cmd += ['-movflags', '+faststart', out]
        subprocess.run(cmd, check=True)
        return out


# ---------------------------------------------------------------- small helpers
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ease_out(u, p=3):
    u = clamp(u)
    return 1 - (1 - u) ** p


def back_out(u, s=1.6):
    u = clamp(u)
    return 1 + (s + 1) * (u - 1) ** 3 + s * (u - 1) ** 2


def lerp(a, b, u):
    return a + (b - a) * u


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


_FC = {}


def text_w(s, size, fam='Inter8'):
    from PIL import ImageFont
    k = (fam, size)
    if k not in _FC:
        _FC[k] = ImageFont.truetype(os.path.join(FONTDIR, FONTS[fam]), size)
    return _FC[k].getlength(s)


SHADOW = ('<filter id="dshadow" x="-20%" y="-20%" width="150%" height="150%"><feGaussianBlur in="SourceAlpha" stdDeviation="{b}"/>'
          '<feOffset dx="{dx}" dy="{dy}" result="o"/><feComponentTransfer in="o" result="s"><feFuncA type="linear" slope="{a}"/>'
          '</feComponentTransfer><feMerge><feMergeNode in="s"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')


def field_png(color, name):
    """a flat colour field with a whisper of paper tooth (cached)"""
    import numpy as np
    from PIL import Image
    from scipy import ndimage as nd
    p = os.path.join(BUILD, f'field_{name}.png')
    if not os.path.exists(p):
        c = np.array([int(color[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
        rng = np.random.default_rng(5)
        g = nd.gaussian_filter(rng.normal(0, 1, (H, W)), 0.9)
        m = nd.gaussian_filter(rng.normal(0, 1, (H // 8, W // 8)), 12)
        m = nd.zoom(m / (m.std() + 1e-6), 8, order=1)[:H, :W]
        img = c * (1 + 0.016 * g + 0.012 * m)[..., None]
        Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(p)
    return p
