#!/bin/sh
# make_sfx_v2.sh: sfx-src-v2/ -> sfx2/. Each sound: leading silence off, cut to the length its event needs, peak at -3 dB.
cd "$(dirname "$0")"; mkdir -p sfx2
cut() {  # name, seconds to keep, fade-out length
  pk=$(ffmpeg -i "sfx-src-v2/$1.mp3" -af "silenceremove=start_periods=1:start_threshold=-45dB,atrim=duration=$2,volumedetect" -f null - 2>&1 | sed -n 's/.*max_volume: \(-*[0-9.]*\) dB/\1/p')
  g=$(python3 -c "print(-3.0 - ($pk))")
  st=$(python3 -c "print(max($2 - $3, 0))")
  ffmpeg -v error -y -i "sfx-src-v2/$1.mp3" -af "silenceremove=start_periods=1:start_threshold=-45dB,atrim=duration=$2,volume=${g}dB,afade=t=out:st=$st:d=$3" "sfx2/$1.mp3"
  echo "$1 peak $pk dB -> gain $g dB, $(ffprobe -v error -show_entries format=duration -of csv=p=0 sfx2/$1.mp3) s"
}
cut spotlight-on 1.30 0.35; cut anime-hit 0.90 0.20; cut shing 1.40 0.40; cut stick-drop 0.42 0.05; cut books-fall 0.40 0.05
cut stick-swish 0.19 0.02; cut magic-shimmer 2.00 0.50; cut cauldron-bubbling 3.20 0.40; cut wind-soft 1.90 0.40
for f in sfx/emo-*.mp3 sfx/boing.mp3 sfx/twinkle.mp3 sfx/squeaks-tiny.mp3; do cp "$f" sfx2/; done
