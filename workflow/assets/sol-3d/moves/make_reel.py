#!/usr/bin/env python3
"""Join the demo clips of Sol's moves into one reel, each with its name in the corner.   (run with workflow/.venv/bin/python)

Usage: make_reel.py <version> [clip ...]      reads demo/<clip>-<version>.mp4, writes demo/sol-moves-<version>.mp4
The names are only on this reel, for choosing between moves; nothing is ever written into a film's picture.
"""
import pathlib, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
FONT = HERE.parent.parent / "fonts" / "Poppins-SemiBold.ttf"
NOTE = {"walk": "everyday", "run": "in a hurry", "scurry": "panic", "sneak": "tiptoe", "strut": "proud", "trudge": "sad",
        "skip": "happy", "route": "walk, turn, scurry", "spot": "run on the spot"}
ver = sys.argv[1]
names = sys.argv[2:] or ["walk", "run", "scurry", "sneak", "strut", "trudge", "skip", "route", "spot"]
tmp = pathlib.Path(tempfile.mkdtemp(prefix="reel_"))
parts = []
for nm in names:
    src = HERE / "demo" / f"{nm}-{ver}.mp4"
    if not src.exists():
        print("missing", src.name)
        continue
    w, h = (int(x) for x in subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                                     "stream=width,height", "-of", "csv=p=0", str(src)]).decode().strip().split(","))
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    big, small = ImageFont.truetype(str(FONT), h // 22), ImageFont.truetype(str(FONT), h // 40)
    x, y = w // 18, h // 28
    bw = max(d.textlength(nm.upper(), font=big), d.textlength(NOTE.get(nm, ""), font=small))
    d.rounded_rectangle((x - h // 60, y - h // 90, x + bw + h // 60, y + h // 22 + h // 40 + h // 45), h // 80, fill=(28, 36, 71, 215))
    d.text((x, y), nm.upper(), font=big, fill=(255, 244, 226, 255))
    d.text((x, y + h // 22 + h // 160), NOTE.get(nm, ""), font=small, fill=(255, 190, 110, 255))
    lab = tmp / f"{nm}.png"
    img.save(lab)
    out = tmp / f"{nm}.mp4"
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-i", str(lab), "-filter_complex", "overlay=0:0",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", str(out)])
    parts.append(out)
lst = tmp / "list.txt"
lst.write_text("".join(f"file '{p}'\n" for p in parts))
reel = HERE / "demo" / f"sol-moves-{ver}.mp4"
subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(reel)])
print("REEL", reel)
