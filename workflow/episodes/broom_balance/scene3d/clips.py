"""FILM V2 of "Why Is A Broom Easier To Balance Upside Down?" (script V3, ../script.txt): 24 shots in 14 rendered
pieces, in the witch's tower (tower.py, tower_life.py). exec()'d by render_clip.py after the kit; ../film_plan.py holds
every piece's length, where each line starts and where the camera cuts. (Film v1's shots: clips_v1.py; the five
restaged v1 shots that were never rendered: clips_v2.py.)

Render:  Blender -b --factory-startup --python render_clip.py -- c01 <out.mp4>

Elaine's notes this file answers (2026-11-30):
  "the broom is also like floating on sol's hand which doesnt make sense": every time the broom is on his arm it is
       stood there by stand_on_nub() (tower_life.py): its foot pressed into the real top of his nub on that frame's pose,
       his arm held out and a little forward so the nub is seen under it, and s11 is a shot of exactly that.
  "super boring when the background doesnt have stuff going on": the tower's new life (tower_life.py) is in every
       tower shot; shots that face north have the window, the sky and the trees behind him.
  "regenerate the video but with the new 2.5 guidelines": the 2.5D sheet as before (EEVEE, toon, no outlines, Sol on
       twos, camera on ones, brush pass) plus the anime energy layer: three card beats that escalate (k1 spotlight, k2
       impact burst, k3 glow card), low hero shots, extreme close-ups of his eyes, snap zooms, impact shake,
       hold-then-snap acting, shots of 1 to 1.5 s in the hype stretches and 2 to 3 s in the cozy ones.
Earlier notes that still shape it: balancing is arm out, the broom on the tip of it (2026-11-29); a view from the top
of the broom and views over his shoulder (2026-11-29); marks close to his head; he listens while the Narrator speaks.
Sol on twos; cameras and lens changes on ones; a broom the camera rides is on ones with it. No words in the picture.
"""
exec(compile(open(os.path.join(EP_DIR, "..", "film_plan.py")).read(), "film_plan.py", "exec"), globals())

LISTEN = (0.12, 0.50)                           # where he looks when the Narrator speaks: up, to the voice above the lens
BAL = (8, 22)                                   # the balancing arm: out to his side, a touch raised and forward so the nub shows under the broom
BALD = (-14, 10)                                # ...and for the broom head DOWN: lower, the straw on the very tip, and he leans away, or the bundle is jammed into his hat brim (draft audit)
REST = (-40, 0)


def N(k):
    """A piece's length in the kit's 30-a-second count (new_scene and animate turn it back into 24)."""
    return FR[k] * 30.0 / FPS


def cut_t(k, i):
    """The second at which shot i of piece k starts."""
    return (CUTS[k][i][0] - 1) / FPS


def W(k, word):
    """The second, inside piece k, at which that word of its line is said."""
    return LINE[k] + WORDS[k[1:]][word]


def antic(t, t0, down=0.07, up=0.06):
    return down * bump(t, t0 - 0.16, t0 + 0.02) - up * bump(t, t0 + 0.02, t0 + 0.22)


def waddle(t, k, rate=4.2):
    """His stubby feet scurrying: k = 0 still .. 1 going."""
    s = math.sin(TAU * rate * t)
    return ((0.05 * k * s, 0.035 * k * max(s, 0.0)), (-0.05 * k * s, 0.035 * k * max(-s, 0.0)))


def flop(t, hits, amp=20.0):
    """The hat's floppy tip, a beat behind each bounce at the times in `hits`."""
    return sum(wobble(t, h + 0.06, amp, freq=10.0, decay=3.0) for h in hits) + 2.5 * math.sin(TAU * 0.6 * t)


def snap(t, t0, d=0.15):
    """0 -> 1 over about four frames with a hard ease-out: a snap zoom, a snapped pose."""
    u = min(max((t - t0) / d, 0.0), 1.0)
    return 1 - (1 - u) ** 3


def shake(t, t0, amp=1.0, d=0.25):
    """Impact shake: about six frames of decaying jitter. Returns (sideways, up, roll in degrees)."""
    if t < t0 or t > t0 + d:
        return 0.0, 0.0, 0.0
    k = (1 - (t - t0) / d) ** 1.4 * amp
    return 0.030 * k * math.sin(TAU * 13 * (t - t0)), 0.024 * k * math.cos(TAU * 17 * (t - t0)), 2.2 * k * math.sin(TAU * 11 * (t - t0) + 1)


def lens_track():
    cd = S["sc"].camera.data
    track(cd, "lens")
    return cd


def hide_garland():
    for o in bpy.data.objects:                  # the paper-star garland sags right under a lens riding the broom's top
        if o.name.startswith(("PRP_garland", "PRP_pstar")):
            o.hide_render = True


# ================================================================ c01: the fly-in, "Does that hat come with a broom?"
def clipc01():
    """s01 (0-3.25): from high outside the tower, in through the open south window and down onto Sol on the rug, proud
    in his hat (SMUG). "Does that hat come with a broom?": he looks up at the voice, rolls his eyes up at his own brim
    on "hat", and on "broom?" lights up (EXCITED) and turns to it. s02 (3.25-4.58): low, from the floor, a two-shot of
    Sol arriving at the broom that leans on the workbench: he plants himself in front of it, arms up (DETERMINED)."""
    n = N("c01")
    stage_tower("c01", n)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(22, fstop=2.4)
    cd = lens_track()
    brushwork()
    PTS = [(2.2, -16.5, 7.4), (0.78, -7.3, 3.25), (0.12, -3.60, 1.55), (0.02, -2.80, 1.08), (0.06, -2.45, 0.86)]   # film v3: it starts a little further out (was 1.5, -13, 6), so the land round the tower is in the opening frames
    L0, CUT = LINE["c01"], cut_t("c01", 1)
    T_EX = T_EX01                                                 # film_plan.py: "broom?" has landed
    T_HERO = CUT + 0.77
    TL = [(0.0, "smug"), (T_EX, "excited"), (CUT - 0.04, "happy"), (T_HERO, "determined")]   # happy for the scurry: from the low side camera the excited marks sat far from his head
    put_broom(br, BROOM_LEAN[0], BROOM_LEAN[1], head_up=False)

    def state(t, f):
        if t < CUT:
            p = cr(PTS, smooth(t, 0.0, 1.85))
            p = lerp3(p, (0.10, -2.28, 0.82), smooth(t, 1.85, CUT))
            cam(p, lerp3((0.0, -1.5, 1.35), (0.08, 0.0, 0.72), smooth(t, 0.0, 1.7)))
        else:
            k = smooth(t, CUT - 0.1, CUT + 0.80)                    # the camera travels with him to the broom, so he is never cut by the frame's edge
            cam(lerp3((0.52, -1.92, 0.10), (0.94, -1.72, 0.10), k), lerp3((0.36, 0.2, 1.02), (0.82, 0.2, 1.05), k), roll=-3.0)
        hear = smooth(t, L0 - 0.15, L0 + 0.10) * (1 - smooth(t, T_EX - 0.02, T_EX + 0.12))
        brim = bump(t, W("c01", "hat") - 0.05, W("c01", "hat") + 0.55)      # "hat": his eyes roll up to his own brim
        turn = smooth(t, T_EX + 0.12, T_EX + 0.45)
        go = smooth(t, T_EX + 0.30, CUT + 0.70)
        hero = smooth(t, T_HERO - 0.02, T_HERO + 0.08)           # he plants himself in front of the broom: arms up, tall
        act(sol, t, f, TL, blinks=(0.6, 2.2), flicker=0.35 + 0.5 * hero,
            look=(LISTEN[0] * hear * (1 - brim) + 0.9 * turn, LISTEN[1] * hear + 0.5 * brim - 0.1 * turn + 0.5 * hero),
            loc=(0.80 * go, 0.10 * go, 0), yaw=-10 + 46 * turn, lean=3.0 * math.sin(TAU * 0.5 * t) * (1 - turn) + 5 * bump(t, T_EX + 0.3, CUT + 0.70) * math.sin(TAU * 4.2 * t),
            pitch=4 + 4 * hear + 3 * brim + 6 * hero, squash=idle(t) + antic(t, T_EX, 0.04, 0.05) + antic(t, T_HERO, 0.07, 0.09) - 0.05 * hero,
            arm_l=(-40 + 22 * turn + 58 * hero, 10 * turn), arm_r=(-40 + 30 * turn + 52 * hero, 14 * turn),
            legs=waddle(t, bump(t, T_EX + 0.30, CUT + 0.73)))
        pose_hat(sol["hat"], flop(t, (T_EX, T_HERO)), 0)
        put_broom(br, BROOM_LEAN[0], BROOM_LEAN[1], head_up=False)

    def live(t, f):
        cd.lens = 22.0 if t < CUT else 20.0
    S["live"] = live
    return animate(n, state)


