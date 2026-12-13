#!/bin/sh
# grab.sh <name> [1k] : wait for a fresh download (2K or 1K), put it in cand/<name>.jpg (1K is upscaled 2x; original kept as cand/<name>_1k.jpg), make pv.jpg, print measurements
S=/c/Users/ellis/AppData/Local/Temp/claude/a6457de1cdf6d9e8/e7d5bb3a-8845-4a20-bd49-6b8cec6b1834/scratchpad/sets
cd /c/Users/ellis/Downloads; f=""
for i in $(seq 1 ${3:-30}); do
  if [ "$2" = "1k" ]; then f=$(find . -maxdepth 1 -mmin -2 -name "*.jpg" ! -name "*_2K.jpg" -newer $S/.stamp | head -1); else f=$(find . -maxdepth 1 -mmin -2 -name "*_2K.jpg" -newer $S/.stamp | head -1); fi
  [ -n "$f" ] && break; sleep 3; done
[ -z "$f" ] && { echo none; exit 1; }; sleep 2
if [ "$2" = "1k" ]; then mv "$f" $S/cand/$1_1k.jpg; else mv "$f" $S/cand/$1.jpg; fi
cd $S; echo "$f -> cand/$1 ($2)"
py -3.13 - <<PY
import sys; sys.path.insert(0,'..')
from PIL import Image
n='$1'; k='$2'
if k=='1k':
    a=Image.open('cand/%s_1k.jpg'%n).convert('RGB'); a.resize((a.width*2,a.height*2),Image.LANCZOS).save('cand/%s.jpg'%n,quality=95)
a=Image.open('cand/%s.jpg'%n); print(a.size); b=a.copy(); b.thumbnail((1500,1500)); b.save('pv.jpg',quality=85)
from measure import run
for t in run('cand/%s.jpg'%n): print('  x%d-%d top%d bot%d H%d neckhead%d -> %.2f'%t)
PY
