"""Ep 2 rough cut: every chapter's recorded narration with what exists so far laid over it, cut on the narration's words.
3D stills get a slow push-in, finished moves play (and hold their last frame), and every shot that isn't built yet is a
labelled slate (EXPLAINER, QUOTE, DESK, DECLARATION, TERM, SET) saying what goes there.

  python -X utf8 tools/rough_cut.py            -> D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/
                                                  ep2_rough_cut_v2.mp4 (960x540, 25 fps) + one mp4 per chapter
"""
import glob, json, os, re, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
AUD = os.path.join(HERE, '..', 'public', 'audio')
P = 'C:/Imperialism-Video/.claude/worktrees/american-imperialism-ep2-6731ee/tests/ep2_preview/'
E1 = 'D:/15minhistory_renders/Imperialism-Video/renders_cut/'
OUT = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/rough_v2'
W, H, FPS = 960, 540, 25
COL = dict(EXPLAINER=(46, 140, 150), QUOTE=(196, 152, 52), DESK=(150, 104, 70), DECLARATION=(176, 150, 102),
           TERM=(120, 96, 170), SET=(110, 110, 110), END=(60, 60, 60), LEDGER=(150, 70, 70))
S = lambda n: ('still', P + n)
C = lambda path, start=0.0: ('clip', path, start)
EX = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/explainers/'
Q = 'D:/15minhistory_renders/projects/American_Imperialism/ep2/renders/quotes/'
X = lambda n: C(EX + f'ex_{n}.mp4')
def SL(kind, text): return ('slate', kind, text)