# ================================================================ k1: SPOTLIGHT. He tosses the broom head-down onto his arm
def clipk1():
    """The first hype beat (a dramatic entrance for something dumb). The room is gone: dark plum, one warm spotlight.
    s03 (0-1.25), low hero shot looking up: he holds still beside the broom, which stands on its straw (8 frames), dips,
    and tosses it up; it comes down standing head-DOWN on the tip of his out-held arm and he snaps into a hero pose,
    leaning into the lens (SMUG). s04 (1.25-2.42): his eyes fill the frame (DETERMINED); they slide toward the broom as
    it starts to quiver and a sweat drop pops on (NERVOUS)."""
    n = N("k1")
    card = stage_card("k1", n, "spot", centre=(0.05, 0.75))
    sol = build_hero()
    br = build_broom()
    cam = build_cam(18, fstop=None)
    cd = lens_track()
    brushwork()
    CUT = cut_t("k1", 1)
    TL = [(0.0, "determined"), (0.80, "smug"), (CUT, "determined"), (1.92, "nervous")]
    FLOOR = Vector((0.66, -0.06, 0.0))
    T0, T1 = 0.42, 0.76                                           # the toss: off the floor, onto his arm
    keep = {}
    bpy.context.view_layer.update()                               # the sweat drop of NERVOUS sat beside his head: outside the close-up, cut by its edge (final-cut audit). On his temple instead.
    em0, rw0 = eye_mid(sol), sol["root"].matrix_world.translation
    for o in sol["eyes"]["marks"].get("sweat", []):
        w, b = o.matrix_world.translation, o["base"]
        o["base"] = (b[0] + ((em0.x - rw0.x + 0.165) - (w.x - rw0.x)), b[1] + ((em0.y - 0.05) - w.y), b[2] + ((em0.z - rw0.z + 0.20) - (w.z - rw0.z)))

    def state(t, f):
        if t < CUT:
            k = smooth(t, 0.0, CUT)
            sx, sz, rl = shake(t, T1, 0.8)
            cam(lerp3((0.08, -1.58, 0.09), (0.05, -1.44, 0.09), k), (-0.20 + sx, 0.0, 0.84 + sz), roll=4.0 + rl)
        else:
            if "em" not in keep:                                  # aimed once at the cut: a close-up that re-aims on every bounce pops (draft audit)
                keep["em"] = eye_mid(sol)
            em = keep["em"]
            cam((em.x, -2.40, em.z + 0.04), (em.x, em.y, em.z + 0.17))
        up = smooth(t, T0, T0 + 0.10)
        hero = snap(t, T1, 0.10)
        quiv = smooth(t, 1.55, 2.3)
        dart = smooth(t, 1.86, 1.98)
        act(sol, t, f, TL, blinks=(), flicker=0.35 + 0.6 * hero,
            look=(0.10 + 0.85 * dart, 0.25 + 0.2 * hero - 0.1 * dart), yaw=-5 * hero, lean=-8 * hero + 2.0 * quiv * math.sin(TAU * 2.6 * t),
            pitch=-5 * hero + 4 * up * (1 - hero), squash=idle(t) + 0.09 * bump(t, T0 - 0.12, T0 + 0.02) - 0.08 * bump(t, T0, T0 + 0.22) + 0.08 * bump(t, T1 - 0.02, T1 + 0.16),
            arm_l=(-40 + 85 * hero, 18 * hero),
            arm_r=(lerp(-6, BALD[0], up) - 30 * bump(t, T0 - 0.20, T0 + 0.02) + 52 * bump(t, T0 - 0.02, T0 + 0.28), lerp(4, BALD[1], up)))   # he dips the arm and flings it up: the broom is thrown, it does not rise by itself (final-cut audit)
        pose_hat(sol["hat"], flop(t, (T0, T1), 26), 0)
        if t < T0:                                                # standing on its straw beside him, his arm tip against it
            put_broom(br, FLOOR, lean_axis(-0.03, 0.0), head_up=False)
            no_nub_shade(sol)
        elif t < T1:
            u = (t - T0) / (T1 - T0)
            nb = nub_top(sol, inset=0.95, sink=0.030)
            p = FLOOR.lerp(nb, u) + ZUP * (0.62 * 4 * u * (1 - u))
            put_broom(br, p, lean_axis(-0.03 + 0.10 * math.sin(math.pi * u), 0.0), head_up=False)
            no_nub_shade(sol)
        else:
            w = 0.05 * wobble(t, T1, 1.0, freq=13, decay=4.0) + 0.045 * quiv * math.sin(TAU * 2.6 * t + 1.9)
            stand_on_nub(br, sol, lean_axis(0.05 + w, 0.02 * quiv * math.sin(TAU * 1.9 * t)), head_up=False, inset=0.95)

    def live(t, f):
        cd.lens = 18.0 if t < CUT else lerp(78.0, 98.0, snap(t, CUT, 0.125))   # 108 let an eye touch the frame edge when he quivers
        card(t, f)
    S["live"] = live
    return animate(n, state)


# ================================================================ c02: over his shoulder, the head-down try
def tip_angle(tau):
    """How far the head-down broom has tipped, tau seconds after it lets go (radians from upright). c02 ends at
    tau = 0.30 and c03 carries on from there to the books at about 1.2."""
    return 0.05 + 2.25 * max(tau, 0.0) ** 2


def clipc02():
    """s05: back in the tower, from just behind his shoulder and the brim of his hat, looking up the bare handle at the
    beam, the jars and the bright south window. The broom stands head DOWN on the tip of his arm, the handle quivering
    overhead (0-1.2). Then it is gone sideways, toward the workbench."""
    n = N("c02")
    stage_tower("c02", n)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(18, fstop=2.8)
    brushwork()
    TL = [(0.0, "determined")]
    GO = 1.20

    def state(t, f):
        cam((0.74 + 0.02 * math.sin(TAU * 0.4 * t), 1.04, 0.42 + 0.01 * t), (0.42, -0.90, 1.80 - 0.10 * smooth(t, GO, 1.5)))
        q = 1 - smooth(t, GO - 0.05, GO + 0.05)
        sway = 0.07 * math.sin(TAU * 2.6 * t) * q
        act(sol, t, f, TL, flicker=0.35, look=(0.6, 0.9), loc=(sway, 0.02 * math.sin(TAU * 1.7 * t) * q, 0), yaw=6, lean=-7 + 4 * math.sin(TAU * 2.6 * t + 0.6) * q,
            pitch=8, squash=idle(t) + 0.02 * math.sin(TAU * 5.2 * t) * q, arm_l=(10, 0), arm_r=BALD, legs=waddle(t, 0.7 * q, 5.2))
        pose_hat(sol["hat"], 10 * math.sin(TAU * 2.6 * t - 0.8) * q, 0)
        lx = 0.045 * math.sin(TAU * 2.6 * t + 1.9) * q + tip_angle(t - GO) - 0.05
        stand_on_nub(br, sol, lean_axis(0.05 + lx, 0.03 * math.sin(TAU * 1.9 * t) * q), head_up=False, inset=0.95)
    return animate(n, state)


