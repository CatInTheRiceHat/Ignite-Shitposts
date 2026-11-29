"""Look tests for the 3D version: single frames, not film shots.  CLIPS=clips_look.py render_clip.py -- lookA out.mp4 1 dir"""


def cliplookA():
    """Sol on the corner holding the dry shirt; the camera low in front."""
    stage("look_a", 4)
    sol = build_sol2(SOL, 0)
    sh = build_shirt(sol)
    cam = build_cam(24)
    brushwork()
    ms = build_motes()

    def state(t, f):
        cam((0.45, -3.55, 0.62), (0.10, -1.35, 0.44))
        motes(ms, t)
        act(sol, t, f, [(0.0, "smug")], look=(0.2, 0.2), yaw=-6, pitch=6, squash=-0.03, arm_r=ARM_HOLD)
        pose_shirt(sh, f, wet=0.0, swing=0.05)
    return animate(4, state)


def cliplookB():
    """The same, wider and higher, the patch on the shirt: the whole corner with the awning and the flags."""
    stage("look_b", 4)
    sol = build_sol2(SOL, 0)
    sh = build_shirt(sol)
    build_car().location = (-3.4, LANE, ROAD_Z)
    cam = build_cam(24)

    def state(t, f):
        cam((2.6, -7.4, 3.3), (-0.6, 0.4, 1.5))
        act(sol, t, f, [(0.0, "shocked")], look=(0.3, -0.3), yaw=8, pitch=-2, arm_r=ARM_HOLD)
        pose_shirt(sh, f, wet=1.0)
    return animate(4, state)


def cliplookC():
    """Close on the shirt with the wet patch, Sol looking at it."""
    stage("look_c", 4)
    sol = build_sol2(SOL, 0)
    sh = build_shirt(sol)
    cam = build_cam(35)
    brushwork()
    g = build_wet_ground()
    g.default_value = 1.0

    def state(t, f):
        cam((0.95, -2.9, 0.50), (0.42, -1.40, 0.36))
        act(sol, t, f, [(0.0, "shocked")], wet=1.0, look=(0.6, -0.4), yaw=14, pitch=-2, arm_r=ARM_HOLD)
        pose_shirt(sh, f, wet=1.0)
    return animate(4, state)


def cliplookD():
    """The dry weave, close."""
    stage_weave("look_d", 4, False)
    cam = build_cam(40)

    def state(t, f):
        cam((0.6, -5.2, 1.5), (0.0, 0.6, -0.35))
    return animate(4, state)


def cliplookE():
    """The wet weave, close."""
    stage_weave("look_e", 4, True)
    cam = build_cam(40)

    def state(t, f):
        cam((0.6, -5.2, 1.5), (0.0, 0.6, -0.35))
    return animate(4, state)


def cliplookF():
    """The clear block of ice, close."""
    stage_ice("look_f", 4)
    build_ice_block()
    cam = build_cam(40)

    def state(t, f):
        cam((1.6, -8.4, 2.0), (0.0, 0.0, 0.1))
    return animate(4, state)


def cliplookG():
    """The heap of crushed ice, close."""
    stage_ice("look_g", 4)
    build_ice_heap()
    cam = build_cam(40)

    def state(t, f):
        cam((1.2, -8.6, 2.6), (0.0, 0.0, 0.0))
    return animate(4, state)
