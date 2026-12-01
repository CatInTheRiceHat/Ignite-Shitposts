"""The film "Why Is A Broom Easier To Balance Upside Down?" (script V2, ../script.txt), shots c01 to c10, in the witch's
tower (tower.py). exec()'d by render_clip.py after the kit and tower.py; ../film_plan.py holds every shot's length and
where each line starts.

Render:  Blender -b --factory-startup --python render_clip.py -- c01 <out.mp4>

Elaine's notes this file answers:
  "balancing means hand out and then on the tip of his hand u wanna balance the broom up": in every balancing shot his
       arm nub is held straight out to his side and the broom stands upright on the tip of it (hand_at), nothing
       gripping it; he keeps it up only by moving under it.
  "more dynamic angles ... a pov of the top of the broom ... as well as over shoulder angles": c06 rides the top of the
       broom and looks down at him; c02 and c08 look up the handle from behind his shoulder; c03 rides the handle's tip
       into the books; c04 is from under the workbench; c10 is swept back out of the window after the broom.
Where this differs from the script, and why:
  - c07: the two brooms stand one at each of his arm tips (that is how far his arms go), so they are about a metre
    apart, not touching; the camera looks across the sunbeam from beside the bench so the gold arcs are drawn against
    wall that is in shade. The head-up broom falls behind him, the head-down one beside him.
  - c10: the window is far bigger than Sol, so an arch that frames him would leave him a speck. The camera is swept
    back through the window as the broom passes and pushes in on his startled face at the same time; he stays large.
Sol on twos; cameras on ones; a broom the camera rides is on ones with it. No words in the picture. No outlines.
"""
exec(compile(open(os.path.join(EP_DIR, "..", "film_plan.py")).read(), "film_plan.py", "exec"), globals())

LISTEN = (0.12, 0.50)                           # where he looks when the Narrator speaks: up, to the voice above the lens
OUT = (2, 0)                                    # the balancing arm: straight out to his side, level
REST = (-40, 0)


def antic(t, t0, down=0.07, up=0.06):
    return down * bump(t, t0 - 0.16, t0 + 0.02) - up * bump(t, t0 + 0.02, t0 + 0.22)


def waddle(t, k, rate=4.2):
    """His stubby feet scurrying: k = 0 still .. 1 going."""
    s = math.sin(TAU * rate * t)
    return ((0.05 * k * s, 0.035 * k * max(s, 0.0)), (-0.05 * k * s, 0.035 * k * max(-s, 0.0)))


def flop(t, hits, amp=20.0):
    """The hat's floppy tip, a beat behind each bounce at the times in `hits`."""
    return sum(wobble(t, h + 0.06, amp, freq=10.0, decay=3.0) for h in hits) + 2.5 * math.sin(TAU * 0.6 * t)


def first_pass(f):
    """animate() calls a shot's state twice for a held frame: first at the real time (for the camera), then at the
    time of the pose being held. True on the first of the two."""
    first = S.get("_pass_f") != f
    S["_pass_f"] = f
    return first


# ================================================================ c01: the fly-in, "Does that hat come with a broom?"
def clipc01():
    """From high outside the tower, in through the open window and down onto Sol on the rug, proud in his hat (SMUG);
    the broom leans on the workbench beside him. "Does that hat come with a broom?" (1.45): he looks up at the voice,
    rolls his eyes up at his own brim on "hat", and on "broom?" lights up (EXCITED, 3.15) and scurries off to fetch it."""
    n = sec(DUR["c01"])
    stage_tower("c01", n)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(22, fstop=2.4)
    brushwork()
    PTS = [(1.5, -13.0, 6.0), (0.78, -7.3, 3.25), (0.12, -3.60, 1.55), (0.02, -2.80, 1.08), (0.06, -2.45, 0.86)]
    TL = [(0.0, "smug"), (3.15, "excited")]
    put_broom(br, BROOM_LEAN[0], BROOM_LEAN[1], head_up=False)

    def state(t, f):
        p = cr(PTS, smooth(t, 0.30, 2.45))
        p = lerp3(p, (0.10, -2.28, 0.82), smooth(t, 2.45, 4.6))
        cam(p, lerp3((0.0, -1.5, 1.35), (0.42, 0.0, 0.68), smooth(t, 0.15, 2.1)))
        hear = smooth(t, 1.35, 1.60) * (1 - smooth(t, 3.10, 3.25))
        brim = bump(t, 1.80, 2.45)                               # "hat": his eyes roll up to his own brim
        go = smooth(t, 3.62, 4.55)
        turn = smooth(t, 3.30, 3.70)
        act(sol, t, f, TL, blinks=(0.9, 2.75), flicker=0.35,
            look=(LISTEN[0] * hear * (1 - brim) + 0.9 * turn, LISTEN[1] * hear + 0.5 * brim - 0.1 * turn),
            loc=(0.80 * go, 0.10 * go, 0), yaw=-10 + 46 * turn, lean=3.0 * math.sin(TAU * 0.5 * t) * (1 - turn) + 5 * go * math.sin(TAU * 4.2 * t),
            pitch=4 + 4 * hear + 3 * brim, squash=idle(t) + antic(t, 3.15, 0.04, 0.05) - 0.03 * bump(t, 3.3, 3.6),
            arm_l=(-40 + 22 * turn, 10 * turn), arm_r=(-40 + 30 * turn, 14 * turn), legs=waddle(t, go * (1 - smooth(t, 4.45, 4.6))))
        pose_hat(sol["hat"], flop(t, (3.15, 3.7)), 0)
        put_broom(br, BROOM_LEAN[0], BROOM_LEAN[1], head_up=False)
    return animate(n, state)


