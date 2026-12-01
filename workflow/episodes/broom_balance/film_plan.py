"""The film's shot list, FILM V2: "Why Is A Broom Easier To Balance Upside Down?" (script V3; Elaine, 2026-11-30:
"please just regenerate the video but with the new 2.5 guidelines"). V1's plan is film_plan_v1.py.

Plain Python, read by both sides: scene3d/clips.py (inside Blender) times Sol's acting to these numbers, and
make_edit.py (the edit) places the takes at the same seconds. Change a number here and both follow.

PIECES  what Blender renders: (name, frames at 24 a second). c.. is a shot in the tower; k.. is a graphic card of the
        anime energy layer (its own small scene). A piece can hold several shots: the camera cuts inside it (CUTS).
GROUPS  what the edit sees as one clip: pieces joined end to end, so a Narrator line can run across the cuts inside a
        group. Each line: (take in audio/bram/edit, seconds into the GROUP it starts, the words).
Narrator: Bram (config/voices.json). His eight takes are 32.6 s. Where one line follows another with nothing between,
the gap is 0.25 s (Elaine, 2026-11-30: "chop that to 0.25"): the earlier line ends 0.25 s before its group does and the
next starts on the next group's first frames.
"""
FPS = 24
# where the Narrator's line starts inside the PIECE it begins in
LINE = {"c01": 1.05, "c04": 0.80, "c05": 0.30, "c06": 0.02, "c07": 0.02, "c08": 0.02, "c09": 0.02, "c10": 0.02}
# seconds into each take at which its words start (scripts/check_narration.py --words on audio/bram/edit)
WORDS = {
    "01": {"Does": 0.0, "hat": 0.52, "broom": 1.32, "end": 1.58},
    "04": {"Good": 0.0, "heavens": 0.24, "Sol": 0.98, "end": 1.38},      # written without its comma (Elaine, 2026-11-30): one breath
    "05": {"Try": 0.0, "heavy": 0.76, "up": 1.38, "end": 1.70},
    "06": {"Balancing": 0.0, "catching": 1.26, "It": 2.24, "lean": 2.86, "and": 3.40, "slide": 3.60, "before": 4.76, "falls": 5.22, "end": 5.50},
    "07": {"Gravity": 0.0, "both": 1.98, "but": 2.74, "low": 3.10, "short": 4.10, "tips": 4.92, "fast": 5.20, "end": 5.70},
    "08": {"Up": 0.0, "it": 0.98, "longer": 1.64, "so": 2.82, "slowly": 3.26, "end": 3.74},
    "09": {"A": 0.0, "heavy": 1.84, "top": 2.62, "because": 3.30, "high": 3.70, "slowly": 4.58, "so": 5.06, "catch": 5.84, "end": 6.34},
    "10": {"Next": 0.0, "keep": 1.72, "heavy": 2.04, "up": 2.56, "so": 2.94, "stays": 3.42, "put": 3.66, "end": 4.00},
}


def _fr(seconds):
    return int(round(seconds * FPS))


# Three pieces follow their line's own words, so a re-recorded take only needs its word times changed above:
T_EX01 = LINE["c01"] + WORDS["01"]["broom"] + 0.30               # c01: "broom?" lands and he lights up; the cut to s02 is 0.58 s later
C01_CUT = _fr(T_EX01 + 0.58) + 1
T_B04 = LINE["c04"] + WORDS["04"]["end"] + 0.12                   # c04: the line is over; he goes sheepish
T_D05 = LINE["c05"] + WORDS["05"]["heavy"] + 0.25                 # c05: on "heavy" his face sets; the cut to s10 is 0.19 s later
C05_CUT = _fr(T_D05 + 0.19) + 1
PIECES = [("c01", C01_CUT - 1 + 32), ("k1", 58), ("c02", 36), ("c03", 12), ("k2", 34), ("c04", _fr(T_B04 + 0.90)), ("c05", _fr(T_D05 + 3.02)),
          ("c06", 150), ("c07", 168), ("c08", 106), ("c09", 201), ("c10", 71), ("k3", 38), ("c11", 58)]
FR = dict(PIECES)
DUR = {k: n / FPS for k, n in PIECES}
# camera cuts inside a piece, in frames from its start (the first frame of the new shot), and what each shot is
CUTS = {
    "c01": [(1, "s01 fly-in through the south window, down onto Sol"), (C01_CUT, "s02 low two-shot: Sol and the broom on the bench")],
    "k1": [(1, "s03 SPOTLIGHT card: low hero shot, he tosses the broom head-down onto his arm"), (31, "s04 extreme close-up of his eyes")],
    "c02": [(1, "s05 over his shoulder, up the wobbling handle")],
    "c03": [(1, "s06 riding the handle's tip into the books; last frame is the impact frame")],
    "k2": [(1, "s07 IMPACT BURST card: 2 white frames, then Sol shocked on blue speed lines"), (17, "s07b snap to his ring eyes, held")],
    "c04": [(1, "s08 from under the workbench: the mess, Sol frozen")],
    "c05": [(1, "s09 medium on Sol listening"), (C05_CUT, "s10 low: he gets under the broom and heaves it up, then hops it onto his arm")],
    "c06": [(1, "s11 medium: the broom's foot on his arm"), (55, "s12 riding the top of the broom, looking down at him"), (117, "s13 low and close from the side: his feet scurry")],
    "c07": [(1, "s14 medium: Sol between the two brooms"), (65, "s15 wide, low and steady: both let go, slow motion, gold arcs")],
    "c08": [(1, "s16 over his shoulder, up the handle: the long arc"), (63, "s17 front three-quarter: the idea, then joy")],
    "c09": [(1, "s18 medium close, easing in: he listens"), (80, "s19 low, looking up the broom"), (128, "s20 front medium: the catch, two nods, happy")],
    "c10": [(1, "s21 from the window: proud, the broom on his arm")],
    "k3": [(1, "s22 GLOW card: low hero shot, smug, sparkles and hearts")],
    "c11": [(1, "s23 from the bench side: the broom lifts off and flies side-on out of the north window"), (21, "s24 cut to his ring eyes, snap zoom, held; the end")],
}
GROUPS = [
    ("g01", ["c01"], [("01.wav", LINE["c01"], "Does that hat come with a broom?")]),
    ("g02", ["k1", "c02", "c03"], []),
    ("g03", ["k2", "c04"], [("04.wav", DUR["k2"] + LINE["c04"], "Good heavens Sol.")]),
    ("g04", ["c05"], [("05.wav", LINE["c05"], "Try putting the heavy end up.")]),
    ("g05", ["c06"], [("06.wav", LINE["c06"], "Balancing is just catching: it starts to lean and you slide back under it before it falls.")]),
    ("g06", ["c07"], [("07.wav", LINE["c07"], "Gravity pulls just as hard on both, but a low weight falls a short way and tips fast.")]),
    ("g07", ["c08"], [("08.wav", LINE["c08"], "Up high, it swings a longer arc so it tips slowly.")]),
    ("g08", ["c09"], [("09.wav", LINE["c09"], "A broom balances best with the heavy end on top because a high weight tips slowly so you can catch it.")]),
    ("g09", ["c10", "k3", "c11"], [("10.wav", LINE["c10"], "Next time you balance one, keep the heavy end up so it stays put.")]),
]
GDUR = {g: sum(DUR[p] for p in ps) for g, ps, _ in GROUPS}
TOTAL = sum(DUR.values())
START = {}
_t = 0.0
for _k, _n in PIECES:
    START[_k] = _t
    _t += _n / FPS
