"""The film "Why does a wet patch look darker on a gray shirt?" (script V12, ../script.txt), shots 03 to 16, in the
upgraded street look (street3.py). exec()'d after rig.py and base.py; it brings in clips_short3.py, whose five shots
(s1..s5) are the film's opening, and ../film_plan.py, which holds every shot's length and where each line starts.

Render:  SOL_EYES=working CLIPS=clips_film.py Blender -b --factory-startup --python render_clip.py -- f03 <out.mp4>

Street shots (Sol acts, the Narrator talks to him): f03 f04 f06 f08 f09a f09b f11 f13 f14 f15 f16.
Close-ups without Sol (light drawn as golden rays): f05 the clear block, f07 the crushed heap, f10 the cloth dry then
wet, f12 deep in the wet cloth. Never two close-ups in a row.
Where this differs from the script, and why:
  - Sol never lifts the shirt over his head (Elaine on the short: "hold the shirt by his side not up over his head"):
    in f15 he holds it out to the sun at his side.
  - f06: Sol's eyes are lower than the table top, so he stretches tall on planted feet to peer through the block.
  - f16 is filmed from down the kerb with the sun moved round to his face (a reverse angle): he faces up the street so
    the hand that holds the shirt is the one over the gutter.
Sol on twos; cameras, rays and water on ones. No words in the picture. No outlines.
"""
exec(compile(open(os.path.join(RIG_DIR, "clips_short3.py")).read(), "clips_short3.py", "exec"), globals())
exec(compile(open(os.path.join(RIG_DIR, "..", "film_plan.py")).read(), "film_plan.py", "exec"), globals())

globals()["TABLE"] = (-0.80, -0.70)             # where _short() stands the little table (needed here for the ice's place)
LISTEN = (0.12, 0.50)                           # where he looks when the Narrator speaks: up, to the voice above the lens


def crowd2(folk, tf, f, walk=False, away=()):
    """The street's life through the film (time tf from the film's start): the walkers come round again and again,
    the pairs at the cafe tables talk. The walkers are kept OUT of the film's own shots by default (audit, 2026-11-29: they
    kept arriving right behind the shirt, the ice or Sol's head, side-on and faceless); walk=True lets them through."""
    for nm, y, v, yaw, off in (("w1", 0.60, 0.62, 52, 3.0), ("w2", 1.05, -0.55, -52, 9.5), ("w3", 0.36, -0.70, -50, 6.0), ("w4", 1.35, 0.50, 54, 12.5)):
        x = -7.5 + ((abs(v) * tf + off) % 15.0)
        x = -x if v < 0 else x
        pose_folk(folk[nm], tf, loc=(x if walk else 30.0, y, 0), yaw=yaw, bob=1.0, blink_at_=(3.7 * math.floor(tf / 3.7) + 1.0 + 0.1 * off,), f=f)
    for nm, base, ph in (("s1", 40, 0.0), ("s2", -40, 1.7), ("s3", 40, 0.9), ("s4", -40, 2.6)):
        talk = math.sin(TAU * 0.6 * tf + ph)
        pose_folk(folk[nm], tf, yaw=base + 6 * talk, lean=4.0 * talk if base > 0 else -4.0 * talk, bob=0.25,
                  blink_at_=(4.1 * math.floor(tf / 4.1) + 1.5 + 0.3 * ph,), f=f, **({"loc": (30.0, 6.0, 0)} if nm in away else {}))


def _film(name, key, sol_x=SX, pools=None):
    n = sec(DUR[key])
    sol, sh, folk = _short(name, n, sol_x=sol_x, pools=pools)
    build_wet_ground().default_value = 1.0                      # the splash's fan is still on the bricks
    return n, sol, sh, folk


def _macro_light(focus):
    for o in S["sc"].objects:
        if o.name.startswith("LGT_key"):
            o.data.energy, o.data.angle, o.data.color = 12.0, D(2.0), (1.0, 0.78, 0.50)
    sky_world((0.16, 0.12, 0.34), horizon=(0.40, 0.25, 0.46), light=(0.50, 0.50, 0.50))
    S["focus"] = empty("RIG_focus", focus)


ICE_BLOCK = (TABLE[0] - 0.105, TABLE[1] - 0.02, TABLE_H + 0.018 + 0.075)      # the clear block and the crushed heap on the tray
ICE_HEAP = (TABLE[0] + 0.105, TABLE[1] - 0.01, TABLE_H + 0.018 + 0.06)


