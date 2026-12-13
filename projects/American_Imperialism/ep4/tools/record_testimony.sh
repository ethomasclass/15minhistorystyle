# Ep 4 testimony takes (Dec 7, 2026): Ellis's picks from voice_auditions/. Same settings as the auditions:
# eleven_v4_turbo, stability 0.55, similarity 0.85 (voice.py), style 0, speaker boost, no speed-up. Levelled to -18 LUFS by voice.py.
#   sh tools/record_testimony.sh [v04 v08 ...]
cd "$(dirname "$0")/.." || exit 1
export VOICE_ENV=../ep1/.env ELEVEN_MODEL=eleven_v4_turbo VOICE_STABILITY=0.55 VOICE_STYLE=0 VOICE_STRETCH=1.0 PYTHONUTF8=1
voice_for() {
  case "$1" in
    *dottin*)  echo Jn9LBPL9pg5fYKItY9xI ;;   # Dottin 1: Mark (Bajan)
    *peralte*) echo eRcsJdPMOM0mtGC03ul7 ;;   # Péralte 3: Kevin (Caribbean, French first language); Ellis switched from Jerry Dec 7
    *butler*)  echo qAZH0aMXY8tw1QufPN0D ;;   # Butler 2: Flint
    *wilson*)  echo "${WILSON_VOICE_ID:-WXCQVOKARb7m4EPXsSc1}" ;; # "Woodrow Wilson", Ellis's Voice Design voice (Dec 7)
    *tr_*)     echo "${TR_VOICE_ID:-ED9gSNHdO6C1cRPJsEk3}" ;;     # "Teddy Roosevelt", Ellis's Voice Design voice (Dec 7)
  esac
}
for f in script/testimony/v[0-9][0-9]_*.txt; do
  stem=$(basename "$f" .txt)
  if [ $# -gt 0 ]; then case " $* " in *" ${stem%%_*} "*|*" $stem "*) ;; *) continue ;; esac; fi
  vid=$(voice_for "$stem")
  [ -z "$vid" ] && { echo "skip $stem: no voice yet"; continue; }
  echo "== $stem ($vid)"
  VOICE_ID=$vid python tools/voice.py "$f" "$stem" || exit 1
  python tools/trim_tail.py "$stem" || exit 1
done
