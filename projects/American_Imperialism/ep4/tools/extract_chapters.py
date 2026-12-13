"""Write each '## N | Title' chunk of script/SCRIPT.md as a voice.py input: script/chNN_slug.txt, one paragraph per
blank-line block, narration only. Ep 4 copy of ep3/tools/extract_chapters.py (the plug is the plain 'Quick favor:' paragraph; slugs drop accents). Ep 3's changes:
  - a block that starts with '>', '|', '#', '`', '-', '**' or '---' is skipped whole, including its continuation lines
    (Ep 3's **CUT:** notes wrap onto a second line);
  - 'VOICE (...)' testimony lines are not voiced by the narrator: each run of them becomes one [pause] placeholder (merged
    with a [pause] the script already puts there), and script/VOICE_SLOTS.md lists every slot;
  - the '**Mid-video plug (voiced, ...):**' block is written to script/sub_mid.txt.
Usage: python -X utf8 tools/extract_chapters.py"""
import os, re, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, '..', 'script')
SRC = os.path.join(SCRIPT, 'SCRIPT.md')
VOICE_FIXES = {}   # spoken forms the voice tool doesn't make itself (none needed yet; see PRONOUNCE in voice.py)

blocks, cur = [], []
for line in open(SRC, encoding='utf-8').read().splitlines():
    if line.startswith('## '):
        if cur: blocks.append(cur)
        blocks.append([line]); cur = []
    elif not line.strip():
        if cur: blocks.append(cur)
        cur = []
    else:
        cur.append(line)
if cur: blocks.append(cur)

chunks, chunk, plug = [], None, None
for b in blocks:
    first = b[0]
    m = re.match(r'## (\d+) \| (.+)', first)
    if m:
        chunk = [int(m.group(1)), m.group(2), []]; chunks.append(chunk); continue
    if first.startswith('## '):
        chunk = None; continue
    if chunk is None:
        continue
    if first.startswith('Quick favor:'):
        plug = ' '.join(l.strip() for l in b); continue
    if first.startswith('VOICE ('):
        for l in b:
            sp, quote = re.match(r'VOICE \(([^)]*)\):\s*(.*)', l.strip()).groups()
            chunk[2].append(('VOICE', sp, quote))
        continue
    if first[0] in '>|#`-' or first.startswith('**') or first.strip() == '---':
        continue
    chunk[2].append(('N', ' '.join(l.strip() for l in b)))

slots = []
for n, title, items in chunks:
    paras, last_n = [], None
    for it in items:
        if it[0] == 'VOICE':
            if paras and not paras[-1].endswith('[pause]'):
                paras.append('[pause]')
            slots.append((n, title, last_n, it[1], it[2]))
            continue
        if re.fullmatch(r'\[[^\]]+\]', it[1]) and paras and paras[-1].endswith('[pause]'):
            continue       # the script's own [pause] right after testimony: one mark is enough
        paras.append(it[1]); last_n = it[1]
    merged = []
    for p in paras:   # a paragraph that is only a mark ([pause]) rides on the end of the one before it
        if re.fullmatch(r'\[[^\]]+\]', p) and merged:
            merged[-1] += ' ' + p
        else:
            merged.append(p)
    paras = merged
    paras[-1] = re.sub(r'\s*\[[^\]]+\]\s*$', '', paras[-1])   # a closing mark has nothing after it to pause before
    for k, v in VOICE_FIXES.items():
        paras = [p.replace(k, v) for p in paras]
    slug = re.sub(r'[^a-z0-9]+', '_', unicodedata.normalize('NFKD', re.sub(r'\(.*?\)', '', title)).encode('ascii', 'ignore').decode().lower().replace('*', '')).strip('_')
    path = os.path.join(SCRIPT, f'ch{n:02d}_{slug}.txt')
    open(path, 'w', encoding='utf-8').write('\n\n'.join(paras) + '\n')
    print(os.path.basename(path), len(paras), 'paragraphs', sum(len(re.sub(r'\[[^\]]+\]', '', p).split()) for p in paras), 'words')

if plug:
    open(os.path.join(SCRIPT, 'sub_mid.txt'), 'w', encoding='utf-8').write(plug + '\n')
    print('sub_mid.txt', len(plug.split()), 'words')

out = ['# Ep 4 testimony slots (VOICE lines)\n',
       'Written by `tools/extract_chapters.py` from `SCRIPT.md`. The narrator does not voice these: Ellis provides the voices.',
       'Each slot is a `[pause]` mark in the chapter\'s `chNN_*.txt` (0.6 s of silence after `tools/beats.py`); the edit lays',
       'the testimony in at that point and opens the gap to the testimony\'s length. Consecutive lines in the same exchange',
       'share one slot. A slot after a chapter\'s last narration line sits after the end of that chapter\'s WAV.\n',
       '| # | Ch | Narration line before the slot | Speaker | Quote | Words |', '|---|---|---|---|---|---|']
for i, (n, title, before, sp, q) in enumerate(slots, 1):
    tail = re.sub(r'\[[^\]]+\]|[*{}]', '', before or '').strip()
    tail = ('...' + tail[-90:]) if len(tail) > 90 else tail
    out.append(f'| {i} | {n} | {tail} | {sp} | {q} | {len(q.split())} |')
open(os.path.join(SCRIPT, 'VOICE_SLOTS.md'), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print(len(slots), 'VOICE lines ->', 'VOICE_SLOTS.md')
