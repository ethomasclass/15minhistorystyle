#!/bin/sh
# Join every chapter take into one listening preview with 1.2 s between chapters -> public/audio/ep2_narration_preview.mp3
cd "$(dirname "$0")/../public/audio" || exit 1
ffmpeg -y -loglevel error -f lavfi -t 1.2 -i anullsrc=r=44100:cl=mono gap.wav
: > list.txt
for f in ch[0-9][0-9]_*.wav; do echo "file '$f'" >> list.txt; echo "file 'gap.wav'" >> list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -ac 1 -ar 44100 -c:a libmp3lame -b:a 160k ep2_narration_preview.mp3
rm -f gap.wav list.txt
ffprobe -v error -show_entries format=duration -of csv=p=0 ep2_narration_preview.mp3
