"""Film v2 of the broom film (2026-11-30): the tower comes alive, and the broom really stands on his arm.
exec()'d by render_clip.py after tower.py. The second half of the file is the three graphic cards of the anime energy layer.

Elaine, 2026-11-30: "shit is super boring when the background doesnt have stuff going on take for example the grey
shirt one i had to regnerate it with trees and a cool setting because of this", and "the broom is also like floating on
sol's hand which doesnt make sense".

What this adds to the room (stage_tower() calls dress_life()):
  - a second tall arched window in the NORTH wall, behind Sol in every shot filmed from the south: the evening sky
    opposite the sun (peach low down, teal above), a pale moon, far hills with a little lit tower on one, clouds that
    drift, birds that cross, and tree tops just outside that sway;
  - a tree outside the south window too, and its leaves as moving dapples in the sunbeam (the kit's leaf gobo);
  - jar lanterns hung on twine from the ceiling, swinging a little, their flames flickering;
  - fireflies wandering through the shady parts of the room;
  - steam curling up off the cauldron;
  - a bookcase of coloured books on the west wall; a third tiny Sol sweeping the floor in front of it.
Everything that hangs is tied to the ceiling; nothing here is on the line straight behind Sol's face at rug height.

The broom on his arm: nub_top() finds the real surface of his arm nub under the broom (a ray onto the arm's own mesh,
on the pose of that frame) and stand_on_nub() presses the broom's foot a little way into it, with a small soft pool of
shade round the foot. hand_at() (tower.py) guessed the height from an empty and left air under the broom.
"""
C.update({
    "hill_n1": (0.34, 0.50, 0.56), "hill_n2": (0.48, 0.62, 0.68), "castle": (0.50, 0.50, 0.66), "glass_j": (0.99, 0.84, 0.52),
    "wax": (0.98, 0.93, 0.80), "case": (0.52, 0.33, 0.24), "case_d": (0.38, 0.24, 0.20),
    "bk1": (0.80, 0.30, 0.30), "bk2": (0.24, 0.56, 0.60), "bk3": (0.90, 0.66, 0.24), "bk4": (0.50, 0.40, 0.76), "bk5": (0.94, 0.52, 0.34),
    "bk6": (0.40, 0.62, 0.36), "bk7": (0.94, 0.86, 0.70),
})
SURF.update({
    "hill_n1": {"kind": "flat"}, "hill_n2": {"kind": "flat"}, "castle": {"kind": "flat"},
    "wax": {"kind": "gouache", "dab": 0.06, "dab_scale": 9.0},
    "case": {"kind": "gouache", "dab": 0.20, "dab_scale": 3.0, "streak": (30.0, 30.0, 3.0)},
    "case_d": {"kind": "gouache", "dab": 0.18, "dab_scale": 3.0, "streak": (30.0, 30.0, 3.0)},
    "glass_j": {"kind": "gouache", "dab": 0.06, "dab_scale": 9.0, "toon": {"shadow": (0.86, 0.76, 0.80), "mid": (0.96, 0.92, 0.92), "crevice": 0.0,
                                                                        "glow": ((1.0, 0.80, 0.40), 0.55, 0.0, 0.0, 0.10, 0.20)}},
})
for _k in ("bk1", "bk2", "bk3", "bk4", "bk5", "bk6", "bk7"):
    SURF[_k] = {"kind": "gouache", "dab": 0.14, "dab_scale": 6.0}


