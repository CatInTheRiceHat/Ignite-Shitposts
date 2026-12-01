#!/bin/sh
# stills.sh <clip> <frames>   quick half-size draft stills of one shot into ../stills (for checking staging)
cd "$(dirname "$0")"; mkdir -p logs ../stills
QUALITY=draft SCALE=${SCALE:-50} /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python render_clip.py -- "$1" x.mp4 "$2" ../stills > "logs/stills-$1.log" 2>&1
grep -E "STILLS|Traceback" -A 14 "logs/stills-$1.log" | grep -v "^Blender\|^$" | tail -12