# ================================================================ c02: over his shoulder, the head-down try
def tip_angle(tau):
    """How far the head-down broom has tipped, tau seconds after it lets go (radians from upright). c02 ends at
    tau = 0.30 and c03 carries on from there to the books at about 1.2."""
    return 0.05 + 2.25 * max(tau, 0.0) ** 2


def clipc02():
    """From just behind his shoulder and the brim of his hat, looking up the bare handle at the beam, the paper stars
    and the bright window. He holds his arm out and balances the broom head DOWN on the tip of it, the handle
    quivering overhead (0-1.2). Then it is gone sideways, toward the workbench."""
    n = sec(DUR["c02"])
    stage_tower("c02", n)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(18, fstop=2.8)
    brushwork()
    TL = [(0.0, "determined")]
    GO = 1.22

    def state(t, f):
        cam((0.74 + 0.02 * math.sin(TAU * 0.4 * t), 1.04, 0.42 + 0.01 * t), (0.42, -0.90, 1.80 - 0.10 * smooth(t, GO, 1.6)))
        q = 1 - smooth(t, GO - 0.05, GO + 0.05)
        sway = 0.07 * math.sin(TAU * 2.6 * t) * q
        act(sol, t, f, TL, flicker=0.35, look=(0.6, 0.9), loc=(sway, 0.02 * math.sin(TAU * 1.7 * t) * q, 0), yaw=6, lean=4 * math.sin(TAU * 2.6 * t + 0.6) * q,
            pitch=8, squash=idle(t) + 0.02 * math.sin(TAU * 5.2 * t) * q, arm_l=(10, 0), arm_r=OUT, legs=waddle(t, 0.7 * q, 5.2))
        pose_hat(sol["hat"], 10 * math.sin(TAU * 2.6 * t - 0.8) * q, 0)
        h = hand_at(sol)
        lx = 0.045 * math.sin(TAU * 2.6 * t + 1.9) * q + tip_angle(t - GO) - 0.05
        put_broom(br, h + Vector((0.035, 0, 0.0)), lean_axis(lx, 0.03 * math.sin(TAU * 1.9 * t) * q), head_up=False)
    return animate(n, state)


# ================================================================ c03: riding the handle's tip into the books
def clipc03():
    """The camera rides the bare tip of the handle as it whips down into the stack of three books on the workbench.
    Twelve frames; the handle meets the books on the eleventh and the last is the one flat impact frame."""
    n = sec(DUR["c03"])
    books = stage_tower("c03", n, tinies=False)
    sol = build_hero()
    br = build_broom()
    S["focus"] = empty("RIG_focus", (STACK[0], STACK[1], BENCH_H + 0.2))
    cam = build_cam(16, fstop=None)
    brushwork()
    S["step"] = 1                                                 # nothing here is acting: the broom and the lens move together
    base = Vector((0.525, -0.03, 0.405))                          # where the straw stands on the tip of his arm
    HIT = 10 / FPS
    burst = build_burst((STACK[0], STACK[1], BENCH_H + 0.32), (1.2, -0.5, 1.6), back=0.9, radius=7.0)

    def state(t, f):
        th = min(tip_angle(0.30 + t * 1.06), 1.19)
        ax = Vector((math.sin(th), 0.0, math.cos(th)))
        tr = Vector((math.cos(th), 0.0, -math.sin(th)))           # the way the tip is travelling
        tip = base + ax * BROOM_L
        cam(tuple(tip - tr * 0.46 + ax * 0.16 + Vector((0, -0.20, 0))), tuple(tip + tr * 0.9 - ax * 0.25), roll=-8 * t / 0.5)
        act(sol, t, f, [(0.0, "determined")], flicker=0.35, look=(0.9, 0.3), yaw=6, pitch=4, arm_l=(10, 0), arm_r=OUT)
        pose_hat(sol["hat"], 0, 0)
        put_broom(br, base, ax, head_up=False)
        hit = t >= HIT - 1e-6
        for i, b in enumerate(books):                             # on the hit the top two jump
            b.location = Vector(b["home_loc"]) + (Vector((0.05 * i, -0.02 * i, 0.03 * i)) if hit and i else Vector((0, 0, 0)))
            b.rotation_euler = b["home_rot"]
        flash(f, f >= 12, burst)
    return animate(n, state)


