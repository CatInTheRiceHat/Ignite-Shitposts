"""Look tests for film v2: the dressed tower from a few cameras, and the broom on his arm close up."""
OUT = (2, 0)


def _test(name, campos, tgt, lens=22, arm=(6, 24), inset=0.62, yaw=0, fstop=2.8):
    n = sec(4.0)
    stage_tower(name, n, fallen=True)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(lens, fstop=fstop)
    brushwork()

    def state(t, f):
        cam(campos, tgt)
        act(sol, t, f, [(0.0, "normal")], flicker=0.35, look=(0.1, 0.4), yaw=yaw, pitch=6, squash=idle(t), arm_l=(-30, 0), arm_r=arm)
        pose_hat(sol["hat"], 0, 0)
        stand_on_nub(br, sol, lean_axis(0.03 * math.sin(TAU * 0.3 * t), 0.0), head_up=True, inset=inset)
    return animate(n, state)


def clipta():                                                     # front, medium: north window behind him
    return _test("ta", (0.25, -2.9, 0.85), (0.15, 0.0, 0.95), 22)


def cliptb():                                                     # close on the arm and the broom's foot
    return _test("tb", (0.75, -1.25, 0.62), (0.42, 0.0, 0.50), 50, fstop=None)


def cliptc():                                                     # wide, low, three-quarter from the south-west: bench, cauldron, north window
    return _test("tc", (-1.9, -2.5, 0.45), (0.3, 0.3, 1.2), 18)


def cliptd():                                                     # from the north-east looking south-west: the south window, the bookcase, the sweeper
    return _test("td", (1.5, 2.2, 1.3), (-0.4, -0.6, 0.8), 18, yaw=140)
