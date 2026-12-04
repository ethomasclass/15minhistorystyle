"""#76 badges_return3 (owner B2), ch 15 "The United States wanted China's market ... some people needed to be ruled."
Ep 1's four pitch badges (ep1/tools/vec_test.py badge() + ICONS, the unlit slab of ep1/tools/badges.py: same row, same
size, same desk) on the dark vector desk, the Ep 2 badges_return grammar. Unlit at first; the teal hand "China's market"
and "the doorstep" above; on "the same reasons this series started with" all four light at once; then each gets its
Ep 3 strip as named: CHINA MARKET (porcelain blue) under the Businessman on "customers", COALING STATIONS and an ember
line under the Admiral on "coaling stations", TO BE RULED under the Preacher and the Scientist together on "some people
needed to be ruled", with Kipling's McClure's page (#25) beside them.

  python -X utf8 ex_badges3.py            render to C:/15minhistory_renders/ep3/renders/2d/badges_return3/
  python -X utf8 ex_badges3.py --stills
"""
import os, sys, json, shutil, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ex_style3 import *          # noqa: F401,F403  (vkit: g, pop, highlight, note, step12, KIT, ...)
import vkit as _vk
from kit import note as knote, highlight, step12
import vec_test as VT
from PIL import Image

NAME = 'badges_return3'
STEM = 'ch15_back_to_the_question'
ROW_X = [420, 780, 1140, 1500]                       # Ep 1 badges.py
ROW_Y, S15 = 470, 1.3
DARK, DARK_D = '#2b2721', '#1f1c17'
SIL = ('<filter id="sil"><feColorMatrix type="matrix" values="0 0 0 0 0.23  0 0 0 0 0.21  0 0 0 0 0.18  0 0 0 1 0"/></filter>')


def badge_at(i, lit):
    fill, shade, icon, _ = VT.ICONS[i]
    dark = VT.badge(DARK, DARK_D, f'<g opacity="0.9" style="filter:url(#sil)">{icon}</g>')
    if lit <= 0:
        return dark
    if lit >= 1:
        return VT.badge(fill, shade, icon)
    return dark + f'<g opacity="{lit:.3f}">{VT.badge(fill, shade, icon)}</g>'


def strip(xc, y, text, prog, fill=ORANGE, size=34, rot=-2):
    wch = size * 0.62 * len(text) + size * 0.5
    return highlight(xc - wch / 2, y, text, size, prog=prog, rot=rot, fill=fill)