# ================================================================ c04: from under the workbench, "GOOD HEAVENS, Sol!"
def book_fall(b, t, t0, T, rest, lift=0.5, spin=(5.0, 3.0, 2.0)):
    """One knocked-off book: from its place in the stack to where it comes to rest, tumbling, with one small bounce."""
    u = min(max((t - t0) / T, 0.0), 1.0)
    a, e = Vector(b["home_loc"]), Vector(rest[0])
    p = a.lerp(e, u)
    p.z = lerp(a.z, e.z, u * u) + lift * 4 * u * (1 - u) * (1 - u) + 0.06 * bump(t, t0 + T, t0 + T + 0.22)
    b.location = p
    k = (1 - u) ** 1.5
    b.rotation_euler = (rest[1][0] + spin[0] * k, rest[1][1] + spin[1] * k, rest[1][2] + spin[2] * k)


def clipc04():
    """Low, from under the corner of the workbench, tilted: two fat books tumble down past the lens in a puff of dust
    and the broom clatters flat on the planks (0-0.4). Beyond them Sol is frozen where he recoiled (SHOCKED, indigo
    from the top, ring eyes). A second of nothing. "GOOD HEAVENS, Sol!" (1.40). The shade drops off him on a bounce
    and he peeks at the mess, sheepish (BASHFUL, 2.95)."""
    n = sec(DUR["c04"])
    books = stage_tower("c04", n)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(30, fstop=2.8)
    brushwork()
    ps = build_puffs(8)
    TL = [(0.0, "shocked"), (2.95, "bashful")]
    E0, A0 = Vector(BROOM_FALLEN[0]), Vector(BROOM_FALLEN[1]).normalized()

    def state(t, f):
        cam(lerp3((1.96, -1.42, 0.16), (1.92, -1.36, 0.18), smooth(t, 0.0, 4.3)), (0.18, -0.10, 0.62), roll=6.0 * (1 - smooth(t, 2.9, 4.1)))
        book_fall(books[1], t, -0.10, 0.42, BOOK_REST[0], lift=0.34, spin=(4.0, 2.5, 1.5))
        book_fall(books[2], t, -0.16, 0.52, BOOK_REST[1], lift=0.50, spin=(-5.0, 3.0, -2.0))
        puffs_at(ps, t, 0.02, (1.30, -0.62, 0.12), spread=0.42, size=0.12, life=0.60)
        drop = 1 - smooth(t, -0.12, 0.22)                         # the broom's last fall to the floor, and its clatter
        put_broom(br, E0 + Vector((0, 0, 0.30 * drop + 0.05 * bump(t, 0.22, 0.42))),
                  A0 + Vector((0, 0, 0.32 * drop + 0.06 * bump(t, 0.24, 0.46) + 0.02 * bump(t, 0.46, 0.60))), head_up=False)
        peek = smooth(t, 3.05, 3.40)
        shake = 0.012 * math.sin(TAU * 9 * t) * (1 - smooth(t, 0.3, 1.2))
        act(sol, t, f, TL, flicker=0.35 + 0.5 * (1 - smooth(t, 0.2, 1.0)),
            look=(0.55 * (1 - peek) + 0.85 * peek, 0.05 - 0.55 * peek), loc=(-0.16 + shake, 0.02, 0), yaw=24 + 6 * peek,
            lean=-9 * (1 - smooth(t, 2.85, 3.2)) + 2 * peek, pitch=7 * (1 - smooth(t, 2.85, 3.2)) - 4 * peek,
            squash=-0.05 * (1 - smooth(t, 0.0, 0.35)) + idle(t), arm_l=(18 - 50 * smooth(t, 2.9, 3.2), 0), arm_r=(30 - 62 * smooth(t, 2.9, 3.2), 10))
        pose_hat(sol["hat"], flop(t, (-0.05, 2.95), 26), 0)
    return animate(n, state)


