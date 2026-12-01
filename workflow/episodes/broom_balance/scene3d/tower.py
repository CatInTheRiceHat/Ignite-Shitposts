"""The top room of a witch's tower, Sol's witch hat and the witch's broom (2026-11-29).
exec()'d by render_clip.py after the wet-shirt film's kit (../../wet_shirt/scene3d: rig.py, base.py, street3.py), whose
comic-book look Elaine asked to keep ("i rly like the comic book style"): toon steps, deep indigo shadows with halftone
dots, golden light, no outlines. Nothing in the kit is changed.

Elaine, 2026-11-29: "for the next topic lets situate this like sol is in a witches tower and shit and has a witch hat
lol". And, giving the go: "remember that balancing means hand out and then on the tip of his hand u wanna balance the
broom up".

Layout (metres; Sol is 1.0 tall, 1.3 with the hat). One round room, radius R_IN. South is -Y: the tall arched window is
in the south wall and the low sun comes straight in through it, across the middle of the room and onto the north wall
as a glowing arch. Sol stands on the round rug in the middle and faces south (yaw 0), into the light.
  North-east:  the cauldron, tiny Sol A stirring it
  North-west:  the crooked shelf of potion bottles; under it the stair opening with its low parapet, tiny Sol B reading
  East  (+X):  the oak workbench, the stack of three books on its near corner
  overhead:    one big beam across the room south of the middle, the string of paper stars and two bundles of herbs
               tied to it
Everything that hangs is tied to what holds it. No words, letters, numbers or runes anywhere.
"""
R_IN, WALL_T, CEIL, SHAFT = 3.2, 0.38, 3.7, -13.0
WIN_HW, WIN_SILL, WIN_SPRING = 1.20, 0.55, 2.2          # half width, sill, where the arch springs (top = spring + half width)
NWIN_HW, NWIN_SILL, NWIN_SPRING = 1.30, 0.74, 2.00      # film v2: a second arched window, in the NORTH wall (tower_life.py dresses it)
SUN_EL, SUN_AZ = 12.0, -90.0                            # the low sun, due south (street3.py's sun_vec() reads these)
CAUL = (1.54, 1.84)                                     # the cauldron, in the north-east: never behind Sol from the south or from the bench
BENCH = (2.42, 0.55)                                    # the workbench's middle; it is 0.9 deep (x) and 1.7 long (y)
BENCH_H = 0.66
STACK = (2.14, -0.03)                                   # the stack of books, on the bench's near corner, in the broom's way
BOOK = (0.40, 0.29, 0.105)
BOOK_REST = (((1.22, -0.80, 0.055), (0, 0, 0.7)), ((1.80, -0.86, 0.055), (0.0, 0.0, -0.5)))     # where the two knocked-off books end up
BROOM_L = 1.92                                          # the broom, bare tip to the ends of the straw
BROOM_LEAN = ((1.58, 0.45, 0.0), (0.492, 0.0, 0.871))   # where it leans on the bench at the start: straw on the floor, handle on the bench's edge
BROOM_FALLEN = ((0.85, -0.20, 0.115), (0.972, -0.233, -0.045))    # where it lies after the crash: the straw end, and the way the handle points
SOLC = (0.0, 0.0, 0.0)

C.update({
    "stone": (0.60, 0.47, 0.64), "stone_l": (0.70, 0.56, 0.68), "planks": (0.56, 0.38, 0.30), "ceil": (0.42, 0.29, 0.27),
    "beam": (0.40, 0.26, 0.22), "roof": (0.36, 0.30, 0.62), "oak": (0.62, 0.42, 0.28), "oak_d": (0.46, 0.30, 0.22),
    "iron": (0.27, 0.25, 0.36), "iron_l": (0.40, 0.38, 0.50), "birch": (0.90, 0.76, 0.54), "straw": (0.93, 0.72, 0.34),
    "cord": (0.42, 0.22, 0.26), "hat": (0.47, 0.29, 0.74), "hat_band": (0.78, 0.60, 0.95), "buckle": (0.99, 0.80, 0.26),
    "page": (0.97, 0.93, 0.82), "book_a": (0.74, 0.26, 0.30), "book_b": (0.22, 0.52, 0.56), "book_c": (0.86, 0.62, 0.22),
    "book_d": (0.45, 0.36, 0.70), "pot_amber": (0.98, 0.66, 0.20), "pot_teal": (0.20, 0.72, 0.70), "pot_plum": (0.72, 0.36, 0.80),
    "cork": (0.74, 0.56, 0.38), "twine": (0.70, 0.56, 0.38), "pstar": (0.99, 0.82, 0.30), "herb": (0.42, 0.56, 0.32),
    "herb_l": (0.62, 0.66, 0.36), "meadow": (0.50, 0.60, 0.30), "hill": (0.66, 0.68, 0.46), "hill_b": (0.80, 0.72, 0.52), "casement": (0.52, 0.34, 0.26),
    "stool": (0.58, 0.40, 0.28), "hole": (0.07, 0.05, 0.14),
})
SURF.update({
    "planks": {"kind": "gouache", "pattern": True, "brick": (2.6, 0.27), "joint": 0.012, "dab": 0.20, "dab_scale": 1.6,
               "streak": (1.2, 26.0, 9.0), "mortar_mul": (0.50, 0.44, 0.56, 1), "wobble": 0.02},
    "ceil": {"kind": "gouache", "pattern": True, "brick": (3.0, 0.34), "joint": 0.014, "dab": 0.16, "dab_scale": 1.6,
             "mortar_mul": (0.55, 0.5, 0.6, 1), "wobble": 0.02},
    "beam": {"kind": "gouache", "dab": 0.20, "dab_scale": 2.0, "streak": (1.5, 24.0, 24.0)},
    "roof": {"kind": "gouache", "dab": 0.22, "dab_scale": 1.2},
    "oak": {"kind": "gouache", "dab": 0.20, "dab_scale": 3.0, "streak": (30.0, 3.0, 30.0)},
    "oak_d": {"kind": "gouache", "dab": 0.18, "dab_scale": 3.0, "streak": (30.0, 30.0, 3.0)},
    "casement": {"kind": "gouache", "dab": 0.16, "dab_scale": 4.0},
    "iron": {"kind": "gouache", "dab": 0.16, "dab_scale": 5.0}, "iron_l": {"kind": "gouache", "dab": 0.12, "dab_scale": 5.0},
    "stone_l": {"kind": "gouache", "dab": 0.18, "dab_scale": 2.2},
    "birch": {"kind": "gouache", "dab": 0.10, "dab_scale": 9.0, "toon": {"rim": (1.0, 0.80, 0.50)}},
    "straw": {"kind": "gouache", "dab": 0.20, "dab_scale": 7.0, "streak": (26.0, 26.0, 2.0), "toon": {"rim": (1.0, 0.80, 0.50)}},
    "cord": {"kind": "gouache", "dab": 0.10, "dab_scale": 9.0},
    # the hat keeps a rich violet in the shade and a gold edge in the light, so it never sinks into the plum wall behind it
    "hat": {"kind": "gouache", "dab": 0.12, "dab_scale": 7.0, "toon": {"rim": (1.0, 0.72, 0.46)}},
    "hat_band": {"kind": "gouache", "dab": 0.08, "dab_scale": 9.0, "toon": {"rim": (1.0, 0.72, 0.46)}},
    "buckle": {"kind": "gouache", "dab": 0.06, "dab_scale": 9.0, "toon": {"rim": (1.0, 0.9, 0.6)}},
    "page": {"kind": "gouache", "dab": 0.06, "dab_scale": 9.0},
    "book_a": {"kind": "gouache", "dab": 0.14, "dab_scale": 6.0}, "book_b": {"kind": "gouache", "dab": 0.14, "dab_scale": 6.0},
    "book_c": {"kind": "gouache", "dab": 0.14, "dab_scale": 6.0}, "book_d": {"kind": "gouache", "dab": 0.14, "dab_scale": 6.0},
    "cork": {"kind": "gouache", "dab": 0.10, "dab_scale": 9.0}, "twine": {"kind": "gouache", "dab": 0.08},
    "pstar": {"kind": "gouache", "dab": 0.06, "dab_scale": 9.0, "toon": {"shadow": (0.80, 0.66, 0.74), "mid": (0.94, 0.88, 0.90), "crevice": 0.0}},
    "herb": {"kind": "gouache", "dab": 0.16, "dab_scale": 8.0}, "herb_l": {"kind": "gouache", "dab": 0.16, "dab_scale": 8.0},
    "meadow": {"kind": "flat"}, "stool": {"kind": "gouache", "dab": 0.14, "dab_scale": 5.0},
    "hill": {"kind": "flat"}, "hill_b": {"kind": "flat"},
    "hole": {"kind": "flat"},
})
for _k, _g in (("pot_amber", (1.0, 0.70, 0.20)), ("pot_teal", (0.20, 0.95, 0.85)), ("pot_plum", (0.85, 0.40, 1.0))):
    SURF[_k] = {"kind": "gouache", "dab": 0.06, "dab_scale": 9.0, "toon": {"shadow": (0.80, 0.74, 0.92), "mid": (0.94, 0.90, 0.98), "crevice": 0.0,
                                                                        "glow": (_g, 0.42, 0.0, 0.0, 0.10, 0.20)}}