# ================================================================ c03: riding the handle's tip into the books
def clipc03():
    """s06: the camera rides the bare tip of the handle as it whips down into the stack of three books on the workbench.
    Twelve frames; the handle meets the books on the eleventh and the last is the one flat impact frame."""
    n = N("c03")
    books = stage_tower("c03", n, tinies=False)
    sol = build_hero()
    br = build_broom()
    S["focus"] = empty("RIG_focus", (STACK[0], STACK[1], BENCH_H + 0.2))
    cam = build_cam(16, fstop=None)
    brushwork()
    S["step"] = 1                                                 # nothing here is acting: the broom and the lens move together
    HIT = 10 / FPS
    burst = build_burst((STACK[0], STACK[1], BENCH_H + 0.32), (1.2, -0.5, 1.6), back=0.9, radius=7.0)

    def state(t, f):
        act(sol, t, f, [(0.0, "determined")], flicker=0.35, look=(0.9, 0.3), yaw=6, lean=-7, pitch=4, arm_l=(10, 0), arm_r=BALD)
        pose_hat(sol["hat"], 0, 0)
        base = nub_top(sol, inset=0.95, sink=0.030)
        th = min(tip_angle(0.30 + t * 1.06), 1.19)
        ax = Vector((math.sin(th), 0.0, math.cos(th)))
        tr = Vector((math.cos(th), 0.0, -math.sin(th)))           # the way the tip is travelling
        tip = base + ax * BROOM_L
        cam(tuple(tip - tr * 0.46 + ax * 0.16 + Vector((0, -0.20, 0))), tuple(tip + tr * 0.9 - ax * 0.25), roll=-8 * t / 0.5)
        put_broom(br, base, ax, head_up=False)
        no_nub_shade(sol)
        hit = t >= HIT - 1e-6
        for i, b in enumerate(books):                             # on the hit the top two jump
            b.location = Vector(b["home_loc"]) + (Vector((0.05 * i, -0.02 * i, 0.03 * i)) if hit and i else Vector((0, 0, 0)))
            b.rotation_euler = b["home_rot"]
        flash(f, f >= 12, burst)
    return animate(n, state)


# ================================================================ k2: IMPACT BURST. Shock
def clipk2():
    """The second hype beat, bigger. Two white frames, then flat sky blue with white speed lines boiling behind him.
    s07 (0-0.67): low and close, Sol SHOCKED: the indigo shade, ring eyes, his body stretched up tall for two frames
    and held, both arms flung up, the camera shaking. s07b (0.67-1.42): snap to his ring eyes filling the frame, held."""
    n = N("k2")
    card = stage_card("k2", n, "burst", centre=(0.0, 0.62))
    sol = build_hero()
    cam = build_cam(24, fstop=None)
    cd = lens_track()
    brushwork()
    CUT = cut_t("k2", 1)
    TL = [(0.0, "shocked")]
    keep = {}

    def state(t, f):
        sx, sz, rl = shake(t, 0.083, 1.6, 0.30)
        if t < CUT:
            cam((0.26, -1.50, 0.26), (0.0 + sx, 0.0, 0.66 + sz), roll=-5.0 + rl)
        else:
            sx, sz, rl = shake(t, CUT, 0.7, 0.2)
            if "em" not in keep:
                keep["em"] = eye_mid(sol)
            em = keep["em"]
            cam((em.x, -2.40, em.z + 0.02), (em.x - 0.035 + sx, em.y, em.z + 0.10 + sz), roll=rl)   # a little left of his eyes: the worry lines beside them stay in frame
        jit = 0.010 * math.sin(TAU * 12 * t)
        S["step"] = 2
        act(sol, t, f, TL, flicker=1.3, look=(0.55, 0.1), loc=(jit, 0, 0), yaw=10, lean=-6, pitch=9,
            squash=-0.20 * bump(t, 0.04, 0.26) - 0.07 * smooth(t, 0.10, 0.20) + 0.006 * math.sin(TAU * 9 * t),
            arm_l=(52 + 6 * math.sin(TAU * 9 * t), 0), arm_r=(58 - 6 * math.sin(TAU * 9 * t), 0))
        pose_hat(sol["hat"], flop(t, (0.05,), 34), 0)
        no_nub_shade(sol)

    def live(t, f):
        cd.lens = 24.0 if t < CUT else lerp(80.0, 110.0, snap(t, CUT, 0.125))
        card(t, f)
    S["live"] = live
    return animate(n, state)


# ================================================================ c04: from under the workbench, "Good heavens, Sol."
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
    """s08: back in the tower, cozy and quiet. Low, from under the corner of the workbench, tilted: one book and the
    broom already lie on the planks; the last book slides off the bench and thumps down in a puff of dust (0-0.5).
    Beyond them Sol is frozen where he recoiled (SHOCKED). "Good heavens, Sol." (0.80), said flat. The shade drops off
    him on a bounce and he peeks at the mess, sheepish (BASHFUL, on "Sol")."""
    n = N("c04")
    books = stage_tower("c04", n)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(25, fstop=2.8)
    brushwork()
    ps = build_puffs(8)
    L0 = LINE["c04"]
    T_B = T_B04                                                   # film_plan.py: the line is over
    TL = [(0.0, "shocked"), (T_B, "bashful")]
    E0, A0 = Vector(BROOM_FALLEN[0]), Vector(BROOM_FALLEN[1]).normalized()

    def state(t, f):
        cam(lerp3((1.96, -1.42, 0.16), (1.92, -1.36, 0.18), smooth(t, 0.0, DUR["c04"])), (0.02, -0.16, 0.62), roll=6.0 * (1 - smooth(t, T_B - 0.4, T_B + 0.6)))
        books[0].location, books[0].rotation_euler = books[0]["home_loc"], books[0]["home_rot"]
        books[1].location, books[1].rotation_euler = BOOK_REST[0]
        book_fall(books[2], t, 0.04, 0.46, BOOK_REST[1], lift=0.22, spin=(-5.0, 3.0, -2.0))
        puffs_at(ps, t, 0.48, (1.62, -0.80, 0.08), spread=0.24, size=0.07, life=0.50)
        put_broom(br, E0 + Vector((0, 0, 0.03 * bump(t, 0.50, 0.66))), A0 + Vector((0, 0, 0.03 * bump(t, 0.50, 0.70))), head_up=False)
        no_nub_shade(sol)
        ease = smooth(t, T_B - 0.05, T_B + 0.30)
        peek = smooth(t, T_B + 0.10, T_B + 0.45)
        shiv = 0.010 * math.sin(TAU * 9 * t) * (1 - smooth(t, 0.2, 1.0))
        act(sol, t, f, TL, flicker=0.35 + 0.5 * (1 - smooth(t, 0.2, 1.0)),
            look=(0.55 * (1 - peek) + 0.85 * peek, 0.05 - 0.55 * peek), loc=(-0.16 + shiv, 0.02, 0), yaw=24 + 6 * peek,
            lean=-9 * (1 - ease) + 2 * peek, pitch=7 * (1 - ease) - 4 * peek,
            squash=idle(t) + 0.03 * bump(t, 0.50, 0.70), arm_l=(18 - 50 * ease, 0), arm_r=(30 - 62 * ease, 10))
        pose_hat(sol["hat"], flop(t, (0.50, T_B), 22), 0)
    return animate(n, state)


