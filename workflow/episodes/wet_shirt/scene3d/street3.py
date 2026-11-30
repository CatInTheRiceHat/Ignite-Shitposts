"""Style and scene upgrade for the 15-second street short (../style-upgrade-brief.md, Elaine 2026-11-28).
exec()'d by clips_short3.py after rig.py and base.py; it changes nothing in those two files, so the v2 short still renders.

What her brief asks for and where it is answered here:
  1. trees, dappled light, foreground depth, ivy, flower boxes, pots   -> build_tree3, build_gobo, build_ivy, flower_box,
                                                                          potted, fg_branch, build_drift, build_beams
  2. every background Sol in the warm orange / amber flame palette      -> FOLK3 (used by clips_short3.py)
  3. deep indigo-plum shadows, clean directional shadow breaks          -> _toon (replaces rig.py's), _bump
     Ben-Day dots inside shadows only, light fringing at the frame edge -> brushwork (replaces rig.py's)
     bold hand-painted 2D splash, one graphic impact frame              -> build_splash3 / splash3, build_burst, flash
     sculpted shirt folds, a rounder car                                -> sculpt_shirt, build_hatchback3
No outlines anywhere, Sol mouthless, EEVEE only: unchanged.
"""
from mathutils import Vector, Matrix
from mathutils import noise as mnoise

PX = int(os.environ.get("SCALE", 100)) / 100.0          # sizes given in pixels below are for the full 1080 x 1920 frame
SUN_EL, SUN_AZ = 27.0, -62.0                             # the low golden sun of base.py's build_street: height, direction it stands in
ZUP = Vector((0, 0, 1))


def sun_vec():
    """Unit vector from the scene toward the sun."""
    return Vector((math.cos(D(SUN_EL)) * math.cos(D(SUN_AZ)), math.cos(D(SUN_EL)) * math.sin(D(SUN_AZ)), math.sin(D(SUN_EL))))


C.update({
    "leaf_d": (0.12, 0.31, 0.25), "leaf_m": (0.24, 0.49, 0.26), "leaf_l": (0.50, 0.66, 0.24), "leaf_y": (0.80, 0.76, 0.28),
    "bark": (0.43, 0.28, 0.23), "soil": (0.30, 0.20, 0.18), "box_w": (0.50, 0.31, 0.22), "pot_b": (0.74, 0.40, 0.28),
    "fl_pink": (0.97, 0.50, 0.62), "fl_coral": (0.99, 0.44, 0.34), "fl_white": (0.99, 0.96, 0.88), "fl_lilac": (0.70, 0.55, 0.93),
    "fl_gold": (0.99, 0.76, 0.18),
    # the townsfolk: all of Sol's kind, in softer warm orange, orange-red and amber (no pink, no teal)
    "folk_o1": (0.93, 0.53, 0.25), "folk_o2": (0.87, 0.41, 0.25), "folk_o3": (0.95, 0.67, 0.30), "folk_o4": (0.85, 0.50, 0.29),
    "folk_o5": (0.90, 0.46, 0.20), "folk_o6": (0.92, 0.60, 0.34),
    "scarf_x": (0.96, 0.90, 0.74), "scarf_y": (0.34, 0.30, 0.60), "scarf_z": (0.44, 0.58, 0.40),
    "hatch3": (0.15, 0.40, 0.88), "hatch3_d": (0.09, 0.22, 0.56), "hatch3_l": (0.36, 0.62, 0.98),
})
for _k in ("leaf_d", "leaf_m", "leaf_l", "leaf_y"):
    SURF[_k] = {"kind": "gouache", "dab": 0.16, "dab_scale": 5.0}
for _k in ("fl_pink", "fl_coral", "fl_white", "fl_lilac", "fl_gold"):
    SURF[_k] = {"kind": "gouache", "dab": 0.08, "dab_scale": 9.0, "toon": {"shadow": (0.80, 0.70, 0.90), "mid": (0.92, 0.88, 0.96), "crevice": 0.0}}
SURF.update({"bark": {"kind": "gouache", "dab": 0.20, "dab_scale": 3.0, "streak": (14.0, 14.0, 1.5)}, "soil": {"kind": "gouache", "dab": 0.2, "dab_scale": 8.0},
             "box_w": {"kind": "gouache", "dab": 0.16, "dab_scale": 5.0, "streak": (3.0, 20.0, 20.0)}, "pot_b": {"kind": "gouache", "dab": 0.14, "dab_scale": 5.0},
             "scarf_x": {"kind": "gouache", "dab": 0.10, "dab_scale": 9.0}, "scarf_y": {"kind": "gouache", "dab": 0.10, "dab_scale": 9.0},
             "scarf_z": {"kind": "gouache", "dab": 0.10, "dab_scale": 9.0}})
# the cafe's windows: a bright warm room, against the plum shade of the wall
SURF["glass"] = {"kind": "glow", "strength": 1.9}
SURF["glass_side"] = {"kind": "glow", "across": "y", "strength": 1.5}
# The townsfolk are the approved Sol model itself (Elaine, 2026-11-28, on v4: "for the walking bystandards can we use
# the same sol model cuz its rendering weird"; the simplified stand-in body with dot eyes read as a different creature).
# name: ((hue, saturation, value) of their felt against Sol's own, size, what they carry). Hue 0.5 is Sol's; a little
# above is more amber, a little below more orange-red. All softer than Sol, so he stays the brightest flame.
FOLK3 = {"w1": ((0.500, 0.84, 0.93), 0.80, "bag"), "w2": ((0.522, 0.86, 0.95), 0.98, "cup"), "w3": ((0.486, 0.88, 0.90), 0.66, "cup"),
         "w4": ((0.510, 0.80, 0.92), 0.88, "bag"), "s1": ((0.515, 0.84, 0.94), 0.82, "cup"), "s2": ((0.492, 0.86, 0.90), 0.72, "bag"),
         "s3": ((0.520, 0.82, 0.95), 0.76, "cup"), "s4": ((0.500, 0.80, 0.90), 0.90, "bag")}
FOLK_TINT = None                    # set while a citizen is being built: _toon tints that Sol's felt with it


# ================================================================ shading: deep shadows, clean breaks, a shadow mask for the dots
_bump_v2 = _bump


def _bump(nt, b, height_out, strength, distance=0.02):
    """The dabs of paint no longer tip the light about: that is what made the shading blotchy."""
    _bump_v2(nt, b, height_out, strength * 0.3, distance)