def sec(s):
    return int(round(s * 30))


def polar(r, deg, z=0.0):
    return (r * math.cos(D(deg)), r * math.sin(D(deg)), z)


def lathe(name, key, prof, seg=28, parent=None, loc=(0, 0, 0), ridges=0, ridge=0.0, ragged=0.0, seed=0, smooth=True):
    """A turned shape: the profile [(radius, height), ...] spun round Z. ridges/ridge: lengthwise flutes (a bundle of
    twigs). ragged: the last ring's height is uneven by this much (twig ends)."""
    rnd = random.Random(seed)
    verts, faces = [], []
    n = len(prof)
    for i, (r, z) in enumerate(prof):
        for k in range(seg):
            a = TAU * k / seg
            rr = r * (1 + ridge * math.cos(ridges * a + 0.6 * i)) if ridges else r
            zz = z + (rnd.uniform(-ragged, ragged) if ragged and i == n - 1 else 0.0)
            verts.append((rr * math.cos(a), rr * math.sin(a), zz))
    for i in range(n - 1):
        for k in range(seg):
            faces.append((i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k))
    faces.append(tuple(range(seg))[::-1])
    faces.append(tuple(range((n - 1) * seg, n * seg)))
    return fix_normals(raw_mesh(name, verts, faces, key, parent=parent, smooth=smooth, loc=loc))


