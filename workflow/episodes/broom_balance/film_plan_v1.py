"""The film's shot list: "Why Is A Broom Easier To Balance Upside Down?" (script V2; Elaine's go 2026-11-29).

Plain Python, read by both sides: scene3d/clips.py (inside Blender) times Sol's acting to these line starts, and
make_edit.py (the edit) places the same takes at the same seconds. Change a number here and both follow.

Each entry: (shot, seconds, [(take in audio/edit, seconds into the shot it starts, the words), ...]).
Lengths follow Arthur's real takes (audio/rounds/1, all eight clean on the first round; he read about a quarter faster
than the script's estimate, so the film runs about 55 s, not 59). A line starts at least 0.5 s into its shot and leaves
at least 0.7 s after it.
"""
FILM = [
    ("c01", 4.6, [("01.wav", 1.45, "Does that hat come with a broom?")]),
    ("c02", 1.6, []),
    ("c03", 0.5, []),
    ("c04", 4.3, [("04.wav", 1.40, "GOOD HEAVENS, Sol!")]),
    ("c05", 3.9, [("05.wav", 0.55, "Try putting the heavy end up.")]),
    ("c06", 8.3, [("06.wav", 0.70, "Balancing is just catching: it starts to lean and you slide back under it before it falls.")]),
    ("c07", 9.0, [("07.wav", 0.60, "Gravity pulls just as hard on both, but a low weight falls a short way and tips fast.")]),
    ("c08", 6.0, [("08.wav", 0.60, "Up high, it swings a longer arc so it tips slowly.")]),
    ("c09", 9.8, [("09.wav", 0.60, "A broom balances best with the heavy end on top because a high weight tips slowly so you can catch it.")]),
    ("c10", 7.0, [("10.wav", 0.60, "Next time you balance one, keep the heavy end up so it stays put.")]),
]
DUR = {k: d for k, d, _ in FILM}
START = {}
_t = 0.0
for _k, _d, _ in FILM:
    START[_k] = _t
    _t += _d
TOTAL = _t
