"""Skeleton clips for the wet-shirt episode, script V9 (../script.txt). exec()'d after rig.py and base.py.

Render:  SOL_EYES=working SKEL_FPS=24 Blender -b --factory-startup --python render_clip.py -- <clip> <out.mp4>
Clips: 1 2 3 4a 4b 5 6 7 8 9 10 11 (the script's numbers). Frame counts are written for 30 fps and converted.
Times are seconds on each clip's own clock and follow the trimmed takes in ../audio/edit/ (word times from
scripts/check_narration.py --words). Each docstring gives the Narrator's window in the clip.
Sol stands at SOL and faces the road and the camera at yaw 0. His feet stay on the ground in every clip.
"""


def sec(s):
    return int(round(s * 30))


# ================================================================ clip 1: fly in, proud shirt, "WOAH Sol, nice shirt."
def clip1():
    """Narrator [2.30-5.00]: "WOAH Sol, nice shirt." ("Woah" 2.30-3.30, "Sol" 3.40-3.72, "nice shirt" 4.42-4.96).
    The camera starts high over the wet road, looking down on the whole street corner, and flies down past the lamp
    post to a low front three-quarter view of Sol (0-2.0), then drifts slowly right. Sol stands proud in his plain
    gray tee, chest out, swaying a little (SMUG, the star). On "nice shirt" he bounces with joy (EXCITED, 4.45) and
    holds it, beaming, arm nubs up. No patch yet: the tee is dry."""
    n = sec(6.0)
    stage("wet_1", n)
    sol = build_sol2(SOL, 0, "tee")
    cam = build_cam(24)
    TL = [(0.0, "smug"), (4.45, "excited")]
    FLY = [(-6.0, -11.0, 9.0), (-3.4, -8.2, 5.6), (-1.0, -5.6, 2.6), (0.55, -3.9, 0.95), (0.50, -3.30, 0.64)]
    F0 = smooth(0.0, -0.5, 2.0)

    def state(t, f):
        k = (smooth(t, -0.5, 2.0) - F0) / (1 - F0)
        d = smooth(t, 2.0, 6.0)
        p = cr(FLY, k)
        cam((p[0] + 0.30 * d, p[1] + 0.12 * d, p[2]), lerp3((0.6, 1.2, 0.9), (0.02, -1.35, 0.46), smooth(t, 0.1, 1.8)))
        joy = smooth(t, 4.4, 4.6)
        act(sol, t, f, TL, blinks=(2.9,), wet=False,
            look=(0.25 * (1 - joy), 0.15 + 0.5 * joy),
            yaw=-6,
            lean=2.5 * math.sin(TAU * 0.55 * t) * (1 - joy),
            pitch=7 + 4 * joy,
            squash=idle(t) - 0.05 + 0.02 * math.sin(TAU * 0.55 * t) - 0.05 * (bump(t, 4.75, 5.05) + bump(t, 5.15, 5.45))
                   + 0.06 * (bump(t, 4.62, 4.78) + bump(t, 5.02, 5.18)),
            arm_l=(-40 + 62 * joy, 0), arm_r=(-40 + 62 * joy, 0))
    return animate(n, state)


