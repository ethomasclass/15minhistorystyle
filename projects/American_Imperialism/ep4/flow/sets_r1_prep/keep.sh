#!/bin/sh
# keep.sh <candname> <dest_dir_under_flow_in> <destfile> : copy cand into place (old file -> _superseded)
S=/c/Users/ellis/AppData/Local/Temp/claude/a6457de1cdf6d9e8/e7d5bb3a-8845-4a20-bd49-6b8cec6b1834/scratchpad/sets
D=/c/15minhistorystyle/projects/American_Imperialism/ep4/flow/in/$2; mkdir -p "$D"
[ -f "$D/$3" ] && { mkdir -p "$D/_superseded"; mv "$D/$3" "$D/_superseded/${3%.jpg}_prev.jpg"; }
cp $S/cand/$1.jpg "$D/$3" && echo "kept $D/$3"
