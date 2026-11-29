#!/bin/sh
# Voice every Ep 2 chapter with Ep 1's settings (test take A5): eleven_v4_turbo, stability 0.75, style 0, the voice's own
# pauses capped at 0.25 s, then a 0.6 s silence at each [beat]/[pause] mark (beats.py). Usage: sh tools/record_all.sh [chNN ...]
cd "$(dirname "$0")/.." || exit 1
export VOICE_ENV=../ep1/.env ELEVEN_MODEL=eleven_v4_turbo VOICE_STABILITY=0.75 VOICE_STYLE=0 VOICE_MAX_PAUSE=0.25 PYTHONUTF8=1
for f in script/ch[0-9][0-9]_*.txt; do
  stem=$(basename "$f" .txt)
  if [ $# -gt 0 ]; then case " $* " in *" ${stem%%_*} "*) ;; *) continue ;; esac; fi
  echo "== $stem"
  python tools/voice.py "$f" "$stem" || exit 1
  grep -q '\[\(beat\|pause\)\]' "$f" && { python tools/beats.py "$f" "$stem" || exit 1; }
done
