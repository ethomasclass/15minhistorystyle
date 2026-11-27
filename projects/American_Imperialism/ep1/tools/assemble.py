"""Ep 1 assembly: builds the whole episode from the edit list ep1/edit/EDL.json.

Each chapter is laid on its narration (public/audio/<chapter>.wav). Shots start on a word ("at": a phrase looked up in the
chapter's words.json, or seconds) and run until the next shot starts. A shot plays its clip from "in" (seconds, or
computed from "anchor": the narration time the clip's frame 0 was keyed to), at "speed", and holds its last frame if it
runs out. A shot with "slate" instead of "src" is a titled placeholder card, so gaps show on screen and can't be missed.
Music cues are laid per chapter with fades; "silence" windows cut the music to nothing (the Declaration line, humor cuts).
A {"type": "clip"} entry drops in a finished piece with its own sound (the channel intro).

  python tools/assemble.py                 the whole episode -> renders/ep1_assembly.mp4
  python tools/assemble.py ch03 ch04       only those chapters (each -> build/assembly/<chapter>.mp4), no full join
  python tools/assemble.py --list          print every shot's resolved times (a check, renders nothing)
  python tools/assemble.py --full          1080p, slower encode (default is a 720p review cut)
"""
import json, os, re, subprocess, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
EP = os.path.abspath(os.path.join(HERE, '..'))
EDL = os.path.join(EP, 'edit', os.environ.get('EDL', 'EDL.json'))           # EDL=EDL.ch04_cut.json for a variant
BUILD = os.path.join(EP, 'build', os.environ.get('BUILD_DIR', 'assembly'))
FONT = 'C\\:/Windows/Fonts/consola.ttf' if os.name == 'nt' else '/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf'
FPS = 30
PREVIEW = '--full' not in sys.argv           # default: 720p review cut; --full for 1080p
W, H = (1280, 720) if PREVIEW else (1920, 1080)
ENC = (['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '23'] if PREVIEW
       else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18'])
ENC += ['-pix_fmt', 'yuv420p', '-r', str(FPS)]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode:
        sys.stderr.write(' '.join(map(str, cmd))[:2000] + '\n' + r.stderr[-3000:])
        raise SystemExit(f'ffmpeg failed ({r.returncode})')
    return r.stdout


def probe_dur(p):
    return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p]).strip())


def _norm(w):
    w = unicodedata.normalize('NFC', w).replace('’', "'").replace('ʻ', '').replace("'", '')
    return re.sub(r'[^\w$]', '', w).lower()


class Words:
    def __init__(self, stem):
        self.w = json.load(open(os.path.join(EP, 'public', 'audio', stem + '.words.json'), encoding='utf-8'))['words']
        self.toks = [_norm(x['w']) for x in self.w]

    def find(self, phrase, k=1):
        p = [t for t in (_norm(x) for x in phrase.split()) if t]
        n = 0
        for i in range(len(self.toks) - len(p) + 1):
            if self.toks[i:i + len(p)] == p:
                n += 1
                if n == k:
                    return i, i + len(p) - 1
        raise KeyError(f'phrase not found: "{phrase}" (k={k})')

    def at(self, phrase, k=1):
        return self.w[self.find(phrase, k)[0]]['s']

    def end(self, phrase, k=1):
        return self.w[self.find(phrase, k)[1]]['e']


def src_path(cfg, s):
    root, _, rel = s.partition(':')
    return os.path.normpath(os.path.join(cfg['roots'][root], rel)) if rel else os.path.normpath(os.path.join(EP, s))


def when(v, words, tl, k=1):
    """a time on the chapter timeline: number = narration seconds, "phrase" = its first word, "end:phrase" = its last
    word's end, "phrase@k" = k-th occurrence, "...+0.3" / "...-0.2" = offset (timeline seconds); tl maps narration
    time to timeline time (lead-in and inserted silences); "end" handled by the caller"""
    if isinstance(v, (int, float)):
        return tl(v)
    m = re.match(r'^(.*?)([+-]\d+(?:\.\d+)?)?$', v.strip())
    body, off = m.group(1).strip(), float(m.group(2) or 0)
    use_end = body.startswith('end:')
    if use_end:
        body = body[4:]
    if '@' in body:
        body, k = body.rsplit('@', 1)
        k = int(k)
    t = words.end(body, k) if use_end else words.at(body, k)
    return tl(t) + off


