"""The film's shot list: "Why does a wet patch look darker on a gray shirt?" (script V12; Elaine's go 2026-11-29).

Plain Python, read by both sides: scene3d/clips_film.py (inside Blender) times Sol's acting to these line starts, and
make_edit_film.py (the edit) places the same takes at the same seconds. Change a number here and both follow.

Each entry: (shot, seconds, [(take in audio/v12/edit, seconds into the shot it starts, the words), ...]).
The first five shots are the 15-second street short (scene3d/clips_short3.py); f03 to f16 are scene3d/clips_film.py.
Lengths follow Arthur's real takes: a line starts at least 0.5 s into its shot and leaves at least 0.7 s after it.
"""
FILM = [
    ("s1", 3.5, [("01.wav", 0.38, "WOAH Sol, nice shirt.")]),
    ("s2", 2.5, []),
    ("s3", 2.5, []),
    ("s4", 3.5, [("02a.wav", 0.30, "Well."), ("02b1.wav", 1.75, "That wasn't so nice.")]),
    ("s5", 3.0, [("02b2.wav", 0.55, "Let's fix this shirt up.")]),
    ("f03", 11.4, [("03a.wav", 3.70, "Are you finished?"), ("03b.wav", 6.30, "Relax, Sol, it's not a stain, it's clear water.")]),
    ("f04", 8.9, [("04.wav", 0.60, "Look at this, Sol. A block of ice is clear. Crush it, and it turns white. Same ice. Why?")]),
    ("f05", 9.8, [("05.wav", 0.50, "Here's the trick. Light slows down when it enters ice. And whenever light changes speed, a little of it bounces back.")]),
    ("f06", 6.3, [("06.wav", 0.60, "A block has just two faces, so most of the light sails right through.")]),
    ("f07", 8.4, [("07.wav", 0.50, "Crushed ice has thousands of tiny faces. Light bounces off every one, in every direction.")]),
    ("f08", 7.3, [("08.wav", 0.60, "That's called scattering. And all that light coming back out is what you see as white.")]),
    ("f09a", 4.6, [("09a.wav", 0.70, "Your dry shirt is like the crushed ice, Sol.")]),
    ("f09b", 7.4, [("09b.wav", 0.50, "Thin cotton fibers with air in between scatter the sunlight, so the gray looks pale.")]),
    ("f10", 9.3, [("10.wav", 0.50, "Now add water. Light moves through water almost as fast as through cotton. So hardly any of it bounces back.")]),
    ("f11", 7.7, [("11.wav", 0.60, "The wet fibers are like the clear block now, not the crushed ice. So where does the light go?")]),
    ("f12", 10.8, [("12.wav", 0.50, "Deeper. Past more and more gray dye. And the dye soaks up a little light on every pass. That's called absorbing.")]),
    ("f13", 8.6, [("13.wav", 0.60, "Now look at your shirt. The dry part sends lots of light back. The wet patch, hardly any.")]),
    ("f14", 9.9, [("14.wav", 0.90, "The cloth never changed color, it only looks darker because more light is absorbed and less comes back to your eyes.")]),
    ("f15", 9.2, [("15.wav", 0.70, "And when it dries, air fills the gaps again. The light bounces back, and the gray is pale again.")]),
    ("f16", 10.4, [("16a.wav", 0.70, "Good as new. Just keep it away from the puddle."), ("16b.wav", 5.75, "OH MY GOODNESS!")]),
]
DUR = {k: d for k, d, _ in FILM}
START = {}
_t = 0.0
for _k, _d, _ in FILM:
    START[_k] = _t
    _t += _d
TOTAL = _t
