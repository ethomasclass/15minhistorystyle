"""The Preacher's new plates (and the modern-science plate) as slow pushes, cut to the chapter 4 narration.
Each clip runs from its first word to the next shot's first word, plus a 1 s handle. Out: renders/tests/pitch2/<name>.mp4

  python tools/pitch2_plates.py
"""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
SRC = os.path.join(EP, 'flow', 'in', 'pitch2')
OUT = os.path.join(EP, 'renders', 'tests', 'pitch2')
W = json.load(open(os.path.join(EP, 'public', 'audio', 'ch04_the_pitch_meeting.words.json'), encoding='utf-8'))['words']
nm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace('ʻ', ''))


def t(phrase):
    p = [nm(x) for x in phrase.split()]
    toks = [nm(w['w']) for w in W]
    for k in range(len(toks) - len(p) + 1):
        if toks[k:k + len(p)] == p:
            return W[k]['s']
    raise KeyError(phrase)


# name, image, from phrase, to phrase, zoom from/to, centre from/to
SHOTS = [
    ('p1_arrival', 'p1_arrival_1820.jpg', 'In Hawaiʻi, that pitch', 'the year after', 1.0, 1.12, (0.45, 0.55), (0.42, 0.6)),
    ('p2_kapu', 'p2_kapu_ends_1819.jpg', 'the year after', 'Many Hawaiian chiefs', 1.0, 1.1, (0.5, 0.55), (0.5, 0.6)),
    ('p3_kaahumanu', 'p3_kaahumanu.jpg', 'Many Hawaiian chiefs', 'The missionaries built', 1.04, 1.2, (0.5, 0.45), (0.5, 0.36)),
    ('p4_school', 'p4_mission_school.jpg', 'The missionaries built', 'They also pushed', 1.0, 1.12, (0.5, 0.55), (0.58, 0.58)),
    ('p5_hula', 'p5_hula_set_aside.jpg', 'They also pushed', 'and some of them became', 1.14, 1.0, (0.45, 0.6), (0.5, 0.5)),
    ('p6_adviser', 'p6_adviser.jpg', 'and some of them became', 'Their children stayed', 1.0, 1.1, (0.55, 0.55), (0.6, 0.6)),
    ('p7_son', 'p7_son_plantation.jpg', 'Their children stayed', "There's an old line", 1.0, 1.12, (0.4, 0.5), (0.35, 0.5)),
    ('p8_generations', 'p8_three_generations.jpg', "There's an old line", "We'll meet missionaries", 1.0, 1.28, (0.5, 0.5), (0.72, 0.45)),
    ('m1_dna', 'm1_dna.jpg', 'Scientists today have', 'These pitches came', 1.0, 1.08, (0.5, 0.5), (0.5, 0.45)),
]
os.makedirs(OUT, exist_ok=True)
for name, img, a, b, z0, z1, c0, c1 in SHOTS:
    secs = t(b) - t(a) + 1.0
    subprocess.run([sys.executable, os.path.join(HERE, 'plate_push.py'), os.path.join(SRC, img), os.path.join(OUT, name + '.mp4'),
                    f'{secs:.3f}', str(z0), str(z1), str(c0[0]), str(c0[1]), str(c1[0]), str(c1[1])], check=True)