# (chapter, [(first words of the line this shot starts on, visual), ...]); the first shot starts at 0
CUT = [
 (1, [('', C(P + 'santiago_long/santiago_open_long_960.mp4'))]),
 (2, [('', X('title')),
      ("Cubans aren't in", SL('DESK', 'Photograph of Cuban Liberation Army soldiers falls onto the desk (on file).')),
      ('In 1776, America', SL('DECLARATION', 'The parchment, Ep 1 frame: "the consent of the governed" large. Beat. "The people have to say yes."')),
      ('So when America', S('santiago/santiago_gate_noon.png')),
      ("We'll come back", S('santiago/santiago_wide_noon.png'))]),
 (3, [('', X('cuba_spain')),
      ('Cubans first tried', SL('DESK', 'García photograph; 1868 and "ten years" on the map.')),
      ('When Spanish soldiers', S('countryside/countryside_surround_ring.png')),
      ('The second war', SL('DESK', 'Martí portrait (photograph on file), New York, the money raised.')),
      ('The night before', S('countryside/countryside_tent_close.png')),
      ("You'll hear what", S('countryside/countryside_tent_desk.png')),
      ("Cuba's fighters had", X('farms')),
      ('He ordered people', S('countryside/countryside_burning_road.png')),
      ('Spain called it', SL('TERM', 'Term card: RECONCENTRATION.')),
      ('Spanish soldiers burned', S('countryside/countryside_burning_far.png')),
      ('Inside the guarded', S('countryside/countryside_town_wire.png')),
      ("There wasn't enough", S('countryside/countryside_town_high.png')),
      ('At least a hundred', X('one_in_ten')),
      ('American newspapers gave', SL('DESK', 'Weyler portrait; the stamp BUTCHER.'))]),
 (4, [('', S('parkrow/parkrow_dome.png')),
      ('In the 1890s', S('parkrow/parkrow_tiltdown.png')),
      ('One was the', SL('DESK', 'Mastheads of the World and the Journal; Pulitzer, Hearst; the penny (one path).')),
      ('Both cost a', S('parkrow/parkrow_run.png')),
      ('The fight between', X('headline')),
      ('The most famous', SL('DESK', 'A blank Western Union form; Remington portrait; the line typed out.')),
      ("There's no proof", SL('DESK', 'Stamp: NO PROOF. Creelman\'s 1901 book.')),
      ('So the yellow', S('countryside/countryside_town_tower.png'))]),
 (5, [('', SL('DESK', 'Cleveland and McKinley photographs; the word NEUTRAL.')),
      ('Plenty of Americans', X('badges_why')),
      ('President McKinley tried', X('pressure')),
      ('The battleship was', SL('SET', 'Havana harbor (Ep 1 set): the Maine arrives by day under the Morro. Not rendered yet.')),
      ('In February, somebody', SL('DESK', 'The de Lôme letter: "weak" and "a bidder for the admiration of the crowd" lift off the page.')),
      ('Six days after', SL('SET', 'Havana at night: the ship at anchor, still (Ep 1 shot, to re-time).'))]),
 (6, [('', C(E1 + 'maine_blast.mp4')),
      ('Nobody knew what', S('parkrow/parkrow_row.png')),
      ('and it printed', S('parkrow/parkrow_frontpage_f0.png')),
      ('A slogan went', S('parkrow/parkrow_frontpage_f119.png')),
      ("There's a word", S('parkrow/parkrow_rally.png')),
      ("It's called jingoism", SL('TERM', 'Term card: JINGOISM.')),
      ('The word "jingo"', SL('DESK', 'The 1878 "By Jingo" song sheet.')),
      ('The person who', C(E1 + 'senate.mp4')),
      ('Proctor told the', SL('QUOTE', 'Proctor: "foul earth, foul air, foul water, and foul food, or none."')),
      ('He said the', SL('QUOTE', '"not the barbarity practiced by Weyler nor the loss of the Maine" ... "the spectacle of a million and a half of people ... struggling for freedom."')),
      ('Translation:', SL('QUOTE', 'Translation card: Don\'t do this for the ship. Do it for the people.')),
      ('In April of', X('two_cards')),
      ('So what did', X('maine'))]),
 (7, [('', X('manila')),
      ('In June, an', X('guam')),
      ('Then the war', S('hills/hills_ridge_morning.png')),
      ('had his soldiers', S('hills/hills_beach_morning.png')),
      ('The most famous', SL('DESK', 'Rough Riders photograph (on file).')),
      ("There wasn't room", S('hills/hills_road_noon.png')),
      ("The Rough Riders didn't", S('hills/hills_climb_noon.png')),
      ('two regiments of', SL('DESK', '10th Cavalry photographs; BUFFALO SOLDIERS.')),
      ('That charge made', SL('DESK', 'Roosevelt photograph; PRESIDENT 1901.')),
      ('The Buffalo Soldiers', SL('DESK', 'The troopers; a period "colored car" railroad sign.')),
      ('Fewer than four', X('bars')),
      ('From London, the', C(Q + 'qc_hay.mp4')),
      ('The city of', S('santiago/santiago_reverse_noon.png'))]),
 (8, [('', S('santiago/santiago_wide_afternoon.png')),
      ('the American flag', C(P + 'santiago/santiago_raise_noon_480x270.mp4')),
      ('Calixto García isn\'t', S('santiago/santiago_profile_noon.png')),
      ('There are two', X('two_accounts')),
      ('Both accounts agree', S('santiago/santiago_gate_noon.png')),
      ('The fighting between', X('paris'))]),
 (9, [('', SL('DECLARATION', '"He has kept among us, in times of peace, Standing Armies without the Consent of our legislatures." One underline.')),
      ('On January 1st', SL('SET', 'Havana: Spain\'s flag comes down on the Morro, the American flag goes up. Not rendered yet.'))]),
 (10, [('', SL('DESK', 'García\'s letter to Shafter, July 1898 (printing to find).')),
       ('We are not', C(Q + 'qc_garcia_letter.mp4')),
       ('The other letter', S('countryside/countryside_tent_desk.png')),
       ('I lived in', SL('QUOTE', 'Martí: "I lived in the monster, and I know its insides."'))]),
 (11, [('', S('santiago/santiago_wide_evening.png')),
       ('The war with', X('badges_return')),
       ('So was it', SL('LEDGER', 'The question and the Ledger row for Ep 2.')),
       ('America said it', S('santiago/santiago_high_noon.png')),
       ('And the Philippines,', X('philippines'))]),
 (12, [('', SL('END', 'End screen (brand_beats.py): two video slots, subscribe.'))]),
]


def words(ch):
    f = glob.glob(os.path.join(AUD, f'ch{ch:02d}_*.words.json'))[0]
    d = json.load(open(f, encoding='utf-8'))
    return d['words'], d['duration'], f.replace('.words.json', '.wav')


norm = lambda w: re.sub(r"[^a-z0-9]", '', w.lower())


