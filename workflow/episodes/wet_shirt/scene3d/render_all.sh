#!/bin/sh
# CLIPS_FILE=clips_short.py renders the street short's shots (s1..s5).
# render_all.sh <version> <clip> ...   Render finished 3D shots headless, three at a time: ../clips3d/NN-3d-<version>.mp4
cd "$(dirname "$0")"; V="$1"; shift; mkdir -p logs ../clips3d
B=/Applications/Blender.app/Contents/MacOS/Blender
name() { case "$1" in ?) echo "0$1";; ?[a-z]) echo "0$1";; *) echo "$1";; esac; }
i=0
for c in "$@"; do
  ( SOL_EYES=working CLIPS="${CLIPS_FILE:-clips.py}" $B -b --factory-startup --python render_clip.py -- "$c" "$(cd .. && pwd)/clips3d/$(name $c)-3d-$V.mp4" > "logs/render-$c-$V.log" 2>&1; grep -E "RENDERED|Traceback|Error" "logs/render-$c-$V.log" | tail -2 ) &
  i=$((i+1)); [ $((i % 3)) -eq 0 ] && wait
done
wait; echo ALL DONE