# ================================================================ c05: "Try putting the heavy end up."
def clipc05():
    """Low, from beside the window, pushing in and tilting up with the broom. He looks from the broom on the floor up
    to the voice. "Try putting the heavy end up." (0.55). DETERMINED (0.85): he scurries round to the straw end, bows
    and gets his arm under the bundle (1.78), then heaves: the broom rides up on the tip of his arm the whole way, its
    bare tip skidding in across the planks toward him, until it stands on the floor against his arm.
    (v2, 2026-11-30: in v1 the broom swung up by itself beside him. Now the broom is placed from where his arm tip
    really is on every pose, so it cannot leave it.)"""
    n = sec(DUR["c05"])
    stage_tower("c05", n, fallen=True)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(24, fstop=2.6)
    brushwork()
    TL = [(0.0, "normal"), (0.85, "determined")]
    E0, A0 = Vector(BROOM_FALLEN[0]), Vector(BROOM_FALLEN[1]).normalized()
    TIP0 = E0 + A0 * BROOM_L
    hz = Vector((A0.x, A0.y, 0)).normalized()
    Q = Vector((E0.x, E0.y, 0.0)) + hz * 0.24                     # the spot under the straw bundle where his arm goes
    P = (Q.x - 0.09, Q.y + 0.48)                                  # where he stands to lift: the bundle just in front of him
    GRAB, UP0, UP1 = 1.78, 2.20, 3.15
    PHI0 = math.asin(0.045)

    def state(t, f):
        cam(lerp3((-0.25, -2.55, 0.80), (-0.05, -2.28, 0.95), smooth(t, 0.6, 3.4)), lerp3((0.66, -0.05, 0.55), (0.98, -0.12, 1.05), smooth(t, 1.9, 3.3)))
        up = smooth(t, 0.20, 0.50) * (1 - smooth(t, 0.85, 1.05))
        go = smooth(t, 0.95, 1.60)
        bow = smooth(t, 1.45, 1.78) * (1 - smooth(t, 1.86, 2.20))  # down to get under the straw, then up with it
        k = smooth(t, UP0, UP1)                                   # the tip skids in, the broom goes up
        hold = smooth(t, 3.20, 3.50)
        effort = smooth(t, GRAB, 1.95) * (1 - hold)
        reach = smooth(t, 1.40, 1.70)
        act(sol, t, f, TL, blinks=(0.15, 3.42), flicker=0.35 + 0.4 * effort,
            look=(lerp(lerp(0.8, LISTEN[0], up), lerp(-0.35, LISTEN[0], hold), go), lerp(lerp(-0.6, LISTEN[1], up), lerp(-0.7 + 1.6 * smooth(t, 1.9, 3.0), LISTEN[1], hold), go)),
            loc=(P[0] * go, P[1] * go, 0), yaw=30 * (1 - up) * (1 - go), lean=3 * math.sin(TAU * 4.2 * t) * bump(t, 0.95, 1.6) - 4 * effort * k,
            pitch=-26 * bow + 9 * effort * (1 - bow) + 5 * hold, squash=idle(t) + antic(t, 0.85, 0.04, 0.04) + 0.07 * bow - 0.05 * bump(t, 1.90, 2.6),
            arm_l=(lerp(-40, lerp(-30, 22, smooth(t, 1.86, 2.20)) , reach) * (1 - hold) - 40 * hold, 62 * reach * (1 - hold)),
            arm_r=(lerp(-40, lerp(-34, 24, smooth(t, 1.86, 2.20)) - 14 * hold, reach), 80 * reach),
            legs=waddle(t, bump(t, 0.95, 1.6)))
        pose_hat(sol["hat"], flop(t, (0.85, 1.86, 3.15)), 0)
        H = hand_at(sol, "hand", up=0.02)                         # the top of the arm that carries it
        g = smooth(t, GRAB, GRAB + 0.14)                          # from lying on the planks to riding on his arm
        tip = Vector((TIP0.x, TIP0.y, 0.0)).lerp(Vector((H.x, H.y, 0.0)) + hz * 0.05, k)
        dv = Vector((tip.x - H.x, tip.y - H.y, 0.0))
        D0 = dv.length
        d = (hz.lerp(dv.normalized(), g)).normalized() if D0 > 1e-4 else hz
        phi = math.atan2(H.z, max(D0, 1e-4))
        for _ in range(3):                                        # his arm is under the round of the broom, not on its centre line
            sdist = (H.z) / max(math.sin(phi), 0.05)
            r = 0.03 + 0.12 * smooth(sdist, 1.30, 1.62)
            phi = math.atan2(max(H.z + r * math.cos(phi) - 0.03 * math.cos(phi), 0.01), max(D0 - r * math.sin(phi), 1e-4))
        phi = lerp(PHI0, min(phi, D(90)), g) + (D(wobble(t, UP1, 2.0, freq=9, decay=4)) if t > UP1 else 0.0)
        tip.z = 0.03 * math.cos(phi)
        ax = -d * math.cos(phi) + ZUP * math.sin(phi)
        put_broom(br, tip, ax, head_up=True)
    return animate(n, state)


