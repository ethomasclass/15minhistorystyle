"""Voice a few new or changed narration lines and put them into the existing chapter takes, without re-voicing the
chapters (CHUNKING_REVIEW.md, "NEW VO NEEDED"). Every line is made exactly the way the chapters were: tools/voice.py's
own ElevenLabs request on the channel's cloned voice ("Ellis"), with the neighbouring paragraphs sent as context so the
delivery runs on from the take, Ep 1's settings (eleven_v4_turbo, stability 0.75, style 0, own pauses capped at 0.25 s),
levelled to -18 LUFS (level_voice.py) and timed by ElevenLabs forced alignment. [beat] marks get tools/pause.py's 0.6 s.

The line goes in at the quietest point of an existing pause (with room tone and fades, voice.py's splice), so every
word outside the patched span keeps its exact timing and the cut already built on it doesn't move. Originals are kept in
public/audio/_pre_vo_patch/. The script .txt files are updated too, so a future one-take re-voice includes the lines.

  python tools/vo_patch.py            all four lines
  python tools/vo_patch.py ch08       only that chapter's
"""
import json, os, re, shutil, subprocess, sys, tempfile, wave
os.environ['PYTHONUTF8'] = '1'                     # tools/pause.py opens the words file without an encoding

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.join(HERE, '..')
AUD = os.path.join(EP, 'public', 'audio')
SCRIPT = os.path.join(EP, 'script')
BACKUP = os.path.join(AUD, '_pre_vo_patch')
# Ep 1's voice settings (script/SCRIPT.md header), set before voice.py reads them at import
os.environ.setdefault('ELEVEN_MODEL', 'eleven_v4_turbo')
os.environ.setdefault('VOICE_STABILITY', '0.75')
os.environ.setdefault('VOICE_STYLE', '0')
sys.path.insert(0, HERE)
import voice as V  # noqa: E402
import numpy as np  # noqa: E402

MAX_PAUSE = 0.25
PARA_GAP = 0.9                     # voice.py's gap between paragraphs
MARGIN = 0.05                      # sound kept either side of the line's first and last character

# (chapter, kind, anchor, new text). kind: 'append' a new last paragraph | 'after' a new sentence after the word that
# ends `anchor` | 'replace' the paragraph that starts with `anchor`
PATCHES = [
    ('ch04_the_pitch_meeting', 'append', None,
     'These pitches came from different men in different decades, and nobody ever put them in one room. [beat] But they all fit one place.'),
    ('ch05_the_same_islands', 'append', None,
     "But the men who most wanted Hawaiʻi to become American didn't live in Washington. [beat] They lived in Honolulu."),
    ('ch06_the_heist', 'replace', 'In January 1893',
     'In January 1893, the planters acted, and they gave themselves a name: the Committee of Safety.'),
    ('ch08_under_protest', 'after', 'on 556 pages.',
     'That was the stack of paper.'),
]
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower().replace('ʻ', ''))


def read_wav(p):
    with wave.open(p) as w:
        assert w.getnchannels() == 1 and w.getsampwidth() == 2 and w.getframerate() == V.RATE, p
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).copy()