# ================================================================ clip 2: the car, the splash, the silence
def clip2():
    """Narrator [3.70-8.80]: "Well." (3.70-4.10) ... "That wasn't so nice." (4.90-6.30) ... "Let's fix this shirt up."
    (7.50-8.80), take 02-pauses.
    A high three-quarter view from over the road: Sol small in the upper middle, still beaming (EXCITED). The teal car
    comes in from the left (0.3), slams through the kerb puddle (1.03) and is gone (1.9). One sheet of water flies
    from the puddle onto the front of his tee (1.05-1.92). The dark wet patch is on the tee from 1.45. He recoils on
    planted feet and springs back upright (1.4-2.0), SHOCKED. The camera snaps in (1.5-1.95). He stares down at the
    patch, frozen: two seconds of nothing. Then the line. SAD on "that wasn't so nice" (5.2), DETERMINED on "let's fix
    this shirt up" (7.5), glaring down at the patch."""
    n = sec(9.4)
    stage("wet_2", n)
    sol = build_sol2(SOL, 0, "tee")
    car = build_car()
    drops = build_splash()
    cam = build_cam(24)
    TL = [(0.0, "happy"), (1.42, "shocked"), (5.2, "sad"), (7.5, "determined")]

    def state(t, f):
        car.location = (lerp(-10.5, 13.0, (t - 0.3) / 1.6), LANE, ROAD_Z)
        splash(drops, t, 1.05)
        snap, creep = smooth(t, 1.5, 1.95), smooth(t, 1.95, 9.4)
        shake = 0.06 * wobble(t, 1.05, freq=34, decay=6)
        p = lerp3((-1.1, -6.5, 2.15), lerp3((-0.45, -3.55, 0.88), (-0.30, -3.20, 0.76), creep), snap)
        cam((p[0] + shake, p[1], p[2] + 0.5 * shake), lerp3((0.2, -1.8, 0.45), (0.0, -1.35, 0.42), snap))
        hit = smooth(t, 1.36, 1.46)
        back = hit * (1 - smooth(t, 1.62, 1.95))
        sprung = wobble(t, 1.95, freq=10, decay=4.5)
        sad = smooth(t, 5.15, 5.45) * (1 - smooth(t, 7.4, 7.6))
        det = smooth(t, 7.45, 7.7)
        act(sol, t, f, TL, wet=t >= 1.45,
            look=(-0.45 * hit, lerp(0.5, -0.85, hit) + 0.25 * det),
            yaw=-6 + 4 * det,
            lean=2.0 * math.sin(TAU * 0.6 * t) * (1 - hit) - 5 * det,
            pitch=lerp(10, 0, hit) + 20 * back + 5 * sprung - 12 * smooth(t, 2.0, 2.4) * (1 - sad) * (1 - det) - 6 * sad - 16 * det,
            squash=idle(t) * (1 - back) + 0.16 * back - 0.05 * sprung + 0.07 * sad - 0.04 * det,
            arm_l=(-40 + 55 * (1 - hit) + 85 * back + 30 * det, 0), arm_r=(-40 + 55 * (1 - hit) + 85 * back + 30 * det, 0))
    return animate(n, state)


# ================================================================ clip 3: the wet-dog shimmy
def clip3():
    """Narrator [3.35-3.90]: "Are you finished?"  and  [5.55-6.55]: "It's not a stain."
    Low three-quarter view from Sol's right. Eyes squeezed shut (SQUEEZE), arm nubs tucked, he puffs wide and
    shimmies fast from side to side on planted feet (0.3-1.85). He stops dead, bows forward and checks his chest
    (CONFUSED, 2.0): the patch is still there. The camera swings to his front (1.9-2.9). A beat. On the question he
    looks up slowly, then goes BASHFUL (4.3) and gives one small nod (4.6-5.1). After "It's not a stain." he looks up,
    puzzled (CONFUSED again, 6.55), tilting."""
    n = sec(7.6)
    stage("wet_3", n)
    sol = build_sol2(SOL, 0, "tee")
    cam = build_cam(24)
    TL = [(0.0, "determined"), (0.25, "squeeze"), (2.0, "confused"), (4.3, "bashful"), (6.55, "confused")]

    def state(t, f):
        rnd, push = smooth(t, 1.9, 2.9), smooth(t, 2.9, 7.6)
        cam(lerp3((-1.55, -2.95, 0.52), lerp3((0.30, -3.55, 0.72), (0.22, -3.10, 0.66), push), rnd),
            lerp3((0.0, -1.35, 0.40), (0.0, -1.35, 0.44), rnd))
        sh = smooth(t, 0.25, 0.4) * (1 - smooth(t, 1.78, 1.88))
        w = math.sin(TAU * 7.5 * t)
        chk = smooth(t, 1.95, 2.25) * (1 - smooth(t, 3.5, 4.1))
        up1 = smooth(t, 3.5, 4.1) * (1 - smooth(t, 4.25, 4.45))
        nod = bump(t, 4.6, 5.1)
        shy = smooth(t, 4.25, 4.45) * (1 - smooth(t, 6.45, 6.65))
        puz = smooth(t, 6.5, 6.8)
        act(sol, t, f, TL, wet=True, blinks=(3.0,),
            marks=() if (2.9 <= t < 4.3) else None,
            look=(0.0, -0.9 * chk + 0.75 * up1 - 0.35 * shy + 0.8 * puz),
            loc=(SOL[0] + 0.035 * sh * w, SOL[1], 0),
            yaw=-8 * (1 - rnd),
            lean=13 * sh * w + 9 * puz,
            pitch=-15 * chk + 6 * up1 - 5 * shy - 20 * nod + 9 * puz,
            squash=idle(t) * (1 - sh) + 0.10 * sh + 0.02 * sh * math.sin(TAU * 15 * t) + 0.05 * chk + 0.06 * nod + 0.03 * shy,
            arm_l=(-52 * sh - 40 * (1 - sh), 0), arm_r=(-52 * sh - 40 * (1 - sh), 0))
    return animate(n, state)


