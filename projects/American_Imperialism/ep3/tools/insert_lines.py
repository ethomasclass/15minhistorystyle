"""Voice NEW narration sentences and insert them into a recorded chapter (v6: the O'Brien beat in ch 8, Ellis approved).

Same narrator and settings as record_all.sh / revoice_line.py (eleven_v4_turbo, stability 0.75, style 0, own pauses capped
0.25 s), each sentence sent with its neighbours as context. Each sentence is trimmed to its speech (level, -45 dBFS),
the pair levelled together to -18 LUFS (level_voice.py's gain + limiter), and inserted at a cut in digital silence
(the chapter's pauses are digital zero, as beats.py makes them), with the chapter's own gap lengths around them:
  before S1: the [pause] gap the chapter already has there (0.86 s), S1 -> S2: a [pause] gap (0.86 s, the O'Brien slot),
  S2 -> next paragraph: the chapter's paragraph gap (0.30 s).
Word timings: ElevenLabs forced alignment of each sentence (voice.forced_align, cached), mapped onto the display words;
every later word, the pauses list and tail_trim are shifted by the inserted length. The original goes to old/ first.
The API key is read from the env file by voice.env() and never printed.

  python -X utf8 tools/insert_lines.py try        voice + transcribe each sentence (-> build/insert/), no change to ch 8
  python -X utf8 tools/insert_lines.py insert     insert into ch08 (idempotent: always rebuilt from old/<stem>.take1.*)
"""
import json, os, re, shutil, subprocess, sys, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
os.environ.update(VOICE_ENV=os.path.join(EP3, '..', 'ep1', '.env'), ELEVEN_MODEL='eleven_v4_turbo', VOICE_STABILITY='0.75',
                  VOICE_STYLE='0', VOICE_MAX_PAUSE='0.25', PYTHONUTF8='1')
sys.path.insert(0, HERE)
import voice  # noqa: E402
from revoice_line import stt  # noqa: E402

AUD = os.path.join(EP3, 'public', 'audio')
WORK = os.path.join(EP3, 'build', 'insert')
STEM = 'ch08_the_war_nobody_named'
PREV = ("The American answer was to burn the villages. In 1902 a Senate committee investigated, and General Robert Hughes "
        "testified that when fighters hid in a village, his men burned every house. A senator asked him about the women and children.")
S1 = "A corporal, Richard O'Brien, told the committee about a village on Panay in December 1899."
S2 = "His captain called the story false."
NEXT = 'Some soldiers also used torture, most often the "water cure," which is now called waterboarding.'
AFTER, BEFORE = 'women and children.', 'Some soldiers also'      # insert between these
GAP_PAUSE, GAP_PARA = 0.86, 0.30                                 # ch 8's own [pause] and paragraph gaps
R = voice.RATE