def emit_material(name, rgb, strength=1.0, alpha=1.0, soft=False):
    """Light with no shading: a glowing thing (the brew, a lantern's flame), or with soft=True a ball of glow that
    fades to nothing at its edge."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = _lin(rgb)
    em.inputs["Strength"].default_value = strength
    out = nt.nodes["Material Output"]
    if alpha >= 1.0 and not soft:
        nt.links.new(em.outputs[0], out.inputs["Surface"])
        return m
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    mx.inputs[0].default_value = alpha
    if soft:
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.5
        pw = nt.nodes.new("ShaderNodeMath")
        pw.operation = 'POWER'
        pw.inputs[1].default_value = 2.2
        ml = nt.nodes.new("ShaderNodeMath")
        ml.operation = 'MULTIPLY'
        ml.inputs[1].default_value = alpha
        inv = nt.nodes.new("ShaderNodeMath")
        inv.operation = 'SUBTRACT'
        inv.inputs[0].default_value = 1.0
        nt.links.new(lw.outputs["Facing"], inv.inputs[1])
        nt.links.new(inv.outputs[0], pw.inputs[0])
        nt.links.new(pw.outputs[0], ml.inputs[0])
        nt.links.new(ml.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    m.surface_render_method = 'BLENDED'
    return m


def stone_material():
    """The tower's wall: plum stone laid in courses round the curve (the block pattern follows the wall's own angle and
    height, so it wraps the cylinder), each block a shade apart, painted in dabs. Toon-shaded like everything else."""
    m = bpy.data.materials.get("M3_tower_stone")
    if m:
        return m
    m = bpy.data.materials.new("M3_tower_stone")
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
    ar.inputs[1].default_value = R_IN
    nt.links.new(at.outputs[0], ar.inputs[0])
    wob = nt.nodes.new("ShaderNodeTexNoise")
    wob.inputs["Scale"].default_value = 1.6
    nt.links.new(geo.outputs["Position"], wob.inputs["Vector"])
    wz = nt.nodes.new("ShaderNodeMath")
    wz.operation = 'MULTIPLY_ADD'
    wz.inputs[1].default_value = 0.07
    nt.links.new(wob.outputs[0], wz.inputs[0])
    nt.links.new(sep.outputs["Z"], wz.inputs[2])
    cmb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(ar.outputs[0], cmb.inputs["X"])
    nt.links.new(wz.outputs[0], cmb.inputs["Y"])
    br = nt.nodes.new("ShaderNodeTexBrick")
    br.offset = 0.5
    br.inputs["Color1"].default_value = (1, 1, 1, 1)
    br.inputs["Color2"].default_value = (0.74, 0.72, 0.84, 1)
    br.inputs["Mortar"].default_value = (0.42, 0.36, 0.52, 1)
    br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.020
    br.inputs["Mortar Smooth"].default_value = 0.3
    br.inputs["Bias"].default_value = -0.2
    br.inputs["Brick Width"].default_value = 0.74
    br.inputs["Row Height"].default_value = 0.36
    nt.links.new(cmb.outputs[0], br.inputs["Vector"])
    dab = nt.nodes.new("ShaderNodeTexNoise")
    dab.inputs["Scale"].default_value = 1.4
    dab.inputs["Detail"].default_value = 2.5
    nt.links.new(geo.outputs["Position"], dab.inputs["Vector"])
    tone = nt.nodes.new("ShaderNodeMix")
    tone.data_type = 'RGBA'
    rgb = C["stone"]
    tone.inputs["A"].default_value = _lin(_shade((rgb[0] * 0.95, rgb[1] * 0.95, rgb[2] * 1.04), 0.84))
    tone.inputs["B"].default_value = _lin(_shade((rgb[0] * 1.04, rgb[1] * 1.0, rgb[2] * 0.97), 1.12))
    nt.links.new(dab.outputs[0], tone.inputs["Factor"])
    mul = nt.nodes.new("ShaderNodeMix")
    mul.data_type, mul.blend_type = 'RGBA', 'MULTIPLY'
    mul.inputs["Factor"].default_value = 1.0
    nt.links.new(tone.outputs["Result"], mul.inputs["A"])
    nt.links.new(br.outputs["Color"], mul.inputs["B"])
    nt.links.new(mul.outputs["Result"], b.inputs["Base Color"])
    _toon(m, lit=(1.24, 1.02, 0.80))
    return m


def rug_material():
    """The round rug: rings of plum, cream, teal and marigold round a starry middle, a little worn."""
    m = bpy.data.materials.new("M3_rug")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ln = nt.nodes.new("ShaderNodeVectorMath")
    ln.operation = 'LENGTH'
    nt.links.new(tc.outputs["Object"], ln.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr_ = ramp.color_ramp
    cr_.interpolation = 'CONSTANT'
    bands = ((0.0, (0.86, 0.62, 0.24)), (0.16, (0.50, 0.26, 0.50)), (0.42, (0.95, 0.88, 0.74)), (0.50, (0.24, 0.52, 0.56)),
             (0.70, (0.95, 0.88, 0.74)), (0.76, (0.72, 0.30, 0.36)), (0.93, (0.86, 0.62, 0.24)))
    cr_.elements[0].position, cr_.elements[0].color = bands[0][0], _lin(bands[0][1])
    cr_.elements[1].position, cr_.elements[1].color = bands[1][0], _lin(bands[1][1])
    for p, c in bands[2:]:
        e = cr_.elements.new(p)
        e.color = _lin(c)
    nt.links.new(ln.outputs["Value"], ramp.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 5.0
    nz.inputs["Detail"].default_value = 3.0
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    dk = nt.nodes.new("ShaderNodeMix")
    dk.data_type, dk.blend_type = 'RGBA', 'MULTIPLY'
    dk.inputs["B"].default_value = (0.80, 0.76, 0.84, 1)
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.45, 0.70
    nt.links.new(nz.outputs[0], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], dk.inputs["Factor"])
    nt.links.new(ramp.outputs["Color"], dk.inputs["A"])
    nt.links.new(dk.outputs["Result"], b.inputs["Base Color"])
    _toon(m)
    return m


# ================================================================ the shell: wall, window, floor, ceiling, roof
def build_shell():
    N = 96
    ri, ro, zt = R_IN, R_IN + WALL_T, CEIL + 0.5
    bm = bmesh.new()
    ring = {}
    for tag, r, z in (("ib", ri, SHAFT), ("it", ri, zt), ("ob", ro, SHAFT), ("ot", ro, zt)):
        ring[tag] = [bm.verts.new((r * math.cos(TAU * i / N), r * math.sin(TAU * i / N), z)) for i in range(N)]
    for i in range(N):
        j = (i + 1) % N
        bm.faces.new((ring["ib"][i], ring["it"][i], ring["it"][j], ring["ib"][j]))
        bm.faces.new((ring["ob"][j], ring["ot"][j], ring["ot"][i], ring["ob"][i]))
        bm.faces.new((ring["it"][i], ring["ot"][i], ring["ot"][j], ring["it"][j]))
        bm.faces.new((ring["ib"][j], ring["ob"][j], ring["ob"][i], ring["ib"][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    me = bpy.data.meshes.new("ENV_tower_wall")
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    wall = link(bpy.data.objects.new("ENV_tower_wall", me))
    me.materials.append(stone_material())
    # the window: an arched hole cut straight through the south wall
    prof = [(-WIN_HW, WIN_SILL), (WIN_HW, WIN_SILL)] + [(WIN_HW * math.cos(a), WIN_SPRING + WIN_HW * math.sin(a))
                                                         for a in [math.pi * k / 24 for k in range(25)]]
    y0, y1 = -(ro + 0.6), -(ri - 1.1)
    verts = [(x, y0, z) for x, z in prof] + [(x, y1, z) for x, z in prof]
    n = len(prof)
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    cut = raw_mesh("ENV_tower_window_cut", verts, faces, mat("stone_l"), smooth=False)
    fix_normals(cut)
    cut.hide_render = True
    cut.display_type = 'WIRE'
    md = wall.modifiers.new("window", 'BOOLEAN')
    md.operation, md.object = 'DIFFERENCE', cut
    try:
        md.solver = 'EXACT'
    except Exception:
        pass
    # film v2: the north window, the same kind of hole through the opposite wall
    prof = [(-NWIN_HW, NWIN_SILL), (NWIN_HW, NWIN_SILL)] + [(NWIN_HW * math.cos(a), NWIN_SPRING + NWIN_HW * math.sin(a))
                                                           for a in [math.pi * k / 24 for k in range(25)]]
    y0, y1 = ri - 1.1, ro + 0.6
    verts = [(x, y0, z) for x, z in prof] + [(x, y1, z) for x, z in prof]
    n = len(prof)
    faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    cut2 = raw_mesh("ENV_tower_window_cut_n", verts, faces, mat("stone_l"), smooth=False)
    fix_normals(cut2)
    cut2.hide_render = True
    cut2.display_type = 'WIRE'
    md2 = wall.modifiers.new("window_n", 'BOOLEAN')
    md2.operation, md2.object = 'DIFFERENCE', cut2
    try:
        md2.solver = 'EXACT'
    except Exception:
        pass
    # floor, ceiling, roof
    bmf = bmesh.new()
    bmesh.ops.create_circle(bmf, cap_ends=True, segments=64, radius=ro - 0.05)
    mesh_obj("ENV_tower_floor", bmf, "planks", (0, 0, 0), smooth=False)
    bmc = bmesh.new()
    bmesh.ops.create_circle(bmc, cap_ends=True, segments=64, radius=ro - 0.05)
    mesh_obj("ENV_tower_ceiling", bmc, "ceil", (0, 0, CEIL), rot=(D(180), 0, 0), smooth=False)
    cone("ENV_tower_roof", "roof", (0, 0, zt), ro + 0.62, 0.02, 4.4, smooth=True)
    torus("ENV_tower_eave", "beam", (0, 0, zt), ro + 0.50, 0.11)
    box("ENV_tower_beam", "beam", (0, -0.9, 3.27), (2 * ri + 0.2, 0.26, 0.28))
    for i, x in enumerate((-1.7, 1.7)):
        box(f"ENV_tower_rafter{i}", "beam", (x, 0, 3.46), (0.20, 2 * ri * 0.86, 0.22))
    # the rug
    bmr = bmesh.new()
    bmesh.ops.create_circle(bmr, cap_ends=True, segments=64, radius=1.0)
    rug = mesh_obj("ENV_rug", bmr, "planks", (0, 0, 0.003), (1.5, 1.5, 1.0), smooth=False)
    rug.data.materials[0] = rug_material()
    return wall


def build_window():
    """Stone trim round the arch, a transom bar at the spring line, a fanlight above it with a crescent moon in gold
    glass, and two wooden casements swung wide open into the room. The opening below the transom is clear."""
    yi, yo = -math.sqrt(R_IN ** 2 - WIN_HW ** 2), -(R_IN + WALL_T)
    for tag, y in (("in", yi + 0.03), ("out", yo - 0.02)):
        pts = [(-WIN_HW - 0.02, y, WIN_SILL)] + [((WIN_HW + 0.02) * math.cos(a), y, WIN_SPRING + (WIN_HW + 0.02) * math.sin(a))
                                                 for a in [math.pi - math.pi * k / 16 for k in range(17)]] + [(WIN_HW + 0.02, y, WIN_SILL)]
        limb("ENV_win_trim_" + tag, "stone_l", pts, 0.075, 0.075, seg=8)
    box("ENV_win_sill", "stone_l", (0, (yi + yo) / 2, WIN_SILL - 0.04), (2 * WIN_HW + 0.30, WALL_T + 0.34, 0.09))
    ym = (yi + yo) / 2 - 0.02
    box("ENV_win_transom", "casement", (0, ym, WIN_SPRING), (2 * WIN_HW, 0.08, 0.08))
    # the fanlight: pale gold glass, and a crescent of deeper gold in it
    arc = [(WIN_HW * 0.98 * math.cos(a), ym, WIN_SPRING + WIN_HW * 0.98 * math.sin(a)) for a in [math.pi * k / 24 for k in range(25)]]
    fan = raw_mesh("ENV_win_fanlight", [(0, ym, WIN_SPRING)] + arc, [(0, i + 1, i + 2) for i in range(24)],
                   emit_material("M3_fanlight", (1.0, 0.86, 0.56), 1.0, 0.16), smooth=False)
    fan.visible_shadow = False
    cx, cz, ro_, ri_ = 0.0, WIN_SPRING + 0.44, 0.30, 0.26
    outer = [(cx + ro_ * math.cos(a), ym - 0.01, cz + ro_ * math.sin(a)) for a in [D(60 + 240 * k / 20) for k in range(21)]]
    inner = [(cx + 0.13 + ri_ * math.cos(a), ym - 0.01, cz + 0.02 + ri_ * math.sin(a)) for a in [D(83 + 194 * k / 20) for k in range(21)]]
    raw_mesh("ENV_win_moon", outer + inner, [(i, i + 1, 21 + i + 1, 21 + i) for i in range(20)],
             emit_material("M3_moon", (1.0, 0.72, 0.22), 1.6), smooth=False)
    for i in range(3):                                            # three slim bars fan out through the glass
        a = D(45 + 45 * i)
        rod(f"ENV_win_fanbar{i}", "casement", (0, ym, WIN_SPRING), (WIN_HW * 0.97 * math.cos(a), ym, WIN_SPRING + WIN_HW * 0.97 * math.sin(a)), 0.014)
    glass = emit_material("M3_pane", (1.0, 0.90, 0.66), 0.9, 0.10)
    h = WIN_SPRING - WIN_SILL - 0.06
    for s in (-1, 1):                                             # casements: hinged at the jambs, open into the room
        hinge = empty(f"RIG_casement{s}", (s * (WIN_HW - 0.03), yi + 0.10, WIN_SILL + 0.03), rot=(0, 0, D(-s * 104)))
        w = WIN_HW - 0.04
        for nm, loc, size in (("b", (-s * w / 2, 0, 0.03), (w, 0.05, 0.06)), ("t", (-s * w / 2, 0, h - 0.03), (w, 0.05, 0.06)),
                              ("o", (-s * 0.03, 0, h / 2), (0.06, 0.05, h)), ("i", (-s * (w - 0.03), 0, h / 2), (0.06, 0.05, h)),
                              ("m", (-s * w / 2, 0, h * 0.5), (w, 0.03, 0.035)), ("v", (-s * w / 2, 0, h / 2), (0.035, 0.03, h))):
            box(f"ENV_casement{s}_{nm}", "casement", loc, size, parent=hinge)
        pane = box(f"ENV_casement{s}_glass", "casement", (-s * w / 2, 0, h / 2), (w - 0.08, 0.008, h - 0.08), parent=hinge)
        pane.data.materials[0] = glass
        pane.visible_shadow = False
    # ivy creeping in round the frame, and up the outside
    rnd = random.Random(7)
    lv = {"leaf_d": [], "leaf_m": [], "leaf_l": []}
    for side, y, n_out in ((1, yi + 0.02, Vector((0, 1, 0))), (-1, yo - 0.02, Vector((0, -1, 0)))):
        for i in range(150 if side == 1 else 220):
            u = rnd.random()
            if u < 0.5:                                           # round the arch
                a = rnd.uniform(-0.15, math.pi + 0.15)
                rr = WIN_HW + rnd.uniform(0.02, 0.34 if side == 1 else 0.55)
                c = Vector((rr * math.cos(a), y, WIN_SPRING + rr * math.sin(a)))
            else:                                                 # down the jambs, thicker on the west side
                sx = -1 if rnd.random() < 0.62 else 1
                c = Vector((sx * (WIN_HW + rnd.uniform(0.02, 0.30 if side == 1 else 0.50)), y, rnd.uniform(WIN_SILL - (0.1 if side == 1 else 2.5), WIN_SPRING + 0.2)))
            c.y = -math.sqrt(max((R_IN if side == 1 else R_IN + WALL_T) ** 2 - c.x ** 2, 0.01)) + (0.03 if side == 1 else -0.03)
            d = Vector((rnd.gauss(0, 1), 0, rnd.gauss(0, 1) - 0.4)).normalized()
            lv[rnd.choice(("leaf_d", "leaf_m", "leaf_m", "leaf_l"))].append((c, d, n_out + Vector((rnd.gauss(0, 0.3), 0, rnd.gauss(0, 0.3))), rnd.uniform(0.10, 0.17), rnd.uniform(0.07, 0.11)))
    for key, items in lv.items():
        leaves_mesh("ENV_ivy_" + key, key, items)


def build_outside():
    """What is seen through the window and on the way in: treetops far below, a meadow, two far hills in evening haze."""
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=48, radius=260.0)
    mesh_obj("ENV_meadow", bm, "meadow", (0, 0, SHAFT), smooth=False)
    sphere("ENV_hill_a", "hill", (-40, -150, SHAFT - 6), (70, 46, 26))
    sphere("ENV_hill_b", "hill_b", (75, -190, SHAFT - 8), (90, 50, 22))
    rnd = random.Random(3)
    for i, (x, y, r) in enumerate(((-5.5, -8.0, 3.6), (3.5, -9.5, 4.2), (9.5, -5.0, 3.4), (-10.5, -3.0, 3.8), (0.5, -15.5, 4.6),
                                   (-8.0, -15.0, 4.0), (9.0, -14.0, 4.4), (-15.0, -9.5, 4.2), (15.5, -9.0, 3.8))):
        z = SHAFT + rnd.uniform(6.0, 8.5)
        cone(f"ENV_far_trunk{i}", "bark", (x, y, SHAFT), 0.5, 0.3, z - SHAFT)
        build_canopy(f"t{i}", (x, y, z), r, 60 + i)


# ================================================================ what stands in the room
def build_cauldron():
    x, y = CAUL
    root = empty("RIG_cauldron", (x, y, 0))
    lathe("PRP_cauldron", "iron", [(0.10, 0.16), (0.34, 0.20), (0.50, 0.36), (0.54, 0.54), (0.48, 0.72), (0.40, 0.82), (0.44, 0.86),
                                   (0.44, 0.89), (0.37, 0.89), (0.37, 0.80)], seg=32, parent=root)
    torus("PRP_cauldron_rim", "iron_l", (0, 0, 0.875), 0.42, 0.036, parent=root)
    for i in range(3):
        a = TAU * i / 3 + 0.5
        rod(f"PRP_cauldron_leg{i}", "iron", (0.30 * math.cos(a), 0.30 * math.sin(a), 0.30), (0.42 * math.cos(a), 0.42 * math.sin(a), 0.0), 0.045, parent=root)
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=32, radius=0.375)
    brew = mesh_obj("PRP_cauldron_brew", bm, "iron", (0, 0, 0.815), parent=root, smooth=False)
    brew.data.materials[0] = emit_material("M3_brew", (0.36, 0.98, 0.50), 1.5)
    brew.visible_shadow = False
    glow = sphere("FX_brew_glow", "iron", (0, 0, 0.95), (0.52, 0.52, 0.44), parent=root)
    glow.data.materials[0] = emit_material("M3_brew_glow", (0.40, 1.0, 0.55), 1.0, 0.34, soft=True)
    glow.visible_shadow = False
    bub = []
    for i in range(6):
        o = sphere(f"FX_brew_bubble{i}", "iron", (0, 0, 0.82), (0.03, 0.03, 0.03), parent=root)
        o.data.materials[0] = emit_material("M3_bubble", (0.70, 1.0, 0.74), 1.6)
        o.visible_shadow = False
        track(o, "location", "scale")
        bub.append(o)
    rnd = random.Random(2)
    spots = [(rnd.uniform(-0.22, 0.22), rnd.uniform(-0.22, 0.22), rnd.uniform(0.9, 1.5), rnd.uniform(0, 3)) for _ in bub]

    def life(t, f):
        for o, (bx, by, per, ph) in zip(bub, spots):
            u = ((t + ph) % per) / per
            k = math.sin(math.pi * min(u * 1.25, 1.0)) ** 0.6 if u < 0.8 else 0.0
            o.location = (bx, by, 0.82 + 0.10 * u)
            o.scale = (0.045 * k,) * 3
    S["always"].append(life)
    return root


def build_bench():
    x, y = BENCH
    box("PRP_bench_top", "oak", (x, y, BENCH_H - 0.035), (0.92, 1.72, 0.07))
    for i, (dx, dy) in enumerate(((-0.38, -0.78), (0.38, -0.78), (-0.38, 0.78), (0.38, 0.78))):
        box(f"PRP_bench_leg{i}", "oak_d", (x + dx, y + dy, (BENCH_H - 0.07) / 2), (0.09, 0.09, BENCH_H - 0.07))
    box("PRP_bench_rail", "oak_d", (x, y, 0.22), (0.05, 1.56, 0.06))
    # a few things at its far end, well away from the books: a fat candle stub and a round flask
    lathe("PRP_bench_flask", "pot_teal", [(0.0, 0.0), (0.09, 0.02), (0.12, 0.10), (0.09, 0.19), (0.035, 0.24), (0.035, 0.31), (0.045, 0.32)], seg=20,
          loc=(x + 0.12, y + 0.62, BENCH_H))
    cone("PRP_bench_flask_cork", "cork", (x + 0.12, y + 0.62, BENCH_H + 0.31), 0.034, 0.040, 0.05)
    cone("PRP_bench_mortar", "stone_l", (x - 0.15, y + 0.30, BENCH_H), 0.07, 0.11, 0.10)


def build_book(name, key, loc=(0, 0, 0), rot=(0, 0, 0)):
    root = empty("RIG_book_" + name, loc, rot=rot)
    track(root, "location", "rotation_euler")
    w, d, h = BOOK
    box("PRP_book_pages_" + name, "page", (0.012, 0, 0), (w - 0.03, d - 0.035, h - 0.03), parent=root)
    box("PRP_book_top_" + name, key, (0, 0, h / 2 - 0.009), (w, d, 0.018), parent=root)
    box("PRP_book_bot_" + name, key, (0, 0, -h / 2 + 0.009), (w, d, 0.018), parent=root)
    box("PRP_book_spine_" + name, key, (-w / 2 + 0.010, 0, 0), (0.020, d, h), parent=root)
    return root


def build_books(fallen=False):
    """The stack of three fat blank books on the bench's corner. fallen: the top two already lie on the floor where the
    broom knocked them (every shot after the crash)."""
    out = []
    for i, (key, turn) in enumerate((("book_b", 0.10), ("book_a", -0.14), ("book_c", 0.22))):
        home = ((STACK[0], STACK[1], BENCH_H + BOOK[2] * (i + 0.5)), (0, 0, turn))
        b = build_book(str(i), key, *home)
        b["home_loc"], b["home_rot"] = home
        if fallen and i > 0:
            b.location, b.rotation_euler = BOOK_REST[i - 1]
        out.append(b)
    return out


def build_shelf():
    """The crooked shelf on the north-west wall: a plank on two iron brackets, three round bottles of something."""
    ang = 122.0
    c = Vector(polar(R_IN - 0.17, ang, 1.62))
    root = empty("RIG_shelf", c, rot=(0, D(4.5), D(ang + 90)))
    box("PRP_shelf", "oak", (0, 0, 0), (1.25, 0.30, 0.05), parent=root)
    for i, sx in enumerate((-0.42, 0.42)):
        rod(f"PRP_shelf_brk{i}", "iron", (sx, -0.12, -0.02), (sx, 0.13, -0.26), 0.018, parent=root)
        rod(f"PRP_shelf_brk{i}b", "iron", (sx, 0.13, -0.26), (sx, 0.13, -0.02), 0.018, parent=root)
    for i, (sx, key, k) in enumerate(((-0.40, "pot_amber", 1.0), (-0.02, "pot_teal", 1.2), (0.36, "pot_plum", 0.9))):
        lathe(f"PRP_bottle{i}", key, [(0.0, 0.0), (0.075 * k, 0.012), (0.105 * k, 0.09 * k), (0.085 * k, 0.17 * k), (0.03, 0.21 * k), (0.03, 0.27 * k), (0.04, 0.28 * k)],
              seg=20, parent=root, loc=(sx, -0.02, 0.026))
        cone(f"PRP_bottle_cork{i}", "cork", (sx, -0.02, 0.026 + 0.27 * k), 0.028, 0.034, 0.045, parent=root)


def build_lantern(name, ang, z=1.75, power=42.0):
    """A small iron lantern on a hook in the wall: a warm ball of light and the pool it throws on the stone."""
    w = Vector(polar(R_IN - 0.02, ang, z + 0.28))
    p = Vector(polar(R_IN - 0.42, ang, z))
    rod("PRP_lantern_hook_" + name, "iron", tuple(w), (p.x, p.y, z + 0.30), 0.016)
    rod("PRP_lantern_hang_" + name, "iron", (p.x, p.y, z + 0.30), (p.x, p.y, z + 0.13), 0.010)
    cone("PRP_lantern_cap_" + name, "iron", (p.x, p.y, z + 0.085), 0.085, 0.02, 0.06)
    cone("PRP_lantern_base_" + name, "iron", (p.x, p.y, z - 0.105), 0.07, 0.085, 0.03)
    for i in range(4):
        a = TAU * i / 4 + D(ang)
        rod(f"PRP_lantern_bar_{name}{i}", "iron", (p.x + 0.072 * math.cos(a), p.y + 0.072 * math.sin(a), z - 0.08),
            (p.x + 0.072 * math.cos(a), p.y + 0.072 * math.sin(a), z + 0.09), 0.008)
    fl = sphere("FX_lantern_flame_" + name, "iron", (p.x, p.y, z), (0.052, 0.052, 0.068))
    fl.data.materials[0] = emit_material("M3_lantern_flame", (1.0, 0.82, 0.42), 2.4)
    fl.visible_shadow = False
    gl = sphere("FX_lantern_glow_" + name, "iron", (p.x, p.y, z), (0.36, 0.36, 0.36))
    gl.data.materials[0] = emit_material("M3_lantern_glow", (1.0, 0.70, 0.30), 1.0, 0.30, soft=True)
    gl.visible_shadow = False
    ld = bpy.data.lights.new("LGT_lantern_" + name, 'POINT')
    ld.energy, ld.color, ld.shadow_soft_size = power, (1.0, 0.78, 0.50), 0.08
    link(bpy.data.objects.new("LGT_lantern_" + name, ld)).location = (p.x * 0.97, p.y * 0.97, z)


def star_mesh(name, key, r=0.085, parent=None, loc=(0, 0, 0)):
    """A five-point paper star standing in the X-Z plane, hung by its top point."""
    pts = [(0, 0, -r)]
    for k in range(10):
        a = D(90 + 36 * k)
        rr = r if k % 2 == 0 else r * 0.45
        pts.append((rr * math.cos(a), 0, rr * math.sin(a) - r))
    return raw_mesh(name, pts, [(0, 1 + k, 1 + (k + 1) % 10) for k in range(10)], key, parent=parent, smooth=False, loc=loc)


def build_hangings():
    """Tied to the big beam: a sagging string of gold paper stars, and a bundle of drying herbs toward each end."""
    yb, zb = -0.9, 3.13
    ends = (Vector((-1.75, yb - 0.13, zb)), Vector((1.75, yb - 0.13, zb)))
    pts = [ends[0].lerp(ends[1], u) + Vector((0, 0, -0.58 * math.sin(math.pi * u))) for u in [k / 16 for k in range(17)]]
    limb("PRP_garland_twine", "twine", pts, 0.008, 0.008, seg=5)
    stars = []
    for i in range(7):
        u = (i + 1) / 8
        p = ends[0].lerp(ends[1], u) + Vector((0, 0, -0.58 * math.sin(math.pi * u)))
        piv = empty(f"RIG_pstar{i}", tuple(p))
        track(piv, "rotation_euler")
        star_mesh(f"PRP_pstar{i}", "pstar", 0.10 if i % 2 == 0 else 0.078, parent=piv)
        stars.append(piv)
    herbs = []
    rnd = random.Random(5)
    for i, x in enumerate((-2.25, 2.3)):
        piv = empty(f"RIG_herb{i}", (x, yb, zb))
        track(piv, "rotation_euler")
        rod(f"PRP_herb_twine{i}", "twine", (0, 0, 0), (0, 0, -0.30), 0.007, parent=piv)
        items = {"herb": [], "herb_l": []}
        for j in range(46):
            a, u = rnd.uniform(0, TAU), rnd.random()
            out = Vector((math.cos(a), math.sin(a), 0))
            c = Vector((0, 0, -0.30 - 0.42 * u)) + out * (0.03 + 0.11 * u)
            items[rnd.choice(("herb", "herb", "herb_l"))].append((c, out * 0.6 - ZUP, out, rnd.uniform(0.10, 0.15), rnd.uniform(0.04, 0.06)))
        for key, its in items.items():
            leaves_mesh(f"PRP_herb{i}_{key}", key, its, parent=piv)
        torus(f"PRP_herb_tie{i}", "twine", (0, 0, -0.33), 0.035, 0.012, parent=piv)
        herbs.append(piv)

    def life(t, f):                                               # the evening air from the open window stirs them
        for i, piv in enumerate(stars):
            piv.rotation_euler = (D(5) * math.sin(TAU * 0.33 * t + i), 0, D(16) * math.sin(TAU * 0.21 * t + 1.7 * i))
        for i, piv in enumerate(herbs):
            piv.rotation_euler = (D(2.5) * math.sin(TAU * 0.24 * t + 2 * i), D(2.5) * math.sin(TAU * 0.19 * t + i), 0)
    S["always"].append(life)


def build_stair():
    """North-west: the top of the spiral stair, a dark opening in the floor behind a low curved parapet of stone."""
    cx, cy = polar(2.25, 133)[:2]
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=32, radius=0.62)
    mesh_obj("ENV_stair_hole", bm, "hole", (cx, cy, 0.004), smooth=False).visible_shadow = False
    for i in range(6):
        a = D(-120 + 30 * i)
        px, py = cx + 0.74 * math.cos(a), cy + 0.74 * math.sin(a)
        box(f"ENV_stair_parapet{i}", "stone_l", (px, py, 0.21), (0.20, 0.40, 0.42), rot=(0, 0, a))
    for i in range(2):
        box(f"ENV_stair_step{i}", "stone_l", (cx - 0.1 - 0.12 * i, cy + 0.22 - 0.05 * i, -0.06 - 0.13 * i), (0.5, 0.34, 0.12), rot=(0, 0, D(-35 - 25 * i)))


def lift_new(before, dz, dx=0.0, dy=0.0):
    """Move every object made since `before` (a set of names): street3's potted() builds on the ground at z = 0."""
    for o in S["sc"].objects:
        if o.name not in before and o.parent is None:
            o.location = (o.location.x + dx, o.location.y + dy, o.location.z + dz)


