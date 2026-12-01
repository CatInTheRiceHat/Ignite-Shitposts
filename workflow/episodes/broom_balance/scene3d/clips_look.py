"""Look tests for the tower: single frames, not film shots.  CLIPS=clips_look.py render_clip.py -- lookA out.mp4 1 dir"""
LISTEN = (0.12, 0.50)


def _look(name, cam_p, cam_t, lens=24, expr="normal", head_up=True, yaw=0.0, pitch=4.0, lean=(0.05, 0.0), fstop=2.2, brush=True, arm=(0, 0)):
    stage_tower(name, 4)
    sol = build_hero()
    br = build_broom()
    cam = build_cam(lens, fstop=fstop)
    if brush:
        brushwork()

    def state(t, f):
        cam(cam_p, cam_t)
        act(sol, t, f, [(0.0, expr)], look=(0.3, 0.6), yaw=yaw, pitch=pitch, arm_r=arm, flicker=0.35)
        pose_hat(sol["hat"], 0, 0)
        put_broom(br, hand_at(sol), lean_axis(*lean), head_up)
    return animate(4, state)


def cliplookA():
    """Front medium on Sol balancing the broom heavy end up; the north wall and its arch of light behind him."""
    return _look("look_a", (0.5, -3.0, 0.9), (0.2, 0.0, 0.95), 24, "amazed")


def cliplookB():
    """From the west side, wide: the window, the bench, the whole room."""
    return _look("look_b", (-2.4, -1.9, 1.6), (0.6, 0.3, 0.9), 18, "joy")


def cliplookC():
    """Outside, high beside the tower: the start of the fly-in."""
    return _look("look_c", (1.5, -13.0, 6.0), (0.0, -3.2, 1.6), 24, "smug", fstop=None)


def cliplookD():
    """Close on his face and hat, from the front and a little above: is the brim clear of his eyes?"""
    return _look("look_d", (0.25, -1.7, 1.15), (0.05, 0.0, 0.62), 32, "awe")


def cliplookE():
    """Over his shoulder from behind, looking up the handle at the beam, the stars and the window."""
    return _look("look_e", (-0.35, 0.95, 0.42), (0.45, -0.6, 1.75), 20, "determined", head_up=False)


def cliplookF():
    """From the east, looking west: the cauldron, the shelf, the lantern."""
    return _look("look_f", (2.3, -1.6, 1.2), (-0.8, 0.5, 0.9), 20, "startled")


def cliplookG():
    """Straight down on the middle of the room: where does the sun fall?"""
    return _look("look_g", (0.0, -0.4, 3.5), (0.0, 0.3, 0.0), 14, "idea", fstop=None, brush=False)