# ================================================================ f03: the shake, "Are you finished?", "Relax, Sol"
def clipf03():
    """Eyes squeezed shut, he shakes the shirt furiously (0.2-2.3); stops and peers at the patch, unchanged (CONFUSED).
    "Are you finished?" (3.7): he looks up, blushes (BASHFUL), one small nod. "Relax, Sol, it's not a stain, it's clear
    water." (6.3): he listens, then puzzles (CONFUSED), the shirt swinging a little forward."""
    n, sol, sh, folk = _film("film_03", "f03")
    cam = build_cam(26, fstop=2.0)
    brushwork()
    # from his other side and higher than s5 (which ends low, to his right): film v2 cut between two near-identical framings
    P0, T0 = (-0.30, -3.80, 0.86), (0.60, -1.35, 0.42)
    fg_branch("f03", P0, T0, 26, corner=1, d=0.9, seed=21, reach=0.44, top=0.70)
    build_beams(P0)
    TL = [(0.0, "squeeze"), (2.55, "confused"), (4.80, "bashful"), (6.45, "normal"), (10.45, "confused")]

    def state(t, f):
        cam(lerp3(P0, (-0.22, -3.60, 0.82), smooth(t, 0.0, 11.4)), T0)
        crowd2(folk, START["f03"] + t, f, away=("s3", "s4"))        # from here the pair at the right-hand table sat against his head
        k = smooth(t, 0.15, 0.40) * (1 - smooth(t, 2.10, 2.40))
        w = math.sin(TAU * 5.5 * t)
        peer = smooth(t, 2.45, 2.85) * (1 - smooth(t, 3.75, 4.05))
        up = smooth(t, 3.80, 4.10)
        nod = bump(t, 5.00, 5.50)
        puz = smooth(t, 10.40, 10.70)
        act(sol, t, f, TL, wet=0.10, blinks=(7.7, 9.3),
            look=(0.75 * peer + LISTEN[0] * up, -0.35 * peer + LISTEN[1] * up),
            yaw=-6 + 12 * peer, lean=5 * k * w + 3 * peer, pitch=5 * up - 14 * nod + 2 * puz,
            squash=0.02 * k * math.sin(TAU * 11 * t) + 0.04 * nod + antic(t, 2.55, 0.04, 0.04) + idle(t) * (1 - k),
            flicker=1.0 + 0.8 * k, arm_l=(-40 + 10 * k, 0),
            arm_r=hold(t, 10 * k + 16 * k * w + 6 * puz, 8 * k * math.sin(TAU * 5.5 * t + 1.0) + 10 * puz))
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.5 * t) + 0.9 * k * w + 0.25 * wobble(t, 2.35, freq=8, decay=2.5),
                   toward=0.06 + 0.5 * k * math.sin(TAU * 5.5 * t + 1.2) + 0.25 * puz, tilt=10 * k * w)
    return animate(n, state)


# ================================================================ f04: the block and the heap
def clipf04():
    """"Look at this, Sol. A block of ice is clear. Crush it, and it turns white. Same ice. Why?" He stands by the little
    table at screen left, turns to it (THINKING), points at the clear block, looks across to the white heap and back,
    then up at the Narrator, puzzled (CONFUSED)."""
    n, sol, sh, folk = _film("film_04", "f04", sol_x=-0.08, pools=((-0.08, -0.95, 0.45, 1.0),))
    cam = build_cam(24, fstop=2.8)
    brushwork()
    P0, T0 = (-0.20, -3.05, 0.64), (-0.20, -0.85, 0.42)            # wide enough for the table, all of Sol, his marks and the shirt
    build_beams(P0)
    TL = [(0.0, "normal"), (1.3, "thinking"), (6.5, "confused")]

    def state(t, f):
        cam(lerp3(P0, (-0.21, -2.92, 0.62), smooth(t, 0.0, 8.9)), T0)
        crowd2(folk, START["f04"] + t, f, away=("s1", "s2"))        # the pair at the far table sat right behind the ice
        turn = smooth(t, 0.5, 1.0) * (1 - smooth(t, 7.2, 7.6))
        heap = smooth(t, 4.1, 4.5) * (1 - smooth(t, 5.6, 6.0))     # from the block to the heap, and back
        point = bump(t, 2.0, 3.6)
        ask = smooth(t, 7.2, 7.6)                                  # "Why?": up to the Narrator
        act(sol, t, f, TL, wet=0.0, blinks=(3.7, 6.9), loc=(-0.08, -0.95, 0),
            look=(-0.80 * turn + 0.25 * heap + LISTEN[0] * ask, -0.15 * turn - 0.05 * heap + LISTEN[1] * ask),
            yaw=6 - 30 * turn + 8 * heap, lean=-2 * turn + 2 * heap + 2.0 * math.sin(TAU * 0.4 * t), pitch=2 - 3 * turn + 5 * ask,
            squash=idle(t) + antic(t, 1.3, 0.03, 0.03) + antic(t, 7.3, 0.03, 0.03), arm_l=(-40 + 46 * point, 10 * point), arm_r=hold(t, 0))
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.5 * t), toward=0.06)
    return animate(n, state)


# ================================================================ f05: close on the clear block
def clipf05():
    """"Here's the trick. Light slows down when it enters ice. And whenever light changes speed, a little of it bounces
    back." The clear block. Three golden rays cross the air, crawl through the ice and speed up again beyond it (from
    0.8); pulses keep running along them so the slowing is always on show. Then (5.2) a branch springs back off the
    front face from each."""
    n = sec(DUR["f05"])
    stage_ice("film_05", n)
    _macro_light((0, 0, 1.0))
    blk = clear_ice(build_ice_block((0, 0, 1.0), 2.0))
    contact_shadow("FX_contact_block", blk, 1.75, 1.75, 0.55).location = (0, 0, 0.012)
    cam = build_cam(40, fstop=None)
    brushwork(near=0.9, far=1.6, size=5.0, hero_soft=1.4)
    specs = []
    BOUNCE = 7.2
    for i, z in enumerate((0.55, 1.00, 1.45)):
        path = [(-6.4, -0.2, z), (-1.0, -0.2, z), (1.0, -0.2, z), (6.4, -0.2, z)]
        specs.append(ray(path, 0.8 + 0.22 * i, (3.6, 1.0, 3.6), 0.11, 0, True, 9.3))
        for j in range(5):                                        # beads of light: quick in air, slow in the ice
            specs.append(ray(path, 2.6 + 1.25 * j + 0.2 * i, (3.6, 1.0, 3.6), 0.10, 3, False, 9.3, head=False, trail=0.22))
        back = [(-1.0, -0.2, z), (-2.35, -0.2, z + 0.90)]          # "a little of it bounces back" (said 7.3-8.8): short, so its head stays in frame
        specs.append(ray(back, BOUNCE + 0.25 * i, 1.3, 0.075, 4, True, 9.3))
    R = build_rays(specs)                                        # in the world: the rays are seen THROUGH the clear block
    S["live"] = lambda t, f: rays(R, t, f, cam_at())

    def state(t, f):
        k = smooth(t, 0.0, 9.8)
        cam((2.2 - 0.6 * k, -7.8 + 1.0 * k, 3.3), (0.0, 0.0, 0.55))
    return animate(n, state)


