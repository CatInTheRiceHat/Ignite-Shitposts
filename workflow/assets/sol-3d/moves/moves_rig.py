"""Sol's set moves: ready-made ways of getting from one place to another (walk, run, scurry, sneak, strut, trudge,
skip), so a clip names a move instead of hand-writing a waddle. Elaine, 2026-11-30: "can we make sol have set walking
animatons/running animations/etc so we can use them in the clips".

exec() this after the scene kit (rig.py, base.py, street3.py: it uses act(), track(), D, S). README.md beside this
file shows every move and how to call it; clips_moves.py is the demo reel.

    m = move(t, "walk", path=[(-1.0, -1.35), (0.6, -1.35)], t0=0.5, toward=CAM_POS, cheat=0.5)
    act_move(sol, t, f, TL, m, look=(0.1, 0.3), blinks=(1.2,))            # instead of act()

    PLAN = [("walk", (0.6, -1.35), 0.5), ("turn", 0, 3.0), ("run", (-2.0, -1.2), 4.2)]
    m = route(t, start=(-1.0, -1.35), plan=PLAN, toward=CAM_POS, cheat=0.5)

How a move is built:
  - The feet drive it. The cycle's phase comes from the DISTANCE he has covered, not from the clock, so a planted foot
    stays where it was put while his body passes over it (no skating), however the speed eases in and out. He starts
    and stops with his feet together: the cycle begins and ends at the moment one foot is under him and the other is
    passing it, and the passing foot is simply lifted from, or set down on, that spot.
  - His legs are 0.18 long and show 0.06 below his body, so the feet can only reach about 0.10 either way. A move's
    step length is kept to what they can really cover; the body does the acting: it bobs, squashes on each landing,
    rocks over the planted foot, twists with the leading foot, and his arms and flame tips follow.
  - walk, sneak, strut, trudge and scurry always have a foot on the ground. run and skip leave it for a moment on
    every step, as a run does, and land again (current-rules.md section 4: "after a hop he comes back down").
  - A wind-up dip before he sets off, and a springy settle when he arrives (her "bouncy, dynamic" note).
Sol stays on twos: animate() holds each pose two frames. Give a tracking camera pose_time(t) instead of t, so it rides
with the held pose and he does not judder in the frame.
"""
import math

_TAU = 2 * math.pi
HIP = 0.17                # how high his legs join his body: a foot swings about this point
REACH = 0.105             # as far as a foot can go forward or back from under him