# ================================================================ the witch hat
def build_hat(sol, name="sol"):
    """ONE simple pointed hat: a wide brim, a cone with a crooked floppy tip, one plain band, a small gold buckle. It
    sits on the shoulders of his flame, over the tip, tilted back, so the brim is far above his eyes (which sit low on
    his face) from every camera height. It rides his body, so it leans, squashes and bounces with him; the tip hangs
    from its own pivot and wobbles a beat behind (pose_hat)."""
    root = empty("RIG_hat_" + name, (0.012, 0.012, 0.795), parent=sol["body"], rot=(D(-13), D(3), 0))
    lathe("HAT_brim_" + name, "hat", [(0.19, 0.030), (0.34, -0.012), (0.405, -0.040), (0.418, -0.030), (0.40, -0.012), (0.33, 0.014), (0.215, 0.060)],
          seg=36, parent=root)
    limb("HAT_cone_" + name, "hat", path([(0, 0, 0.02), (0.008, 0.0, 0.16), (0.03, 0.01, 0.31)], 8), 0.222, 0.105, seg=20, parent=root)
    lathe("HAT_band_" + name, "hat_band", [(0.226, 0.040), (0.232, 0.050), (0.214, 0.118), (0.205, 0.120)], seg=36, parent=root)
    box("HAT_buckle_" + name, "buckle", (0.0, -0.223, 0.082), (0.094, 0.022, 0.078), parent=root, rot=(D(-8), 0, 0))
    box("HAT_buckle_in_" + name, "hat_band", (0.0, -0.236, 0.082), (0.052, 0.006, 0.040), parent=root, rot=(D(-8), 0, 0))
    tip = empty("RIG_hat_tip_" + name, (0.03, 0.01, 0.305), parent=root)
    track(tip, "rotation_euler")
    limb("HAT_tip_" + name, "hat", path([(0, 0, -0.012), (0.035, 0.008, 0.085), (0.105, 0.016, 0.150), (0.185, 0.018, 0.160)], 9), 0.108, 0.016, seg=16, parent=tip)
    sphere("HAT_tip_end_" + name, "hat", (0.186, 0.018, 0.160), (0.020, 0.020, 0.020), parent=tip)
    for o in root.children_recursive:
        if o.type == 'MESH':
            S.setdefault("hat_objs", []).append(o)
    return {"root": root, "tip": tip}


