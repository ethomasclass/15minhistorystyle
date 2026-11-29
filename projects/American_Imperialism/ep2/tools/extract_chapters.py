"""Write each '## N | Title' chunk of script/SCRIPT.md as a voice.py input: script/chNN_slug.txt, one paragraph per
blank-line block. Same rules as count_words.py: lines starting with '>', '|', '#', '`', '-', '**' or '---' aren't voiced.
Usage: python -X utf8 tools/extract_chapters.py"""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'script', 'SCRIPT.md')
chunks, cur = [], None
for line in open(SRC, encoding='utf-8').read().splitlines():
    m = re.match(r'## (\d+) \| (.+)', line)
    if m:
        cur = [int(m.group(1)), m.group(2), []]; chunks.append(cur); continue
    if line.startswith('## '):
        cur = None; continue
    if cur is None or not line.strip() or line[0] in '>|#`-' or line.startswith('**') or line.strip() == '---':
        continue
    cur[2].append(line.strip())
VOICE_FIXES = {'9:40': 'nine-forty', 'General Weyler home': 'General Wyler home'}   # spoken forms the voice tool doesn't make itself (it reads 9:40 as "nine:forty")
for n, title, paras in chunks:
    merged = []
    for p in paras:   # a paragraph that is only an audio tag ([pause]) rides on the end of the one before it
        if re.fullmatch(r'\[[^\]]+\]', p) and merged:
            merged[-1] += ' ' + p
        else:
            merged.append(p)
    paras = merged
    paras[-1] = re.sub(r'\s*\[[^\]]+\]\s*$', '', paras[-1])   # a closing mark has nothing after it to pause before
    for k, v in VOICE_FIXES.items():
        paras = [p.replace(k, v) for p in paras]
    slug = re.sub(r'[^a-z0-9]+', '_', re.sub(r'\(.*?\)', '', title).lower().replace('*', '')).strip('_')
    path = os.path.join(HERE, '..', 'script', f'ch{n:02d}_{slug}.txt')
    open(path, 'w', encoding='utf-8').write('\n\n'.join(paras) + '\n')
    print(os.path.basename(path), len(paras), 'paragraphs', sum(len(p.split()) for p in paras), 'words')
