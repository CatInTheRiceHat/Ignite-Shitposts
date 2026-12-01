#!/usr/bin/env python3
"""Write edit.json for FILM V2 of "Why Is A Broom Easier To Balance Upside Down?" from film_plan.py, after joining the
rendered pieces into the groups the edit cuts between.   (run with workflow/.venv/bin/python; film v1's: make_edit_v1.py)

Usage: make_edit.py [out-name.mp4] [clip version] [base version]     then:  python ../../scripts/episode_edit.py episodes/broom_balance
A piece that was not rendered again in [clip version] is taken from [base version] (default v2), so a cut can be made
after re-rendering only some pieces (film v3, 2026-12-01: only c01). The groups and the hook are always made new.

What it does:
  1. Joins each group's pieces (clips3d/<piece>-3d-<ver>.mp4) into clips3d/<group>-3d-<ver>.mp4. A Narrator line can run
     across the cuts inside a group; no sound runs across a cut between groups.
  2. Lays the hook over the first group: "What if you balanced a broom upside down?" at the top, in the captions' own
     look: Rammetto One, white, orange outline (Elaine, 2026-12-01: "can we make it rammento font with that orange
     border so basically the same as the captions"; films v1 and v2 had it in a white serif with a soft shadow). It
     goes on here, after Blender's brush pass, so the brush filter never touches it. HOOK_UNTIL = how long it stays.
  3. Writes edit.json: Bram's takes (audio/bram/edit), caption times from each take's own word times, this film's
     sounds (audio/sfx2), the music.
It stops if two lines are closer than MIN_PAUSE (0.25 s: Elaine, 2026-11-30), if a line or a sound would end less
than 0.25 s before its group does, or if the film is over a minute.
"""
import json, pathlib, re, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "scripts"))
sys.path.insert(0, str(HERE))
import check_narration as cn                                              # noqa: E402
from film_plan import GROUPS, DUR, GDUR, FPS, LINE, WORDS, T_EX01, T_B04, T_D05   # noqa: E402
from PIL import Image, ImageDraw, ImageFont, ImageFilter                   # noqa: E402