# ================================================================ c05: "Try putting the heavy end up."
def clipc05():
    """s09 (0-1.5): medium on Sol by the fallen broom: he looks up and listens. "Try putting the heavy end up." (0.30).
    On "end" his face sets (DETERMINED). s10 (1.5-4.29): low, from beside the window: he scurries round to the straw end,
    bows and gets his arm under the bundle, then heaves: the broom rides up on the tip of his arm the whole way, its
    bare tip skidding in across the planks, until it stands upright. One small hop (3.5) and it is standing on the top
    of his out-held arm, heavy end up."""
    n = N("c05")
    stage_tower("c05", n, fallen=True)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(24, fstop=2.6)
    cd = lens_track()
    brushwork()
    L0, CUT = LINE["c05"], cut_t("c05", 1)
    T_D = T_D05                                                   # film_plan.py: on "heavy" his face sets; everything after is timed from it
    TL = [(0.0, "normal"), (T_D, "determined")]
    E0, A0 = Vector(BROOM_FALLEN[0]), Vector(BROOM_FALLEN[1]).normalized()
    TIP0 = E0 + A0 * BROOM_L
    hz = Vector((A0.x, A0.y, 0)).normalized()
    Q = Vector((E0.x, E0.y, 0.0)) + hz * 0.24                     # the spot under the straw bundle where his arm goes
    P = (Q.x - 0.09, Q.y + 0.48)                                  # where he stands to lift: the bundle just in front of him
    P0 = (-0.16, 0.02)                                            # where c04 left him
    G0, G1 = T_D + 0.14, T_D + 0.79                               # the scurry
    GRAB, UP0, UP1 = T_D + 0.97, T_D + 1.31, T_D + 2.11
    HOP0, HOP1 = T_D + 2.13, T_D + 2.55                           # the heave does not stop: the broom leaves the planks, he swings his arm under it and it comes down on the tip (draft audit: a hop from a standstill read as floating)
    PHI0 = math.asin(0.045)
    keep = {}

    def state(t, f):
        if t < CUT:
            cam(lerp3((0.20, -2.30, 0.78), (0.16, -2.12, 0.76), smooth(t, 0.0, CUT)), (-0.02, 0.0, 0.60))
        else:
            cam(lerp3((0.10, -2.78, 0.62), (0.60, -2.34, 0.78), smooth(t, CUT - 0.1, T_D + 2.29)),
                lerp3(lerp3((0.20, 0.0, 0.55), (0.80, -0.05, 0.55), smooth(t, CUT - 0.1, G1 + 0.1)), (0.98, -0.12, 1.10), smooth(t, T_D + 1.09, T_D + 2.39)))
        up = smooth(t, L0 - 0.18, L0 + 0.05) * (1 - smooth(t, T_D + 0.05, T_D + 0.25))
        go = smooth(t, G0, G1)
        bow = smooth(t, GRAB - 0.33, GRAB) * (1 - smooth(t, GRAB + 0.08, GRAB + 0.42))  # down to get under the straw, then up with it
        k = smooth(t, UP0, UP1)                                   # the tip skids in, the broom goes up
        hop_ = smooth(t, HOP0, HOP0 + 0.26)                       # his arm swings out under it while it is in the air
        effort = smooth(t, GRAB, GRAB + 0.17) * (1 - smooth(t, UP1, HOP0))
        reach = smooth(t, GRAB - 0.38, GRAB - 0.08) * (1 - hop_)
        act(sol, t, f, TL, blinks=(0.10, T_D + 2.64), flicker=0.35 + 0.4 * effort,
            look=(lerp(lerp(0.8, LISTEN[0], up), lerp(-0.35, 0.35, hop_), go), lerp(lerp(-0.6, LISTEN[1], up), -0.7 + 1.6 * smooth(t, GRAB + 0.1, UP1), go)),
            loc=(lerp(P0[0], P[0], go), lerp(P0[1], P[1], go), 0), yaw=24 * (1 - up) * (1 - go), lean=3 * math.sin(TAU * 4.2 * t) * bump(t, G0, G1) - 4 * effort * k,
            pitch=-26 * bow + 9 * effort * (1 - bow) + 6 * hop_,
            squash=idle(t) + antic(t, T_D, 0.04, 0.04) + 0.07 * bow - 0.05 * bump(t, GRAB + 0.12, GRAB + 0.8) - 0.13 * bump(t, HOP0 - 0.06, HOP0 + 0.22) + 0.09 * bump(t, HOP1 - 0.02, HOP1 + 0.18),
            arm_l=(lerp(-40, lerp(-30, 22, smooth(t, GRAB + 0.08, GRAB + 0.42)), reach) + 4 * hop_, 62 * reach),
            arm_r=(lerp(lerp(-40, lerp(-34, 24, smooth(t, GRAB + 0.08, GRAB + 0.42)), reach), BAL[0], hop_), lerp(80 * reach, BAL[1], hop_)),
            legs=waddle(t, bump(t, G0, G1)))
        pose_hat(sol["hat"], flop(t, (T_D, GRAB + 0.08, UP1, HOP1)), 0)
        if t < HOP0:
            H = hand_at(sol, "hand", up=0.02)                     # the top of the arm that carries it
            g = smooth(t, GRAB, GRAB + 0.14)                      # from lying on the planks to riding on his arm
            tip = Vector((TIP0.x, TIP0.y, 0.0)).lerp(Vector((H.x, H.y, 0.0)) + hz * 0.05, k)
            dv = Vector((tip.x - H.x, tip.y - H.y, 0.0))
            D0 = dv.length
            d = (hz.lerp(dv.normalized(), g)).normalized() if D0 > 1e-4 else hz
            phi = math.atan2(H.z, max(D0, 1e-4))
            for _ in range(3):                                    # his arm is under the round of the broom, not on its centre line
                sdist = (H.z) / max(math.sin(phi), 0.05)
                r = 0.03 + 0.12 * smooth(sdist, 1.30, 1.62)
                phi = math.atan2(max(H.z + r * math.cos(phi) - 0.03 * math.cos(phi), 0.01), max(D0 - r * math.sin(phi), 1e-4))
            phi = lerp(PHI0, min(phi, D(90)), g) + (D(wobble(t, UP1, 2.0, freq=9, decay=4)) if t > UP1 else 0.0)
            tip.z = 0.03 * math.cos(phi)
            ax = -d * math.cos(phi) + ZUP * math.sin(phi)
            put_broom(br, tip, ax, head_up=True)
            keep["tip"], keep["ax"] = tip.copy(), ax.copy()
            no_nub_shade(sol)
        elif t < HOP1:                                            # the hop: off the planks, onto the top of his arm
            u = (t - HOP0) / (HOP1 - HOP0)
            nb = nub_top(sol)
            p = keep["tip"].lerp(nb, u) + ZUP * (0.50 * 4 * u * (1 - u))
            put_broom(br, p, keep["ax"].lerp(lean_axis(0.02, 0.0), u), head_up=True)
            no_nub_shade(sol)
        else:
            stand_on_nub(br, sol, lean_axis(0.02 + 0.05 * wobble(t, HOP1, 1.0, freq=12, decay=4.0), 0.0), head_up=True)

    def live(t, f):
        cd.lens = 34.0 if t < CUT else 24.0
    S["live"] = live
    return animate(n, state)


