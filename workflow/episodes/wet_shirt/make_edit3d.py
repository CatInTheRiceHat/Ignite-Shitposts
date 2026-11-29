#!/usr/bin/env python3
"""Write edit-3d.json for the 3D wet-shirt film (script V12) from the clip list and the takes below.   (run with workflow/.venv/bin/python)

Usage: make_edit3d.py [out-name.mp4]     then:  EDIT=edit-3d.json python3 ../../scripts/episode_edit.py episodes/wet_shirt
Caption times come from each take's own word times (scripts/check_narration.py's Whisper model), not from guesses:
the script's words are matched one to one with the words heard. Captions show the script's spelling (color, fibers)
and its capitals (WOAH, HOLY CHEESE AND CRACKERS!).
It prints every pause between two Narrator lines and stops if one is shorter than MIN_PAUSE, or if a line would end
less than 0.3 s before its clip does.
"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
import check_narration as cn                                              # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "wet-shirt-3d-v2.mp4"
MIN_PAUSE = 0.8
MUSIC = {"file": "Alleycat 4.mp3", "start": 0.0, "gain": 0.09}
# (file in clips/, seconds used)
CLIPS = [
    ("01-3d-v5.mp4", 6.0),                  # 0  fly in, "WOAH Sol, nice shirt."
    ("02-3d-v5.mp4", 9.4),                  # 1  the car, the splash on the shirt, the silence, the line
]
# (take in audio/edit, clip index, start in that clip, the script's words)
TAKES = [
    ("01.wav", 0, 2.30, "WOAH Sol, nice shirt."),
    ("02-pauses.wav", 1, 3.70, "Well. That wasn't so nice. Let's fix this shirt up."),
]
# (file in audio/sfx, slice start, slice end, clip index, seconds into that clip, volume)
SFX = [
    ["emo-pride.mp3", 0.0, 1.03, 0, 0.55, 0.26],             # the proud pose, before the voice
    ["car-puddle.mp3", 0.0, 2.3, 1, 0.0, 0.5],               # the car through the puddle; its loudest moment is the splash
    ["emo-shocked.mp3", 0.0, 1.16, 1, 1.5, 0.3],             # the wide eyes; then nothing until "Well."
]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def phrases(take, text):
    """[[from, to, words], ...]: two or three of the script's words per caption, timed from the take's own words."""
    words = text.split()
    heard = cn.words(HERE / "audio" / "edit" / take)
    length = dur(HERE / "audio" / "edit" / take)
    if len(heard) == len(words):
        times = [(a, b) for _, a, b in heard]
    else:                                                # Whisper split or merged a word: spread the words evenly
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
        if cur and (len(" ".join(cur + [w])) > 14 or cur[-1][-1] in ".,!?"):
            out.append([round(t0, 2), round(prev_end, 2), " ".join(cur)])
            cur, t0 = [], None
        if t0 is None:
            t0 = a
        cur.append(w)
        prev_end = b
    out.append([round(t0, 2), round(max(prev_end, t0 + 0.3), 2), " ".join(cur)])
    for i in range(len(out) - 1):                        # a caption stays up until the next one starts, within a breath
        if out[i + 1][0] - out[i][1] < 0.45:
            out[i][1] = out[i + 1][0]
    return out


offs, t = [], 0.0
for _, d in CLIPS:
    offs.append(t)
    t += d
voice, prev_end, bad = [], None, False
for take, ci, start, text, *rest in TAKES:
    need = rest[0] if rest else MIN_PAUSE
    ln = dur(HERE / "audio" / "edit" / take)
    a, b = offs[ci] + start, offs[ci] + start + ln
    room = CLIPS[ci][1] - (start + ln)
    gap = None if prev_end is None else a - prev_end
    flag = ""
    if room < 0.3:
        flag, bad = "  << ends too close to the cut", True
    if gap is not None and gap < need:
        flag, bad = flag + "  << pause too short", True
    print(f"{take:8} clip {ci:2}  {a:6.2f}-{b:6.2f}  pause before {'  -  ' if gap is None else f'{gap:5.2f}'}  room after {room:4.2f}{flag}")
    voice.append({"take": take, "clip": ci, "start": start, "phrases": phrases(take, text)})
    prev_end = b
print(f"total {t:.2f} s, {sum(len(x[3].split()) for x in TAKES)} spoken words")
if bad:
    sys.exit("fix the timings above")
json.dump({"out": OUT, "fps": 24, "clips_dir": "clips3d", "music": MUSIC, "voice_dir": "audio/edit", "sfx_dir": "audio/sfx", "clips": [list(c) for c in CLIPS],
           "voice": voice, "sfx": SFX}, open(HERE / "edit-3d.json", "w"), indent=1)
print("wrote edit-3d.json ->", OUT)
