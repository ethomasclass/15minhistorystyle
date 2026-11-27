"""Ch 4 cut list after the Preacher / "Scientist" rewrite (Nov 26): everything up to "The Preacher." stays; from there the
new plates, the re-rendered lecture hall (one continuous run from L4 to L3), the DNA plate and the closing room.

  python tools/edl_ch04_rewrite.py
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, '..', 'edit', 'EDL.recut.json')
e = json.load(open(P, encoding='utf-8'))
c = next(x for x in e['sequence'] if x.get('name') == 'ch04_the_pitch_meeting')
FPS = 30
L4_IN = 595 / FPS           # lecture.py: L1 frames 0-594 (through Spencer, chalk on the board), L4 from 595
L1_FILL = 35 / FPS          # pitchroom j10 ends where the board fills the frame: lecture frame 35

keep = []
for s in c['shots']:
    if isinstance(s['at'], (int, float)) and s['at'] >= 115.88 - 0.01 and s.get('src') != 'kit:pr_j09.mp4':
        continue
    keep.append(s)
    if s.get('src') == 'kit:pr_j09.mp4':
        break
T2 = 'ep:tests/pitch2/'
new = [
    {'at': 118.45, 'src': 'kit:church.mp4', 'anchor': 118.45, '_why': 'the mission church, "a Protestant minister"'},
    {'at': 'he wrote a bestseller-0.1', 'src': 'ep:tests/quote_cards_3.mp4', 'in': 8.6, 'out': 20.933, 'hold_push': 0.03, 'xfade': 0.2,
     '_why': 'Strong and Our Country'},
    {'at': 'In Hawaiʻi, that pitch-0.05', 'src': T2 + 'photo_desk.mp4', 'in': 0.0, 'xfade': 0.3,
     '_why': 'the missionary prints dropping onto the wooden tabletop, one per line (tools/photo_desk.py)'},
    {'at': "We'll meet missionaries-0.05", 'src': 'kit:map_pacific.mp4', 'in': 0.0, 'hold_push': 0.02, 'xfade': 0.3,
     '_why': 'the wall map: China across the Pacific'},
    {'at': 'The Scientist-0.45', 'src': 'kit:pr_j10.mp4', 'anchor': 'The Scientist-0.45', 'xfade': 0.2},
    {'at': f'The Scientist+{L1_FILL - 0.05:.3f}', 'src': 'kit:lecture.mp4', 'anchor': 'The Scientist-0.05', 'out': L4_IN,
     '_why': '(Nov 26) the hall through Spencer: "Survival of the Fittest" chalks onto the board as it is said (no Spencer card)'},
    {'at': 'the idea was that-0.3', 'src': 'ep:tests/vocab_social.mp4', 'anchor': 'the idea was that-0.3', 'hold_push': 0.02, 'xfade': 0.2},
    {'at': 'This pitch came-0.05', 'src': 'kit:lecture.mp4', 'in': L4_IN, 'xfade': 0.2,
     '_why': 'the lecture hall run: phrenology, Morton, the ladder and the hat, "It wasn\'t" (L4 to L3 in one take)'},
    {'at': 'Scientists today have-0.05', 'src': T2 + 'lab_hud.mp4', 'in': 0.0,
     '_why': 'hard cut out of the 1880s hall into a modern lab screen (tools/lab_hud.py)'},
    {'at': 'These pitches came-0.96', 'src': 'kit:pr_close.mp4', 'in': 0.0, 'xfade': 0.3},
]
c['shots'] = keep + new
c['_silence_was'] = []
c['_why_rewrite'] = 'Nov 26: Preacher and Scientist rewritten (tools/vo_ch04_pitches.py); "same man" paragraph cut'
json.dump(e, open(P, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('ch04 shots', len(c['shots']))
