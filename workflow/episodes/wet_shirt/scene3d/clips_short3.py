"""The 15-second lineless street short, version 3: the style and scene upgrade (../style-upgrade-brief.md, Elaine
2026-11-28, on wet-shirt-short-v2-voice.mp4). The same five shots and timing as clips_short.py (../street-short-brief.md);
what is new is in street3.py: trees and dappled leaf light, foreground branches and blown leaves, ivy, window boxes and
pots, townsfolk who are all warm orange flames, deep indigo-plum shadows with Ben-Day dots inside them, light fringing
at the frame's edge, a bold painted splash with one graphic impact frame, a sculpted shirt, a rounded car, a Dutch tilt
on the shock. exec()'d after rig.py and base.py.

Render:  SOL_EYES=working CLIPS=clips_short3.py Blender -b --factory-startup --python render_clip.py -- s1 <out.mp4>   (24 fps)
Five shots with hard cuts at 3.5, 6.0, 8.5 and 12.0 s:
  s1  0.0- 3.5  medium-wide tracking: Sol bounces along the busy sidewalk, the clean shirt held at his side
  s2  3.5- 6.0  low side shot: the blue hatchback slams through the kerb puddle, a great arc of spray
  s3  6.0- 8.5  medium close-up, camera shake: the splash hits; he flinches, indigo from the top, steam off his head
  s4  8.5-12.0  tight close-up, slow push-in: he slumps over the dripping shirt; passers-by stroll behind, out of focus
  s5 12.0-15.0  upward tilt: he puffs back up, determined, and shakes the last drops off
The townsfolk are placed by FILM time (clip time + the shot's start), so they carry on across the cuts.
No words anywhere in the picture. No outlines. Sol on twos, the camera, the car and the water on ones.
"""
from mathutils import Matrix, Vector

exec(compile(open(os.path.join(RIG_DIR, "street3.py")).read(), "street3.py", "exec"), globals())

SX = 0.30                                      # where Sol ends up standing, by the kerb puddle


def sec(s):
    return int(round(s * 30))


def antic(t, t0, down=0.07, up=0.06):
    return down * bump(t, t0 - 0.16, t0 + 0.02) - up * bump(t, t0 + 0.02, t0 + 0.22)


def hold(t, lift=0.0, fwd=0.0):
    """The arm that holds the shirt at his side: ARM_HOLD, raised by `lift` degrees and swung forward by `fwd` more."""
    return (ARM_HOLD[0] + lift, ARM_HOLD[1] + fwd)


def _short(name, n, free_shirt=False, sol_x=SX, walk=False, pools=None):
    # The little table with the tray of ice stands in the street from the first shot: the film (script V12) opens with
    # these same five shots and needs it there from shot 04. It is set back from Sol's walk, in front of the tree.
    DRESS["ice_table"] = True
    globals()["TABLE"] = (-0.80, -0.70)
    stage(name, n)
    for o in list(S["sc"].objects):                               # no chair beside it: the tree stands where the chair would
        if o.name.split(".")[0].startswith(("RIG_chair", "PRP_chair")):
            bpy.data.objects.remove(o)
    for o in list(S["sc"].objects):                               # no chalkboard by the door: whatever the angle, it ended up behind the shirt's collar (audit of film v2)
        if o.name.split(".")[0].startswith(("RIG_sign", "PRP_sign", "PRP_chalk")):
            o.hide_render = True
    dress_table()                                                 # the block is clear ice; a crate stands behind the table
    upgrade_street(walk, pools)                                              # golden-hour light, trees, the leaf gobo, ivy, window boxes, pots
    C["shirt"] = (0.74, 0.745, 0.76)                              # a lighter gray: it has to read against the gray road, and the wet patch against it
    sol = build_sol2((sol_x, SOL[1], 0), 0)
    clean_wet(sol)
    no_mark_shadows(sol)
    sh = build_shirt(None if free_shirt else sol)
    sculpt_shirt(sh)                                              # soft folds, not a flat cutout
    for o in sh["root"].children_recursive:                       # he holds the shirt itself: no hanger in this short
        if "hanger" in o.name:
            o.hide_render = True
    k = 1.6 if free_shirt else 1.25
    sh["root"].scale = (k, k, k)
    shirt_floor(sh, 0.0)                                          # its hem stops on the bricks
    seats = build_cafe_set("a", (-2.5, 1.95, 0)) + build_cafe_set("b", (2.75, 2.05, 0))      # b stands clear of the line behind the shirt
    places = {"w1": ((0, 0.55, 0), 90), "w2": ((0, 1.05, 0), -90), "w3": ((0, 0.36, 0), -90), "w4": ((0, 1.35, 0), 90),
              "s1": (seats[0], 40), "s2": (seats[1], -40), "s3": (seats[2], 40), "s4": (seats[3], -40)}
    folk = {}
    for nm, (loc, yaw) in places.items():                         # every one of them the Sol model itself, a shade softer than Sol
        tint, size, wear = FOLK3[nm]
        folk[nm] = build_folk3(nm, loc, yaw, size, wear, tint)
    return sol, sh, folk