# ================================================================ clip 4a: push in from Sol to the cloth of his tee
def clip4a():
    """Narrator [0.30-3.30]: "Light scatters wherever two different materials meet,"
    Medium on Sol, puzzled, looking down at his tee; he holds still. The camera pushes smoothly in on the dry side of
    his chest (screen right, low, beside the patch), until the gray cloth fills the frame (0.6-3.7). Gold light arrows stream down onto the
    cloth from 2.2 (overlay)."""
    n = sec(4.1)
    stage("wet_4a", n)
    sol = build_sol2(SOL, 0, "tee")
    cam = build_cam(24)
    TL = [(0.0, "confused"), (0.9, "normal")]

    def state(t, f):
        k = smooth(t, 0.6, 3.7)
        cam(lerp3((0.42, -3.25, 0.66), (0.40, -2.10, 0.24), k), lerp3((0.05, -1.35, 0.44), (0.20, -1.62, 0.17), k))
        dn = smooth(t, 0.5, 1.0)
        act(sol, t, f, TL, wet=True, look=(0.35 * dn, 0.7 - 1.55 * dn), yaw=0, lean=8 * (1 - dn),
            pitch=8 - 12 * dn, squash=idle(t) * (1 - k))
    return animate(n, state)


# ================================================================ clip 4b: close-up 1, the dry weave scatters sunlight back
def clip4b():
    """Narrator [0.35-6.60]: "and air and cotton are very different, so dry cloth scatters sunlight right back at you."
    ("so dry cloth" from 3.9). No Sol. A steep three-quarter look down on the dry gray weave, drifting slowly right.
    The yarns do not move. Overlay: gold arrows come down from the upper left, strike the top yarns where they meet
    the air, and scatter straight back out at full brightness."""
    n = sec(7.3)
    stage_weave("wet_4b", n, False, depth=22)
    cam = build_cam(30)

    def state(t, f):
        d = smooth(t, -1.0, 8.3)
        k = smooth(t, 0.0, 1.1)
        cam(lerp3((-2.0 + 0.9 * d, 0.2, 4.1), (-1.6 + 0.9 * d, 0.9, 3.3), k), (0.5 + 0.9 * d, 4.4, 0.0))
    return animate(n, state)


# ================================================================ clip 5: close-up 2, the wet slice
def clip5():
    """Narrator [0.40-6.30]: "Water bends light almost like cotton does, so light scatters less and sinks deeper."
    ("so light scatters less" from 3.5, "sinks deeper" from 5.6). No Sol. A low side-on slice through the SAME gray
    yarns, now with clear water filling every gap and lying in one smooth sheet over the top. The camera slides in
    from the left (0-1.0) and then drifts very slowly. Overlay: gold arrows pass down through the water's top without
    bouncing off it and sink deep among the fibres, starting to dim."""
    n = sec(7.1)
    stage_weave("wet_5", n, True)
    cam = build_cam(30)

    def state(t, f):
        x = lerp(-2.6, 0.0, smooth(t, -0.4, 1.0)) + 0.25 * smooth(t, 1.0, 7.1)
        cam((x, -4.5, 0.30), (x, 0.0, -1.30))
    return animate(n, state)