def write_wav(p, a):
    with wave.open(p, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(V.RATE); w.writeframes(a.astype(np.int16).tobytes())


def tone(src, sec):
    return np.frombuffer(V.room_tone(src.tobytes(), max(0.0, sec)), np.int16)


def find_words(words, phrase, start=0):
    p = [norm(x) for x in phrase.split() if norm(x)]
    toks = [norm(w['w']) for w in words]
    for k in range(start, len(toks) - len(p) + 1):
        if toks[k:k + len(p)] == p:
            return k, k + len(p) - 1
    raise KeyError(phrase)


def voice_line(text, prev, nxt):
    """the line as a levelled clip (trimmed to MARGIN round its speech) and its display words with clip-relative times"""
    plain = V.TAG.sub(' ', text)
    plain = re.sub(r'\s+', ' ', plain).strip()
    audio, chars = V.eleven(V.spoken(V.tts_text(plain)), V.spoken(V.tts_text(prev)), V.spoken(V.tts_text(nxt)))
    audio, chars = V.tighten(audio, chars, MAX_PAUSE)
    a = np.frombuffer(audio, np.int16)
    # trim to the sound itself (the TTS character times run late at the end), MARGIN either side
    win = int(V.RATE * 0.01)
    n = len(a) // win
    loud = np.where(np.sqrt((a[:n * win].astype(float).reshape(n, win) ** 2).mean(1)) > 250)[0]
    i0, i1 = max(0, int(loud[0] * win - MARGIN * V.RATE)), min(len(a), int((loud[-1] + 1) * win + MARGIN * V.RATE))
    clip = np.frombuffer(V.fade_edges(a[i0:i1].tobytes()), np.int16)
    tmp = tempfile.mkdtemp()
    cp = os.path.join(tmp, 'line.wav')
    write_wav(cp, clip)
    subprocess.run([sys.executable, os.path.join(HERE, 'level_voice.py'), cp], check=True)
    clip = read_wav(cp)
    aligned = V.forced_align(cp, V.spoken(plain))
    out, j = [], 0
    for w in plain.split():
        n = len(V.spoken(w).split())
        grp = aligned[j:j + n]
        j += n
        out.append({'w': w, 's': round(grp[0][1], 3), 'e': round(grp[-1][2], 3)})
    assert j == len(aligned), ('alignment word count', j, len(aligned))
    shutil.rmtree(tmp, ignore_errors=True)
    return clip, out, plain


def patch(stem, kind, anchor, text):
    wp, jp = os.path.join(AUD, stem + '.wav'), os.path.join(AUD, stem + '.words.json')
    os.makedirs(BACKUP, exist_ok=True)
    for p in (wp, jp):
        b = os.path.join(BACKUP, os.path.basename(p))
        if not os.path.exists(b):
            shutil.copy2(p, b)
    d = json.load(open(jp, encoding='utf-8'))
    if any(x.get('text') == text for x in d.get('patches', [])):
        print(f'{stem}: already patched with this line, skipped')
        return
    W, a = d['words'], read_wav(wp)
    tpath = os.path.join(SCRIPT, stem + '.txt')
    paras = [p for p in open(tpath, encoding='utf-8').read().split('\n\n') if p.strip()]
    flat = lambda p: re.sub(r'\s+', ' ', p).strip()
    if kind == 'append':
        prev, nxt = paras[-1], ''
        i_end = len(W) - 1                                      # new words follow this one
        pe, ns = W[i_end]['e'], None
    elif kind == 'after':
        k0, k1 = find_words(W, anchor)
        pe, ns = W[k1]['e'], W[k1 + 1]['s']
        i_end = k1
        pi = next(i for i, p in enumerate(paras) if anchor in flat(p))
        prev, nxt = paras[pi], paras[pi + 1] if pi + 1 < len(paras) else ''
    else:                                                       # replace the paragraph that starts with anchor
        pi = next(i for i, p in enumerate(paras) if flat(V.TAG.sub(' ', p)).startswith(anchor))
        old = V.parse_marks(paras[pi])[0]
        k0, _ = find_words(W, ' '.join(old.split()[:4]))
        k1 = k0 + len(old.split()) - 1
        prev, nxt = paras[pi - 1] if pi else '', paras[pi + 1] if pi + 1 < len(paras) else ''
    clip, new, plain = voice_line(text, prev, nxt)
    L = len(clip) / V.RATE
    if kind == 'append':
        cut = V._quietest(a, int((pe + 0.05) * V.RATE), int(min(len(a) / V.RATE, pe + 0.4) * V.RATE))
        lead = PARA_GAP - (cut / V.RATE - pe) - MARGIN
        ins = np.concatenate([tone(a, lead), clip])
        out = np.concatenate([a[:cut], ins, a[cut:]])
        t0 = cut / V.RATE + max(0.0, lead)
        shift_from, delta = len(W), len(ins) / V.RATE
        removed = (len(W), len(W))
    elif kind == 'after':
        g = ns - pe
        cut = V._quietest(a, int(pe * V.RATE), int(ns * V.RATE))
        ra = g - (cut / V.RATE - pe) - MARGIN
        rb = g - (ns - cut / V.RATE) - MARGIN
        ins = np.concatenate([tone(a, ra), clip, tone(a, rb)])
        out = np.concatenate([a[:cut], ins, a[cut:]])
        t0 = cut / V.RATE + max(0.0, ra)
        shift_from, delta = i_end + 1, len(ins) / V.RATE
        removed = (i_end + 1, i_end + 1)
    else:
        gb = W[k0]['s'] - W[k0 - 1]['e'] if k0 else W[k0]['s']
        ga = W[k1 + 1]['s'] - W[k1]['e'] if k1 + 1 < len(W) else PARA_GAP
        ca = V._quietest(a, int(W[k0 - 1]['e'] * V.RATE), int(W[k0]['s'] * V.RATE)) if k0 else 0
        cb = V._quietest(a, int(W[k1]['e'] * V.RATE), int(W[k1 + 1]['s'] * V.RATE)) if k1 + 1 < len(W) else len(a)
        ra = gb - (ca / V.RATE - (W[k0 - 1]['e'] if k0 else 0)) - MARGIN
        rb = ga - (W[k1 + 1]['s'] - cb / V.RATE) - MARGIN if k1 + 1 < len(W) else 0.0
        ins = np.concatenate([tone(a, ra), clip, tone(a, rb)])
        out = np.concatenate([a[:ca], ins, a[cb:]])
        t0 = ca / V.RATE + max(0.0, ra)
        shift_from, delta = k1 + 1, (len(ins) - (cb - ca)) / V.RATE
        removed = (k0, k1 + 1)
    for w in new:
        w['s'], w['e'] = round(w['s'] + t0, 3), round(w['e'] + t0, 3)
    new[-1]['para_end'] = kind in ('append', 'replace')
    if kind == 'after':
        new[-1].pop('para_end', None)
    tail = [dict(w, s=round(w['s'] + delta, 3), e=round(w['e'] + delta, 3)) for w in W[shift_from:]]
    d['words'] = W[:removed[0]] + new + tail
    d['duration'] = round(len(out) / V.RATE, 3)
    for p in d.get('pauses', []):                               # tools/pause.py's record of the beats already in
        if p['at'] > (pe if kind != 'replace' else W[k0]['s']):
            p['at'] = round(p['at'] + delta, 3)
    d.setdefault('patches', []).append({'kind': kind, 'text': text, 'at': round(t0, 3), 'len': round(L, 3),
                                        'shift': round(delta, 3), 'from_word': removed[0]})
    write_wav(wp, out)
    json.dump(d, open(jp, 'w', encoding='utf-8'), indent=0, ensure_ascii=False)
    # the script, so the text and a future one-take re-voice include the line
    if kind == 'append':
        paras.append(text)
    elif kind == 'after':
        paras[pi] = paras[pi].replace(anchor, anchor + ' ' + text, 1)
    else:
        paras[pi] = text
    open(tpath, 'w', encoding='utf-8').write('\n\n'.join(p.strip() for p in paras) + '\n')
    print(f'{stem}: {kind} {L:.2f}s line at {t0:.2f}s; later words shift {delta:+.2f}s; duration {d["duration"]:.2f}s')
    # its [beat] marks: tools/pause.py's 0.6 s, as tools/beats.py does after a voicing
    for m in re.finditer(r'\[(?:beat|pause)\]', text, re.I):
        phrase = ' '.join(re.sub(r'\[[^\]]*\]', ' ', text[m.end():]).split()[:3])
        subprocess.run([sys.executable, os.path.join(HERE, 'pause.py'), stem, phrase, '0.6'], check=True)


if __name__ == '__main__':
    V.env()
    want = sys.argv[1:]
    for stem, kind, anchor, text in PATCHES:
        if not want or any(stem.startswith(w) for w in want):
            patch(stem, kind, anchor, text)
