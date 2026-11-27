"""Shift ch 4's numeric cut points after tools/vo_ch04_connectors.py (build/ch04_timemap.json: old -> new narration
time), and land the Preacher and "Scientist" room shots on their new lead-ins ("Third pitch.", "And the last pitch.").

  python tools/edl_ch04_connectors.py
"""
import bisect, json, os
HERE = os.path.dirname(os.path.abspath(__file__))
P = os.path.join(HERE, '..', 'edit', 'EDL.recut.json')
pairs = json.load(open(os.path.join(HERE, '..', 'build', 'ch04_timemap.json')))
xs = [a for a, _ in pairs]


def m(t):
    """old narration time -> new: the shift of the nearest following matched word edge (so a cut in a pause stays in it)"""
    i = min(bisect.bisect_left(xs, t), len(xs) - 1)
    return round(t + pairs[i][1] - pairs[i][0], 3)


e = json.load(open(P, encoding='utf-8'))
c = next(x for x in e['sequence'] if x.get('name') == 'ch04_the_pitch_meeting')
for s in c['shots']:
    src = s['src']
    if src == 'kit:pr_j09.mp4':
        s['at'], s['anchor'] = 'Third pitch-0.05', 'It belonged to the Queen-0.05'
        s['_why'] = 'cut to the room on "Third pitch."; the render starts at the queen line (pitchroom.py j09)'
        continue
    if src == 'kit:pr_j10.mp4':
        s['at'] = 'And the last pitch-0.05'
        s['_why'] = 'cut to the room on "And the last pitch."; its first frame holds until the render starts'
        continue
    if src == 'kit:pr_close.mp4':
        s['hold_push'] = 0.02
        s['_why'] = 'holds (slow push) through the new last line, "And that place was Hawaii."'
    for k in ('at', 'anchor'):
        if isinstance(s.get(k), (int, float)) and s[k] > 0:
            s[k] = m(s[k])
json.dump(e, open(P, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
for s in c['shots']:
    print(repr(s['at']), s['src'].split('/')[-1], s.get('anchor'))