def gradient_material(name, stops, z0, z1, strength=1.0):
    """Flat colour that changes up the object's own Z, from z0 to z1: stops = [(0..1, rgb), ...]. No shading."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = z0, z1
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr_ = ramp.color_ramp
    cr_.elements[0].position, cr_.elements[0].color = stops[0][0], _lin(stops[0][1])
    cr_.elements[1].position, cr_.elements[1].color = stops[1][0], _lin(stops[1][1])
    for p, c in stops[2:]:
        cr_.elements.new(p).color = _lin(c)
    nt.links.new(mr.outputs["Result"], ramp.inputs[0])
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = strength
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    return m


def disc(name, material, loc, r, facing=(0, -1, 0), seg=40):
    """A flat disc of one material, turned to face along `facing`."""
    f = Vector(facing).normalized()
    a = f.cross(ZUP)
    a = a.normalized() if a.length > 1e-6 else Vector((1, 0, 0))
    b = a.cross(f)
    verts = [(0, 0, 0)] + [tuple(a * (r * math.cos(TAU * k / seg)) + b * (r * math.sin(TAU * k / seg))) for k in range(seg)]
    o = raw_mesh(name, verts, [(0, 1 + k, 1 + (k + 1) % seg) for k in range(seg)], material, smooth=False, loc=loc)
    o.visible_shadow = False
    return o


# ================================================================ the north window and what is seen through it
def build_north_window():
    yi, yo = math.sqrt(R_IN ** 2 - NWIN_HW ** 2), R_IN + WALL_T
    for tag, y in (("in", yi - 0.03), ("out", yo + 0.02)):
        pts = [(-NWIN_HW - 0.02, y, NWIN_SILL)] + [((NWIN_HW + 0.02) * math.cos(a), y, NWIN_SPRING + (NWIN_HW + 0.02) * math.sin(a))
                                                  for a in [math.pi - math.pi * k / 16 for k in range(17)]] + [(NWIN_HW + 0.02, y, NWIN_SILL)]
        limb("ENV_nwin_trim_" + tag, "stone_l", pts, 0.07, 0.07, seg=8)
    box("ENV_nwin_sill", "stone_l", (0, (yi + yo) / 2, NWIN_SILL - 0.04), (2 * NWIN_HW + 0.30, WALL_T + 0.34, 0.09))
    rnd = random.Random(17)                                       # ivy has found this one as well, mostly up its east side
    lv = {"leaf_d": [], "leaf_m": [], "leaf_l": []}
    for i in range(170):
        if rnd.random() < 0.45:
            a = rnd.uniform(-0.1, math.pi * 0.62)
            rr = NWIN_HW + rnd.uniform(0.03, 0.36)
            c = Vector((rr * math.cos(a), 0, NWIN_SPRING + rr * math.sin(a)))
        else:
            c = Vector(((NWIN_HW + rnd.uniform(0.03, 0.34)) * (1 if rnd.random() < 0.8 else -1), 0, rnd.uniform(NWIN_SILL - 0.5, NWIN_SPRING + 0.2)))
        c.y = math.sqrt(max(R_IN ** 2 - c.x ** 2, 0.01)) - 0.03
        d = Vector((rnd.gauss(0, 1), 0, rnd.gauss(0, 1) - 0.4)).normalized()
        lv[rnd.choice(("leaf_d", "leaf_m", "leaf_m", "leaf_l"))].append((c, d, Vector((rnd.gauss(0, 0.3), -1, rnd.gauss(0, 0.3))), rnd.uniform(0.10, 0.17), rnd.uniform(0.07, 0.11)))
    for key, items in lv.items():
        leaves_mesh("ENV_nivy_" + key, key, items)


def build_tree_top(name, x, y, z, R, seed):
    cone("ENV_ntrunk_" + name, "bark", (x, y, SHAFT), 0.55, 0.26, z - SHAFT)
    return build_canopy(name, (x, y, z), R, seed)


def build_views():
    """North: the evening sky away from the sun (a far card: peach at the horizon, teal above), a pale moon, hills, a
    small lit tower on one of them, clouds, tree tops close outside the window. South: a tree beside the window and two
    clouds in the bright sky. Clouds drift; the tree tops sway (S["canopies"])."""
    sky = gradient_material("M3_nsky", [(0.0, (0.99, 0.78, 0.62)), (0.10, (0.99, 0.84, 0.70)), (0.26, (0.70, 0.86, 0.86)), (0.55, (0.30, 0.58, 0.80)),
                                        (1.0, (0.14, 0.32, 0.66))], -14.0, 150.0)
    o = raw_mesh("ENV_nsky", [(-520, 178, -70), (520, 178, -70), (520, 178, 260), (-520, 178, 260)], [(0, 1, 2, 3)], sky, smooth=False)
    o.visible_shadow = False
    disc("ENV_moon", emit_material("M3_moon_n", (1.0, 0.97, 0.86), 1.5), (-13, 176, 37), 6.5)
    disc("ENV_moon_halo", emit_material("M3_moon_halo", (1.0, 0.95, 0.80), 1.0, 0.16), (-13, 176.5, 37), 11.0)
    sphere("ENV_nhill_a", "hill_n2", (-70, 158, SHAFT - 12), (95, 40, 36))
    sphere("ENV_nhill_b", "hill_n1", (62, 132, SHAFT - 12), (80, 36, 30))
    sphere("ENV_nhill_c", "hill_n1", (-18, 104, SHAFT - 10), (50, 26, 14))
    hx, hy, hz = 50.0, 118.0, SHAFT + 15.5                         # the little tower on the nearer hill, its windows lit
    cone("ENV_far_tower", "castle", (hx, hy, hz - 2), 2.3, 1.9, 11.0)
    cone("ENV_far_tower_roof", "roof", (hx, hy, hz + 9), 3.0, 0.05, 5.0)
    win = emit_material("M3_far_win", (1.0, 0.80, 0.40), 2.2)
    for i, (dx, dz) in enumerate(((-0.6, 6.4), (0.7, 3.6), (-0.3, 1.2))):
        raw_mesh(f"ENV_far_win{i}", [(hx + dx - 0.34, hy - 2.35, hz + dz), (hx + dx + 0.34, hy - 2.35, hz + dz), (hx + dx + 0.34, hy - 2.35, hz + dz + 1.1),
                                     (hx + dx - 0.34, hy - 2.35, hz + dz + 1.1)], [(0, 1, 2, 3)], win, smooth=False).visible_shadow = False
    for i, (x, y, z, R) in enumerate(((-3.3, 7.3, 0.9, 2.2), (3.7, 8.3, 0.1, 2.6), (-9.5, 13.0, 1.6, 3.6), (9.0, 15.5, 2.4, 3.9), (0.8, 13.5, -3.4, 3.3))):
        build_tree_top(f"n{i}", x, y, z, R, 80 + i)
    for i, (x, y, z, R) in enumerate(((4.4, -8.4, 1.9, 2.5), (-5.2, -9.6, 0.2, 3.0))):
        build_tree_top(f"s{i}", x, y, z, R, 90 + i)
    clouds = []
    for i, (x, y, z, s, sp) in enumerate(((-34, 120, 30, 8.5, 1.5), (30, 146, 52, 12.0, 1.1), (6, 150, 17, 7.0, 1.9),
                                          (-60, -150, 34, 12.0, 1.6), (48, -175, 52, 14.0, 1.2))):
        e = build_cloud(f"v{i}", (x, y, z), s, 30 + i)
        track(e, "location")
        clouds.append((e, (x, y, z), sp))

    def life(t, f):
        for e, (x, y, z), sp in clouds:
            e.location = (x + sp * t, y, z + 0.25 * math.sin(TAU * 0.05 * t + x))
        for cn, loc, sc_, ph in S.get("canopies", []):
            sw = math.sin(TAU * 0.30 * t + ph)
            sw2 = math.sin(TAU * 0.71 * t + 1.7 * ph)
            cn.location = (loc[0] + 0.07 * sc_[0] * sw + 0.02 * sw2, loc[1], loc[2] + 0.02 * sw2)
            cn.scale = (sc_[0] * (1 + 0.025 * sw), sc_[1], sc_[2] * (1 - 0.018 * sw))
    S["always"].append(life)


def build_birds(tag, n, start, vel, period, phase=0.0, span=1.5):
    """A small flock crossing the sky again and again: flat dark shapes, each two wings on a hinge, in a loose V."""
    m = emit_material("M3_bird", (0.20, 0.15, 0.34), 1.0)
    v = Vector(vel)
    head = math.atan2(v.y, v.x)
    side = Vector((-v.y, v.x, 0)).normalized()
    fwd = v.normalized()
    rnd = random.Random(hash(tag) % 1000)
    flock = []
    for i in range(n):
        k = (i + 1) // 2 * (1 if i % 2 else -1)
        off = side * (1.9 * k) - fwd * (1.5 * abs(k)) + Vector((0, 0, rnd.uniform(-0.5, 0.5)))
        root = empty(f"RIG_bird_{tag}{i}", (0, 0, -80), rot=(0, 0, head))
        track(root, "location")
        wings = []
        for s in (-1, 1):
            h = empty(f"RIG_bird_{tag}{i}_{s}", (0, 0, 0), parent=root)
            track(h, "rotation_euler")
            w = raw_mesh(f"FX_bird_{tag}{i}_{s}", [(0.22, 0, 0), (-0.20, 0, 0), (-0.02, s * span * 0.5, 0), (0.10, s * span * 0.28, 0)], [(0, 3, 2, 1)], m, parent=h, smooth=False)
            w.visible_shadow = False
            wings.append((h, s))
        flock.append((root, off, wings, rnd.uniform(0, TAU), rnd.uniform(2.6, 3.4)))

    def life(t, f):
        u = (t + phase) % period
        for root, off, wings, ph, rate in flock:
            p = Vector(start) + v * u + off
            root.location = (p.x, p.y, p.z + 0.25 * math.sin(TAU * 0.4 * t + ph))
            a = D(8) + D(34) * math.sin(TAU * rate * t + ph)
            for h, s in wings:
                h.rotation_euler = (s * a, 0, 0)
    S["always"].append(life)


# ================================================================ inside: light that swings, things that drift
JARS = ((238, 1.55, 2.55), (300, 1.75, 2.80), (128, 1.95, 2.35), (62, 2.05, 2.70), (158, 1.25, 2.95), (20, 1.65, 2.90), (206, 2.25, 2.45), (92, 2.45, 2.90))


def build_jars(lights=(0, 3)):
    """Jar lanterns on twine from the ceiling: each swings a little on its own knot and its flame flickers. Two of them
    throw real light. (They hang; nothing floats.)"""
    flame = emit_material("M3_jar_flame", (1.0, 0.86, 0.48), 2.6)
    glow = emit_material("M3_jar_glow", (1.0, 0.72, 0.32), 1.0, 0.24, soft=True)
    jars = []
    for i, (ang, r, z) in enumerate(JARS):
        x, y = polar(r, ang)[:2]
        piv = empty(f"RIG_jar{i}", (x, y, CEIL - 0.02))
        track(piv, "rotation_euler")
        L = CEIL - 0.02 - z
        rod(f"PRP_jar_twine{i}", "twine", (0, 0, 0), (0, 0, -L + 0.14), 0.007, parent=piv)
        lathe(f"PRP_jar{i}", "glass_j", [(0.0, -0.13), (0.070, -0.125), (0.092, -0.06), (0.092, 0.04), (0.060, 0.10), (0.050, 0.13), (0.058, 0.14)], seg=18,
              parent=piv, loc=(0, 0, -L))
        torus(f"PRP_jar_neck{i}", "twine", (0, 0, -L + 0.125), 0.054, 0.010, parent=piv)
        fl = sphere(f"FX_jar_flame{i}", "iron", (0, 0, -L - 0.03), (0.030, 0.030, 0.050), parent=piv)
        fl.data.materials[0] = flame
        fl.visible_shadow = False
        track(fl, "scale")
        gl = sphere(f"FX_jar_glow{i}", "iron", (0, 0, -L - 0.02), (0.26, 0.26, 0.26), parent=piv)
        gl.data.materials[0] = glow
        gl.visible_shadow = False
        track(gl, "scale")
        lamp = None
        if i in lights:
            ld = bpy.data.lights.new(f"LGT_jar{i}", 'POINT')
            ld.energy, ld.color, ld.shadow_soft_size = 30.0, (1.0, 0.76, 0.46), 0.10
            ld.use_shadow = False                                 # a swinging light with shadows re-draws its shadow maps every frame: the draft ran ten times slower
            lamp = link(bpy.data.objects.new(f"LGT_jar{i}", ld), piv)
            lamp.location = (0, 0, -L - 0.02)
            S["keys"].append((ld, "energy"))
        jars.append((piv, fl, gl, lamp, 1.3 * i))

    def life(t, f):
        for piv, fl, gl, lamp, ph in jars:
            piv.rotation_euler = (D(3.6) * math.sin(TAU * 0.31 * t + ph), D(3.0) * math.sin(TAU * 0.27 * t + 1.9 * ph), 0)
            k = 1 + 0.16 * math.sin(TAU * 3.1 * t + ph) + 0.10 * math.sin(TAU * 7.3 * t + 2 * ph)
            fl.scale = (0.030 * (2 - k), 0.030 * (2 - k), 0.050 * k)
            g = 0.26 * (1 + 0.07 * math.sin(TAU * 3.1 * t + ph))
            gl.scale = (g, g, g)
            if lamp is not None:
                lamp.data.energy = 30.0 * (1 + 0.18 * math.sin(TAU * 3.1 * t + ph) + 0.08 * math.sin(TAU * 7.3 * t))
    S["always"].append(life)


def build_fireflies(n=16, seed=21):
    """Fireflies wandering in the shade near the walls and under the beams, each glowing and dimming on its own time.
    None comes within arm's reach of the middle of the rug (they would cross his face)."""
    rnd = random.Random(seed)
    core = emit_material("M3_fly", (0.96, 1.0, 0.56), 3.0)
    halo = emit_material("M3_fly_halo", (0.86, 1.0, 0.50), 1.0, 0.30, soft=True)
    flies = []
    for i in range(n):
        a, r, z = rnd.uniform(0, TAU), rnd.uniform(1.55, 2.85), rnd.uniform(0.35, 2.7)
        root = empty(f"RIG_fly{i}", (r * math.cos(a), r * math.sin(a), z))
        track(root, "location", "scale")
        for nm, mt, s in (("c", core, 0.014), ("h", halo, 0.060)):
            o = sphere(f"FX_fly{i}{nm}", "iron", (0, 0, 0), (s, s, s), parent=root)
            o.data.materials[0] = mt
            o.visible_shadow = False
        flies.append((root, (r * math.cos(a), r * math.sin(a), z), rnd.uniform(0, TAU), rnd.uniform(0.10, 0.22), rnd.uniform(0.16, 0.34)))

    def life(t, f):
        for root, (x, y, z), ph, sp, amp in flies:
            root.location = (x + amp * math.sin(TAU * sp * t + ph) + 0.06 * math.sin(TAU * 0.9 * t + 2 * ph),
                             y + amp * math.cos(TAU * 0.8 * sp * t + 1.3 * ph), z + 0.6 * amp * math.sin(TAU * 1.3 * sp * t + 2.1 * ph))
            k = 0.35 + 0.65 * max(math.sin(TAU * 0.33 * t + ph), 0.0) ** 1.5
            root.scale = (k, k, k)
    S["always"].append(life)


