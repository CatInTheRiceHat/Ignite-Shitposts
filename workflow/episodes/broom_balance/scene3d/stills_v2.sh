#!/bin/sh
# stills_v2.sh <out dir> [piece:frames ...]   Half-size draft stills of film v2's pieces, four Blenders at a time.
# With no list it renders a set that covers every shot. Logs go to <out dir>/<piece>.log.
cd "$(dirname "$0")"; OUT="$1"; shift; mkdir -p "$OUT"
[ $# -eq 0 ] && set -- c01:20,60,90,105 k1:6,16,26,40,54 c02:10,32 c03:6,12 k2:2,8,14,25 c04:8,40,70 c05:20,60,80,90,100 \
  c06:30,70,100,130 c07:30,80,120,150 c08:30,60,70,100 c09:40,100,150,185 c10:40 k3:4,20,34 c11:6,14,30,55
B=/Applications/Blender.app/Contents/MacOS/Blender
i=0
for a in "$@"; do
  c="${a%%:*}"; fr="${a#*:}"
  ( QUALITY=draft SCALE=${SCALE:-50} $B -b --factory-startup --python render_clip.py -- "$c" x "$fr" "$OUT" > "$OUT/$c.log" 2>&1; grep -E "STILLS|Traceback|Error" "$OUT/$c.log" | tail -2 | cut -c1-160 ) &
  i=$((i+1)); [ $((i % 4)) -eq 0 ] && wait
done
wait; echo ALL DONE