# ================================================================ c06: "Balancing is just catching"
def clipc06():
    """s11 (0-2.25): medium, a little low, on Sol, his out-held arm and the foot of the broom standing on it (sparkle eyes):
    "Balancing is just catching." The broom sways and he keeps his arm under it. s12 (2.25-4.83), Elaine's shot: the
    camera rides the top of the broom and looks straight down past the straw at him, his face turned up under the
    tilted-back hat (AWE): "It starts to lean" (the top drifts away over the rug, the room slides, he is left off to
    one side) "and you slide back under it" (he scurries back under us). s13 (4.83-6.25): low, from the side, his feet
    scurrying under a second, smaller lean: "before it falls." (HAPPY)."""
    n = N("c06")
    stage_tower("c06", n, fallen=True)
    hide_garland()
    sol = build_hero()
    br = build_broom()
    cam = build_cam(15, fstop=None)
    cd = lens_track()
    brushwork(near=0.9, far=2.0, size=6.0)
    C1, C2 = cut_t("c06", 1), cut_t("c06", 2)
    TL = [(0.0, "sparkle"), (C1 + 0.04, "awe"), (5.02, "happy")]      # sparkle eyes, no marks: at this framing the burst marks were cut by the frame
    OY = -0.50                                                    # he stands south of the rug's gold centre spot: from above it sat under his chin (v1 audit)
    LEAN0, LEAN1 = W("c06", "It") + 0.10, W("c06", "lean") + 0.35
    BACK0, BACK1 = W("c06", "slide") - 0.05, W("c06", "before") - 0.15

    def top_off(t):                                               # how far the top of the broom has gone from above his arm (x, y)
        return (0.40 * smooth(t, LEAN0, LEAN1) - 0.40 * smooth(t, BACK0, BACK1) - 0.24 * smooth(t, 4.50, 5.00) + 0.24 * smooth(t, 4.95, 5.65) + 0.05 * math.sin(TAU * 0.45 * t),
                0.09 * smooth(t, LEAN0, LEAN1) - 0.09 * smooth(t, BACK0, BACK1) + 0.03 * math.sin(TAU * 0.33 * t + 1.0))

    def sol_xy(t):                                                # where he stands: he slides back under it
        return (0.40 * smooth(t, BACK0, BACK1) - 0.24 * smooth(t, 4.95, 5.65) + 0.03 * math.sin(TAU * 0.45 * t - 0.9),
                OY + 0.09 * smooth(t, BACK0, BACK1))

    def axis(t):
        ox, oy = top_off(t)
        return Vector((ox, oy, math.sqrt(max(BROOM_L ** 2 - ox * ox - oy * oy, 0.01))))

    def state(t, f):
        pov = C1 <= t < C2
        go = bump(t, 0.75, 1.45) * 0.5 + bump(t, BACK0 - 0.05, BACK1 + 0.05) + bump(t, 4.90, 5.70)
        settle = wobble(t, 0.0, 1.0, freq=8, decay=3.5)
        x, y = sol_xy(t)
        act(sol, t, f, TL, blinks=(1.5, 3.3, 5.9), flicker=0.35, look=(0.25, 1.0) if pov else (0.30, 0.75), loc=(x, y, 0), yaw=4,
            lean=5 * go * math.sin(TAU * 4.2 * t) + 2 * settle, pitch=(30 if pov else 9) + 2 * math.sin(TAU * 0.5 * t), squash=idle(t) + 0.02 * go * math.sin(TAU * 8.4 * t),
            arm_l=(8 + 10 * go, 0), arm_r=BAL, legs=waddle(t, go * (0.25 if pov else 1.0)))
        pose_hat(sol["hat"], flop(t, (C1 + 0.04, 5.02), 14) + 8 * go * math.sin(TAU * 4.2 * t - 1), 0)
        base = stand_on_nub(br, sol, axis(t), head_up=True)
        T = base + axis(t)
        if t < C1:
            cam(lerp3((0.62, -2.72, 0.54), (0.58, -2.58, 0.54), smooth(t, 0.0, C1)), (0.16, OY, 0.70))
        elif pov:
            cam((T.x - 0.64, T.y - 0.56, T.z + 0.32), (T.x - 0.64, T.y + 0.14, 0.30))       # he starts a little right of centre and is left a little left of it: his stars stay inside the frame
        else:
            cam(lerp3((1.62, -1.98, 0.14), (1.54, -1.90, 0.14), smooth(t, C2, DUR["c06"])), (0.22, OY, 0.70), roll=-2.0)

    def live(t, f):
        cd.lens = 28.0 if t < C1 else 15.0 if t < C2 else 24.0
        if C1 <= t < C2:                                          # the broom moves with the lens on every frame, its foot on his arm as posed
            stand_on_nub(br, sol, axis(t), head_up=True)
    S["live"] = live
    return animate(n, state)


# ================================================================ c07: the two brooms let go together
YAW7 = 4.0                                                        # see YAW in clipc07; its sign is checked by the C07 PLANES line the clip prints
FALL_K = 1.50                                                     # the head-down broom: 4 degrees to flat in 2.5 s of slow motion
SLOW = 1.40                                                       # the head-up broom takes this many times as long (a real broom: about 1.3 to 1.5)
REST_A = 84.6


def fall_angle(tau, k):
    """A stick let go at 4 degrees: its lean grows like cosh. Both brooms use this one curve; only the clock differs."""
    return min(D(4) * math.cosh(k * max(tau, 0.0)), D(90))


