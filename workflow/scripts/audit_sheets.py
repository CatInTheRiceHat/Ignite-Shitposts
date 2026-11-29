#!/usr/bin/env python3
"""Cut a video into the one-second 4x3 contact sheets of guidelines/continuity-audit-12fps.md.   (run with workflow/.venv/bin/python)

Usage: audit_sheets.py <video> <out folder> [--from SECONDS] [--to SECONDS] [--width PX] [--edit edit.json]
Each sheet holds 12 frames, one every 1/12 s, left to right and top to bottom, labelled F1..F12 with their time in the
video. Every sheet after the first starts with the last frame of the sheet before it (the overlap frame), so each sheet
adds 11 new poses and no transition falls between two sheets. With --edit, the planned cuts of that edit file are
listed in sheets.txt next to the sheet they fall in, so a reviewer does not report them as jump cuts.
Writes sheet-0001.png ... and sheets.txt (one line a sheet: its file, the time it covers, planned cuts inside it).
"""
import argparse, json, pathlib
import cv2, numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("video"); ap.add_argument("out")
ap.add_argument("--from", dest="t0", type=float, default=0.0)
ap.add_argument("--to", dest="t1", type=float, default=None)
ap.add_argument("--width", type=int, default=300, help="width of one frame on the sheet, px")
ap.add_argument("--edit", default=None)
a = ap.parse_args()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
cap = cv2.VideoCapture(a.video)
fps = cap.get(cv2.CAP_PROP_FPS); n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
dur = n / fps
t1 = min(a.t1, dur) if a.t1 else dur
cuts = []
if a.edit:
    t = 0.0
    for _, d in json.load(open(a.edit))["clips"][:-1]:
        t += d
        cuts.append(round(t, 3))
poses = []                                        # the times of the poses, one every 1/12 s
k = 0
while a.t0 + k / 12.0 < t1 - 1e-6:
    poses.append(a.t0 + k / 12.0)
    k += 1


_pos = [-1, None]                                # seeking a frame at a time is very slow on long-GOP files: read forward instead


def grab(t):
    want = min(int(round(t * fps)), n - 1)
    if want < _pos[0] or _pos[0] < 0:
        cap.set(cv2.CAP_PROP_POS_FRAMES, want)
        ok, fr = cap.read()
        _pos[0], _pos[1] = want, (fr if ok else None)
        return _pos[1]
    while _pos[0] < want:
        ok, fr = cap.read()
        if not ok:
            break
        _pos[0] += 1
        _pos[1] = fr
    return _pos[1]


lines, i, sheet = [], 0, 0
while i < len(poses) - (1 if sheet else 0) or (sheet == 0 and poses):
    start = i if sheet == 0 else i - 1            # later sheets open on the overlap frame
    chunk = poses[start:start + 12]
    if len(chunk) < 2 and sheet:
        break
    tiles = []
    for j, t in enumerate(chunk):
        fr = grab(t)
        if fr is None:
            continue
        h = int(round(fr.shape[0] * a.width / fr.shape[1]))
        fr = cv2.resize(fr, (a.width, h), interpolation=cv2.INTER_AREA)
        tag = f"F{j + 1}  {t:.2f}s" + ("  (overlap)" if sheet and j == 0 else "")
        cv2.rectangle(fr, (0, 0), (a.width, 26), (0, 0, 0), -1)
        cv2.putText(fr, tag, (6, 19), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (0, 230, 255), 1, cv2.LINE_AA)
        tiles.append(fr)
    while len(tiles) < 12:
        tiles.append(np.full_like(tiles[0], 18))
    rows = [np.hstack(tiles[r * 4:r * 4 + 4]) for r in range(3)]
    sheet += 1
    name = f"sheet-{sheet:04d}.png"
    cv2.imwrite(str(out / name), np.vstack(rows))
    inside = [c for c in cuts if chunk[0] < c <= chunk[-1] + 1 / 12.0]
    lines.append(f"{name}  {chunk[0]:.2f}-{chunk[-1]:.2f}s" + ("  planned cut at " + ", ".join(f"{c:.2f}s" for c in inside) if inside else ""))
    i = start + 12
    if i >= len(poses):
        break
(out / "sheets.txt").write_text("\n".join(lines) + "\n")
print(f"{sheet} sheets of 4x3 ({fps:g} fps video, {dur:.2f}s) in {out}")