def build_steam(n=6):
    """Pale green steam curling up off the brew: soft round shapes that rise, swell, lean on the draught and thin away."""
    cx, cy = CAUL
    m = emit_material("M3_steam", (0.74, 1.0, 0.80), 1.0, 0.20, soft=True)
    puffs = []
    for i in range(n):
        o = sphere(f"FX_steam{i}", "iron", (cx, cy, 0.9), (0, 0, 0))
        o.data.materials[0] = m
        o.visible_shadow = False
        track(o, "location", "scale")
        puffs.append((o, i / n, 0.12 * math.sin(2.4 * i), 0.10 * math.cos(1.7 * i)))

    def life(t, f):
        for o, ph, dx, dy in puffs:
            u = (t / 2.6 + ph) % 1.0
            o.location = (cx + dx + 0.16 * u * math.sin(TAU * (0.7 * u + ph)), cy + dy - 0.10 * u, 0.92 + 1.15 * u)
            s = (0.10 + 0.20 * u) * math.sin(math.pi * min(u * 1.6, 1.0)) ** 0.7 * (1 - u) ** 0.5
            o.scale = (s, s, s * 1.15)
    S["always"].append(life)


def build_bookcase(ang=188.0):
    """A tall bookcase against the west wall, crammed with coloured books (blank spines), a bottle and a fern on top."""
    c = Vector(polar(R_IN - 0.30, ang, 0.0))
    root = empty("RIG_bookcase", c, rot=(0, 0, D(ang - 90)))             # its open front (local -Y) faces the middle of the room
    W, Dp, H = 1.36, 0.34, 2.10
    box("PRP_case_back", "case_d", (0, 0.15, H / 2), (W, 0.03, H), parent=root)
    for i, x in enumerate((-W / 2 + 0.025, W / 2 - 0.025)):
        box(f"PRP_case_side{i}", "case", (x, 0, H / 2), (0.05, Dp, H), parent=root)
    rnd = random.Random(12)
    keys = ("bk1", "bk2", "bk3", "bk4", "bk5", "bk6", "bk7")
    for j in range(5):
        z = 0.06 + j * 0.42
        box(f"PRP_case_shelf{j}", "case", (0, 0, z), (W, Dp, 0.045), parent=root)
        x = -W / 2 + 0.07
        k = 0
        while x < W / 2 - 0.12 and j < 5:
            w, h = rnd.uniform(0.045, 0.085), rnd.uniform(0.24, 0.35)
            if rnd.random() < 0.10:                               # a gap, with a book leaning into it
                x += 0.07
                continue
            tilt = D(rnd.choice((0, 0, 0, 0, 9, -8)))
            box(f"PRP_case_bk{j}_{k}", keys[rnd.randrange(len(keys))], (x + w / 2, -0.03 + rnd.uniform(-0.02, 0.02), z + 0.022 + h / 2), (w, 0.22, h), parent=root, rot=(0, tilt, 0))
            x += w + 0.008
            k += 1
    box("PRP_case_top", "case", (0, 0, H), (W + 0.08, Dp + 0.04, 0.05), parent=root)
    lathe("PRP_case_bottle", "pot_plum", [(0.0, 0.0), (0.085, 0.012), (0.115, 0.10), (0.09, 0.19), (0.034, 0.235), (0.034, 0.30), (0.044, 0.31)], seg=20,
          parent=root, loc=(-0.38, -0.02, H + 0.025))
    cone("PRP_case_bottle_cork", "cork", (-0.38, -0.02, H + 0.335), 0.030, 0.036, 0.05, parent=root)