# ---------------------------------------------------------------- pieces
def slate(out, dur, title, sub=''):
    def esc(s):
        return s.replace('\\', '\\\\').replace(':', '\\:').replace("'", "’").replace('%', '\\%')
    sc = W / 1920
    vf = (f"drawbox=x=0:y=0:w=iw:h=ih:color=0x161412:t=fill,"
          f"drawbox=x={int(80*sc)}:y={int(80*sc)}:w={int(1760*sc)}:h={int(920*sc)}:color=0xff6f61@0.9:t={max(2,int(4*sc))},"
          f"drawtext=fontfile='{FONT}':text='PLACEHOLDER':fontcolor=0xff6f61:fontsize={int(40*sc)}:x=(w-text_w)/2:y={int(330*sc)},"
          f"drawtext=fontfile='{FONT}':text='{esc(title)}':fontcolor=0xefe5cc:fontsize={int(54*sc)}:x=(w-text_w)/2:y={int(450*sc)}")
    if sub:
        for i, line in enumerate(wrap(sub, 70)):
            vf += (f",drawtext=fontfile='{FONT}':text='{esc(line)}':fontcolor=0x9fd8cf:fontsize={int(30*sc)}"
                   f":x=(w-text_w)/2:y={int((560 + 44 * i)*sc)}")
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'color=c=0x161412:s={W}x{H}:r={FPS}:d={dur:.3f}',
         '-vf', vf, '-t', f'{dur:.3f}'] + ENC + [out])


def wrap(s, n):
    out, line = [], ''
    for w in s.split():
        if len(line) + len(w) + 1 > n:
            out.append(line)
            line = w
        else:
            line = (line + ' ' + w).strip()
    return out + ([line] if line else [])


def _chain(cin, out_s, speed, pad_start=0.0):
    """the clip from cin (to out_s, clip time) at speed, scaled into the frame; first frame held pad_start s before it
    (a dissolve that reaches back before the clip starts) and the last frame held for as long as the slot needs"""
    tr = f"trim=duration={max(0.04, (out_s - max(0.0, cin))):.3f}," if out_s is not None else ''
    st = f"tpad=start_mode=clone:start_duration={pad_start:.3f}," if pad_start > 0 else ''
    return (f"{tr}setpts=(PTS-STARTPTS)/{speed},fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease:flags=lanczos,"
            f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x111111,setsar=1,{st}"
            f"tpad=stop_mode=clone:stop_duration=600")


def _avail(path, cin, out_s, speed):
    """seconds of real picture the clip gives from cin (before its last frame would be held)"""
    if path.lower().endswith(('.png', '.jpg', '.jpeg')):
        return 1e9
    end = out_s if out_s is not None else probe_dur(path)
    return max(0.0, (end - max(0.0, cin)) / speed)


def _hold_push(nf, hold_from, amt):
    """RECUT_PLAN c2: over the held tail a dead freeze becomes a slow push (scale 1 -> 1+amt, ease-out cubic, centred)"""
    if amt <= 0 or hold_from >= nf / FPS - 0.1:
        return ''
    h0, h1 = hold_from, nf / FPS
    e = f"(1-pow(1-clip((t-{h0:.3f})/{h1 - h0:.3f},0,1),3))"
    return (f",scale=w='trunc(iw*(1+{amt}*{e})/2)*2':h='trunc(ih*(1+{amt}*{e})/2)*2':eval=frame:flags=bicubic,"
            f"crop={W}:{H}")