# ================================================================ c06: the broom-top view, "Balancing is just catching"
def clipc06():
    """Elaine's shot: the camera rides the top of the broom and looks straight down past the straw at Sol far below, his
    arm out, the broom standing on the tip of it, his face turned up to us under the tilted-back hat. "Balancing is
    just catching (0.70): it starts to lean (3.2: the top drifts away over the rug, the room slides, he is left off
    to one side) and you slide back under it (4.8: he scurries back under us) before it falls." Then once more, the
    other way, smaller."""
    n = sec(DUR["c06"])
    stage_tower("c06", n, fallen=True)
    for o in bpy.data.objects:                                    # the paper-star garland sags right under this lens: from up here it was yellow streaks across the picture
        if o.name.startswith(("PRP_garland", "PRP_pstar")):
            o.hide_render = True
    sol = build_hero()
    br = build_broom()
    cam = build_cam(15, fstop=None)
    brushwork(near=0.9, far=2.0, size=6.0)
    TL = [(0.0, "amazed"), (3.05, "awe"), (5.95, "happy")]
    LB = BROOM_L
    OY = -0.50                                                    # he stands south of the rug's gold centre spot: from up here it sat under his chin (v1 audit)

    def top_x(t):                                                 # where the top of the broom is (it drifts lazily)
        return 0.49 - 0.15 * smooth(t, 0.80, 1.50) + 0.40 * smooth(t, 2.75, 4.35) - 0.30 * smooth(t, 6.00, 7.20) + 0.035 * math.sin(TAU * 0.33 * t)

    def top_y(t):
        return OY - 0.03 + 0.05 * smooth(t, 0.8, 1.5) + 0.10 * smooth(t, 2.9, 4.4) - 0.14 * smooth(t, 6.0, 7.3) + 0.03 * math.sin(TAU * 0.27 * t + 1.0)

    def sol_x(t):                                                 # where he stands (he scurries back under it)
        return -0.15 * smooth(t, 1.40, 2.05) + 0.45 * smooth(t, 4.55, 5.50) - 0.33 * smooth(t, 7.05, 7.85) + 0.03 * math.sin(TAU * 0.33 * t - 0.9)

    def sol_y(t):
        return OY + 0.05 * smooth(t, 1.4, 2.05) + 0.12 * smooth(t, 4.6, 5.5) - 0.15 * smooth(t, 7.1, 7.9)

    def state(t, f):
        go = bump(t, 1.35, 2.10) + bump(t, 4.50, 5.55) + bump(t, 7.00, 7.90)   # three catches: a small one at once (v1 stood still for 3 s), the big one, one back
        settle = wobble(t, 0.0, 1.0, freq=8, decay=3.5)
        act(sol, t, f, TL, blinks=(2.2, 5.0, 7.6), flicker=0.35, look=(0.25, 1.0), loc=(sol_x(t), sol_y(t), 0), yaw=4,
            lean=5 * go * math.sin(TAU * 4.2 * t) + 2 * settle, pitch=30 + 2 * math.sin(TAU * 0.5 * t), squash=idle(t) + 0.02 * go * math.sin(TAU * 8.4 * t),
            arm_l=(8 + 10 * go, 0), arm_r=OUT, legs=waddle(t, go))
        pose_hat(sol["hat"], flop(t, (3.05, 5.95), 14) + 8 * go * math.sin(TAU * 4.2 * t - 1), 0)
        if first_pass(f):
            S["hand_rt"] = hand_at(sol)
        h = S["hand_rt"]
        T = Vector((top_x(t) + 0.04 * settle, top_y(t), h.z + LB))
        ax = (T - h)
        S["ax_rt"] = ax
        cam((T.x - 0.46, T.y - 0.56, T.z + 0.32), (T.x - 0.46, T.y + 0.14, 0.30))

    def live(t, f):                                               # the broom moves with the lens, on every frame
        put_broom(br, S["hand_rt"], S["ax_rt"], head_up=True)
    S["live"] = live
    return animate(n, state)


# ================================================================ c07: the two brooms let go together
FALL_K = 1.29                                                     # the head-down broom: 4 degrees to flat in 2.95 s of slow motion
SLOW = 1.40                                                       # the head-up broom takes this many times as long (a real broom: about 1.3 to 1.5)


def fall_angle(tau, k):
    """A stick let go at 4 degrees: its lean grows like cosh. Both brooms use this one curve; only the clock differs."""
    return min(D(4) * math.cosh(k * max(tau, 0.0)), D(90))


