#!/usr/bin/env python3
"""Write edit-film.json for the film "Why does a wet patch look darker on a gray shirt?" (script V12) from film_plan.py.
   (run with workflow/.venv/bin/python)

Usage: make_edit_film.py [out-name.mp4]     then:  EDIT=edit-film.json python ../../scripts/episode_edit.py episodes/wet_shirt
The shot lengths and the second each line starts are in film_plan.py (the Blender shots read the same file).
Caption times come from each take's own word times (scripts/check_narration.py), as in make_edit_short.py.
It prints every pause between two Narrator lines and stops if one is shorter than MIN_PAUSE, or if a line would end
less than 0.3 s before its shot does.
"""
import json, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
sys.path.insert(0, str(HERE))
import check_narration as cn                                              # noqa: E402
from film_plan import FILM                                                # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "wet-shirt-film-v3.mp4"
MIN_PAUSE = 0.4
MUSIC = {"file": "Alleycat 4.mp3", "start": 0.0, "gain": 0.09}
VOICE_DIR = "audio/v12/edit"
VER = {"s": "v10", "f": "v3"}                                              # clip versions: the opening, the film's own shots
# (file in audio/sfx, slice start, slice end, shot, seconds into that shot, volume)
# Not a sound on every face (Elaine, 2026-11-27): the beats that matter get one, the faces between them are left bare.
SFX = [
    ["emo-joy.mp3", 0.0, 1.9, "s1", 0.10, 0.22],
    ["squeaks-tiny.mp3", 1.08, 1.19, "s1", 0.40, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, "s1", 0.78, 0.3],
    ["squeaks-tiny.mp3", 1.08, 1.19, "s1", 1.16, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, "s1", 1.54, 0.3],
    ["squeaks-tiny.mp3", 1.08, 1.19, "s1", 1.92, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, "s1", 2.30, 0.3],
    ["film-car-pass.mp3", 0.0, 2.2, "s2", 0.0, 0.62], ["film-puddle-splash.mp3", 0.0, 1.25, "s2", 0.93, 0.70],
    ["film-water-hit.mp3", 0.0, 1.0, "s3", 0.04, 0.70], ["film-water-splat.mp3", 0.0, 0.80, "s3", 0.02, 0.90],
    ["emo-shocked.mp3", 0.0, 1.16, "s3", 0.20, 0.3],
    ["film-shirt-drips.mp3", 0.0, 2.25, "s4", 0.05, 0.30], ["emo-sighing.mp3", 0.0, 0.86, "s4", 2.35, 0.2],
    ["boing.mp3", 0.0, 0.2, "s5", 0.33, 0.3], ["emo-confident.mp3", 0.0, 0.69, "s5", 1.62, 0.3],
    # the film
    ["squeaks-tiny.mp3", 1.08, 1.19, "f03", 0.35, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, "f03", 0.72, 0.3],
    ["squeaks-tiny.mp3", 1.08, 1.19, "f03", 1.09, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, "f03", 1.46, 0.3],
    ["squeaks-tiny.mp3", 1.08, 1.19, "f03", 1.83, 0.3],          # the shake
    ["emo-shyness.mp3", 0.0, 1.0, "f03", 4.85, 0.26],             # caught: the blush
    ["emo-curiosity.mp3", 0.0, 1.0, "f04", 6.50, 0.22],           # same ice. why?
    ["twinkle.mp3", 0.0, 1.0, "f05", 1.90, 0.22],                 # the rays set off
    ["twinkle.mp3", 0.0, 1.0, "f07", 0.30, 0.22],
    ["emo-amazed.mp3", 0.0, 1.0, "f08", 2.90, 0.24],
    ["emo-inspiration.mp3", 0.0, 1.0, "f09a", 1.40, 0.3],         # the idea
    ["twinkle.mp3", 0.0, 0.85, "f13", 7.45, 0.3],                 # awe
    ["emo-pleased.mp3", 0.0, 0.45, "f14", 9.15, 0.28],            # after the nod
    ["emo-joy.mp3", 0.0, 1.9, "f15", 6.35, 0.18],                 # dry again
    ["splash-sit.mp3", 0.0, 1.0, "f16", 4.80, 0.55],              # the dunk
    ["emo-shyness.mp3", 0.0, 1.0, "f16", 8.25, 0.28],             # mortified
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
        if cur and (len(" ".join(cur + [w])) > 14 or cur[-1][-1] in ".,!?"):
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
        # no caption shorter than 0.4 s: Whisper sometimes times a word as zero long ("Sol," never showed in film v2)
        out[i][1] = round(max(out[i][1], min(out[i][0] + 0.4, out[i + 1][0])), 2)
    return out


index = {k: i for i, (k, _, _) in enumerate(FILM)}
clips = [[f"{k}-3d-{VER[k[0]]}.mp4", d] for k, d, _ in FILM]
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
if bad:
    sys.exit("fix the timings above")
json.dump({"out": OUT, "fps": 24, "clips_dir": "clips3d", "music": MUSIC, "voice_dir": VOICE_DIR, "sfx_dir": "audio/sfx", "clips": clips,
           "voice": voice, "sfx": sfx}, open(HERE / "edit-film.json", "w"), indent=1)
print("wrote edit-film.json ->", OUT)