# ================================================================ clip 6: the stare (no words)
def clip6():
    """No line. Low and close in front of Sol, a little tilted. He is crouched right down on planted feet, bowed over,
    squinting at the wet patch on his own chest (THINKING, the dots). Nothing is said. At 1.5 his eyes slide up to the
    camera: he is being watched. At 2.0 he pops upright, BASHFUL, blushing, and looks up."""
    n = sec(3.1)
    stage("wet_6", n)
    sol = build_sol2(SOL, 0, "tee")
    cam = build_cam(24)
    TL = [(0.0, "thinking"), (2.0, "bashful")]

    def state(t, f):
        k = smooth(t, -0.5, 3.1)
        cam(lerp3((0.42, -3.05, 0.33), (0.36, -2.85, 0.35), k), (0.0, -1.35, 0.35), roll=-5)
        up = smooth(t, 1.95, 2.15)
        peek = smooth(t, 1.45, 1.75)
        act(sol, t, f, TL, wet=True, marks=None if t < 1.6 or t >= 2.0 else (),
            look=(-0.35 * (1 - peek) + 0.15 * peek, lerp(-1.0, 0.55, peek)),
            yaw=5, lean=-4 * (1 - up),
            pitch=-17 * (1 - up) + 6 * up,
            squash=idle(t) * up + 0.25 * (1 - up) - 0.07 * wobble(t, 2.12, freq=12, decay=5))
    return animate(n, state)


# ================================================================ clip 7: close-up 3, total internal reflection
def clip7():
    """Narrator [0.40-6.70]: "The water's surface reflects escaping light back in, which is called total internal
    reflection." ("which is called" from 4.5). No Sol. Inside the wet weave, low, looking up at the smooth underside of
    the water's top sheet, with the SAME gray yarns under it; the camera drifts slowly right. Overlay: arrows rise
    from the fibres, meet the underside of the water's surface at a shallow angle and are turned back down, again and
    again, thinner and dimmer each time: gold, amber, bronze."""
    n = sec(7.6)
    stage_weave("wet_7", n, True)
    cam = build_cam(30)

    def state(t, f):
        x = -0.10 + 0.30 * smooth(t, -1.0, 8.6)
        k = smooth(t, -0.3, 1.2)
        cam((x, lerp(-4.3, -3.25, k), lerp(0.25, -0.30, k)), (x, 0.0, lerp(-1.2, -0.62, k)))
    return animate(n, state)


# ================================================================ clip 8: dry against wet, on the tee he is wearing
def clip8():
    """Narrator [0.50-4.50]: "It passes the dyed fibres again, so they absorb even more."
    Straight on, medium-tight, Sol in the upper half of the frame. He stands completely still, facing us, eyes closed
    (CONTENT), the dry half of his tee on screen right and the dark wet patch on screen left. Overlay (0.3-4.6): light
    lands on both; four bright gold arrows scatter off the dry cloth, one thin bronze arrow trickles out of the patch.
    Only after the arrows have gone (5.0) he dips and springs up tall into AWE (sparkle eyes, the stars); the camera
    pushes in a little with it."""
    n = sec(6.5)
    stage("wet_8", n)
    sol = build_sol2(SOL, 0, "tee")
    cam = build_cam(24)
    TL = [(0.0, "content"), (5.0, "awe")]

    def state(t, f):
        k = smooth(t, 5.0, 5.35)
        cam(lerp3((0.0, -3.15, 0.50), (0.02, -2.95, 0.52), k), lerp3((0.0, -1.35, 0.24), (0.0, -1.35, 0.30), k))
        still = 1 - smooth(t, 4.75, 4.9)
        awe = smooth(t, 4.95, 5.2)
        act(sol, t, f, TL, wet=True, look=(0.0, 0.5 * awe), yaw=0, lean=0, pitch=8 * awe,
            squash=0.012 * math.sin(t * 3.0) * (1 - still) + 0.16 * bump(t, 4.8, 5.05) - 0.13 * bump(t, 5.02, 5.5)
                   - 0.04 * awe,
            arm_l=(-40 + 60 * awe, 0), arm_r=(-40 + 60 * awe, 0))
    return animate(n, state)