def cam_at():
    return tuple(S["cam"][0].location)


def crowd(folk, tf, f=None):
    """The street's own life at film time tf: walkers both ways, pairs chatting at the cafe tables, heads turning to
    the splash (5.85) and drifting back to their talk (from 9.5). Everyone is turned three-quarters to the lens (as Sol
    is when he walks): side-on, the Sol model shows no face and reads as a plain dark egg (audit of v5)."""
    # The walkers pass Sol during the two wide shots (0-6 s) and are away up and down the street by the close shots:
    # in film v2 three of them met right behind the shirt at 8.2 s, one face exactly at its collar.
    # One comes the other way and passes behind him early in s1 (w3), one later and further back (w2); one he overtakes
    # walks on ahead by the wall (w4); the fourth is already up the street (w1).
    pose_folk(folk["w1"], tf, loc=(0.6 + 0.62 * tf, 0.55, 0), yaw=52, bob=1.0, blink_at_=(2.0, 7.3, 11.2), f=f)
    pose_folk(folk["w2"], tf, loc=(1.1 - 0.55 * tf, 1.05, 0), yaw=-52, bob=1.0, blink_at_=(1.1, 6.0, 10.4), f=f)
    pose_folk(folk["w3"], tf, loc=(-0.9 - 0.70 * tf, 0.36, 0), yaw=-50, bob=1.0, blink_at_=(3.0, 8.8), f=f)
    pose_folk(folk["w4"], tf, loc=(-1.3 + 0.50 * tf, 1.35, 0), yaw=54, bob=1.0, blink_at_=(0.6, 5.1, 13.0), f=f)
    turn = smooth(tf, 5.85, 6.15) * (1 - smooth(tf, 9.5, 10.6))
    for nm, base, ph in (("s1", 40, 0.0), ("s2", -40, 1.7), ("s3", 40, 0.9), ("s4", -40, 2.6)):
        talk = math.sin(TAU * 0.6 * tf + ph)
        pose_folk(folk[nm], tf, yaw=lerp(base + 6 * talk, -8 if base > 0 else 8, turn), lean=(4.0 * talk if base > 0 else -4.0 * talk) * (1 - turn),
                  bob=0.25 + 0.5 * bump(tf, 5.85, 6.25), blink_at_=(1.5 + ph, 9.0 + ph), f=f,
                  expr="surprised" if 5.95 <= tf < 8.4 else "normal")