def pose_hat(hat, side=0.0, fwd=0.0):
    """The floppy tip: side > 0 swings it toward screen right, fwd > 0 toward the lens (degrees)."""
    hat["tip"].rotation_euler = (D(-fwd), D(side), 0)


def hat_marks(sol):
    """With the hat on, his emotion marks move out from over his head to right beside it (Elaine, 2026-11-29: "make
    sure the emotion things are close to sol"; the script: never above the hat, never cut by the brim). The broom stands
    on the arm at +X, so the single marks (!, ?, the bulb, the thinking dots, the smug star) sit on his other side and
    the pairs that go both sides sit just outside the handle."""
    move = {"burst": {0: (-0.56, 0.62), 1: (0.74, 0.62)},
            "stars": {0: (-0.62, 0.96), 1: (-0.58, 0.60), 2: (-0.74, 0.76), 3: (0.74, 0.50), 4: (0.76, 0.94), 5: (0.86, 0.72)},
            "flowers": {0: (-0.60, 0.92), 1: (0.76, 0.70), 2: (0.80, 1.00), 3: (-0.62, 0.52)},
            "exclaim": {0: (-0.58, 0.86)}, "question": {0: (-0.58, 0.86)}, "bulb": {0: (-0.64, 0.86)},
            "dots": {0: (-0.54, 0.82), 1: (-0.65, 0.91), 2: (-0.76, 1.00)}}
    bpy.context.view_layer.update()
    rw = sol["root"].matrix_world.translation
    for nm, spots in move.items():
        for i, o in enumerate(sol["eyes"]["marks"].get(nm, [])):
            if i in spots:
                w = o.matrix_world.translation
                b = o["base"]
                o["base"] = (b[0] + (spots[i][0] - (w.x - rw.x)), b[1], b[2] + (spots[i][1] - (w.z - rw.z)))
    gold = [o for o in sol["eyes"]["marks"].get("stars", [])][:1]
    for o in sol["eyes"]["marks"].get("exclaim", []) if gold else []:      # the kit's "!" is navy: lost on these dark walls (v1 audit). Gold, like his stars.
        for sl in o.material_slots:
            sl.material = gold[0].material_slots[0].material


