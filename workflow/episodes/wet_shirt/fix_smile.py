#!/usr/bin/env python3
"""Paint out a little navy smile the painter drew under Sol's eyes (he has no mouth, ever). Wet-shirt clip 3, paint v1,
2026-11-28: on the sheepish beat (closed eyes and pink cheeks) the painter added a small curved navy line between and
below his eyes.

Usage (workflow/.venv/bin/python): fix_smile.py <in.mp4> <out.mp4> x0 y0 x1 y1 first_frame last_frame
The box (in the clip's own pixels) holds his face for those frames. In each frame his eyes are the two biggest navy
shapes in the box; any other navy shape that sits lower than both eyes and between them is the smile, and it is filled
in from the cream around it. Other frames pass through untouched. group_project/fix_mouth.py cannot do this: it takes
every navy shape for an eye.
"""
import subprocess, sys
import cv2, numpy as np

src, dst = sys.argv[1], sys.argv[2]
x0, y0, x1, y1, first, last = map(int, sys.argv[3:9])
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS) or 24
w, h = int(cap.get(3)), int(cap.get(4))
out = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{w}x{h}", "-r", f"{fps}", "-i", "-",
                        "-c:v", "libx264", "-crf", "12", "-pix_fmt", "yuv420p", dst], stdin=subprocess.PIPE)
n, fixed = 0, []
while True:
    ok, fr = cap.read()
    if not ok:
        break
    n += 1
    if first <= n <= last:
        roi = fr[y0:y1, x0:x1]
        b, g, r = (roi[..., i].astype(int) for i in range(3))
        navy = ((r < 125) & (g < 125) & (b - r > 18)).astype(np.uint8)          # navy, not the gray of the wet patch
        num, lab, st, cen = cv2.connectedComponentsWithStats(navy, 8)
        comps = sorted(((st[i, cv2.CC_STAT_AREA], i) for i in range(1, num) if st[i, cv2.CC_STAT_AREA] >= 12), reverse=True)
        if len(comps) >= 3:
            eyes = [i for _, i in comps[:2]]
            ex = sorted(cen[i][0] for i in eyes)
            ey = max(st[i, cv2.CC_STAT_TOP] + st[i, cv2.CC_STAT_HEIGHT] for i in eyes)
            mask = np.zeros_like(navy)
            for _, i in comps[2:]:
                cx, cy = cen[i]
                if ex[0] - 6 < cx < ex[1] + 6 and st[i, cv2.CC_STAT_TOP] > ey - 14 and cy > min(cen[e][1] for e in eyes):
                    mask[lab == i] = 255
            if mask.any():
                mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
                fr[y0:y1, x0:x1] = cv2.inpaint(roi, mask, 5, cv2.INPAINT_TELEA)
                fixed.append(n)
    out.stdin.write(fr.tobytes())
out.stdin.close()
out.wait()
print(f"{dst}: {n} frames, smile painted out in {len(fixed)}" + (f" (frames {fixed[0]}-{fixed[-1]})" if fixed else ""))
