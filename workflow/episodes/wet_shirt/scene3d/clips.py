"""The shots of the 3D wet-shirt film (script V11, ../script.txt). exec()'d after rig.py and base.py.

Render:  SOL_EYES=working Blender -b --factory-startup --python render_clip.py -- <clip> <out.mp4>   (24 fps)
Style: guidelines/style-2.5d-slice-of-life.md. Sol and the props are posed on twos (animate() in rig.py); a clip sets
S["step"] = 3 for a snap or 99 for a dead hold. The camera moves on every frame.
Times are seconds on each clip's own clock and follow the trimmed takes in ../audio/edit/ (word times from
scripts/check_narration.py --words). Each docstring gives the Narrator's window in the clip.
Sol stands at SOL and faces the road and the camera at yaw 0. He wears nothing. He holds the gray shirt on its
hanger in the arm on screen right (arm_r) in every street shot. His feet stay on the ground in every clip.
"""


def sec(s):
    return int(round(s * 30))


def antic(t, t0, down=0.07, up=0.06):
    """Anticipation and overshoot round a change of pose at t0 (brief 3): two or three frames of squash just before
    it, then a stretch just after. Add the result to squash."""
    return down * bump(t, t0 - 0.16, t0 + 0.02) - up * bump(t, t0 + 0.02, t0 + 0.22)


def hold(t, lift=0.0, fwd=0.0):
    """The arm that holds the hanger: ARM_HOLD, raised by `lift` degrees and swung forward by `fwd` more."""
    return (ARM_HOLD[0] + lift, ARM_HOLD[1] + fwd)


# ================================================================ clip 1: fly in, proud of the shirt, "WOAH Sol, nice shirt."
def clip1():
    """Narrator [2.30-5.00]: "WOAH Sol, nice shirt." ("Woah" 2.30-3.30, "Sol" 3.40-3.72, "nice shirt" 4.42-4.96).
    The camera starts high over the wet road, looking down on the whole street corner, and flies down past the lamp
    post to a low front three-quarter view of Sol (0-2.0), then drifts slowly right. Sol stands proud (SMUG, the
    star), holding the plain gray shirt on its hanger at his side, swaying a little. On "nice shirt" he bounces with
    joy (EXCITED, 4.45) and lifts the shirt higher to show it off. The shirt is dry."""
    n = sec(6.0)
    stage("wet_1", n)
    sol = build_sol2(SOL, 0)
    sh = build_shirt(sol)
    cam = build_cam(24)
    brushwork()
    TL = [(0.0, "smug"), (4.45, "excited")]
    FLY = [(-6.0, -11.0, 9.0), (-3.4, -8.2, 5.6), (-1.0, -5.6, 2.6), (0.80, -3.95, 0.95), (0.86, -3.40, 0.62)]
    F0 = smooth(0.0, -0.5, 2.0)

    def state(t, f):
        S["step"] = 3 if 4.45 <= t < 4.80 else 2              # the joy bounce snaps
        k = (smooth(t, -0.5, 2.0) - F0) / (1 - F0)
        d = smooth(t, 2.0, 6.0)
        p = cr(FLY, k)
        cam((p[0] + 0.30 * d, p[1] + 0.14 * d, p[2]), lerp3((0.6, 1.2, 0.9), (0.20, -1.40, 0.44), smooth(t, 0.1, 1.8)))
        joy = smooth(t, 4.4, 4.6)
        sway = math.sin(TAU * 0.55 * t)
        act(sol, t, f, TL, blinks=(0.9, 2.9, 3.75),
            look=(0.25 * (1 - joy) + 0.12 * math.sin(TAU * 0.21 * t), 0.15 + 0.5 * joy),      # his eyes drift to the shirt and back: proud of it
            yaw=-4 + 2.5 * math.sin(TAU * 0.21 * t) * (1 - joy),
            lean=2.5 * sway * (1 - joy),
            pitch=7 + 4 * joy,
            tip=(0.5 * joy * wobble(t, 4.5, freq=10, decay=3.0), -0.3 * joy),
            squash=idle(t) - 0.05 + 0.02 * sway + antic(t, 4.45, 0.09, 0.08) - 0.05 * (bump(t, 4.75, 5.05) + bump(t, 5.15, 5.45))
                   + 0.06 * (bump(t, 4.62, 4.78) + bump(t, 5.02, 5.18)),
            arm_l=(-40 + 62 * joy, 0), arm_r=hold(t, 16 * joy + 5 * wobble(t, 4.6, freq=12, decay=3.5)))
        pose_shirt(sh, f, wet=0.0, swing=0.12 * math.sin(TAU * 0.55 * t - 0.9) + 0.05 * math.sin(TAU * 0.33 * t) + 0.35 * wobble(t, 4.6, freq=9, decay=2.6),
                   toward=0.06 + 0.05 * math.sin(TAU * 0.4 * t + 1.0) + 0.25 * wobble(t, 4.7, freq=8, decay=2.4), tilt=3 * wobble(t, 4.6, freq=9, decay=2.6))
    return animate(n, state)