OUT = sys.argv[1] if len(sys.argv) > 1 else "broom-film-v2.mp4"
VER = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else "v2"
BASE = sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3].startswith("--") else "v2"
MIN_PAUSE = 0.25
MUSIC = {"file": "Wicked Plan.mp3", "start": 0.38, "gain": 0.075}
VOICE_DIR, SFX_DIR, CLIPS = "audio/bram/edit", "audio/sfx2", HERE / "clips3d"
HOOK = ["What if you balanced", "a broom upside down?"]
HOOK_FONT = str(HERE.parents[1] / "assets" / "fonts" / "RammettoOne-Regular.ttf")     # the captions' font (scripts/episode_edit.py)
HOOK_SIZE, HOOK_STROKE, HOOK_FILL, HOOK_EDGE = 66, 8, "#FFFFFF", "#F07B2A"          # captions: 105 px with a 12 px outline. Rammetto is wide: two full lines fit the frame at 66 px, outline in proportion
HOOK_UNTIL = GDUR["g01"]                                                    # seconds; it is on for the whole first group
SQ1, SQ2 = ("squeaks-tiny.mp3", 1.08, 1.19), ("squeaks-tiny.mp3", 1.64, 1.76)
K1, C02, C03, K2, C10, K3 = DUR["k1"], DUR["c02"], DUR["c03"], DUR["k2"], DUR["c10"], DUR["k3"]
# (file in audio/sfx2, slice start, slice end, group, seconds into that group, volume)
# A sound for what physically happens and for each card's snap; not a sound on every face (Elaine, 2026-11-27).
SFX = [
    ["wind-soft.mp3", 0.0, 1.9, "g01", 0.05, 0.34],                        # the air outside the tower, on the way in
    ["emo-glee.mp3", 0.0, 1.10, "g01", T_EX01, 0.24],                      # "...a broom?": he lights up
    [*SQ1, "g01", T_EX01 + 0.69, 0.25], [*SQ2, "g01", T_EX01 + 0.95, 0.25],  # scurrying to it
    ["spotlight-on.mp3", 0.0, 1.30, "g02", 0.0, 0.50],                     # k1: the spotlight slams on
    ["boing.mp3", 0.0, 0.2, "g02", 0.42, 0.30],                            # the toss
    ["stick-drop.mp3", 0.0, 0.12, "g02", 0.76, 0.35],                      # ...lands on his arm
    ["emo-showmanship.mp3", 0.0, 0.93, "g02", 1.30, 0.20],                 # the hero pose, heard over his eyes
    [*SQ1, "g02", K1 + 0.30, 0.25], [*SQ2, "g02", K1 + 0.74, 0.25],        # c02: the quivering balance
    ["stick-swish.mp3", 0.0, 0.15, "g02", K1 + C02 + 0.02, 0.55],          # c03: the handle whips over
    ["anime-hit.mp3", 0.0, 0.90, "g03", 0.0, 0.55],                        # k2: the hit, on the white frames
    ["books-fall.mp3", 0.0, 0.40, "g03", K2 + 0.48, 0.80],                 # c04: the last book thumps down
    ["emo-shyness.mp3", 0.0, 0.62, "g03", K2 + T_B04 + 0.02, 0.22],        # sheepish, once the line is over
    ["cauldron-bubbling.mp3", 0.0, 3.2, "g04", 0.10, 0.10],                # the cauldron, in view behind him
    [*SQ1, "g04", T_D05 + 0.19, 0.25], [*SQ2, "g04", T_D05 + 0.45, 0.25],  # scurrying to the straw end
    ["boing.mp3", 0.0, 0.2, "g04", T_D05 + 0.99, 0.30],                    # the heave
    [*SQ2, "g04", T_D05 + 2.13, 0.25],                                     # the toss off the top of the heave
    ["stick-drop.mp3", 0.0, 0.12, "g04", T_D05 + 2.55, 0.32],              # ...and it comes down on his arm
    ["emo-amazed.mp3", 0.0, 1.15, "g05", 0.03, 0.18],                      # it stays up!
    [*SQ1, "g05", 3.60, 0.28], [*SQ2, "g05", 3.85, 0.28], [*SQ1, "g05", 4.10, 0.28],       # sliding back under it
    [*SQ2, "g05", 5.00, 0.28], [*SQ1, "g05", 5.25, 0.28],
    ["emo-surprise.mp3", 0.0, 1.13, "g06", 3.05, 0.18],                    # he lets go
    ["stick-drop.mp3", 0.0, 0.42, "g06", 5.35, 0.75],                      # the head-down broom is down
    ["stick-drop.mp3", 0.0, 0.38, "g06", 6.34, 0.62],                      # and, a second later, the head-up one
    ["emo-inspiration.mp3", 0.0, 1.52, "g07", 2.64, 0.26],                 # the idea
    [*SQ1, "g07", 3.55, 0.28], [*SQ2, "g07", 3.80, 0.28], [*SQ1, "g07", 4.05, 0.28],       # an unhurried slide under the lean
    [*SQ1, "g08", 5.30, 0.25], [*SQ2, "g08", 5.56, 0.25],                  # one easy step back under it
    [*SQ1, "g08", 6.68, 0.25], [*SQ2, "g08", 7.02, 0.25],                  # two nods
    ["emo-pleased.mp3", 0.0, 0.72, "g08", 7.40, 0.28],                     # and then pleased
    ["shing.mp3", 0.0, 1.40, "g09", C10 + 0.25, 0.30],                     # k3: the glow card, as he snaps into it
    ["magic-shimmer.mp3", 0.0, 2.0, "g09", C10 + 0.80, 0.20],              # the broom shivers...
    ["stick-swish.mp3", 0.0, 0.15, "g09", C10 + K3 + 0.30, 0.60],          # ...and is gone past us
    ["emo-surprise.mp3", 0.0, 1.13, "g09", C10 + K3 + 0.36, 0.22],         # !
    ["anime-hit.mp3", 0.0, 0.90, "g09", C10 + K3 + 0.83, 0.38],            # the snap onto his eyes
]


def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                                capture_output=True, text=True).stdout)


