"""Count narration words per chunk in SCRIPT.md and report the voice-rule metrics (VOICE_STUDY.md section 6).
Ep 3 version of ep2/script/count_words.py, plus voiced testimony.
Narration = plain paragraphs under a '## N | Title' heading. Lines starting with '>', '**', '|', '#', '`', '-' are not voiced.
Lines starting 'VOICE (' are testimony read by another voice: counted separately (at 150 wpm), left out of the narration
metrics and the we/our checks.
Usage: python count_words.py [SCRIPT.md]"""
import re, sys, statistics, os

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SCRIPT.md')
text = open(path, encoding='utf-8').read()
chunks, cur = [], None
for line in text.splitlines():
    m = re.match(r'## (\d+) \| (.+)', line)
    if m:
        cur = [m.group(1), m.group(2), [], []]
        chunks.append(cur)
        continue
    if line.startswith('## '):
        cur = None
        continue
    if cur is None or not line.strip():
        continue
    if line.startswith('VOICE ('):
        cur[3].append(re.sub(r'^VOICE \([^)]*\):\s*', '', line.strip()))
        continue
    if line[0] in '>|#`-' or line.startswith('**') or line.strip() == '---':
        continue
    cur[2].append(line.strip())


def clean(s):
    s = re.sub(r'\[(beat|pause)\]', ' ', s)
    return re.sub(r'[*{}]', '', s)


def wc(s):
    return len(re.findall(r"[A-Za-z0-9ʻ'’:,$-]*[A-Za-z0-9]", s))


total = vtotal = 0
print(f"{'#':>2} {'chunk':28} {'words':>5} {'voice':>5} {'sec':>5} {'mean':>5} {'sd':>5} {'18+':>4} {'you':>3} {'And':>3}")
for n, title, paras, voices in chunks:
    body = clean(' '.join(paras))
    nw, vw = wc(body), wc(clean(' '.join(voices)))
    sents = [s for s in re.split(r'(?<=[.?!])["”]?\s+', body) if re.search(r'[A-Za-z]', s)]
    lens = [len(re.findall(r"[A-Za-z0-9][A-Za-z0-9ʻ'’-]*", s)) for s in sents] or [0]
    you = len(re.findall(r'\byou(r|\'d|\'ll)?\b', body, re.I))
    ands = sum(1 for s in sents if s.startswith('And '))
    total += nw
    vtotal += vw
    sec = nw / 178 * 60 + vw / 150 * 60
    print(f"{n:>2} {title[:28]:28} {nw:5d} {vw:5d} {sec:5.0f} {statistics.mean(lens):5.1f} "
          f"{(statistics.pstdev(lens) if len(lens) > 1 else 0):5.1f} {sum(1 for x in lens if x >= 18):4d} {you:3d} {ands:3d}")
mins = total / 178 + vtotal / 150
print(f'total narration {total}, testimony {vtotal} = {mins:.1f} min of voice')
for bad in ['did not', 'was not', 'is not', 'it is ', 'there is ', 'Meanwhile', ' we ', ' our ', 'So here', 'Remember ']:
    hits = [p for _, _, ps, _ in chunks for p in ps if bad in p and 'Remember the' not in p]
    if hits:
        print('CHECK', repr(bad), len(hits), '|', hits[0][:90])
for n, title, paras, _ in chunks:
    for p in paras:
        first = re.sub(r'^[^A-Za-z]*', '', p).split(' ')[0].rstrip(',')
        if first in ('He', 'She', 'It', 'They', 'That', 'This', 'Then', 'Later', 'Though', 'His', 'Their', 'Its'):
            print(f'BEAT ch {n}: opens with "{first}" |', p[:70])