def clipc07():
    """s14 (0-2.67): medium on Sol, facing us, an arm out each way and a broom standing on the planks against the tip
    of each: on screen RIGHT the one with its head DOWN, on screen left the one with its head UP, both leaning the same
    4 degrees. He looks at one, then the other, then up: "Gravity pulls just as hard on both," s15 (2.67-7.0), wide and
    steady: on "but" (2.85) he drops both arms at once and steps back out of the way: "but a low weight falls a short
    way and tips fast." He scurries back and to screen left, clear of both. In slow motion the head-down broom is flat on
    the planks while the head-up one is only half way; it lands a second later, behind it. A short gold arc for the low head, a long one for the high head. His
    eyes follow them down."""
    n = N("c07")
    stage_tower("c07", n, fallen=True, sweeper=False)             # the sweeper and its little broom stood right behind his arm: a third broomstick (draft audit)
    sol = build_hero()
    near, far = build_broom("near"), build_broom("far")
    TURN = -35.0                                                  # the whole set-up turned round the room so the pale handles stand against the plum wall, not the bright window

    def rot(x, y, z=0.0):
        c, sn = math.cos(D(TURN)), math.sin(D(TURN))
        return Vector((x * c - y * sn, x * sn + y * c, z))
    PS = rot(0.45, -1.20)
    S["focus"] = empty("RIG_focus", tuple(rot(0.0, -0.5, 0.9)))
    FALL = rot(-0.546, 0.837)                                     # the way they fall: to screen right, square to the lens
    TOUS = rot(0.837, 0.546)                                      # from him toward the lens
    # Final-cut audit (2026-12-01): he was pressed against the left edge with the tall broom's handle across his face, and
    # the tall broom landed on top of the short one ("one lump of straw"). So the lens moved left (he and both brooms sit
    # inside the frame with air between), and the two falls fan apart: the slow, head-up broom comes a little toward the
    # lens and lands in front; the fast, head-down one goes a little away and lies behind it. They end as an open V.
    FALL_F = (FALL * math.cos(D(20)) + TOUS * math.sin(D(20))).normalized()      # head up, slow: toward the lens
    FALL_N = (FALL * math.cos(D(22)) - TOUS * math.sin(D(22))).normalized()      # head down, fast: away from it
    CAMP = (PS.x + TOUS.x * 2.45 + FALL.x * 0.27, PS.y + TOUS.y * 2.45 + FALL.y * 0.27, 0.95)
    CAMP1 = (PS.x + TOUS.x * 2.40 + FALL.x * 0.24, PS.y + TOUS.y * 2.40 + FALL.y * 0.24, 0.94)
    TGT = (PS.x + 0.25 * FALL.x, PS.y + 0.25 * FALL.y, 0.98)
    fill_light("LGT_fill7", (PS.x + TOUS.x * 2.2 - FALL.x * 0.5, PS.y + TOUS.y * 2.2 - FALL.y * 0.5, 1.4), (PS.x - FALL.x * 0.25, PS.y - FALL.y * 0.25, 0.55), 520.0)   # he has his back to the sun here
    cam = build_cam(14.0, fstop=None)
    cd = lens_track()
    brushwork(near=0.9, far=2.2, size=6.0)
    arc_n, arc_f = build_arc("FX_arc_near"), build_arc("FX_arc_far")
    CUT = cut_t("c07", 1)
    GO = W("c07", "but") + 0.09
    TL = [(0.0, "normal"), (GO + 0.20, "surprised"), (6.2, "normal")]
    YAW = 146.0 + TURN + YAW7                                     # turned a little off square: one arm tip nearer the lens, so the two brooms fall in planes about 0.4 m apart and never meet
    T_NEAR = math.acosh(REST_A / 4.0) / FALL_K
    T_FAR = T_NEAR * SLOW
    marks = {}

    def state(t, f):
        if t < CUT:
            cam(lerp3((PS.x + TOUS.x * 2.05, PS.y + TOUS.y * 2.05, 0.80), (PS.x + TOUS.x * 1.92, PS.y + TOUS.y * 1.92, 0.80), smooth(t, 0.0, CUT)), (PS.x, PS.y, 0.74))
        else:
            cam(lerp3(CAMP, CAMP1, smooth(t, CUT, DUR["c07"])), TGT)
        back = smooth(t, GO + 0.02, GO + 0.80)
        watch = smooth(t, GO + 0.25, GO + 0.9)
        # the hold is alive: he checks the low head (screen left, down), then the high head (right, up), then listens
        lx = lerp(lerp(0.75, -0.70, smooth(t, 0.80, 1.00)), LISTEN[0], smooth(t, 1.60, 1.85))
        ly = lerp(lerp(-0.50, 0.95, smooth(t, 0.80, 1.00)), LISTEN[1], smooth(t, 1.60, 1.85))
        wx = lerp(0.55, 0.95, smooth(t, GO + 0.9, GO + T_NEAR))
        wy = 0.35 - 0.85 * smooth(t, GO + 0.9, GO + T_NEAR) + 1.05 * smooth(t, GO + T_NEAR + 0.05, GO + T_NEAR + 0.35) - 1.0 * smooth(t, GO + T_NEAR + 0.4, GO + T_FAR)
        act(sol, t, f, TL, blinks=(0.70, 1.55, 2.40, 6.6), flicker=0.35, look=(lerp(lx, wx, watch), lerp(ly, wy, watch)),
            loc=(PS.x - (TOUS.x * 0.30 + FALL.x * 1.10) * back, PS.y - (TOUS.y * 0.30 + FALL.y * 1.10) * back, 0), yaw=YAW,   # a step back and well to screen left: air between him and the tall broom's handle
            lean=1.2 * math.sin(TAU * 0.4 * t) * (1 - back) - 3 * bump(t, 0.75, 1.3) + 3 * bump(t, 1.0, 1.7),
            pitch=4 + 4 * bump(t, 0.9, 1.7) + 3 * back, squash=idle(t) + antic(t, GO, 0.05, 0.04) + 0.03 * bump(t, 2.1, 2.4),
            arm_l=(lerp(2, -40, back), lerp(16, 0, back)), arm_r=(lerp(2, -40, back), 0),
            legs=waddle(t, bump(t, GO + 0.02, GO + 0.84)))
        pose_hat(sol["hat"], flop(t, (0.80, 1.60, GO, GO + 0.20, 6.2), 12), 0)
        no_nub_shade(sol)
        if "n" not in marks:                                      # where the two brooms stand: on the planks against his two arm tips
            ha, hb = hand_at(sol, "hand"), hand_at(sol, "hand_l")
            c0 = Vector((PS.x, PS.y, ha.z))
            hl, hr = (ha, hb) if (ha - c0).dot(FALL) < 0 else (hb, ha)     # screen left, screen right
            marks["n"] = Vector((hr.x, hr.y, 0.0)) + FALL * 0.215  # head down, screen RIGHT: it falls fast, into empty floor (on the left it swept across the other broom and his face)
            marks["f"] = Vector((hl.x, hl.y, 0.0)) - FALL * 0.050  # head up, screen left: the handle stands against his other arm tip
            print("C07 PLANES", round((hr - hl).dot(TOUS), 3), "(> 0: the head-down broom is the nearer one)")
        for br, key, k, head_up, T, FV in ((near, "n", FALL_K, False, T_NEAR, FALL_N), (far, "f", FALL_K / SLOW, True, T_FAR, FALL_F)):
            rest = D(REST_A)
            land = GO + T
            th = min(fall_angle(t - GO, k), rest) - (D(3.0) * bump(t, land, land + 0.22) if t > land else 0.0)
            ax = FV * math.sin(th) + ZUP * math.cos(th)
            base = marks[key].copy()
            base.z = (0.11 if not head_up else 0.03) * smooth(th, D(70), rest)
            put_broom(br, base, ax, head_up)

    def live(t, f):
        cd.lens = 24.0 if t < CUT else 13.0
        camp = S["cam"][0].location
        for A, key, k, r, w, FV in ((arc_n, "n", FALL_K, 0.30, 0.034, FALL_N), (arc_f, "f", FALL_K / SLOW, 1.62, 0.044, FALL_F)):
            if t <= GO or t < CUT or "n" not in marks:
                continue
            th1 = min(fall_angle(t - GO, k), D(REST_A))
            pts = [marks[key] + (FV * math.sin(a) + ZUP * math.cos(a)) * r
                   for a in [D(4) + (th1 - D(4)) * i / 28 for i in range(29)]]
            arc_draw(A, f, pts, camp, w=w, front=0.55)
    S["live"] = live
    return animate(n, state)


# ================================================================ c08: "Up high, it swings a longer arc so it tips slowly."
def clipc08():
    """s16 (0-2.58): behind his shoulder, looking up the tall handle to the straw head against the beam, the jars and
    the window: "Up high, it swings a longer arc" (the head drifts across the ceiling, a long gold arc drawn after it).
    s17 (2.58-4.71): front three-quarter, low; the idea lands with a snap zoom (IDEA) as "so it tips slowly" is said,
    and he slides under the lean without hurry (JOY)."""
    n = N("c08")
    stage_tower("c08", n, fallen=True)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(20, fstop=2.8)
    cd = lens_track()
    brushwork()
    arc = build_arc("FX_arc_top")
    fill_light("LGT_fill8", (0.55, 1.75, 1.25), (0.0, 0.05, 0.50), 430.0, cone=30.0)   # on his back for s16: it was one flat dark crimson shape (final-cut audit); unseen from the front in s17
    CUT = cut_t("c08", 1)
    T_I, T_J = CUT + 0.06, 3.62
    TL = [(0.0, "thinking"), (T_I, "idea"), (T_J, "joy")]
    A0, A1 = W("c08", "it") - 0.35, 2.45

    def lean_x(t):
        return -0.16 + 0.36 * smooth(t, A0, A1) - 0.22 * smooth(t, 3.50, 4.35)

    def sol_x(t):
        return 0.38 * smooth(t, 3.50, 4.35)

    def state(t, f):
        if t < CUT:
            cam((0.12 + 0.03 * smooth(t, 0, CUT), 1.21, 0.46), (0.62, -0.45, 1.28 + 0.06 * smooth(t, 0, CUT)))   # aimed lower than 1.46: the caption sat on the broom's foot and his arm (final-cut audit)
        else:
            cam(lerp3((-0.98, -2.42, 0.48), (-0.88, -2.28, 0.50), smooth(t, CUT, DUR["c08"])), (0.06 + sol_x(t), 0.0, 0.92))
        go = bump(t, 3.45, 4.40)
        front = 1.0 if t >= CUT else 0.0
        act(sol, t, f, TL, blinks=(1.2, 4.45), flicker=0.35, look=(0.45, 0.95 - 0.40 * smooth(t, 3.6, 4.4)), loc=(sol_x(t), 0, 0), yaw=5 - 16 * front,
            lean=4 * go * math.sin(TAU * 4.2 * t), pitch=14 - 6 * smooth(t, 3.6, 4.4), squash=idle(t), arm_l=(4 + 14 * smooth(t, T_J, T_J + 0.3), 0), arm_r=BAL,
            legs=waddle(t, go))
        pose_hat(sol["hat"], flop(t, (T_I, T_J), 9), 0)
        S["h08"] = stand_on_nub(br, sol, lean_axis(lean_x(t), 0.02 * math.sin(TAU * 0.3 * t)), head_up=True)

    def live(t, f):
        cd.lens = 18.0 if t < CUT else lerp(20.0, 24.0, snap(t, T_I, 0.15))
        if t < A0 + 0.1 or t >= CUT or "h08" not in S:
            return
        h0 = S["h08"]
        pts = [h0 + lean_axis(lean_x(A0 + (t - A0) * i / 30), 0.0) * 1.62 for i in range(31)]
        arc_draw(arc, f, pts, S["cam"][0].location, w=0.040, fade=1 - smooth(t, CUT - 0.30, CUT - 0.04), front=0.6)
    S["live"] = live
    return animate(n, state)