def hook_png(path, w=1080, h=1920):
    """The hook in the captions' look (Rammetto One, white, orange outline), two lines centred near the top, clear of
    the platform's own bar."""
    font = ImageFont.truetype(HOOK_FONT, HOOK_SIZE)
    wide = max(font.getlength(line) for line in HOOK) + 2 * HOOK_STROKE
    if wide > w - 60:
        sys.exit(f"the hook is {wide:.0f} px wide; the frame is {w}")
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    y0, step = 238, 94
    for i, line in enumerate(HOOK):
        d.text((w // 2, y0 + i * step), line, font=font, fill=HOOK_FILL, anchor="mm", stroke_width=HOOK_STROKE, stroke_fill=HOOK_EDGE)
    im.save(path)


def build_groups():
    hook = CLIPS / f"hook-{VER}.png"
    for g, pieces, _ in GROUPS:
        out = CLIPS / f"{g}-3d-{VER}.mp4"
        srcs = [CLIPS / f"{p}-3d-{VER}.mp4" for p in pieces]
        srcs = [s if s.exists() else CLIPS / s.name.replace(f"-3d-{VER}.mp4", f"-3d-{BASE}.mp4") for s in srcs]
        missing = [s.name for s in srcs if not s.exists()]
        if missing:
            sys.exit(f"not rendered yet: {missing}")
        if out.exists() and all(out.stat().st_mtime > s.stat().st_mtime for s in srcs):
            continue
        cmd = ["ffmpeg", "-v", "error", "-y"]
        for s in srcs:
            cmd += ["-i", str(s)]
        fc = "".join(f"[{i}:v]fps={FPS},setsar=1[v{i}];" for i in range(len(srcs))) + "".join(f"[v{i}]" for i in range(len(srcs))) + f"concat=n={len(srcs)}:v=1:a=0[vc]"
        if g == "g01":
            w, h = [int(x) for x in subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", str(srcs[0])],
                                                   capture_output=True, text=True).stdout.strip().split(",")]
            hook_png(hook)
            cmd += ["-i", str(hook)]
            fc += f";[{len(srcs)}:v]scale={w}:{h}[hk];[vc][hk]overlay=0:0:enable='lt(t,{HOOK_UNTIL:.3f})'[vo]"
        else:
            fc += ";[vc]null[vo]"
        subprocess.run(cmd + ["-filter_complex", fc, "-map", "[vo]", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "12", str(out)], check=True)
        print(f"joined {g}: {' + '.join(s.stem.replace('-3d-', ' ') for s in srcs)} = {dur(out):.2f} s (planned {GDUR[g]:.2f})")


def heard_words(take):
    """The take's words with their times. check_narration stops early on some takes: then the rest of the take is
    listened to by itself and its words are added on."""
    path = HERE / VOICE_DIR / take
    out = list(cn.words(path))
    total = dur(path)
    for _ in range(3):
        if not out or out[-1][2] > total - 0.6:
            break
        t0 = out[-1][2] + 0.02
        with tempfile.TemporaryDirectory() as td:
            part = pathlib.Path(td) / "part.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{t0:.3f}", "-i", str(path), str(part)], check=True)
            more = [(w, a + t0, b + t0) for w, a, b in cn.words(part)]
        if not more:
            break
        out += more
    return out


def spoken(text):
    """The line without its tone tags: "[sarcastic] Oh yeah." -> "Oh yeah." Tags go to the voice only; captions and the
    narration check never see them (Elaine, 2026-12-01)."""
    return re.sub(r"\s*\[[^\]]*\]\s*", " ", text).strip()


def phrases(take, text):
    """[[from, to, words], ...]: two or three of the script's words per caption, timed from the take's own words."""
    words = spoken(text).split()
    heard = heard_words(take)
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


if "--plan" not in sys.argv:
    build_groups()
index = {g: i for i, (g, _, _) in enumerate(GROUPS)}
clips = [[f"{g}-3d-{VER}.mp4", round(GDUR[g], 4)] for g, _, _ in GROUPS]
offs, t = [], 0.0
for g, _, _ in GROUPS:
    offs.append(t)
    t += GDUR[g]
voice, prev_end, bad = [], None, False
for ci, (g, _, takes) in enumerate(GROUPS):
    for take, start, text in takes:
        ln = dur(HERE / VOICE_DIR / take)
        a, b = offs[ci] + start, offs[ci] + start + ln
        room = GDUR[g] - (start + ln)
        gap = None if prev_end is None else a - prev_end
        flag = ""
        if room < 0.25 - 1e-6:
            flag, bad = "  << ends too close to the cut", True
        if gap is not None and gap < MIN_PAUSE - 1e-6:
            flag, bad = flag + "  << pause too short", True
        print(f"{take:8} {g:5} {a:7.2f}-{b:7.2f}  pause before {'  -  ' if gap is None else f'{gap:5.2f}'}  room after {room:4.2f}{flag}")
        voice.append({"take": take, "clip": ci, "start": round(start, 4), "phrases": phrases(take, text) if "--plan" not in sys.argv else []})
        prev_end = b
sfx = []
for f, a, b, g, at, vol in SFX:
    b = min(b, dur(HERE / SFX_DIR / f))
    if at + (b - a) > GDUR[g] - 0.25 + 1e-6:
        print(f"  << {f} in {g} runs to {at + b - a:.2f} of {GDUR[g]:.2f}")
        bad = True
    sfx.append([f, a, round(b, 3), index[g], round(at, 3), vol])
print(f"total {t:.2f} s, {sum(len(spoken(x[2]).split()) for _, _, tk in GROUPS for x in tk)} spoken words, {len(clips)} groups")
if t > 60.0:
    sys.exit("over one minute (Elaine, 2026-11-29: one minute at most)")
if bad:
    sys.exit("fix the timings above")
if "--plan" in sys.argv:
    sys.exit(0)
json.dump({"out": OUT, "fps": FPS, "clips_dir": "clips3d", "music": MUSIC, "voice_dir": VOICE_DIR, "sfx_dir": SFX_DIR, "clips": clips,
           "voice": voice, "sfx": sfx, "min_tail": 0.25}, open(HERE / "edit.json", "w"), indent=1)
print("wrote edit.json ->", OUT)