# ================================================================ clip 9: the conclusion and the nod
def clip9():
    """Narrator [1.00-8.85]: "The cloth never changed color, it just looks darker because less light reaches your eyes,
    since more of it gets absorbed." ("never changed colour" 1.5-2.7, "it just looks darker" 3.2-4.3, "because less
    light reaches your eyes" 4.7-6.6, "since more of it gets absorbed" 7.1-8.6).
    The camera starts high behind the marigold planter and comes round the outside of it, down to face Sol at eye
    level (0-1.8), then eases in on him for the rest of the shot. Sol stands tall in his tee with the patch on it,
    already looking up at the voice. On "never changed colour" he glances down at his tee and back up (1.6-2.6). He
    listens to the end. One big nod when the line is over (9.0-9.5)."""
    n = sec(9.9)
    stage("wet_9", n)
    sol = build_sol2(SOL, 0, "tee")
    cam = build_cam(24)
    TL = [(0.0, "normal")]
    ORB = [(-3.55, -0.60, 2.15), (-3.25, -2.30, 1.45), (-1.90, -3.45, 0.92), (-0.25, -3.55, 0.70)]

    def state(t, f):
        k, e = smooth(t, -0.3, 1.8), smooth(t, 1.8, 9.9)
        p = lerp3(cr(ORB, k), (-0.12, -2.95, 0.64), e)
        cam(p, lerp3((-0.3, -1.2, 0.5), (0.0, -1.35, 0.45), k))
        gl = bump(t, 1.55, 2.65)
        nod = bump(t, 9.0, 9.5)
        act(sol, t, f, TL, wet=True, blinks=(0.7, 5.0, 7.9),
            look=(-0.3 * gl, 0.85 * (1 - gl) - 0.9 * gl - 0.5 * nod),
            yaw=-10 + 6 * k, lean=1.6 * math.sin(TAU * 0.4 * t) * (1 - nod),
            pitch=10 * (1 - gl) - 8 * gl - 26 * nod,
            squash=idle(t) + 0.03 * gl + 0.08 * nod - 0.03 * bump(t, 9.45, 9.8))
    return animate(n, state)


# ================================================================ clip 10: closure, part 1: the advice, the strut, the slip
def build_burst(n=44, seed=9):
    rnd = random.Random(seed)
    drops = []
    for i in range(n):
        s = rnd.uniform(0.03, 0.055)
        o = sphere(f"FX_burst_{i}", "drop", (0, 0, -5), (s, s, s * 1.4), alpha=0.95)
        track(o, "location")
        drops.append({"o": o, "a": TAU * i / n + rnd.uniform(-0.1, 0.1), "r": rnd.uniform(0.45, 0.95), "h": rnd.uniform(0.25, 0.6),
                      "d": rnd.uniform(0.0, 0.12)})
    return drops


def burst(drops, t, t0, c, flight=0.5):
    """Drops jump out of the sidewalk puddle in a ring when Sol sits down in it, and fall back into it."""
    for d in drops:
        u = (t - t0 - d["d"]) / flight
        if u < 0 or u > 1:
            d["o"].location = (0, 0, -5)
            continue
        r = d["r"] * (0.25 + 0.75 * u)
        d["o"].location = (c[0] + 0.52 * r * math.cos(d["a"]), c[1] + 0.40 * r * math.sin(d["a"]), 0.02 + d["h"] * 4 * u * (1 - u))


