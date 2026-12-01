#!/usr/bin/env python3
"""The reference sheet of Sol's moves for the guidelines: one row a move, five poses from the middle of it, cut from
the demo clips.   (run with workflow/.venv/bin/python)

Usage: make_sheet.py <version>      reads demo/<move>-<version>.mp4, writes ../../../guidelines/sol-3d/sol-moves-sheet.png
"""
import pathlib, sys
import cv2
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
FONT = HERE.parent.parent / "fonts" / "Poppins-SemiBold.ttf"
OUT = HERE.parent.parent.parent / "guidelines" / "sol-3d" / "sol-moves-sheet.png"
ROWS = [  # move, what it is for, seconds between the poses shown (about one full cycle across the row)
    ("walk", "everyday", 0.125), ("run", "in a hurry", 1 / 12), ("scurry", "panic", 1 / 12), ("sneak", "tiptoe", 0.25),
    ("strut", "proud", 1 / 6), ("trudge", "sad", 0.25), ("skip", "happy", 1 / 6),
]
ver = sys.argv[1]
N, CW, CH, LAB = 5, 300, 337, 250
sheet = Image.new("RGB", (LAB + N * CW, len(ROWS) * CH), (28, 36, 71))
d = ImageDraw.Draw(sheet)
big, small = ImageFont.truetype(str(FONT), 44), ImageFont.truetype(str(FONT), 24)
for r, (nm, note, dt) in enumerate(ROWS):
    cap = cv2.VideoCapture(str(HERE / "demo" / f"{nm}-{ver}.mp4"))
    fps = cap.get(cv2.CAP_PROP_FPS)
    w, h = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    for i in range(N):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(round((1.45 + i * dt) * fps)))
        ok, fr = cap.read()
        if not ok:
            continue
        # the demo camera rides with him: he is always in the same part of the frame
        x0, x1, y0, y1 = int(0.08 * w), int(0.92 * w), int(0.22 * h), int(0.75 * h)
        im = Image.fromarray(cv2.cvtColor(fr[y0:y1, x0:x1], cv2.COLOR_BGR2RGB)).resize((CW, CH), Image.LANCZOS)
        sheet.paste(im, (LAB + i * CW, r * CH))
    d.text((24, r * CH + CH // 2 - 50), nm, font=big, fill=(255, 244, 226))
    d.text((26, r * CH + CH // 2 + 8), note, font=small, fill=(255, 190, 110))
    d.line((0, r * CH, sheet.width, r * CH), fill=(28, 36, 71), width=4)
OUT.parent.mkdir(parents=True, exist_ok=True)
sheet.save(OUT)
print("SHEET", OUT)
