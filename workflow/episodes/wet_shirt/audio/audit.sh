#!/bin/sh
# audit.sh <round folder>: trim that round's takes, say which start or end mid-sound, and print what each one says.
cd "$(dirname "$0")" && PY=../../../.venv/bin/python
python3 trim_takes.py "$1" > /dev/null && $PY check_takes.py "$1" "$1/edit" | grep "/edit\|^CLIPPED.*rounds/[0-9]*/[0-9a-z-]*.wav\|^ok" 
for f in "$1"/edit/*.wav; do $PY ../../../scripts/check_narration.py --words "$f" 2>/dev/null | grep HEARD | cut -c1-300; done
