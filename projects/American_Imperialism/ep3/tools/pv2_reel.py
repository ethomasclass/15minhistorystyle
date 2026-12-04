"""Pilot v2 (Dec 2, 2026): the review reel (every sample back to back, narration under the quotes and desks) and the
contact sheet (one frame from each sample).  python -X utf8 pv2_reel.py
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

OUT = 'C:/15minhistory_renders/ep3/renders/2d/pilot_v2'
HERE = os.path.dirname(os.path.abspath(__file__))
FONT = os.path.abspath(os.path.join(HERE, '..', '..', '..', 'Hawaii_Samples', 'fonts', 'IBMPlexMono-full.ttf'))
# (file, still time, label)
ORDER = [('qc2_principle.mp4', 7.6, 'QUOTE: League principle (teal field, flag -> chain)'),
         ('qc2_carnegie.mp4', 7.6, 'QUOTE: Carnegie (black field, ledger)'),
         ('qc2_gompers.mp4', 11.4, 'QUOTE: Gompers (coral field, factory gate)'),
         ('pt_aguinaldo.mp4', 3.0, 'PORTRAIT: Aguinaldo, orange grid (act I)'),
         ('pt_twain.mp4', 3.0, 'PORTRAIT: Twain, orange grid (act I)'),
         ('pt_cixi.mp4', 3.0, 'PORTRAIT: Cixi, black grid (act II)'),
         ('pt_taft.mp4', 3.0, 'PORTRAIT: Taft, teal grid (act III)'),
         ('desk_aguinaldo_orange.mp4', 7.0, 'DESK #7 on orange grid, cutout'),
         ('desk_hongkong_pesos_orange.mp4', 12.6, 'DESK #11 pesos: stacks + 400,000 count'),
         ('desk_cixi_black.mp4', 9.0, 'DESK #51 on black grid, cutout'),
         ('desk_taft_president_teal.mp4', 5.5, 'DESK #83 on teal grid, cutout'),
         ('desk_kipling_wood_orange.mp4', 14.0, 'DESK #25 documents stay on wood (+ act I wash)')]


def reel():
    ins, fl = [], ''
    for i, (f, _, _) in enumerate(ORDER):
        ins += ['-i', os.path.join(OUT, f)]
        fl += (f'[{i}:v]fps=24,scale=1920:1080,setsar=1,format=yuv420p[v{i}];'
               f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}];')
    fl += ''.join(f'[v{i}][a{i}]' for i in range(len(ORDER))) + f'concat=n={len(ORDER)}:v=1:a=1[v][a]'
    out = os.path.join(OUT, 'pilot_v2_reel.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex', fl, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264',
                    '-crf', '19', '-preset', 'medium', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out], check=True)
    return out


def contact():
    w, h, lab, cols = 640, 360, 34, 3
    rows = (len(ORDER) + cols - 1) // cols
    sh = Image.new('RGB', (w * cols, (h + lab) * rows), (12, 11, 9))
    d = ImageDraw.Draw(sh)
    f = ImageFont.truetype(FONT, 17)
    tmp = os.path.join(OUT, 'stills', '_c.png')
    for i, (fn, ts, label) in enumerate(ORDER):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ts:.3f}', '-i', os.path.join(OUT, fn), '-frames:v', '1', tmp], check=True)
        x, y = (i % cols) * w, (i // cols) * (h + lab)
        sh.paste(Image.open(tmp).convert('RGB').resize((w, h), Image.LANCZOS), (x, y))
        d.text((x + 8, y + h + 7), label, font=f, fill=(216, 207, 189))
    os.remove(tmp)
    out = os.path.join(OUT, 'pilot_v2_contact.jpg')
    sh.save(out, quality=90)
    return out


if __name__ == '__main__':
    print(contact())
    print(reel())