# ================================================================ f06: through the block
def clipf06():
    """"A block has just two faces, so most of the light sails right through." Low over the table, looking THROUGH the
    clear block at Sol, who has come round behind the table and stepped up on the low crate there to peer through it at
    us: his navy eyes are seen through the ice. Three golden rays sail straight through the block (from 2.2)."""
    bx, by, bz = ICE_BLOCK
    n, sol, sh, folk = _film("film_06", "f06", sol_x=TABLE[0], pools=((TABLE[0], TABLE[1] + 0.62, 0.60, 0.9),))
    for o in S["sc"].objects:                                     # the block squarely to the lens, and its middle quite clear: seen through
        if o.name.split(".")[0] == "PRP_ice_block":               # a slanting side face his navy eye went grey (audit of film v2)
            o.rotation_euler = (0, 0, 0)
            nt = o.data.materials[0].node_tree
            for nd in nt.nodes:
                if nd.type == 'MAP_RANGE':
                    nd.inputs["To Min"].default_value = 0.0
                if nd.type == 'MATH' and nd.operation == 'POWER':
                    nd.inputs[1].default_value = 3.0
    cam = build_cam(35, fstop=8.0)
    brushwork()
    TL = [(0.0, "normal")]
    specs = []
    for i, z in enumerate((bz - 0.058, bz - 0.036, bz - 0.014)):  # under his eyes: a ray through them struck them out
        # in from the left, through the block, and on out toward us in FRONT of the heap, sinking: film v2 sent them
        # level, straight into the heap and across the cream of his face
        a, d = (bx - 0.55, by - 0.10, z + 0.030), (bx + 0.50, by - 0.30, z - 0.050)
        specs.append(ray([a, (bx - 0.085, by - 0.04, z), (bx + 0.085, by - 0.05, z - 0.006), d], 1.9 + 0.28 * i, (0.80, 0.30, 0.80), 0.007, 0, True, 5.9))
    R = build_rays(specs)
    S["live"] = lambda t, f: rays(R, t, f, cam_at())

    def state(t, f):
        k = smooth(t, 0.0, 6.3)
        cam((bx + 0.03 + 0.03 * k, by - 0.58 + 0.04 * k, 0.47), (bx + 0.055, by + 0.40, 0.44))
        crowd2(folk, START["f06"] + t, f, walk=False)
        act(sol, t, f, TL, wet=0.0, blinks=(1.6, 4.4), look=(0.0, -0.05), loc=(TABLE[0] + 0.02, TABLE[1] + 0.62, CRATE_H),
            yaw=0, lean=3.0 * math.sin(TAU * 0.35 * t), pitch=-5, squash=-0.04 + 0.012 * math.sin(TAU * 0.8 * t),
            arm_l=(-40, 0), arm_r=hold(t, -6))
        pose_shirt(sh, f, wet=1.0, swing=0.04 * math.sin(TAU * 0.5 * t), toward=0.05)
    return animate(n, state)


# ================================================================ f07: close on the crushed heap
def clipf07():
    """"Crushed ice has thousands of tiny faces. Light bounces off every one, in every direction." The heap of chips.
    Three rays, one after another (1.0, 3.3, 5.2), each a different gold: in from the upper left, knocked from chip to
    chip three times, and out its own way (up, toward us, off to the right)."""
    n = sec(DUR["f07"])
    stage_ice("film_07", n)
    _macro_light((0, 0, 0.8))
    chips = build_ice_heap((0, 0, 0), n=64, seed=9, width=1.9, height=1.5)
    cam = build_cam(40, fstop=None)
    brushwork(near=0.9, far=1.6, size=5.0, hero_soft=1.4)
    front = sorted([c for c, s_ in chips if c[1] < 0.3 and c[2] > 0.35], key=lambda c: c[0])
    pick = lambda u: front[min(int(u * len(front)), len(front) - 1)]
    plans = [((-4.6, -0.7, 4.9), (0.12, 0.45, 0.22), (-2.2, -1.2, 5.4), 0.25, 0),
             ((-5.0, -0.7, 3.6), (0.30, 0.62, 0.50), (1.0, -3.6, 3.4), 2.6, 1),
             ((-4.2, -0.7, 5.6), (0.55, 0.38, 0.85), (5.0, -1.0, 3.0), 4.9, 4)]
    specs = []
    for a_, hops, out, t0, tone in plans:
        path = [a_] + [(pick(u)[0], pick(u)[1] - 0.30, pick(u)[2] + 0.05) for u in hops] + [out]
        specs.append(ray(path, t0, 4.2, 0.13, tone, True, 8.0))
        specs.append(ray(path, t0 + 2.2, 4.2, 0.11, 3, False, 8.0, head=False, trail=0.2))
    R = build_rays(specs, front=0.6)
    S["live"] = lambda t, f: rays(R, t, f, cam_at())

    def state(t, f):
        k = smooth(t, 0.0, 8.4)
        cam((0.9 - 0.5 * k, -6.0 + 0.8 * k, 4.2 - 0.3 * k), (0.0, 0.0, 0.05))
    return animate(n, state)