# ================================================================ the broom
def build_broom(name="a"):
    """The witch's besom: a straight birch handle and a fat round bundle of straw twigs bound with one cord, plainly
    head-heavy. Its own Z runs from the bare tip of the handle (0) to the ends of the straw (BROOM_L). put_broom()
    stands it on either end."""
    root = empty("RIG_broom_" + name)
    track(root, "location", "rotation_euler")
    cone("PRP_broom_handle_" + name, "birch", (0, 0, 0.02), 0.030, 0.027, 1.40, parent=root)
    sphere("PRP_broom_cap_" + name, "birch", (0, 0, 0.022), (0.030, 0.030, 0.024), parent=root)
    lathe("PRP_broom_head_" + name, "straw", [(0.045, 1.30), (0.075, 1.34), (0.088, 1.40), (0.135, 1.49), (0.178, 1.60), (0.188, 1.69), (0.168, 1.79),
                                             (0.128, 1.87), (0.105, BROOM_L)], seg=44, parent=root, ridges=11, ridge=0.085, ragged=0.022, seed=4)
    for i, z in enumerate((1.375, 1.415)):
        torus(f"PRP_broom_cord{i}_" + name, "cord", (0, 0, z), 0.090 + 0.012 * i, 0.017, parent=root)
    return {"root": root}