# ================================================================ s1: the proud bounce along the sidewalk
def clips1():
    """0.0-3.5 s. Medium-wide tracking shot from in front and to his right. Sol bounces along the sunlit bricks toward
    us (he faces the way he is going), the clean gray shirt held at his side in the hand on screen right, swinging with
    each bounce (not over his head: Elaine on v4). Sparkle eyes and stars (AWE). Flame tips dancing. Folk walk by both ways behind him."""
    n = sec(3.5)
    sol, sh, folk = _short("short_1", n, sol_x=-2.4, walk=True)
    cam = build_cam(24, fstop=2.2)
    brushwork()
    # depth in front of the lens: two boughs of the kerb trees hang into the top of the frame and slide past as the
    # camera tracks; leaves blow across; sunbeams slant down behind him
    branch("s1a", (-0.95, -2.70, 1.92), (-1.30, -2.78, 1.50), seed=11, leaf=0.065, face=(-0.6, -3.8, 0.86))
    branch("s1b", (1.62, -2.72, 1.95), (1.22, -2.80, 1.52), seed=12, leaf=0.065, face=(1.7, -3.8, 0.86))
    lv = build_drift(7, 31, (0.47, -3.80, 0.86), (-0.77, -1.20, 0.66), 24, 3.5, depth=(0.9, 2.8))
    build_beams((0.47, -3.80, 0.86))
    S["live"] = lambda t, f: drift(lv, t)
    TL = [(0.0, "sparkle")]                                       # sparkle eyes, no stars: a star covered the shirt during "nice shirt"
    YAW = 46.0
    f_ = Vector((math.sin(D(YAW)), -math.cos(D(YAW)), 0))        # the way he is going
    h_ = Vector((math.cos(D(YAW)), math.sin(D(YAW)), 0))         # from his left hand to his right

    def sx_at(t):
        u = min(max(t / 3.25, 0.0), 1.0)
        return -2.4 + (SX + 2.4) * (1 - (1 - u) ** 1.7)

    def state(t, f):
        tq = math.floor(t * 12 + 1e-6) / 12.0                    # the camera rides with his held pose, so he does not judder in the frame
        cx = sx_at(tq)
        cam((cx + 1.40, -3.80, 0.86), (cx + 0.16, -1.20, 0.66))
        crowd(folk, t, f)
        x = sx_at(t)
        going = 1 - smooth(t, 3.0, 3.3)
        ph = TAU * 2.6 * t
        bob = math.sin(ph)
        act(sol, t, f, TL, blinks=(), look=(0.15, 0.45), loc=(x, SOL[1], 0),
            yaw=YAW, lean=3.0 * math.sin(ph / 2) * going, pitch=6 + 3 * bob * going,
            flicker=1.9, tip=(0.0, 0.45 * going),
            squash=0.085 * bob * going - 0.03 + antic(t, 3.2, 0.06, 0.05),
            legs=((0.05 * math.sin(ph / 2) * going, 0.035 * max(math.sin(ph / 2), 0) * going), (-0.05 * math.sin(ph / 2) * going, 0.035 * max(-math.sin(ph / 2), 0) * going)),
            arm_l=(-36 + 16 * math.sin(ph / 2) * going, 0), arm_r=hold(t, 6 + 4 * bob * going))
        # the shirt hangs from the hand at his side (Elaine on v4: "can we just make sol hold the shirt by his side not up
        # over his head") and swings with each bounce
        pose_shirt(sh, f, wet=0.0, swing=0.08 * math.sin(TAU * 0.6 * t) + 0.20 * math.sin(ph) * going,
                   toward=0.10 + 0.12 * math.sin(ph + 1.0) * going, tilt=3.0 * math.sin(ph / 2) * going, turn=22)
    return animate(n, state)


# ================================================================ s2: the hatchback and the puddle
def clips2():
    """3.5-6.0 s. Low on the road, side-on: the blue hatchback comes through from screen left, rocking on its springs,
    smears behind it; its kerb-side wheels slam through the puddle (clip 0.95) and a great painted arc of spray goes
    up toward the sidewalk, where Sol stands with his shirt at his side and sees it coming."""
    n = sec(2.5)
    sol, sh, folk = _short("short_2", n)
    car = build_hatchback3()
    sp = {}                                                       # the painted splash, made on the first frame (it needs to know where the shirt hangs)
    cam = build_cam(28, fstop=2.8)
    S["focus"] = empty("RIG_focus2", (PUD[0], PUD[1], 0.3))
    cam_ = S["sc"].camera
    cam_.data.dof.focus_object = S["focus"]
    brushwork(far=4.0, size=6.0)
    P0, T0 = (2.35, -6.25, 0.26), (0.42, -2.55, 0.70)
    fg_branch("s2r", P0, T0, 28, corner=1, d=1.35, seed=13, reach=0.50, top=0.66)
    fg_branch("s2l", P0, T0, 28, corner=-1, d=1.7, seed=14, reach=0.42, top=0.74)
    lv = build_drift(6, 32, P0, T0, 28, 2.5, depth=(1.0, 3.2))
    build_beams(P0)
    TL = [(0.0, "sparkle"), (1.30, "surprised")]
    T_HIT = 0.95
    S["puddle_hit"] = True

    def live(t, f):
        drift(lv, t)
        if "s" not in sp:
            sp["s"] = build_splash3(seed=5, sol_at=(SX, SOL[1]), shirt_at=S.get("shirt_at"), throw=1.12)
        cx = PUD[0] + 10.5 * (t - T_HIT)
        car["root"].location = (cx, LANE, ROAD_Z)
        car["rock"].location = (0, 0, 0.05 * wobble(t, T_HIT - 0.04, freq=15, decay=5) + 0.012 * math.sin(TAU * 6 * t))
        car["rock"].rotation_euler = (D(1.5) * math.sin(TAU * 5 * t), D(2.5) * wobble(t, T_HIT - 0.04, freq=13, decay=5), 0)
        splash3(sp["s"], t, f, T_HIT, cam_at())
        ripple(S["puddle"], t, f, T_HIT, strength=0.5)
    S["live"] = live

    def state(t, f):
        S["step"] = 3 if 1.25 <= t < 1.65 else 2
        shake = 0.035 * wobble(t, T_HIT, freq=30, decay=5)
        push = smooth(t, 0.0, 2.5)
        rise = smooth(t, T_HIT, T_HIT + 0.9)                      # the camera tips up after the spray
        cam((2.35 - 0.20 * push, -6.25 + 0.25 * push, 0.26 + shake), (0.42, -2.55, 0.70 + 0.45 * rise + shake))
        crowd(folk, 3.5 + t, f)
        see = smooth(t, 1.20, 1.40)
        act(sol, t, f, TL, blinks=(0.5,), look=(0.3 * (1 - see) - 0.2 * see, 0.3 - 0.5 * see),
            yaw=18 - 10 * see, pitch=7 - 3 * see + 9 * smooth(t, 2.1, 2.4), flicker=1.3,
            squash=idle(t) - 0.03 + antic(t, 1.30, 0.05, 0.05) + 0.04 * smooth(t, 2.15, 2.4),
            arm_l=(-40 + 30 * see, 0), arm_r=hold(t, 10 * (1 - see)))
        S["shirt_at"] = shirt_point(sh)
        pose_shirt(sh, f, wet=0.0, swing=0.10 * math.sin(TAU * 0.6 * t), toward=0.06 + 0.05 * math.sin(TAU * 0.4 * t))
    return animate(n, state)