# step: metres per footfall.  rate: footfalls a second at its own pace (used when no arrival time is given).
# duty: the part of the cycle each foot spends on the ground (under 0.5 = both feet off the ground between steps).
# lift: how high the passing foot comes.  skim: the part of each end of the swing where the foot drags on the ground.
# bob: his body's rise over the planted foot (walks).  air: how high he leaves the ground between steps (runs).
# squash / stretch: on each landing / in the air.  crouch: held squash for the whole move (negative = standing tall).
# rock: degrees he tips over the planted foot.  sway: metres his body shifts over it.  twist: degrees with the leading foot.
# pitch: lean for the whole move (negative = forward).  nod: extra pitch on each step.  brake: lean back as he stops.
# arms: (raise, forward) for the arm on screen left and the one on screen right.  swing: degrees they swing against
# the feet.  flap: degrees they wave up and down, one after the other.  reach: degrees they lift with each bounce.
# tip: his flame tips: side = how far they lag his rocking, back = how far they stream behind him (negative = droop forward).
# pulse: 0 = an even pace .. 1 = step, pause with the foot in the air, step.  antic / settle: the dip before, the spring after.
# hang (optional, for a move with air): 0 = a plain arc .. 1 = up quickly, a long float at the top, slower coming down.
# Time in the air on each step = (0.5 - duty) / 0.5 / rate seconds. Sol is drawn 12 poses a second, so under about 0.25 s
# a hop is one or two poses and reads as a pop, not a hop.
# These numbers are the moves Elaine approved on 2026-12-01 (reel d3): "looks good! i think we can put this into guidelines now". Change one only when she asks.
GAITS = {
    # everyday: a cozy waddle
    "walk":   dict(step=0.15, rate=3.2, duty=0.50, lift=0.050, skim=0.00, bob=0.028, air=0.0, squash=0.030, stretch=0.0, crouch=0.0,
                   rock=5.0, sway=0.015, twist=6.0, pitch=-2.0, nod=1.5, brake=0.0, arms=((-40, 0), (-40, 0)), swing=24.0, flap=0.0,
                   reach=4.0, tip=(0.5, 0.30), pulse=0.0, antic=0.04, settle=0.04),
    # in a hurry: leaning into it, arms pumping, flame streaming back, off the ground between steps
    "run":    dict(step=0.28, rate=4.0, duty=0.34, lift=0.075, skim=0.00, bob=0.0, air=0.050, squash=0.060, stretch=0.050, crouch=0.0,
                   rock=3.0, sway=0.008, twist=9.0, pitch=-13.0, nod=2.0, brake=14.0, arms=((-20, 0), (-20, 0)), swing=46.0, flap=0.0,
                   reach=0.0, tip=(0.4, 1.50), pulse=0.0, antic=0.08, settle=0.09),
    # panic: tiny fast feet, both arms up and flapping
    "scurry": dict(step=0.11, rate=6.0, duty=0.50, lift=0.040, skim=0.00, bob=0.012, air=0.0, squash=0.020, stretch=0.0, crouch=0.0,
                   rock=4.0, sway=0.006, twist=5.0, pitch=-7.0, nod=1.0, brake=8.0, arms=((48, 10), (48, 10)), swing=0.0, flap=20.0,
                   reach=0.0, tip=(0.5, 0.70), pulse=0.0, antic=0.05, settle=0.06),
    # tiptoe: crouched, arms held up in front, a long careful step, a pause with the foot in the air
    "sneak":  dict(step=0.17, rate=1.5, duty=0.50, lift=0.085, skim=0.00, bob=0.030, air=0.0, squash=0.020, stretch=0.0, crouch=0.07,
                   rock=6.0, sway=0.020, twist=4.0, pitch=-9.0, nod=2.0, brake=0.0, arms=((-8, 46), (-8, 46)), swing=6.0, flap=0.0,
                   reach=5.0, tip=(0.6, 0.10), pulse=0.9, antic=0.02, settle=0.02),
    # proud: tall, leaning back, hands on hips (the approved pose), a big swagger
    "strut":  dict(step=0.17, rate=2.6, duty=0.50, lift=0.070, skim=0.00, bob=0.035, air=0.0, squash=0.030, stretch=0.0, crouch=-0.07,
                   rock=7.0, sway=0.020, twist=10.0, pitch=9.0, nod=1.5, brake=0.0, arms=((-64, 26), (-64, 26)), swing=5.0, flap=0.0,
                   reach=0.0, tip=(0.8, 0.25), pulse=0.0, antic=0.04, settle=0.05),
    # sad: slumped, arms limp, feet dragging, flame drooping forward
    "trudge": dict(step=0.10, rate=1.9, duty=0.50, lift=0.012, skim=0.30, bob=0.010, air=0.0, squash=0.020, stretch=0.0, crouch=0.06,
                   rock=3.5, sway=0.012, twist=3.0, pitch=-13.0, nod=2.5, brake=0.0, arms=((-66, 4), (-66, 4)), swing=7.0, flap=0.0,
                   reach=0.0, tip=(0.3, -0.70), pulse=0.0, antic=0.0, settle=0.01),
    # happy: a bounding skip: a short push off one foot, a long floaty hop (0.41 s in the air, five drawn poses: up,
    # float, down), arms up while he is up. Elaine, 2026-12-01, on the first one (in the air for one drawn pose a hop):
    # "the skip looks rly cluncky do u just wanna have bounces that have a longer time to come down so its less janky"
    "skip":   dict(step=0.34, rate=1.5, duty=0.19, lift=0.080, skim=0.00, bob=0.0, air=0.190, squash=0.090, stretch=0.050, crouch=0.0,
                   rock=5.0, sway=0.010, twist=6.0, pitch=3.0, nod=2.0, brake=0.0, arms=((-10, 0), (-10, 0)), swing=24.0, flap=0.0,
                   reach=26.0, tip=(0.7, 0.35), pulse=0.0, antic=0.08, settle=0.09, hang=0.4),
}
MOVES = tuple(GAITS)


