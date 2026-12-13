#!/bin/sh
# Ep 4 (Dec 3, Ellis): the series voice sped up after recording with ffmpeg atempo 1.10 (VOICE_STRETCH), speech only,
# pauses untouched, word timings rescaled. eleven_v4 ignores the API speed setting; rubberband sounded reverby.
# Voice every Ep 3 chapter with the Ep 1-2 settings (test take A5): eleven_v4_turbo, stability 0.75, style 0, the voice's own
# pauses capped at 0.25 s, then a 0.6 s silence at each [beat]/[pause] mark (beats.py; testimony slots are [pause] marks too,
# see script/VOICE_SLOTS.md), then the tail cut 0.14 s after the last word (trim_tail.py). voice.py levels each take to
# -18 LUFS (level_voice.py) before the beats go in. Usage: sh tools/record_all.sh [chNN|sub_mid ...]
cd "$(dirname "$0")/.." || exit 1
export VOICE_ENV=../ep1/.env ELEVEN_MODEL=eleven_v4_turbo VOICE_STABILITY=0.75 VOICE_STYLE=0 VOICE_MAX_PAUSE=0.25 VOICE_STRETCH=1.10 PYTHONUTF8=1
for f in script/ch[0-9][0-9]_*.txt script/sub_mid.txt; do
  stem=$(basename "$f" .txt)
  if [ $# -gt 0 ]; then case " $* " in *" ${stem%%_*} "*|*" $stem "*) ;; *) continue ;; esac; fi
  echo "== $stem"
  python tools/voice.py "$f" "$stem" || exit 1
  grep -q '\[\(beat\|pause\)\]' "$f" && { python tools/beats.py "$f" "$stem" || exit 1; }
  python tools/trim_tail.py "$stem" || exit 1
done