def put_broom(br, base, axis, head_up=True):
    """Stand the broom with one end at `base`, pointing along `axis` from there: head_up=True, the bare tip of the
    handle is at base (the heavy end on top); False, the ends of the straw are at base."""
    a = Vector(axis).normalized()
    base = Vector(base)
    origin, zdir = (base, a) if head_up else (base + a * BROOM_L, -a)
    br["root"].location = origin
    br["root"].rotation_euler = ZUP.rotation_difference(zdir).to_euler()


def broom_point(base, axis, d):
    """The point d metres along the broom from the end that stands at base."""
    return Vector(base) + Vector(axis).normalized() * d


def lean_axis(lx, ly):
    """A unit vector leaning lx radians toward +X and ly toward +Y from straight up."""
    return Vector((math.sin(lx), math.sin(ly), math.sqrt(max(1.0 - math.sin(lx) ** 2 - math.sin(ly) ** 2, 1e-6)))).normalized()


# ================================================================ the two tiny Sols
def build_tiny(name, loc, yaw, size=0.46, tint=(0.515, 0.84, 0.94)):
    fk = build_folk3(name, loc, yaw, size, None, tint)
    fk["hat"] = build_hat(fk["sol"], name)
    fk["hand"] = _hand(fk["sol"], "arm_r")
    return fk


def build_tinies():
    """Tiny Sol A stands on a stool behind the cauldron and stirs it; tiny Sol B stands by the stair over a big open book."""
    cx, cy = CAUL
    sx, sy = cx - 0.45, cy + 0.55
    lathe("PRP_stool", "stool", [(0.0, 0.0), (0.20, 0.0), (0.17, 0.30), (0.21, 0.33), (0.21, 0.37), (0.0, 0.37)], seg=20, loc=(sx, sy, 0))
    a = build_tiny("ta", (sx, sy, 0.37), 40, 0.46)
    spoon = empty("RIG_spoon", (0, 0, 0))
    track(spoon, "location", "rotation_euler")
    cone("PRP_spoon", "oak", (0, 0, -0.42), 0.014, 0.014, 0.50, parent=spoon)
    bx, by = polar(2.2, 150)[:2]
    b = build_tiny("tb", (bx, by, 0), 45, 0.42, tint=(0.490, 0.86, 0.91))
    book = empty("RIG_tiny_book", (bx + 0.20, by - 0.20, 0.03), rot=(0, 0, D(45)))
    box("PRP_tiny_book_l", "book_d", (-0.115, 0, 0), (0.22, 0.30, 0.03), parent=book, rot=(0, D(8), 0))
    box("PRP_tiny_book_r", "book_d", (0.115, 0, 0), (0.22, 0.30, 0.03), parent=book, rot=(0, D(-8), 0))
    box("PRP_tiny_book_pl", "page", (-0.112, 0, 0.018), (0.20, 0.27, 0.02), parent=book, rot=(0, D(8), 0))
    box("PRP_tiny_book_pr", "page", (0.112, 0, 0.018), (0.20, 0.27, 0.02), parent=book, rot=(0, D(-8), 0))

    def life(t, f):
        st = TAU * 0.55 * t
        pose_sol(a["sol"], yaw=40 + 5 * math.sin(st), lean=3 * math.sin(st), pitch=-4, squash=0.012 * math.sin(TAU * 0.5 * t),
                 arm_l=(-36, 0), arm_r=(6 + 8 * math.sin(st), 30 + 14 * math.cos(st)), loc=(sx, sy, 0.37))
        pose_eyes(a["sol"]["eyes"], "normal", blink=blink_at(t % 3.9, (1.2,)), look=(-0.5, -0.5), t=t)
        pose_hat(a["hat"], 6 * math.sin(st - 0.6), 0)
        set_shape(a["sol"]["tips"]["tip_side"], 0.12 * math.sin(TAU * 0.9 * t), f)
        set_shape(a["sol"]["tips"]["tip_fwd"], 0.08 * math.sin(TAU * 0.7 * t), f)
        spoon.location = (cx - 0.20 + 0.10 * math.cos(st), cy + 0.24 + 0.10 * math.sin(st), 1.24)
        spoon.rotation_euler = (D(-20) + D(8) * math.sin(st), D(18) + D(8) * math.cos(st), 0)
        rd = math.sin(TAU * 0.11 * t)
        pose_sol(b["sol"], yaw=45 + 4 * rd, lean=2 * rd, pitch=-9 + 2 * math.sin(TAU * 0.3 * t), squash=0.010 * math.sin(TAU * 0.45 * t + 1),
                 arm_l=(-36, 6), arm_r=(-30, 10), loc=(bx, by, 0))
        pose_eyes(b["sol"]["eyes"], "normal", blink=blink_at(t % 4.3, (2.0,)), look=(0.5 * rd, -0.8), t=t)
        pose_hat(b["hat"], 3 * rd, 0)
        set_shape(b["sol"]["tips"]["tip_side"], 0.12 * math.sin(TAU * 0.8 * t + 1), f)
        set_shape(b["sol"]["tips"]["tip_fwd"], 0.08 * math.sin(TAU * 0.6 * t), f)
    S["always"].append(life)
    return a, b


