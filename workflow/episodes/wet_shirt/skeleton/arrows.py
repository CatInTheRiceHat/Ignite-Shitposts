"""Light rays for the wet-shirt episode, as paths in the scene (2026-11-28). exec()'d by export_arrows.py after the
clip is built; export_arrows.py projects each path through the clip's camera for every frame and
overlays/draw_arrows.py draws clean 2D arrows along them over the painted clip.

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


# ---------------------------------------------------------------- clip 4a: sunlight comes down onto the dry cloth of his tee
def _tracks4a():
    """They land on the gray cloth beside his face (the painted push-in ends there) and come in from the upper right,
    so none crosses his face."""
    tr = []
    for k, (x, z) in enumerate(((0.285, 0.235), (0.325, 0.155), (0.250, 0.115))):
        h = (SOL[0] + x, SOL[1] - 0.22, z)
        a = (h[0] + 0.20, h[1] - 0.12, h[2] + 0.27)
        tr.append(stream([a, h], 1.1, k / 3.0, 2.2, 4.3, 0.13, 0.022, clamp=(12, 26), grow=False))
    return tr


# ---------------------------------------------------------------- clip 4b: the dry weave scatters sunlight straight back
def _tracks4b():
    tr = []
    hits = ((0.25, 4.2, 0.37), (1.75, 5.2, 0.37), (1.25, 3.2, 0.37), (2.75, 4.2, 0.37))
    outs = (((-0.9, 0.2, 1.5), (0.5, -0.3, 1.7)), ((0.2, 0.5, 1.7), (1.2, 0.0, 1.3)), ((-0.6, -0.4, 1.6), (0.9, 0.3, 1.5)), ((0.0, 0.3, 1.8), (1.1, -0.2, 1.4)))
    P = 2.6
    for k, (h, oo) in enumerate(zip(hits, outs)):
        a = (h[0] - 1.5, h[1] - 0.5, h[2] + 2.3)
        ph = k / 4.0

        def fin(t, a=a, h=h, ph=ph):
            if t < 0.15:
                return None
            u = ((t - 0.15) / P + ph) % 1.0
            if u > 0.5:
                return None
            L = math.dist(a, h)
            head = 0.9 + (L - 0.9) * (u / 0.5)
            return {"pts": _along([a, h], head - 0.9, head), "alpha": smooth(u, 0.0, 0.07) * (1 - smooth(u, 0.46, 0.5)) * smooth(t, 0.15, 0.5),
                    "width": 0.14, "rgb": GOLD, "clamp": (14, 30)}
        tr.append(fin)
        for o in oo:
            b = (h[0] + o[0], h[1] + o[1], h[2] + o[2])

            def fout(t, h=h, b=b, ph=ph):
                if t < 0.15:
                    return None
                u = ((t - 0.15) / P + ph) % 1.0
                if u < 0.44:
                    return None
                v = (u - 0.44) / 0.56
                L = math.dist(h, b)
                head = 0.35 + (L - 0.35) * min(v / 0.75, 1.0)
                return {"pts": _along([h, b], max(head - 0.95, 0.0), head), "alpha": smooth(v, 0.0, 0.08) * (1 - smooth(v, 0.72, 1.0)) * smooth(t, 0.4, 0.8),
                        "width": 0.14, "rgb": GOLD, "clamp": (14, 30)}
            tr.append(fout)
    return tr


# ---------------------------------------------------------------- clip 5: with water in the gaps the light sinks deep
def _tracks5():
    tr = []
    Y = -0.3
    for k, x in enumerate((-0.25, 0.75, 0.25)):
        a = (x - 0.95, Y, WTOP + 1.25)
        e = (x - 0.10, Y, WTOP)                      # where it enters the water: it bends a little, no bounce off the top
        d = (x + 0.00, Y, -0.72)                     # deep: the top of a yarn in the lower layer
        t0 = 0.5 + 0.55 * k
        path = [a, e, d]
        tr.append(stream(path, 3.0, 0.0, t0, 6.9, 0.85, 0.11, clamp=(13, 28)))
        for sgn in (-1, 1):                          # what little is scattered down there is already dimmer
            b = (d[0] + sgn * 0.42, Y, d[2] + 0.20 - 0.08 * sgn)

            def fo(t, d=d, b=b, t0=t0):
                if t < t0:
                    return None
                u = ((t - t0) / 3.0) % 1.0
                if u < 0.86 and t < t0 + 2.5:
                    return None
                v = ((u - 0.86) % 1.0) / 0.5
                if v > 1:
                    return None
                L = math.dist(d, b)
                head = 0.15 + (L - 0.15) * min(v / 0.7, 1.0)
                return {"pts": _along([d, b], max(head - 0.4, 0.0), head), "alpha": smooth(v, 0.0, 0.1) * (1 - smooth(v, 0.6, 1.0)) * (1 - smooth(t, 6.9, 7.2)),
                        "width": 0.075, "rgb": AMBER, "clamp": (9, 18)}
            tr.append(fo)
    return tr


# ---------------------------------------------------------------- clip 7: turned back at the water's surface, again and again
def _tracks7():
    """A stream of arrows runs along one zigzag: up from the fibres to the underside of the water's surface, turned
    back down to a yarn, up again, back again. Each arrow takes the colour of the leg its head is on."""
    Y = -0.3
    tr = []
    x0 = -1.10
    path = [(x0, Y, -0.42), (x0 + 0.42, Y, WTOP), (x0 + 0.98, Y, 0.14), (x0 + 1.44, Y, WTOP), (x0 + 1.98, Y, 0.14), (x0 + 2.32, Y, WTOP - 0.12)]
    cols = [(GOLD, 1.0), (GOLD, 1.0), (AMBER, 0.82), (AMBER, 0.82), (BRONZE, 0.62)]
    L = _len(path)
    seg = [math.dist(path[i], path[i + 1]) for i in range(len(path) - 1)]
    DUR, GAP, LEN = 3.6, 0.72, 0.50

    def mk(k):
        def fn(t):
            if t < 0.5:
                return None
            u = ((t - 0.5 - GAP * k) / DUR)
            if u < 0:
                return None
            u = u % 1.0
            head = LEN * 0.5 + (L - LEN * 0.5) * u
            s, i = head, 0
            while i < len(seg) - 1 and s > seg[i]:
                s -= seg[i]
                i += 1
            rgb, wf = cols[i]
            return {"pts": _along(path, max(head - LEN, 0.0), head), "alpha": smooth(u, 0.0, 0.05) * (1 - smooth(u, 0.9, 1.0)) * (1 - smooth(t, 7.0, 7.4)),
                    "width": 0.12 * wf, "rgb": rgb, "clamp": (10, 28)}
        return fn
    for k in range(5):
        tr.append(mk(k))
    return tr


# ---------------------------------------------------------------- clip 8: dry against wet on the tee he is wearing
def _tracks8():
    tr = []
    dry = (SOL[0] + 0.20, SOL[1] - 0.27, 0.155)
    wet = (SOL[0] - 0.17, SOL[1] - 0.28, 0.150)
    for h in (dry, wet):                             # the same sunlight lands on both sides
        side = 1 if h[0] > SOL[0] else -1
        for k, dz in enumerate((0.03, -0.03)):
            hh = (h[0] + (0.06 if k else -0.02) * side, h[1], h[2] + dz)
            a = (hh[0] + 0.30 * side, hh[1] - 0.25, hh[2] + 0.40)                # from the outer upper side, clear of his face
            tr.append(stream([a, hh], 1.5, k / 2.0, 0.3, 4.3, 0.20, 0.034, clamp=(13, 26), grow=False))
    for k, o in enumerate(((0.44, -0.25, 0.22), (0.50, -0.20, 0.00), (0.34, -0.30, 0.42), (0.40, -0.30, -0.14))):   # four bright ones leave the dry cloth
        b = (dry[0] + o[0], dry[1] + o[1], dry[2] + o[2])
        tr.append(stream([dry, b], 1.5, k / 4.0, 0.8, 4.3, 0.24, 0.036, clamp=(14, 28)))
    b = (wet[0] - 0.40, wet[1] - 0.2, wet[2] + 0.10)                                                                # one faint one leaves the patch
    tr.append(stream([wet, b], 2.2, 0.3, 1.1, 4.3, 0.16, 0.016, rgb=BRONZE, clamp=(7, 11)))
    return tr


TRACKS = {"4a": _tracks4a, "4b": _tracks4b, "5": _tracks5, "7": _tracks7, "8": _tracks8}