WALK_Y = PUD2[1]


def clip10():
    """Narrator [0.50-4.70]: "And next time, make sure that you don't stain anywhere suspicious looking."
    and [5.60-7.30]: "HOLY CHEESE AND CRACKERS!"
    A new moment on the same street corner. Sol now wears ONLY little plain gray pants (no tee). A low camera travels
    along with him as he struts along the brick sidewalk from the left toward the one puddle lying in his path, chest
    out, pleased with himself (SMUG, the star). The line ends. At 5.2 he steps into the puddle, his feet shoot forward
    (SURPRISED, 5.25) and he sits down in it with a splash (5.5); the camera jolts. He pops straight back up onto his
    feet (6.1-6.6), turned three-quarter away, with a "!" (STARTLED, 6.3). The front of his pants is not shown yet."""
    n = sec(8.2)
    stage("wet_10", n, closure=True)
    x0, x1 = -1.75, PUD2[0] - 0.10
    sol = build_sol2((x0, WALK_Y, 0), 38, "pants")
    drops = build_burst()
    cam = build_cam(24)
    TL = [(0.0, "smug"), (5.25, "surprised"), (6.3, "startled")]

    def state(t, f):
        burst(drops, t, 5.5, PUD2)
        x = lerp(x0, x1, (t - 0.1) / 5.15) if 0.1 <= t <= 5.25 else (x0 if t < 0.1 else x1)
        x += 0.16 * smooth(t, 5.25, 5.5)                                     # the slide as his feet go
        shake = 0.05 * wobble(t, 5.5, freq=34, decay=7)
        cx = x + 0.75 - 0.30 * smooth(t, 5.3, 6.6)
        cam((cx + shake, -3.30 + 0.20 * smooth(t, 5.6, 8.2), 0.56 + 0.5 * shake), (x + 0.20, WALK_Y, 0.40))
        walk = 1.0 if 0.1 <= t <= 5.25 else 0.0
        ph = TAU * 2.1 * t
        slip = smooth(t, 5.25, 5.5)
        sit = slip * (1 - smooth(t, 6.05, 6.35))
        upw = wobble(t, 6.35, freq=11, decay=4.5)
        act(sol, t, f, TL, wet=False, blinks=(1.7, 3.6),
            look=(0.3 * (1 - slip), 0.25 * (1 - slip) - 0.3 * sit),
            loc=(x, WALK_Y, -0.058 * sit + 0.012 * walk * abs(math.sin(ph))),
            yaw=lerp(38, 68, smooth(t, 5.95, 6.5)),
            lean=7 * walk * math.sin(ph),
            pitch=9 * (1 - slip) + 24 * sit - 5 * upw,
            squash=idle(t) * (1 - walk) - 0.045 * (1 - slip) + 0.03 * walk * math.cos(2 * ph) + 0.17 * bump(t, 5.45, 5.75)
                   + 0.06 * sit - 0.06 * upw,
            arm_l=(-40 + 22 * walk * (0.5 + 0.5 * math.sin(ph)) + 80 * sit, 0),
            arm_r=(-40 + 22 * walk * (0.5 - 0.5 * math.sin(ph)) + 80 * sit, 0),
            legs=((0.07 * walk * math.sin(ph) + 0.13 * sit, 0.035 * walk * max(0.0, math.cos(ph)) + 0.03 * sit),
                  (-0.07 * walk * math.sin(ph) + 0.13 * sit, 0.035 * walk * max(0.0, -math.cos(ph)) + 0.03 * sit)))
    return animate(n, state)