# ================================================================ s3: the splash hits
def clips3():
    """6.0-8.5 s. Medium close-up from his shirt side, a short hard camera shake. The arcs of spray land on him and
    on the shirt (0.0-0.5). He flinches back and squashes down (0.18), SHOCKED: ring eyes, the cool indigo fading down
    from his flame tips. Tiny flat white steam puffs hiss off his head (0.32). The dark wet patch spreads on the shirt;
    dark wet marks on his felt. Behind him the folk at the cafe table have turned to look."""
    n = sec(2.5)
    sol, sh, folk = _short("short_3", n)
    sp = {}
    ps = build_puffs(8)
    ground = build_wet_ground()
    cam = build_cam(28, fstop=1.6)
    brushwork()
    P0, T0 = (1.42, -3.30, 0.74), (0.42, -1.42, 0.44)
    fg_branch("s3l", P0, T0, 28, corner=-1, d=0.85, seed=15, reach=0.46, top=0.66)
    build_beams(P0)
    burst = build_burst((SX, SOL[1], 0.45), P0)                   # the backdrop of the impact frame
    F_HIT = 5                                                     # the frame the water reaches him (0.167 s): ONE graphic impact frame
    TL = [(0.0, "surprised"), (0.167, "shocked")]
    S["puddle_hit"] = True

    def live(t, f):
        if "s" not in sp:
            sp["s"] = build_splash3(seed=8, scale=0.55, counts=(5, 14, 20, 16), sol_at=(SX, SOL[1]), shirt_at=S.get("shirt_at"))
        flash(f, f == F_HIT, burst)
        splash3(sp["s"], t, f, -0.52, cam_at())
        ripple(S["puddle"], t, f, -1.3, strength=0.5)
        puffs(ps, t, 0.32, (SX, SOL[1] - 0.1, 0.86))
        ground.default_value = smooth(t, 0.0, 0.5)
        ground.keyframe_insert("default_value", frame=f)
    S["live"] = live

    def state(t, f):
        S["step"] = 3 if 0.27 <= t < 0.80 else 2
        jolt = (0.06 if 0.18 <= t < 0.30 else 0.0) * (1 if int(t * 24) % 2 else -1) + 0.05 * wobble(t, 0.20, freq=30, decay=6)
        creep = smooth(t, 0.6, 2.5)
        # a Dutch tilt on the shock: the horizon tips as the water lands, rocks once, and eases part of the way back
        roll = -8.0 * smooth(t, 0.15, 0.27) * (1 - 0.42 * smooth(t, 1.1, 2.5)) - 2.5 * wobble(t, 0.24, freq=13, decay=5)
        cam((1.42 - 0.10 * creep + jolt, -3.30 + 0.10 * creep, 0.74 + 0.5 * jolt), (0.42, -1.42, 0.44 + 0.3 * jolt), roll)
        crowd(folk, 6.0 + t, f)
        hit = smooth(t, 0.15, 0.25)
        back = hit * (1 - smooth(t, 0.50, 0.95))
        sprung = wobble(t, 0.95, freq=10, decay=4.5)
        stun = smooth(t, 1.1, 1.4)
        act(sol, t, f, TL, wet=0.62 * smooth(t, 0.18, 0.60),
            flicker=1.0 + 1.3 * back - 0.4 * stun, tip=(-0.9 * back + 0.5 * sprung, 0.9 * back),
            look=(0.75 * hit + 0.04 * stun * math.sin(TAU * 3.1 * t), 0.2 - 0.6 * hit + 0.03 * stun * math.sin(TAU * 2.3 * t)),
            yaw=10 + 8 * hit, pitch=4 + 26 * back + 5 * sprung,
            squash=idle(t) * (1 - back) + 0.06 * back - 0.05 * sprung + 0.015 * stun * math.sin(TAU * 0.9 * t),
            arm_l=(-10 + 85 * back, 0), arm_r=hold(t, 16 * back))
        S["shirt_at"] = shirt_point(sh)
        knock = wobble(t, 0.20, freq=10, decay=2.2)
        pose_shirt(sh, f, wet=1.0 if f >= F_HIT else 0.0, swing=0.07 * math.sin(TAU * 0.6 * t) + 0.32 * wobble(t, 0.28, freq=8, decay=2.0),
                   toward=0.06 - 0.8 * knock, tilt=5 * wobble(t, 0.2, freq=9, decay=2.2))
    return animate(n, state)


