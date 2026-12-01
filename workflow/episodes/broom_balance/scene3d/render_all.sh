#!/bin/sh
# render_all.sh <version> [clip ...]   Render shots headless, three at a time, skipping any whose clip already exists:
#   ../clips3d/<clip>-3d-<version>.mp4     QUALITY=draft SCALE=50 render_all.sh d1   makes a quick half-size pass for checking motion.
# Safe to run again after a stop: finished clips are kept, the rest are rendered.
cd "$(dirname "$0")"; V="$1"; shift; mkdir -p logs ../clips3d
[ $# -eq 0 ] && set -- c09 c07 c06 c05 c08 c01 c04 c10 c11 k1 c02 k3 k2 c03      # film v2's fourteen pieces, longest first
B=/Applications/Blender.app/Contents/MacOS/Blender
OUT="$(cd .. && pwd)/clips3d"
i=0
for c in "$@"; do
  f="$OUT/$c-3d-$V.mp4"
  [ -s "$f" ] && { echo "have $c"; continue; }
  ( $B -b --factory-startup --python render_clip.py -- "$c" "$f" > "logs/render-$c-$V.log" 2>&1; grep -E "RENDERED|Traceback" "logs/render-$c-$V.log" | tail -1 | cut -c1-150 ) &
  i=$((i+1)); [ $((i % 3)) -eq 0 ] && wait
done
wait; echo ALL DONE