def shot(out, path, nf, cin=0.0, speed=1.0, label='', out_s=None, under=None, pad_start=0.0, hold_push=0.0):
    """nf frames of path from cin (to out_s, clip time), at speed, scaled to the frame, last frame held if it runs short
    (slowly pushed in when hold_push is set); under=(path, cin, out_s): another clip composited beneath (this one alpha)"""
    sc = W / 1920
    label = label.replace('\\', '').replace(':', '\\:').replace("'", '’')
    lab = (f",drawtext=fontfile='{FONT}':text='{label}':fontcolor=0xff6f61:fontsize={int(24*sc)}:box=1:boxcolor=0x000000@0.6"
           f":boxborderw={int(8*sc)}:x=w-text_w-{int(120*sc)}:y={int(80*sc)}") if label else ''
    still = path.lower().endswith(('.png', '.jpg', '.jpeg'))
    pre = ['-loop', '1', '-framerate', str(FPS)] if still else []
    ins = ['-ss', f'{max(0.0, cin):.3f}'] + pre + ['-i', path]
    hp = _hold_push(nf, pad_start + _avail(path, cin, out_s, speed), hold_push) if hold_push else ''
    frames = ['-frames:v', str(nf)]
    if under:
        up, ucin, uout = under
        ins += ['-ss', f'{max(0.0, ucin):.3f}', '-i', up]
        fc = (f"[1:v]{_chain(ucin, uout, speed, pad_start)},format=yuv420p[b];"
              f"[0:v]{_chain(cin, out_s, speed, pad_start)},format=rgba[t];[b][t]overlay=format=auto,format=yuv420p{hp}{lab}[v]")
        run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', fc, '-map', '[v]', '-an'] + frames + ENC + [out])
        return
    vf = _chain(cin, out_s, speed, pad_start) + ',format=yuv420p' + hp + lab
    run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-an', '-vf', vf] + frames + ENC + [out])


def slate_frames(out, nf, title, sub=''):
    slate(out, nf / FPS, title, sub)


def concat(parts, out, with_audio=False):
    lst = out + '.txt'
    with open(lst, 'w', encoding='utf-8') as f:
        for p in parts:
            f.write(f"file '{p.replace(os.sep, '/')}'\n")
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out])


# ---------------------------------------------------------------- chapters
def resolve(cfg, ch):
    """A chapter's timeline. "span": [n0, n1] makes the chapter a part of its narration file ("stem"), so one chapter of
    narration can be two assembly units with a logo break between them (CHUNKING_REVIEW: ch 6). Narration times in the
    EDL stay as the file's own seconds either way."""
    stem = ch.get('stem', ch['name'])
    words = Words(stem)
    wav = os.path.join(EP, 'public', 'audio', stem + '.wav')
    n0, n1 = ch.get('span', [0.0, None])
    if n1 is None:
        n1 = probe_dur(wav)
    pre = ch.get('pre', 0.0)
    gaps = sorted(g for g in ch.get('gaps', []) if n0 <= g[0] < n1)   # [narration time, seconds of silence inserted there]
    tl = lambda n: pre + (n - n0) + sum(g for a, g in gaps if n >= a - 1e-6)

    def untl(t):                                  # timeline -> narration time (held still inside a gap)
        n = t - pre + n0
        for a, g in gaps:
            if n >= a + g:
                n -= g
            elif n > a:
                n = a
        return n
    wdur = n1 - n0
    last = max([w['e'] for w in words.w if n0 <= w['s'] < n1] or [n0])
    if 'dur' in ch:
        dur = ch['dur']
    elif 'tail' in ch:                             # RECUT_PLAN c3: the held tail after the last word, then the dip
        dur = tl(last) + ch['tail'] + ch.get('fade_out', 0.0)
    else:
        dur = pre + wdur + sum(g for _, g in gaps) + ch.get('post', 1.2)
    NF = int(round(dur * FPS))                     # c7: frame-quantised: every boundary on a whole frame
    dur = NF / FPS
    shots = []
    for s in ch['shots']:
        t = 0.0 if s['at'] in (0, 'start') else when(s['at'], words, tl)
        shots.append(dict(s, t=t, f0=max(0, int(round(t * FPS)))))
    shots.sort(key=lambda s: s['f0'])

    def clip_in(s, a_key='anchor'):
        a = s[a_key]
        if s.get('gapped'):                       # the clip was built with the inserted silence in it
            return (s['t'] - when(a, words, tl)) * s.get('speed', 1.0)
        n_a = a if isinstance(a, (int, float)) else untl(when(a, words, tl))
        return (untl(s['f0'] / FPS) - n_a) * s.get('speed', 1.0)
    for i, s in enumerate(shots):
        s['f1'] = shots[i + 1]['f0'] if i + 1 < len(shots) else NF
        s['d'] = (s['f1'] - s['f0']) / FPS
        if 'src' in s:
            s['cin'] = clip_in(s) if 'anchor' in s else s.get('in', 0.0)
            if 'under' in s:
                u = s['under']
                s['ucin'] = clip_in(dict(u, t=s['t'], f0=s['f0'])) if 'anchor' in u else u.get('in', 0.0)
    music = []
    for m in ch.get('music', []):
        a = 0.0 if m.get('from', 'start') == 'start' else when(m['from'], words, tl)
        b = dur if m.get('to', 'end') == 'end' else when(m['to'], words, tl)
        music.append(dict(m, a=a, b=b))
    sil = [(when(a, words, tl), when(b, words, tl)) for a, b in ch.get('silence', [])]
    ovl = []                                      # stills laid over the chapter (the subscribe note): fade in, hold, fade out
    for o in ch.get('overlays', []):
        a = 0.0 if o['at'] in (0, 'start') else when(o['at'], words, tl)
        b = dur if o.get('to', 'end') == 'end' else when(o['to'], words, tl)
        ovl.append(dict(o, a=a, b=b))
    return dict(ch, words=words, wav=wav, pre=pre, dur=dur, NF=NF, shots=shots, musicr=music, sil=sil, gaps=gaps,
                wdur=wdur, ovl=ovl, n0=n0, n1=n1, last=tl(last))