# ================================================================ clip 11: closure, part 2: the patch, the scoot (no words)
def clip11():
    """No line. Eye-level and straight on: Sol stands in the puddle facing us in his gray pants, relieved, eyes closed
    (CONTENT), swaying. ONE dark wet patch sits right on the front of his pants. At 1.0 he looks down at it (WORRIED).
    At 2.2 his eyes come up to us, mortified (SHY: open eyes and the blush). At 2.9 he turns sideways and scoots off to the
    left on quick little steps, out of the frame by 3.9. The camera only eases in a little."""
    n = sec(4.1)
    stage("wet_11", n, closure=True)
    home = (PUD2[0] - 0.05, WALK_Y, 0)
    sol = build_sol2(home, 0, "pants")
    cam = build_cam(24)
    TL = [(0.0, "content"), (1.0, "worried"), (2.2, "shy")]

    def state(t, f):
        k = smooth(t, -0.4, 2.9)
        cam(lerp3((home[0] + 0.05, -3.75, 0.48), (home[0] + 0.03, -3.45, 0.47), k), (home[0], WALK_Y, 0.30))
        dn = smooth(t, 0.95, 1.25) * (1 - smooth(t, 2.15, 2.35))
        turn = smooth(t, 2.85, 3.1)
        go = smooth(t, 3.0, 4.3)
        ph = TAU * 6.0 * t
        act(sol, t, f, TL, wet=True,
            look=(0.0, -1.0 * dn + 0.15 * (1 - dn)),
            loc=(home[0] - 1.25 * go, WALK_Y, 0),
            yaw=-85 * turn,
            lean=2.2 * math.sin(TAU * 0.5 * t) * (1 - dn) * (1 - turn) + 4 * turn * math.sin(ph),
            pitch=5 * (1 - dn) - 15 * dn - 8 * turn,
            squash=idle(t) + 0.05 * dn + 0.05 * turn + 0.02 * turn * math.sin(2 * ph),
            arm_l=(-40 + 45 * turn, 0), arm_r=(-40 + 45 * turn, 0),
            legs=((0.06 * turn * math.sin(ph), 0.03 * turn * max(0.0, math.cos(ph))),
                  (-0.06 * turn * math.sin(ph), 0.03 * turn * max(0.0, -math.cos(ph)))))
    return animate(n, state)


# ================================================================ clip 2b: the second half of the splash beat, as its own shot
def clip2b():
    """Narrator [0.50-1.90]: "That wasn't so nice."  and  [3.00-4.30]: "Let's fix this shirt up." (take 02b).
    Added 2026-11-28. Both paints of clip 2 drew a dark blot on the bricks in front of Sol, and so did the first try at
    this shot. The cause: whenever Sol bows forward, the dark patch on his chest sinks toward the ground and the painter
    paints it ON the ground. So the film uses clip 2 only up to "Well." and cuts to this shot, where he stays UPRIGHT
    with the patch on his chest in plain view the whole time.
    A closer, low view from his right front, pushing in slowly (from above, the patch sat at the bottom edge of his body, next to the ground). He stands with the wet patch on his tee,
    eyes wide, looking down at it with his eyes only (SURPRISED, 0-0.45). On "that wasn't so nice" he sinks a little
    straight down, eyes closed (SAD, 0.45). On "let's fix this shirt up" he rises tall and glares down at the patch
    (DETERMINED, 3.0), arm nubs a little out. He never tips forward."""
    n = sec(5.0)
    stage("wet_2b", n)
    sol = build_sol2(SOL, 0, "tee")
    cam = build_cam(24)
    TL = [(0.0, "surprised"), (0.45, "sad"), (3.0, "determined")]

    def state(t, f):
        k = smooth(t, -0.6, 5.0)
        cam(lerp3((-0.88, -2.95, 0.40), (-0.70, -2.68, 0.42), k), (0.0, -1.35, 0.37))       # low, so the patch faces the camera
        sad = smooth(t, 0.4, 0.7) * (1 - smooth(t, 2.9, 3.1))
        det = smooth(t, 2.95, 3.2)
        act(sol, t, f, TL, wet=True,
            look=(-0.25, -0.9 + 0.2 * det),
            yaw=-12,
            lean=0,
            pitch=3 * (1 - det),
            squash=idle(t) + 0.08 * sad - 0.05 * det,
            arm_l=(-40 + 32 * det, 0), arm_r=(-40 + 32 * det, 0))
    return animate(n, state)