# ================================================================ s4: the slump
def clips4():
    """8.5-12.0 s. Tight close-up, a gentle slow push-in. He sags (WORRIED, the indigo still on him) and looks down at
    the dark, dripping shirt; his eyes close (GLOOMY, 1.35) and he sinks lower, flame low and slow. Drops fall from the
    hem. Behind him, soft and out of focus in the warm light, people keep strolling by."""
    n = sec(3.5)
    sol, sh, folk = _short("short_4", n)
    ds = build_drips(9)
    ground = build_wet_ground()
    ground.default_value = 1.0
    cam = build_cam(40, fstop=1.2)
    brushwork(far=2.0, size=9.0)
    P0, T0 = (1.52, -3.55, 0.56), (0.46, -1.42, 0.37)
    fg_branch("s4l", P0, T0, 40, corner=-1, d=1.0, seed=16, reach=0.50, top=0.62)
    lv = build_drift(5, 34, P0, T0, 40, 3.5, depth=(0.9, 2.6), wind=(-0.75, 0.15, -0.03), rows=((0.62, 0.94), (-0.90, -0.55)))
    build_beams(P0)
    TL = [(0.0, "worried"), (1.35, "gloomy")]

    def live(t, f):
        drift(lv, t)
        drips(ds, t, 0.0, shirt_point(sh, x=0.0, z=TEE_TOP - TEE_LEN))
    S["live"] = live

    def state(t, f):
        push = smooth(t, 0.0, 3.5)
        cam(lerp3((1.52, -3.55, 0.56), (1.34, -3.20, 0.52), push), (0.46, -1.42, 0.37))
        crowd(folk, 8.5 + t, f)
        sag = smooth(t, 0.1, 0.9)
        low = smooth(t, 1.3, 1.9)
        act(sol, t, f, TL, wet=0.62, blinks=(0.7,),
            flicker=0.55 - 0.25 * low, tip=(0.25 * sag, 0.5 * sag + 0.3 * low),
            look=(0.75 * sag, -0.2 - 0.6 * sag),
            yaw=10 + 10 * sag, lean=3 * sag, pitch=4 - 7 * sag - 5 * low,
            squash=0.012 * math.sin(TAU * 0.35 * t) + 0.05 * sag + 0.03 * low,
            arm_l=(-40 - 6 * sag, 0), arm_r=hold(t, 2 * sag + 4 * low))       # the arm stays up as he sags, so the shirt's hem rests on the bricks, not in them
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.4 * t), toward=0.05 + 0.03 * math.sin(TAU * 0.3 * t + 1.0), tilt=-2 * sag)
    return animate(n, state)


