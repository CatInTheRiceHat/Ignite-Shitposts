#!/bin/sh
# render_all.sh <version> <clip> ...   Render gray skeleton clips headless, four at a time: NN-skeleton-<version>.mp4
cd "$(dirname "$0")"; V="$1"; shift; mkdir -p logs
B=/Applications/Blender.app/Contents/MacOS/Blender
name() { case "$1" in 4a) echo 04a;; 4b) echo 04b;; 2b) echo 02b;; ?) echo "0$1";; *) echo "$1";; esac; }
i=0
for c in "$@"; do
  ( SOL_EYES=working SKEL_FPS=24 $B -b --factory-startup --python render_clip.py -- "$c" "$(pwd)/$(name $c)-skeleton-$V.mp4" > "logs/render-$c-$V.log" 2>&1; grep -E "RENDERED|Traceback|Error" "logs/render-$c-$V.log" | tail -2 ) &
  i=$((i+1)); [ $((i % 4)) -eq 0 ] && wait
done
wait; echo ALL DONE