def _toon(m, shadow=(0.46, 0.38, 0.74), mid=(0.76, 0.68, 0.88), lit=(1.08, 1.0, 0.86), rim=None, brush=0.16, brush_scale=7.0,
          crevice=0.45, haze=None, glow=None):
    """rig.py's toon shading, pushed to her brief: shadows are deep indigo and plum (not pale gray-violet), lights are
    golden, and the edge between them is broken by long slanting brush strokes, not round blotches. Everything in the
    shadow step is written to the "shade" AOV, which brushwork() uses to lay Ben-Day dots inside shadows only.
    Flat marks (eyes, emotion marks, clouds) keep their gentle shading and get no dots."""
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled"), None)
    out = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeOutputMaterial"), None)
    if b is None or out is None:
        return
    gentle = crevice == 0.0 or min(shadow) >= 0.80
    if m.name.startswith("M3_shirt"):                             # the shirt keeps soft folds (deep violet ones read as stains)
        shadow, mid, lit, gentle = (0.60, 0.57, 0.78), (0.86, 0.84, 0.93), (1.10, 1.03, 0.92), True
    if not gentle:
        if rim and FOLK_TINT:                                     # a citizen in shade stays ORANGE: a plum shade turned the cream of
            shadow, mid, lit = (0.58, 0.41, 0.33), (0.86, 0.73, 0.64), (1.06, 1.0, 0.90)      # their faces dusky pink (audit of v5)
        elif rim:                                                 # Sol: rich warm shade, never muddy
            shadow = (shadow[0] * 0.78, shadow[1] * 0.60, shadow[2] * 0.84)
            mid = (mid[0] * 0.95, mid[1] * 0.86, mid[2] * 0.94)
            lit = (max(lit[0], 1.0) * 1.10, lit[1] * 1.03, lit[2] * 0.90)
        else:                                                     # the set: deep indigo and plum against golden light
            shadow = (shadow[0] * 0.40, shadow[1] * 0.35, shadow[2] * 0.66)
            mid = (mid[0] * 0.74, mid[1] * 0.69, mid[2] * 0.90)
            lit = (lit[0] * 1.10, lit[1] * 1.0, lit[2] * 0.86)
    src = b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].links else None
    if FOLK_TINT and rim and src is not None:                     # a citizen: Sol's own felt, a touch softer and warmer or redder
        hs = nt.nodes.new("ShaderNodeHueSaturation")
        hs.inputs["Hue"].default_value, hs.inputs["Saturation"].default_value, hs.inputs["Value"].default_value = FOLK_TINT
        nt.links.new(src, hs.inputs["Color"])
        src = hs.outputs["Color"]
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    dif.inputs["Color"].default_value = (1, 1, 1, 1)
    if b.inputs["Normal"].links:
        nt.links.new(b.inputs["Normal"].links[0].from_socket, dif.inputs["Normal"])
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    nt.links.new(dif.outputs["BSDF"], s2r.inputs["Shader"])
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(s2r.outputs["Color"], bw.inputs["Color"])
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")                        # long strokes, all leaning one way
    mp.inputs["Rotation"].default_value = (0.5, 0.35, 0.6)
    mp.inputs["Scale"].default_value = (1.0, 1.0, 0.22)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = brush_scale
    nz.inputs["Detail"].default_value = 1.5
    nz.inputs["Distortion"].default_value = 0.15
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])

    def mth(op, a, c=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for k, v in enumerate((a, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[k].default_value = v
            else:
                nt.links.new(v, n.inputs[k])
        return n.outputs[0]
    light = mth('ADD', bw.outputs["Val"], mth('MULTIPLY', mth('SUBTRACT', nz.outputs["Fac"] if "Fac" in nz.outputs else nz.outputs[0], 0.5), brush * 1.5))
    fac = mth('DIVIDE', mth('SUBTRACT', light, TOON["lo"]), TOON["hi"] - TOON["lo"], clamp=True)
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr_ = ramp.color_ramp
    cr_.interpolation = 'CONSTANT'
    cr_.elements[0].position, cr_.elements[0].color = 0.0, tuple(shadow) + (1,)
    cr_.elements[1].position, cr_.elements[1].color = 0.34, tuple(mid) + (1,)
    e = cr_.elements.new(0.80)
    e.color = tuple(lit) + (1,)
    nt.links.new(fac, ramp.inputs[0])
    mul = nt.nodes.new("ShaderNodeMix")
    mul.data_type, mul.blend_type = 'RGBA', 'MULTIPLY'
    mul.inputs["Factor"].default_value = 1.0
    if src is not None:
        nt.links.new(src, mul.inputs["A"])
    else:
        mul.inputs["A"].default_value = b.inputs["Base Color"].default_value
    tone = ramp.outputs["Color"]
    if rim and src is not None:
        # Audit of the film (2026-11-29): when Sol turns or bows, the edge between two shading steps fell across his
        # cream face as a pale band or ellipse, which on a mouthless face reads as a mark or a smile line. Wherever his
        # own colour is the cream of the face, the shading is held at the lit step; the orange of his body still shades.
        fb = nt.nodes.new("ShaderNodeRGBToBW")
        nt.links.new(src, fb.inputs["Color"])
        face = mth('DIVIDE', mth('SUBTRACT', fb.outputs["Val"], 0.50), 0.18, clamp=True)
        keep = nt.nodes.new("ShaderNodeMix")
        keep.data_type = 'RGBA'
        keep.inputs["B"].default_value = tuple(lit) + (1,)
        nt.links.new(face, keep.inputs["Factor"])
        nt.links.new(tone, keep.inputs["A"])
        tone = keep.outputs["Result"]
    nt.links.new(tone, mul.inputs["B"])
    col = mul.outputs["Result"]
    in_shadow = mth('LESS_THAN', fac, 0.34)
    if not gentle:
        lift = nt.nodes.new("ShaderNodeMix")                      # the darkest things still sit in indigo air, never black
        lift.data_type, lift.blend_type = 'RGBA', 'ADD'
        lift.inputs["B"].default_value = (0.016, 0.009, 0.046, 1) if not rim else (0.012, 0.004, 0.020, 1)
        nt.links.new(in_shadow, lift.inputs["Factor"])
        nt.links.new(col, lift.inputs["A"])
        col = lift.outputs["Result"]
        try:
            aov = nt.nodes.new("ShaderNodeOutputAOV")
            aov.aov_name = "shade"
            nt.links.new(mth('MULTIPLY', in_shadow, 0.55) if rim else in_shadow, aov.inputs["Value"])    # lighter dots on Sol and the folk than on the set
        except Exception as ex:
            print("AOV skipped:", ex)
    if glow:                                                      # (colour, strength, centre x, y, z, radius) in the object's own space: a warm core
        gc, gs, gx, gy, gz, gr = glow
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs[0])
        dx, dy, dz = (mth('SUBTRACT', sep.outputs[k], v) for k, v in zip("XYZ", (gx, gy, gz)))
        dist = mth('SQRT', mth('ADD', mth('ADD', mth('MULTIPLY', dx, dx), mth('MULTIPLY', dy, dy)), mth('MULTIPLY', dz, dz)))
        g = mth('POWER', mth('SUBTRACT', 1.0, mth('DIVIDE', dist, gr), clamp=True), 2.0)
        ga = nt.nodes.new("ShaderNodeMix")
        ga.data_type, ga.blend_type = 'RGBA', 'ADD'
        ga.inputs["B"].default_value = tuple(gc) + (1,)
        nt.links.new(mth('MULTIPLY', g, gs * 1.5), ga.inputs["Factor"])
        nt.links.new(col, ga.inputs["A"])
        col = ga.outputs["Result"]
    if haze:
        hz = nt.nodes.new("ShaderNodeMix")
        hz.data_type = 'RGBA'
        hz.inputs["Factor"].default_value = haze[1]
        hz.inputs["B"].default_value = _lin(haze[0])
        nt.links.new(col, hz.inputs["A"])
        col = hz.outputs["Result"]
    if rim:                                                       # a crisp golden edge on the lit side
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.22
        if b.inputs["Normal"].links:
            nt.links.new(b.inputs["Normal"].links[0].from_socket, lw.inputs["Normal"])
        edge = mth('MULTIPLY', mth('GREATER_THAN', mth('POWER', lw.outputs["Facing"], 2.5), 0.42), mth('GREATER_THAN', fac, 0.30))
        add = nt.nodes.new("ShaderNodeMix")
        add.data_type, add.blend_type = 'RGBA', 'ADD'
        add.inputs["B"].default_value = tuple(rim) + (1,)
        nt.links.new(mth('MULTIPLY', edge, 0.60), add.inputs["Factor"])
        nt.links.new(col, add.inputs["A"])
        col = add.outputs["Result"]
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(col, em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    m["toon"] = True


def clean_wet(sol):
    """The wet marks on Sol's felt: runs of water down him, not round blotches."""
    for o in sol["root"].children_recursive:
        if o.type != 'MESH':
            continue
        for mt in o.data.materials:
            if not mt or not mt.use_nodes or mt.get("wet3"):
                continue
            nt = mt.node_tree
            for nd in list(nt.nodes):
                if nd.bl_idname == "ShaderNodeTexNoise" and abs(nd.inputs["Scale"].default_value - 11.0) < 1e-3 and nd.inputs["Vector"].links:
                    mp = nt.nodes.new("ShaderNodeMapping")
                    mp.inputs["Scale"].default_value = (1.5, 1.5, 0.26)
                    nt.links.new(nd.inputs["Vector"].links[0].from_socket, mp.inputs["Vector"])
                    nt.links.new(mp.outputs["Vector"], nd.inputs["Vector"])
                # rig.py marks wherever the noise passes 0.80, which the stretched noise does in one long run across his
                # face. Outside the wet region the bar is now out of reach, so his face (the cream) stays clean.
                if nd.bl_idname == "ShaderNodeMath" and nd.operation == 'SUBTRACT' and abs(nd.inputs[0].default_value - 0.80) < 1e-4 \
                        and nd.inputs[1].links and not nd.inputs[0].links:
                    nd.inputs[0].default_value = 1.2
                    for lk in nd.inputs[1].links:
                        if lk.from_node.bl_idname == "ShaderNodeMath" and lk.from_node.operation == 'MULTIPLY':
                            lk.from_node.inputs[1].default_value = 0.80          # in the region: 1.2 - wet * 0.80
            mt["wet3"] = True


# ================================================================ small mesh builders
def raw_mesh(name, verts, faces, key, parent=None, smooth=True, loc=(0, 0, 0), uvs=None):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(v) for v in verts], [], faces)
    me.update()
    for p in me.polygons:
        p.use_smooth = smooth
    if uvs is not None:                                           # one (u, v) per vertex
        lay = me.uv_layers.new(name="UVMap")
        for lp in me.loops:
            lay.data[lp.index].uv = uvs[lp.vertex_index]
    o = bpy.data.objects.new(name, me)
    o.location = loc
    me.materials.append(key if isinstance(key, bpy.types.Material) else mat(key))
    return link(o, parent)


def fix_normals(o):
    """Make a closed hand-built mesh face outward."""
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    bm.to_mesh(o.data)
    bm.free()
    return o


_ICO = {}


def _ico(sub):
    if sub not in _ICO:
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
        bm.verts.ensure_lookup_table()
        _ICO[sub] = ([v.co.copy() for v in bm.verts], [tuple(v.index for v in f.verts) for f in bm.faces])
        bm.free()
    return _ICO[sub]


def blobs_mesh(name, key, items, sub=2, parent=None, origin=(0, 0, 0), lumpy=0.0, seed=0):
    """Many rounded lumps in ONE mesh. items: (centre, radius or (rx, ry, rz)). lumpy pushes each surface about."""
    iv, ifc = _ico(sub)
    og = Vector(origin)
    verts, faces = [], []
    for k, (c, r) in enumerate(items):
        c = Vector(c) - og
        r = Vector((r, r, r)) if isinstance(r, (int, float)) else Vector(r)
        b = len(verts)
        off = Vector((seed * 3.1 + k * 1.7, seed * 0.7 - k * 2.3, k * 0.9))
        for v in iv:
            s = 1.0 + (lumpy * mnoise.noise(v * 1.6 + off) if lumpy else 0.0)
            verts.append((c.x + v.x * r.x * s, c.y + v.y * r.y * s, c.z + v.z * r.z * s))
        faces += [(a + b, b_ + b, c_ + b) for a, b_, c_ in ifc]
    return raw_mesh(name, verts, faces, key, parent=parent, loc=tuple(og))


def leaves_mesh(name, key, items, parent=None, origin=(0, 0, 0)):
    """Many leaves in ONE mesh. items: (centre, the way it points, the way it faces, length, width). Each leaf is
    folded a little along its midrib, so its two halves take the light differently, like two dabs of a brush."""
    og = Vector(origin)
    verts, faces = [], []
    for c, d, n, L, W in items:
        d = Vector(d).normalized()
        s = Vector(n).cross(d)
        if s.length < 1e-6:
            continue
        s.normalize()
        nn = d.cross(s)
        c = Vector(c) - og
        b = len(verts)
        for a, w_, lf in ((-0.5, 0.0, 0.0), (-0.14, 0.5, 0.14), (0.20, 0.42, 0.10), (0.5, 0.0, 0.0), (0.20, -0.42, 0.10), (-0.14, -0.5, 0.14)):
            verts.append(tuple(c + d * (a * L) + s * (w_ * W) + nn * (lf * W)))
        faces += [(b, b + 1, b + 2, b + 3), (b, b + 3, b + 4, b + 5)]
    return raw_mesh(name, verts, faces, key, parent=parent, smooth=False, loc=tuple(og))


def limb(name, key, pts, r0, r1, seg=10, parent=None):
    """A round, tapering limb along any path in space (a trunk, a branch, a twig)."""
    pts = [Vector(p) for p in pts]
    n = len(pts)
    t0 = (pts[1] - pts[0]).normalized()
    a = t0.orthogonal().normalized()
    verts, faces = [], []
    for i, p in enumerate(pts):
        t = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized()
        a = (a - t * a.dot(t)).normalized()
        b_ = t.cross(a)
        r = lerp(r0, r1, i / (n - 1))
        for k in range(seg):
            verts.append(p + (a * math.cos(TAU * k / seg) + b_ * math.sin(TAU * k / seg)) * r)
    for i in range(n - 1):
        for k in range(seg):
            faces.append((i * seg + k, i * seg + (k + 1) % seg, (i + 1) * seg + (k + 1) % seg, (i + 1) * seg + k))
    faces.append(tuple(range(seg))[::-1])
    faces.append(tuple(range((n - 1) * seg, n * seg)))
    return fix_normals(raw_mesh(name, verts, faces, key, parent=parent))


def path(pts, n):
    return [cr([tuple(p) for p in pts], i / (n - 1)) for i in range(n)]


# ================================================================ trees
def build_canopy(name, centre, R, seed):
    """A painterly tree top: a dark mass, mid greens over it, sunlit yellow-greens on the side the sun is on, and a
    ragged fringe of single leaves. Sways in the breeze (it joins S["canopies"])."""
    rnd = random.Random(seed)
    root = empty("RIG_canopy3_" + name, centre)
    track(root, "location", "scale")
    L = sun_vec()

    def aim(bias, up=0.3):
        v = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1) * 0.7 + up)) + L * bias
        return v.normalized()
    dark = [((0, 0, 0), (R * 0.88, R * 0.88, R * 0.72))] + [(aim(-0.6, -0.3) * R * 0.5, R * rnd.uniform(0.40, 0.52)) for _ in range(5)]
    mids = [(aim(0.5) * R * 0.56, R * rnd.uniform(0.36, 0.50)) for _ in range(9)]
    lights = [(aim(1.6, 0.6) * R * 0.80, R * rnd.uniform(0.20, 0.32)) for _ in range(7)]
    highs = [(aim(2.4, 0.8) * R * 0.98, R * rnd.uniform(0.10, 0.17)) for _ in range(5)]
    for tag, key, items in (("d", "leaf_d", dark), ("m", "leaf_m", mids), ("l", "leaf_l", lights), ("y", "leaf_y", highs)):
        blobs_mesh(f"ENV_canopy3_{name}_{tag}", key, items, sub=3, parent=root, lumpy=0.22, seed=seed)
    fr = {"leaf_d": [], "leaf_m": [], "leaf_l": []}
    for _ in range(150):
        d = aim(0.0, 0.0)
        c = Vector((d.x, d.y, d.z * 0.8)) * R * rnd.uniform(0.92, 1.14)
        key = "leaf_l" if d.dot(L) > 0.35 and rnd.random() < 0.6 else rnd.choice(("leaf_d", "leaf_m", "leaf_m"))
        lv = (d + Vector((rnd.gauss(0, 0.7), rnd.gauss(0, 0.7), rnd.gauss(0, 0.7) - 0.5))).normalized()
        fr[key].append((c, lv, d + Vector((rnd.gauss(0, 0.4), rnd.gauss(0, 0.4), 0)), R * rnd.uniform(0.16, 0.26), R * rnd.uniform(0.08, 0.13)))
    for key, items in fr.items():
        leaves_mesh(f"ENV_canopy3_{name}_fr_{key}", key, items, parent=root)
    S.setdefault("canopies", []).append((root, tuple(root.location), (1.0, 1.0, 1.0), 1.3 * seed))
    return root


def build_tree3(name, loc, h=2.6, R=1.15, seed=1, lean=(0.12, 0.0), pit=True):
    """A street tree standing in its own square of earth in the bricks: a bending trunk, three boughs, a painted top."""
    x, y = loc[0], loc[1]
    k = R / 1.15
    top = Vector((x + lean[0], y + lean[1], h))
    pts = path([(x, y, 0), (x + lean[0] * 0.1, y + lean[1] * 0.1 + 0.03, h * 0.33), (x + lean[0] * 0.75, y + lean[1] * 0.75 - 0.03, h * 0.70), top], 10)
    limb("ENV_trunk3_" + name, "bark", pts, 0.135 * k, 0.085 * k)
    cone("ENV_trunk3_foot_" + name, "bark", (x, y, 0), 0.21 * k, 0.13 * k, 0.24)
    centre = top + Vector((0, 0, R * 0.55))
    rnd = random.Random(seed + 40)
    for i in range(3):
        a = TAU * (i / 3 + rnd.uniform(-0.08, 0.08))
        end = centre + Vector((math.cos(a) * R * 0.55, math.sin(a) * R * 0.55, -R * 0.15))
        s0 = Vector(pts[6])
        limb(f"ENV_bough3_{name}{i}", "bark", path([s0, s0.lerp(end, 0.45) + Vector((0, 0, 0.12)), end], 6), 0.06 * k, 0.025 * k, seg=7)
    if pit:
        box("ENV_pit3_" + name, "soil", (x, y, 0.004), (0.62, 0.62, 0.012))
        tuft = []
        for i in range(26):
            a, r = rnd.uniform(0, TAU), rnd.uniform(0.16, 0.30)
            c = Vector((x + r * math.cos(a), y + r * math.sin(a), 0.06))
            tuft.append((c, Vector((rnd.gauss(0, 0.3), rnd.gauss(0, 0.3), 1)), Vector((math.cos(a), math.sin(a), 0.2)), rnd.uniform(0.09, 0.16), 0.035))
        leaves_mesh("ENV_pit3_grass_" + name, "leaf_m", tuft)
    return build_canopy(name, centre, R, seed)