# ================================================================ clip 2: the car, the splash on the shirt, the silence
def clip2():
    """Narrator [3.70-8.80]: "Well." (3.70-4.10) ... "That wasn't so nice." (4.90-6.30) ... "Let's fix this shirt up."
    (7.50-8.80), take 02-pauses.
    A high three-quarter view from over the road: Sol small in the upper middle, still beaming (HAPPY), the shirt at
    his side. The teal car comes in from the left (0.3), slams through the kerb puddle (1.03) and is gone (1.9). One
    fan of spray flies up out of the puddle on real arcs and lands on everything in its way: the kerb, the bricks,
    Sol's felt front (dark wet blotches from 1.40) and the shirt he is holding (its patch spreads 1.42-1.85). He recoils on planted feet and springs back upright (1.4-2.0), SHOCKED, and turns his eyes to the
    shirt. The camera snaps in (1.5-1.95). He stares at the patch, stunned, for two seconds of silence: not frozen, he
    breathes, his flame tips move, his eyes quiver. Then the line. SAD
    on "that wasn't so nice" (5.2): he sinks and the shirt droops. DETERMINED on "let's fix this shirt up" (7.5): he
    springs up and lifts the shirt, glaring at the patch."""
    n = sec(9.4)
    stage("wet_2", n)
    sol = build_sol2(SOL, 0)
    sh = build_shirt(sol)
    car = build_car()
    drops = build_splash()
    ground = build_wet_ground()
    cam = build_cam(24)
    brushwork()
    TL = [(0.0, "excited"), (1.42, "shocked"), (5.2, "sad"), (7.5, "determined")]      # EXCITED carries over the cut from clip 1

    def live(t, f):
        """Not acting, so not held: the car, the spray, the puddle's rings and the water soaking into the bricks."""
        # the car: a little bounce on its springs as it hits the puddle, speed smears streaming behind it
        car.location = (lerp(-10.5, 13.0, (t - 0.3) / 1.6), LANE, ROAD_Z + 0.07 * wobble(t, 0.98, freq=16, decay=5.0) + 0.012 * math.sin(TAU * 7 * t))
        splash(drops, t, 1.03, sol_at=(SOL[0], SOL[1]), shirt_at=S.get("shirt_at"))
        ripple(S["puddle"], t, f, 1.03)
        ground.default_value = smooth(t, 1.30, 1.75)
        ground.keyframe_insert("default_value", frame=f)
    S["live"] = live
    S["puddle_hit"] = True                                        # this clip drives the puddle's rings itself

    def state(t, f):
        # twos; the hit snaps on threes. He is never frozen (brief 3): through the silence he stays stunned in place,
        # but he breathes, his flame tips move and his eyes quiver.
        S["step"] = 3 if 1.36 <= t < 2.05 else 2
        snap, creep = smooth(t, 1.5, 1.95), smooth(t, 1.95, 9.4)
        shake = 0.06 * wobble(t, 1.05, freq=34, decay=6) + (0.07 if 1.40 <= t < 1.49 else 0.0) * (1 if int(t * 24) % 2 else -1)   # a two-frame jolt on the hit
        drift = smooth(t, 0.0, 1.5)                             # the wide view is never a still: it sinks toward the road as the car comes
        p = lerp3(lerp3((-1.25, -6.7, 2.30), (-1.0, -6.35, 2.02), drift), lerp3((0.62, -3.55, 0.78), (0.85, -3.15, 0.62), creep), snap)
        cam((p[0] + shake, p[1], p[2] + 0.5 * shake), lerp3((0.3, -1.8, 0.45), (0.26, -1.45, 0.40), snap))
        hit = smooth(t, 1.36, 1.46)
        back = hit * (1 - smooth(t, 1.62, 1.95))
        sprung = wobble(t, 1.95, freq=10, decay=4.5)
        sad = smooth(t, 5.15, 5.45) * (1 - smooth(t, 7.4, 7.6))
        det = smooth(t, 7.45, 7.7)
        up = smooth(t, 3.72, 3.95) * (1 - smooth(t, 4.45, 4.75))          # a slow look up at the Narrator on "Well.", and back to the shirt
        sag = smooth(t, 3.70, 4.10) * (1 - sad) * (1 - det)
        stun = smooth(t, 2.0, 2.3) * (1 - smooth(t, 3.6, 3.8))            # the silence: small, held-in life
        act(sol, t, f, TL, wet=smooth(t, 1.40, 1.80), blinks=(0.55, 8.4),
            flicker=1.0 - 0.45 * stun + 1.2 * back,
            tip=(-0.9 * back + 0.5 * sprung, 0.8 * back - 0.4 * sad + 0.3 * det),
            look=(0.85 * hit * (1 - 0.8 * up) + 0.04 * stun * math.sin(TAU * 3.1 * t), lerp(0.5, -0.45, hit) + 0.95 * up + 0.10 * det + 0.03 * stun * math.sin(TAU * 2.3 * t)),
            yaw=-4 + 10 * hit + 4 * det,
            lean=2.0 * math.sin(TAU * 0.6 * t) * (1 - hit) + 3 * det,
            pitch=lerp(10, 0, hit) + 26 * back + 5 * sprung + 7 * up - 5 * sad - 6 * det,
            squash=idle(t) * (1 - back) + 0.20 * back - 0.06 * sprung + 0.04 * sag + 0.08 * sad - 0.05 * det
                   + antic(t, 5.2, 0.05, 0.03) + antic(t, 7.5, 0.08, 0.07) + 0.015 * stun * math.sin(TAU * 0.9 * t),
            arm_l=(-40 + 55 * (1 - hit) + 85 * back, 0),
            arm_r=hold(t, 14 * back - 16 * sad + 18 * det + 4 * wobble(t, 7.6, freq=12, decay=4)))
        S["shirt_at"] = shirt_point(sh)
        knock = wobble(t, 1.42, freq=10, decay=2.2)
        pose_shirt(sh, f, wet=smooth(t, 1.42, 1.85),
                   swing=0.07 * math.sin(TAU * 0.6 * t - 0.9) + 0.04 * math.sin(TAU * 0.33 * t) + 0.30 * wobble(t, 1.5, freq=8, decay=2.0) + 0.25 * wobble(t, 7.6, freq=9, decay=3),
                   toward=0.06 + 0.04 * math.sin(TAU * 0.4 * t + 1.0) - 0.75 * knock + 0.2 * wobble(t, 7.6, freq=8, decay=3),
                   tilt=4 * wobble(t, 1.4, freq=9, decay=2.2))
    return animate(n, state)