def say(text, prev, nxt, seed=None):
    if seed:
        os.environ['VOICE_TAKE'] = str(seed)
    else:
        os.environ.pop('VOICE_TAKE', None)
    pcm, chars = voice.eleven(voice.spoken(text), voice.spoken(prev), voice.spoken(nxt))
    pcm, chars = voice.tighten(pcm, chars, 0.25)
    a = np.frombuffer(pcm, np.int16).astype(np.float64)
    win = R // 100
    r = np.sqrt((a[:len(a) // win * win].reshape(-1, win) ** 2).mean(1)) / 32768
    on = np.where(20 * np.log10(r + 1e-9) > -45)[0]
    s0, s1 = max(0, on[0] * win - int(0.04 * R)), min(len(a), (on[-1] + 1) * win + int(0.08 * R))
    x = a[s0:s1].copy()
    f = int(0.008 * R)
    x[:f] *= np.linspace(0, 1, f)
    x[-f:] *= np.linspace(1, 0, f)
    return x


def write(path, a):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
        w.writeframes(np.clip(a, -32768, 32767).astype('<i2').tobytes())


def read(path):
    with wave.open(path) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


def takes():
    voice.env()
    os.makedirs(WORK, exist_ok=True)
    a1 = say(S1, PREV, S2)
    a2 = say(S2, S1, NEXT)
    return a1, a2


def cmd_try():
    a1, a2 = takes()
    for nm, a, txt in (('s1', a1, S1), ('s2', a2, S2)):
        p = os.path.join(WORK, nm + '.wav')
        write(p, a)
        print(f'{nm}: {len(a) / R:.2f} s, heard: {stt(p)}', flush=True)
    # the name and place alone (the NARRATION_LOG method: a misread comes back as a different word)
    al = voice.forced_align(os.path.join(WORK, 's1.wav'), voice.spoken(S1))
    for word in ("O'Brien,", 'Panay', 'eighteen', 'ninety-nine.'):
        hit = [w for w in al if re.sub(r'[^a-z]', '', w[0].lower()) == re.sub(r'[^a-z]', '', word.lower())]
        if hit:
            _, s, e = hit[0]
            p = os.path.join(WORK, 'w_' + re.sub(r'[^a-z]', '', word.lower()) + '.wav')
            write(p, a1[max(0, int((s - 0.08) * R)):int((e + 0.12) * R)])
            print(f'  {word}: {s:.2f}-{e:.2f} s, alone heard: {stt(p)}', flush=True)


def display_words(text, aligned, offset):
    out, j = [], 0
    for w in text.split():
        n = len(voice.spoken(w).split())
        grp = aligned[j:j + n]
        j += n
        out.append({'w': w, 's': round(grp[0][1] + offset, 3), 'e': round(grp[-1][2] + offset, 3)})
    assert j == len(aligned), (j, len(aligned))
    return out


def cmd_insert():
    jp, wp = os.path.join(AUD, STEM + '.words.json'), os.path.join(AUD, STEM + '.wav')
    old = os.path.join(AUD, 'old', STEM + '.take1.wav')
    if not os.path.exists(old):
        shutil.copy2(wp, old)
        shutil.copy2(jp, old.replace('.wav', '.words.json'))
    src = read(old)
    d = json.load(open(old.replace('.wav', '.words.json'), encoding='utf-8'))
    ws = d['words']
    norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    toks = [norm(w['w']) for w in ws]
    b = [norm(x) for x in BEFORE.split()]
    i = next(k for k in range(len(toks)) if toks[k:k + len(b)] == b)       # first word after the insert
    e_prev, s_next = ws[i - 1]['e'], ws[i]['s']
    assert ws[i - 1]['w'] == 'children.', ws[i - 1]['w']
    # the cut: in the digital silence, close enough to the next word that the paragraph gap can be kept
    c = s_next - 0.23
    seg = src[int((c - 0.05) * R):int((c + 0.05) * R)]
    assert np.abs(seg).max() < 50, 'cut is not in silence'
    a1, a2 = takes()
    # level the new speech together to the chapter's voice level
    both = np.concatenate([a1, a2])
    tmp = os.path.join(WORK, '_both.wav')
    write(tmp, both)
    g = -18.0 - lufs(tmp)
    lim = os.path.join(WORK, '_both_l.wav')
    for _ in range(3):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp, '-af', f'volume={g:.2f}dB,alimiter=limit=0.891:attack=3:'
                        'release=60:level=false:latency=true', '-ar', str(R), '-ac', '1', '-c:a', 'pcm_s16le', lim], check=True)
        L = lufs(lim)
        if abs(L + 18.0) <= 0.2:
            break
        g += -18.0 - L
    bl = read(lim)
    a1, a2 = bl[:len(a1)], bl[len(a1):]
    lead = GAP_PAUSE - (c - e_prev)
    tail = GAP_PARA - (s_next - c)
    assert lead >= 0 and tail >= 0, (lead, tail)
    z = lambda s: np.zeros(int(round(s * R)))
    block = np.concatenate([z(lead), a1, z(GAP_PAUSE), a2, z(tail)])
    ic = int(round(c * R))
    out = np.concatenate([src[:ic], block, src[ic:]])
    D = len(block) / R
    write(wp, out)
    # word timings: forced alignment of each sentence alone
    write(os.path.join(WORK, 'l1.wav'), a1)
    write(os.path.join(WORK, 'l2.wav'), a2)
    t1 = c + lead
    t2 = t1 + len(a1) / R + GAP_PAUSE
    w1 = display_words(S1, voice.forced_align(os.path.join(WORK, 'l1.wav'), voice.spoken(S1)), t1)
    w2 = display_words(S2, voice.forced_align(os.path.join(WORK, 'l2.wav'), voice.spoken(S2)), t2)
    w2[-1]['para_end'] = True
    later = []
    for w in ws[i:]:
        w = dict(w)
        w['s'] = round(w['s'] + D, 3)
        w['e'] = round(w['e'] + D, 3)
        later.append(w)
    d['words'] = ws[:i] + w1 + w2 + later
    d['duration'] = round(len(out) / R, 3)
    ps = []
    for p in d.get('pauses', []):
        p = dict(p)
        if p['before'] == BEFORE:
            p['before'] = 'A corporal, Richard'       # the hearing slot: now before the O'Brien lines
        elif p['at'] > c:
            p['at'] = round(p['at'] + D, 3)
        ps.append(p)
    ps.append({'before': 'His captain called', 'sec': 0.6, 'at': round(w1[-1]['e'] + 0.13, 3)})
    d['pauses'] = sorted(ps, key=lambda p: p['at'])
    if 'tail_trim' in d:
        d['tail_trim'] = {k: (round(v + D, 3) if k in ('last_word_end', 'fade_start', 'was') else v) for k, v in d['tail_trim'].items()}
    d['inserted'] = {'after': AFTER, 'sentences': [S1, S2], 'at': round(c, 3), 'sec': round(D, 3), 'gain_db': round(g, 2),
                     'date': '2026-12-03', 'original': 'old/' + os.path.basename(old)}
    json.dump(d, open(jp, 'w'))
    print(f'inserted {D:.2f} s at {c:.2f} s: S1 {w1[0]["s"]:.2f}-{w1[-1]["e"]:.2f}, S2 {w2[0]["s"]:.2f}-{w2[-1]["e"]:.2f}; '
          f'"Some" now {later[0]["s"]:.2f} (was {s_next:.2f}); chapter {lufs(wp):.1f} LUFS, {d["duration"]:.2f} s')
    print('heard (1.5 s before to 2 s after):', stt(_clip(wp, c - 1.5, c + D + 2.0)))


def _clip(wp, a, b):
    p = os.path.join(WORK, '_check.wav')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', wp, p], check=True)
    return p


if __name__ == '__main__':
    {'try': cmd_try, 'insert': cmd_insert}[sys.argv[1]]()