def build_chapter(cfg, R):
    d = os.path.join(BUILD, R['name'])
    os.makedirs(d, exist_ok=True)
    live = [s for s in R['shots'] if s['f1'] > s['f0']]
    # c1 dissolves: a shot with "xfade" X is built X/2 earlier (reaching back into its clip, or holding its first frame)
    # and the shot before it X/2 longer; the joins then overlap by X and cross-fade, so the chapter's length is unchanged
    xf = [int(round(s.get('xfade', 0.0) * FPS / 2)) if i else 0 for i, s in enumerate(live)]
    for i in range(1, len(live)):                 # a dissolve can't be longer than either shot
        xf[i] = min(xf[i], (live[i]['f1'] - live[i]['f0']) // 2, (live[i - 1]['f1'] - live[i - 1]['f0']) // 2)
    runs, parts = [], []
    for i, s in enumerate(live):
        ext_in = xf[i]
        ext_out = xf[i + 1] if i + 1 < len(live) else 0
        nf = s['f1'] - s['f0'] + ext_in + ext_out
        p = os.path.join(d, f'{i:03d}.mp4')
        if 'src' in s:
            path = src_path(cfg, s['src'])
            sp = s.get('speed', 1.0)
            cin = s['cin'] - ext_in / FPS * sp
            pad = max(0.0, -cin / sp)
            under = None
            if 'under' in s:
                under = (src_path(cfg, s['under']['src']), s['ucin'] - ext_in / FPS * sp, s['under'].get('out'))
            shot(p, path, nf, cin, sp, s.get('label', ''), s.get('out'), under, pad_start=pad, hold_push=s.get('hold_push', 0.0))
        else:
            slate_frames(p, nf, s['slate'], s.get('sub', ''))
        if ext_in and parts:
            runs.append((parts, xf[i]))
            parts = []
        parts.append(p)
    runs.append((parts, 0))
    vid = os.path.join(d, 'video.mp4')
    if len(runs) == 1:
        concat(runs[0][0], vid)
    else:
        rfiles = []
        for k, (ps, _) in enumerate(runs):
            rf = os.path.join(d, f'run{k:02d}.mp4')
            concat(ps, rf)
            rfiles.append(rf)
        ins, fc, acc, last = [], [], 0, '[0:v]'
        for k, rf in enumerate(rfiles):
            ins += ['-i', rf]
        acc = probe_frames(rfiles[0])
        for k in range(1, len(rfiles)):
            D = 2 * runs[k - 1][1]                 # frames of overlap at this join
            off = (acc - D) / FPS
            fc.append(f"{last}[{k}:v]xfade=transition=fade:duration={D / FPS:.4f}:offset={off:.4f}[x{k}]")
            last = f'[x{k}]'
            acc = acc + probe_frames(rfiles[k]) - D
        run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fc), '-map', last, '-frames:v', str(R['NF'])]
            + ENC + [vid])
    aud = os.path.join(d, 'audio.wav')
    mix_chapter(cfg, R, aud)
    out = os.path.join(BUILD, R['name'] + '.mp4')
    fi, fo, D = R.get('fade_in', 0.0), R.get('fade_out', 0.0), R['dur']
    # (Nov 26) a cue carried across the join keeps going: the picture dips, the sound doesn't (it blipped into the end screen)
    if any(m.get('carry_out') for m in R['musicr']):
        fo = 0.0
    if any(m.get('carry_in') for m in R['musicr']):
        fi = 0.0
    # the chapter's own audio with its dips, kept as PCM for the final join (c6)
    af = ','.join(([f'afade=t=in:d={fi}'] if fi else []) + ([f'afade=t=out:st={D - fo:.3f}:d={fo}'] if fo else [])) or 'anull'
    run(['ffmpeg', '-y', '-v', 'error', '-i', aud, '-af', af, '-t', f'{D:.4f}', '-c:a', 'pcm_s16le', '-ar', '48000',
         '-ac', '2', os.path.join(BUILD, R['name'] + '.wav')])
    ins, fc, last = ['-i', vid, '-i', aud], [], '[0:v]'
    for j, o in enumerate(R['ovl']):
        ins += ['-loop', '1', '-framerate', str(FPS), '-i', src_path(cfg, o['png'])]
        k, f_ = 2 + j, o.get('fade', 0.3)
        fc.append(f"[{k}:v]scale={W}:{H},format=rgba,fade=t=in:st={o['a']:.3f}:d={f_}:alpha=1,"
                  f"fade=t=out:st={max(o['a'], o['b'] - f_):.3f}:d={f_}:alpha=1[o{j}];"
                  f"{last}[o{j}]overlay=shortest=1:enable='between(t,{o['a']:.3f},{o['b']:.3f})'[w{j}]")
        last = f'[w{j}]'
    vf = []
    if fi:
        vf.append(f'fade=t=in:st=0:d={fi}')
    if fo:
        vf.append(f'fade=t=out:st={D - fo:.3f}:d={fo}')
    fc.append(f"{last}{','.join(vf) or 'null'},format=yuv420p[v]")
    fc.append(f'[1:a]{af}[a]')
    run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]',
         '-frames:v', str(R['NF'])] + ENC + ['-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-t', f"{D:.4f}", out])
    return out


