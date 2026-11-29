#!/bin/sh
# check_stills.sh <out dir> <clip>:<t1,t2,...> ...   Render gray check stills at the given seconds and lay them out
# as one sheet per clip (<out dir>/sheet-<clip>.png). Usage example: ./check_stills.sh /tmp/st 1:0.1,2.2 2:1.2
cd "$(dirname "$0")"; OUT="$1"; shift; mkdir -p "$OUT" logs
B=/Applications/Blender.app/Contents/MacOS/Blender
one() {
  clip="${1%%:*}"; times="${1#*:}"
  frames=$(python3 -c "print(','.join(str(int(round(float(t)*24))+1) for t in '$times'.split(',')))")
  SOL_EYES=working SKEL_FPS=24 $B -b --factory-startup --python render_clip.py -- "$clip" x.mp4 "$frames" "$OUT" > "logs/still-$clip.log" 2>&1
  grep -E "Traceback|Error" "logs/still-$clip.log" | head -3
  ins=""; n=0; for f in $(echo "$frames" | tr ',' ' '); do ins="$ins -i $OUT/${clip}_$(printf %04d $f).png"; n=$((n+1)); done
  ffmpeg -v error -y $ins -filter_complex "hstack=inputs=$n,scale=$((n*300)):-1" "$OUT/sheet-$clip.png" 2>/dev/null || cp "$OUT/${clip}_$(printf %04d ${frames%%,*}).png" "$OUT/sheet-$clip.png"
  echo "done $clip"
}
for a in "$@"; do one "$a" & done; wait