def at(ws, phrase, after):
    p = [norm(x) for x in phrase.split()]
    n = [norm(w['w']) for w in ws]
    for i in range(len(n) - len(p) + 1):
        if n[i:i + len(p)] == p and ws[i]['s'] >= after:
            return max(0.0, ws[i]['s'] - 0.15)
    raise SystemExit(f'not found after {after}: {phrase}')


FONT = next((f for f in ('C:/Windows/Fonts/segoeui.ttf', 'C:/Windows/Fonts/arial.ttf') if os.path.exists(f)), None)
FONTB = next((f for f in ('C:/Windows/Fonts/segoeuib.ttf', 'C:/Windows/Fonts/arialbd.ttf') if os.path.exists(f)), FONT)


def slate(kind, text, path):
    im = Image.new('RGB', (W, H), (24, 24, 28))
    d = ImageDraw.Draw(im)
    c = COL.get(kind, (100, 100, 100))
    d.rectangle([0, 0, W, 8], fill=c)
    d.rectangle([60, 150, 60 + 18 * len(kind) + 40, 196], fill=c)
    d.text((80, 156), kind, font=ImageFont.truetype(FONTB, 30), fill=(255, 255, 255))
    y = 230
    for line in textwrap.wrap(text, 52):
        d.text((62, y), line, font=ImageFont.truetype(FONT, 30), fill=(230, 230, 230))
        y += 42
    d.text((62, H - 50), 'not built yet', font=ImageFont.truetype(FONT, 20), fill=(130, 130, 130))
    im.save(path)


def seg(vis, dur, out, tmp):
    n = max(1, round(dur * FPS))
    if vis[0] == 'slate':
        png = out.replace('.mp4', '.png')
        slate(vis[1], vis[2], png)
        args = ['-loop', '1', '-i', png, '-vf', f'fps={FPS},format=yuv420p']
    elif vis[0] == 'still':
        args = ['-loop', '1', '-i', vis[1], '-vf',
                f"scale=1920:1080,zoompan=z='1+0.10*on/{n}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={n}:s={W}x{H}:fps={FPS},format=yuv420p"]
    else:
        args = ['-ss', str(vis[2]), '-i', vis[1], '-vf',
                f'scale={W}:{H}:flags=lanczos,fps={FPS},tpad=stop_mode=clone:stop_duration={dur + 1},format=yuv420p']
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *args, '-frames:v', str(n), '-an', '-c:v', 'libx264',
                    '-crf', '22', '-preset', 'veryfast', out], check=True)
    return n


def main():
    os.makedirs(OUT, exist_ok=True)
    tmp = os.path.join(OUT, 'segs')
    os.makedirs(tmp, exist_ok=True)
    chapters = []
    for ch, shots in CUT:
        ws, dur, wav = words(ch)
        starts, t = [], 0.0
        for k, (phrase, vis) in enumerate(shots):
            t = 0.0 if k == 0 else at(ws, phrase, t)
            starts.append(t)
        tail = 0.6
        ends = starts[1:] + [dur + tail]
        lst = os.path.join(tmp, f'ch{ch:02d}.txt')
        frames = 0
        with open(lst, 'w') as fh:
            for k, ((phrase, vis), s0, s1) in enumerate(zip(shots, starts, ends)):
                # cut on whole frames so picture and sound stay in step across the chapter
                want = round(s1 * FPS) - frames
                o = os.path.join(tmp, f'ch{ch:02d}_{k:02d}.mp4')
                seg(vis, want / FPS, o, tmp)
                frames += want
                fh.write(f"file '{o}'\n")
        vid = os.path.join(tmp, f'ch{ch:02d}_v.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', vid], check=True)
        out = os.path.join(OUT, f'ch{ch:02d}.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', vid, '-i', wav, '-filter_complex',
                        f'[1:a]aresample=48000,apad=pad_dur={tail}[a]', '-map', '0:v', '-map', '[a]',
                        '-t', f'{frames / FPS:.3f}', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '160k', out], check=True)
        chapters.append(out)
        print(f'ch{ch:02d}: {len(shots)} shots, {frames / FPS:.1f} s', flush=True)
    lst = os.path.join(tmp, 'all.txt')
    open(lst, 'w').write(''.join(f"file '{c}'\n" for c in chapters))
    final = os.path.join(os.path.dirname(OUT), 'ep2_rough_cut_v2.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c:v', 'libx264',
                    '-crf', '22', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', final], check=True)
    print('wrote', final)


if __name__ == '__main__':
    main()
