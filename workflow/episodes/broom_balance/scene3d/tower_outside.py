"""Film v3 of the broom film (2026-12-01): the OUTSIDE of the tower, for the fly-in that opens the film.
exec()'d by render_clip.py after tower_life.py; stage_tower() calls dress_outside(). OUTSIDE=0 leaves it out (the v2 render).

Elaine, 2026-12-01, on film v2's first shot: "the first shot stil looks super bland lets add more stuff around like
vines on the tower and shi ... this is too bland and its weird loooking ... for the background can we add like actual
shit like mountains, trees, like things to cover all the blank space".

What this adds:
  on the tower   vines climbing the whole shaft with flowers in them, shingles on the roof, a dormer with a lit round
                 window, a crooked chimney with smoke, a gold star on the tip, a string of lights and corbels under the
                 eave, stone bands, three small lit windows with shutters down the shaft, a little side turret, a door
                 at the foot, two strings of flags out to the trees;
  round it       snow mountains along the horizon (a gap in them for the moon), low ridges the other way, rolling ground
                 in several greens, fields, a river with a bridge, a path, a village with lit windows, a windmill that
                 turns, pine woods, more trees near the tower, flowers, pumpkins, sheep, more clouds.
Nothing here throws a shadow, and nothing stands in either window's opening, so the light in the room is the v2
render's. The tops of everything near the tower stay below what the room's cameras see over the sills.
"""
RO, ZT, G = R_IN + WALL_T, CEIL + 0.5, SHAFT
C.update({
    "vine": (0.36, 0.30, 0.22), "meadow_l": (0.60, 0.70, 0.33), "meadow_d": (0.40, 0.54, 0.30), "meadow_y": (0.72, 0.74, 0.36),
    "field_gold": (0.92, 0.78, 0.38), "field_gold_d": (0.82, 0.66, 0.30), "field_lav": (0.68, 0.58, 0.88), "field_lav_d": (0.56, 0.46, 0.78),
    "field_gr": (0.64, 0.76, 0.38), "field_gr_d": (0.50, 0.64, 0.32), "river": (0.52, 0.78, 0.92), "river_l": (0.80, 0.93, 0.98),
    "path": (0.90, 0.78, 0.58), "pine_d": (0.13, 0.36, 0.34), "pine_m": (0.20, 0.47, 0.38), "pine_l": (0.33, 0.58, 0.40),
    "cot_w1": (0.97, 0.89, 0.75), "cot_w2": (0.95, 0.74, 0.72), "cot_w3": (0.80, 0.86, 0.92), "cot_r1": (0.22, 0.52, 0.56),
    "cot_r2": (0.92, 0.50, 0.28), "cot_r3": (0.52, 0.36, 0.72), "pumpkin": (0.96, 0.54, 0.18), "rock": (0.62, 0.58, 0.72),
    "door": (0.50, 0.30, 0.24), "wool": (0.99, 0.97, 0.92),
})
for _k in ("meadow_l", "meadow_d", "meadow_y", "field_gold", "field_gold_d", "field_lav", "field_lav_d", "field_gr", "field_gr_d", "river", "river_l",
           "path", "pine_d", "pine_m", "pine_l"):
    SURF[_k] = {"kind": "flat"}
for _k in ("cot_w1", "cot_w2", "cot_w3", "cot_r1", "cot_r2", "cot_r3", "pumpkin", "rock", "door", "wool", "vine"):
    SURF[_k] = {"kind": "gouache", "dab": 0.14, "dab_scale": 3.0}


def wall_pt(deg, z, out=0.0):
    return Vector(((RO + out) * math.cos(D(deg)), (RO + out) * math.sin(D(deg)), z))


def off_windows(deg, z, pad=0.12):
    """True unless this spot on the wall is in (or just round) one of the two window openings."""
    for mid, hw, sill, spring in ((-90.0, WIN_HW, WIN_SILL, WIN_SPRING), (90.0, NWIN_HW, NWIN_SILL, NWIN_SPRING)):
        if math.cos(D(deg - mid)) > 0 and abs(RO * math.sin(D(deg - mid))) < hw + pad and sill - 0.35 - pad < z < spring + hw + pad:
            return False
    return True