def build_sweeper():
    """Tiny Sol C, by the bookcase, sweeping the planks with a broom his own size: back and forth, a step at a time."""
    X0, Y0 = -1.95, -0.55
    fk = build_tiny("tc", (X0, Y0, 0), -60, 0.44, tint=(0.500, 0.85, 0.92))
    br = build_broom("tc")
    br["root"].scale = (0.42, 0.42, 0.42)

    def life(t, f):
        st = TAU * 0.62 * t
        sw = math.sin(st)
        x, y = X0 + 0.22 * math.sin(TAU * 0.09 * t), Y0 + 0.30 * math.sin(TAU * 0.07 * t + 1.0)
        pose_sol(fk["sol"], yaw=-60 + 10 * sw, lean=5 * sw, pitch=-8, squash=0.014 * math.sin(2 * st), arm_l=(-10, 30 + 14 * sw), arm_r=(-12, 34 + 14 * sw), loc=(x, y, 0))
        pose_eyes(fk["sol"]["eyes"], "normal", blink=blink_at(t % 4.1, (0.8,)), look=(0.2 * sw, -0.8), t=t)
        pose_hat(fk["hat"], 7 * math.sin(st - 0.7), 0)
        set_shape(fk["sol"]["tips"]["tip_side"], 0.12 * math.sin(TAU * 0.85 * t + 2), f)
        set_shape(fk["sol"]["tips"]["tip_fwd"], 0.08 * math.sin(TAU * 0.65 * t), f)
        bpy.context.view_layer.update()
        h = fk["hand"].matrix_world.translation
        foot = Vector((x + 0.34 + 0.16 * sw, y - 0.30 + 0.05 * sw, 0.0))          # the straw on the planks, swept out and back
        top = Vector((h.x, h.y, h.z + 0.30))
        ax = (top - foot).normalized()
        br["root"].location = foot + ax * (BROOM_L * 0.42)
        br["root"].rotation_euler = ZUP.rotation_difference(-ax).to_euler()
    S["always"].append(life)
    return fk


