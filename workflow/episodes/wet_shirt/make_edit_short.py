#!/usr/bin/env python3
"""Write edit-short.json for the 15-second street short (street-short-brief.md) from the clip list below.   (run with workflow/.venv/bin/python)

Usage: [VOICE=1] make_edit_short.py [out-name.mp4]     then:  EDIT=edit-short.json python3 ../../scripts/episode_edit.py episodes/wet_shirt
Caption times come from each take's own word times (scripts/check_narration.py's Whisper model), not from guesses:
the script's words are matched one to one with the words heard. Captions show the script's spelling (color, fibers)
and its capitals (WOAH, HOLY CHEESE AND CRACKERS!).
It prints every pause between two Narrator lines and stops if one is shorter than MIN_PAUSE, or if a line would end
less than 0.3 s before its clip does.
"""
import json, os, pathlib, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
import check_narration as cn                                              # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "wet-shirt-short-v10.mp4"
JSON = os.environ.get("EDIT_OUT", "edit-short.json")              # which edit file to write
MIN_PAUSE = 0.4
MUSIC = {"file": "Alleycat 4.mp3", "start": 0.0, "gain": 0.09}
# (file in clips/, seconds used)
# v8 clips (2026-11-29): Sol's hand is on the shirt (her note on v6), and the film's little table of ice and its crate
# stand in the street. (v7 was a part render, stopped to make the ice block clear.) v6 clips: v5 with the bystanders turned three-quarters to the lens and kept orange in shade (audit of v5: side-on and
# in plum shade they read as dull red eggs). v5 clips (2026-11-28): her notes on v4: the bystanders are the real Sol model, and Sol holds the shirt at his side in
# shot 1; plus the car and water sounds below. v4 clips (2026-11-28): the style and scene upgrade (style-upgrade-brief.md), scene3d/clips_short3.py. (The v3 clips were
# its first render: the audit found a twig's shadow and a blown leaf across Sol's face; v4 is the fix.) The v2 cut used
# s1-3d-v1, s2-3d-v2, s3-3d-v2, s4-3d-v2, s5-3d-v1; its edit files are kept as edit-short-v2-voice.json / -clean.json.
CLIPS = [
    ("s1-3d-v10.mp4", 3.5),                  # 0  the proud bounce along the busy sidewalk, shirt held aloft
    ("s2-3d-v10.mp4", 2.5),                  # 1  the blue hatchback through the kerb puddle
    ("s3-3d-v10.mp4", 2.5),                  # 2  the splash hits: impact frame, flinch, indigo, steam
    ("s4-3d-v10.mp4", 3.5),                  # 3  the slump over the dripping shirt
    ("s5-3d-v10.mp4", 3.0),                  # 4  he puffs back up, determined
]
# The brief says "No readable text ... anywhere", so the main cut has no narration and no captions (VOICE=0).
# VOICE=1 builds the same picture with the film's opening lines and captions.
TAKES = [
    ("01.wav", 0, 0.38, "WOAH Sol, nice shirt."),
    ("02a.wav", 3, 0.30, "Well."),
    ("02b1.wav", 3, 1.75, "That wasn't so nice."),
    ("02b2.wav", 4, 0.55, "Let's fix this shirt up."),
] if os.environ.get("VOICE") == "1" else []
# (file in audio/sfx, slice start, slice end, clip index, seconds into that clip, volume)
SFX = [
    ["emo-joy.mp3", 0.0, 1.9, 0, 0.10, 0.22],                # the bounce
    ["squeaks-tiny.mp3", 1.08, 1.19, 0, 0.40, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, 0, 0.78, 0.3],
    ["squeaks-tiny.mp3", 1.08, 1.19, 0, 1.16, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, 0, 1.54, 0.3],
    ["squeaks-tiny.mp3", 1.08, 1.19, 0, 1.92, 0.3], ["squeaks-tiny.mp3", 1.64, 1.76, 0, 2.30, 0.3],   # his feet
    # the car and the water (Elaine on v4: "can we add sound efffects for the cars driving by and etc the water splashing?";
    # sources in audio/sfx/src-v5/README.txt). v1 to v4 had one quieter clip here, car-puddle.mp3 at 0.55.
    ["car-pass.mp3", 0.0, 2.2, 1, 0.0, 0.62],                 # the hatchback rushing by on the wet road: loudest as it passes, 0.95 in the shot
    ["puddle-splash.mp3", 0.0, 1.25, 1, 0.93, 0.70],          # its tyres through the kerb puddle: the great spray
    ["water-hit.mp3", 0.0, 1.0, 2, 0.04, 0.70],               # the spray reaching Sol: it starts on the impact frame (0.167 in the shot)
    ["water-splat.mp3", 0.0, 0.80, 2, 0.02, 0.90],            # and slapping onto him and the bricks
    ["shirt-drips.mp3", 0.0, 2.25, 3, 0.05, 0.30],            # drops falling from the wet shirt's hem, quiet under the Narrator
    ["emo-shocked.mp3", 0.0, 1.16, 2, 0.20, 0.3],            # the flinch
    ["emo-sadness.mp3", 0.0, 1.72, 3, 0.45, 0.26] if not TAKES else ["emo-sighing.mp3", 0.0, 0.86, 3, 2.35, 0.2],   # the slump
    ["boing.mp3", 0.0, 1.2, 4, 0.33, 0.3] if not TAKES else ["boing.mp3", 0.0, 0.2, 4, 0.33, 0.3],                    # he springs up
    ["emo-confident.mp3", 0.0, 0.69, 4, 1.62, 0.3],          # set and ready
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
           "voice": voice, "sfx": SFX}, open(HERE / JSON, "w"), indent=1)
print("wrote", JSON, "->", OUT)