# ================================================================ c09: the conclusion; he listens, nods, then is pleased
def clipc09():
    """s18 (0-3.29): eye level, medium close, easing in; the broom stands on his out-held arm. He looks up and listens:
    "A broom balances best with the heavy end on top" (a glance up the broom on "heavy end on top"). s19 (3.29-5.29):
    low, from the floor, looking up the whole broom to its head drifting slowly against the jars and the beam: "because
    a high weight tips slowly". s20 (5.29-8.0): front medium: "so you can catch it." He takes one easy step and is back
    under it. When the line is over, two nods; only then the pleased face (HAPPY), hat tip flopping."""
    n = N("c09")
    stage_tower("c09", n, fallen=True)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(30, fstop=2.4)
    cd = lens_track()
    brushwork()
    C1, C2 = cut_t("c09", 1), cut_t("c09", 2)
    END = W("c09", "end")
    N1 = END + 0.30
    T_H = N1 + 0.72
    TL = [(0.0, "normal"), (T_H, "happy")]
    LN0, LN1 = W("c09", "because") + 0.25, W("c09", "slowly") + 0.45
    ST0, ST1 = W("c09", "so") + 0.20, W("c09", "catch") + 0.30

    def top_x(t):
        return 0.30 * smooth(t, LN0, LN1) - 0.30 * smooth(t, ST0, ST1) + 0.035 * math.sin(TAU * 0.30 * t)

    def sol_x(t):
        return 0.30 * smooth(t, ST0, ST1)

    def axis(t):
        ox = top_x(t)
        return Vector((ox, 0.02 * math.sin(TAU * 0.23 * t), math.sqrt(BROOM_L ** 2 - ox * ox)))

    def state(t, f):
        if t < C1:
            cam(lerp3((0.70, -2.50, 0.72), (0.58, -2.08, 0.70), smooth(t, 0.0, C1)), (0.13, 0.0, 0.70))
        elif t < C2:
            cam(lerp3((-0.50, -1.50, 0.10), (-0.44, -1.40, 0.10), smooth(t, C1, C2)), (0.10, 0.0, 1.02), roll=-3.0)
        else:
            cam(lerp3((0.30, -2.75, 0.84), (0.34, -2.50, 0.82), smooth(t, C2, DUR["c09"])), (0.24 + 0.5 * sol_x(t), 0.0, 0.84))
        top = bump(t, W("c09", "heavy") - 0.1, W("c09", "top") + 0.55)      # "with the heavy end on top": his eyes go up the broom
        watch = smooth(t, LN0, LN0 + 0.3) * (1 - smooth(t, ST1, ST1 + 0.25))  # he watches it lean, slowly
        nod = bump(t, N1, N1 + 0.32) + bump(t, N1 + 0.35, N1 + 0.67)
        go = bump(t, ST0 - 0.03, ST1 + 0.03)
        act(sol, t, f, TL, blinks=(1.4, 4.6, 6.3), flicker=0.35,
            look=(LISTEN[0] * (1 - top) * (1 - watch) + 0.75 * top + 0.85 * watch, LISTEN[1] * (1 - top) * (1 - watch) + 1.0 * top + 0.95 * watch),
            loc=(sol_x(t), 0, 0), yaw=-6 + 8 * top, lean=1.5 * math.sin(TAU * 0.35 * t) + 4 * go * math.sin(TAU * 4.2 * t),
            pitch=6 + 5 * top + 5 * watch - 15 * nod, squash=idle(t) + 0.04 * nod + antic(t, T_H, 0.03, 0.05),
            arm_l=(-40 + 26 * smooth(t, T_H, T_H + 0.3), 0), arm_r=BAL, legs=waddle(t, go))
        pose_hat(sol["hat"], flop(t, (N1 + 0.10, N1 + 0.45, T_H), 16), -10 * nod)
        stand_on_nub(br, sol, axis(t), head_up=True)

    def live(t, f):
        cd.lens = 34.0 if t < C1 else 17.0 if t < C2 else 28.0
    S["live"] = live
    return animate(n, state)


# ================================================================ c10: "Next time you balance one, keep the heavy end up"
SOL10 = (0.0, -0.45, 0.0)


def clipc10():
    """s21: from the window, looking in: Sol faces us in the evening light, the broom standing on his out-held arm,
    the north window and its sky behind him. "Next time you balance one, keep the heavy end up" (0.02): he listens,
    looks up the broom on "heavy end up", and starts to look very pleased with himself. The line runs on into k3."""
    n = N("c10")
    stage_tower("c10", n, fallen=True)
    sol = build_hero(SOL10)
    br = build_broom()
    cam = build_cam(20, fstop=2.4)
    brushwork()
    T_S = W("c10", "up") + 0.10
    TL = [(0.0, "happy"), (0.30, "normal"), (T_S, "content")]

    def state(t, f):
        cam(lerp3((0.42, -2.52, 0.95), (0.38, -2.40, 0.93), smooth(t, 0.0, DUR["c10"])), (0.18, -0.45, 0.80))
        top = bump(t, W("c10", "heavy") - 0.2, W("c10", "up") + 0.35)
        sway = 0.05 * math.sin(TAU * 0.3 * t)
        act(sol, t, f, TL, blinks=(1.5,), flicker=0.35, legs=waddle(t, 0.7 * abs(math.cos(TAU * 0.3 * t)), rate=3.0),
            look=(LISTEN[0] * (1 - top) + 0.7 * top, LISTEN[1] * (1 - top) + 1.0 * top), loc=(sway, -0.45, 0), yaw=-4,
            lean=1.5 * math.sin(TAU * 0.3 * t + 1), pitch=8 + 4 * top + 4 * smooth(t, T_S, T_S + 0.2), squash=idle(t) - 0.02,
            arm_l=(-22 + 30 * smooth(t, T_S, T_S + 0.25), 0), arm_r=BAL)
        pose_hat(sol["hat"], flop(t, (0.30, T_S), 14), 0)
        stand_on_nub(br, sol, lean_axis(0.02 * math.sin(TAU * 0.3 * t), 0.0), head_up=True)
    return animate(n, state)


# ================================================================ k3: GLOW CARD. "...so it stays put."
def clipk3():
    """The third hype beat, the biggest and dumbest: he thinks he has won. Golden card, slow rays, sparkles and hearts
    drifting up. s22: low hero shot. He holds (6 frames), then snaps chin-up into it (SMUG, his own 3D star), flame
    tall and steady, free arm on his hip: "so it stays put." On "put" the broom begins to shiver on his arm."""
    n = N("k3")
    card = stage_card("k3", n, "glow", centre=(0.15, 0.95))
    sol = build_hero()
    br = build_broom()
    cam = build_cam(18, fstop=None)
    cd = lens_track()
    brushwork()
    T_S = 0.25
    PUT = W("c10", "put") - DUR["c10"]                            # "put", on this card's own clock
    TL = [(0.0, "content"), (T_S, "smug")]

    def state(t, f):
        k = smooth(t, 0.0, DUR["k3"])
        cam(lerp3((0.40, -1.52, 0.09), (0.36, -1.38, 0.09), k), (0.05, 0.0, 0.96), roll=-4.0)
        hero = snap(t, T_S, 0.10)
        shiv = smooth(t, PUT - 0.05, PUT + 0.25)
        act(sol, t, f, TL, blinks=(), flicker=0.20, look=(0.0, 0.5), yaw=-6 - 6 * hero, lean=-4 * hero,
            pitch=4 + 12 * hero, squash=idle(t) + antic(t, T_S, 0.08, 0.10) - 0.04 * hero, tip=(0.0, -0.25 * hero),
            arm_l=(-22 - 8 * hero, 30 * hero), arm_r=BAL)
        pose_hat(sol["hat"], flop(t, (T_S,), 24), 0)
        stand_on_nub(br, sol, lean_axis(0.02 * math.sin(TAU * 0.3 * t) + 0.05 * shiv * math.sin(TAU * 11 * t), 0.04 * shiv * math.cos(TAU * 13 * t)), head_up=True)

    def live(t, f):
        cd.lens = lerp(16.0, 18.0, snap(t, T_S, 0.12))
        card(t, f)
    S["live"] = live
    return animate(n, state)