# ================================================================ s5: he puffs back up
def clips5():
    """12.0-15.0 s. Low, tilting up from the wet bricks to him. He snaps out of it (0.35): the indigo is gone, he
    stretches tall into a bright warm flame, DETERMINED, narrowed eyes; a brisk shake (0.85-1.4) throws the last drops
    off him and the shirt; one firm bounce (1.6) and he stands set, shirt lifted, flame tips up and lively, the street
    glowing behind him."""
    n = sec(3.0)
    sol, sh, folk = _short("short_5", n)
    ground = build_wet_ground()
    ground.default_value = 1.0
    rnd = random.Random(21)
    flung = []
    for i in range(16):
        sz = rnd.uniform(0.012, 0.034)
        o = sphere(f"FX_flung{i}", "spray", (0, 0, -6), (sz, sz, sz * 1.4))
        o.visible_shadow = False
        track(o, "location")
        a = rnd.uniform(-0.75, 0.75) + (math.pi if i % 2 else 0.0)    # off to his sides, never from in front of his face (audit of film v2)
        flung.append((o, 0.88 + 0.5 * rnd.random(), (SX + 0.44 * math.cos(a) + (0.3 if i % 3 == 0 and math.cos(a) > 0 else 0), SOL[1] - 0.15, rnd.uniform(0.3, 0.8)),
                      (1.6 * math.cos(a), -rnd.uniform(0.2, 0.9), rnd.uniform(1.2, 2.6))))
    cam = build_cam(26, fstop=2.0)
    brushwork()
    P1, T1 = (0.85, -3.45, 0.31), (0.36, -1.40, 0.60)             # where the tilt ends: the boughs slide down into the frame as the camera lifts
    fg_branch("s5r", P1, T1, 26, corner=1, d=0.95, seed=17, reach=0.48, top=0.64)
    fg_branch("s5l", P1, T1, 26, corner=-1, d=1.5, seed=18, reach=0.36, top=0.76)
    lv = build_drift(6, 35, P1, T1, 26, 3.0, depth=(0.9, 2.8))
    build_beams(P1)
    TL = [(0.0, "gloomy"), (0.35, "determined")]

    def live(t, f):
        drift(lv, t)
        for o, t0, p0, v in flung:
            u = t - t0
            z = p0[2] + v[2] * u - 4.9 * u * u
            o.location = (p0[0] + v[0] * u, p0[1] + v[1] * u, z) if (u > 0 and z > 0.02) else (0, 0, -6)
    S["live"] = live

    def state(t, f):
        S["step"] = 3 if 0.35 <= t < 0.75 else 2
        tilt = smooth(t, 0.0, 1.1)
        cam((0.95 - 0.10 * tilt, -3.55 + 0.10 * tilt, 0.26 + 0.05 * tilt), (0.36, -1.40, lerp(0.10, 0.60, tilt)))
        crowd(folk, 12.0 + t, f)
        up = smooth(t, 0.33, 0.48)
        shake = smooth(t, 0.85, 0.95) * (1 - smooth(t, 1.30, 1.45))
        w = math.sin(TAU * 8.0 * t)
        act(sol, t, f, TL, wet=0.62 - 0.50 * smooth(t, 0.9, 1.5), blinks=(2.3,),
            flicker=0.4 + 1.5 * up, tip=(0.6 * shake * w, -0.5 * up),
            look=(0.6 * (1 - up) + 0.5 * smooth(t, 1.7, 2.0) * (1 - smooth(t, 2.4, 2.7)), -0.6 * (1 - up) + 0.25 * up),
            loc=(SX + 0.03 * shake * w, SOL[1], 0),
            yaw=18 * (1 - up) + 6 * up, lean=11 * shake * w, pitch=-10 * (1 - up) + 8 * up,
            squash=0.12 * (1 - up) + antic(t, 0.35, 0.10, 0.12) - 0.05 * up + 0.03 * shake * math.sin(TAU * 16 * t)
                   + 0.08 * bump(t, 1.50, 1.62) - 0.07 * bump(t, 1.62, 1.80) + 0.012 * math.sin(TAU * 0.45 * t),
            arm_l=(-40 + 62 * up, 0), arm_r=hold(t, 8 * (1 - up) + 16 * up + 6 * wobble(t, 1.62, freq=12, decay=4)))
        pose_shirt(sh, f, wet=1.0, swing=0.05 * math.sin(TAU * 0.5 * t) + 0.5 * shake * w + 0.3 * wobble(t, 1.62, freq=9, decay=3),
                   toward=0.06 + 0.3 * shake * math.sin(TAU * 8 * t + 1.5), tilt=6 * shake * w)
    return animate(n, state)