def dress_life(sweeper=True, jars=True, gobo=True):
    build_north_window()
    before = {o.name for o in S["sc"].objects}
    build_views()
    for o in S["sc"].objects:                                     # nothing outside the tower needs to throw a shadow (the leaf gobo does the dapples): render time
        if o.name not in before and o.type == 'MESH':
            o.visible_shadow = False
    build_birds("n", 5, (-34, 46, 9.5), (4.6, 0.3, 0.15), 15.0, phase=2.0, span=2.0)
    build_birds("n2", 3, (30, 70, 21), (-5.2, -0.4, 0.0), 13.0, phase=7.0, span=2.4)
    build_birds("s", 4, (-30, -44, 10), (5.0, -0.5, 0.1), 12.0, phase=4.0, span=2.0)
    if jars:
        build_jars()
    build_fireflies()
    build_steam()
    build_bookcase()
    if sweeper:
        build_sweeper()
    if gobo:                                                      # the south tree's leaves in the sunbeam; the middle of the rug stays in clear sun
        build_gobo(seed=4, target=(0.0, -3.4, 1.75), dist=4.2, half=(1.9, 1.7), pools=((0.10, -0.30, 0.45, 1.00), (0.90, 0.15, 0.45, 0.85)))   # clear sun wherever Sol stands or walks: a leaf's shadow under his eyes read as a beak (draft audit)


