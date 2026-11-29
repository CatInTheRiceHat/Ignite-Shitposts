#!/usr/bin/env python3
"""Write edit.json for the wet-shirt episode from the clip list and the takes below.   (run with workflow/.venv/bin/python)

Usage: make_edit.py [out-name.mp4]     then:  python3 ../../scripts/episode_edit.py episodes/wet_shirt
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

OUT = sys.argv[1] if len(sys.argv) > 1 else "wet-shirt-v1.mp4"
MIN_PAUSE = 0.8
MUSIC = {"file": "Alleycat 4.mp3", "start": 0.0, "gain": 0.09}
# (file in clips/, seconds used)
CLIPS = [
    ("01-paint-v2.mp4", 6.0),               # 0  fly in, "WOAH Sol, nice shirt."
    ("02-paint-v1.mp4", 4.95),              # 1  the car, the splash, the silence, "Well." (a dark blot comes onto the bricks after 5.2 s, so the clip stops here)
    ("02b-paint-v2.mp4", 5.0),              # 2  "That wasn't so nice. Let's fix this shirt up."
    ("03-paint-v1-nosmile.mp4", 7.6),       # 3  the shimmy, "Are you finished?", "It's not a stain."
    ("04a-paint-v1-arrows.mp4", 4.1),       # 4  push in to the cloth
    ("04b-paint-v1-arrows.mp4", 7.3),       # 5  the dry weave scatters light back
    ("05-paint-v1-arrows.mp4", 7.1),        # 6  the wet slice: light sinks deeper
    ("06-paint-v1.mp4", 3.1),               # 7  the stare (no words)
    ("07-paint-v1-arrows.mp4", 7.6),        # 8  total internal reflection
    ("08-paint-v1-arrows.mp4", 6.5),        # 9  dry against wet on his tee
    ("09-paint-v1.mp4", 9.9),               # 10 the conclusion and the nod
    ("10-paint-v1.mp4", 8.2),               # 11 the advice, the strut, the slip, the outburst
    ("11-paint-v1-push.mp4", 3.75),         # 12 the patch, the scoot (no words). Pushed in 1.5x: the painter drew him small and
                                            #    the patch is the punchline. He leaves this tighter frame at 3.7 s.
]
# (take in audio/edit, clip index, start in that clip, the script's words)
TAKES = [
    ("01.wav", 0, 2.30, "WOAH Sol, nice shirt."),
    ("02a.wav", 1, 3.60, "Well."),
    ("02b.wav", 2, 0.50, "That wasn't so nice. Let's fix this shirt up."),
    ("03a.wav", 3, 3.35, "Are you finished?"),
    ("03b.wav", 3, 5.55, "It's not a stain."),
    ("04a.wav", 4, 0.30, "Light scatters wherever two different materials meet,"),
    ("04b.wav", 5, 0.35, "and air and cotton are very different, so dry cloth scatters sunlight right back at you."),
    ("05.wav", 6, 0.40, "Water bends light almost like cotton does, so light scatters less and sinks deeper."),
    ("07.wav", 8, 0.40, "The water's surface reflects escaping light back in, which is called total internal reflection."),
    ("08.wav", 9, 0.50, "It passes the dyed fibers again, so they absorb even more."),
    ("09.wav", 10, 1.00, "The cloth never changed color, it just looks darker because less light reaches your eyes, since more of it gets absorbed."),
    ("10a.wav", 11, 0.50, "And next time, make sure that you don't stain anywhere suspicious looking."),
    ("10b.wav", 11, 5.60, "HOLY CHEESE AND CRACKERS!", 0.5),      # he cuts in on the splash, on purpose
]
# (file in audio/sfx, slice start, slice end, clip index, seconds into that clip, volume)
SFX = [
    ["emo-pride.mp3", 0.0, 1.03, 0, 0.55, 0.26],             # the proud pose, before the voice
    ["car-puddle.mp3", 0.0, 2.3, 1, 0.0, 0.5],               # the car through the puddle; its loudest moment is the splash
    ["emo-shocked.mp3", 0.0, 1.16, 1, 1.5, 0.3],             # the wide eyes; then nothing until "Well."
    ["squeaks-tiny.mp3", 1.08, 1.19, 3, 0.45, 0.35], ["squeaks-tiny.mp3", 1.64, 1.76, 3, 0.72, 0.35],
    ["squeaks-tiny.mp3", 1.08, 1.19, 3, 0.99, 0.35], ["squeaks-tiny.mp3", 1.64, 1.76, 3, 1.26, 0.35],
    ["squeaks-tiny.mp3", 1.08, 1.19, 3, 1.53, 0.35],        # the shimmy
    ["emo-bewilderment.mp3", 0.0, 0.54, 3, 2.05, 0.3],       # the question mark: still there
    ["twinkle.mp3", 0.0, 1.24, 5, 1.5, 0.14],                # the light coming back off the dry cloth
    ["emo-thought.mp3", 0.0, 1.27, 7, 0.1, 0.28],            # the stare
    ["emo-amazed.mp3", 0.0, 1.15, 9, 5.0, 0.3],              # the stars
    ["splash-sit.mp3", 0.0, 1.0, 11, 5.42, 0.45],            # he sits down in the puddle
    ["emo-worry.mp3", 0.0, 0.53, 12, 1.0, 0.32],             # he looks down
    ["squeaks-tiny.mp3", 1.08, 1.19, 12, 2.95, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, 12, 3.12, 0.3],
    ["squeaks-tiny.mp3", 1.08, 1.19, 12, 3.29, 0.3],                                                      # the scoot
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
json.dump({"out": OUT, "music": MUSIC, "voice_dir": "audio/edit", "sfx_dir": "audio/sfx", "clips": [list(c) for c in CLIPS],
           "voice": voice, "sfx": SFX}, open(HERE / "edit.json", "w"), indent=1)
print("wrote edit.json ->", OUT)
