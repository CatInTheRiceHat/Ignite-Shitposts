"""Demo shots for Sol's set moves (moves_rig.py), on the wet-shirt film's street: one shot a move, plus one that chains
three. exec()'d by render_moves.py after the kit, the street short's shots (for its stage and its crowd) and moves_rig.py.

    clipwalk  cliprun  clipscurry  clipsneak  clipstrut  cliptrudge  clipskip      one move each, left to right
    cliproute                                                                     walk in, turn to us, startled, scurry off
    clipspot                                                                      running on the spot (the slip gag's legs)

He goes along the sidewalk from screen left to x = 0.5, the camera riding with him from in front and to his right, as
in the street short's first shot. His body is turned most of the way to the lens (cheat) while his feet step along the
sidewalk; side-on he would show no face.
"""
CAM_OFF, TGT_OFF, LENS = (1.30, -3.55, 0.78), (0.14, -1.25, 0.56), 30
LANE_Y = SOL[1]
END_X = 0.5
DEMO = {  # move: (metres, expression)
    "walk": (1.35, "normal"), "run": (3.08, "determined"), "scurry": (1.76, "shocked"), "sneak": (0.85, "normal"),
    "strut": (1.19, "smug"), "trudge": (0.70, "sad"), "skip": (2.04, "happy"),
}


def _stage(name, n, sol_x):
    sol, sh, folk = _short(name, n, sol_x=sol_x, walk=True)
    for o in [sh["root"]] + list(sh["root"].children_recursive):  # no shirt here
        o.hide_render = True
    keep = os.environ.get("FOLK", "w1,w3").split(",")      # each citizen is a whole Sol with his eye rig: slow to render. A few are enough here
    for nm in list(folk):
        if nm not in keep:
            for o in [folk[nm]["root"]] + list(folk[nm]["root"].children_recursive):
                bpy.data.objects.remove(o)
            S["keys"] = [(o, p) for o, p in S["keys"] if _alive(o)]
            folk[nm] = None
    cam = build_cam(LENS, fstop=2.4)
    if os.environ.get("BRUSH", "1") == "1":                       # BRUSH=0: no brush pass, for a quick look at the motion only
        brushwork()
    return sol, folk, cam


def _alive(o):
    try:
        o.name
        return True
    except ReferenceError:
        return False


def _crowd(folk, tf, f):
    """The street short's crowd, for the citizens that were kept."""
    for nm, loc, yaw in (("w1", (0.6 + 0.62 * tf, 0.55, 0), 52), ("w2", (1.1 - 0.55 * tf, 1.05, 0), -52),
                         ("w3", (-0.9 - 0.70 * tf, 0.36, 0), -50), ("w4", (-1.3 + 0.50 * tf, 1.35, 0), 54)):
        if folk.get(nm):
            pose_folk(folk[nm], tf, loc=loc, yaw=yaw, bob=1.0, blink_at_=(2.0,), f=f)
    for nm, base, ph in (("s1", 40, 0.0), ("s2", -40, 1.7), ("s3", 40, 0.9), ("s4", -40, 2.6)):
        if folk.get(nm):
            talk = math.sin(TAU * 0.6 * tf + ph)
            pose_folk(folk[nm], tf, yaw=base + 6 * talk, lean=4.0 * talk if base > 0 else -4.0 * talk, bob=0.25, blink_at_=(1.5 + ph,), f=f)


def _follow(cam, x):
    cam((x + CAM_OFF[0], CAM_OFF[1], CAM_OFF[2]), (x + TGT_OFF[0], TGT_OFF[1], TGT_OFF[2]))


def _one(gait):
    dist, expr = DEMO[gait]
    t0 = 0.45
    t1 = t0 + move_time(gait, dist)
    n = sec(t1 + 0.75)
    x0 = END_X - dist
    sol, folk, cam = _stage("move_" + gait, n, x0)
    path = [(x0, LANE_Y), (END_X, LANE_Y)]
    TL = [(0.0, "normal"), (t0 - 0.12, expr)] if expr != "normal" else [(0.0, "normal")]

    def at(t):
        m = move(t, gait, path, t0, t1)
        return m["loc"][0], m

    def state(t, f):
        x, _ = at(pose_time(t))                                   # the camera rides with the pose that is on screen
        _follow(cam, x)
        _crowd(folk, t, f)
        x, m = at(t)
        m = move(t, gait, path, t0, t1, toward=(x + CAM_OFF[0], CAM_OFF[1]), cheat=0.7)
        shifty = 0.5 * math.sin(TAU * 0.45 * t) if gait == "sneak" else 0.12
        act_move(sol, t, f, TL, m, blinks=(0.2, t1 + 0.3), look=(shifty, 0.25 if gait != "trudge" else -0.3),
                 flicker=1.0 + 0.9 * m["speed"])
    return animate(n, state)


def clipwalk():
    return _one("walk")


def cliprun():
    return _one("run")


def clipscurry():
    return _one("scurry")


def clipsneak():
    return _one("sneak")


def clipstrut():
    return _one("strut")


def cliptrudge():
    return _one("trudge")


def clipskip():
    return _one("skip")


def cliproute():
    """He strolls in, turns to face us, something startles him (3.25), and he scurries back the way he came.
    The walk is 0.9 m: 6 steps, 2.1 s at its own pace, so it has arrived (2.43) before the turn takes him (2.45). The
    first version started the turn at 2.15 with a 1.2 m walk that needed until 3.05: he jumped the last 48 cm (Elaine:
    "the walk animation like phases and teleports a bit")."""
    n = sec(6.1)
    start = (-1.2, LANE_Y)
    sol, folk, cam = _stage("move_route", n, start[0])
    PLAN = [("walk", (-0.3, LANE_Y), 0.3), ("turn", 12, 2.65), ("scurry", (-1.9, LANE_Y - 0.1), 3.85)]
    TL = [(0.0, "happy"), (3.25, "startled")]
    P, T = (0.75, -4.1, 0.80), (-0.85, -1.25, 0.56)

    def state(t, f):
        cam(P, T)
        _crowd(folk, t, f)
        m = route(t, start, PLAN, yaw=40, toward=P, cheat=0.7)
        act_move(sol, t, f, TL, m, blinks=(1.0,), look=(0.1, 0.25), flicker=1.0 + 0.9 * m["speed"],
                 squash=-0.05 * bump(t, 3.30, 3.70))
    return animate(n, state)


def clipspot():
    """Legs running, getting nowhere: the first half of the slip gag."""
    n = sec(3.0)
    sol, folk, cam = _stage("move_spot", n, 0.0)
    TL = [(0.0, "determined"), (1.9, "surprised")]

    def state(t, f):
        _follow(cam, 0.0)
        _crowd(folk, t, f)
        m = move(t, "run", None, 0.4, 2.4, at=(0.0, LANE_Y, 0.0), yaw=35)
        act_move(sol, t, f, TL, m, look=(0.1, 0.2))
    return animate(n, state)