# ================================================================ c11: the broom leaves
YAW11 = 42.0                                                      # he has turned toward the bench side; the broom arm is on the window side of him


def clipc11():
    """s23 (0-0.83): the tower again, from the bench side, wide: Sol three-quarters to us on the left, the north window
    on the right. The broom, shivering in a ring of gold sparkles, lifts straight up off his arm, noses over handle
    first and shoots away to the right and out of the north window, side on to us the whole way (STARTLED, a gold "!").
    s24 (0.83-2.42): a cut to his ring eyes filling the frame, from straight in front of him, with a snap zoom and a
    shake; then a dead hold; then his eyes go slowly up to the voice that said it would stay put. The Narrator says
    nothing. Ends on him.
    (After the draft's audit, 2026-12-01. Swept across in front of him the broom read as "shot off sideways" and seemed
    to pass through his hat; flown at the lens, or straight away from it, it was an end-on ring. The close-up looked
    down on him, with a foot under his chin, and kept re-aiming during the hold.)"""
    n = N("c11")
    stage_tower("c11", n, fallen=True, sweeper=False)             # the tiny sweeper stood right behind him here: its hat and little broom read as a second broom in his hand (final-cut audit)
    sol = build_hero(SOL10)
    br = build_broom()
    for o in br["root"].children_recursive:                       # in flight it passes between the low sun and the room: no shadow sweeping over him
        if o.type == 'MESH':
            o.visible_shadow = False
    cam = build_cam(16, fstop=2.8)
    cd = lens_track()
    brushwork()
    sp = build_sparkles(12)
    CUT = cut_t("c11", 1)
    GO = 0.08
    T_ST = 0.30
    TL = [(0.0, "smug"), (T_ST, "startled"), (CUT + 0.02, "surprised")]
    P0, TG0 = (2.30, -1.45, 0.98), (-0.10, 0.50, 1.18)
    FACE = Vector((math.sin(D(YAW11)), -math.cos(D(YAW11)), 0.0))   # the way he faces
    rnd = random.Random(11)
    ring = [(rnd.uniform(0, TAU), rnd.uniform(0.20, 0.42), rnd.uniform(0.3, 1.9), rnd.uniform(0.05, 0.11), rnd.uniform(0, 0.20)) for _ in sp]
    keep = {}

    def fly(t):
        """The broom once it has let go of him: (bare tip, the way it points)."""
        h0 = keep["h0"]
        if t > GO + 0.74:
            return Vector((0.0, 60.0, -40.0)), ZUP                # gone: parked out of sight
        path_ = [h0, h0 + Vector((0.0, 0.0, 0.42)), h0 + Vector((0.0, 0.55, 1.40)), Vector((0.25, 1.90, 2.30)), Vector((0.10, 3.40, 2.35)), Vector((-1.0, 9.0, 3.2)), Vector((-3.0, 22.0, 6.0))]   # higher than before: the straw crossed the point of his hat (final-cut audit)
        e = 0.26 * smooth(t, GO, GO + 0.24) + 0.74 * max((t - GO - 0.18) / 0.54, 0.0) ** 1.6   # up, a breath, then gone
        e = min(e, 1.0)
        tip = Vector(cr([tuple(q) for q in path_], e))
        ahead = Vector(cr([tuple(q) for q in path_], min(e + 0.03, 1.0))) - tip
        nose = smooth(e, 0.24, 0.44)                              # it tips over to fly handle first only once it is past him and above his hat: the trailing straw never crosses his face
        ax = (ZUP * (1 - nose) - (ahead.normalized() if ahead.length > 1e-5 else ZUP) * nose).normalized()
        return tip, ax

    def state(t, f):
        gone = smooth(t, GO, GO + 0.2)
        stare = smooth(t, 1.62, 1.90)                             # ...then up at the voice that said it would stay put
        after = 1.0 if t >= CUT else 0.0
        act(sol, t, f, TL, blinks=(1.50,), flicker=0.35 + 0.6 * bump(t, T_ST, T_ST + 0.5),
            look=(lerp(0.20, lerp(0.85, 0.30, after), gone) * (1 - stare) + LISTEN[0] * stare, lerp(0.55, 0.80, gone) * (1 - stare) + (LISTEN[1] + 0.3) * stare),
            loc=(0, -0.45, 0), yaw=YAW11, lean=-5 * smooth(t, T_ST, T_ST + 0.2),
            pitch=12 - 4 * smooth(t, T_ST, T_ST + 0.2), squash=(idle(t) if t < CUT else 0.0) - 0.10 * bump(t, T_ST, T_ST + 0.22) - 0.03 * smooth(t, T_ST, T_ST + 0.2),
            arm_l=(8 - 30 * smooth(t, T_ST, T_ST + 0.2), 30 * (1 - smooth(t, T_ST, T_ST + 0.2))), arm_r=BAL)
        pose_hat(sol["hat"], flop(t, (T_ST, CUT + 0.02), 30), 0)
        if t < CUT:
            cam(P0, TG0)
        else:
            if "em" not in keep:                                  # aimed once, at the cut, and then left alone: the hold really holds
                keep["em"] = eye_mid(sol)
            em = keep["em"]
            sx, sz, rl = shake(t, CUT, 1.3, 0.26)
            c = em + FACE * 1.25                                  # close: further back the lens sat behind the open casement of the south window
            cam((c.x, c.y, em.z + 0.02), (em.x + sx * FACE.y * -1, em.y + sx * FACE.x, em.z + 0.10 + sz), roll=rl)
        if t < GO:
            keep["h0"] = stand_on_nub(br, sol, lean_axis(0.05 * math.sin(TAU * 11 * t), 0.04 * math.cos(TAU * 13 * t)), head_up=True, lift=0.05 * smooth(t, GO - 0.1, GO))
        else:
            no_nub_shade(sol)

    def live(t, f):
        cd.lens = 16.0 if t < CUT else lerp(62.0, 86.0, snap(t, CUT, 0.125))
        camp = S["cam"][0].location
        if t >= GO and "h0" in keep:
            tip, ax = fly(t)
            put_broom(br, tip, ax, head_up=True)
            centre = tip + ax * 1.1
        elif "h0" in keep:
            centre = keep["h0"] + Vector((0, 0, 1.55))
        else:
            centre = Vector((0.4, -0.2, 1.95))
        for o, (a, r, ph, sz, dly) in zip(sp, ring):
            u = (t + 0.30 - dly) / 0.75
            if u <= 0 or u >= 1 or t > GO + 0.50:
                o.scale = (0, 0, 0)
                continue
            o.location = centre + Vector((math.cos(a + ph * u), 0, math.sin(a + ph * u))) * (r * (0.6 + 0.9 * u))
            k = sz * math.sin(math.pi * u) ** 0.7
            o.scale = (k, k, k)
            face_cam(o, camp)
    S["live"] = live
    return animate(n, state)
