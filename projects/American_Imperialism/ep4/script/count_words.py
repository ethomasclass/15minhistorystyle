"""Count narration words per chunk in SCRIPT.md and report the voice-rule metrics (VOICE_STUDY.md section 6).
Narration = plain paragraphs under a '## N | Title' heading. Lines starting with '>', '**', '|', '#', '`', '-' are not voiced.
Usage: python count_words.py [SCRIPT.md]
Ep 4: VOICE lines are counted as testimony (150 wpm), not narration."""
import re, sys, statistics, os

path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SCRIPT.md')
text = open(path, encoding='utf-8').read()
chunks, cur, voice = [], None, []
for line in text.splitlines():
    m = re.match(r'## (\d+) \| (.+)', line)
    if m:
        cur = [m.group(1), m.group(2), []]
        chunks.append(cur)
        continue
    if line.startswith('## '):
        cur = None
        continue
    if cur is None or not line.strip():
        continue
    if line[0] in '>|#`-' or line.startswith('**') or line.strip() == '---':
        continue
    if line.startswith('VOICE'):
        voice.append((cur[0], line.split(':',1)[1].strip()))
        continue
    cur[2].append(line.strip())


def clean(s):
    s = re.sub(r'\[(beat|pause)\]', ' ', s)
    return re.sub(r'[*{}]', '', s)


total = 0
print(f"{'#':>2} {'chunk':28} {'words':>5} {'sec@178':>7} {'mean':>5} {'sd':>5} {'18+':>4} {'you':>3} {'And':>3}")
for n, title, paras in chunks:
    body = clean(' '.join(paras))
    words = re.findall(r"[A-Za-z0-9ʻ'’:,$-]*[A-Za-z0-9]", body)
    sents = [s for s in re.split(r'(?<=[.?!])["”]?\s+', body) if re.search(r'[A-Za-z]', s)]
    lens = [len(re.findall(r"[A-Za-z0-9][A-Za-z0-9ʻ'’-]*", s)) for s in sents]
    you = len(re.findall(r'\byou(r|\'d|\'ll)?\b', body, re.I))
    ands = sum(1 for s in sents if s.startswith('And '))
    total += len(words)
    print(f"{n:>2} {title[:28]:28} {len(words):5d} {len(words)/178*60:7.0f} {statistics.mean(lens):5.1f} "
          f"{(statistics.pstdev(lens) if len(lens) > 1 else 0):5.1f} {sum(1 for x in lens if x >= 18):4d} {you:3d} {ands:3d}")
print('total', total, f'= {total/178:.1f} min at 178 wpm')
vw = sum(len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’-]*", v)) for _, v in voice)
print('testimony', vw, f'words = {vw/150:.1f} min at 150 wpm; voice total {total/178+vw/150:.1f} min')
r2 = 15.52/(2337/178); print(f'finished estimate on Ep 2 ratio: {(total/178+vw/150)*r2:.1f} min')
for bad in ['did not', 'was not', 'is not', 'it is ', 'there is ', 'Meanwhile', ' we ', ' our ', 'So here', 'Remember ']:
    hits = [p for _, _, ps in chunks for p in ps if bad in p and 'Remember the' not in p]
    if hits:
        print('CHECK', repr(bad), len(hits), '|', hits[0][:90])