def shingle_material(name="M3_shingles", rgb=None):
    """Roof shingles: rows round the cone, each shingle a shade apart."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    rgb = rgb or C["roof"]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    at = nt.nodes.new("ShaderNodeMath")
    at.operation = 'ARCTAN2'
    nt.links.new(sep.outputs["Y"], at.inputs[0])
    nt.links.new(sep.outputs["X"], at.inputs[1])
    ar = nt.nodes.new("ShaderNodeMath")
    ar.operation = 'MULTIPLY'
    ar.inputs[1].default_value = 2.6
    nt.links.new(at.outputs[0], ar.inputs[0])
    cmb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(ar.outputs[0], cmb.inputs["X"])
    nt.links.new(sep.outputs["Z"], cmb.inputs["Y"])
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset = 0.5
    br.inputs["Color1"].default_value = (1.10, 1.04, 1.06, 1)
    br.inputs["Color2"].default_value = (0.74, 0.74, 0.92, 1)
    br.inputs["Mortar"].default_value = (0.46, 0.40, 0.66, 1)
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.030
    br.inputs["Mortar Smooth"].default_value = 0.35
    br.inputs["Bias"].default_value = -0.1
    br.inputs["Brick Width"].default_value = 0.50
    br.inputs["Row Height"].default_value = 0.40
    nt.links.new(cmb.outputs[0], br.inputs["Vector"])
    mul = nt.nodes.new("ShaderNodeMix")
    mul.data_type, mul.blend_type = 'RGBA', 'MULTIPLY'
    mul.inputs["Factor"].default_value = 1.0
    mul.inputs["A"].default_value = _lin(rgb)
    nt.links.new(br.outputs["Color"], mul.inputs["B"])
    nt.links.new(mul.outputs["Result"], b.inputs["Base Color"])
    _toon(m, lit=(1.20, 1.04, 0.92))
    return m


# ================================================================ on the tower
def build_vines():
    """Stems that wind up the shaft (key points: degrees round the tower, height), leaves along them in drifts and
    thick pads, and flowers. They go round the south window and over its arch, never across the opening."""
    rnd = random.Random(41)
    stems = (
        [(-126, G), (-120, -9.6), (-131, -6.2), (-119, -2.8), (-125, 0.4), (-117, 2.5), (-107, 3.85), (-93, 4.12)],
        [(-55, G), (-61, -9.2), (-49, -5.6), (-60, -2.2), (-53, 0.8), (-60, 2.8), (-71, 3.9), (-86, 4.10)],
        [(-99, G), (-92, -10.2), (-104, -7.2), (-88, -4.4), (-98, -2.0), (-83, -0.45)],
        [(-162, G), (-153, -8.4), (-166, -4.6), (-151, -1.0), (-159, 2.2), (-149, 4.0)],
        [(-21, G), (-30, -8.8), (-17, -5.2), (-28, -1.4), (-15, 1.6), (-24, 4.0)],
        [(-76, G), (-70, -10.6), (-80, -8.0), (-66, -5.6), (-74, -3.4)],
        [(-140, G), (-146, -10.0), (-136, -7.4), (-143, -4.2)],
        [(-38, G), (-44, -10.4), (-35, -7.8), (-42, -3.6), (-36, -0.8)],
    )
    lv = {"leaf_d": [], "leaf_m": [], "leaf_l": [], "leaf_y": []}
    fl = {"fl_white": [], "yellow": [], "fl_pink": []}

    def leaf(deg, z, big=1.0):
        if not off_windows(deg, z) or z < G or z > ZT - 0.05:
            return
        a = D(deg)
        radial, tang = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))
        c = wall_pt(deg, z, rnd.uniform(0.03, 0.11))
        d = (tang * rnd.gauss(0, 1) + ZUP * (rnd.gauss(0, 1) - 0.5)).normalized()
        n = radial + tang * rnd.gauss(0, 0.35) + ZUP * rnd.gauss(0, 0.35)
        key = rnd.choice(("leaf_d", "leaf_m", "leaf_m", "leaf_m", "leaf_l", "leaf_l", "leaf_y"))
        lv[key].append((c, d, n, big * rnd.uniform(0.22, 0.36), big * rnd.uniform(0.14, 0.21)))

    for si, pts in enumerate(stems):
        n = int(9 * len(pts))
        line = [cr([(p[0], p[1], 0.0) for p in pts], i / (n - 1)) for i in range(n)]
        limb(f"ENV_vine_stem{si}", "vine", [wall_pt(dg, z, 0.02) for dg, z, _ in line], 0.085, 0.022, seg=7)
        per_m = 180.0 / math.pi / RO                                # degrees round the tower in one metre
        for i, (dg, z, _) in enumerate(line):
            for _ in range(6):
                leaf(dg + rnd.gauss(0, 0.26) * per_m, z + rnd.gauss(0, 0.22))
            if rnd.random() < 0.20:                               # a thick pad of ivy
                R = rnd.uniform(0.5, 1.0)
                for _ in range(int(46 * R)):
                    leaf(dg + rnd.gauss(0, R * 0.5) * per_m, z + rnd.gauss(0, R * 0.55), 1.15)
            if rnd.random() < 0.17 and off_windows(dg, z, 0.3):   # a cluster of flowers
                key = rnd.choice(("fl_white", "fl_white", "yellow", "fl_pink"))
                for _ in range(rnd.randint(3, 6)):
                    d2, z2 = dg + rnd.gauss(0, 0.20) * per_m, z + rnd.gauss(0, 0.20)
                    if off_windows(d2, z2, 0.2) and G < z2 < ZT - 0.1:
                        fl[key].append((wall_pt(d2, z2, 0.10), rnd.uniform(0.085, 0.14)))
    for key, items in lv.items():
        leaves_mesh("ENV_vine_" + key, key, items)
    for key, items in fl.items():
        blobs_mesh("ENV_vine_" + key, key, items, sub=1)


def wall_window(tag, deg, z, hw=0.42, h=0.72, glow=(1.0, 0.76, 0.38)):
    """A small arched window let into the outside of the shaft, lit from within, with a sill and two open shutters."""
    e = empty("RIG_wwin_" + tag, wall_pt(deg, z, 0.0), rot=(0, 0, D(deg + 90)))       # local X runs along the wall, local -Y points out
    prof = [(-hw, 0.0), (hw, 0.0)] + [(hw * math.cos(a), h + hw * math.sin(a)) for a in [math.pi * k / 14 for k in range(15)]]
    raw_mesh("ENV_wwin_glass_" + tag, [(x, -0.035, zz) for x, zz in prof], [tuple(range(len(prof)))], emit_material("M3_wwin", glow, 2.2), parent=e, smooth=False)
    limb("ENV_wwin_trim_" + tag, "stone_l", [(-hw - 0.02, -0.05, 0.0)] + [((hw + 0.02) * math.cos(a), -0.05, h + (hw + 0.02) * math.sin(a))
                                                                          for a in [math.pi - math.pi * k / 12 for k in range(13)]] + [(hw + 0.02, -0.05, 0.0)], 0.065, 0.065, seg=7, parent=e)
    box("ENV_wwin_sill_" + tag, "stone_l", (0, -0.10, -0.05), (2 * hw + 0.34, 0.26, 0.10), parent=e)
    box("ENV_wwin_bar_v_" + tag, "casement", (0, -0.05, (h + hw) / 2), (0.05, 0.03, h + hw), parent=e)
    box("ENV_wwin_bar_h_" + tag, "casement", (0, -0.05, h * 0.62), (2 * hw, 0.03, 0.05), parent=e)
    for s in (-1, 1):
        box(f"ENV_wwin_shut{s}_" + tag, "casement", (s * (hw + 0.27), -0.02 + 0.03 * 0, h * 0.5 + 0.06), (0.36, 0.06, h + 0.20), parent=e, rot=(0, 0, D(-s * 9)))
    return e


def build_roof_dress():
    sc = S["sc"]
    roof = sc.objects.get("ENV_tower_roof")
    if roof:
        roof.data.materials[0] = shingle_material()
    # the tip: an iron rod and a gold star
    rod("ENV_roof_rod", "iron", (0, 0, ZT + 4.3), (0, 0, ZT + 5.25), 0.035)
    star_mesh("ENV_roof_star", emit_material("M3_roof_star", (1.0, 0.80, 0.30), 1.5), r=0.46, loc=(0, -0.01, ZT + 6.12))
    # the dormer, on the south-east slope, a round window lit in it
    dg = -47.0
    rr = 2.55
    zc = ZT + 4.4 * (1 - (rr + 0.55) / (RO + 0.62))                 # where the roof's surface is at the dormer's front
    a = D(dg)
    c = Vector((rr * math.cos(a), rr * math.sin(a), zc + 0.20))
    box("ENV_dormer", "stone_l", c, (1.5, 1.06, 1.10), rot=(0, 0, a))
    pr = raw_mesh("ENV_dormer_roof", [(-0.85, -0.70, 0.55), (0.85, -0.70, 0.55), (0.85, 0.70, 0.55), (-0.85, 0.70, 0.55), (-0.85, 0, 1.25), (0.95, 0, 1.25)],
                  [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], shingle_material(), smooth=False, loc=tuple(c))
    pr.rotation_euler = (0, 0, a)
    face = c + Vector((math.cos(a), math.sin(a), 0)) * 0.76
    disc("ENV_dormer_win", emit_material("M3_wwin", (1.0, 0.76, 0.38), 2.2), tuple(face + Vector((0, 0, 0.06))), 0.30, facing=(math.cos(a), math.sin(a), 0))
    torus("ENV_dormer_ring", "casement", tuple(face + Vector((0, 0, 0.06))), 0.31, 0.045, rot=(0, D(90), a))
    # the chimney, on the west slope, a little crooked; smoke climbs out of it and drifts east
    a = D(-152.0)
    cb = Vector((2.55 * math.cos(a), 2.55 * math.sin(a), ZT + 1.30))
    ch = box("ENV_chimney", "stone", tuple(cb + Vector((0, 0, 0.70))), (0.50, 0.50, 1.7), rot=(D(4), D(-7), a))
    ch.data.materials[0] = stone_material()
    top = cb + Vector((-0.10, 0.06, 1.58))
    box("ENV_chimney_cap", "stone_l", tuple(top), (0.70, 0.70, 0.14), rot=(D(4), D(-7), a))
    puffs = []
    for i in range(6):
        o = sphere(f"FX_smoke{i}", "cloud", tuple(top), (0.3, 0.3, 0.3))
        track(o, "location", "scale")
        puffs.append(o)
    # a string of lights under the eave (not over the window: its glass must stay clear)
    bulb = emit_material("M3_eave_bulb", (1.0, 0.84, 0.46), 3.2)
    halo = emit_material("M3_eave_halo", (1.0, 0.80, 0.40), 1.0, 0.20, soft=True)
    k = 0
    for dg in range(-178, 0, 9):
        if -113 < dg < -67:
            continue
        drop = 0.34 if k % 2 else 0.52
        p = wall_pt(dg, ZT - drop, 0.50)
        rod(f"ENV_eave_twine{k}", "twine", tuple(wall_pt(dg, ZT - 0.06, 0.50)), tuple(p), 0.010)
        o = sphere(f"ENV_eave_bulb{k}", "stone_l", tuple(p - Vector((0, 0, 0.10))), (0.10, 0.10, 0.13))
        o.data.materials[0] = bulb
        o = sphere(f"ENV_eave_halo{k}", "stone_l", tuple(p - Vector((0, 0, 0.10))), (0.30, 0.30, 0.30))
        o.data.materials[0] = halo
        k += 1
    # corbels under the eave, and stone bands round the shaft
    for i in range(30):
        dg = 360.0 * i / 30
        box(f"ENV_corbel{i}", "stone_l", tuple(wall_pt(dg, ZT - 0.30, 0.14)), (0.40, 0.28, 0.34), rot=(0, 0, D(dg)))
    for i, (z, r) in enumerate(((-0.62, 0.11), (-6.9, 0.12), (G + 0.5, 0.30))):
        torus(f"ENV_band{i}", "stone_l", (0, 0, z), RO + 0.05, r)

    def life(t, f):
        for i, o in enumerate(puffs):
            u = (t * 0.20 + i / len(puffs)) % 1.0
            o.location = (top.x + 2.4 * u * u + 0.10 * math.sin(TAU * (0.4 * t + 0.3 * i)), top.y, top.z + 0.15 + 3.4 * u)
            s = (0.20 + 0.62 * u) * (1.0 - smooth(u, 0.78, 1.0)) * smooth(u, 0.0, 0.06)
            o.scale = (s * 1.15, s, s * 0.9)
    S["always"].append(life)


def build_turret(deg=-161.0):
    """A little side turret corbelled out of the south-west of the shaft, its own pointed roof, one lit window."""
    c = wall_pt(deg, 0.0, 0.42)
    body = lathe("ENV_turret", "stone_l", [(0.10, -5.0), (0.34, -4.5), (0.92, -3.3), (1.12, -3.0), (1.12, 0.95), (1.24, 1.00), (1.24, 1.14), (0.9, 1.16)], seg=24, loc=(c.x, c.y, 0))
    body.data.materials[0] = stone_material()
    r = cone("ENV_turret_roof", "roof", (c.x, c.y, 1.10), 1.50, 0.02, 2.5)
    r.data.materials[0] = shingle_material()
    sphere("ENV_turret_ball", "buckle", (c.x, c.y, 3.66), (0.11, 0.11, 0.11))
    a = D(deg - 55)                                                # its window looks south
    face = Vector((c.x + 1.13 * math.cos(a), c.y + 1.13 * math.sin(a), -1.55))
    e = empty("RIG_turret_win", tuple(face), rot=(0, 0, a + D(90)))
    prof = [(-0.20, 0.0), (0.20, 0.0)] + [(0.20 * math.cos(b), 0.62 + 0.20 * math.sin(b)) for b in [math.pi * k / 10 for k in range(11)]]
    raw_mesh("ENV_turret_glass", [(x, -0.02, z) for x, z in prof], [tuple(range(len(prof)))], emit_material("M3_wwin", (1.0, 0.76, 0.38), 2.2), parent=e, smooth=False)
    box("ENV_turret_sill", "stone", (0, -0.05, -0.05), (0.56, 0.16, 0.08), parent=e)


def flag_string(tag, a, b, sag, n, size=0.62, seed=0):
    cols = ("fl_pink", "yellow", "flagteal", "fl_white", "fl_lilac")
    pts = []
    for i in range(n * 2 + 1):
        u = i / (n * 2)
        pts.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) - sag * 4 * u * (1 - u)))
    limb("ENV_flagline_" + tag, "twine", pts, 0.022, 0.022, seg=5)
    for i in range(n):
        p, q, m = pts[2 * i], pts[2 * i + 2], pts[2 * i + 1]
        A, B = lerp3(m, p, 0.72), lerp3(m, q, 0.72)
        mid = lerp3(A, B, 0.5)
        tri(f"ENV_flag_{tag}{i}", cols[(i + seed) % len(cols)], A, B, (mid[0], mid[1], mid[2] - size))


def build_tower_dress():
    build_vines()
    build_roof_dress()
    build_turret()
    wall_window("a", -66.0, -4.6)
    wall_window("b", -118.0, -8.2)
    wall_window("c", -84.0, -11.3, hw=0.36, h=0.6)
    # the door at the foot, on the south-west, a lantern each side of it
    e = wall_window("door", -108.0, G + 0.02, hw=0.62, h=1.5)
    for o in e.children:
        if "glass" in o.name:
            o.data.materials[0] = mat("door")
        if "shut" in o.name or "sill" in o.name or "bar_h" in o.name:
            o.hide_render = True
    for s in (-1, 1):
        o = sphere(f"ENV_door_lamp{s}", "stone_l", (s * 0.95, -0.22, 1.7), (0.13, 0.13, 0.17), parent=e)
        o.data.materials[0] = emit_material("M3_eave_bulb", (1.0, 0.84, 0.46), 3.2)
    flag_string("w", tuple(wall_pt(-170, ZT - 0.12, 0.52)), (-11.4, -4.6, -4.4), 1.3, 11, seed=1)
    flag_string("e", tuple(wall_pt(-10, ZT - 0.12, 0.52)), (10.6, -6.2, -4.9), 1.5, 12, seed=3)


# ================================================================ round the tower
RIVER = []
LAND = []                                                         # (cx, cy, cz, rx, ry, rz): every rounded rise of ground, for ground_z()


def ground_z(x, y):
    z = G
    for cx, cy, cz, rx, ry, rz in LAND:
        k = 1 - ((x - cx) / rx) ** 2 - ((y - cy) / ry) ** 2
        if k > 0:
            z = max(z, cz + rz * math.sqrt(k))
    return z


def peaks_mesh(tag, peaks, tones, z_top, seed=5, snow=True):
    """A range of faceted peaks in one go: each (x, y, radius, height). Two tones of rock and two of snow, the side
    toward the west lighter; the colours fade into the haze low down."""
    rnd = random.Random(seed)
    bags = {"rl": ([], []), "rd": ([], []), "sl": ([], []), "sd": ([], [])}
    for (px, py, R, H) in peaks:
        ns = rnd.randint(7, 9)
        a0 = rnd.uniform(0, TAU)
        apex = Vector((px + rnd.uniform(-0.12, 0.12) * R, py, G - 2 + H))
        rings = []
        for lvl, (fr, fz) in enumerate(((1.0, 0.0), (0.56, 0.44), (0.30, 0.68))):
            ring = []
            for k in range(ns):
                a = a0 + TAU * k / ns + rnd.uniform(-0.12, 0.12)
                rr = R * fr * rnd.uniform(0.80, 1.18)
                zz = G - 2 + H * (fz + (rnd.uniform(-0.07, 0.07) if lvl else 0.0) + (0.06 * (1 if k % 2 else -1) if lvl == 2 else 0.0))
                ring.append(Vector((lerp(px, apex.x, fz) + rr * math.cos(a), py + rr * math.sin(a) * 0.55, zz)))
            rings.append(ring)

        def put(bag, vs):
            verts, faces = bags[bag]
            b = len(verts)
            verts.extend(tuple(v) for v in vs)
            faces.append(tuple(range(b, b + len(vs))))
        for k in range(ns):
            j = (k + 1) % ns
            for lvl in range(2):
                q = (rings[lvl][k], rings[lvl][j], rings[lvl + 1][j], rings[lvl + 1][k])
                nx = ((q[1] - q[0]).cross(q[3] - q[0])).x
                put("rl" if nx < 0 else "rd", q)
            tri_ = (rings[2][k], rings[2][j], apex)
            nx = ((tri_[1] - tri_[0]).cross(tri_[2] - tri_[0])).x
            put(("sl" if nx < 0 else "sd") if snow else ("rl" if nx < 0 else "rd"), tri_)
    out = []
    for bag, (verts, faces) in bags.items():
        if faces:
            m = gradient_material(f"M3_peak_{tag}_{bag}", [(0.0, tones["haze"]), (0.30, tones[bag + "0"]), (1.0, tones[bag])], G, z_top)
            o = raw_mesh(f"ENV_peaks_{tag}_{bag}", verts, faces, m, smooth=False)
            o.visible_shadow = False
            out.append(o)
    return out


def build_mountains():
    north = {"haze": (0.95, 0.80, 0.74), "rl0": (0.80, 0.72, 0.84), "rl": (0.64, 0.62, 0.88), "rd0": (0.68, 0.62, 0.80), "rd": (0.44, 0.46, 0.76),
             "sl0": (1.0, 0.95, 0.92), "sl": (1.0, 0.98, 0.96), "sd0": (0.84, 0.84, 0.96), "sd": (0.78, 0.84, 0.98)}
    # the far range in the north, in front of the sky card (y 178). No tall peak behind the moon (x -13).
    peaks_mesh("n", [(-250, 170, 60, 52), (-196, 168, 52, 66), (-146, 171, 46, 50), (-104, 167, 44, 70), (-66, 170, 34, 46), (-40, 172, 22, 24),
                     (12, 172, 22, 22), (40, 170, 34, 44), (78, 167, 46, 72), (120, 171, 44, 52), (166, 168, 52, 64), (220, 170, 56, 50), (275, 171, 60, 58)],
               north, 60.0, seed=5)
    # a nearer, lower, greener range in front of its feet
    near = {"haze": (0.80, 0.80, 0.70), "rl0": (0.56, 0.70, 0.66), "rl": (0.46, 0.64, 0.66), "rd0": (0.44, 0.60, 0.62), "rd": (0.32, 0.50, 0.60)}
    peaks_mesh("n2", [(-210, 152, 40, 26), (-158, 150, 34, 30), (-118, 153, 30, 22), (104, 152, 30, 24), (150, 150, 36, 30), (200, 153, 40, 24)],
               near, 26.0, seed=9, snow=False)
    # low golden ridges the other way, under the sun, and to east and west
    gold = {"haze": (1.0, 0.84, 0.60), "rl0": (0.90, 0.76, 0.62), "rl": (0.74, 0.66, 0.74), "rd0": (0.84, 0.70, 0.62), "rd": (0.62, 0.56, 0.72),
            "sl0": (1.0, 0.95, 0.88), "sl": (1.0, 0.97, 0.92), "sd0": (0.92, 0.86, 0.90), "sd": (0.86, 0.86, 0.96)}
    ring = []
    rnd = random.Random(12)
    for dg in range(-170, 11, 15):
        r = rnd.uniform(228, 246)
        ring.append((r * math.cos(D(dg)), r * math.sin(D(dg)), rnd.uniform(40, 58), rnd.uniform(26, 40) * (0.8 if -130 < dg < -50 else 1.0)))
    peaks_mesh("s", ring, gold, 40.0, seed=14)
    for i, (x, y, z, s, sp) in enumerate(((-96, 150, 30, 11.0, 1.3), (92, 156, 40, 12.0, 1.0), (-30, 160, 58, 9.0, 1.6), (150, 150, 24, 10.0, 1.2), (-170, 150, 44, 13.0, 0.9))):
        e = build_cloud(f"o{i}", (x, y, z), s, 50 + i)
        track(e, "location")
        S["always"].append(lambda t, f, e=e, x=x, y=y, z=z, sp=sp: setattr(e, "location", (x + sp * t, y, z)))


def ribbon(name, key, pts, w0, w1, n=60, z=0.08):
    line = [cr([tuple(p) + (0.0,) for p in pts], i / (n - 1)) for i in range(n)]
    verts, faces = [], []
    for i, p in enumerate(line):
        q, r = line[min(i + 1, n - 1)], line[max(i - 1, 0)]
        d = Vector((q[0] - r[0], q[1] - r[1], 0)).normalized()
        s = Vector((-d.y, d.x, 0)) * (lerp(w0, w1, i / (n - 1)) / 2)
        zz = ground_z(p[0], p[1]) + z
        verts += [(p[0] + s.x, p[1] + s.y, zz), (p[0] - s.x, p[1] - s.y, zz)]
    for i in range(n - 1):
        faces.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    o = raw_mesh(name, verts, faces, key, smooth=False)
    o.visible_shadow = False
    return line


def pines_mesh(name, items):
    """Many pines in three meshes (one per tier's green): (x, y, height, radius)."""
    bags = {"pine_d": ([], []), "pine_m": ([], []), "pine_l": ([], [])}
    NS = 7
    for x, y, h, r in items:
        z0 = ground_z(x, y) - 0.2
        for ti, key in enumerate(("pine_d", "pine_m", "pine_l")):
            verts, faces = bags[key]
            b = len(verts)
            zb, rr, hh = z0 + h * (0.10 + 0.25 * ti), r * (1.0 - 0.26 * ti), h * 0.46
            for k in range(NS):
                a = TAU * k / NS + ti
                verts.append((x + rr * math.cos(a), y + rr * math.sin(a), zb))
            verts.append((x, y, zb + hh))
            faces += [(b + k, b + (k + 1) % NS, b + NS) for k in range(NS)]
    for key, (verts, faces) in bags.items():
        raw_mesh(f"ENV_pines_{name}_{key}", verts, faces, key, smooth=False).visible_shadow = False


def cottage(tag, x, y, yaw, s, wall, roofkey):
    z = ground_z(x, y)
    e = empty("RIG_cot_" + tag, (x, y, z), rot=(0, 0, D(yaw)))
    w, d, h = 5.0 * s, 4.0 * s, 2.8 * s
    box("ENV_cot_wall_" + tag, wall, (0, 0, h / 2), (w, d, h), parent=e)
    rh, ov = 2.6 * s, 0.5 * s
    raw_mesh("ENV_cot_roof_" + tag, [(-w / 2 - ov, -d / 2 - ov, h), (w / 2 + ov, -d / 2 - ov, h), (w / 2 + ov, d / 2 + ov, h), (-w / 2 - ov, d / 2 + ov, h),
                                     (-w / 2 - ov * 0.4, 0, h + rh), (w / 2 + ov * 0.4, 0, h + rh)],
             [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0)], roofkey, parent=e, smooth=False)
    win = emit_material("M3_wwin", (1.0, 0.76, 0.38), 2.2)
    for i, (wx, wz, ww, wh) in enumerate(((-1.4 * s, 1.5 * s, 0.9 * s, 0.9 * s), (1.4 * s, 1.5 * s, 0.9 * s, 0.9 * s))):
        raw_mesh(f"ENV_cot_win_{tag}{i}", [(wx - ww / 2, -d / 2 - 0.03, wz - wh / 2), (wx + ww / 2, -d / 2 - 0.03, wz - wh / 2), (wx + ww / 2, -d / 2 - 0.03, wz + wh / 2),
                                           (wx - ww / 2, -d / 2 - 0.03, wz + wh / 2)], [(0, 1, 2, 3)], win, parent=e, smooth=False)
    box("ENV_cot_door_" + tag, "door", (0, -d / 2 - 0.02, 0.95 * s), (0.9 * s, 0.08, 1.9 * s), parent=e)
    box("ENV_cot_chim_" + tag, "stone_l", (w * 0.28, d * 0.12, h + rh * 0.8), (0.6 * s, 0.6 * s, 1.6 * s), parent=e)
    return e