# ================================================================ f08: white is light coming back
def clipf08():
    """"That's called scattering. And all that light coming back out is what you see as white." Sol beside the table,
    shirt and all in frame (HAPPY, then AMAZED at 2.9): golden rays stream off the white heap toward us; he looks from
    the heap up to the Narrator and back."""
    hx, hy, hz = ICE_HEAP
    n, sol, sh, folk = _film("film_08", "f08", sol_x=-0.06, pools=((-0.06, -0.80, 0.45, 1.0),))
    cam = build_cam(24, fstop=2.8)
    brushwork()
    P0, T0 = (-0.27, -3.25, 0.64), (-0.27, -0.80, 0.44)            # the table a little in from the frame's edge
    # open eyes on the heap from the first frame, then sparkle eyes: no marks (film v2's AMAZED threw two yellow
    # chevrons, one on his flame tip, that read as arrows among the rays)
    TL = [(0.0, "normal"), (2.9, "sparkle"), (5.4, "normal")]
    rnd = random.Random(7)
    specs = []
    for i in range(7):
        a_ = lerp(-1.15, 0.55, i / 6.0) + rnd.uniform(-0.08, 0.08)                 # fanning up and to screen left, clear of Sol
        d = Vector((math.sin(a_) * 0.55, -0.62, 0.34 + 0.30 * math.cos(a_ * 1.3) + rnd.uniform(-0.05, 0.05))).normalized()
        o = Vector((hx + 0.05 * math.sin(a_), hy - 0.05, hz + 0.05))
        pth = [o, o + d * rnd.uniform(0.62, 0.84)]
        t0 = 0.9 + 0.16 * ((i * 3) % 7)                           # from "That's called scattering" on (film v2: nothing for 2.9 s)
        specs.append(ray(pth, t0, 0.80, 0.021, 0 if i % 3 else 3, True, 6.9))
        for j in range(2):                                        # and it keeps coming
            specs.append(ray(pth, t0 + 1.9 + 1.5 * j, 0.80, 0.019, 3 if i % 3 else 0, False, 6.9, head=False, trail=0.22))
    R = build_rays(specs)
    S["live"] = lambda t, f: rays(R, t, f, cam_at())

    def state(t, f):
        cam(lerp3(P0, (-0.28, -3.10, 0.62), smooth(t, 0.0, 7.3)), T0)
        crowd2(folk, START["f08"] + t, f, away=("s1", "s2"))        # the pair at the far table sat right behind the clear block
        wow = smooth(t, 2.85, 3.1)
        up = smooth(t, 5.3, 5.7)                                   # up to the Narrator on "what you see as white"
        act(sol, t, f, TL, wet=0.0, blinks=(1.5, 6.4), look=(-0.75 * (1 - up) + LISTEN[0] * up, -0.18 * (1 - up) + LISTEN[1] * up),
            loc=(-0.06, -0.78, 0), yaw=-30 + 34 * up, lean=-3 - 2 * wow + 5 * up + 1.5 * math.sin(TAU * 0.45 * t), pitch=2 + 3 * wow + 3 * up,
            squash=idle(t) - 0.04 * wow + antic(t, 5.4, 0.03, 0.03), flicker=1.0 + 0.5 * wow, arm_l=(-40 + 30 * wow * (1 - up), 0), arm_r=hold(t, 0))
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.5 * t), toward=0.06)
    return animate(n, state)


# ================================================================ f09a: the idea
def clipf09a():
    """"Your dry shirt is like the crushed ice, Sol." Between the table (screen left) and his shirt (screen right): the
    penny drops (IDEA, 1.4); he looks from the heap across to the shirt."""
    n, sol, sh, folk = _film("film_09a", "f09a", sol_x=0.05)
    cam = build_cam(50, fstop=2.8)
    brushwork()
    # close on Sol: film v2 had the same wide as f08 a third bigger, which read as a jump cut
    P0, T0 = (0.40, -4.10, 0.66), (0.10, -1.30, 0.50)
    build_beams(P0)
    TL = [(0.0, "normal"), (1.4, "idea"), (3.0, "normal")]         # the bulb, then plain eyes on the shirt (it overstayed in v2)

    def state(t, f):
        S["step"] = 3 if 1.4 <= t < 1.9 else 2
        cam(lerp3(P0, (0.38, -3.90, 0.65), smooth(t, 0.0, 4.6)), T0)
        crowd2(folk, START["f09a"] + t, f)
        over = smooth(t, 2.3, 2.6)                                # from the heap to the shirt
        act(sol, t, f, TL, wet=0.0, blinks=(0.7,), look=(-0.75 + 1.55 * over, -0.15 - 0.10 * over),
            yaw=-14 + 30 * over, lean=-2 + 5 * over, pitch=3, squash=idle(t) + antic(t, 1.4, 0.05, 0.07) - 0.03 * smooth(t, 1.4, 1.6),
            flicker=1.0 + 0.6 * smooth(t, 1.4, 1.6), arm_l=(-40 + 50 * bump(t, 1.4, 2.6), 0), arm_r=hold(t, 6 * over))
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.5 * t) + 0.10 * over, toward=0.06)
    return animate(n, state)


