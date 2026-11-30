#!/bin/sh
# render_film.sh: render the whole film headless, three shots at a time, skipping any shot whose clip already exists.
#   opening (clips_short3.py): ../clips3d/s?-3d-v10.mp4     film (clips_film.py): ../clips3d/f??-3d-v3.mp4   (v9 / v2: before the second audit)
# Safe to run again after a stop: finished clips are kept, the rest are rendered.
cd "$(dirname "$0")"; mkdir -p logs ../clips3d
B=/Applications/Blender.app/Contents/MacOS/Blender
OUT="$(cd .. && pwd)/clips3d"
i=0
one() {  # one <clips file> <shot> <version>
  f="$OUT/$2-3d-$3.mp4"
  [ -s "$f" ] && { echo "have $2"; return; }
  ( SOL_EYES=working CLIPS="$1" $B -b --factory-startup --python render_clip.py -- "$2" "$f" > "logs/render-$2-$3.log" 2>&1; grep -E "RENDERED|Traceback" "logs/render-$2-$3.log" | tail -1 | cut -c1-160 ) &
  i=$((i+1)); [ $((i % 3)) -eq 0 ] && wait
}
for c in s1 s2 s3 s4 s5; do one clips_short3.py $c v10; done
for c in f05 f07 f10 f12 f03 f04 f08 f09a f09b f11 f13 f14 f16 f06 f15; do one clips_film.py $c v3; done
wait; echo ALL DONE