def build_gobo(seed=4, target=(-0.4, 0.4, 0.8), dist=6.0, half=(9.5, 6.0), pools=((0.35, -1.40, 0.45, 1.0),), thin=None, clear=()):
    """The leaf-shadow gobo on the sun: a broad screen of leaves between the sun and the street, unseen by the camera,
    so the low sun reaches the shop front, the bricks and Sol as dappled light with leafy shadows. It stands for the
    crowns of the street trees. pools: (x, y, z, radius) places kept in clear sun (Sol's spot: he stays the brightest
    thing in the frame). thin: (x0, x1, y0, y1) a strip where the leaves are sparser (the way he walks)."""
    rnd = random.Random(seed)
    L = sun_vec()
    U = ZUP.cross(L).normalized()
    V = L.cross(U).normalized()
    Cc = Vector(target) + L * dist
    items = []
    step = 0.115
    na, nb = int(half[0] / step), int(half[1] / step)
    for ia in range(-na, na + 1):
        for ib in range(-nb, nb + 1):
            a, b_ = (ia + rnd.uniform(-0.45, 0.45)) * step, (ib + rnd.uniform(-0.45, 0.45)) * step
            n = mnoise.noise(Vector((a * 0.42, b_ * 0.42, seed * 1.3))) + 0.45 * mnoise.noise(Vector((a * 1.25, b_ * 1.25, seed * 2.1 + 5.0)))
            p = (n - 0.16) / 0.20 + 0.12                           # how likely a leaf is here: clumps with ragged, thinning edges
            P = Cc + U * a + V * b_
            for px, py, pz, pr in pools:
                for zz, rr in ((pz, pr), (pz + 0.42, 0.72 * pr)):  # at his middle, and at his flame tips (a leaf shadow there read as a blotch)
                    G = P - L * ((P.z - zz) / L.z)
                    dd = math.hypot(G.x - px, G.y - py)
                    p = min(p, (dd - rr) / (0.45 * rr))
            if thin:
                G = P - L * ((P.z - 0.45) / L.z)
                if thin[0] < G.x < thin[1] and thin[2] < G.y < thin[3]:
                    p -= 0.55
            for x0, x1, y0, y1, zs in clear:                      # no leaf may shade this strip at these heights (his face)
                for zz in zs:
                    G = P - L * ((P.z - zz) / L.z)
                    if x0 < G.x < x1 and y0 < G.y < y1:
                        p = -1.0
            if rnd.random() >= p:
                continue
            ang = rnd.uniform(0, TAU)
            items.append((P, U * math.cos(ang) + V * math.sin(ang), L, rnd.uniform(0.15, 0.25), rnd.uniform(0.08, 0.13)))
    o = leaves_mesh("LGT_gobo_leaves", "leaf_d", items)
    o.visible_camera = False
    for attr in ("visible_glossy", "visible_diffuse", "visible_transmission", "visible_volume_scatter"):
        try:
            setattr(o, attr, False)
        except Exception:
            pass
    track(o, "location")

    def sway(t, f):                                               # the crowns stir: the dapples drift a hand's width, slowly
        o.location = U * (0.06 * math.sin(TAU * 0.21 * t) + 0.02 * math.sin(TAU * 0.53 * t + 1.0)) + V * (0.03 * math.sin(TAU * 0.29 * t + 2.0))
    S["always"].append(sway)
    return o


# ================================================================ the shop front: ivy, flower boxes, pots
def _wall_y(z):
    return SHOP - (0.115 if z < 0.74 else 0.20 if 5.1 < z < 5.7 else 0.035)


def build_ivy(seed=6):
    """Ivy climbing the stucco from the bricks and trailing down from the cornice and the band above the awning."""
    rnd = random.Random(seed)
    still = {"leaf_d": [], "leaf_m": [], "leaf_l": []}

    def leaf(bag, x, z, out, down, size):
        ang = out * rnd.uniform(0.5, 1.35)
        d = Vector((math.sin(ang), 0, -math.cos(ang) * down))
        n = Vector((rnd.uniform(-0.35, 0.35), -1, rnd.uniform(-0.35, 0.35)))
        key = rnd.choice(("leaf_d", "leaf_d", "leaf_m", "leaf_m", "leaf_m", "leaf_l"))
        bag[key].append((Vector((x + out * size * 0.36, _wall_y(z) - rnd.uniform(0.0, 0.035), z)), d, n, size, size * rnd.uniform(0.62, 0.82)))

    def strand(bag, x0, z0, up, length, drift=0.0, fat=1.0):
        x, z = x0, z0
        steps = int(length / 0.055)
        for i in range(steps):
            x += rnd.gauss(drift, 0.02)
            z += 0.055 * up
            size = rnd.uniform(0.085, 0.14) * fat * (1 - 0.45 * i / steps)
            for side in (-1, 1):
                if rnd.random() < 0.82:
                    leaf(bag, x, z, side, -up, size)
    # climbing from the bricks: beside the door, at the corner, left of the door, far left
    for cx, wd, top in ((-0.50, 0.26, 2.5), (4.10, 0.30, 2.9), (-2.72, 0.24, 2.6), (-6.3, 0.4, 2.8), (0.72, 0.16, 1.5)):
        for _ in range(7):
            x0 = cx + rnd.uniform(-wd, wd) * 0.5
            strand(still, x0, 0.02, +1, top * rnd.uniform(0.45, 1.0), drift=(x0 - cx) * 0.03, fat=1.1)
    for key, items in still.items():
        leaves_mesh("ENV_ivy3_climb_" + key, key, items)
    # trailing down: from the band above the awning and from the cornice between the upper windows; each cluster hangs
    # from one point and stirs in the breeze
    hang = []
    for gi, (cx, wd, z0, ln) in enumerate(((-2.95, 0.55, 5.62, 1.5), (0.62, 0.45, 5.62, 1.7), (4.05, 0.40, 5.62, 1.4), (-6.4, 0.6, 5.62, 1.6),
                                           (-2.72, 0.30, 7.86, 2.4), (0.62, 0.30, 7.86, 2.7), (4.1, 0.35, 7.86, 2.2))):
        bag = {"leaf_d": [], "leaf_m": [], "leaf_l": []}
        for _ in range(8):
            strand(bag, cx + rnd.uniform(-wd, wd), z0, -1, ln * rnd.uniform(0.35, 1.0))
        root = empty(f"RIG_ivy3_{gi}", (cx, 0, z0))
        track(root, "rotation_euler")
        for key, items in bag.items():
            leaves_mesh(f"ENV_ivy3_hang{gi}_{key}", key, items, parent=root, origin=(cx, 0, z0)).location = (0, 0, 0)
        hang.append((root, 1.9 * gi))

    def stir(t, f):
        for root, ph in hang:
            root.rotation_euler = (0, D(1.3) * math.sin(TAU * 0.3 * t + ph) + D(0.5) * math.sin(TAU * 0.8 * t + 2 * ph), 0)
    S["always"].append(stir)


def flower_box(name, x, z, w, seed, y=None):
    """A wooden window box brimming over: leaves heaped along it, flowers through them, trails over the front."""
    rnd = random.Random(seed)
    y = SHOP - 0.24 if y is None else y
    box("ENV_fbox3_" + name, "box_w", (x, y, z + 0.085), (w, 0.21, 0.17))
    green, greens_l, trail = [], [], []
    fl = {k: [] for k in ("fl_pink", "fl_coral", "fl_white", "fl_lilac", "fl_gold")}
    n = int(w / 0.085)
    for i in range(n):
        px = x - w / 2 + (i + 0.5) * w / n
        (green if i % 3 else greens_l).append(((px + rnd.uniform(-0.02, 0.02), y - rnd.uniform(0.0, 0.07), z + 0.20 + rnd.uniform(0, 0.07)),
                                               (rnd.uniform(0.08, 0.12), rnd.uniform(0.09, 0.13), rnd.uniform(0.07, 0.11))))
    cols = list(fl)
    rnd.shuffle(cols)
    for i in range(int(w / 0.05)):
        px = x - w / 2 + rnd.uniform(0.04, w - 0.04)
        k = cols[int((px - x + w / 2) / w * 2.99) % 3] if rnd.random() < 0.75 else rnd.choice(cols)      # drifts of one colour, a few strays
        r = rnd.uniform(0.032, 0.052)
        fl[k].append(((px, y - rnd.uniform(0.02, 0.14), z + rnd.uniform(0.22, 0.36)), (r, r, r * 0.8)))
    for i in range(int(w / 0.16)):                                # trails spilling over the front
        px, ln = x - w / 2 + rnd.uniform(0.05, w - 0.05), rnd.uniform(0.14, 0.42)
        for j in range(int(ln / 0.05)):
            zz = z + 0.16 - j * 0.05
            px += rnd.gauss(0, 0.012)
            s = rnd.choice((-1, 1))
            trail.append((Vector((px + s * 0.025, y - 0.115 - rnd.uniform(0, 0.02), zz)), Vector((s * 0.8, 0, -0.6)), Vector((rnd.uniform(-0.3, 0.3), -1, 0.2)),
                          rnd.uniform(0.06, 0.09), rnd.uniform(0.04, 0.06)))
    blobs_mesh("ENV_fbox3_green_" + name, "leaf_m", green, sub=2, lumpy=0.25, seed=seed)
    blobs_mesh("ENV_fbox3_greenl_" + name, "leaf_l", greens_l, sub=2, lumpy=0.25, seed=seed + 1)
    leaves_mesh("ENV_fbox3_trail_" + name, "leaf_d", trail)
    for k, items in fl.items():
        if items:
            blobs_mesh(f"ENV_fbox3_{k}_{name}", k, items, sub=1)


def potted(name, loc, kind="bush", s=1.0, seed=0):
    """A terracotta pot of greenery standing on the bricks at the foot of the shop front."""
    rnd = random.Random(seed)
    x, y = loc
    hp = 0.30 * s
    cone("ENV_pot3_" + name, "pot_b", (x, y, 0), 0.13 * s, 0.19 * s, hp)
    torus("ENV_pot3_rim_" + name, "pot_b", (x, y, hp), 0.19 * s, 0.028 * s)
    if kind == "bush":
        items = [((x, y, hp + 0.16 * s), (0.22 * s, 0.22 * s, 0.19 * s))] + \
                [((x + rnd.uniform(-0.14, 0.14) * s, y + rnd.uniform(-0.12, 0.12) * s, hp + rnd.uniform(0.14, 0.34) * s), rnd.uniform(0.10, 0.15) * s) for _ in range(6)]
        blobs_mesh("ENV_pot3_bush_" + name, "leaf_m", items[:4], sub=2, lumpy=0.25, seed=seed)
        blobs_mesh("ENV_pot3_bushl_" + name, "leaf_l", items[4:], sub=2, lumpy=0.25, seed=seed + 1)
        fl = [((x + rnd.uniform(-0.2, 0.2) * s, y - rnd.uniform(0.02, 0.2) * s, hp + rnd.uniform(0.12, 0.36) * s), 0.035 * s) for _ in range(9)]
        blobs_mesh("ENV_pot3_fl_" + name, ("fl_coral", "fl_gold", "fl_white", "fl_pink")[seed % 4], fl, sub=1)
    elif kind == "tall":                                          # a clipped cone of green, like a little cypress
        items = [((x, y, hp + (0.14 + 0.19 * i) * s), (lerp(0.20, 0.07, i / 4) * s, lerp(0.20, 0.07, i / 4) * s, 0.17 * s)) for i in range(5)]
        blobs_mesh("ENV_pot3_tall_" + name, "leaf_d", items, sub=2, lumpy=0.18, seed=seed)
        blobs_mesh("ENV_pot3_talll_" + name, "leaf_m", [((x + 0.05 * s, y - 0.07 * s, hp + (0.2 + 0.19 * i) * s), 0.085 * s) for i in range(4)], sub=2, lumpy=0.2, seed=seed)
    else:                                                         # fern: blades arching out of the pot
        blades = {"leaf_m": [], "leaf_l": [], "leaf_d": []}
        for i in range(22):
            a = rnd.uniform(0, TAU)
            out = Vector((math.cos(a), math.sin(a), 0))
            for j in range(4):                                    # each blade is four leaves along an arch
                u = (j + 0.5) / 4
                c = Vector((x, y, hp)) + out * (0.34 * s * u) + ZUP * (0.40 * s * math.sin(math.pi * (0.15 + 0.6 * u)))
                d = out * 1.0 + ZUP * (1.0 - 2.1 * u)
                blades[("leaf_m", "leaf_l", "leaf_d")[i % 3]].append((c, d, ZUP + out * 0.3, 0.13 * s, 0.05 * s * (1 - 0.5 * u)))
        for key, items in blades.items():
            leaves_mesh(f"ENV_pot3_fern_{name}_{key}", key, items)


