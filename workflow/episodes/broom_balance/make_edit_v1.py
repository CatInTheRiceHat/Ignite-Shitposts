#!/usr/bin/env python3
"""Write edit.json for the film "Why Is A Broom Easier To Balance Upside Down?" (script V2) from film_plan.py.
   (run with workflow/.venv/bin/python)

Usage: make_edit.py [out-name.mp4] [clip version]     then:  python ../../scripts/episode_edit.py episodes/broom_balance
The shot lengths and the second each line starts are in film_plan.py (the Blender shots read the same file).
Caption times come from each take's own word times (scripts/check_narration.py), as in the wet-shirt film's edit.
It prints every pause between two Narrator lines and stops if one is shorter than MIN_PAUSE, or if a line or a sound
would end less than 0.3 s before its shot does.
"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
sys.path.insert(0, str(HERE))
import check_narration as cn                                              # noqa: E402
from film_plan import FILM                                                # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "broom-film-v1.mp4"
VER = sys.argv[2] if len(sys.argv) > 2 else "v1"
MIN_PAUSE = 0.4
MUSIC = {"file": "Wicked Plan.mp3", "start": 0.38, "gain": 0.075}    # it is about 1.5 LU louder than the last film's song, so a touch lower
VOICE_DIR = "audio/edit"
SQ1, SQ2 = ("squeaks-tiny.mp3", 1.08, 1.19), ("squeaks-tiny.mp3", 1.64, 1.76)
# (file in audio/sfx, slice start, slice end, shot, seconds into that shot, volume)
# A sound for what physically happens (the whip, the books, the broom on the planks, the magic); not a sound on every
# face (Elaine, 2026-11-27): in a chain of faces one gets its sound and the next is left bare.
SFX = [
    ["wind-soft.mp3", 0.0, 1.9, "c01", 0.05, 0.34],                # the air outside the tower, on the way in
    ["emo-glee.mp3", 0.0, 1.10, "c01", 3.15, 0.24],               # "...a broom?": he lights up
    [*SQ1, "c02", 0.30, 0.25], [*SQ2, "c02", 0.74, 0.25],         # the quivering balance
    ["stick-swish.mp3", 0.0, 0.19, "c03", 0.02, 0.55],            # the handle whips over
    ["books-fall.mp3", 0.0, 0.36, "c04", 0.0, 0.85], ["stick-drop.mp3", 0.0, 0.42, "c04", 0.20, 0.75],     # the books, then the broom on the planks
    ["emo-shyness.mp3", 0.0, 1.0, "c04", 3.00, 0.22],             # sheepish (the shock itself is left to the crash and the silence)
    ["cauldron-bubbling.mp3", 0.0, 3.2, "c05", 0.10, 0.10],       # the cauldron, in view behind him
    [*SQ1, "c05", 1.00, 0.25], [*SQ2, "c05", 1.25, 0.25],         # scurrying to the straw end
    ["boing.mp3", 0.0, 0.2, "c05", 1.62, 0.3],                    # the heave
    ["stick-drop.mp3", 0.0, 0.12, "c05", 3.04, 0.35],             # the bare tip set down
    ["emo-amazed.mp3", 0.0, 1.15, "c06", 0.03, 0.20],             # it stays up!
    [*SQ1, "c06", 4.62, 0.28], [*SQ2, "c06", 4.87, 0.28], [*SQ1, "c06", 5.12, 0.28],       # sliding back under it
    [*SQ2, "c06", 7.12, 0.28], [*SQ1, "c06", 7.37, 0.28], [*SQ2, "c06", 7.62, 0.28],
    ["emo-surprise.mp3", 0.0, 1.13, "c07", 3.75, 0.20],           # he lets go
    ["stick-drop.mp3", 0.0, 0.42, "c07", 6.50, 0.75],             # the head-down broom is down
    ["stick-drop.mp3", 0.0, 0.42, "c07", 7.68, 0.62],             # and, later, the head-up one
    ["emo-inspiration.mp3", 0.0, 1.52, "c08", 2.00, 0.28],        # the idea
    [*SQ1, "c08", 4.30, 0.28], [*SQ2, "c08", 4.55, 0.28], [*SQ1, "c08", 4.80, 0.28],       # an unhurried slide under the lean
    [*SQ1, "c09", 7.80, 0.25], [*SQ2, "c09", 8.14, 0.25],         # two nods
    ["emo-pleased.mp3", 0.0, 0.72, "c09", 8.50, 0.28],            # and then pleased
    ["emo-smirking.mp3", 0.0, 0.55, "c10", 0.02, 0.20],           # very sure of himself
    ["magic-shimmer.mp3", 0.0, 2.0, "c10", 4.56, 0.20],           # the broom shivers... (0.50 buried "put": v1 check)
    ["stick-swish.mp3", 0.0, 0.19, "c10", 5.30, 0.60],            # ...and is gone past us
    ["emo-surprise.mp3", 0.0, 1.13, "c10", 5.40, 0.24],           # !
]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def phrases(take, text):
    """[[from, to, words], ...]: two or three of the script's words per caption, timed from the take's own words."""
    words = text.split()
    heard = cn.words(HERE / VOICE_DIR / take)
    length = dur(HERE / VOICE_DIR / take)
    if len(heard) == len(words):
        times = [(a, b) for _, a, b in heard]
    else:
        print(f"  note: {take}: {len(words)} script words, {len(heard)} heard; caption times spread evenly")
        a0, b0 = (heard[0][1], heard[-1][2]) if heard else (0.05, length - 0.1)
        n = sum(len(w) for w in words)
        times, cur = [], a0
        for w in words:
            d = (b0 - a0) * len(w) / n
            times.append((cur, cur + d))
            cur += d
    out, cur, t0 = [], [], None
    for w, (a, b) in zip(words, times):
        if cur and (len(" ".join(cur + [w])) > 14 or cur[-1][-1] in ".,!?:"):
            out.append([round(t0, 2), round(prev_end, 2), " ".join(cur)])
            cur, t0 = [], None
        if t0 is None:
            t0 = a
        cur.append(w)
        prev_end = b
    out.append([round(t0, 2), round(max(prev_end, t0 + 0.3), 2), " ".join(cur)])
    for i in range(len(out) - 1):
        if out[i + 1][0] - out[i][1] < 0.45:
            out[i][1] = out[i + 1][0]
        out[i][1] = round(max(out[i][1], min(out[i][0] + 0.4, out[i + 1][0])), 2)      # no caption shorter than 0.4 s
    return out


index = {k: i for i, (k, _, _) in enumerate(FILM)}
clips = [[f"{k}-3d-{VER}.mp4", d] for k, d, _ in FILM]
offs, t = [], 0.0
for _, d, _ in FILM:
    offs.append(t)
    t += d
voice, prev_end, bad = [], None, False
for ci, (k, d, takes) in enumerate(FILM):
    for take, start, text in takes:
        ln = dur(HERE / VOICE_DIR / take)
        a, b = offs[ci] + start, offs[ci] + start + ln
        room = d - (start + ln)
        gap = None if prev_end is None else a - prev_end
        flag = ""
        if room < 0.3:
            flag, bad = "  << ends too close to the cut", True
        if gap is not None and gap < MIN_PAUSE:
            flag, bad = flag + "  << pause too short", True
        print(f"{take:8} {k:5} {a:7.2f}-{b:7.2f}  pause before {'  -  ' if gap is None else f'{gap:5.2f}'}  room after {room:4.2f}{flag}")
        voice.append({"take": take, "clip": ci, "start": start, "phrases": phrases(take, text)})
        prev_end = b
sfx = []
for f, a, b, k, at, vol in SFX:
    b = min(b, dur(HERE / "audio" / "sfx" / f))
    if at + (b - a) > FILM[index[k]][1] - 0.26:
        print(f"  << {f} in {k} runs to {at + b - a:.2f} of {FILM[index[k]][1]}"); bad = True
    sfx.append([f, a, round(b, 3), index[k], at, vol])
print(f"total {t:.2f} s, {sum(len(x[2].split()) for _, _, tk in FILM for x in tk)} spoken words, {len(clips)} shots")
if t > 60.0:
    sys.exit("over one minute (Elaine, 2026-11-29: one minute at most)")
if bad:
    sys.exit("fix the timings above")
json.dump({"out": OUT, "fps": 24, "clips_dir": "clips3d", "music": MUSIC, "voice_dir": VOICE_DIR, "sfx_dir": "audio/sfx", "clips": clips,
           "voice": voice, "sfx": sfx}, open(HERE / "edit.json", "w"), indent=1)
print("wrote edit.json ->", OUT)