def probe_frames(p):
    return int(run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                    'stream=nb_read_packets', '-of', 'csv=p=0', p]).strip())


_LUFS_CACHE = os.path.join(BUILD, 'cue_lufs.json')


def cue_lufs(path, cin, dur):
    """integrated loudness of the part of a cue that's used (cached in build/<BUILD_DIR>/cue_lufs.json)"""
    import json as _j
    c = _j.load(open(_LUFS_CACHE)) if os.path.exists(_LUFS_CACHE) else {}
    k = f'{os.path.basename(path)}|{cin:.2f}|{dur:.1f}|{os.path.getmtime(path):.0f}'
    if k not in c:
        o = subprocess.run(['ffmpeg', '-hide_banner', '-ss', f'{cin:.3f}', '-t', f'{max(dur, 3.0):.3f}', '-i', path, '-af', 'ebur128',
                            '-f', 'null', '-'], capture_output=True, text=True).stderr
        c[k] = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', o)[-1])
        _j.dump(c, open(_LUFS_CACHE, 'w'), indent=0)
    return c[k]


def mix_chapter(cfg, R, out):
    """narration plus each music cue (trimmed, delayed, faded, silenced in the windows) -> 48 kHz stereo wav"""
    ins = ['-f', 'lavfi', '-t', f"{R['dur']:.4f}", '-i', 'anullsrc=r=48000:cl=stereo', '-i', R['wav']]
    # the narration in pieces (its span), split at each inserted silence and pushed later by the silences before it
    cuts = [R['n0']] + [a for a, _ in R['gaps']] + [R['n1']]
    nv = len(cuts) - 1
    fl = [f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume={R.get('voice_gain', 1.0)},asplit={nv}" + ''.join(f'[n{i}]' for i in range(nv))]
    mix = ['[0:a]']
    beds, sfxs = [], []
    shift = R['pre']
    for i in range(nv):
        fl.append(f"[n{i}]atrim=start={cuts[i]:.4f}:end={cuts[i + 1]:.4f},asetpts=PTS-STARTPTS,"
                  f"adelay={int(round((cuts[i] - R['n0'] + shift) * 1000))}:all=1[v{i}]")
        mix.append(f'[v{i}]')
        if i < len(R['gaps']):
            shift += R['gaps'][i][1]
    for j, m in enumerate(R['musicr']):
        ins += ['-i', os.path.join(cfg['roots']['music'], m['cue'] + '.mp3')]
        k = j + 2                                 # input index: 0 silence, 1 narration, then the cues
        L = m['b'] - m['a']
        fi = 0.0 if m.get('carry_in') else m.get('fade_in', 0.6)       # c5: a carried cue runs on through the join
        fo = 0.0 if m.get('carry_out') else m.get('fade_out', 1.0)
        vol = m.get('vol', 0.15)
        MX = cfg.get('mix', {})
        if MX.get('music_lufs') is not None and not m.get('sfx'):      # (Nov 26) every bed at one level; 'trim' in dB per cue
            vol = 10 ** ((MX['music_lufs'] + m.get('trim', 0.0) - cue_lufs(os.path.join(cfg['roots']['music'], m['cue'] + '.mp3'),
                                                                             m.get('cue_in', 0.0), L)) / 20)
        expr = f"{vol}"
        for a, b in R['sil']:                     # music drops out (fast fade) inside each silence window
            if b > m['a'] and a < m['b']:
                a0, b0 = a - m['a'], b - m['a']
                expr += f"*(1-clip((t-({a0:.3f}-0.08))/0.08,0,1)*clip((({b0:.3f}+0.25)-t)/0.25,0,1))"
        if m.get('lift', 1.0) != 1.0 and not cfg.get('mix', {}).get('no_lift'):             # c4: the bed lifts in the tail, 0.3 s after the last word, over 0.6 s
            L0 = R['last'] + 0.3 - m['a']
            expr += f"*(1+({m['lift']}-1)*clip((t-{L0:.3f})/0.6,0,1))"
        fades = (f",afade=t=in:d={fi}" if fi else '') + (f",afade=t=out:st={max(0.0, L - fo):.3f}:d={fo}" if fo else '')
        fl.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=start={m.get('cue_in', 0.0):.3f}:duration={L:.3f},"
                  f"asetpts=PTS-STARTPTS,volume='{expr}':eval=frame{fades},"
                  f"adelay={int(round(m['a'] * 1000))}:all=1[m{j}]")
        (sfxs if m.get('sfx') else beds).append(f'[m{j}]')
    MX = cfg.get('mix', {})
    vox = [x for x in mix if x.startswith('[v')]
    if beds and MX.get('duck'):                # (Nov 26) the beds duck under the voice, and come back in the pauses
        fl.append(''.join(vox) + f"amix=inputs={len(vox)}:normalize=0,asplit=2[vx][k0];[k0]apad[key]")   # padded: the ducker would stop when the voice ends
        fl.append(''.join(beds) + f"amix=inputs={len(beds)}:normalize=0[bed]")
        thr = 10 ** (MX.get('duck_thresh_db', -32) / 20)
        fl.append(f"[bed][key]sidechaincompress=threshold={thr:.5f}:ratio={MX.get('duck_ratio', 2)}:attack={MX.get('duck_attack', 40)}:"
                  f"release={MX.get('duck_release', 600)}:knee=4[bedd]")
        mix = ['[0:a]', '[vx]', '[bedd]'] + sfxs
    else:
        mix = mix + beds + sfxs
    fl.append(''.join(mix) + f"amix=inputs={len(mix)}:normalize=0:duration=first[out]")
    run(['ffmpeg', '-y', '-v', 'error'] + ins + ['-filter_complex', ';'.join(fl), '-map', '[out]', '-t', f"{R['dur']:.4f}",
                                                 '-c:a', 'pcm_s16le', out])