def _cloth_rays(sh, spots, t0, t_out, cam_pos, out=0.42, w=0.010, seed=3, fan=6, tone=0, sun=True, again=()):
    """Sunlight on the cloth: for each spot (x, z on the shirt), a ray comes down the sun's own direction onto it and a
    fan of rays leaves it toward the lens. Returns ray specs."""
    rnd = random.Random(seed)
    L = sun_vec()
    cam_pos = Vector(cam_pos)
    specs = []
    for i, (x, z) in enumerate(spots):
        P = Vector(shirt_point(sh, x=x, z=z, y=-0.02))
        ta = t0 + 0.30 * i
        if sun:
            specs.append(ray([P + L * 0.75, P], ta, 1.5, w, 3, True, t_out, head=True))
            for g in again:
                specs.append(ray([P + L * 0.75, P], ta + g, 1.5, w * 0.9, 0, False, t_out, head=False, trail=0.2))
            ta += 0.5
        back = (cam_pos - P).normalized()
        side = back.cross(ZUP).normalized()
        for j in range(fan):
            a = lerp(-1.0, 1.0, j / max(fan - 1, 1)) + rnd.uniform(-0.1, 0.1)
            d = back + side * math.sin(a) * 0.9 + ZUP * (0.25 + 0.5 * math.cos(a * 1.4))
            d.x = abs(d.x) * 0.9 + 0.12                              # away from Sol: a ray ending on his body read as a scratch
            d.normalize()
            pth = [P, P + d * out * rnd.uniform(0.8, 1.1)]
            specs.append(ray(pth, ta + 0.07 * j, 0.9, w, tone, True, t_out))
            for g in again:                                       # beads keep running out along it: the fan never sits frozen
                specs.append(ray(pth, ta + g + 0.5 + 0.07 * j, 0.9, w * 0.9, 3, False, t_out, head=False, trail=0.2))
    return specs


# ================================================================ f09b: the dry cloth scatters
def clipf09b():
    """"Thin cotton fibers with air in between scatter the sunlight, so the gray looks pale." Closer on the dry top of
    the shirt, Sol still beside it (HAPPY). Sunlight comes down onto the dry gray (from 1.6) and sprays back off it."""
    n, sol, sh, folk = _film("film_09b", "f09b", sol_x=0.05)
    cam = build_cam(28, fstop=2.8)
    brushwork()
    P0, T0 = (1.02, -3.30, 0.52), (0.31, -1.42, 0.40)              # all of Sol in (v2 cut him at the left edge)
    S["focus"] = sh["root"]
    cam_ = S["sc"].camera
    cam_.data.dof.focus_object = sh["root"]
    TL = [(0.0, "normal")]                                        # open eyes on the shirt (one closed arc at the frame's edge read as a mouth)
    R = {}

    def live(t, f):
        if "r" not in R:
            R["r"] = build_rays(_cloth_rays(sh, [(-0.07, -0.095), (0.10, -0.105)], 1.3, 6.9, P0, out=0.46, fan=5, w=0.019, again=(1.6, 3.2)))
        rays(R["r"], t, f, cam_at())
    S["live"] = live

    def state(t, f):
        cam(lerp3(P0, (0.98, -3.16, 0.50), smooth(t, 0.0, 7.4)), T0)
        crowd2(folk, START["f09b"] + t, f)
        act(sol, t, f, TL, wet=0.0, blinks=(1.0, 4.9), look=(0.75, -0.15), yaw=14, lean=3 + 1.5 * math.sin(TAU * 0.4 * t), pitch=2,
            squash=idle(t), arm_l=(-40, 0), arm_r=hold(t, 4))
        pose_shirt(sh, f, wet=1.0, swing=0.0, toward=0.05)
    return animate(n, state)


# ================================================================ f10: the cloth, dry then wet
def _wet_look(floor=True):
    """The water in the cloth close-ups: clear and DARK (the film's point is that wet cloth looks darker; rig.py's pale
    water made it look paler, like frosted glass). Also a floor of cloth so no backdrop shows at the frame's corners."""
    w = S["sc"].objects["PRP_water"]
    m = bpy.data.materials.new("M3_water3")
    m.use_nodes = True
    nt = m.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = _lin((0.07, 0.14, 0.30))
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    mx.inputs[0].default_value = 0.46
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    m.surface_render_method = 'BLENDED'
    w.data.materials.clear()
    w.data.materials.append(m)
    if floor:
        box("ENV_cloth_floor3", "fiber_d", (0, -12.0, -5.9), (80, 40, 0.2))
    return w