def build_land():
    rnd = random.Random(23)
    # rolling ground: wide low rises in other greens
    rises = (("meadow_l", -68, 34, 28, 24, 6.0), ("meadow_d", 46, 52, 40, 24, 5.0), ("meadow_y", -76, 84, 32, 22, 9.0), ("meadow_l", 80, 96, 44, 26, 8.0),
             ("meadow_y", 26, 28, 20, 14, 3.0), ("meadow_l", -104, 30, 30, 30, 7.0), ("meadow_d", 104, 40, 30, 34, 7.0),
             ("meadow_l", -66, -48, 26, 22, 4.0), ("meadow_y", 40, -36, 34, 20, 4.5), ("meadow_d", -74, -14, 26, 24, 6.0), ("meadow_l", 76, -8, 30, 24, 6.0),
             ("meadow_y", 8, 96, 26, 14, 4.0))                    # none of them under the river
    for i, (key, x, y, rx, ry, hgt) in enumerate(rises):
        sphere(f"ENV_rise{i}", key, (x, y, G - hgt), (rx, ry, 2 * hgt)).visible_shadow = False
        LAND.append((x, y, G - hgt, rx, ry, 2 * hgt))
    # fields: a patchwork on the flat between the rises, each striped with its own darker rows
    bags = {}
    for (x, y, w, d, yaw, key) in ((-64, 52, 24, 16, 18, "field_gold"), (-88, 66, 20, 14, -10, "field_lav"), (-52, 100, 26, 14, 8, "field_gr"),
                                   (62, 72, 26, 16, -14, "field_gold"), (34, 80, 18, 14, 10, "field_lav"), (92, 62, 22, 16, 22, "field_gr"),
                                   (-112, 96, 26, 18, -6, "field_gold"), (118, 104, 28, 16, 8, "field_lav"), (20, 112, 26, 12, -4, "field_gold"),
                                   (-30, 120, 24, 12, 12, "field_lav")):
        a = D(yaw)
        ux, uy = Vector((math.cos(a), math.sin(a), 0)), Vector((-math.sin(a), math.cos(a), 0))

        def quad(k, u0, u1, v0, v1, lift):
            verts, faces = bags.setdefault(k, ([], []))
            b = len(verts)
            for u, v in ((u0, v0), (u1, v0), (u1, v1), (u0, v1)):
                p = Vector((x, y, 0)) + ux * u + uy * v
                verts.append((p.x, p.y, ground_z(p.x, p.y) + lift))
            faces.append((b, b + 1, b + 2, b + 3))
        quad(key, -w / 2, w / 2, -d / 2, d / 2, 0.10)
        rows = 7
        for r in range(rows):
            v = -d / 2 + d * (r + 0.5) / rows
            quad(key + "_d", -w / 2 + 0.6, w / 2 - 0.6, v - d / rows * 0.2, v + d / rows * 0.2, 0.16)
    for key, (verts, faces) in bags.items():
        raw_mesh("ENV_fields_" + key, verts, faces, key, smooth=False).visible_shadow = False
    # the river, down from the mountains and past the tower on the west; the path, from the door to the village
    river = [(-16, 172), (-34, 142), (-28, 114), (-40, 90), (-34, 66), (-41, 46), (-36, 26), (-42, 8), (-46, -12), (-44, -36), (-40, -66), (-46, -110)]   # well west of the tower: close by, it read as a blue ramp
    RIVER[:] = river
    ribbon("ENV_river", "river", river, 3.6, 6.0, n=110, z=0.12)
    ribbon("ENV_river_light", "river_l", river, 0.7, 1.2, n=110, z=0.18)
    ribbon("ENV_path", "path", [(-3.4, -3.6), (-9, -7), (-15, -3), (-22, 6), (-30, 14), (-39, 17), (-47, 22), (-54, 30)], 1.8, 2.2, n=60, z=0.14)
    ribbon("ENV_path_e", "path", [(3.6, -3.4), (10, -2), (18, 6), (28, 14), (40, 18), (56, 20)], 1.8, 2.0, n=50, z=0.14)
    # the bridge where the path meets the river
    bz = G + 0.2
    ba = D(-24)
    box("ENV_bridge", "stone_l", (-39.0, 17.0, bz + 0.35), (9.5, 3.0, 0.7), rot=(0, 0, ba))
    for s in (-1, 1):
        box(f"ENV_bridge_rail{s}", "stone", (-39.0 - s * 1.45 * math.sin(ba), 17.0 + s * 1.45 * math.cos(ba), bz + 1.05), (9.5, 0.3, 0.7), rot=(0, 0, ba))
    # the village, west of the river, and a few houses out east
    for tag, x, y, yaw, s, wall, roofkey in (("a", -49, 29, 12, 1.0, "cot_w1", "cot_r2"), ("b", -50, 42, -8, 1.15, "cot_w2", "cot_r1"), ("c", -58, 34, 20, 0.95, "cot_w1", "cot_r3"),
                                            ("d", -46, 52, 4, 1.0, "cot_w3", "cot_r2"), ("e", -66, 46, -14, 1.2, "cot_w1", "cot_r1"), ("f", -57, 57, 28, 0.9, "cot_w2", "cot_r3"),
                                            ("g", -74, 58, 6, 1.0, "cot_w1", "cot_r2"), ("h", 42, 24, -16, 1.1, "cot_w1", "cot_r1"), ("i", 54, 30, 10, 1.0, "cot_w2", "cot_r2"),
                                            ("j", 48, 40, -4, 1.15, "cot_w3", "cot_r3"), ("k", 64, 22, 18, 0.95, "cot_w1", "cot_r2"), ("l", 24, 34, 8, 0.9, "cot_w2", "cot_r1")):
        cottage(tag, x, y, yaw, s, wall, roofkey)
    # the windmill on the rise in the north-west: its sails turn
    mx, my = -76.0, 84.0
    mz = ground_z(mx, my) - 0.3
    cone("ENV_mill", "cot_w1", (mx, my, mz), 3.0, 1.9, 11.0)
    cone("ENV_mill_cap", "cot_r2", (mx, my, mz + 11.0), 2.5, 0.05, 3.0)
    hub = empty("RIG_mill_hub", (mx, my - 2.5, mz + 10.4))
    track(hub, "rotation_euler")
    for i in range(4):
        arm = empty(f"RIG_mill_arm{i}", (0, 0, 0), parent=hub, rot=(0, D(90 * i), 0))
        box(f"ENV_mill_spar{i}", "door", (0, 0, 4.0), (0.28, 0.2, 8.0), parent=arm)
        box(f"ENV_mill_sail{i}", "wool", (0.85, 0, 4.9), (1.5, 0.08, 5.6), parent=arm)
    S["always"].append(lambda t, f: setattr(hub, "rotation_euler", (0, TAU * 0.11 * t, 0)))
    # pine woods: a belt at the mountains' feet, groves on the rises, stragglers between
    pines = []

    def grove(cx, cy, sx, sy, n, h0=7.0, h1=13.0):
        for _ in range(n):
            x, y = cx + rnd.gauss(0, sx), cy + rnd.gauss(0, sy)
            if math.hypot(x, y) < 13 or (abs(x) < 9 and 0 < y < 36):   # not against the tower, not in the north window's view just behind it
                continue
            if any(math.hypot(x - lerp(a[0], b[0], u), y - lerp(a[1], b[1], u)) < 7.0 for a, b in zip(RIVER, RIVER[1:]) for u in (0.0, 0.25, 0.5, 0.75)):
                continue                                          # nor standing in the river
            h = rnd.uniform(h0, h1)
            pines.append((x, y, h, h * rnd.uniform(0.26, 0.36)))
    for x in range(-230, 231, 20):
        grove(x, 134 + 6 * math.sin(x * 0.05), 12, 9, 22, 9.0, 16.0)
    for cx, cy, sx, sy, n in ((-96, 34, 12, 12, 26), (104, 40, 12, 12, 26), (-30, 72, 9, 6, 16), (44, 60, 12, 6, 18), (-108, 70, 12, 10, 22), (80, 100, 14, 8, 24),
                              (-24, -44, 12, 8, 18), (44, -40, 12, 8, 18), (-72, -18, 10, 10, 18), (78, -6, 10, 10, 18), (-16, 34, 4, 5, 9), (17, 26, 4, 5, 9),
                              (-130, 20, 16, 30, 30), (132, 10, 16, 30, 30), (0, 104, 12, 5, 14), (-30, 8, 3, 6, 7), (31, -4, 4, 6, 8)):
        grove(cx, cy, sx, sy, n)
    pines_mesh("all", pines)
    # more leafy trees close round the tower, their tops well under the window sills
    for i, (x, y, top, R) in enumerate(((-16.5, 5.0, -6.2, 3.4), (-24.0, -7.0, -5.6, 3.8), (17.5, 3.0, -6.4, 3.2), (23.0, -7.5, -5.4, 3.9), (-12.0, 16.0, -7.2, 3.0),
                                        (13.5, 17.5, -7.0, 3.1), (-27.0, 13.0, -6.0, 3.6), (28.0, 12.0, -6.2, 3.5), (-19.0, -18.0, -6.0, 3.6), (19.0, -19.0, -6.4, 3.4))):
        cone(f"ENV_otrunk{i}", "bark", (x, y, G), 0.55, 0.28, top - G)
        build_canopy(f"o{i}", (x, y, top), R, 120 + i)
    # flowers in drifts over the near meadow
    fl = {"fl_pink": [], "fl_white": [], "yellow": [], "fl_lilac": []}
    for _ in range(26):
        cx, cy = rnd.uniform(-34, 34), rnd.uniform(-30, 44)
        if math.hypot(cx, cy) < 7 or (abs(cx) < 7 and cy > 0):
            continue
        key = rnd.choice(list(fl))
        for _ in range(rnd.randint(22, 40)):
            x, y = cx + rnd.gauss(0, 2.6), cy + rnd.gauss(0, 1.8)
            r = rnd.uniform(0.26, 0.46)
            fl[key].append(((x, y, ground_z(x, y) + 0.22), (r, r, r * 0.6)))
    for key, items in fl.items():
        blobs_mesh("ENV_meadow_" + key, key, items, sub=1).visible_shadow = False
    # a pumpkin patch by the door, rocks by the river, sheep in a field
    blobs_mesh("ENV_pumpkins", "pumpkin", [((x, y, G + r * 0.62), (r, r, r * 0.74)) for x, y, r in
                                           ((-7.6, -6.4, 0.95), (-9.4, -4.6, 0.70), (-6.2, -8.6, 0.62), (-10.8, -7.4, 1.05), (-8.6, -9.4, 0.55), (-5.0, -5.6, 0.50),
                                            (6.4, -7.2, 0.85), (8.2, -5.4, 0.60), (5.2, -9.0, 0.66))], sub=2, lumpy=0.10, seed=3)
    blobs_mesh("ENV_pumpkin_leaves", "leaf_m", [((x + dx, y + dy, G + 0.25), (0.7, 0.6, 0.22)) for x, y in ((-8.4, -5.6), (-7.0, -7.6), (-10.0, -8.4), (6.8, -6.2), (5.8, -8.2))
                                                for dx, dy in ((0.6, 0.5), (-0.7, 0.3), (0.1, -0.8))], sub=1)
    blobs_mesh("ENV_rocks", "rock", [((x, y, ground_z(x, y) + r * 0.3), (r, r * 0.8, r * 0.6)) for x, y, r in
                                     ((-33.0, 30.0, 1.3), (-45.5, 9.0, 1.6), (-42.5, -8.0, 1.0), (-38.0, 60.0, 1.8), (-30.0, 70.0, 1.4), (-44.5, 44.0, 1.0), (-36.5, 24.0, 0.7), (-40.2, 6.0, 0.6))], sub=1, lumpy=0.2, seed=5)
    wool, heads = [], []
    for x, y in ((52, 56), (56, 52), (60, 58), (64, 51), (49, 50), (58, 63), (67, 57), (-84, 40), (-88, 46), (-80, 46)):
        z = ground_z(x, y)
        wool.append(((x, y, z + 0.8), (1.0, 0.75, 0.70)))
        heads.append(((x + 0.9, y - 0.2, z + 0.95), 0.32))
    blobs_mesh("ENV_sheep", "wool", wool, sub=2, lumpy=0.15, seed=2)
    blobs_mesh("ENV_sheep_heads", "iron", heads, sub=1)