def build_clip(cfg, e, idx):
    out = os.path.join(BUILD, f'clip_{idx:02d}.mp4')
    path = src_path(cfg, e['src'])
    vf = (f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p")
    nf = int(round(probe_dur(path) * FPS))
    run(['ffmpeg', '-y', '-v', 'error', '-i', path, '-vf', vf, '-frames:v', str(nf), '-af',
         f"aresample=48000,aformat=channel_layouts=stereo,volume={e.get('vol', 1.0)}"]
        + ENC + ['-c:a', 'aac', '-b:a', '256k', out])
    run(['ffmpeg', '-y', '-v', 'error', '-i', path, '-vn', '-af', f"aresample=48000,aformat=channel_layouts=stereo,volume={e.get('vol', 1.0)},"
         f"apad=whole_dur={nf / FPS:.4f}", '-t', f'{nf / FPS:.4f}', '-c:a', 'pcm_s16le', out[:-4] + '.wav'])
    return out


def main():
    cfg = json.load(open(EDL, encoding='utf-8'))
    cfg['roots'] = {k: os.path.normpath(v if os.path.isabs(v) else os.path.join(EP, v)) for k, v in cfg['roots'].items()}
    want = [a for a in sys.argv[1:] if not a.startswith('--')]
    os.makedirs(BUILD, exist_ok=True)
    seq = cfg['sequence']
    if '--list' in sys.argv:
        T = 0.0
        for e in seq:
            if e['type'] == 'clip':
                d = probe_dur(src_path(cfg, e['src']))
                print(f'{fmt(T)}  [clip] {e["src"]} ({d:.1f} s)')
                T += d
                continue
            R = resolve(cfg, e)
            print(f'\n{fmt(T)}  == {R["name"]} ({R["dur"]:.2f} s)')
            for s in R['shots']:
                what = s.get('src', 'SLATE: ' + s.get('slate', ''))
                extra = f' in {s["cin"]:.2f}' if 'src' in s else ''
                hold = ''
                if 'src' in s:
                    av = _avail(src_path(cfg, s['src']), s['cin'], s.get('out'), s.get('speed', 1.0))
                    if av < s['d'] - 0.05:
                        hold = f'  HOLD {s["d"] - av:.2f} s' + (' (push)' if s.get('hold_push') else '')
                xf = f'  xfade {s["xfade"]}' if s.get('xfade') else ''
                print(f'   {fmt(T + s["t"])} +{s["d"]:5.1f}s  {what}{extra}{xf}{hold}  <- {s["at"]}')
            for m in R['musicr']:
                print(f'   music {m["cue"]} {fmt(T + m["a"])}-{fmt(T + m["b"])} vol {m.get("vol", 0.15)}')
            T += R['dur']
        print(f'\ntotal {fmt(T)}')
        return
    outs = []
    for i, e in enumerate(seq):
        if e['type'] == 'clip':
            if not want:
                outs.append(build_clip(cfg, e, i))
            continue
        if want and not any(e['name'].startswith(w) for w in want):
            continue
        print('building', e['name'], flush=True)
        outs.append(build_chapter(cfg, resolve(cfg, e)))
    if want:
        return
    # c6: video joined on its own; audio joined as PCM (no codec priming at the joins, so carried cues don't click),
    # one loudness pass to -14 LUFS, then muxed
    vl, al = os.path.join(BUILD, 'joined_v.txt'), os.path.join(BUILD, 'joined_a.txt')
    with open(vl, 'w', encoding='utf-8') as f:
        for p in outs:
            f.write(f"file '{p.replace(os.sep, '/')}'\n")
    with open(al, 'w', encoding='utf-8') as f:
        for p in outs:
            f.write(f"file '{(p[:-4] + '.wav').replace(os.sep, '/')}'\n")
    jv, ja = os.path.join(BUILD, 'joined_v.mp4'), os.path.join(BUILD, 'joined_a.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', vl, '-an'] + ENC + [jv])
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', al, '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11',
         '-ar', '48000', '-c:a', 'pcm_s16le', ja])
    joined = os.path.join(BUILD, 'joined.mp4')
    run(['ffmpeg', '-y', '-v', 'error', '-i', jv, '-i', ja, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
         '-b:a', '256k', '-shortest', joined])
    final = os.path.join(EP, 'renders', 'ep1_assembly_720p.mp4' if PREVIEW else 'ep1_assembly.mp4')
    os.replace(joined, final)
    print('wrote', final, f'({probe_dur(final):.1f} s)')


def fmt(t):
    return f'{int(t // 60)}:{t % 60:05.2f}'


if __name__ == '__main__':
    main()