# ================================================================ the whole room
def stage_tower(name, n, tinies=True, fallen=False, stack=True, lanterns=True, life=True, sweeper=True):
    """A new scene with the tower built. n: frames at 30 a second (sec()). fallen: the top two books already lie on the
    floor. Returns the list of book rigs (bottom, middle, top)."""
    new_scene(name, n)
    sc = S["sc"]
    for o in sc.objects:
        if o.name.startswith("LGT_key"):
            o.data.energy, o.data.angle, o.data.color = 34.0, D(2.0), (1.0, 0.76, 0.46)
            o.rotation_euler = (D(90 - SUN_EL), 0, D(SUN_AZ + 90))
    sky_world((0.20, 0.36, 0.78), horizon=(1.0, 0.76, 0.46), light=(0.50, 0.50, 0.50))
    build_shell()
    build_window()
    build_outside()
    build_cauldron()
    build_bench()
    books = build_books(fallen) if stack else []
    build_shelf()
    build_hangings()
    build_stair()
    if lanterns:
        build_lantern("a", 216, 1.85, 46.0)                       # film v2: moved round from 172; the bookcase stands there now
        build_lantern("b", 20, 1.85, 40.0)
    before = {o.name for o in sc.objects}
    potted("fern_floor", (-1.35, -2.62), "fern", 1.15, seed=71)
    potted("fern_sill", (0.58, -(R_IN + 0.16)), "fern", 0.62, seed=72)
    for o in sc.objects:
        if o.name not in before and "fern_sill" in o.name:
            o.location.z += WIN_SILL
            o.visible_shadow = False                              # the low sun threw its blades across the room as a spidery shadow on Sol's side (draft audit)
    potted("bush_bench", (2.55, -0.72), "tall", 0.9, seed=73)
    if tinies:
        build_tinies()
    if life:                                                      # film v2 (tower_life.py): the north window and its view, jars, fireflies, steam, the bookcase
        dress_life(sweeper=tinies and sweeper)
        if os.environ.get("OUTSIDE", "1") == "1":                 # film v3 (tower_outside.py): vines, roof, mountains, woods, a village. OUTSIDE=0 is the v2 render's
            dress_outside()
    return books


def build_hero(loc=SOLC, yaw=0.0):
    """Sol with his hat, his marks moved out beside it, an empty at the tip of the arm that balances the broom."""
    sol = build_sol2(loc, 0)
    no_mark_shadows(sol)
    sol["hand"] = _hand(sol, "arm_r")
    sol["hand_l"] = _hand(sol, "arm_l")
    sol["hat"] = build_hat(sol)
    hat_marks(sol)
    grip_setup(sol)                                               # film v2: nub_top() / stand_on_nub() (tower_life.py)
    if os.environ.get("SOLSUN", "1") == "1" and S["sc"].name.startswith("c"):   # in the tower (not on a card): his own copy of the sun, so the
        sol_sun(sol)                                              # sun patch's edge and the leaf shadows never cut across him (final-cut audit, 2026-12-01). SOLSUN=0 is the v2 render's lighting.
    S["focus"] = sol["root"]                                       # the lens focuses on him, not on a tiny Sol built before him
    sol["root"].rotation_euler = (0, 0, D(yaw))
    return sol


def hand_at(sol, which="hand", up=0.032):                          # 0.045 left a hairline of air under the broom (v1 audit)
    """Where the tip of that arm is right now, in the room (the top of the nub: where a broom would stand)."""
    bpy.context.view_layer.update()
    p = sol[which].matrix_world.translation
    return Vector((p.x, p.y, p.z + up))


# ================================================================ flat painted effects
def build_puffs(n=7, name="FX_puff", rgb=(0.99, 0.94, 0.82)):
    """A bold flat dust puff: a handful of round cream shapes that burst out and shrink away. (A ball of flat colour
    is a flat disc from every side.)"""
    m = emit_material("M3_" + name, rgb, 1.0)
    out = []
    for i in range(n):
        o = sphere(f"{name}_{i}", "iron", (0, 0, -30), (0.0, 0.0, 0.0))
        o.data.materials[0] = m
        o.visible_shadow = False
        track(o, "location", "scale")
        out.append(o)
    return out


def puffs_at(ps, t, t0, at, spread=0.55, size=0.20, life=0.55, seed=3):
    rnd = random.Random(seed)
    u = (t - t0) / life
    for i, o in enumerate(ps):
        a, el, k = rnd.uniform(0, TAU), rnd.uniform(-0.1, 0.9), rnd.uniform(0.6, 1.0)
        if u <= 0 or u >= 1:
            o.scale = (0, 0, 0)
            continue
        e = 1 - (1 - u) ** 3
        o.location = (at[0] + spread * k * e * math.cos(a) * math.cos(el), at[1] + spread * k * e * math.sin(a) * math.cos(el), at[2] + spread * k * e * math.sin(el) * 0.6)
        s = size * k * (min(u / 0.12, 1.0) * (1 - u) ** 0.8)
        o.scale = (s, s, s)


def build_sparkles(n=10, name="FX_sparkle", rgb=(1.0, 0.86, 0.36)):
    """Flat gold four-point sparkles (the broom's magic), each turned to the lens by the clip."""
    m = emit_material("M3_" + name, rgb, 2.2)
    out = []
    for i in range(n):
        pts = [(0, 0, 0)]
        for k in range(8):
            a = TAU * k / 8
            rr = 1.0 if k % 2 == 0 else 0.26
            pts.append((rr * math.cos(a), 0, rr * math.sin(a)))
        o = raw_mesh(f"{name}_{i}", pts, [(0, 1 + k, 1 + (k + 1) % 8) for k in range(8)], m, smooth=False, loc=(0, 0, -30))
        o.visible_shadow = False
        o.scale = (0, 0, 0)
        track(o, "location", "scale", "rotation_euler")
        out.append(o)
    return out


def face_cam(o, cam_pos):
    """Turn a flat X-Z shape to face the lens."""
    d = Vector(cam_pos) - o.location
    o.rotation_euler = (0, 0, math.atan2(d.y, d.x) + math.pi / 2)


def build_arc(name, tone=0, K=40):
    """A gold arrow that can be drawn along any curve, a little more each frame: arc_draw() shapes it."""
    verts = [(0, 0, -50)] * ((K + 1) * 2 + 3)
    faces = [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(K)]
    h = (K + 1) * 2
    faces.append((h, h + 1, h + 2))
    o = raw_mesh(name, verts, faces, _ray_material(tone), smooth=False)
    o.visible_shadow = False
    o.shape_key_add(name="Basis")
    return {"o": o, "K": K}


def arc_draw(A, f, pts, cam, w=0.03, fade=1.0, front=1.0):
    """Draw the arrow through the points `pts` (as many as have been travelled so far) on frame f, turned to the lens."""
    K = A["K"]
    if len(pts) < 2 or fade <= 0:
        return
    cam = Vector(cam)
    L = [0.0]
    for a, b in zip(pts, pts[1:]):
        L.append(L[-1] + (Vector(b) - Vector(a)).length)
    if L[-1] < 1e-4:
        return
    co = np.full(((K + 1) * 2 + 3, 3), (0.0, 0.0, -50.0))
    w = w * fade
    head = min(3.4 * w, L[-1] * 0.6)

    def at(d):
        d = min(max(d, 0.0), L[-1])
        for i in range(len(pts) - 1):
            if d <= L[i + 1] or i == len(pts) - 2:
                seg = L[i + 1] - L[i]
                k = (d - L[i]) / seg if seg > 1e-9 else 0.0
                a, b = Vector(pts[i]), Vector(pts[i + 1])
                return a.lerp(b, k), (b - a).normalized()
    for k in range(K + 1):
        P, T = at((L[-1] - head) * k / K)
        B = (P - cam).cross(T)
        B = B.normalized() if B.length > 1e-9 else Vector((0, 0, 1))
        wk = w * (0.55 + 0.45 * k / K) / 2
        co[2 * k], co[2 * k + 1] = P + B * wk, P - B * wk
    P, T = at(L[-1] - head)
    B = (P - cam).cross(T).normalized()
    h = (K + 1) * 2
    co[h], co[h + 1], co[h + 2] = P + B * (1.5 * w), P - B * (1.5 * w), P + T * head
    if front != 1.0:
        co = np.asarray(cam) + (co - np.asarray(cam)) * front
    _write_shape(A["o"], f, co)