# ---------------------------------------------------------------- small helpers
def _mv_s01(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def _mv_bump(t, a, b):
    return 0.0 if t <= a or t >= b else math.sin((t - a) / (b - a) * math.pi) ** 2


def _mv_spring(t, start, freq=15.0, decay=6.0):
    return math.exp(-decay * (t - start)) * math.sin((t - start) * freq) if t > start else 0.0


def _mv_turn(a, b):
    """The short way round from yaw a to yaw b, in degrees."""
    return (b - a + 180.0) % 360.0 - 180.0


def pose_time(t, step=2, fps=None):
    """The time of the pose that is on screen at t (Sol is on twos). A camera that follows him uses this."""
    k = (fps or FPS) / float(step)
    return math.floor(t * k + 1e-6) / k


def _mv_path(pts):
    """A smooth path through the points (2 or 3 numbers each) as closely spaced points and the distance to each."""
    pts = [tuple(p) + (0.0,) * (3 - len(p)) for p in pts]
    if len(pts) == 2:
        out = pts
    else:
        out, n = [], len(pts) - 1
        for i in range(n):
            p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n)]
            for j in range(24):
                k = j / 24.0
                out.append(tuple(0.5 * (2 * b + (c - a) * k + (2 * a - 5 * b + 4 * c - d) * k * k + (3 * b - a - 3 * c + d) * k ** 3)
                                 for a, b, c, d in zip(p0, p1, p2, p3)))
        out.append(pts[-1])
    cum = [0.0]
    for a, b in zip(out, out[1:]):
        cum.append(cum[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
    return out, cum


def _mv_along(path, dist):
    """Where he is `dist` metres along the path, and the yaw of the way it runs there."""
    pts, cum = path
    dist = min(max(dist, 0.0), cum[-1])
    i = 0
    while i < len(cum) - 2 and cum[i + 1] < dist:
        i += 1
    a, b = pts[i], pts[i + 1]
    seg = cum[i + 1] - cum[i]
    k = (dist - cum[i]) / seg if seg > 1e-9 else 0.0
    return tuple(x + (y - x) * k for x, y in zip(a, b)), math.degrees(math.atan2(b[0] - a[0], -(b[1] - a[1])))


def _mv_facing(loc, way, toward, cheat, offset):
    """His yaw: the way he is going, turned part of the way (cheat 0..1) to `toward` (the camera) so his face shows."""
    yaw = way + offset
    if toward is not None and cheat:
        yaw += cheat * _mv_turn(yaw, math.degrees(math.atan2(toward[0] - loc[0], -(toward[1] - loc[1]))))
    return yaw


def stand(loc=None, yaw=0.0, way=None, gait=None):
    """Standing still: the pose every move starts from and comes back to."""
    return {"loc": loc, "yaw": yaw, "way": yaw if way is None else way, "feet": ((0.0, 0.0), (0.0, 0.0)), "hop": 0.0, "bob": 0.0,
            "sway": 0.0, "twist": 0.0, "lean": 0.0, "pitch": 0.0, "squash": 0.0, "arm_l": (-40.0, 0.0), "arm_r": (-40.0, 0.0),
            "tip": (0.0, 0.0), "going": 0.0, "speed": 0.0, "gait": gait, "done": True}


# ---------------------------------------------------------------- one cycle
def _mv_foot(p, d, A, lift, skim):
    """One foot at its own phase p (0 = it lands in front of him): (how far ahead of him, how high)."""
    p -= math.floor(p)
    if p < d:                                                     # planted: it goes back under him exactly as fast as he goes forward
        return A * (1 - 2 * p / d), 0.0
    u = (p - d) / (1 - d)
    v = min(1.0, max(0.0, (u - skim) / max(1e-6, 1 - 2 * skim)))
    return A * (2 * _mv_s01(u) - 1), lift * math.sin(math.pi * v) ** 0.8


def gait_pose(name, ph, w=1.0, wl=1.0, step=None, speed=1.0):
    """The pose of a move at phase ph, in cycles (ph = 0: the foot on screen left lands in front; 0.5: the other one).
    w: 0..1 how much of the body's acting is in (it fades in over the first half step and out over the last).
    wl: the same for lifting the feet. speed: 0..1 of the move's pace, for how far his flame streams behind."""
    g = GAITS[name]
    d = g["duty"]
    A = min(REACH, d * (step or g["step"]))
    fl, fr = _mv_foot(ph, d, A, g["lift"] * wl, g["skim"]), _mv_foot(ph + 0.5, d, A, g["lift"] * wl, g["skim"])
    over = math.cos(_TAU * (ph - d / 2))                          # +1: over the left foot, -1: over the right one
    beat = math.cos(2 * _TAU * (ph - d / 2))                      # +1 as he passes over a foot, -1 half way between
    lead = math.cos(_TAU * ph)                                    # +1: left foot furthest forward, -1: right foot
    hop = stretch = 0.0
    if g["air"] > 0:                                              # a run: down into each footfall, up and off the ground between them
        p = (ph % 0.5)
        if p < d:
            sq = g["squash"] * math.sin(math.pi * p / d)
        else:
            u, h = (p - d) / (0.5 - d), g.get("hang", 0.0)
            v = math.sin(math.pi * u ** (1 - 0.25 * h))           # hang: he is at the top a little before half way, so longer coming down
            hop, sq = g["air"] * (v + h * v * (1 - v)), -g["stretch"] * v   # and floats near the top
        bob = 0.0
    else:                                                         # a walk: up as he passes over the planted foot, down and squashed as the next lands
        bob, sq = g["bob"] * (0.5 + 0.5 * beat), -g["squash"] * beat
    lag = math.cos(_TAU * (ph - d / 2 - 0.10))
    (al, ar), sw = g["arms"], g["swing"] * lead
    flap = g["flap"] * math.sin(2 * _TAU * ph)
    up = g["reach"] * (0.5 + 0.5 * beat if g["air"] == 0 else hop / g["air"])
    return {"feet": (fl, fr), "hop": hop * w, "bob": bob * w, "sway": -g["sway"] * over * w, "twist": g["twist"] * lead * w,
            "lean": -g["rock"] * over * w, "pitch": (g["pitch"] + g["nod"] * beat) * w, "squash": (g["crouch"] + sq) * w,
            "arm_l": (-40 + (al[0] + 40 + up + flap) * w - 0.12 * abs(sw) * w, (al[1] - sw) * w),
            "arm_r": (-40 + (ar[0] + 40 + up - flap) * w - 0.12 * abs(sw) * w, (ar[1] + sw) * w),
            "tip": (g["tip"][0] * lag * w, g["tip"][1] * speed * w + 0.15 * beat * w)}


# ---------------------------------------------------------------- getting somewhere
def move_time(gait, dist):
    """How long this move takes over `dist` metres at its own pace (seconds), setting off and stopping included."""
    g = GAITS[gait]
    return max(1, round(dist / g["step"])) / g["rate"] + 0.25


def move(t, gait="walk", path=None, t0=0.0, t1=None, lead="r", toward=None, cheat=0.0, offset=0.0, yaw_from=None,
         yaw_to=None, at=None, yaw=0.0, steps=None):
    """Where Sol is and how he is posed at time t, for one move. Hand the result to act_move().
    path: the points he goes through, (x, y) or (x, y, z); two points is a straight line, more is a smooth curve.
    t0: when he sets off. t1: when he arrives (left out: the move's own pace, see move_time()).
    lead: which foot steps first, "r" (screen right when he faces us) or "l".
    toward + cheat: turn his body part of the way (0..1) from the way he is going toward that point, normally the
        camera, so his face is seen; side-on he shows no face. His feet still step along the path. offset: extra degrees.
    yaw_from / yaw_to: how he stands before setting off / turns to after arriving (left out: the way he is going).
    Without a path he does the move on the spot at `at`, facing `yaw`, from t0 to t1 (the slip gag: legs going,
    getting nowhere); `steps` sets how many footfalls."""
    g = GAITS[gait]
    d = g["duty"]
    if path is None:                                              # on the spot
        t1 = t0 + 2.0 if t1 is None else t1
        N = steps or max(2, round((t1 - t0) * g["rate"]))
        step, total, track_ = g["step"], None, None
    else:
        track_ = _mv_path(path)
        total = track_[1][-1]
        N = steps or max(1, round(total / g["step"]))
        step = total / N
        t1 = t0 + N / g["rate"] + 0.25 if t1 is None else t1
    T = max(1e-3, t1 - t0)
    r = min(0.4, 0.28 / T)                                        # about a quarter of a second to get going and to stop
    tau = min(1.0, max(0.0, (t - t0) / T))
    vmax = 1.0 / (1.0 - r)
    if tau < r:
        E, v = vmax * tau * tau / (2 * r), tau / r
    elif tau <= 1 - r:
        E, v = vmax * (tau - r / 2), 1.0
    else:
        E, v = 1.0 - vmax * (1 - tau) ** 2 / (2 * r), (1 - tau) / r
    q = N * E
    n = min(int(q), N - 1)
    u = q - n
    u = (1 - g["pulse"]) * u + g["pulse"] * _mv_s01(u)               # a sneak pauses on every step, one foot in the air
    steps_done = n + u
    ph = d / 2 + (0.5 if lead == "l" else 0.0) + steps_done / 2   # the cycle starts with one foot under him and the other passing it
    edge = min(steps_done, N - steps_done)
    m = gait_pose(gait, ph, w=_mv_s01(edge / 0.5), wl=_mv_s01(edge / 0.15), step=step, speed=v)
    if track_ is None:
        loc, way = at, yaw
        a_yaw = b_yaw = yaw + offset
    else:
        loc, way = _mv_along(track_, steps_done * step)
        a_loc, a_way = _mv_along(track_, 0.0)
        b_loc, b_way = _mv_along(track_, total)
        a_yaw, b_yaw = _mv_facing(a_loc, a_way, toward, cheat, offset), _mv_facing(b_loc, b_way, toward, cheat, offset)
    body_yaw = _mv_facing(loc, way, toward, cheat, offset) if loc is not None else way + offset
    if yaw_from is not None:                                      # he turns to face where he is going as he dips to set off
        body_yaw += _mv_turn(a_yaw, yaw_from) * (1 - _mv_s01((t - (t0 - 0.30)) / 0.34))
    if yaw_to is not None:                                        # and turns to how he should stand once he is there
        body_yaw += _mv_turn(b_yaw, yaw_to) * _mv_s01((t - t1) / 0.32)
    # the wind-up before, the lean back as he brakes, the springy settle after
    m["squash"] += g["antic"] * _mv_bump(t, t0 - 0.20, t0 + 0.05) + g["settle"] * _mv_spring(t, t1)
    m["pitch"] += g["brake"] * _mv_bump(tau, 1 - 1.6 * r, 1.0 + 1e-6) * (1 if tau < 1 else 0) - 55 * g["settle"] * _mv_spring(t, t1, 13.0, 5.0)
    m.update(loc=loc, yaw=body_yaw, way=way, going=_mv_s01(edge / 0.5), speed=v if 0 < tau < 1 else 0.0, gait=gait, done=t >= t1)
    return m


def route(t, start, plan, yaw=0.0, toward=None, cheat=0.0):
    """Several moves one after another. start: where he stands first, facing `yaw`. plan: a list of
        (move, where to, t0)  or  (move, where to, t0, t1)     "where to" is a point, or a list of points for a curve
        ("turn", yaw, t0)     or  ("turn", yaw, t0, t1)          turn on the spot to face that yaw, with a little bounce
        ("spot", move, t0, t1)                                   do the move on the spot (legs going, getting nowhere)
    in time order. Between moves he stands where the last one left him. toward and cheat: as in move().
    Each entry must be over before the next one takes him (0.3 s before a move's t0, 0.2 s before a turn's): one that
    would still be going is hurried to arrive by then, so he never jumps to its end. Plan with move_time() so it is not."""
    loc, cur = tuple(start) + (0.0,) * (3 - len(start)), yaw
    m = stand(loc, cur)
    for i, leg in enumerate(plan):
        kind, t0 = leg[0], leg[2]
        t1 = leg[3] if len(leg) > 3 else None
        nxt = plan[i + 1][2] - (0.2 if plan[i + 1][0] == "turn" else 0.3) if i + 1 < len(plan) else None   # when the next entry takes over
        if kind == "turn":
            t1 = t0 + 0.4 if t1 is None else t1
            if nxt is not None:
                t1 = max(t0 + 0.1, min(t1, nxt))
            if t >= t0 - 0.2:
                k = _mv_s01((t - t0) / (t1 - t0))
                m = stand(loc, cur + _mv_turn(cur, leg[1]) * k)
                m["squash"] = 0.05 * _mv_bump(t, t0 - 0.15, t0 + 0.05) - 0.04 * _mv_bump(t, t0 + 0.05, t1) + 0.03 * _mv_spring(t, t1)
                m["feet"] = ((0.0, 0.035 * _mv_bump(t, t0, (t0 + t1) / 2)), (0.0, 0.035 * _mv_bump(t, (t0 + t1) / 2, t1)))
            cur = leg[1]
        elif kind == "spot":
            if nxt is not None:
                t1 = max(t0 + 0.2, min(t1, nxt))
            if t >= t0 - 0.3:
                m = move(t, leg[1], None, t0, t1, at=loc, yaw=cur)
        else:
            pts = leg[1] if isinstance(leg[1][0], (tuple, list)) else [leg[1]]
            pts = [loc] + [tuple(p) + (0.0,) * (3 - len(p)) for p in pts]
            track_ = _mv_path(pts)
            if nxt is not None and (t0 + move_time(kind, track_[1][-1]) if t1 is None else t1) > nxt:
                t1 = max(t0 + 0.3, nxt)                           # still going when the next entry starts: hurry, never jump
            if t >= t0 - 0.3:
                m = move(t, kind, pts, t0, t1, toward=toward, cheat=cheat, yaw_from=cur)
            loc, way = _mv_along(track_, track_[1][-1])
            cur = _mv_facing(loc, way, toward, cheat, 0.0)
    return m


# ---------------------------------------------------------------- putting it on Sol
def moves_setup(sol):
    """Key what the moves use and act() does not: his feet swinging at the hip, his body rising over them."""
    if sol.get("_moves"):
        return
    sol["_moves"] = True
    for key in ("leg_l", "leg_r"):
        track(sol[key], "rotation_euler")
    track(sol["body"], "location")


def act_move(sol, t, f, timeline, m, **kw):
    """act() with a move in it: his eyes, marks and emotion bounce as always, his place and pose from m (from move()
    or route()). What the clip adds is added: yaw, lean, pitch and squash on top of the move's own; tip the same;
    arm_l / arm_r, if given, replace the move's arm (the arm that is holding something). loc is only used when the
    move has no place of its own (on the spot with no `at`). Use it for every frame of the shot, also while he stands."""
    moves_setup(sol)
    base = m["loc"] if m["loc"] is not None else kw.get("loc", tuple(sol["root"].location))
    kw.pop("loc", None)
    tip = kw.pop("tip", (0.0, 0.0))
    yaw = m["yaw"] + kw.pop("yaw", 0.0)
    # The move leans, rocks and streams his flame along the way he is GOING; his body may be turned from that (cheat),
    # so each is turned into his body's own forward and sideways. (Without this a run cheated toward the lens bows
    # his face down at the camera instead of leaning him into the run.)
    off = math.radians(m["way"] - yaw)
    c, s_ = math.cos(off), math.sin(off)
    fwd, side = -m["pitch"], m["lean"]
    pose = {"loc": (base[0], base[1], base[2] + m["hop"]), "yaw": yaw,
            "lean": fwd * s_ + side * c + kw.pop("lean", 0.0),
            "pitch": -(fwd * c - side * s_) + kw.pop("pitch", 0.0), "squash": m["squash"] + kw.pop("squash", 0.0),
            "arm_l": kw.pop("arm_l", m["arm_l"]), "arm_r": kw.pop("arm_r", m["arm_r"]),
            "tip": (m["tip"][0] * c - m["tip"][1] * s_ + tip[0], m["tip"][0] * s_ + m["tip"][1] * c + tip[1])}
    act(sol, t, f, timeline, **kw, **pose)
    body = sol["body"]
    body.location = (m["sway"] * c, m["sway"] * s_, m["bob"])
    body.rotation_euler[2] = D(m["twist"])
    for key, nm, (fw, up) in (("leg_l", "SOL_leg_L", m["feet"][0]), ("leg_r", "SOL_leg_R", m["feet"][1])):   # his feet step the way he is going
        b = sol[nm]
        ox, oy = fw * s_, -fw * c
        sol[key].location = (b[0] + ox, b[1] + oy, b[2] + up)
        sol[key].rotation_euler = (math.asin(max(-0.8, min(0.8, oy / HIP))), -math.asin(max(-0.8, min(0.8, ox / HIP))), 0.0)
