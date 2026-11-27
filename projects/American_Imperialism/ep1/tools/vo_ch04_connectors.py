"""Ch 4 lines (Nov 26), voiced into the existing take the way tools/vo_patch.py does it, so every heading keeps its
original read:
  - each pitcher gets a lead-in before the heading: "First pitch." / "Second pitch." / "Third pitch." / "And the last pitch."
  - "It belonged to a queen." becomes "It belonged to the Queen you met at the very beginning."
  - a second more after "The Preacher." (Strong holds the room longer before the church)
  - the chapter ends "... But they all fit one place. [beat] And that place was Hawaiʻi."
Backups: public/audio/_pre_connectors/. Writes build/ch04_timemap.json (old time -> new time) for the EDL shift.

  python tools/vo_ch04_connectors.py
"""
import difflib, json, os, re, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import vo_patch as P  # noqa: E402
V, np = P.V, P.np

STEM = 'ch04_the_pitch_meeting'
QUEEN_OLD, QUEEN_NEW = 'It belonged to a queen.', 'It belonged to the Queen you met at the very beginning.'
LEADS = [('something Americans believed in.', 'First pitch.'),
         ('people and money.', 'Second pitch.'),
         ('at the very beginning.', 'Third pitch.'),
         ('series, in China.', 'And the last pitch.')]
CLOSE = 'And that place was Hawaiʻi.'


def replace_span(stem, old, new):
    """voice `new` in place of the words of the sentence `old` (cut at the quiet points either side)"""
    wp, jp = os.path.join(P.AUD, stem + '.wav'), os.path.join(P.AUD, stem + '.words.json')
    d = json.load(open(jp, encoding='utf-8'))
    W, a = d['words'], P.read_wav(wp)
    k0, k1 = P.find_words(W, old)
    tpath = os.path.join(P.SCRIPT, stem + '.txt')
    paras = [p for p in open(tpath, encoding='utf-8').read().split('\n\n') if p.strip()]
    pi = next(i for i, p in enumerate(paras) if old in p)
    clip, nw, _ = P.voice_line(new, paras[pi], paras[pi + 1] if pi + 1 < len(paras) else '')
    gb, ga = W[k0]['s'] - W[k0 - 1]['e'], W[k1 + 1]['s'] - W[k1]['e']
    ca = V._quietest(a, int(W[k0 - 1]['e'] * V.RATE), int(W[k0]['s'] * V.RATE))
    cb = V._quietest(a, int(W[k1]['e'] * V.RATE), int(W[k1 + 1]['s'] * V.RATE))
    ra = gb - (ca / V.RATE - W[k0 - 1]['e']) - P.MARGIN
    rb = ga - (W[k1 + 1]['s'] - cb / V.RATE) - P.MARGIN
    ins = np.concatenate([P.tone(a, ra), clip, P.tone(a, rb)])
    out = np.concatenate([a[:ca], ins, a[cb:]])
    t0 = ca / V.RATE + max(0.0, ra)
    delta = (len(ins) - (cb - ca)) / V.RATE
    for w in nw:
        w['s'], w['e'] = round(w['s'] + t0, 3), round(w['e'] + t0, 3)
    if W[k1].get('para_end'):
        nw[-1]['para_end'] = True
    tail = [dict(w, s=round(w['s'] + delta, 3), e=round(w['e'] + delta, 3)) for w in W[k1 + 1:]]
    d['words'] = W[:k0] + nw + tail
    d['duration'] = round(len(out) / V.RATE, 3)
    for p in d.get('pauses', []):
        if p['at'] > W[k0]['s']:
            p['at'] = round(p['at'] + delta, 3)
    d.setdefault('patches', []).append({'kind': 'replace_span', 'text': new, 'at': round(t0, 3), 'shift': round(delta, 3)})
    P.write_wav(wp, out)
    json.dump(d, open(jp, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    paras[pi] = paras[pi].replace(old, new, 1)
    open(tpath, 'w', encoding='utf-8').write('\n\n'.join(p.strip() for p in paras) + '\n')
    print(f'{stem}: "{old}" -> "{new}" at {t0:.2f}s, later words {delta:+.2f}s')


def main():
    V.env()
    jp = os.path.join(P.AUD, STEM + '.words.json')
    bk = os.path.join(P.AUD, '_pre_connectors')
    os.makedirs(bk, exist_ok=True)
    for f in (os.path.join(P.AUD, STEM + '.wav'), jp, os.path.join(P.SCRIPT, STEM + '.txt')):
        if not os.path.exists(os.path.join(bk, os.path.basename(f))):
            shutil.copy2(f, bk)
    old = json.load(open(os.path.join(bk, STEM + '.words.json'), encoding='utf-8'))['words']
    replace_span(STEM, QUEEN_OLD, QUEEN_NEW)
    for anchor, text in LEADS:
        P.patch(STEM, 'after', anchor, text)
    env = dict(os.environ, PYTHONUTF8='1')
    subprocess.run([sys.executable, os.path.join(HERE, 'pause.py'), STEM, 'Josiah Strong was', '1.0'], check=True, env=env)
    P.patch(STEM, 'append', None, CLOSE)
    # the script: each lead-in opens its pitcher's paragraph rather than closing the one before
    tpath = os.path.join(P.SCRIPT, STEM + '.txt')
    s = open(tpath, encoding='utf-8').read()
    for anchor, text in LEADS:
        s = s.replace(anchor + ' ' + text, anchor)
    for text, head in zip([t for _, t in LEADS], ['*The Businessman.*', '*The Admiral.*', '*The Preacher.*', '*The "Scientist."*']):
        s = s.replace(head, text + ' ' + head, 1)
    s = s.replace('one place.\n\n' + CLOSE, 'one place. [beat] ' + CLOSE)
    open(tpath, 'w', encoding='utf-8').write(s)
    # old -> new time map, word by word
    new = json.load(open(jp, encoding='utf-8'))['words']
    n = lambda w: P.norm(w['w'])
    sm = difflib.SequenceMatcher(None, [n(w) for w in old], [n(w) for w in new], autojunk=False)
    pairs = []
    for i, j, k in sm.get_matching_blocks():
        for q in range(k):
            pairs.append((old[i + q]['s'], new[j + q]['s']))
            pairs.append((old[i + q]['e'], new[j + q]['e']))
    json.dump(sorted(pairs), open(os.path.join(P.EP, 'build', 'ch04_timemap.json'), 'w'), indent=0)
    print('time map', len(pairs), 'points')


if __name__ == '__main__':
    main()
