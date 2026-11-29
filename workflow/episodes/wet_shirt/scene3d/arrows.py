"""Light rays for the 3D wet-shirt film (script V12), as paths in the scene (2026-11-28). exec()'d by export_arrows.py after the
clip is built; export_arrows.py projects each path through the clip's camera for every frame and
overlays/draw_arrows.py draws clean 2D arrows along them over the rendered clip.

TRACKS[clip] is a list of functions t -> None or {"pts": [(x, y, z), ...] tail to head, "alpha": 0..1,
"width": metres, "rgb": (r, g, b), "clamp": (min px, max px)}.
Colours: light at full strength is gold; light that has been partly absorbed is amber, then bronze, and thinner.
"""
GOLD, AMBER, BRONZE = (255, 212, 71), (201, 138, 46), (122, 85, 36)


def _along(path, a, b, n=14):
    """n points along the polyline `path` between arc lengths a and b."""
    seg = [math.dist(path[i], path[i + 1]) for i in range(len(path) - 1)]
    out = []
    for k in range(n):
        s = min(max(a + (b - a) * k / (n - 1), 0.0), sum(seg) - 1e-6)
        i = 0
        while s > seg[i]:
            s -= seg[i]
            i += 1
        out.append(lerp3(path[i], path[i + 1], s / seg[i]))
    return out


def _len(path):
    return sum(math.dist(path[i], path[i + 1]) for i in range(len(path) - 1))


def _fade(u, a=0.15, b=0.2):
    return smooth(u, 0.0, a) * (1 - smooth(u, 1 - b, 1.0))


def stream(path, period, phase, t0, t1, length, width, rgb=GOLD, clamp=(13, 30), grow=True):
    """An arrow that runs along `path` again and again (once per `period`), between t0 and t1."""
    L = _len(path)

    def fn(t):
        if t < t0 or t > t1 + 0.4:
            return None
        u = ((t - t0) / period + phase) % 1.0
        head = (length + (L - length) * u) if grow else L * u
        return {"pts": _along(path, max(head - length, 0.0), head), "alpha": _fade(u) * smooth(t, t0, t0 + 0.3) * (1 - smooth(t, t1, t1 + 0.4)),
                "width": width, "rgb": rgb, "clamp": clamp}
    return fn


def once(path, t0, dur, length, width, colours, clamp=(11, 28), hold=0.0):
    """One arrow that travels the whole of `path` once, starting at t0 and taking `dur` seconds. `colours` is one
    (rgb, width factor) per leg of the path: the arrow takes the colour of the leg its head is on."""
    L = _len(path)
    seg = [math.dist(path[i], path[i + 1]) for i in range(len(path) - 1)]

    def fn(t):
        if t < t0 or t > t0 + dur + hold:
            return None
        u = min((t - t0) / dur, 1.0)
        head = length * 0.6 + (L - length * 0.6) * u
        s, i = head, 0
        while i < len(seg) - 1 and s > seg[i]:
            s -= seg[i]
            i += 1
        rgb, wf = colours[min(i, len(colours) - 1)]
        tail = max(head - length, sum(seg[:i]) - 0.35 * length)          # the arrow's tail does not drag far round a corner
        return {"pts": _along(path, max(tail, 0.0), head), "alpha": smooth(u, 0.0, 0.06) * (1 - smooth((t - t0) / (dur + hold), 0.88, 1.0)),
                "width": width * wf, "rgb": rgb, "clamp": clamp}
    return fn



TRACKS = {}