# ================================================================ the broom really stands on his arm
def grip_setup(sol):
    """Remember, for each arm, its mesh and the line from its middle to its tip (call with Sol at yaw 0, as built)."""
    bpy.context.view_layer.update()
    rootx = sol["root"].matrix_world.translation.x
    for which in ("arm_r", "arm_l"):
        mesh = [c for c in sol[which].children if c.type == 'MESH'][0]
        vs = [v.co.copy() for v in mesh.data.vertices]
        tip = max(vs, key=lambda c: abs((mesh.matrix_world @ c).x - rootx))
        mid = sum(vs, vs[0] * 0) / len(vs)
        sol["grip_" + which] = (mesh, mid, tip)
    blob = sphere("FX_nub_shade", "iron", (0, 0, -30), (0, 0, 0))
    blob.data.materials[0] = emit_material("M3_nub_shade", (0.42, 0.14, 0.20), 1.0, 0.55, soft=True)
    blob.visible_shadow = False
    track(blob, "location", "scale")
    sol["nub_shade"] = blob


def nub_top(sol, which="arm_r", inset=0.62, sink=0.012):
    """The point ON TOP of his arm nub, `inset` of the way from the arm's middle to its tip, on this frame's pose: a ray
    straight down onto the arm's own surface. `sink`: how far the thing standing there presses into the felt."""
    mesh, mid, tip = sol["grip_" + which]
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    me = mesh.evaluated_get(dg)
    mw = me.matrix_world
    P = mw @ (mid + (tip - mid) * inset)
    inv = mw.inverted()
    o = inv @ (P + Vector((0, 0, 0.30)))
    d = (inv.to_3x3() @ Vector((0, 0, -1))).normalized()
    ok, loc, nrm, idx = me.ray_cast(o, d)
    hit = mw @ loc if ok else P + Vector((0, 0, 0.04))
    return Vector((hit.x, hit.y, hit.z - sink))


def stand_on_nub(br, sol, axis, head_up=True, which="arm_r", inset=0.62, shade=True, lift=0.0):
    """Stand the broom on the top of his arm nub (see nub_top) leaning along `axis`, with the small pool of shade round
    its foot. Returns the point it stands on."""
    p = nub_top(sol, which, inset, sink=0.012 if head_up else 0.030)
    p.z += lift
    put_broom(br, p, axis, head_up)
    b = sol.get("nub_shade")
    if b is not None:
        if shade and lift < 0.01:
            r = 0.055 if head_up else 0.13
            b.location, b.scale = (p.x, p.y, p.z + 0.012), (r, r, 0.028)
        else:
            b.scale = (0, 0, 0)
    return p


def no_nub_shade(sol):
    if sol.get("nub_shade") is not None:
        sol["nub_shade"].scale = (0, 0, 0)