def dress_outside():
    sc = S["sc"]
    before = {o.name for o in sc.objects}
    LAND.clear()
    build_tower_dress()
    build_mountains()
    build_land()
    for o in sc.objects:
        if o.type == 'MESH' and (o.name not in before or o.name.startswith(("ENV_far_trunk", "ENV_canopy3_t"))):
            o.visible_shadow = False                              # the old far trees too: their shade lay across the foot of the tower as one hard dark band
    # Seen from above, the tree tops round the tower were navy: the sun is 12 degrees up, so a top that faces the sky is
    # in the toon's shadow step. A second, high, shadowless sun for those trees alone (light linking) paints their tops green.
    d = bpy.data.lights.new("LGT_outside_top", 'SUN')
    d.energy, d.color, d.use_shadow = 20.0, (1.0, 0.94, 0.78), False
    top = bpy.data.objects.new("LGT_outside_top", d)
    sc.collection.objects.link(top)
    top.rotation_euler = (D(28), 0, D(SUN_AZ + 90))
    only = bpy.data.collections.new("LL_outside_trees")
    for o in sc.objects:
        if o.type == 'MESH' and o.name.startswith(("ENV_canopy3_t", "ENV_canopy3_o", "ENV_canopy3_s", "ENV_far_trunk", "ENV_otrunk", "ENV_pumpkin", "ENV_meadow_fl", "ENV_meadow_yellow")):
            only.objects.link(o)
    top.light_linking.receiver_collection = only
