"""Re-voice ONE sentence of a recorded chapter (rough cut v2, fix A10: "Cixi" said wrong; Ellis wants SEE-shee) and splice it in at the breaths.

Same narrator and settings as record_all.sh (eleven_v4_turbo, stability 0.75, style 0, own pauses capped 0.25 s), the
neighbouring sentences sent as context so the read stays continuous. Several respellings x seeds are voiced (cached by
request in public/audio/cache); for each take the name is cut out by its own timestamps and transcribed with Scribe on
its own (NARRATION_LOG method: without context a misread comes back as a different word), and the whole sentence too.

  python -X utf8 tools/revoice_line.py try              voice the candidates, transcribe, print a table (-> build/revoice/)
  python -X utf8 tools/revoice_line.py splice <take>    splice take <take> (e.g. 'Tsuh-shee#2') into ch09 (original -> old/)

The splice keeps the chapter's word timings valid: the new sentence is fitted (pitch-preserving atempo, <= 8 %) to the
old sentence's exact span between the two breaths, levelled to the old span's loudness (-18 LUFS chapter, measured),
with 12 ms fades at both cuts. The API key is read from the env file by voice.env() and never printed.
"""
import json, os, re, subprocess, sys, urllib.request, wave
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EP3 = os.path.abspath(os.path.join(HERE, '..'))
os.environ.update(VOICE_ENV=os.path.join(EP3, '..', 'ep1', '.env'), ELEVEN_MODEL='eleven_v4_turbo', VOICE_STABILITY='0.75',
                  VOICE_STYLE='0', VOICE_MAX_PAUSE='0.25', PYTHONUTF8='1')
sys.path.insert(0, HERE)
import voice  # noqa: E402

AUD = os.path.join(EP3, 'public', 'audio')
WORK = os.path.join(EP3, 'build', 'revoice')
STEM = 'ch09_the_siege'
SENT = "In June of 1900, China's ruler, the Empress Dowager Cixi, took the Boxers' side and declared war on the foreign powers."
PREV = ("In 1899, a movement rose out of that misery, and the West called its members the Boxers, because they practiced "
        "martial arts. The Boxers blamed the foreigners, and they attacked missionaries, Chinese Christians, churches and "
        "railway stations.")
NEXT = "For fifty-five days, the Boxers and Chinese troops kept the foreign diplomats of Beijing trapped inside their walled neighborhood."
FIRST, LAST = 'In June of', 'foreign powers.'          # the sentence's first words / last words in the chapter
SPELL = ['See-shee', 'See shee', 'Seeshee']          # Ellis (Dec 2, later): SEE-shee (earlier try: Tsuh-shee, TSUH-shee, Tsuh shee, Tzuh-shee, Tsuh-shi)
SEEDS = [1, 2, 3]


def stt(path):
    data = open(path, 'rb').read()
    b = '----revoice' + str(len(data))
    body = (f'--{b}\r\nContent-Disposition: form-data; name="model_id"\r\n\r\nscribe_v1\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="language_code"\r\n\r\neng\r\n'
            f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="c.wav"\r\nContent-Type: audio/wav\r\n\r\n'
            ).encode() + data + f'\r\n--{b}--\r\n'.encode()
    req = urllib.request.Request('https://api.elevenlabs.io/v1/speech-to-text', data=body, method='POST',
                                 headers={'xi-api-key': os.environ['ELEVENLABS_API_KEY'],
                                          'Content-Type': f'multipart/form-data; boundary={b}'})
    try:
        return json.loads(urllib.request.urlopen(req, timeout=120).read()).get('text', '').strip()
    except urllib.error.HTTPError as e:
        return f'(stt error {e.code})'