def clipc07():
    """Seen from beside the workbench, across the sunbeam, steady. Sol faces us with an arm out each way and a broom
    standing on the planks against the tip of each: on screen left the one with its head DOWN, on screen right the one
    with its head UP, both leaning the same 4 degrees to screen right. He looks at one, then the other, while the
    Narrator says "Gravity pulls just as hard on both," then (3.55, on "but") drops both arms at once and steps back
    out of the way: "but a low weight falls a short way and tips fast." In slow motion the head-down broom sweeps
    across in front of him and is flat on the planks by 6.5 while the head-up one is only half way over; it lands at
    7.7. A short gold arc for the low head, a long one for the high head, drawn in the plane of the picture. His eyes
    follow them down.
    (v2, 2026-11-30: in v1 he stood side-on between the brooms, small, touching neither, the far broom's foot hidden
    behind him, and the hold was dead. Now he faces us, an arm tip on each broom, both feet in the clear.)"""
    n = sec(DUR["c07"])
    stage_tower("c07", n, fallen=True)
    sol = build_hero()
    near, far = build_broom("near"), build_broom("far")
    TURN = -35.0                                                  # the whole set-up turned round the room so the pale handles stand against the plum wall, not the bright window

    def rot(x, y, z=0.0):
        c, sn = math.cos(D(TURN)), math.sin(D(TURN))
        return Vector((x * c - y * sn, x * sn + y * c, z))
    PS = rot(0.45, -1.20)
    S["focus"] = empty("RIG_focus", tuple(rot(0.0, -0.5, 0.9)))
    CAMP = tuple(rot(2.00, 0.91, 1.31))
    FALL = rot(-0.546, 0.837)                                     # the way they fall: to screen right, square to the lens
    TOUS = rot(0.837, 0.546)                                      # from him toward the lens
    TGT = (PS.x + 0.78 * FALL.x, PS.y + 0.78 * FALL.y, 0.84)
    cam = build_cam(14.0, fstop=None)
    brushwork(near=0.9, far=2.2, size=6.0)
    arc_n, arc_f = build_arc("FX_arc_near"), build_arc("FX_arc_far")
    TL = [(0.0, "normal"), (3.75, "surprised"), (6.9, "normal")]
    GO = 3.55
    YAW = 146.0 + TURN                                            # square to the lens
    T_NEAR, T_FAR = math.acosh(22.5) / FALL_K, math.acosh(22.5) / FALL_K * SLOW
    marks = {}

    def state(t, f):
        cam(lerp3(CAMP, tuple(rot(1.96, 0.88, 1.28)), smooth(t, 0.0, 9.0)), TGT)
        back = smooth(t, GO + 0.02, GO + 0.46)
        watch = smooth(t, GO + 0.25, GO + 0.9)
        # the hold is alive: he checks the low head (screen left, down), then the high head (right, up), then listens
        lx = lerp(lerp(-0.75, 0.70, smooth(t, 0.95, 1.15)), LISTEN[0], smooth(t, 1.95, 2.20))
        ly = lerp(lerp(-0.50, 0.95, smooth(t, 0.95, 1.15)), LISTEN[1], smooth(t, 1.95, 2.20))
        wx = lerp(-0.30, 0.85, smooth(t, GO + 0.9, GO + T_NEAR))
        wy = 0.35 - 0.85 * smooth(t, GO + 0.9, GO + T_NEAR) + 1.05 * smooth(t, GO + T_NEAR + 0.05, GO + T_NEAR + 0.35) - 1.0 * smooth(t, 6.6, 7.7)
        act(sol, t, f, TL, blinks=(0.90, 1.90, 2.95, 8.2), flicker=0.35, look=(lerp(lx, wx, watch), lerp(ly, wy, watch)),
            loc=(PS.x - TOUS.x * 0.44 * back, PS.y - TOUS.y * 0.44 * back, 0), yaw=YAW,
            lean=1.2 * math.sin(TAU * 0.4 * t) * (1 - back) - 3 * bump(t, 0.9, 1.5) + 3 * bump(t, 1.2, 2.0),
            pitch=4 + 4 * bump(t, 1.1, 2.0) + 3 * back, squash=idle(t) + antic(t, GO, 0.05, 0.04) + 0.03 * bump(t, 2.55, 2.85),
            arm_l=(lerp(OUT[0], -40, back), lerp(16, 0, back)), arm_r=(lerp(OUT[0], -40, back), 0),
            legs=waddle(t, bump(t, GO + 0.02, GO + 0.50)))
        pose_hat(sol["hat"], flop(t, (0.95, 1.95, GO, 3.75, 6.9), 12), 0)
        if "n" not in marks:                                      # where the two brooms stand: on the planks against his two arm tips
            ha, hb = hand_at(sol, "hand"), hand_at(sol, "hand_l")
            c0 = Vector((PS.x, PS.y, ha.z))
            hl, hr = (ha, hb) if (ha - c0).dot(FALL) < 0 else (hb, ha)     # screen left, screen right
            marks["n"] = Vector((hl.x, hl.y, 0.0)) - FALL * 0.215  # head down: the fat straw leans on his arm tip from outside
            marks["f"] = Vector((hr.x, hr.y, 0.0)) + FALL * 0.050  # head up: the handle stands against his other arm tip
        for br, key, k, head_up, T in ((near, "n", FALL_K, False, T_NEAR), (far, "f", FALL_K / SLOW, True, T_FAR)):
            rest = D(84.6)
            land = GO + T
            th = min(fall_angle(t - GO, k), rest) - (D(3.0) * bump(t, land, land + 0.22) if t > land else 0.0)
            ax = FALL * math.sin(th) + ZUP * math.cos(th)
            base = marks[key].copy()
            base.z = (0.11 if not head_up else 0.03) * smooth(th, D(70), rest)
            put_broom(br, base, ax, head_up)

    def live(t, f):
        camp = S["cam"][0].location
        for A, key, k, r, w in ((arc_n, "n", FALL_K, 0.30, 0.034), (arc_f, "f", FALL_K / SLOW, 1.62, 0.044)):
            if t <= GO or "n" not in marks:
                continue
            th1 = min(fall_angle(t - GO, k), D(84.6))
            pts = [marks[key] + (FALL * math.sin(a) + ZUP * math.cos(a)) * r
                   for a in [D(4) + (th1 - D(4)) * i / 28 for i in range(29)]]
            arc_draw(A, f, pts, camp, w=w, front=0.55)
    S["live"] = live
    return animate(n, state)