def clipf10():
    """"Now add water. Light moves through water almost as fast as through cotton. So hardly any of it bounces back."
    Thick gray yarns. Dry: three rays strike the yarns and spring back (0.1-1.4). HARD CUT on "water" (1.40): the
    same yarns, the same camera, every gap full of clear dark water; rays now glide straight down in and on out of
    sight (from 1.5). One small branch comes back (5.9): hardly any."""
    n = sec(DUR["f10"])
    stage_weave("film_10", n, wet=True)
    _macro_light((0, 1.0, 0.0))
    water = _wet_look()
    full = tuple(water.scale)
    track(water, "scale")
    cam = build_cam(40, fstop=None)
    brushwork(near=0.9, far=1.6, size=5.0, hero_soft=1.4)
    CUT = 1.40                                                    # on the word "water" (1.32-1.82)
    specs = []
    for i, x0 in enumerate((-1.75, -0.25, 1.25)):               # dry: down onto a yarn's back, and away again
        specs.append(ray([(x0 - 1.7, 1.0, 2.6), (x0, 1.0, 0.20), (x0 + 1.3, 1.0, 2.4)], 0.10 + 0.14 * i, 6.5, 0.085, 0, True, CUT))
    for i, x0 in enumerate((-1.5, 0.0, 1.5)):                   # wet: in through the water and on down between the yarns
        path = [(x0 - 1.7, 1.0, 2.6), (x0 - 0.30, 1.0, WTOP), (x0 + 0.75, 1.0, -3.4)]
        specs.append(ray(path, 1.50 + 0.25 * i, (5.0, 3.0), 0.085, 0, True, 8.9))
        specs.append(ray(path, 4.6 + 0.30 * i, (5.0, 3.0), 0.075, 3, False, 8.9, head=False, trail=0.2))
        specs.append(ray(path, 7.0 + 0.30 * i, (5.0, 3.0), 0.075, 3, False, 8.9, head=False, trail=0.2))
    specs.append(ray([(-0.30, 1.0, WTOP), (0.55, 1.0, 1.75)], 5.9, 1.6, 0.05, 3, True, 8.9))          # hardly any comes back
    R = build_rays(specs, front=0.6)                             # over the yarn: v2's wet rays slid behind it and seemed to stop at the top

    def live(t, f):
        water.scale = full if t >= CUT - 1e-6 else (0, 0, 0)
        rays(R, t, f, cam_at())
    S["live"] = live

    def state(t, f):
        k = smooth(t, 2.0, 9.3)
        cam((1.3 - 0.3 * k, -4.6 + 0.3 * k, 3.3), (0.0, 0.9, -0.75))
    return animate(n, state)


# ================================================================ f11: where does the light go?
def clipf11():
    """"The wet fibers are like the clear block now, not the crushed ice. So where does the light go?" He looks at the
    clear block (SURPRISED, 1.2), then straight across to the dark wet patch (3.0), and leans toward it (THINKING, 5.0)."""
    n, sol, sh, folk = _film("film_11", "f11", sol_x=0.05)
    cam = build_cam(24, fstop=2.2)
    brushwork()
    P0, T0 = (-0.02, -3.60, 0.62), (-0.05, -1.30, 0.44)            # the clear block and the heap are IN the shot (v2 had them off the left edge)
    fg_branch("f11", P0, T0, 24, corner=1, d=0.95, seed=25, reach=0.42, top=0.72)
    build_beams(P0)
    TL = [(0.0, "normal"), (5.0, "thinking")]                      # plain eyes to the block (v2: a third ring-eyed surprise in 27 s)

    def state(t, f):
        cam(lerp3(P0, (-0.02, -3.50, 0.61), smooth(t, 0.0, 7.7)), T0)
        crowd2(folk, START["f11"] + t, f, away=("s1", "s2"))
        blk = smooth(t, 0.9, 1.2)
        over = smooth(t, 2.95, 3.2)
        lean_ = smooth(t, 4.9, 5.4)
        act(sol, t, f, TL, wet=0.0, look=(-0.75 * blk + 1.55 * over, -0.15 * blk - 0.15 * over),
            yaw=-14 * blk + 30 * over + 6 * lean_, lean=-2 * blk + 5 * over + 6 * lean_, pitch=3 - 4 * lean_,
            squash=idle(t) + antic(t, 1.2, 0.04, 0.05) + 0.03 * lean_, arm_l=(-40, 0), arm_r=hold(t, 4 * over))
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.5 * t), toward=0.06 + 0.05 * lean_)
    return animate(n, state)


# ================================================================ f12: deep in the wet cloth
def clipf12():
    """"Deeper. Past more and more gray dye. And the dye soaks up a little light on every pass. That's called
    absorbing." Side-on to the cut ends of the yarns, water in every gap, high in the frame. Rays sink between the dyed
    fibers, knocking from one to the next, each pass thinner and dimmer: gold, amber, bronze, gone."""
    n = sec(DUR["f12"])
    C["fiber_d"] = (0.37, 0.38, 0.47)                             # the deeper cloth is darker: more dye between it and us (and the dim last ray shows on it)
    stage_weave("film_12", n, wet=True)
    _macro_light((0, 0.0, -0.4))
    _wet_look()
    cam = build_cam(40, fstop=None)
    brushwork(near=0.9, far=1.6, size=5.0, hero_soft=1.4)
    specs = []
    Y = -0.06                                                     # just in front of the cut ends, so nothing hides the rays
    for i, x0 in enumerate((-0.25, -1.25, 0.75)):                # three gaps, all inside the frame (v2: one ray off-screen, one on the edge)
        path = [(x0 - 1.1, Y, 2.3), (x0 - 0.45, Y, WTOP), (x0, Y, 0.0), (x0, Y, -0.86 + WR), (x0 + 0.26, Y, -WR * 0.9),
                (x0 + 0.25, Y, -0.86), (x0 + 0.36, Y, -2.35)]
        # the first sets off with "Deeper." (0.5); each pass thinner and dimmer, the last still thick enough to see
        rs, _ = chain(path, 0.25 + 2.2 * i, (4.0, 1.5, 1.2, 1.0, 0.9, 0.7), (0.10, 0.10, 0.09, 0.078, 0.066, 0.056), (0, 0, 0, 1, 1, 2), 10.3)
        specs += rs
    R = build_rays(specs, front=0.6)
    S["live"] = lambda t, f: rays(R, t, f, cam_at())

    def state(t, f):
        k = smooth(t, 0.0, 10.8)
        cam((-0.05 - 0.15 * k, -5.6 + 0.5 * k, 0.6 - 0.35 * k), (-0.22, 0.0, -0.95))
    return animate(n, state)