def write(path, a, rate=voice.RATE):
    with wave.open(path, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(rate)
        w.writeframes(np.clip(a, -32768, 32767).astype('<i2').tobytes())


def take(spell, seed):
    voice.PRONOUNCE['Cixi'] = spell
    os.environ['VOICE_TAKE'] = str(seed)
    pcm, chars = voice.eleven(voice.spoken(SENT), voice.spoken(PREV), voice.spoken(NEXT))
    pcm, chars = voice.tighten(pcm, chars, 0.25)
    a = np.frombuffer(pcm, np.int16).astype(np.float64)
    txt = ''.join(c for c, _, _ in chars)
    k = txt.find(spell.split()[0])
    k2 = k + len(spell)
    n0, n1 = chars[k][1], chars[k2 - 1][2]
    # first / last sound of the sentence (chars), so the take can be trimmed to speech
    # the speech span by level (the char timestamps run ~0.4 s past the last sound): 10 ms RMS over -45 dBFS
    win = voice.RATE // 100
    r = np.sqrt((a[:len(a) // win * win].reshape(-1, win) ** 2).mean(1)) / 32768
    on = np.where(20 * np.log10(r + 1e-9) > -45)[0]
    s0, s1 = on[0] * win / voice.RATE, (on[-1] + 1) * win / voice.RATE
    return a, (n0, n1), (s0, s1)


def lufs(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', path, '-af', 'ebur128', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


def cmd_try():
    voice.env()
    os.makedirs(WORK, exist_ok=True)
    rows = []
    for sp in SPELL:
        for sd in SEEDS:
            a, (n0, n1), (s0, s1) = take(sp, sd)
            tag = f'{sp}#{sd}'
            safe = re.sub(r'[^A-Za-z0-9#-]', '_', tag).replace('#', '_s')
            R = voice.RATE
            full = os.path.join(WORK, safe + '.wav')
            write(full, a[max(0, int((s0 - 0.05) * R)):int((s1 + 0.1) * R)])
            name = os.path.join(WORK, safe + '_name.wav')
            write(name, a[max(0, int((n0 - 0.08) * R)):int((n1 + 0.12) * R)])
            rows.append((tag, s1 - s0, n1 - n0, stt(name), stt(full)))
            print(f'{tag:14s} sentence {s1 - s0:5.2f} s  name {n1 - n0:4.2f} s  name heard: {rows[-1][3]!r:22s} '
                  f'sentence heard: {rows[-1][4]}', flush=True)
    json.dump(rows, open(os.path.join(WORK, 'takes.json'), 'w'), indent=1)


def cmd_splice(tag):
    voice.env()
    sp, sd = tag.split('#')
    a, _, (s0, s1) = take(sp, int(sd))
    R = voice.RATE
    jp, wp = os.path.join(AUD, STEM + '.words.json'), os.path.join(AUD, STEM + '.wav')
    old = os.path.join(AUD, 'old', STEM + '.take1.wav')
    if not os.path.exists(old):
        import shutil
        shutil.copy2(wp, old)
        shutil.copy2(jp, old.replace('.wav', '.words.json'))
    d = json.load(open(old.replace('.wav', '.words.json')))
    ws = d['words']
    norm = lambda w: re.sub(r'[^a-z0-9]', '', w.lower())
    toks = [norm(w['w']) for w in ws]
    f = [norm(x) for x in FIRST.split()]
    i = next(k for k in range(len(toks)) if toks[k:k + len(f)] == f)
    l = [norm(x) for x in LAST.split()]
    j = next(k for k in range(i, len(toks)) if toks[k:k + len(l)] == l) + len(l) - 1
    # cut points: the quietest 10 ms in each breath (before the first word, after the last)
    with wave.open(old) as w:
        src = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)
    c0 = voice._quietest(src.astype(np.int16), int(ws[i - 1]['e'] * R), int(ws[i]['s'] * R))
    c1 = voice._quietest(src.astype(np.int16), int(ws[j]['e'] * R), int(ws[j + 1]['s'] * R))
    lead, tail = ws[i]['s'] - c0 / R, c1 / R - ws[j]['e']            # keep the same breath either side
    span_speech = ws[j]['e'] - ws[i]['s']
    new = a[int(s0 * R):int(s1 * R)]
    k = (len(new) / R) / span_speech                                  # atempo factor to fit the old speech span
    assert 0.92 <= k <= 1.08, f'take is {k:.3f}x the old span: pick another (would stretch the voice audibly)'
    tmpi, tmpo = os.path.join(WORK, '_in.wav'), os.path.join(WORK, '_fit.wav')
    write(tmpi, new)
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmpi, '-af', f'atempo={k:.5f}', '-ar', str(R), '-ac', '1',
                    '-c:a', 'pcm_s16le', tmpo], check=True)
    with wave.open(tmpo) as w:
        fit = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float64)
    n_sp = int(round(span_speech * R))
    fit = np.pad(fit, (0, max(0, n_sp - len(fit))))[:n_sp]
    # loudness: match the old sentence's span
    oldseg = os.path.join(WORK, '_oldseg.wav')
    write(oldseg, src[int(ws[i]['s'] * R):int(ws[j]['e'] * R)])
    write(tmpo, fit)
    g = lufs(oldseg) - lufs(tmpo)
    fit *= 10 ** (g / 20)
    # breath either side: the original room tone, so the joins sit in the same air
    # the old breaths either side stay as they were (lead = c0..first word, tail = last word..c1); only the speech
    # between is replaced, with 12 ms fades, so the joins sit in the original air
    nl, nt = int(round(lead * R)), c1 - c0 - int(round(lead * R)) - n_sp
    fd = int(0.012 * R)
    fit[:fd] *= np.linspace(0, 1, fd)
    fit[-fd:] *= np.linspace(1, 0, fd)
    oldsp = src[c0 + nl:c0 + nl + n_sp].copy()
    oldsp[fd:-fd] = 0
    oldsp[:fd] *= np.linspace(1, 0, fd)
    oldsp[-fd:] *= np.linspace(0, 1, fd)
    out = src.copy()
    out[c0 + nl:c0 + nl + n_sp] = oldsp + fit
    assert len(out) == len(src) and nt >= 0
    write(wp, out)
    d['revoiced'] = {'sentence': SENT, 'spelled': sp, 'seed': int(sd), 'atempo': round(k, 4), 'gain_db': round(g, 2),
                     'span': [round(c0 / R, 3), round(c1 / R, 3)], 'date': '2026-12-02', 'original': 'old/' + os.path.basename(old)}
    json.dump(d, open(jp, 'w'))
    print(f'spliced {tag}: {c0 / R:.2f}-{c1 / R:.2f} s, atempo {k:.3f}, gain {g:+.1f} dB, '
          f'chapter {lufs(wp):.1f} LUFS; word timings unchanged')


if __name__ == '__main__':
    if sys.argv[1] == 'try':
        cmd_try()
    else:
        cmd_splice(sys.argv[2])