# ================================================================ c08: over his shoulder again, then round to his face
def clipc08():
    """Opens behind his shoulder, looking up the tall handle to the straw head against the beam, the stars and the
    window: "Up high, (0.6) it swings a longer arc (the head drifts across the ceiling, a long gold arc drawn after it)
    so it tips slowly." The camera comes round by the workbench to his face as the idea lands (IDEA, 2.0) and he slides
    under the lean without hurry (JOY, 4.1)."""
    n = sec(DUR["c08"])
    stage_tower("c08", n, fallen=True)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(20, fstop=2.8)
    brushwork()
    arc = build_arc("FX_arc_top")
    TL = [(0.0, "thinking"), (2.0, "idea"), (4.1, "joy")]

    def lean_x(t):
        return -0.16 + 0.36 * smooth(t, 0.75, 3.30) - 0.22 * smooth(t, 4.15, 5.25)

    def sol_x(t):
        return 0.40 * smooth(t, 4.15, 5.20)

    def state(t, f):
        u = smooth(t, 1.75, 3.95)
        ang = D(lerp(96.0, -78.0, u))
        rad = lerp(lerp(1.22, 1.40, smooth(u, 0.0, 0.5)), 2.15, smooth(u, 0.62, 1.0))      # tight past the workbench (the draft went through it), wider once round to the front
        cam((0.25 + rad * math.cos(ang), rad * math.sin(ang), lerp(0.46, 0.92, u)),
            lerp3((0.62, -0.45, 1.46), (0.08 + sol_x(t), 0.0, 0.86), smooth(t, 1.6, 3.6)))                # opens low enough to see his arm under the handle (v1 cut it off)
        go = bump(t, 4.10, 5.25)
        act(sol, t, f, TL, blinks=(1.2, 3.4, 5.5), flicker=0.35, look=(0.45, 0.95 - 0.35 * smooth(t, 4.3, 5.4)), loc=(sol_x(t), 0, 0), yaw=5,
            lean=4 * go * math.sin(TAU * 4.2 * t), pitch=14 - 6 * smooth(t, 4.3, 5.4), squash=idle(t), arm_l=(4 + 14 * smooth(t, 4.1, 4.4), 0), arm_r=OUT,
            legs=waddle(t, go))
        pose_hat(sol["hat"], flop(t, (2.0, 4.1), 9), 0)
        h = hand_at(sol)
        S["h08"] = h
        put_broom(br, h, lean_axis(lean_x(t), 0.02 * math.sin(TAU * 0.3 * t)), head_up=True)

    def live(t, f):
        if t < 0.85 or t > 4.9 or "h08" not in S:
            return
        h0 = Vector((0.49, -0.03, S["h08"].z))
        t1 = min(t, 3.30)
        pts = [h0 + lean_axis(lean_x(0.75 + (t1 - 0.75) * i / 30), 0.0) * 1.62 for i in range(31)]
        arc_draw(arc, f, pts, S["cam"][0].location, w=0.040, fade=1 - smooth(t, 4.3, 4.9), front=0.6)
    S["live"] = live
    return animate(n, state)


# ================================================================ c09: the conclusion; he listens, nods, then is pleased
def clipc09():
    """Eye level, close, easing in. The broom stands on its bare tip beside him, his arm out and its tip against the
    handle. He looks up and listens through the whole sentence (a glance up the broom on "heavy end on top", two
    blinks), nods twice when it is over (7.75), and only then the pleased face (HAPPY, 8.5), hat tip flopping."""
    n = sec(DUR["c09"])
    stage_tower("c09", n, fallen=True)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(30, fstop=2.4)
    brushwork()
    TL = [(0.0, "normal"), (8.50, "happy")]

    def state(t, f):
        cam(lerp3((0.62, -2.55, 0.66), (0.50, -2.05, 0.64), smooth(t, 0.0, 9.8)), (0.24, 0.0, 0.70))
        top = bump(t, 2.35, 3.75)                                 # "with the heavy end on top": his eyes go up the broom
        nod = bump(t, 7.75, 8.07) + bump(t, 8.10, 8.42)
        act(sol, t, f, TL, blinks=(1.4, 4.9, 6.9), flicker=0.35,
            look=(LISTEN[0] * (1 - top) + 0.75 * top, LISTEN[1] * (1 - top) + 1.0 * top), yaw=-6 + 8 * top,
            lean=1.5 * math.sin(TAU * 0.35 * t), pitch=6 + 5 * top - 15 * nod, squash=idle(t) + 0.04 * nod + antic(t, 8.50, 0.03, 0.05),
            arm_l=(-40 + 26 * smooth(t, 8.5, 8.8), 0), arm_r=OUT)
        pose_hat(sol["hat"], flop(t, (7.85, 8.2, 8.5), 16), -10 * nod)
        h = hand_at(sol)
        put_broom(br, (0.522, h.y, 0.0), lean_axis(0.012 * math.sin(TAU * 0.35 * t), 0.0), head_up=True)
    return animate(n, state)