# ================================================================ f13: the dry part and the wet patch
def clipf13():
    """"Now look at your shirt. The dry part sends lots of light back. The wet patch, hardly any." He holds the shirt
    still. Four bright rays leave the dry cloth (2.5); ONE thin bronze ray trickles off the dark patch (5.6). When they
    have gone he springs tall: AWE (7.45)."""
    n, sol, sh, folk = _film("film_13", "f13", sol_x=0.05)
    cam = build_cam(28, fstop=2.4)
    brushwork()
    P0, T0 = (0.95, -3.45, 0.54), (0.31, -1.40, 0.42)
    TL = [(0.0, "normal"), (7.45, "sparkle")]                      # sparkle eyes, no stars: v2's big star sat on the shirt's collar
    R = {}

    def live(t, f):
        if "r" not in R:
            sp = _cloth_rays(sh, [(-0.06, -0.095), (0.11, -0.10)], 2.5, 7.15, P0, out=0.50, fan=2, sun=False, w=0.020, again=(1.2, 2.6))
            sp += _cloth_rays(sh, [(PATCH_C[0], PATCH_C[1])], 5.6, 7.15, P0, out=0.24, w=0.012, fan=1, tone=1, sun=False)
            R["r"] = build_rays(sp)
        rays(R["r"], t, f, cam_at())
    S["live"] = live

    def state(t, f):
        S["step"] = 3 if 7.45 <= t < 7.9 else 2
        cam(lerp3(P0, (0.88, -3.25, 0.52), smooth(t, 0.0, 8.6)), T0)
        crowd2(folk, START["f13"] + t, f)
        awe = smooth(t, 7.4, 7.6)
        see = smooth(t, 0.75, 1.15) * (1 - awe)                     # "Now look at your shirt": he turns and leans to it (v2: he never looked)
        act(sol, t, f, TL, wet=0.0, blinks=(1.6, 4.6), look=(LISTEN[0] * (1 - see) * (1 - awe) + 0.85 * see, LISTEN[1] * (1 - see) * (1 - awe) - 0.20 * see + 0.2 * awe),
            yaw=8 + 20 * see, lean=6 * see, pitch=4 - 3 * see + 3 * awe, squash=idle(t) + antic(t, 0.85, 0.03, 0.03) + antic(t, 7.45, 0.07, 0.09) - 0.05 * awe,
            flicker=1.0 + 0.8 * awe, arm_l=(-40 + 50 * awe, 0), arm_r=hold(t, 4 + 6 * awe))
        pose_shirt(sh, f, wet=1.0, swing=0.25 * wobble(t, 7.5, freq=9, decay=3), toward=0.05)
    return animate(n, state)


# ================================================================ f14: the conclusion
def clipf14():
    """"The cloth never changed color, it only looks darker because more light is absorbed and less comes back to your
    eyes." The camera comes round from down the street to a front medium on Sol and eases in. He stands tall and
    listens to the whole line (a glance at the shirt on "never changed color", two blinks), then one big satisfied nod."""
    n, sol, sh, folk = _film("film_14", "f14")
    cam = build_cam(30, fstop=2.2)
    brushwork()
    # never side-on: his face is on his front. It starts high, looking down on him: from lower the cafe pair sat right behind his head (v2)
    PTS = [(-1.25, -3.75, 1.95), (-0.55, -3.98, 1.30), (0.20, -3.95, 0.78), (0.48, -3.55, 0.62)]
    build_beams(PTS[-1])
    TL = [(0.0, "normal"), (9.15, "happy")]                        # her order for an ending beat: he listens, nods, and only then the happy face

    def state(t, f):
        u = smooth(t, 0.0, 4.4) * 0.86 + 0.14 * smooth(t, 4.0, 9.9)
        cam(cr(PTS, u), (0.34, -1.38, 0.44))
        crowd2(folk, START["f14"] + t, f, away=("s3", "s4"))        # on the way round, the right-hand pair came up against his flame tip
        gl = smooth(t, 1.5, 1.8) * (1 - smooth(t, 2.9, 3.2))        # a glance at the shirt, held
        nod = bump(t, 8.45, 9.10)
        act(sol, t, f, TL, wet=0.0, blinks=(4.2, 6.6), look=(LISTEN[0] * (1 - gl) + 0.75 * gl, LISTEN[1] * (1 - gl) - 0.15 * gl),
            yaw=8 + 16 * gl, lean=4 * gl, pitch=6 - 6 * gl - 16 * nod, squash=idle(t) - 0.02 + 0.05 * nod, arm_l=(-40, 0), arm_r=hold(t, 2))
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.5 * t), toward=0.06)
    return animate(n, state)