def build(stills=False):
    W0 = Words3(STEM)
    a = W0.at('The United States wanted') - 0.3
    slot_b = W0.end('needed to be ruled')
    Wd = Words3(STEM, t0=a)
    t_in, t_mkt, t_door = Wd.at('The United States wanted'), Wd.at("China's market"), Wd.at('the doorstep')
    t_same, t_cust, t_coal, t_rule = Wd.at('the same reasons'), Wd.at('customers'), Wd.at('coaling stations'), Wd.at('some people needed')
    reads = [(t_cust + 0.27, 'CHINA MARKET'), (t_coal + 0.27, 'COALING STATIONS'), (t_rule + 0.27, 'TO BE RULED')]
    dur = max(slot_b - a + 0.3, max(t + read_time(s) for t, s in reads))
    S = stage3(NAME, dur)
    if os.path.isdir(os.path.join(S.dir, 'f')):
        shutil.rmtree(os.path.join(S.dir, 'f'))
    S.defs.append(SIL)
    S.over.append('<g id="ov"></g>')
    # Kipling's page (the #25 print), small, as a flat card beside the last two badges
    kp = os.path.join(S.dir, 'kipling_page.jpg')
    im = Image.open(ARC3('ch05_mcclures_white_mans_burden_feb1899.jpg')).convert('RGB')
    w0, h0 = im.size
    im.crop((0, 0, w0, int(h0 * 0.62))).resize((260, int(260 * 0.62 * h0 / w0)), Image.LANCZOS).save(kp, quality=90)
    kh = int(260 * 0.62 * h0 / w0)
    href = os.path.basename(kp)

    def frame(t):
        tq = step12(t)
        o = ''
        for i in range(4):
            s = pop(t, t_in + i * 0.1)
            lit = clamp((tq - t_same - i * 0.06) / 0.17) if t >= t_same else 0.0
            if s > 0:
                bump = 1 + 0.08 * (1 - clamp((tq - t_same) / 0.3)) if t >= t_same else 1.0
                o += g(ROW_X[i], ROW_Y, s * bump * S15, badge_at(i, lit))
        if t >= t_mkt:
            o += knote(560, 175, "China's market", 46, TE, prog=(tq - t_mkt) / 0.8, anchor='middle')
        if t >= t_door:
            o += knote(1180, 175, '... and the doorstep', 46, TE, prog=(tq - t_door) / 0.8, anchor='middle')
        if t >= t_cust:
            o += strip(ROW_X[0] - 20, 715, 'CHINA MARKET', (tq - t_cust) / 0.27, fill=CHINA)
        if t >= t_coal:
            o += strip(ROW_X[1] + 20, 715, 'COALING STATIONS', (tq - t_coal) / 0.27)
            p = clamp((tq - t_coal - 0.2) / 0.6)
            x0, x1 = ROW_X[1] - 170, ROW_X[1] - 170 + 340 * p
            o += (f'<path d="M{x0:.0f},800 L{x1:.0f},800" stroke="#ff7a3a" stroke-width="7" stroke-dasharray="16 12" '
                  f'stroke-linecap="round"/>')
            for k in range(3):
                xx = ROW_X[1] - 170 + 170 * k
                if xx <= x1:
                    o += f'<circle cx="{xx}" cy="800" r="11" fill="#ffb347"/><circle cx="{xx}" cy="800" r="20" fill="#ff7a3a" opacity="0.3"/>'
        if t >= t_rule:
            o += strip((ROW_X[2] + ROW_X[3]) / 2, 715, 'TO BE RULED', (tq - t_rule) / 0.27)
            pk = clamp((tq - t_rule) / 0.4)
            if pk > 0:
                y = 780 + 40 * (1 - pk)
                o += (f'<g opacity="{pk:.3f}" transform="translate(1190,{y:.0f}) rotate(2)">'
                      f'<rect x="8" y="10" width="260" height="{kh}" fill="#000" opacity="0.4" filter="url(#soft)"/>'
                      f'<image href="{href}" x="0" y="0" width="260" height="{kh}"/></g>')
        z = 1 + 0.025 * clamp(t / dur)
        return {'h': {'ov': f'<g transform="translate(960,540) scale({z:.4f}) translate(-960,-540)">{o}</g>'}}

    if stills:
        ts = [t_door + 1.0, t_same + 0.6, t_coal + 0.9, dur - 0.1]
        S.write(frame)
        fn = os.path.join(S.dir, 'frames.ndjson')
        lines = open(fn).read().splitlines()
        open(fn, 'w').write('\n'.join(lines[min(len(lines) - 1, int(round(x * FPS)))] for x in ts) + '\n')
        subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), S.dir], check=True, capture_output=True)
        return [os.path.join(S.dir, 'f', f'{i:04d}.png') for i in range(len(ts))]
    t0 = time.time()
    S.write(frame)
    subprocess.run(['node', os.path.join(KIT, 'anim_render.mjs'), S.dir], check=True, capture_output=True)
    silent = os.path.join(S.dir, 'silent.mp4')
    subprocess.run([sys.executable, os.path.join(KIT, 'encode.py'), S.dir, silent], check=True, capture_output=True)
    od = out_dir(NAME)
    out = os.path.join(od, NAME + '.mp4')
    na = slot_b - a
    fl = f'[1:a]atrim=0:{na:.3f},asetpts=N/SR/TB,afade=t=out:st={max(0, na - 0.2):.3f}:d=0.2,apad[v]'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', silent, '-ss', f'{a:.3f}', '-i', wav(STEM), '-filter_complex', fl,
                    '-map', '0:v', '-map', '[v]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', f'{dur:.3f}', out], check=True)
    st = [t_door + 1.0, t_same + 0.6, t_cust + 0.7, t_coal + 0.9, t_rule + 0.8, dur - 0.1]
    labels = ['unlit row, the teal hand', 'all four light', 'CHINA MARKET', 'COALING STATIONS', 'TO BE RULED', 'end hold']
    paths = []
    for x in st:
        k = min(int(round(x * FPS)), int(round(dur * FPS)) - 1)
        p = os.path.join(od, f'{NAME}_{x:05.2f}.png')
        shutil.copy(os.path.join(S.dir, 'f', f'{k:04d}.png'), p)
        paths.append(p)
    contact_sheet(paths, os.path.join(od, f'{NAME}_contact.jpg'), labels=[f'{x:5.2f}s  {l}' for x, l in zip(st, labels)])
    r = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type:format=duration', '-of', 'json', out],
                                  capture_output=True, text=True).stdout)
    d = float(r['format']['duration'])
    ok = len(r['streams']) == 2 and abs(d - dur) < 0.15
    if ok:                                    # the frames and the silent encode are intermediates
        shutil.rmtree(S.dir, ignore_errors=True)
    msg = f'{NAME}: {d:.2f} s vs slot {na:.2f} s ({d - na:+.2f}), ffprobe {"ok" if ok else "FAILED"}, render {time.time() - t0:.0f} s -> {out}'
    print(msg)
    open(os.path.join(EP3, 'build', 'logs', 'b2_render_log.txt'), 'a', encoding='utf-8').write(msg + '\n')
    return out


if __name__ == '__main__':
    print(build(stills='--stills' in sys.argv))