# ================================================================ the anime energy layer: snap-to graphic cards
# guidelines/style-anime-energy-layer.md, section 5. A card shot is its own small scene with no tower in it: Sol (same
# toon shading, same rim), the broom, and a flat graphic behind him. The camera always looks north (Sol faces south).
def soft_disc(name, rgb, r, alpha=0.8, z=0.004, glow=1.0):
    """A round pool of flat colour on the ground, fading out toward its edge."""
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=1.0)
    o = mesh_obj(name, bm, "iron", (0, 0, z), (r, r, 1), smooth=False)
    m = bpy.data.materials.new("M3_" + name)
    m.use_nodes = True
    nt = m.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = _lin(rgb)
    em.inputs["Strength"].default_value = glow
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ln = nt.nodes.new("ShaderNodeVectorMath")
    ln.operation = 'LENGTH'
    nt.links.new(tc.outputs["Object"], ln.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = 'SMOOTHSTEP'
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.55, 1.0
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = alpha, 0.0
    nt.links.new(ln.outputs["Value"], mr.inputs["Value"])
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    m.surface_render_method = 'BLENDED'
    o.data.materials[0] = m
    o.visible_shadow = False
    return o


def wedges(name, material, centre, y, specs):
    """Flat wedges in the plane Y = y, pointing in at `centre` (x, z): specs = [(angle, half width in radians, inner
    radius, outer radius), ...]. Speed lines, light rays."""
    verts, faces = [], []
    cx, cz = centre
    for a, hw, r0, r1 in specs:
        b = len(verts)
        verts += [(cx + r0 * math.cos(a), y, cz + r0 * math.sin(a)), (cx + r1 * math.cos(a - hw), y, cz + r1 * math.sin(a - hw)),
                  (cx + r1 * math.cos(a + hw), y, cz + r1 * math.sin(a + hw))]
        faces.append((b, b + 1, b + 2))
    o = raw_mesh(name, verts, faces, material, smooth=False)
    o.visible_shadow = False
    return o


def heart_mesh(name, material, r=1.0):
    pts = [(0, 0, 0)]
    for k in range(40):
        a = TAU * k / 40
        pts.append((r * 0.0625 * 16 * math.sin(a) ** 3, 0, r * 0.0625 * (13 * math.cos(a) - 5 * math.cos(2 * a) - 2 * math.cos(3 * a) - math.cos(4 * a))))
    o = raw_mesh(name, pts, [(0, 1 + k, 1 + (k + 1) % 40) for k in range(40)], material, smooth=False, loc=(0, 0, -30))
    o.visible_shadow = False
    return o


def stage_card(name, n, kind, centre=(0.0, 0.75)):
    """A new scene holding only the light and one card. kind: "burst" (flat sky blue, white speed lines that boil, a
    2-frame white flash at the start), "glow" (golden, slow light rays, sparkles and hearts drifting up) or "spot" (the
    room gone dark plum, a warm cone from above and its pool on the floor). Build Sol after this. Returns a function
    card(t, f) to call from the clip's `live`."""
    new_scene(name, n)
    sc = S["sc"]
    for o in sc.objects:
        if o.name.startswith("LGT_key"):
            o.data.energy, o.data.angle, o.data.color = (34.0 if kind != "spot" else 9.0), D(2.0), (1.0, 0.76, 0.46)
            o.rotation_euler = (D(90 - 24.0), 0, D(SUN_AZ + 90 - 18))       # a little higher and to one side than in the tower: his shape reads
    nt = sc.world.node_tree
    nt.nodes["Background"].inputs["Color"].default_value = (0.50, 0.50, 0.50, 1) if kind != "spot" else (0.20, 0.16, 0.34, 1)
    YB = 5.0
    cx, cz = centre
    big = [(-40, YB, -30), (40, YB, -30), (40, YB, 50), (-40, YB, 50)]
    if kind == "burst":
        raw_mesh("CARD_bg", big, [(0, 1, 2, 3)], emit_material("M3_card_blue", (0.22, 0.62, 0.98), 1.0), smooth=False).visible_shadow = False
        dots = gradient_material("M3_card_blue2", [(0.0, (0.36, 0.74, 1.0)), (1.0, (0.16, 0.50, 0.94))], -2.0, 6.0)
        raw_mesh("CARD_bg2", [(-40, YB - 0.05, -30), (40, YB - 0.05, -30), (40, YB - 0.05, 50), (-40, YB - 0.05, 50)], [(0, 1, 2, 3)], dots, smooth=False).visible_shadow = False
        white = emit_material("M3_card_white", (1.0, 1.0, 1.0), 1.25)
        sets = []
        for k in range(3):                                         # three drawings of the lines, shown in turn on twos: they boil
            rnd = random.Random(40 + k)
            specs, a = [], rnd.uniform(0, 0.1)
            while a < TAU:
                specs.append((a, D(rnd.uniform(0.35, 1.6)), rnd.uniform(1.25, 3.4), 30.0))
                a += D(rnd.uniform(4.0, 11.0))
            o = wedges(f"CARD_lines{k}", white, (cx, cz), YB - 0.12, specs)
            track(o, "scale")
            sets.append(o)
        fl = raw_mesh("CARD_flash", [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], emit_material("M3_card_flash", (1.0, 1.0, 1.0), 1.6), smooth=False, loc=(0, 0, -40))
        fl.visible_shadow = False
        track(fl, "location", "scale")

        def card(t, f):
            for k, o in enumerate(sets):
                o.scale = (1, 1, 1) if ((f - 1) // 2) % 3 == k else (0, 0, 0)
            if f <= 2:                                            # the 2-frame white flash: a white sheet right in front of the lens
                c = S["cam"][0].location
                tg = S["cam"][1].location
                d = (tg - c).normalized()
                fl.location, fl.scale = c + d * 0.4, (3, 3, 3)
                fl.rotation_euler = Vector((0, -1, 0)).rotation_difference(-d).to_euler()
            else:
                fl.scale = (0, 0, 0)
        track(fl, "rotation_euler")
        return card
    if kind == "glow":
        gold = gradient_material("M3_card_gold", [(0.0, (1.0, 0.66, 0.16)), (0.45, (1.0, 0.80, 0.28)), (1.0, (1.0, 0.94, 0.60))], -1.5, 6.5)
        raw_mesh("CARD_bg", big, [(0, 1, 2, 3)], gold, smooth=False).visible_shadow = False
        piv = empty("RIG_card_rays", (cx, YB - 0.12, cz))
        track(piv, "rotation_euler")
        rnd = random.Random(8)
        rays_ = wedges("CARD_rays", emit_material("M3_card_ray", (1.0, 0.98, 0.78), 1.1, 0.42), (0, 0), 0.0,
                       [(TAU * k / 11 + rnd.uniform(-0.08, 0.08), D(rnd.uniform(4.5, 8.5)), 0.0, 30.0) for k in range(11)])
        rays_.parent = piv
        sp = build_sparkles(12, name="CARD_sparkle", rgb=(1.0, 1.0, 0.90))
        hm = emit_material("M3_card_heart", (1.0, 0.52, 0.60), 1.3)
        hearts = [heart_mesh(f"CARD_heart{i}", hm) for i in range(7)]
        for h in hearts:
            track(h, "location", "scale", "rotation_euler")
        bits = [(rnd.uniform(-1.5, 1.5), rnd.uniform(0.8, 2.6), rnd.uniform(0, 1), rnd.uniform(0.35, 0.60), rnd.uniform(0.07, 0.15)) for _ in range(19)]

        def card(t, f):
            piv.rotation_euler = (0, D(7.0) * t, 0)
            for o, (x, y, ph, sp_, sz) in zip(sp + hearts, bits):
                u = (t * sp_ * 0.55 + ph) % 1.0
                k = sz * math.sin(math.pi * u) ** 0.6 * (1.0 if o in sp else 1.25)
                o.location = (cx + x + 0.08 * math.sin(TAU * (u + ph)), y, -0.2 + 3.2 * u)
                o.rotation_euler = (0, D(12) * math.sin(TAU * (u * 1.5 + ph)), 0)
                o.scale = (k, k, k)
        return card
    # the spotlight
    raw_mesh("CARD_bg", big, [(0, 1, 2, 3)], gradient_material("M3_card_dark", [(0.0, (0.30, 0.15, 0.46)), (1.0, (0.13, 0.09, 0.30))], -0.5, 5.0), smooth=False).visible_shadow = False
    bmf = bmesh.new()
    bmesh.ops.create_circle(bmf, cap_ends=True, segments=48, radius=30.0)
    fo = mesh_obj("CARD_floor", bmf, "iron", (0, 0, 0), smooth=False)
    fo.data.materials[0] = emit_material("M3_card_floor", (0.22, 0.12, 0.38), 1.0)
    fo.visible_shadow = False
    soft_disc("CARD_pool", (1.0, 0.86, 0.52), 1.15, alpha=0.85, z=0.003)
    cone_m = emit_material("M3_card_cone", (1.0, 0.82, 0.42), 1.7, 0.24)
    top, w0, w1 = 6.5, 0.30, 1.12
    o = raw_mesh("CARD_cone", [(cx - w0, 0.55, top), (cx + w0, 0.55, top), (cx + w1, 0.55, 0.0), (cx - w1, 0.55, 0.0)], [(0, 1, 2, 3)], cone_m, smooth=False)
    o.visible_shadow = False
    track(o, "scale")
    streak = emit_material("M3_card_streak", (1.0, 0.92, 0.62), 1.8, 0.20)
    for i, (a, b_) in enumerate(((-0.14, -0.70), (0.05, 0.22), (0.20, 0.86))):
        s = raw_mesh(f"CARD_streak{i}", [(cx + a - 0.03, 0.50, top), (cx + a + 0.03, 0.50, top), (cx + b_ + 0.10, 0.50, 0.0), (cx + b_ - 0.10, 0.50, 0.0)], [(0, 1, 2, 3)], streak, smooth=False)
        s.visible_shadow = False
    ld = bpy.data.lights.new("LGT_spot", 'SPOT')
    ld.energy, ld.color, ld.spot_size, ld.spot_blend, ld.shadow_soft_size = 2600.0, (1.0, 0.86, 0.60), D(34), 0.35, 0.05
    lo = link(bpy.data.objects.new("LGT_spot", ld))
    lo.location = (cx + 0.3, -1.6, 6.0)
    lo.rotation_euler = Vector((0, 0, -1)).rotation_difference((Vector((cx, 0, 0.6)) - Vector(lo.location)).normalized()).to_euler()

    def card(t, f):
        pass
    return card


def eye_mid(sol):
    """The point midway between his eyes, in the room, on this frame's pose: what an extreme close-up aims at."""
    bpy.context.view_layer.update()
    e = sol["eyes"]
    return (e["L"]["rig"].matrix_world.translation + e["R"]["rig"].matrix_world.translation) / 2     # each eye's own rig: the shapes' origins are not all at the eye's centre



def sol_sun(sol, extra=()):
    """Sol gets the sun to himself. The room's sun still falls through the window, the leaves and the walls, but it no
    longer lights HIM; a copy of it lights only him and is blocked only by himself (his hat, his arms), plus `extra`.
    Why (final-cut audit, 2026-12-01): where he stood at the edge of the sun patch, the patch's edge and a few leaf
    shadows cut straight across his face and belly and read as a see-through layer with a "mouth" under his eyes; with
    his back to the window he was one flat dark crimson shape. He is a flame: he is never in the room's shade.
    The shadow he throws on the floor is unchanged (he still blocks the room's sun)."""
    sc = S["sc"]
    key = [o for o in sc.objects if o.name.startswith("LGT_key")][0]
    mine = [o for o in sol["root"].children_recursive if o.type == 'MESH'] + [o for o in extra if o.type == 'MESH']
    only = bpy.data.collections.new("LL_sol")
    for o in mine:
        only.objects.link(o)
    d2 = key.data.copy()
    k2 = bpy.data.objects.new("LGT_sol_key", d2)
    sc.collection.objects.link(k2)
    k2.rotation_euler = key.rotation_euler
    k2.light_linking.receiver_collection = only
    k2.light_linking.blocker_collection = only
    rest = bpy.data.collections.new("LL_not_sol")
    for o in mine:
        rest.objects.link(o)
    for co in rest.collection_objects:
        co.light_linking.link_state = 'EXCLUDE'
    key.light_linking.receiver_collection = rest                   # the room's sun: everything but him
    return k2


def fill_light(name, loc, at, watts=500.0, rgb=(1.0, 0.84, 0.64), cone=34.0):
    """A soft warm spot with no shadow, aimed at `at`, for a shot where Sol stands with his back to the sun and reads as
    dull maroon. A spot, not a point light: a point light strong enough to lift him turned the whole room to daylight."""
    ld = bpy.data.lights.new(name, 'SPOT')
    ld.energy, ld.color, ld.shadow_soft_size, ld.use_shadow = watts, rgb, 0.6, False
    ld.spot_size, ld.spot_blend = D(cone), 0.8
    o = link(bpy.data.objects.new(name, ld))
    o.location = loc
    o.rotation_euler = Vector((0, 0, -1)).rotation_difference((Vector(at) - Vector(loc)).normalized()).to_euler()
    return o