# ================================================================ f15: it dries
def clipf15():
    """"And when it dries, air fills the gaps again. The light bounces back, and the gray is pale again." Low, looking
    up: he holds the shirt out into the sun AT HIS SIDE (not over his head). The dark patch shrinks away to nothing
    (1.2-5.4); he bounces on planted feet (JOY, flowers, 5.7)."""
    n, sol, sh, folk = _film("film_15", "f15")
    cam = build_cam(30, fstop=2.4)
    brushwork()
    P0, T0 = (1.55, -3.10, 0.30), (0.58, -1.40, 0.45)             # round on his shirt side, the shirt nearest the lens: f14 ends front-on
    build_beams(P0)
    TL = [(0.0, "normal"), (6.4, "joy")]

    def state(t, f):
        cam(lerp3(P0, (1.47, -2.98, 0.31), smooth(t, 0.0, 9.2)), T0)       # (from further round, the tree's trunk stood against his left side)
        crowd2(folk, START["f15"] + t, f)
        up = smooth(t, 0.2, 0.9)
        joy = smooth(t, 6.35, 6.6)
        hop = joy * math.sin(TAU * 2.2 * (t - 6.4)) * (1 - smooth(t, 8.2, 8.8))
        act(sol, t, f, TL, wet=0.0, blinks=(3.0,), look=(0.80 * (1 - joy), -0.10 * (1 - joy) + 0.3 * joy), yaw=32, lean=4 * (1 - joy),
            pitch=4 + 3 * joy, squash=idle(t) + antic(t, 6.4, 0.05, 0.06) + 0.06 * hop, flicker=1.0 + 0.7 * joy,
            arm_l=(-40 + 45 * joy, 0), arm_r=hold(t, 20 * up, 6 * up))
        pose_shirt(sh, f, wet=1.0 - 0.70 * smooth(t, 1.5, 7.0) - 0.30 * smooth(t, 5.8, 6.3), swing=0.05 * math.sin(TAU * 0.5 * t) + 0.18 * hop, toward=0.06 + 0.06 * up)
    return animate(n, state)


# ================================================================ f16: the puddle
def clipf16():
    """"Good as new. Just keep it away from the puddle." Down the kerb toward us: Sol at the kerb's edge (SMUG), the
    spotless shirt held out at his side, over the gutter and the puddle. The line ends; he takes a grand bow (4.3) and
    his arm dips the bottom half of the shirt into the puddle (4.8). "OH MY GOODNESS!" (5.75) as he pops upright
    (SHOCKED) with the soaked shirt. Silence. He looks at us, mortified (BASHFUL, 8.2), and shuffles round on planted
    feet to put himself between us and the shirt, peeking back."""
    globals()["SUN_AZ"] = -150.0                                  # a reverse angle: the sun is brought round onto his face
    KX, KY = 0.35, -1.94
    C["road"] = (0.36, 0.35, 0.43)                                # a darker road in this shot: the clean pale shirt hangs in front of it (v2: gray on gray)
    n, sol, sh, folk = _film("film_16", "f16", sol_x=KX, pools=((KX, KY, 0.45, 1.0),))
    shirt_floor(sh, ROAD_Z - 0.10)                                # over the gutter the hem may go down into the puddle
    for o in S["sc"].objects:                                     # the kerb tree up the street stood exactly behind his flame tip
        nm = o.name.split(".")[0]
        if nm in ("ENV_trunk3_c", "ENV_trunk3_foot_c", "ENV_pit3_c", "ENV_pit3_grass_c") or nm.startswith(("ENV_bough3_c", "ENV_canopy3_c_")) \
                or nm == "ENV_kerb_line" \
                or (nm.startswith("PRP_lamp_") and nm.endswith("_r")):      # ... and so did the lamp post beyond it; the worn kerb line ran from the shirt's hem into the puddle like spilt water
            o.hide_render = True
    cam = build_cam(30, fstop=2.2)
    brushwork()
    P0, T0 = (-2.35, -2.32, 0.62), (0.30, -2.14, 0.36)
    TL = [(0.0, "happy"), (5.50, "shocked"), (8.20, "bashful")]   # plain pleased eyes: she has turned down the smug half-moons before
    S["puddle_hit"] = True

    def live(t, f):
        ripple(S["puddle"], t, f, 4.82, strength=0.6)
    S["live"] = live

    def state(t, f):
        S["step"] = 3 if 5.5 <= t < 6.0 else 2
        cam(lerp3(P0, (-2.15, -2.30, 0.58), smooth(t, 0.0, 10.4)), T0)
        crowd2(folk, START["f16"] + t, f)
        bow = smooth(t, 4.30, 4.75) * (1 - smooth(t, 5.40, 5.60))
        pop_ = smooth(t, 5.45, 5.65)
        hide = smooth(t, 8.45, 9.55)                               # he shuffles round to hide it
        shuf = math.sin(TAU * 3.0 * t) * hide * (1 - smooth(t, 9.4, 9.7))
        yaw = -90 + 52 * hide
        act(sol, t, f, TL, wet=0.0, blinks=(2.2,), loc=(KX + 0.02 * shuf, KY, 0),
            look=(0.10 * (1 - pop_) + 0.75 * pop_ * (1 - smooth(t, 8.1, 8.3)) - 0.55 * hide, 0.30 * (1 - pop_) - 0.35 * pop_ * (1 - smooth(t, 8.1, 8.3))),
            yaw=yaw, lean=6 * bow + 3 * shuf, pitch=6 - 30 * bow + 4 * pop_ * (1 - hide), squash=idle(t) - 0.03 + 0.06 * bow - 0.05 * pop_ * (1 - smooth(t, 6.2, 6.8)) + antic(t, 4.3, 0.04, 0.0),
            flicker=1.0 + 0.9 * pop_ * (1 - smooth(t, 7.0, 8.0)), legs=((0.03 * shuf, 0.02 * max(shuf, 0)), (-0.03 * shuf, 0.02 * max(-shuf, 0))),
            arm_l=(-40 + 60 * bow, 20 * bow), arm_r=hold(t, 8 - 44 * bow + 10 * pop_ * (1 - hide) - 12 * hide, -30 - 55 * hide))
        pose_shirt(sh, f, wet=0.0, dunk=smooth(t, 4.74, 4.92), swing=0.04 * math.sin(TAU * 0.5 * t) + 0.25 * wobble(t, 5.6, freq=9, decay=3),
                   toward=0.04, turn=yaw)
    return animate(n, state)