# ================================================================ c10: "...so it stays put."
def clipc10():
    """From the window, looking in: Sol faces us in the evening light, the broom balanced on his arm, very pleased
    with himself (SMUG). "Next time you balance one, keep the heavy end up so it stays put." On "stays put" (4.6) the
    broom shivers in a ring of gold sparkles, lifts off his arm and flies straight past us and out of the window; the
    camera is swept back through the arch after it and pushes in on him, arm still out, staring after it (STARTLED).
    The Narrator says nothing. Ends on him."""
    n = sec(DUR["c10"])
    stage_tower("c10", n, fallen=True)
    sol = build_hero((0.0, -0.45, 0.0))
    br = build_broom()
    cam = build_cam(20, fstop=2.4)
    brushwork()
    sp = build_sparkles(12)
    camdata = S["sc"].camera.data
    track(camdata, "lens")
    TL = [(0.0, "smug"), (5.28, "startled")]
    SHIV, GO = 4.62, 5.02
    P0, P1 = (0.42, -2.72, 1.02), (0.30, -3.72, 1.12)
    rnd = random.Random(11)
    ring = [(rnd.uniform(0, TAU), rnd.uniform(0.20, 0.42), rnd.uniform(0.3, 1.9), rnd.uniform(0.05, 0.11), rnd.uniform(0, 0.25)) for _ in sp]

    def fly(t):
        """The broom once it has let go of him: (bare tip, the way it points)."""
        h0 = Vector((0.49, -0.48, 0.405))
        if t > GO + 0.90:
            return Vector((0.0, 60.0, -40.0)), ZUP                # gone: parked where it throws no shadow into the room (v1 left one on the wall)
        # it lifts off his arm, sweeps across in front of him side-on (so we see a whole broom go), then swings round the lens and out of the arch
        path = [h0, h0 + Vector((0.03, -0.07, 0.38)), Vector((-0.50, -0.98, 1.12)), Vector((-0.78, -1.85, 1.22)), Vector((-0.30, -2.75, 1.25)), Vector((0.30, -5.2, 1.7))]
        e = min(max((t - GO) / 0.80, 0.0), 1.0)
        e = 0.2 * smooth(t, GO, GO + 0.16) + 0.8 * (max(e - 0.2, 0.0) / 0.8) ** 1.5 if e > 0.2 else 0.2 * smooth(t, GO, GO + 0.16)
        tip = Vector(cr([tuple(q) for q in path], e))
        ahead = Vector(cr([tuple(q) for q in path], min(e + 0.03, 1.0))) - tip
        nose = smooth(t, GO + 0.04, GO + 0.20)                    # it tips over to fly handle first, the straw trailing
        ax = (ZUP * (1 - nose) - (ahead.normalized() if ahead.length > 1e-5 else ZUP) * nose).normalized()
        return tip, ax

    def state(t, f):
        sm = smooth(t, GO + 0.18, GO + 0.92)
        cam(lerp3(P0, P1, sm), lerp3((0.20, -0.45, 1.08), (-0.08, -0.45, 0.66), sm))
        gone = smooth(t, GO, GO + 0.2)
        sway = 0.05 * math.sin(TAU * 0.3 * t) * (1 - gone)
        stare = smooth(t, 6.15, 6.40)                             # ...then up at the voice that said it would stay put
        act(sol, t, f, TL, blinks=(1.6, 3.6, 6.28), flicker=0.35, legs=waddle(t, 0.7 * abs(math.cos(TAU * 0.3 * t)) * (1 - gone), rate=3.0),
            look=(0.20 * (1 - gone) + lerp(0.35, LISTEN[0], stare) * gone, 0.65 * (1 - smooth(t, 0.6, 1.0)) + LISTEN[1] * smooth(t, 0.6, 1.0) * (1 - gone) + lerp(0.55, LISTEN[1] + 0.2, stare) * gone),
            loc=(sway, -0.45, 0), yaw=-4, lean=1.5 * math.sin(TAU * 0.3 * t + 1) * (1 - gone) - 5 * smooth(t, 5.28, 5.5),
            pitch=8 + 5 * smooth(t, 5.28, 5.5), squash=idle(t) - 0.02 * (1 - gone), arm_l=(-22, 0), arm_r=OUT)
        pose_hat(sol["hat"], flop(t, (5.28, 6.20), 30), 0)
        h = hand_at(sol)
        if t < GO:
            shiv = bump(t, SHIV, GO + 0.05)
            put_broom(br, h + Vector((0, 0, 0.05 * smooth(t, GO - 0.12, GO))), lean_axis(0.02 * math.sin(TAU * 0.3 * t) + 0.05 * shiv * math.sin(TAU * 11 * t), 0.04 * shiv * math.cos(TAU * 13 * t)), head_up=True)

    def live(t, f):
        camdata.lens = lerp(20.0, 44.0, smooth(t, GO + 0.18, GO + 0.92))
        camp = S["cam"][0].location
        if t >= GO:
            tip, ax = fly(t)
            put_broom(br, tip, ax, head_up=True)
            centre = tip + ax * 1.1
        else:
            centre = Vector((0.49, -0.48, 0.405 + 1.55))
        for o, (a, r, ph, sz, dly) in zip(sp, ring):
            u = (t - SHIV - dly) / 0.75
            if u <= 0 or u >= 1 or t > GO + 0.95:
                o.scale = (0, 0, 0)
                continue
            o.location = centre + Vector((math.cos(a + ph * u), 0, math.sin(a + ph * u))) * (r * (0.6 + 0.9 * u))
            k = sz * math.sin(math.pi * u) ** 0.7
            o.scale = (k, k, k)
            face_cam(o, camp)
    S["live"] = live
    return animate(n, state)