def upgrade_street(walk=False, pools=None):
    """Call after base.py's stage(): golden-hour light pushed hard, trees, the leaf gobo, ivy, flower boxes, pots."""
    sc = S["sc"]
    for o in sc.objects:
        if o.name.startswith("LGT_key"):
            o.data.energy, o.data.angle, o.data.color = 12.0, D(2.0), (1.0, 0.76, 0.46)
            o.rotation_euler = (D(90 - SUN_EL), 0, D(SUN_AZ + 90))
    sky_world((0.22, 0.42, 0.80), horizon=(1.0, 0.78, 0.50), light=(0.50, 0.50, 0.50))        # a deeper evening blue over a gold horizon
    for o in list(sc.objects):                                    # the row of little pots on the sills gives way to window boxes
        if o.name.startswith("ENV_pot"):
            bpy.data.objects.remove(o)
    old = list(S.get("canopies", []))
    for i, (cn, loc, sc_, ph) in enumerate(old):                  # the plain ball tree-tops become painted crowns
        cn.hide_render = True
        build_canopy(f"far{i}", loc, sc_[0] * 1.05, 20 + i)
    build_tree3("a", (-1.35, -0.45), h=2.55, R=1.10, seed=1, lean=(0.16, 0.10))            # behind Sol's path, in the sidewalk
    build_tree3("b", (-2.80, -1.92), h=2.75, R=1.30, seed=2, lean=(-0.10, -0.12))          # at the kerb, screen left
    build_tree3("c", (2.30, -1.92), h=2.70, R=1.35, seed=3, lean=(0.10, -0.15))            # at the kerb, screen right
    # walk: the shot where he walks the sidewalk. The dapples fall on the bricks round him and on his flame tips, but
    # no leaf shadow may cross his FACE: on a mouthless face a passing dark patch reads as a mark.
    build_gobo(pools=pools or ((0.35, -1.40, 0.45, 1.0),), thin=(-2.9, 0.0, -2.0, -0.7),
               clear=((-3.0, 0.9, -1.80, -1.22, (0.12, 0.26, 0.40, 0.54)),) if walk else ())
    build_ivy()
    for i, (x, wd) in enumerate(((-4.4, 2.2), (2.3, 2.2))):       # under the cafe's two big windows
        flower_box(f"lo{i}", x, 0.705, wd + 0.20, 30 + i)
    for i, x in enumerate((-4.4, -1.05, 2.3)):                    # under the three windows upstairs
        flower_box(f"up{i}", x, 5.805, 1.62, 40 + i, y=SHOP - 0.22)
    for i, (x, y, kind, s) in enumerate(((-2.52, 2.92, "tall", 1.0), (-0.50, 2.94, "tall", 1.0), (0.55, 2.90, "fern", 1.0), (1.02, 2.96, "bush", 0.7),
                                         (3.62, 2.92, "bush", 1.0), (4.22, 2.80, "fern", 1.15), (-3.02, 2.95, "bush", 0.8), (-5.75, 2.9, "fern", 1.0),
                                         (-6.5, 2.9, "tall", 1.1))):
        potted(f"p{i}", (x, y), kind, s, seed=50 + i)


# ================================================================ foreground depth: branches by the lens, leaves on the wind, sunbeams
def view_point(pos, tgt, lens, sx, sy, d):
    """The world point seen at screen position (sx, sy) (-1..1 across and up the 9:16 frame), d metres from the lens."""
    f = (Vector(tgt) - Vector(pos)).normalized()
    r = f.cross(ZUP).normalized()
    u = r.cross(f)
    return Vector(pos) + (f + r * (sx * 10.125 / lens) + u * (sy * 18.0 / lens)) * d


