#!/bin/sh
# render_demo.sh <version> [clip ...]   Quick half-size draft clips of the demo shots into demo/<clip>-<version>.mp4,
# two at a time, skipping any that exist. Then: make_reel.sh <version> joins them with their names into one reel.
# Drafts are half size, every second frame (Sol is on twos), no ray tracing: about 2 minutes a clip.
# FINAL=1 render_demo.sh v1 walk   renders full size at film quality instead (slow).
cd "$(dirname "$0")"; V="$1"; shift; mkdir -p logs demo
[ $# -eq 0 ] && set -- walk run scurry sneak strut trudge skip route spot
B=/Applications/Blender.app/Contents/MacOS/Blender
[ -z "$FINAL" ] && { QUALITY=draft; SCALE=50; RAYTRACE=0; FRAME_STEP=2; export QUALITY SCALE RAYTRACE FRAME_STEP; }
i=0
for c in "$@"; do
  f="$(pwd)/demo/$c-$V.mp4"
  [ -s "$f" ] && { echo "have $c"; continue; }
  ( $B -b --factory-startup --python render_moves.py -- "$c" "$f" > "logs/render-$c-$V.log" 2>&1; grep -E "RENDERED|Traceback" "logs/render-$c-$V.log" | tail -1 | cut -c1-150 ) &
  i=$((i+1)); [ $((i % 2)) -eq 0 ] && wait
done
wait; echo ALL DONE