def branch(name, base, tip, seed=0, leaf=0.085, n=64, face=None, droop=0.5):
    """A leafy branch from `base` (out of frame) to `tip`: a twig with side shoots and leaves. `face`: the point the
    leaves turn their faces to (the camera). It stays where it is in the world, so a moving camera slides past it."""
    rnd = random.Random(seed)
    base, tip = Vector(base), Vector(tip)
    root = empty("RIG_branch3_" + name, base)
    track(root, "rotation_euler")
    span = tip - base
    L = span.length
    side = span.cross(ZUP).normalized()
    mid = span * 0.5 + ZUP * (0.10 * L) + side * rnd.uniform(-0.08, 0.08) * L
    pts = path([Vector((0, 0, 0)), mid, span], 9)
    limb("FG_twig3_" + name, "bark", pts, 0.016 * L / 0.5, 0.004, seg=6, parent=root)
    fc = (Vector(face) - base) if face is not None else None
    bags = {"leaf_d": [], "leaf_m": [], "leaf_l": []}
    spots = [(Vector(pts[i]), (Vector(pts[min(i + 1, 8)]) - Vector(pts[max(i - 1, 0)])).normalized()) for i in range(1, 9)]
    for k in range(4):                                            # side shoots, hanging
        p0, t0 = spots[1 + k * 2 - (k // 3)]
        d = (t0 * 0.5 + side * rnd.choice((-1, 1)) * 0.6 - ZUP * droop).normalized()
        ln = L * rnd.uniform(0.22, 0.42)
        tw = [p0 + d * (ln * j / 4) - ZUP * (0.05 * ln * j * j / 16) for j in range(5)]
        limb(f"FG_twig3_{name}_{k}", "bark", tw, 0.006, 0.0025, seg=5, parent=root)
        spots += [(tw[j], d) for j in range(1, 5)]
    for i in range(n):
        p, t = spots[i % len(spots)]
        d = (t * rnd.uniform(0.2, 1.0) + side * rnd.uniform(-1, 1) - ZUP * rnd.uniform(0.2, 1.0) * droop * 2).normalized()
        sz = leaf * rnd.uniform(0.75, 1.3)
        c = p + d * (sz * 0.5)
        nrm = ((fc - c).normalized() if fc is not None else -ZUP.cross(side)) + Vector((rnd.gauss(0, 0.35), rnd.gauss(0, 0.35), rnd.gauss(0, 0.35)))
        bags[rnd.choice(("leaf_d", "leaf_d", "leaf_m", "leaf_m", "leaf_l"))].append((c, d, nrm, sz, sz * rnd.uniform(0.42, 0.55)))
    for key, items in bags.items():
        leaves_mesh(f"FG_leaves3_{name}_{key}", key, items, parent=root)
    for o in root.children:                                       # a bough by the lens must not throw its shadow on Sol: a twig's shadow
        o.visible_shadow = False                                  # across his face reads as a mark on it (audit of v3, shots 3 to 5)
    axis = (fc.normalized() if fc is not None else side)
    ph = rnd.uniform(0, TAU)

    def sway(t, f):
        a = D(1.6) * math.sin(TAU * 0.35 * t + ph) + D(0.7) * math.sin(TAU * 0.9 * t + 2 * ph)
        root.rotation_euler = Matrix.Rotation(a, 4, axis).to_euler()
    S["always"].append(sway)
    return root


def fg_branch(name, pos, tgt, lens, corner=1, d=0.9, seed=0, reach=0.55, top=0.60, leaf=None):
    """A branch hanging into an upper corner of the frame, d metres from the lens (soft, out of focus). corner: +1 the
    right-hand corner, -1 the left."""
    tip = view_point(pos, tgt, lens, corner * (1.0 - reach), top, d)
    base = view_point(pos, tgt, lens, corner * 1.55, 1.30, d * 1.04)
    return branch(name, base, tip, seed, leaf=leaf or 0.062 * d, face=pos)


def build_drift(n, seed, pos, tgt, lens, dur, depth=(0.8, 2.4), wind=(-1.15, 0.22, -0.04), rows=((0.45, 0.92), (-0.88, -0.38))):
    """A few leaves blown across the foreground. Each is placed so that it is inside the frame somewhere in the middle
    of the shot and crosses it on the wind, tumbling. rows: the bands of the frame (up the frame, -1..1) they travel in:
    above and below the middle, so a leaf never passes in front of Sol's face (an out-of-focus leaf over his face read
    as a dark mark on it in the first v3 render)."""
    rnd = random.Random(seed)
    out = []
    for i in range(n):
        tm = rnd.uniform(0.15, 0.85) * dur
        Pm = view_point(pos, tgt, lens, rnd.uniform(-0.75, 0.75), rnd.uniform(*rows[i % len(rows)]), rnd.uniform(*depth))
        v = Vector(wind) * rnd.uniform(0.7, 1.35) + Vector((rnd.gauss(0, 0.12), rnd.gauss(0, 0.12), rnd.gauss(0, 0.06)))
        sz = rnd.uniform(0.045, 0.075)
        key = ("leaf_a", "leaf_b", "leaf_y", "leaf_m", "leaf_c")[i % 5]
        o = leaves_mesh(f"FX_drift3_{i}", key, [(Vector((0, 0, 0)), Vector((1, 0, 0)), Vector((0, 0, 1)), sz, sz * 0.55)])
        o.visible_shadow = False
        track(o, "location", "rotation_euler")
        out.append({"o": o, "p0": Pm - v * tm, "v": v, "ph": rnd.uniform(0, TAU), "w": rnd.uniform(4.0, 7.5), "a": rnd.uniform(0.02, 0.045)})
    return out


def drift(ls, t):
    for d in ls:
        p = d["p0"] + d["v"] * t
        d["o"].location = (p.x, p.y + 0.5 * d["a"] * math.sin(0.6 * d["w"] * t + d["ph"]), p.z + d["a"] * math.sin(d["w"] * t + d["ph"]))
        d["o"].rotation_euler = (d["ph"] + 0.9 * d["w"] * t, 2 * d["ph"] + 0.6 * d["w"] * t, 0.35 * d["w"] * t)


def _beam_material(alpha):
    m = bpy.data.materials.new("M3_sunbeam")
    m.use_nodes = True
    nt = m.node_tree
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["UV"], sep.inputs[0])

    def mth(op, a, c=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for k, v in enumerate((a, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[k].default_value = v
            else:
                nt.links.new(v, n.inputs[k])
        return n.outputs[0]
    across = mth('POWER', mth('SINE', mth('MULTIPLY', sep.outputs["X"], math.pi)), 1.6)
    along = mth('MULTIPLY', mth('DIVIDE', sep.outputs["Y"], 0.10, clamp=True), mth('DIVIDE', mth('SUBTRACT', 1.0, sep.outputs["Y"]), 0.55, clamp=True))
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (7.0, 0.35, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.0
    nz.inputs["Detail"].default_value = 1.0
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    a = mth('MULTIPLY', mth('MULTIPLY', mth('MULTIPLY', across, along), mth('ADD', mth('MULTIPLY', nz.outputs[0], 0.9), 0.35, clamp=True)), alpha)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = _lin((1.0, 0.82, 0.50))
    em.inputs["Strength"].default_value = 1.6
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(a, mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    m.surface_render_method = 'BLENDED'
    return m


def build_beams(cam_pos, spots=((-2.3, 1.3, 0.9), (-0.9, 2.1, 0.6), (1.5, 1.7, 0.8), (-3.6, 0.5, 0.7)), alpha=0.09):
    """Golden sunbeams slanting down through the leaves onto the sidewalk behind Sol: long soft sheets of warm light
    lying along the sun's own direction, each turned to face the camera. spots: (x, y, width) where each lands."""
    L = sun_vec()
    m = _beam_material(alpha)
    for i, (gx, gy, w) in enumerate(spots):
        G = Vector((gx, gy, 0.0))
        T = G + L * 5.5
        W = L.cross(G + L * 3.0 - Vector(cam_pos)).normalized() * (w / 2)
        o = raw_mesh(f"FX_beam3_{i}", [G - W, G + W, T + W, T - W], [(0, 1, 2, 3)], m, uvs=[(0, 0), (1, 0), (1, 1), (0, 1)])
        o.visible_shadow = False


# ================================================================ the car: one rounded shell
def _car_material():
    """Hand-painted blue: long strokes along the body, a darker sill, dark glass and wheel arches painted on the one
    rounded shell (so there are no hard block edges anywhere)."""
    m = bpy.data.materials.new("M3_hatch3")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    X, Y, Z = sep.outputs["X"], sep.outputs["Y"], sep.outputs["Z"]

    def mth(op, a, c=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for k, v in enumerate((a, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[k].default_value = v
            else:
                nt.links.new(v, n.inputs[k])
        return n.outputs[0]

    def mix(a, b_, f):
        n = nt.nodes.new("ShaderNodeMix")
        n.data_type = 'RGBA'
        for sock, v in ((n.inputs["A"], a), (n.inputs["B"], b_)):
            if isinstance(v, tuple):
                sock.default_value = _lin(v)
            else:
                nt.links.new(v, sock)
        nt.links.new(f, n.inputs["Factor"])
        return n.outputs["Result"]

    def soft(v, edge=0.012):                                      # 1 where v > 0, with a narrow painted edge
        return mth('DIVIDE', v, edge, clamp=True)

    def pane(a, ca, ha, b_, cb, hb):                              # a rounded rectangle in two of the car's own axes
        da = mth('POWER', mth('ABSOLUTE', mth('DIVIDE', mth('SUBTRACT', a, ca), ha)), 4.0)
        db = mth('POWER', mth('ABSOLUTE', mth('DIVIDE', mth('SUBTRACT', b_, cb), hb)), 4.0)
        return soft(mth('SUBTRACT', 1.0, mth('ADD', da, db)), 0.10)
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (0.4, 9.0, 9.0)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.2
    nz.inputs["Detail"].default_value = 2.0
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    col = mix(C["hatch3"], C["hatch3_l"], mth('MULTIPLY', soft(mth('SUBTRACT', nz.outputs[0], 0.60), 0.05), 0.16))
    col = mix(col, C["hatch3_d"], soft(mth('SUBTRACT', 0.47, Z)))                                  # the sill and bumpers
    ay = soft(mth('SUBTRACT', mth('ABSOLUTE', Y), 0.46), 0.03)                                     # 1 on the car's sides
    for xc in (-1.02, 1.02):                                                                       # wheel arches
        dx = mth('SUBTRACT', X, xc)
        dz = mth('SUBTRACT', Z, 0.31)
        r2 = mth('ADD', mth('MULTIPLY', dx, dx), mth('MULTIPLY', dz, dz))
        col = mix(col, (0.07, 0.08, 0.16), mth('MULTIPLY', soft(mth('SUBTRACT', 0.42 * 0.42, r2), 0.02), ay))
    glass = mth('MULTIPLY', mth('MAXIMUM', pane(X, -0.78, 0.36, Z, 1.20, 0.165), pane(X, 0.02, 0.33, Z, 1.20, 0.165)), ay)       # two side windows
    front = mth('MULTIPLY', pane(Y, 0.0, 0.52, Z, 1.205, 0.175), soft(mth('SUBTRACT', X, 0.36), 0.03))                       # the windscreen
    rear = mth('MULTIPLY', pane(Y, 0.0, 0.50, Z, 1.20, 0.15), soft(mth('SUBTRACT', -1.30, X), 0.03))
    g = mth('MAXIMUM', glass, mth('MAXIMUM', front, rear))
    shine = soft(mth('SUBTRACT', 0.035, mth('ABSOLUTE', mth('SUBTRACT', mth('ADD', mth('MULTIPLY', X, 0.6), Z), 1.02))), 0.01)   # one slanting gleam
    gcol = mix(mix((0.10, 0.15, 0.32), (0.44, 0.44, 0.66), mth('DIVIDE', mth('SUBTRACT', Z, 1.04), 0.34, clamp=True)), (0.98, 0.90, 0.74), mth('MULTIPLY', shine, 0.7))
    col = mix(col, gcol, g)
    nt.links.new(col, b.inputs["Base Color"])
    _toon(m, brush=0.04, brush_scale=2.2)
    return m


def build_hatchback3():
    """The small blue hatchback as ONE rounded shell (her note: round out the car's blocky edges): a lofted body with a
    soft nose and tail, an arched roof, sides that lean in, round tyres. Returns {"root", "rock"} like build_hatchback."""
    e = empty("RIG_car", (-30, LANE, ROAD_Z))
    track(e, "location")
    rock = empty("RIG_car_rock", (0, 0, 0), parent=e)
    track(rock, "rotation_euler", "location")
    prof = [(-1.66, 0.84), (-1.54, 1.16), (-1.28, 1.40), (-0.50, 1.47), (0.20, 1.44), (0.60, 1.21), (0.92, 0.99), (1.30, 0.93), (1.66, 0.80)]

    def top(x):
        for (x0, z0), (x1, z1) in zip(prof, prof[1:]):
            if x <= x1:
                k = min(max((x - x0) / (x1 - x0), 0.0), 1.0)
                return lerp(z0, z1, k * k * (3 - 2 * k))
        return prof[-1][1]
    N, M_, n_ = 60, 36, 3.4
    verts, faces = [], []
    for i in range(N + 1):
        x = lerp(-1.66, 1.66, i / N)
        rnd_ = max(1 - abs(x / 1.66) ** 5, 0.0) ** 0.2            # 1 along the body, falling to 0 at the nose and tail
        w = 0.80 * max(rnd_, 0.03) ** 0.6
        z0 = 0.26 + 0.14 * (1 - rnd_ ** 0.5)
        z1 = z0 + (top(x) - z0) * (0.30 + 0.70 * rnd_ ** 0.5)
        zc, hh = (z0 + z1) / 2, (z1 - z0) / 2
        for j in range(M_):
            th = TAU * j / M_
            cy, sz = math.cos(th), math.sin(th)
            y = w * math.copysign(abs(cy) ** (2 / n_), cy)
            z = zc + hh * math.copysign(abs(sz) ** (2 / n_), sz)
            if z > 0.92:                                          # the cabin's sides lean in
                k = min((z - 0.92) / 0.5, 1.0)
                y *= 1 - 0.22 * k * k * (3 - 2 * k)
            verts.append((x, y, z))
    for i in range(N):
        for j in range(M_):
            faces.append((i * M_ + j, (i + 1) * M_ + j, (i + 1) * M_ + (j + 1) % M_, i * M_ + (j + 1) % M_))
    faces.append(tuple(range(M_)))
    faces.append(tuple(range(N * M_, (N + 1) * M_))[::-1])
    body = fix_normals(raw_mesh("PRP_hatch3_body", verts, faces, _car_material(), parent=rock))
    ss = body.modifiers.new("round", 'SUBSURF')
    ss.levels = ss.render_levels = 1
    for sx, x in ((-1, -1.02), (1, 1.02)):
        for sy in (-1, 1):
            torus(f"PRP_hatch3_tyre{sx}{sy}", "tyre", (x, sy * 0.68, 0.31), 0.205, 0.108, parent=e, rot=(D(90), 0, 0))
            cone(f"PRP_hatch3_hub{sx}{sy}", "hub", (x, sy * 0.68 + 0.105, 0.31), 0.165, 0.165, 0.21, rot=(D(90), 0, 0), parent=e)
            sphere(f"PRP_hatch3_cap{sx}{sy}", "hatch3", (x, sy * 0.79, 0.31), (0.06, 0.02, 0.06), parent=e)
    for sy in (-1, 1):
        sphere(f"PRP_hatch3_light{sy}", "lamp_l", (1.585, sy * 0.44, 0.70), (0.05, 0.15, 0.085), parent=rock)
        sphere(f"PRP_hatch3_tail{sy}", "red", (-1.60, sy * 0.44, 0.84), (0.04, 0.13, 0.07), parent=rock)
        sphere(f"PRP_hatch3_mirror{sy}", "hatch3", (0.44, sy * 0.80, 1.04), (0.07, 0.05, 0.045), parent=rock)
    # dry-brush speed smears behind it: long tapering strokes that break up toward the tail
    rnd = random.Random(3)
    mats = [stroke_material("M3_smear3_a", (0.86, 0.95, 1.0), dry=1.0), stroke_material("M3_smear3_b", C["hatch3_l"], dry=1.0),
            stroke_material("M3_smear3_c", C["hatch3"], dry=0.8)]
    for i in range(9):
        L_, wd = rnd.uniform(0.6, 1.4), rnd.uniform(0.02, 0.07)
        x0, z, y = -1.55 - rnd.uniform(0, 0.25), rnd.uniform(0.28, 1.36), rnd.uniform(-0.84, -0.66)
        K = 8
        vs, uv, fc = [], [], []
        for k in range(K + 1):
            s = k / K
            w_ = wd * (1 - s) ** 0.6 * (1 + 0.2 * math.sin(7 * s + i))
            xx, zz = x0 - L_ * s, z + 0.03 * math.sin(3 * s + i)
            vs += [(xx, y, zz + w_ / 2), (xx, y, zz - w_ / 2)]
            uv += [(s, 0.0), (s, 1.0)]
        for k in range(K):
            fc.append((2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2))
        o = raw_mesh(f"FX_smear3_{i}", vs, fc, mats[i % 3], parent=e, smooth=False, uvs=uv)
        o.visible_shadow = False
    return {"root": e, "rock": rock}


# ================================================================ the splash: bold painted 2D arcs and dry-brush streaks
def stroke_material(name, rgb, dry=0.0):
    """A flat brush stroke: one colour, no shading. u runs from the stroke's head (0) to its tail (1), v across it.
    dry > 0: the paint gives out toward the tail in long streaks, like a loaded brush dragged dry."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = _lin(rgb)
    out = nt.nodes["Material Output"]
    if dry <= 0:
        nt.links.new(em.outputs[0], out.inputs["Surface"])
        return m
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["UV"], sep.inputs[0])
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (2.2, 26.0, 1.0)
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 1.0
    nz.inputs["Detail"].default_value = 1.0
    nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
    thr = nt.nodes.new("ShaderNodeMapRange")                      # solid at the head, mostly gaps at the tail
    thr.inputs["To Min"].default_value, thr.inputs["To Max"].default_value = 0.30 - 0.15 * (1 - dry), 0.74
    nt.links.new(sep.outputs["X"], thr.inputs["Value"])
    gt = nt.nodes.new("ShaderNodeMath")
    gt.operation = 'GREATER_THAN'
    nt.links.new(nz.outputs[0], gt.inputs[0])
    nt.links.new(thr.outputs["Result"], gt.inputs[1])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(gt.outputs[0], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    m.surface_render_method = 'DITHERED'
    return m


SPLASH_K = 8                                                     # segments along one stroke
SPLASH_COLS = ((0.92, 0.98, 1.0), (0.52, 0.78, 0.99), (0.20, 0.42, 0.88))        # the light of the water, its body, its deep accent


def build_splash3(seed=5, scale=1.0, counts=(8, 22, 34, 26), sol_at=None, shirt_at=None, throw=1.0):
    """The splash as hand-painted strokes (her note: bold, asymmetrical arcs and dry-brush spray streaks, not rows of
    equal ovals). Every stroke is a flat ribbon lying along a real thrown arc, turned to face the lens: a few great
    sheets, a crowd of middling arcs, thin dry streaks, and odd drops of every size, in three blues. They are all one
    mesh; splash3() writes its shape for each frame."""
    rnd = random.Random(seed)
    G = 9.8
    strokes = []

    def add(W, delta, mi, v, t0):
        p0 = Vector((PUD[0] - 0.55 + 1.0 * rnd.random(), PUD[1] + rnd.uniform(-0.15, 0.25), ROAD_Z + 0.02))
        v = Vector(v)
        land, u = None, 0.0
        while u < 2.5 and land is None:                           # where and when its head lands: road, kerb and bricks, Sol, the shirt
            u += 0.01
            x, y, z = p0.x + v.x * u, p0.y + v.y * u, p0.z + v.z * u - 0.5 * G * u * u
            ground = 0.0 if y > KERB - 0.18 else ROAD_Z
            if z < ground and u > 0.05:
                land = u
            elif sol_at and ((x - sol_at[0]) / 0.40) ** 2 + ((y - sol_at[1]) / 0.31) ** 2 + ((z - 0.46) / 0.50) ** 2 < 1.0:
                land = u
            elif shirt_at and abs(x - shirt_at[0]) < 0.20 and abs(y - shirt_at[1]) < 0.05 and abs(z - shirt_at[2]) < 0.20:
                land = u
        strokes.append({"p0": p0, "v": v, "t0": t0, "delta": delta, "W": W * scale, "mi": mi, "land": land or 2.5,
                        "wob": rnd.uniform(5, 11), "ph": rnd.uniform(0, TAU)})
    for i in range(counts[0]):                                    # the great sheets: an uneven fan, heavier down-road (the car's way)
        up = rnd.uniform(3.6, 5.6) * throw
        add(rnd.uniform(0.15, 0.30), rnd.uniform(0.20, 0.30), rnd.choice((0, 0, 1)), (rnd.uniform(-2.0, 3.4), rnd.uniform(1.5, 3.4), up), rnd.uniform(0, 0.05))
    for i in range(counts[1]):
        up = rnd.uniform(2.4, 5.0) * throw
        add(rnd.uniform(0.05, 0.12), rnd.uniform(0.12, 0.20), rnd.choice((0, 1, 1, 2)), (rnd.gauss(0.7, 1.6), rnd.uniform(1.6, 4.2) * (0.55 + 0.45 * up / 5), up), 0.12 * rnd.random() ** 1.5)
    for i in range(counts[2]):                                    # dry-brush streaks
        up = rnd.uniform(2.0, 5.4) * throw
        add(rnd.uniform(0.018, 0.05), rnd.uniform(0.10, 0.18), rnd.choice((3, 3, 4)), (rnd.gauss(0.9, 2.0), rnd.uniform(1.2, 4.6) * (0.55 + 0.45 * up / 5), up), 0.18 * rnd.random() ** 1.5)
    for i in range(counts[3]):                                    # drops, no two alike
        up = rnd.uniform(2.2, 5.6) * throw
        add(rnd.uniform(0.028, 0.085), rnd.uniform(0.02, 0.04), rnd.choice((0, 1, 2)), (rnd.gauss(0.8, 1.8), rnd.uniform(1.4, 4.6) * (0.55 + 0.45 * up / 5), up), 0.24 * rnd.random())
    K = SPLASH_K
    verts, faces, uvs, mis = [], [], [], []
    for st in strokes:
        b = len(verts)
        for k in range(K + 1):
            verts += [(0, 0, -5), (0, 0, -5)]
            uvs += [(k / K, 0.0), (k / K, 1.0)]
        for k in range(K):
            faces.append((b + 2 * k, b + 2 * k + 1, b + 2 * k + 3, b + 2 * k + 2))
            mis.append(st["mi"])
    o = raw_mesh("FX_splash3", verts, faces, stroke_material("M3_splash3_0", SPLASH_COLS[0]), smooth=False, uvs=uvs)
    for i, (rgb, dry) in enumerate(((SPLASH_COLS[1], 0), (SPLASH_COLS[2], 0), (SPLASH_COLS[0], 1.0), (SPLASH_COLS[1], 1.0))):
        o.data.materials.append(stroke_material(f"M3_splash3_{i + 1}", rgb, dry))
    for p, mi in zip(o.data.polygons, mis):
        p.material_index = mi
    o.visible_shadow = False
    o.shape_key_add(name="Basis")
    return {"o": o, "strokes": strokes}


def _stroke_width(s):
    """How wide a stroke is along its length: a round loaded head, then a long taper to nothing."""
    return math.sqrt(max(1 - (1 - s / 0.10) ** 2, 0.0)) if s < 0.10 else (1 - (s - 0.10) / 0.90) ** 0.7


def splash3(sp, t, f, t_hit, cam):
    """Shape the splash for frame f (time t; the tyres hit at t_hit; cam = where the lens is, so each stroke faces it).
    A stroke stretches back along its own arc from its head; when the head lands the rest runs in after it."""
    G = 9.8
    K = SPLASH_K
    cam = Vector(cam)
    n = len(sp["strokes"])
    co = np.full((n * (K + 1) * 2, 3), (0.0, 0.0, -5.0))
    seen = False
    for i, st in enumerate(sp["strokes"]):
        u = t - t_hit - st["t0"]
        if u <= 0:
            continue
        uh, ut = min(u, st["land"]), min(max(u - st["delta"], 0.0), st["land"])
        if uh - ut < 2e-3:
            continue
        seen = True
        grow = min(u / 0.06, 1.0)
        p0, v = st["p0"], st["v"]
        for k in range(K + 1):
            s = k / K
            tau = lerp(uh, ut, s)
            P = Vector((p0.x + v.x * tau, p0.y + v.y * tau, p0.z + v.z * tau - 0.5 * G * tau * tau))
            T = Vector((v.x, v.y, v.z - G * tau)).normalized()
            B = (P - cam).cross(T)
            B = B.normalized() if B.length > 1e-6 else Vector((1, 0, 0))
            w = st["W"] * grow * _stroke_width(s) * (1 + 0.22 * math.sin(st["wob"] * s + st["ph"])) / 2
            co[(i * (K + 1) + k) * 2] = P + B * w
            co[(i * (K + 1) + k) * 2 + 1] = P - B * w
    if seen:
        _write_shape(sp["o"], f, co)


def _write_shape(o, f, co):
    """Give mesh o the vertex positions `co` on frame f only (one shape key per frame, on for that frame alone)."""
    kb = o.shape_key_add(name=f"f{f:04d}", from_mix=False)
    kb.data.foreach_set("co", np.asarray(co, dtype=float).ravel())
    for fr, val in ((f - 1, 0.0), (f, 1.0), (f + 1, 0.0)):
        kb.value = val
        kb.keyframe_insert("value", frame=fr)
    kb.value = 0.0


# ================================================================ the impact frame
def build_burst(centre, cam_pos, back=0.75, radius=7.0, seed=9):
    """The graphic backdrop of the one impact frame: an uneven hand-cut burst of pale and indigo wedges behind Sol,
    facing the lens. It has no size until flash() switches it on for its frame."""
    rnd = random.Random(seed)
    cam_pos, centre = Vector(cam_pos), Vector(centre)
    fwd = (centre - cam_pos).normalized()
    O = centre + fwd * back
    r_ = fwd.cross(ZUP).normalized()
    u_ = r_.cross(fwd)
    root = empty("RIG_burst3", O)
    track(root, "scale")
    root.scale = (0, 0, 0)
    mats = [stroke_material("M3_burst3_pale", (1.0, 0.97, 0.84)), stroke_material("M3_burst3_dark", (0.10, 0.07, 0.30))]
    verts, faces, mis = [(0, 0, 0)], [], []
    a, i = rnd.uniform(0, 0.3), 0
    while a < TAU:
        da = rnd.uniform(0.07, 0.24)
        b = len(verts)
        for ang in (a, min(a + da, TAU)):
            rr = radius * rnd.uniform(0.9, 1.0)
            verts.append(tuple(r_ * (math.cos(ang) * rr) + u_ * (math.sin(ang) * rr)))
        faces.append((0, b, b + 1))
        mis.append(i % 2)
        a += da
        i += 1
    o = raw_mesh("FX_burst3", verts, faces, mats[0], parent=root, smooth=False)
    o.data.materials.append(mats[1])
    for p, mi in zip(o.data.polygons, mis):
        p.material_index = mi
    o.visible_shadow = False
    return root


def flash(f, on, burst=None):
    """Switch the impact frame on for frame f (and the burst behind Sol with it)."""
    sock = S.get("flash_sock")
    if sock is not None:
        sock.default_value = 1.0 if on else 0.0
        sock.keyframe_insert("default_value", frame=f)
    if burst is not None:
        burst.scale = (1, 1, 1) if on else (0, 0, 0)


# ================================================================ the shirt: soft sculpted folds
GRIP_X = 0.105                      # he grips the shoulder this far from the collar (on the side nearest him)


def sculpt_shirt(sh):
    """Her note: the shirt read as a flat cardboard cutout. Model real cloth into it: the body bellies out, sagging
    folds hang between the shoulders, the hem falls in soft pipes and waves, the sleeves droop. Every shape key gets
    the same change, so the swing and sway still work."""
    me = sh["mesh"].data

    def fold(co):
        x, z = co.x, co.z
        d = min(max((TEE_TOP - z) / TEE_LEN, 0.0), 1.0)           # 0 at the shoulders .. 1 at the hem
        dy = -0.028 * math.cos(math.pi * x / (2 * TEE_SL)) * (0.35 + 0.65 * d)
        ph = (abs(x) * 0.62 + (TEE_TOP - z) * 0.80) / 0.098       # folds sagging from the two shoulders
        dy -= 0.011 * math.sin(TAU * ph) * d ** 0.6 * (1 - 0.55 * d) * min(abs(x) / 0.02 + 0.5, 1.0)
        dy -= 0.014 * math.sin(TAU * x / 0.086 + 0.7) * d ** 2.2  # pipes at the hem
        dz = 0.002 * math.sin(TAU * x / 0.086 + 0.7 + 1.57) * d ** 3
        if abs(x) > TEE_BW:                                       # the sleeves droop and curl back
            k = (abs(x) - TEE_BW) / (TEE_SL - TEE_BW)
            dz -= 0.018 * k ** 1.5
            dy += 0.018 * k ** 1.3
        dz += 0.036 * math.exp(-((x + GRIP_X) / 0.05) ** 2) * math.exp(-d / 0.20)      # the near shoulder is gathered up into his grip
        return dy, dz
    deltas = [fold(v.co) for v in me.vertices]
    blocks = me.shape_keys.key_blocks if me.shape_keys else []
    for kb in blocks:
        for i, (dy, dz) in enumerate(deltas):
            c = kb.data[i].co
            kb.data[i].co = (c.x, c.y + dy, c.z + dz)
    if not blocks:
        for v, (dy, dz) in zip(me.vertices, deltas):
            v.co.y += dy
            v.co.z += dz
    me.update()
    for mod in sh["mesh"].modifiers:
        if mod.type == 'SOLIDIFY':
            mod.thickness = 0.016
    # His hand is ON the shirt (Elaine on v6: "can u place the hand on the shirt it looks like its floating right now").
    # With the hanger gone the cloth hung a hand's width below his arm and in front of it, so the arm's tip was hidden
    # behind the cloth and nothing seemed to hold it; and half the shirt was hidden behind his body. He now holds it by
    # its near shoulder: the cloth comes up to the grip, sits just behind the tip of his arm (so the nub is seen closed
    # over the gathered shoulder) and hangs clear of his body, the far shoulder a little lower.
    sh["lift"] = (0.050, 0.050, GRIP_X)                           # (back, up, sideways) in the shirt's own units
    sh["mesh"].location = (sh["lift"][2], sh["lift"][0], sh["lift"][1])
    sh["mesh"].rotation_euler = (0, D(7.0), 0)
    # the hem never goes through the ground: when his arm drops low the shirt stops with its hem on the bricks
    fl = sh["root"].constraints.new('LIMIT_LOCATION')
    fl.use_min_z, fl.owner_space = True, 'WORLD'
    sh["floor"] = fl
    shirt_floor(sh, 0.0)


def shirt_floor(sh, ground=0.0):
    """Set the level the shirt's hem may not go below (the bricks; lower for the gutter in the last shot)."""
    k = sh["root"].scale[2]
    sh["floor"].min_z = ground + 0.012 + (TEE_LEN - TEE_TOP - sh["lift"][1] + 0.02) * k


_shirt_point_v2 = shirt_point


def shirt_point(sh, x=None, z=None, y=-0.03):
    """base.py's shirt_point, allowing for the cloth having been lifted into his grip."""
    back, up, side = sh.get("lift", (0.0, 0.0, 0.0))
    return _shirt_point_v2(sh, (PATCH_C[0] if x is None else x) + side, (PATCH_C[1] if z is None else z) + up, y + back)


# ================================================================ the finish: brushwork, shadow dots, bloom, edge fringing, the impact frame
def brushwork(near=1.15, far=2.4, size=8.0, hero_soft=1.6, grain=0.10, crevice=0.75, dots=0.30, pitch=15.0, fringe=0.010, bloom=0.30):
    """rig.py's brush pass (Kuwahara that grows with distance, then paper grain), with her three additions:
      - Ben-Day halftone dots INSIDE SHADOWS ONLY: the "shade" AOV that _toon writes says where the shadow step is; the
        dots are biggest deep in a shadow and shrink to nothing at its edge, and fade out in the far distance.
        pitch: dot spacing in pixels of the full frame. dots: how strongly they darken.
      - a soft bloom on what glows (the cafe windows, the lamps, the sunbeams).
      - very light chromatic fringing at the outer edges of the frame only; the middle of the picture is untouched.
    It also holds the impact frame: flash() switches the picture to three flat graphic tones for one frame."""
    sc = S["sc"]
    vl = sc.view_layers[0]
    vl.use_pass_z = True
    if "shade" not in [a.name for a in vl.aovs]:
        a = vl.aovs.add()
        a.name, a.type = "shade", 'VALUE'
    ng = bpy.data.node_groups.new("comp_" + sc.name, "CompositorNodeTree")
    ng.interface.new_socket(name="Image", in_out='OUTPUT', socket_type='NodeSocketColor')
    rl = ng.nodes.new("CompositorNodeRLayers")
    out = ng.nodes.new("NodeGroupOutput")

    def mth(op, a, c=None, clamp=False):
        n = ng.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for k, v in enumerate((a, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[k].default_value = v
            else:
                ng.links.new(v, n.inputs[k])
        return n.outputs[0]

    def mixc(a, b_, f, blend='MIX'):
        n = ng.nodes.new("ShaderNodeMix")
        n.data_type, n.blend_type = 'RGBA', blend
        for sock, v in ((n.inputs["A"], a), (n.inputs["B"], b_)):
            if isinstance(v, tuple):
                sock.default_value = v
            else:
                ng.links.new(v, sock)
        if isinstance(f, (int, float)):
            n.inputs["Factor"].default_value = f
        else:
            ng.links.new(f, n.inputs["Factor"])
        return n.outputs["Result"]
    foc = ng.nodes.new("ShaderNodeValue")
    foc.outputs[0].default_value = 3.0
    rel = mth('DIVIDE', rl.outputs["Depth"], foc.outputs[0])      # how far a thing is, in focus distances
    mr = ng.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = near, far
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = hero_soft * PX, size * PX
    ng.links.new(rel, mr.inputs["Value"])
    src = rl.outputs["Image"]
    if crevice:
        try:
            vl.use_pass_ambient_occlusion = True
            src = mixc(src, (0.36, 0.26, 0.58, 1), mth('MULTIPLY', mth('SUBTRACT', 1.0, rl.outputs["AO"], clamp=True), crevice, clamp=True), 'MULTIPLY')
        except Exception as e:
            print("CREVICE skipped:", e)
    ku = ng.nodes.new("CompositorNodeKuwahara")
    for name, val in (("Type", 'Anisotropic'), ("Uniformity", 4), ("Sharpness", 0.7), ("Eccentricity", 1.3)):
        try:
            ku.inputs[name].default_value = val
        except Exception:
            pass
    ng.links.new(src, ku.inputs["Image"])
    ng.links.new(mr.outputs["Result"], ku.inputs["Size"])
    img = ku.outputs["Image"]
    co = ng.nodes.new("CompositorNodeImageCoordinates")
    ng.links.new(rl.outputs["Image"], co.inputs["Image"])
    if dots:
        try:
            sep = ng.nodes.new("ShaderNodeSeparateXYZ")
            ng.links.new(co.outputs["Pixel"], sep.inputs[0])
            k = 0.7071 / (pitch * PX)                             # a 45-degree screen
            fu = mth('SUBTRACT', mth('FRACT', mth('MULTIPLY', mth('ADD', sep.outputs["X"], sep.outputs["Y"]), k)), 0.5)
            fv = mth('SUBTRACT', mth('FRACT', mth('MULTIPLY', mth('SUBTRACT', sep.outputs["X"], sep.outputs["Y"]), k)), 0.5)
            d = mth('SQRT', mth('ADD', mth('MULTIPLY', fu, fu), mth('MULTIPLY', fv, fv)))
            bl = ng.nodes.new("CompositorNodeBlur")
            try:
                bl.inputs["Size"].default_value = (7.0 * PX, 7.0 * PX)
            except Exception:
                bl.inputs["Size"].default_value = (7.0 * PX, 7.0 * PX, 0.0)
            ng.links.new(rl.outputs["shade"], bl.inputs["Image"])
            sm = mth('MULTIPLY', bl.outputs["Image"], 1.0, clamp=True)
            r = mth('MULTIPLY', mth('POWER', sm, 1.6), 0.29)       # the dot's radius in cells: 0 at a shadow's edge, 0.29 deep inside
            dot = mth('DIVIDE', mth('SUBTRACT', r, d), 0.07, clamp=True)
            nearby = mth('SUBTRACT', 1.0, mth('DIVIDE', mth('SUBTRACT', rel, 2.2), 2.6, clamp=True), clamp=True)
            img = mixc(img, (0.56, 0.48, 0.80, 1), mth('MULTIPLY', mth('MULTIPLY', dot, nearby), dots), 'MULTIPLY')
        except Exception as e:
            print("DOTS skipped:", e)
    if bloom:
        try:
            gl = ng.nodes.new("CompositorNodeGlare")
            gl.inputs["Type"].default_value = 'Bloom'
            gl.inputs["Threshold"].default_value = 1.05
            gl.inputs["Strength"].default_value = bloom
            gl.inputs["Size"].default_value = 0.55
            ng.links.new(img, gl.inputs["Image"])
            img = gl.outputs["Image"]
        except Exception as e:
            print("BLOOM skipped:", e)
    if fringe:
        try:
            ld = ng.nodes.new("CompositorNodeLensdist")
            ld.inputs["Distortion"].default_value = 0.0
            ld.inputs["Dispersion"].default_value = fringe
            ng.links.new(img, ld.inputs["Image"])
            sepn = ng.nodes.new("ShaderNodeSeparateXYZ")
            ng.links.new(co.outputs["Normalized"], sepn.inputs[0])
            ex = mth('MULTIPLY', mth('ABSOLUTE', mth('SUBTRACT', sepn.outputs["X"], 0.5)), 2.0)
            ey = mth('MULTIPLY', mth('ABSOLUTE', mth('SUBTRACT', sepn.outputs["Y"], 0.5)), 2.0)
            edge = ng.nodes.new("ShaderNodeMapRange")
            edge.interpolation_type = 'SMOOTHSTEP'
            edge.inputs["From Min"].default_value, edge.inputs["From Max"].default_value = 0.72, 1.0
            ng.links.new(mth('MAXIMUM', ex, ey), edge.inputs["Value"])
            img = mixc(img, ld.outputs["Image"], edge.outputs["Result"])
        except Exception as e:
            print("FRINGE skipped:", e)
    # the impact frame: three flat tones by how light a thing is (deep indigo, hot orange, pale gold-white)
    fl = ng.nodes.new("ShaderNodeValue")
    fl.outputs[0].default_value = 0.0
    try:
        try:
            bw = ng.nodes.new("ShaderNodeRGBToBW")
            ng.links.new(img, bw.inputs[0])
            lum = bw.outputs[0]
        except Exception:
            sc_ = ng.nodes.new("CompositorNodeSeparateColor")
            ng.links.new(img, sc_.inputs[0])
            lum = mth('ADD', mth('ADD', mth('MULTIPLY', sc_.outputs[0], 0.2126), mth('MULTIPLY', sc_.outputs[1], 0.7152)), mth('MULTIPLY', sc_.outputs[2], 0.0722))
        ramp = ng.nodes.new("ShaderNodeValToRGB")
        cr_ = ramp.color_ramp
        cr_.interpolation = 'CONSTANT'
        cr_.elements[0].position, cr_.elements[0].color = 0.0, (0.012, 0.006, 0.075, 1)
        cr_.elements[1].position, cr_.elements[1].color = 0.13, (1.0, 0.30, 0.02, 1)
        e = cr_.elements.new(0.50)
        e.color = (1.0, 0.94, 0.70, 1)
        ng.links.new(lum, ramp.inputs[0])
        img = mixc(img, ramp.outputs["Color"], fl.outputs[0])
        S["flash_sock"] = fl.outputs[0]
    except Exception as e:
        print("FLASH skipped:", e)
    if grain:
        try:
            nz = ng.nodes.new("ShaderNodeTexNoise")
            nz.inputs["Scale"].default_value = 260.0
            nz.inputs["Detail"].default_value = 3.0
            ng.links.new(co.outputs["Uniform"], nz.inputs["Vector"])
            big = ng.nodes.new("ShaderNodeTexNoise")
            big.inputs["Scale"].default_value = 9.0
            ng.links.new(co.outputs["Uniform"], big.inputs["Vector"])
            mrg = ng.nodes.new("ShaderNodeMapRange")
            mrg.inputs["From Min"].default_value, mrg.inputs["From Max"].default_value = 0.2, 1.15
            mrg.inputs["To Min"].default_value, mrg.inputs["To Max"].default_value = 1.0 - grain, 1.0 + grain
            ng.links.new(mth('ADD', nz.outputs[0], mth('MULTIPLY', big.outputs[0], 0.35)), mrg.inputs["Value"])
            img = mixc(img, mrg.outputs["Result"], 1.0, 'MULTIPLY')
        except Exception as e:
            print("GRAIN skipped:", e)
    ng.links.new(img, out.inputs[0])
    sc.compositing_node_group = ng
    try:
        sc.use_nodes = True
    except Exception:
        pass
    S["focus_sock"] = foc.outputs[0]
    return ng


def _folk_material(key):
    """base.py's flame-folk body with a warmer heart: the inner flame is golden amber and the core a deep cream, both
    smaller than Sol's, so in plum shade a citizen still reads orange (the pale v2 core went pinkish there)."""
    name = "M3_folk3_" + key
    m = bpy.data.materials.get(name)
    if m:
        return m
    rgb = C[key]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs[0])
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 5.0
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])

    def mth(op, a, c=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for k, v in enumerate((a, c)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[k].default_value = v
            else:
                nt.links.new(v, n.inputs[k])
        return n.outputs[0]

    def layer(rx, rz, cz):
        dx = mth('DIVIDE', sep.outputs["X"], rx)
        dz = mth('DIVIDE', mth('SUBTRACT', sep.outputs["Z"], cz), rz)
        d = mth('ADD', mth('SQRT', mth('ADD', mth('MULTIPLY', dx, dx), mth('MULTIPLY', dz, dz))), mth('MULTIPLY', mth('SUBTRACT', nz.outputs["Fac"], 0.5), 0.22))
        front = mth('DIVIDE', mth('SUBTRACT', 0.06, sep.outputs["Y"]), 0.10, clamp=True)
        return mth('MULTIPLY', mth('DIVIDE', mth('SUBTRACT', 1.0, d), 0.08, clamp=True), front)
    mid = nt.nodes.new("ShaderNodeMix")
    mid.data_type = 'RGBA'
    mid.inputs["A"].default_value = _lin(rgb)
    mid.inputs["B"].default_value = _lin((min(rgb[0] * 0.45 + 0.58, 1.0), rgb[1] * 0.5 + 0.40, rgb[2] * 0.5 + 0.14))
    nt.links.new(layer(0.28, 0.37, 0.35), mid.inputs["Factor"])
    core = nt.nodes.new("ShaderNodeMix")
    core.data_type = 'RGBA'
    core.inputs["B"].default_value = _lin((1.0, 0.89, 0.64))
    nt.links.new(layer(0.17, 0.21, 0.26), core.inputs["Factor"])
    nt.links.new(mid.outputs["Result"], core.inputs["A"])
    nt.links.new(core.outputs["Result"], b.inputs["Base Color"])
    _toon(m, shadow=(0.62, 0.50, 0.80), mid=(0.86, 0.78, 0.90), lit=(1.0, 0.97, 0.92), rim=(1.0, 0.76, 0.46), brush=0.14, brush_scale=9.0)
    return m


# ================================================================ the townsfolk: the real Sol model
def _hand(sol, arm):
    """An empty at the tip of that arm (just inside it), riding the arm. Build the Sol at yaw 0 first."""
    armmesh = [c for c in sol[arm].children if c.type == 'MESH'][0]
    hand = bpy.data.objects.new("RIG_hand3", None)
    S["sc"].collection.objects.link(hand)
    hand.parent = armmesh
    bpy.context.view_layer.update()
    rootx = sol["root"].matrix_world.translation.x
    vs = [v.co.copy() for v in armmesh.data.vertices]
    tip = max(vs, key=lambda c: abs((armmesh.matrix_world @ c).x - rootx))
    mid = sum(vs, vs[0] * 0) / len(vs)
    hand.location = mid + (tip - mid) * 0.86
    return hand


def build_folk3(name, loc, yaw=0.0, size=0.85, wear=None, tint=(0.5, 0.85, 0.92)):
    """A citizen: the approved Sol model (his body, face art, eye rig, arms and feet), smaller or larger, his felt a
    shade softer, carrying a satchel or a coffee cup in the hand on screen right. Returns the dict pose_folk() takes.
    No scarves: on Sol's shape a scarf sits either across the face or round the flame like a headband."""
    global FOLK_TINT
    FOLK_TINT = tint
    try:
        sol = build_sol2(loc, 0)
    finally:
        FOLK_TINT = None
    no_mark_shadows(sol)
    hand = _hand(sol, "arm_r")
    sol["root"].scale = (size, size, size)
    if wear:
        pr = empty("RIG_folk3_prop_" + name, loc)
        pr.scale = (size, size, size)
        pr.constraints.new('COPY_LOCATION').target = hand         # it hangs from the hand and stays upright
        if wear == "bag":
            box("FOLK3_bag_" + name, "bag", (0, 0, -0.135), (0.16, 0.085, 0.135), parent=pr)
            box("FOLK3_bag_flap_" + name, "bag", (0, -0.046, -0.105), (0.165, 0.012, 0.07), parent=pr)
            torus("FOLK3_bag_handle_" + name, "bag", (0, 0, -0.045), 0.045, 0.011, parent=pr, rot=(D(90), 0, 0))
        else:
            cone("FOLK3_cup_" + name, (0.74, 0.52, 0.32), (0, -0.02, -0.035), 0.032, 0.042, 0.085, parent=pr)      # a brown paper cup
            cone("FOLK3_cup_lid_" + name, "cup", (0, -0.02, 0.05), 0.045, 0.040, 0.014, parent=pr)
    return {"sol": sol, "root": sol["root"], "size": size, "home": tuple(loc), "yaw": yaw, "wear": wear,
            "ph": sum(ord(c) for c in name) % 7}


def pose_folk(fk, t, loc=None, yaw=None, bob=0.0, lean=0.0, blink_at_=(), f=None, expr="normal", look=(0.0, 0.0)):
    """Place a citizen for time t (replaces base.py's for the Sol-model citizens; same call). bob: 0..1 walking bounce
    with a waddle of the feet. lean: degrees toward +x. f: the frame, so the flame tips can flicker."""
    sol, s, ph = fk["sol"], fk["size"], fk["ph"]
    w = math.sin(TAU * 2.1 * t + ph)
    step = math.sin(TAU * 1.05 * t + ph)
    x, y, z = loc if loc is not None else fk["home"]
    carry = (10 + 4 * bob * w, 28) if fk["wear"] == "cup" else (-32 + 3 * bob * w, 8)
    pose_sol(sol, yaw=fk["yaw"] if yaw is None else yaw, lean=lean + 3.0 * bob * step, pitch=2.0,
             squash=-0.05 * bob * w + 0.012 * math.sin(TAU * 0.45 * t + ph), arm_l=(-40 + 14 * bob * step, 0), arm_r=carry,
             loc=(x, y, z + 0.03 * s * bob * max(w, 0.0)))
    for key, nm, sg in (("leg_l", "SOL_leg_L", 1), ("leg_r", "SOL_leg_R", -1)):
        b = sol[nm]
        sol[key].location = (b[0], b[1] - 0.045 * bob * sg * step, b[2] + 0.03 * bob * max(sg * step, 0.0))
    bl = max((blink_at(t, (b,)) for b in blink_at_), default=0.0) if expr == "normal" else 0.0
    pose_eyes(sol["eyes"], expr, blink=bl, look=look, t=t)
    if f is not None:
        set_shape(sol["tips"]["tip_side"], 0.30 * math.sin(TAU * 0.9 * t + ph) + 0.14 * math.sin(TAU * 2.3 * t + 2 * ph), f)
        set_shape(sol["tips"]["tip_fwd"], 0.18 * math.sin(TAU * 0.7 * t + ph + 2.0), f)


# ================================================================ light, drawn: golden rays for the explanation shots
RAY_COLS = ((1.0, 0.80, 0.20), (0.96, 0.60, 0.16), (0.64, 0.42, 0.20), (1.0, 0.94, 0.66), (1.0, 0.47, 0.13))     # gold, amber, bronze, pale, orange
RAY_GLOW = (2.6, 1.7, 1.1, 2.0, 2.0)
RAY_K = 13


def _ray_material(i):
    name = f"M3_ray3_{i}"
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = _lin(RAY_COLS[i])
    em.inputs["Strength"].default_value = RAY_GLOW[i]
    nt.links.new(em.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    return m


def ray(pts, t0, speed=1.0, w=0.012, tone=0, stay=True, t_out=None, head=True, trail=0.25):
    """One ray of light for build_rays(): it runs along the path `pts` from time t0. speed: metres a second, or one
    value per leg (light is slower inside ice and water). stay: the line stays drawn behind the head (an arrow that
    grows); otherwise only a pulse `trail` seconds long travels (a bright bead ON the ray). t_out: when it fades away."""
    pts = [Vector(p) for p in pts]
    legs = [(b - a).length for a, b in zip(pts, pts[1:])]
    sp = list(speed) if isinstance(speed, (list, tuple)) else [speed] * len(legs)
    return {"pts": pts, "legs": legs, "sp": sp, "t0": t0, "w": w, "tone": tone, "stay": stay, "t_out": t_out, "head": head,
            "trail": trail, "L": sum(legs), "T": sum(l / v for l, v in zip(legs, sp))}


def chain(pts, t0, speed, widths, tones, t_out=None):
    """A ray that changes at every bounce (dimmer, thinner): one ray per leg, each starting as the one before arrives.
    Only the last leg carries an arrowhead. Returns the rays and the time the last one arrives."""
    out, t = [], t0
    n = len(pts) - 1
    for i in range(n):
        v = speed[i] if isinstance(speed, (list, tuple)) else speed
        r = ray([pts[i], pts[i + 1]], t, v, widths[min(i, len(widths) - 1)], tones[min(i, len(tones) - 1)], True, t_out, head=(i == n - 1))
        out.append(r)
        t += r["T"]
    return out, t


def build_rays(specs, name="FX_rays3", front=1.0):
    """All the rays of a shot as ONE mesh of flat glowing ribbons with arrowheads, always turned to the lens.
    rays() shapes it for each frame. front < 1 draws them that fraction of the way from the lens to where they really
    are, shrunk to match: the picture is the same, but nothing in the scene can hide them or cut into them (use it in
    the close-ups without depth of field; audit of film v2: arrowheads flickered where they dipped into the ice chips,
    and rays vanished behind the wet yarn)."""
    K = RAY_K
    verts, faces, mis = [], [], []
    for r in specs:
        b = len(verts)
        verts += [(0, 0, -50)] * ((K + 1) * 2 + 3)
        for k in range(K):
            faces.append((b + 2 * k, b + 2 * k + 1, b + 2 * k + 3, b + 2 * k + 2))
            mis.append(r["tone"])
        h = b + (K + 1) * 2
        faces.append((h, h + 1, h + 2))
        mis.append(r["tone"])
    o = raw_mesh(name, verts, faces, _ray_material(0), smooth=False)
    for i in range(1, len(RAY_COLS)):
        o.data.materials.append(_ray_material(i))
    for p, mi in zip(o.data.polygons, mis):
        p.material_index = mi
    o.visible_shadow = False
    o.shape_key_add(name="Basis")
    return {"o": o, "rays": specs, "front": front}


def _ray_dist(r, u):
    """How far along its path a ray's head is u seconds after it set off."""
    d = 0.0
    for l, v in zip(r["legs"], r["sp"]):
        if u <= 0:
            break
        tl = l / v
        d += l if u >= tl else v * u
        u -= tl
    return d


def _ray_at(r, d):
    for a, b, l in zip(r["pts"], r["pts"][1:], r["legs"]):
        if d <= l or b is r["pts"][-1]:
            k = min(max(d / l, 0.0), 1.0) if l > 1e-9 else 0.0
            return a.lerp(b, k), (b - a).normalized()
        d -= l
    return r["pts"][-1], (r["pts"][-1] - r["pts"][-2]).normalized()


def _ray_samples(r, dt, dh):
    """The points a ribbon is drawn through, from its tail (dt along the path) to its head (dh): the two ends and every
    corner of the path between them, each corner TWICE (once square to the leg that arrives, once to the leg that
    leaves). The ribbon keeps its corners exactly where the path has them, whatever the head is doing. (Film v2 took
    evenly spaced points, which slid along as the head moved: the bends inside the ice wobbled until the head stopped.)"""
    out = []
    acc = 0.0
    n = len(r["legs"])
    for i, (a, b, l) in enumerate(zip(r["pts"], r["pts"][1:], r["legs"])):
        lo, hi = acc, acc + l
        acc = hi
        if hi <= dt + 1e-9 or lo >= dh - 1e-9 or l < 1e-9:
            continue
        T = (b - a) / l
        s0, s1 = max(dt, lo), min(dh, hi)
        out.append((a + T * (s0 - lo), T, s0))
        out.append((a + T * (s1 - lo), T, s1))
    return out


def rays(R, t, f, cam):
    K = RAY_K
    cam = Vector(cam)
    front = R.get("front", 1.0)
    n = len(R["rays"])
    per = (K + 1) * 2 + 3
    co = np.full((n * per, 3), (0.0, 0.0, -50.0))
    seen = False

    def put(i, P):
        co[i] = cam + (P - cam) * front if front != 1.0 else P

    for i, r in enumerate(R["rays"]):
        u = t - r["t0"]
        if u <= 0 or (r["t_out"] is not None and t >= r["t_out"]):
            continue
        dh = min(_ray_dist(r, u), r["L"])
        dt = 0.0 if r["stay"] else min(_ray_dist(r, u - r["trail"]), r["L"])
        if dh - dt < 1e-5:
            continue
        sm = _ray_samples(r, dt, dh)
        if not sm:
            continue
        seen = True
        w = r["w"] * (min((r["t_out"] - t) / 0.25, 1.0) if r["t_out"] is not None else 1.0) * min(u / 0.10, 1.0)
        sm = (sm + [sm[-1]] * (K + 1))[:K + 1]
        for k, (P, T, d) in enumerate(sm):
            B = (P - cam).cross(T)
            B = B.normalized() if B.length > 1e-9 else Vector((0, 0, 1))
            fr = (d - dt) / max(dh - dt, 1e-9)
            if r["stay"]:
                wk = w * (0.55 + 0.45 * fr) / 2                    # a little thinner at its tail
            else:
                wk = w * (0.30 + 0.70 * math.sin(math.pi * fr)) / 2  # a bead: fat in the middle, so it points neither way
                P = P + (cam - P).normalized() * (0.6 * r["w"])    # just in front of the ray it runs along (no two faces in one plane)
            put(i * per + 2 * k, P + B * wk)
            put(i * per + 2 * k + 1, P - B * wk)
        if r["head"]:
            P, T = _ray_at(r, dh)
            B = (P - cam).cross(T)
            B = B.normalized() if B.length > 1e-9 else Vector((0, 0, 1))
            h = i * per + (K + 1) * 2
            put(h, P + B * (1.5 * w)); put(h + 1, P - B * (1.5 * w)); put(h + 2, P + T * (3.2 * w))
    if seen:
        _write_shape(R["o"], f, co)


# ================================================================ the table: clear ice, and a crate to stand on
def clear_ice(o):
    """The block of ice, CLEAR: you see straight through its middle, and only its edges catch the light. (rig.py's ice
    went solid white under the low sun, which contradicts the Narrator: "a block of ice is clear".)"""
    m = bpy.data.materials.get("M3_ice3")
    if m is None:
        m = bpy.data.materials.new("M3_ice3")
        m.use_nodes = True
        nt = m.node_tree
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.35
        pw = nt.nodes.new("ShaderNodeMath")
        pw.operation = 'POWER'
        pw.inputs[1].default_value = 1.7
        gn = nt.nodes.new("ShaderNodeNewGeometry")                # the faces' TRUE normals: the cube is shaded smooth, and its blended
        nt.links.new(gn.outputs["True Normal"], lw.inputs["Normal"])   # normals laid a milky veil over the whole front face (his eye went grey behind it)
        nt.links.new(lw.outputs["Facing"], pw.inputs[0])
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = 0.035, 0.92      # 0.10 greyed his navy eye behind the block (audit of film v2)
        nt.links.new(pw.outputs[0], mr.inputs["Value"])
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = _lin((0.80, 0.93, 1.0))
        em.inputs["Strength"].default_value = 1.15
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mx = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(mr.outputs["Result"], mx.inputs[0])
        nt.links.new(tr.outputs[0], mx.inputs[1])
        nt.links.new(em.outputs[0], mx.inputs[2])
        nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
        m.surface_render_method = 'BLENDED'
    o.data.materials.clear()
    o.data.materials.append(m)
    o.visible_shadow = False
    if not any(md.type == 'BEVEL' for md in o.modifiers):         # narrow bevelled edges: they are what catches the light now
        bv = o.modifiers.new("bevel", 'BEVEL')
        bv.width, bv.segments = 0.055 * max(o.dimensions) / 1.2, 2
    return o


CRATE_H = 0.20


def dress_table():
    """Call after stage(): the block on the tray becomes clear ice, and a low wooden crate stands behind the table (Sol
    steps up on it to look through the block: his eyes are lower than the table top)."""
    for o in S["sc"].objects:
        if o.name.split(".")[0] == "PRP_ice_block":
            clear_ice(o)
    c = box("PRP_crate3", "wood", (TABLE[0] + 0.02, TABLE[1] + 0.62, CRATE_H / 2), (0.52, 0.40, CRATE_H))
    for i in (-1, 1):
        box(f"PRP_crate3_slat{i}", "box_w", (TABLE[0] + 0.02, TABLE[1] + 0.62 - 0.203, CRATE_H / 2 + i * 0.055), (0.53, 0.012, 0.05))
    return c


def no_mark_shadows(sol):
    """Sol's emotion marks (stars, bulb, flowers ...) float beside him and must not shade him: a star's shadow on his
    body read as a blemish in the film's audit."""
    for objs in sol["eyes"]["marks"].values():
        for o in objs:
            o.visible_shadow = False
            for c in o.children_recursive:
                c.visible_shadow = False
