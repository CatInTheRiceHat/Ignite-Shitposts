"""The 3D street corner, Sol and the shirt he holds, for the 3D version of the wet-shirt film (2026-11-28).
exec()'d after rig.py and before clips.py.

Layout (metres; Sol is 1.0 tall). A sunny street corner just after rain. The road runs across the foreground (along X,
y < KERB); the brick sidewalk is behind it, and the corner shop's front is at y = SHOP. A side street runs away from
the camera on the right (x > 4.6). Sol stands on the sidewalk near the kerb and faces the road (-Y) at yaw 0.

Elaine's notes of 2026-11-28 that this file answers:
  "lets do like 3d the texture depends on what we're seeing"  -> SURF: every palette key has a real surface.
  "sol we can make him like a plastic sort of texture"        -> rig.py build_sol.
  "have sol hold the shirt at his side instead of him wearing it" -> build_shirt: a small gray tee on a hanger, held
       in the arm on screen right. Sol wears nothing.
  "flags are floating"  -> the awning now slopes DOWN from the wall and its valance hangs from its front edge; the
       string of flags is tied to the lamp posts and every flag's top edge lies on the string.
"""
import random
import numpy as np

TAU = 2 * math.pi
C.update({
    "sky": (0.60, 0.84, 0.98), "brick": (0.84, 0.50, 0.38), "brick_d": (0.74, 0.45, 0.34), "kerb": (0.90, 0.88, 0.82),
    "road": (0.47, 0.45, 0.47), "road_l": (0.42, 0.46, 0.55), "puddle": (0.62, 0.80, 0.95), "shop": (0.99, 0.93, 0.74),
    "shop_d": (0.96, 0.82, 0.52), "trim": (0.99, 0.98, 0.93), "glass": (0.70, 0.88, 0.94), "red": (0.90, 0.30, 0.28),
    "cream": (0.99, 0.96, 0.86), "door": (0.30, 0.56, 0.52), "lamp": (0.20, 0.42, 0.34), "lamp_l": (0.99, 0.93, 0.66),
    "hydrant": (0.90, 0.24, 0.22), "terra": (0.85, 0.48, 0.32), "marigold": (0.99, 0.72, 0.14), "leaf": (0.36, 0.62, 0.36),
    "pink": (0.98, 0.70, 0.78), "lilac": (0.76, 0.70, 0.94), "mint": (0.64, 0.88, 0.76), "butter": (0.99, 0.88, 0.50),
    "far": (0.76, 0.84, 0.94), "far2": (0.98, 0.80, 0.74), "tree": (0.36, 0.62, 0.40), "trunk": (0.55, 0.38, 0.26),
    "teal": (0.17, 0.60, 0.66), "tyre": (0.16, 0.18, 0.24), "hub": (0.80, 0.84, 0.88), "window": (0.20, 0.30, 0.42),
    "yellow": (0.99, 0.82, 0.30), "flagteal": (0.25, 0.70, 0.68),
    "shirt": (0.64, 0.645, 0.66), "wet": (0.33, 0.34, 0.37), "drop": (0.46, 0.72, 0.97),
    "fiber": (0.66, 0.68, 0.73), "fiber_d": (0.54, 0.56, 0.62), "fiber_e": (0.60, 0.62, 0.68), "water": (0.62, 0.84, 0.97),
})
C.update({"glow": (1.0, 0.78, 0.42), "paint": (0.93, 0.90, 0.80), "leaf_a": (0.90, 0.55, 0.16), "leaf_b": (0.78, 0.36, 0.16),
          "leaf_c": (0.62, 0.60, 0.22), "board": (0.20, 0.27, 0.26), "chalk": (0.93, 0.92, 0.86), "spray": (0.82, 0.93, 1.0),
          "smear": (0.62, 0.88, 0.90), "contact": (0.30, 0.20, 0.42), "haze": (0.99, 0.84, 0.70)})
C.update({"wood": (0.74, 0.52, 0.32), "tray": (0.36, 0.62, 0.90), "rope": (0.62, 0.50, 0.36), "hanger": (0.80, 0.62, 0.40), "cloud": (1.0, 1.0, 1.0), "sill": (0.93, 0.90, 0.84),
          "ice": (0.80, 0.92, 0.98), "snow": (0.97, 0.98, 1.0)})

# What each thing is made of (rig.py mat() reads this).
HAZE = ((0.99, 0.84, 0.70), 0.38)       # far house fronts sink into warm evening air, so the shop and Sol come forward
SURF.update({
    # painted set (guidelines 4; ../lineless-brief.md 2: no flat fills): gouache dabs, a slow gradient with height,
    # wear along the foot of walls and the kerb, a drawn pattern where there is one
    "brick": {"kind": "gouache", "pattern": True, "brick": (0.46, 0.23), "joint": 0.014, "dab": 0.22, "dab_scale": 0.9},
    "road": {"kind": "gouache", "dab": 0.26, "dab_scale": 0.6, "streak": (9.0, 1.2, 9.0)},
    "kerb": {"kind": "gouache", "pattern": True, "brick": (1.1, 3.0), "joint": 0.012, "dab": 0.20, "dab_scale": 2.5,
             "mortar_mul": (0.72, 0.68, 0.74, 1), "wear": (-0.16, 0.22)},
    "sill": {"kind": "gouache", "dab": 0.14, "dab_scale": 3.0},
    "shop": {"kind": "gouache", "dab": 0.16, "dab_scale": 0.7, "streak": (3.0, 3.0, 1.0), "grad": (0.0, 8.0, 0.10), "wear": (0.0, 0.9)},
    "shop_d": {"kind": "gouache", "dab": 0.16, "dab_scale": 0.8, "streak": (3.0, 3.0, 1.0), "wear": (0.0, 0.7)},
    "far": {"kind": "gouache", "dab": 0.16, "dab_scale": 0.5, "grad": (0.0, 9.0, 0.10), "toon": {"haze": HAZE}},
    "far2": {"kind": "gouache", "dab": 0.16, "dab_scale": 0.5, "grad": (0.0, 9.0, 0.10), "toon": {"haze": HAZE}},
    "wood": {"kind": "gouache", "dab": 0.20, "dab_scale": 3.0, "streak": (30.0, 30.0, 3.0)},
    "hanger": {"kind": "gouache", "dab": 0.12, "dab_scale": 6.0},
    "red": {"kind": "gouache", "dab": 0.14, "dab_scale": 2.0}, "cream": {"kind": "gouache", "dab": 0.10, "dab_scale": 2.0},
    "trim": {"kind": "gouache", "dab": 0.08, "dab_scale": 2.0},
    "door": {"kind": "gouache", "dab": 0.20, "dab_scale": 1.4, "streak": (9.0, 9.0, 1.5), "grad": (0.6, 2.8, 0.12), "wear": (0.55, 0.5)},
    "terra": {"kind": "gouache", "dab": 0.18, "dab_scale": 3.0}, "leaf": {"kind": "gouache", "dab": 0.22, "dab_scale": 5.0},
    "tree": {"kind": "gouache", "dab": 0.26, "dab_scale": 1.2}, "trunk": {"kind": "gouache", "dab": 0.20, "dab_scale": 2.0},
    "marigold": {"kind": "gouache", "dab": 0.14, "dab_scale": 6.0}, "lamp": {"kind": "gouache", "dab": 0.14, "dab_scale": 3.0},
    "hydrant": {"kind": "gouache", "dab": 0.16, "dab_scale": 4.0},
    "teal": {"kind": "gouache", "dab": 0.18, "dab_scale": 1.5, "grad": (-0.1, 1.4, 0.16)},
    "tyre": {"kind": "gouache", "dab": 0.12}, "hub": {"kind": "gouache", "dab": 0.08}, "tray": {"kind": "gouache", "dab": 0.12, "dab_scale": 5.0},
    "snow": {"kind": "gouache", "dab": 0.05, "dab_scale": 8.0, "toon": {"shadow": (0.74, 0.80, 0.98), "mid": (0.90, 0.93, 1.0)}},
    "cloud": {"kind": "gouache", "dab": 0.04, "dab_scale": 0.2, "toon": {"shadow": (0.92, 0.84, 0.92), "mid": (0.98, 0.94, 0.96), "crevice": 0.0}},
    "leaf_a": {"kind": "gouache", "dab": 0.15, "dab_scale": 20.0}, "leaf_b": {"kind": "gouache", "dab": 0.15, "dab_scale": 20.0},
    "leaf_c": {"kind": "gouache", "dab": 0.15, "dab_scale": 20.0},
    "board": {"kind": "gouache", "dab": 0.20, "dab_scale": 5.0}, "chalk": {"kind": "flat", "alpha": 0.80, "worn": True, "worn_scale": (40.0, 40.0, 40.0)},
    "butter": {"kind": "gouache", "dab": 0.08}, "lamp_l": {"kind": "glow", "strength": 1.1},
    # windows: a warm room behind the glass
    "glass": {"kind": "glow"}, "glass_side": {"kind": "glow", "across": "y", "strength": 1.0}, "window": {"kind": "gouache", "dab": 0.12},
    # flat painted shapes: old road paint, the splash, the car's speed smears, soft contact shadows
    "paint": {"kind": "flat", "alpha": 0.55, "worn": True},
    "spray": {"kind": "flat", "alpha": 0.92}, "smear": {"kind": "flat", "alpha": 0.38, "worn": True, "worn_scale": (0.6, 30.0, 30.0)},
    # standing water keeps its shine: a puddle should look wet
    "puddle": {"kind": "water", "under": (0.42, 0.52, 0.68)}, "drop": {"kind": "drop"},
    "fiber": {"kind": "yarn"}, "fiber_d": {"kind": "yarn"}, "fiber_e": {"kind": "yarn"}, "water": {"kind": "clearwater"},
    "ice": {"kind": "ice"},
})
C["glass_side"] = C["glow"]

# ---- fixed places
KERB = -2.20                        # the sidewalk's edge; the road is beyond it (y < KERB)
SHOP = 3.20                         # the shop front
ROAD_Z = -0.12
SOL = (0.0, -1.35, 0.0)             # Sol's spot on the sidewalk
PUD = (0.45, -2.95)                 # the kerb puddle the car hits
LANE = -3.55                        # the car's centre line
ARM_HOLD = (46, 52)                 # how Sol holds the hanger: arm on screen right raised 35 degrees, a little forward


def cr(pts, u):
    """A point on the smooth (Catmull-Rom) path through pts; u runs 0..1 along the whole path."""
    n = len(pts) - 1
    x = min(max(u, 0.0), 1.0) * n
    i = min(int(x), n - 1)
    k = x - i
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n)]
    return tuple(0.5 * (2 * b + (c - a) * k + (2 * a - 5 * b + 4 * c - d) * k * k + (3 * b - a - 3 * c + d) * k ** 3)
                 for a, b, c, d in zip(p0, p1, p2, p3))


def build_cam(lens=24, fstop=1.8):
    """A camera that looks at a target and can also roll. Returns put(position, target, roll in degrees)."""
    cd = bpy.data.cameras.new("CAM")
    cd.lens = lens
    rig, tgt = empty("RIG_cam"), empty("RIG_cam_target")
    c = rig.constraints.new('TRACK_TO')
    c.target, c.track_axis, c.up_axis = tgt, 'TRACK_NEGATIVE_Z', 'UP_Y'
    cam = link(bpy.data.objects.new("CAM", cd), rig)
    S["sc"].camera = cam
    track(rig, "location")
    track(tgt, "location")
    track(cam, "rotation_euler")
    S["cam"] = [rig, tgt, cam]                                    # animate() keeps these moving on every frame
    # no outlines anywhere (Elaine 2026-11-28, ../lineless-brief.md): nothing is inked
    if S.get("focus") is None:
        S["focus"] = empty("RIG_focus", SOL)
    if fstop:                                                     # the lens is focused on S["focus"]; what is far behind goes soft
        cd.dof.use_dof, cd.dof.focus_object, cd.dof.aperture_fstop = True, S["focus"], fstop

    def put(p, tg, roll=0.0):
        rig.location, tgt.location, cam.rotation_euler = p, tg, (0, 0, D(roll))
    return put


def rod(name, key, p, q, r, parent=None):
    """A round bar from point p to point q."""
    L = math.dist(p, q)
    ang = math.atan2(q[2] - p[2], math.hypot(q[0] - p[0], q[1] - p[1]))
    yaw = math.atan2(q[1] - p[1], q[0] - p[0])
    return cone(name, key, p, r, r, L, rot=(0, D(90) - ang, yaw), parent=parent)


def tri(name, key, a, b, c, parent=None):
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in (a, b, c)])
    return mesh_obj(name, bm, key, parent=parent, smooth=False)


# ================================================================ Sol, and the shirt he holds
def _skin(src, name, key, pred, off):
    """A second skin (used for the ink line round his body): the faces of mesh object `src` whose centres satisfy pred(x, y, z) (in src's own
    coordinates), copied and pushed out along the surface by `off`. It hangs off the same parent with the same
    transform, so it leans, squashes and swings exactly as the surface under it does."""
    me = src.data
    n = len(me.vertices)
    co = np.empty(n * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(n, 3)
    no = np.empty(n * 3)
    me.vertices.foreach_get("normal", no)
    no = no.reshape(n, 3)
    # the body's stored normals point inward: push each vertex AWAY from the middle of the mesh, whichever way its normal faces
    mid = (co.min(0) + co.max(0)) / 2
    no = no * np.where(np.sum(no * (co - mid), axis=1) < 0, -1.0, 1.0)[:, None]
    m = len(me.polygons)
    cen = np.empty(m * 3)
    me.polygons.foreach_get("center", cen)
    cen = cen.reshape(m, 3)
    keep = np.nonzero(pred(cen[:, 0], cen[:, 1], cen[:, 2]))[0]
    remap, verts, faces = {}, [], []
    polys = me.polygons
    for pi in keep:
        f = []
        for vi in polys[pi].vertices:
            j = remap.get(vi)
            if j is None:
                j = remap[vi] = len(verts)
                verts.append(tuple(co[vi] + no[vi] * off))
            f.append(j)
        faces.append(f)
    me2 = bpy.data.meshes.new(name)
    me2.from_pydata(verts, [], faces)
    me2.update()
    for p in me2.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new(name, me2)
    me2.materials.append(mat(key))
    for coll in src.users_collection:
        coll.objects.link(o)
    o.parent = src.parent
    o.matrix_parent_inverse = src.matrix_parent_inverse.copy()
    o.matrix_basis = src.matrix_basis.copy()
    return o


def contact_shadow(name, follow, rx, ry, strength=0.55):
    """A soft plum pool of shade on the ground under something, darkest in the middle: it follows `follow` sideways and
    stays on the ground. Grounds Sol and the shirt without any line."""
    bm = bmesh.new()
    bmesh.ops.create_circle(bm, cap_ends=True, segments=40, radius=1.0)
    o = mesh_obj(name, bm, "contact", (0, 0, 0.006), (rx, ry, 1), smooth=False)
    m = bpy.data.materials.new("M3_" + name)
    m.use_nodes = True
    nt = m.node_tree
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = _lin(C["contact"])
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    ln = nt.nodes.new("ShaderNodeVectorMath")
    ln.operation = 'LENGTH'
    nt.links.new(tc.outputs["Object"], ln.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.interpolation_type = 'SMOOTHSTEP'
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.25, 1.0
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = strength, 0.0
    nt.links.new(ln.outputs["Value"], mr.inputs["Value"])
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(mr.outputs["Result"], mx.inputs[0])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    m.surface_render_method = 'BLENDED'
    o.data.materials[0] = m
    o.visible_shadow = False
    con = o.constraints.new('COPY_LOCATION')
    con.target, con.use_z = follow, False
    return o


def build_sol2(loc, yaw):
    """Sol with his legs and marks keyed. He wears nothing."""
    sol = build_sol(loc, yaw)
    for c in sol["root"].children:
        nm = c.name.split(".")[0]
        if nm in ("SOL_leg_L", "SOL_leg_R"):
            sol["leg_l" if nm.endswith("L") else "leg_r"] = c
            sol[nm] = tuple(c.location)
            track(c, "location")
    for objs in sol["eyes"]["marks"].values():
        for o in objs:
            track(o, "rotation_euler")
    for o in sol["root"].children_recursive:                      # to be outlined by make_ink(): body, arms, legs
        if o.type == 'MESH' and o.name.split(".")[0] in ("SOL_body", "SOL_arm_L", "SOL_arm_R", "SOL_leg_L", "SOL_leg_R"):
            S.setdefault("ink_objs", []).append(o)
    S["focus"] = sol["root"] if S.get("focus") is None else S["focus"]
    sol["contact"] = contact_shadow("FX_contact_sol", sol["root"], 0.46, 0.30)        # he stands ON the bricks
    return sol


# The tee, in its own coordinates: x across, z up, the grip of the hanger's hook at the origin, the cloth facing -Y.
TEE_TOP, TEE_LEN, TEE_BW, TEE_SL = -0.060, 0.315, 0.135, 0.208      # shoulder line, length, half body width, sleeve tip
PATCH_C, PATCH_R = (0.005, -0.215), (0.078, 0.100)                   # the wet patch: centre and radii on the tee


def _tee_edges(x):
    """Top and bottom of the tee at sideways position x (the outline of a T-shirt laid flat)."""
    ax = abs(x)
    if ax < 0.048:                                   # the neck: a shallow U
        top = TEE_TOP - 0.030 * math.sqrt(max(1 - (ax / 0.048) ** 2, 0.0))
    else:                                            # the shoulder slopes down to the sleeve's tip
        top = TEE_TOP - 0.050 * (ax - 0.048) / (TEE_SL - 0.048)
    hem = TEE_TOP - TEE_LEN
    if ax <= TEE_BW:
        bot = hem
    else:                                            # the underside of the sleeve, after a short steep armpit
        k = min((ax - TEE_BW) / 0.010, 1.0)
        arm = TEE_TOP - 0.100 - 0.030 * (ax - TEE_BW) / (TEE_SL - TEE_BW)
        bot = lerp(hem, arm, k * k * (3 - 2 * k))
    return top, bot


def _shirt_material():
    """Light-gray cotton jersey. One number, "wet" (0 dry .. 1 the whole patch), grows a darker, slightly shinier
    patch from PATCH_C: the same cloth, only less light coming back from it."""
    m = bpy.data.materials.new("M3_shirt")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    obj = tc.outputs["Object"]
    # painted cotton: soft uneven dabs, no photograph
    kn = nt.nodes.new("ShaderNodeTexNoise")
    kn.inputs["Scale"].default_value = 28.0
    kn.inputs["Detail"].default_value = 2.0
    nt.links.new(obj, kn.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.18
    bp.inputs["Distance"].default_value = 0.004
    nt.links.new(kn.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    # the patch: distance from its centre in the cloth's own plane, with a wobbly edge
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(obj, sep.inputs[0])

    def math_node(op, a, b_=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for i, v in enumerate((a, b_)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                nt.links.new(v, n.inputs[i])
        return n.outputs[0]
    dx = math_node('DIVIDE', math_node('SUBTRACT', sep.outputs["X"], PATCH_C[0]), PATCH_R[0])
    dz = math_node('DIVIDE', math_node('SUBTRACT', sep.outputs["Z"], PATCH_C[1]), PATCH_R[1])
    d = math_node('SQRT', math_node('ADD', math_node('MULTIPLY', dx, dx), math_node('MULTIPLY', dz, dz)))
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 17.0
    nz.inputs["Detail"].default_value = 2.0
    nt.links.new(obj, nz.inputs["Vector"])
    d = math_node('ADD', d, math_node('MULTIPLY', math_node('SUBTRACT', nz.outputs["Fac"], 0.5), 0.42))
    wet = nt.nodes.new("ShaderNodeValue")
    wet.name = wet.label = "wet"
    wet.outputs[0].default_value = 0.0
    radius = math_node('SUBTRACT', math_node('MULTIPLY', wet.outputs[0], 1.22), 0.40)        # -0.40 (none) .. 0.82
    mask = math_node('DIVIDE', math_node('SUBTRACT', radius, d), 0.10, clamp=True)            # 1 inside, soft edge
    # the dunk (last shot): everything below a wobbly line is wet. dunk 0 = none .. 1 = the bottom half
    dunk = nt.nodes.new("ShaderNodeValue")
    dunk.name = dunk.label = "dunk"
    dunk.outputs[0].default_value = 0.0
    hem = TEE_TOP - TEE_LEN
    line = math_node('ADD', math_node('MULTIPLY', dunk.outputs[0], 0.5 * TEE_LEN + 0.04), hem - 0.04)       # height of the tide line
    line = math_node('ADD', line, math_node('MULTIPLY', math_node('SUBTRACT', nz.outputs["Fac"], 0.5), 0.05))
    band = math_node('DIVIDE', math_node('SUBTRACT', line, sep.outputs["Z"]), 0.006, clamp=True)
    mask = math_node('MAXIMUM', mask, band)
    col = nt.nodes.new("ShaderNodeMix")
    col.data_type = 'RGBA'
    col.inputs["A"].default_value = _lin(C["shirt"])
    col.inputs["B"].default_value = _lin(C["wet"])
    nt.links.new(mask, col.inputs["Factor"])
    nt.links.new(col.outputs["Result"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.92
    rg = nt.nodes.new("ShaderNodeMapRange")
    rg.inputs["To Min"].default_value, rg.inputs["To Max"].default_value = 0.92, 0.50
    nt.links.new(mask, rg.inputs["Value"])
    nt.links.new(rg.outputs["Result"], b.inputs["Roughness"])
    b.inputs["Sheen Weight"].default_value = 0.4
    _toon(m, shadow=(0.70, 0.66, 0.86), mid=(0.88, 0.86, 0.95), brush=0.10, brush_scale=14.0)
    return m, wet.outputs[0], dunk.outputs[0]


def build_shirt(sol=None, loc=(0, 0, 1.0), arm="arm_r"):
    """The plain light-gray T-shirt on its little wooden hanger. With sol it hangs from the tip of that arm (the hook is
    in his hand) and stays upright however he moves; without sol it hangs at loc. Returns the dict pose_shirt() takes."""
    root = empty("RIG_shirt", loc)
    track(root, "rotation_euler", "location")
    if sol is not None:
        armmesh = [c for c in sol[arm].children if c.type == 'MESH'][0]
        hand = bpy.data.objects.new("RIG_shirt_hand", None)
        S["sc"].collection.objects.link(hand)
        hand.parent = armmesh
        bpy.context.view_layer.update()
        rootx = sol["root"].matrix_world.translation.x
        vs = [v.co.copy() for v in armmesh.data.vertices]
        tip = max(vs, key=lambda c: abs((armmesh.matrix_world @ c).x - rootx))       # the vertex farthest out to the side
        mid = sum(vs, vs[0] * 0) / len(vs)
        hand.location = mid + (tip - mid) * 0.86           # just inside the tip of the arm, in the arm's own coordinates
        con = root.constraints.new('COPY_LOCATION')
        con.target = hand
    # the cloth: one mapped grid, so the neck, shoulders and sleeves have smooth edges
    NX, NZ = 76, 44
    verts, faces = [], []
    for i in range(NX + 1):
        x = lerp(-TEE_SL, TEE_SL, i / NX)
        top, bot = _tee_edges(x)
        for j in range(NZ + 1):
            z = lerp(top, bot, j / NZ)
            depth = (TEE_TOP - z) / TEE_LEN                                    # 0 at the shoulders, 1 at the hem
            y = -0.012 - 0.017 * math.sin(34 * x + 0.6) * depth ** 1.2 - 0.008 * math.sin(71 * x + 2.0) * depth ** 2 \
                + 0.05 * x * x / (TEE_SL ** 2) * 0.35                          # soft hanging folds; the sides curl back a little
            verts.append((x, y, z))
    for i in range(NX):
        for j in range(NZ):
            a = i * (NZ + 1) + j
            faces.append((a, a + NZ + 1, a + NZ + 2, a + 1))
    me = bpy.data.meshes.new("PRP_shirt")
    me.from_pydata(verts, [], faces)
    me.update()
    for p in me.polygons:
        p.use_smooth = True
    o = bpy.data.objects.new("PRP_shirt", me)
    m, wet, dunk = _shirt_material()
    me.materials.append(m)
    link(o, root)
    sm = o.modifiers.new("thick", 'SOLIDIFY')
    sm.thickness, sm.offset = 0.012, 1.0
    contact_shadow("FX_contact_shirt", root, 0.20, 0.10, 0.40)
    keys = shape_keys(o, {
        # the hem swings sideways / toward the camera; the top stays on the hanger
        "side": lambda co: (0.10 * ((TEE_TOP - co.z) / TEE_LEN) ** 1.6, 0, 0),
        "front": lambda co: (0, -0.10 * ((TEE_TOP - co.z) / TEE_LEN) ** 1.6, 0),
    })
    # the hanger: a hook, a neck, two sloping arms inside the shoulders
    torus("PRP_hanger_hook", "hanger", (0, 0, -0.010), 0.020, 0.0065, parent=root, rot=(D(90), 0, 0))
    cone("PRP_hanger_neck", "hanger", (0, 0, -0.066), 0.0065, 0.0065, 0.040, parent=root)
    for s in (-1, 1):
        L = math.hypot(TEE_BW, 0.036)
        cone(f"PRP_hanger_arm{s}", "hanger", (0, 0, -0.058), 0.009, 0.009, L, parent=root,
             rot=(0, s * (D(90) + math.atan2(0.036, TEE_BW)), 0))
    return {"root": root, "mesh": o, "wet": wet, "dunk": dunk, "keys": keys}


def shirt_point(sh, x=None, z=None, y=-0.03):
    """Where a point of the hanging shirt is in the world right now (default: the middle of the wet patch)."""
    bpy.context.view_layer.update()
    from mathutils import Vector
    return tuple(sh["root"].matrix_world @ Vector((PATCH_C[0] if x is None else x, y, PATCH_C[1] if z is None else z)))


def pose_shirt(sh, f, wet=0.0, swing=0.0, toward=0.0, tilt=0.0, turn=0.0, loc=None, dunk=0.0):
    """wet: 0 dry .. 1 the full patch. dunk: 0 .. 1 the bottom half wet (the last shot). swing / toward: how far the hem swings sideways / toward the camera (-1..1).
    tilt: the whole shirt tips sideways on its hook (degrees); turn: it turns about the hook (degrees)."""
    if loc is not None:
        sh["root"].location = loc
    sh["root"].rotation_euler = (0, D(tilt), D(turn))
    set_shape(sh["keys"]["side"], swing, f)
    set_shape(sh["keys"]["front"], toward, f)
    sh["wet"].default_value = wet
    sh["wet"].keyframe_insert("default_value", frame=f)
    sh["dunk"].default_value = dunk
    sh["dunk"].keyframe_insert("default_value", frame=f)


def act(sol, t, f, timeline, look=(0.0, 0.0), blinks=(), marks=None, legs=((0, 0), (0, 0)), wet=0.0, **pose):
    """Eyes and marks from the emotion timeline (with its bounce), then the body pose with that bounce added.
    legs: (forward, up) in metres per leg, for a waddle. wet: 0 dry .. 1 dark wet blotches on the felt of his front."""
    for sock in sol["wet"]:
        sock.default_value = wet
        sock.keyframe_insert("default_value", frame=f)
    # he is a flame: the tips never stop moving, and he breathes (brief 3: never frozen). tip=(side, forward) adds to it
    tip = pose.pop("tip", (0.0, 0.0))
    flick = pose.pop("flicker", 1.0)
    set_shape(sol["tips"]["tip_side"], tip[0] + flick * (0.34 * math.sin(TAU * 0.9 * t) + 0.16 * math.sin(TAU * 2.3 * t + 1.0)), f)
    set_shape(sol["tips"]["tip_fwd"], tip[1] + flick * (0.20 * math.sin(TAU * 0.7 * t + 2.0) + 0.10 * math.sin(TAU * 1.9 * t)), f)
    pose["squash"] = pose.get("squash", 0.0) + 0.012 * math.sin(TAU * 0.42 * t)
    expr, sq, size, g = emotion_at(t, timeline)
    bl = blink_at(t, blinks) if EXPR[expr]["eyes"][0] in ("oval", "spark") else 0.0
    e = sol["eyes"]
    pose_eyes(e, expr, blink=bl, look=look, size=size, gloom=g, marks=marks, t=t)
    for socks in list(e["shade"].values()) + [e["red"]]:
        for sock in socks:
            sock.keyframe_insert("default_value", frame=f)
    pose["squash"] = pose.get("squash", 0.0) + sq
    pose_sol(sol, **pose)
    for key, nm, (fw, up) in (("leg_l", "SOL_leg_L", legs[0]), ("leg_r", "SOL_leg_R", legs[1])):
        b = sol[nm]
        sol[key].location = (b[0], b[1] - fw, b[2] + up)


# ================================================================ the street corner
def build_bunting(tag, a, b, sag, n, seed):
    """A string of blank cloth flags tied between two points. Every flag's top edge lies ON the string."""
    cols = ["red", "yellow", "flagteal"]
    pts = []
    for i in range(n * 2 + 1):
        u = i / (n * 2)
        pts.append((lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u) - sag * 4 * u * (1 - u)))
    for i in range(n * 2):
        p, q = pts[i], pts[i + 1]
        L = math.dist(p, q)
        ang = math.atan2(q[2] - p[2], math.hypot(q[0] - p[0], q[1] - p[1]))
        yaw = math.atan2(q[1] - p[1], q[0] - p[0])
        cone(f"PRP_bunt_line_{tag}{i}", "rope", p, 0.020, 0.020, L * 1.02, rot=(0, D(90) - ang, yaw))
    for i in range(n):
        p, q, m = pts[2 * i], pts[2 * i + 2], pts[2 * i + 1]
        A, B = lerp3(m, p, 0.80), lerp3(m, q, 0.80)          # both top corners are points of the string itself
        mid = lerp3(A, B, 0.5)
        tri(f"PRP_flag_{tag}{i}", cols[(i + seed) % 3], A, B, (mid[0], mid[1], mid[2] - 0.44))


def build_lamp(tag, loc):
    e = empty("RIG_lamp_" + tag, loc)
    cone("PRP_lamp_base_" + tag, "lamp", (0, 0, 0), 0.16, 0.10, 0.30, parent=e)
    cone("PRP_lamp_pole_" + tag, "lamp", (0, 0, 0.3), 0.055, 0.045, 3.5, parent=e)
    cone("PRP_lamp_cup_" + tag, "lamp", (0, 0, 3.8), 0.06, 0.20, 0.14, parent=e)
    sphere("PRP_lamp_glass_" + tag, "lamp_l", (0, 0, 4.14), (0.20, 0.20, 0.25), parent=e)
    cone("PRP_lamp_cap_" + tag, "lamp", (0, 0, 4.34), 0.22, 0.03, 0.16, parent=e)
    return e


def build_planter(loc):
    """The round terracotta planter of marigolds; one piece, it never moves."""
    e = empty("RIG_planter", loc)
    cone("PRP_planter", "terra", (0, 0, 0), 0.30, 0.40, 0.46, parent=e)
    torus("PRP_planter_rim", "terra", (0, 0, 0.46), 0.40, 0.045, parent=e)
    sphere("PRP_planter_leaves", "leaf", (0, 0, 0.54), (0.40, 0.40, 0.20), parent=e)
    rnd = random.Random(2)
    for i in range(11):
        a, r = TAU * i / 11 + rnd.uniform(-0.2, 0.2), rnd.uniform(0.08, 0.32)
        sphere(f"PRP_marigold_{i}", "marigold", (r * math.cos(a), r * math.sin(a), 0.68 + rnd.uniform(0, 0.08)), (0.105, 0.105, 0.08), parent=e)
    return e


def sky_world(zenith, horizon=(0.84, 0.94, 1.0), light=(0.80, 0.80, 0.80)):
    """The camera sees a blue sky that pales toward the horizon; the scene is lit by neutral light, so gray stays gray
    (with a blue world everything gray came out pale blue)."""
    nt = S["sc"].world.node_tree
    bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = -0.02, 0.55
    nt.links.new(sep.outputs["Z"], mr.inputs["Value"])
    sky = nt.nodes.new("ShaderNodeMix")
    sky.data_type = 'RGBA'
    sky.inputs["A"].default_value = _lin(horizon)
    sky.inputs["B"].default_value = _lin(zenith)
    nt.links.new(mr.outputs["Result"], sky.inputs["Factor"])
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMix")
    mix.data_type = 'RGBA'
    mix.inputs["A"].default_value = _lin(light)
    nt.links.new(sky.outputs["Result"], mix.inputs["B"])
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs["Factor"])
    nt.links.new(mix.outputs["Result"], bg.inputs["Color"])


SKY = os.path.join(WF, "assets", "pbr", "sky", "kloofendal_48d_partly_cloudy_puresky_2k.hdr")
SKY_SUN_AZ = -34.2                  # where the sun is in that picture (degrees round from +X), read off its brightest pixel


def real_sky(sun=(34.0, -128.0), strength=0.85, energy=3.6):
    """Warm, lived-in light (style sheet): a low golden sun (the lamp of new_scene(), soft-edged) and a photographed
    sky that fills the shadows with soft blue-violet and is what water, glass and paint reflect. The picture's own
    sun is clipped out so there is one sun, ours. sun = (height above the horizon, direction it stands in, degrees
    round from +X; -128 = in front of the shop and to the left, over the camera's left shoulder)."""
    sc = S["sc"]
    el, az = sun
    for o in sc.objects:
        if o.name.startswith("LGT_key"):
            o.data.energy = energy
            o.rotation_euler = (D(90 - el), 0, D(az + 90))        # the lamp shines down its own -Z, away from where the sun stands
    w = sc.world
    nt = w.node_tree
    bg = nt.nodes["Background"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value = (0, 0, D(SKY_SUN_AZ - az))
    env = nt.nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(SKY, check_existing=True)
    nt.links.new(tc.outputs["Generated"], mp.inputs["Vector"])
    nt.links.new(mp.outputs["Vector"], env.inputs["Vector"])
    sep, cmb = nt.nodes.new("ShaderNodeSeparateColor"), nt.nodes.new("ShaderNodeCombineColor")
    nt.links.new(env.outputs["Color"], sep.inputs[0])
    for k in range(3):                                            # clip the sun's disc down to bright sky
        mn = nt.nodes.new("ShaderNodeMath")
        mn.operation = 'MINIMUM'
        mn.inputs[1].default_value = 5.0
        nt.links.new(sep.outputs[k], mn.inputs[0])
        nt.links.new(mn.outputs[0], cmb.inputs[k])
    nt.links.new(cmb.outputs[0], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = strength
    for attr, val in (("use_sun_shadow", False), ("sun_threshold", 1000.0)):
        try:
            setattr(w, attr, val)
        except Exception:
            pass


def build_motes(n=22, seed=8, centre=None, box=(2.2, 1.6, 1.5)):
    """Dust motes drifting in the low sun round Sol: flat warm specks (a 2D accent of the style sheet). animate() does
    not know them; call motes(list, t) in a clip's state."""
    rnd = random.Random(seed)
    c = centre or (SOL[0] + 0.1, SOL[1] - 0.2, 0.75)
    m = bpy.data.materials.new("M3_mote")
    m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Emission Color"].default_value = (1.0, 0.86, 0.55, 1)
    b.inputs["Emission Strength"].default_value = 1.2
    b.inputs["Alpha"].default_value = 0.40
    m.surface_render_method = 'BLENDED'
    out = []
    for i in range(n):
        sz = rnd.uniform(0.003, 0.006)
        o = sphere(f"FX_mote_{i}", (1.0, 0.9, 0.6), (0, 0, -9), (sz, sz, sz))
        o.data.materials[0] = m
        o.visible_shadow = False
        track(o, "location")
        out.append({"o": o, "p": tuple(c[k] + box[k] * rnd.uniform(-0.5, 0.5) for k in range(3)),
                    "ph": rnd.uniform(0, TAU), "sp": rnd.uniform(0.25, 0.6)})
    return out


def motes(ms, t):
    for d in ms:
        p, ph, sp = d["p"], d["ph"], d["sp"]
        d["o"].location = (p[0] + 0.10 * math.sin(sp * t + ph), p[1] + 0.06 * math.cos(0.7 * sp * t + ph),
                           p[2] + 0.07 * math.sin(0.5 * sp * t + 2 * ph) + 0.012 * t)


def build_puddle(name, centre, rx, ry, z, seed=3):
    """Standing water with an uneven edge, lying flat. Returns (object, ripple strength socket)."""
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, TAU) for _ in range(4)]
    bm = bmesh.new()
    vs = []
    for i in range(96):
        a = TAU * i / 96
        r = 1 + 0.10 * math.sin(2 * a + ph[0]) + 0.08 * math.sin(3 * a + ph[1]) + 0.05 * math.sin(5 * a + ph[2]) + 0.03 * math.sin(9 * a + ph[3])
        vs.append(bm.verts.new((rx * r * math.cos(a), ry * r * math.sin(a), 0)))
    c = bm.verts.new((0, 0, 0))
    for i in range(96):
        bm.faces.new((c, vs[i], vs[(i + 1) % 96]))
    o = mesh_obj(name, bm, "puddle", (centre[0], centre[1], z), smooth=True)
    m = o.data.materials[0].copy()
    o.data.materials[0] = m
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wv = nt.nodes.new("ShaderNodeTexWave")                         # rings running out from the middle when something hits it
    wv.wave_type, wv.rings_direction = 'RINGS', 'Z'
    b.inputs["Roughness"].default_value = 0.05
    wv.inputs["Scale"].default_value = 3.2
    wv.inputs["Distortion"].default_value = 1.6
    wv.inputs["Detail"].default_value = 2.0
    nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = 0.0
    bp.inputs["Distance"].default_value = 0.02
    nt.links.new(wv.outputs["Fac"], bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    o.visible_shadow = False
    return o, bp.inputs["Strength"], wv.inputs["Phase Offset"]


def ripple(pud, t, f, t0, strength=0.35):
    """The puddle is smooth until t0, then rings run outward and die away over about three seconds."""
    _, s_sock, ph_sock = pud
    k = 0.0 if t < t0 else math.exp(-1.1 * (t - t0))
    s_sock.default_value = 0.05 + strength * k                    # never glass-still: a faint ruffle of breeze
    ph_sock.default_value = -0.8 * t - 9.0 * max(t - t0, 0.0)
    s_sock.keyframe_insert("default_value", frame=f)
    ph_sock.keyframe_insert("default_value", frame=f)


def build_wet_ground(name="FX_wet_ground"):
    """The fan of water the splash leaves on the kerb and the bricks, between the puddle and Sol: the same bricks,
    darker and shinier where they are wet. One number (0 dry .. 1 the whole fan) grows it. Returns its socket."""
    cx, y0, y1 = (PUD[0] + SOL[0]) / 2 + 0.15, KERB - 0.02, SOL[1] + 0.75
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in ((cx - 1.5, y0, 0), (cx + 1.6, y0, 0), (cx + 1.6, y1, 0), (cx - 1.5, y1, 0))]
    bm.faces.new(vs)
    o = mesh_obj(name, bm, (0.10, 0.06, 0.05), (0, 0, 0.004), smooth=False)
    m = bpy.data.materials.new("M3_wet_ground")
    m.use_nodes = True
    o.data.materials[0] = m
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = _lin((0.16, 0.07, 0.06))
    b.inputs["Roughness"].default_value = 0.34
    b.inputs["Specular IOR Level"].default_value = 0.6
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])

    def mth(op, a, b_=None, clamp=False):
        n = nt.nodes.new("ShaderNodeMath")
        n.operation, n.use_clamp = op, clamp
        for k, v in enumerate((a, b_)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[k].default_value = v
            else:
                nt.links.new(v, n.inputs[k])
        return n.outputs[0]
    # a fan: widest at the kerb, narrowing and breaking up toward and past Sol
    dy = mth('DIVIDE', mth('SUBTRACT', sep.outputs["Y"], y0), y1 - y0, clamp=True)                 # 0 at the kerb .. 1 at the far end
    dx = mth('DIVIDE', mth('ABSOLUTE', mth('SUBTRACT', sep.outputs["X"], cx)), mth('SUBTRACT', 1.35, mth('MULTIPLY', dy, 0.75)))
    d = mth('MAXIMUM', dx, mth('POWER', dy, 1.6))
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = 3.5
    nz.inputs["Detail"].default_value = 2.5
    nt.links.new(geo.outputs["Position"], nz.inputs["Vector"])
    d = mth('ADD', d, mth('MULTIPLY', mth('SUBTRACT', nz.outputs["Fac"], 0.5), 1.3))
    amt = nt.nodes.new("ShaderNodeValue")
    amt.name = "wet"
    amt.outputs[0].default_value = 0.0
    mask = mth('DIVIDE', mth('SUBTRACT', mth('SUBTRACT', mth('MULTIPLY', amt.outputs[0], 1.5), 0.45), d), 0.22, clamp=True)
    nt.links.new(mth('MULTIPLY', mask, 0.42), b.inputs["Alpha"])
    m.surface_render_method = 'BLENDED'
    o.visible_shadow = False
    return amt.outputs[0]


def build_cloud(tag, loc, s, seed):
    rnd = random.Random(seed)
    e = empty("RIG_cloud_" + tag, loc)
    for i in range(6):
        r = s * rnd.uniform(0.55, 1.0)
        o = sphere(f"ENV_cloud_{tag}{i}", "cloud", ((i - 2.5) * s * 0.62, rnd.uniform(-0.3, 0.3) * s, rnd.uniform(-0.12, 0.25) * s), (r, r * 0.8, r * 0.62), parent=e)
        o.visible_shadow = False
    return e


def build_street():
    sky_world((0.42, 0.66, 0.96), horizon=(0.99, 0.90, 0.78), light=(0.50, 0.50, 0.50))        # a warm evening horizon under soft blue
    for o in S["sc"].objects:
        if o.name.startswith("LGT_key"):
            o.data.energy = 12.0                                  # a white wall in this sun reads about 2, in shade 0.5 (TOON in rig.py)
            o.data.angle = D(5.0)
            o.data.color = (1.0, 0.80, 0.56)
            o.rotation_euler = (D(90 - 27.0), 0, D(-62.0 + 90))   # a low golden sun from the front right: long plum shadows run back and to screen left,
                                                                  # and the cafe table's shadow falls away from Sol, not across his face
    build_cloud("a", (-14, 46, 21), 4.2, 1)
    build_cloud("b", (12, 52, 26), 5.0, 2)
    build_cloud("c", (34, 30, 19), 3.6, 3)
    # the road in front (wet asphalt) and the side street on the right
    box("ENV_road", "road", (0, -11.2, ROAD_Z - 0.1), (60, 18, 0.2))
    box("ENV_road_side", "road", (11.6, 12, ROAD_Z - 0.1), (14, 40, 0.2))
    # the sidewalk: terracotta brick pavers, with its pale stone kerb
    box("ENV_sidewalk", "brick", (-12.7, 0.5, -0.1), (34.6, 5.4, 0.2))
    box("ENV_kerb", "kerb", (-12.7, KERB - 0.09, -0.07), (34.6, 0.18, 0.18))
    box("ENV_kerb_side", "kerb", (4.69, 0.5, -0.07), (0.18, 5.76, 0.18))
    # the kerb puddle on the road: ONE, in the gutter in front of Sol
    S["puddle"] = build_puddle("PRP_puddle", PUD, 0.95, 0.50, ROAD_Z + 0.004)
    # the corner shop: cream and butter-yellow front, big windows, a door, the red-and-cream striped awning
    box("ENV_shop", "shop", (-6.0, SHOP + 2.0, 4.0), (21.0, 4.0, 8.0))
    box("ENV_shop_base", "shop_d", (-6.0, SHOP - 0.03, 0.35), (21.0, 0.10, 0.70))
    box("ENV_shop_top", "shop_d", (-6.0, SHOP - 0.05, 5.4), (21.2, 0.16, 0.5))
    for i, x in enumerate((-4.4, -1.5, 2.3)):
        wd = 2.2 if i != 1 else 1.3
        box(f"ENV_win_frame{i}", "trim", (x, SHOP - 0.05, 1.95), (wd + 0.24, 0.10, 2.74))
        box(f"ENV_win_glass{i}", "glass" if i != 1 else "door", (x, SHOP - 0.09, 1.95 if i != 1 else 1.72), (wd, 0.06, 2.5 if i != 1 else 2.04))
        if i != 1:
            box(f"ENV_win_bar{i}", "trim", (x, SHOP - 0.12, 2.05), (0.06, 0.05, 2.5))
            box(f"ENV_win_bar_h{i}", "trim", (x, SHOP - 0.12, 2.35), (wd, 0.05, 0.06))
            box(f"ENV_win_sill{i}", "sill", (x, SHOP - 0.16, 0.66), (wd + 0.36, 0.26, 0.09))        # a stone sill; the pots stand on it
            rnd = random.Random(10 + i)
            for j in range(6):                                     # small flower pots standing ON the sill
                key = ("pink", "lilac", "mint", "butter", "marigold")[(j + i) % 5]
                px = x - wd / 2 + 0.22 + j * (wd - 0.44) / 5
                cone(f"ENV_pot{i}{j}", "terra", (px, SHOP - 0.19, 0.705), 0.055, 0.075, 0.13)
                sphere(f"ENV_pot_leaf{i}{j}", "leaf", (px, SHOP - 0.19, 0.86), (0.085, 0.085, 0.06))
                sphere(f"ENV_pot_flower{i}{j}", key, (px, SHOP - 0.19, 0.93 + rnd.uniform(0, 0.03)), (0.07, 0.07, 0.06))
        else:
            sphere("ENV_door_knob", "butter", (x + 0.42, SHOP - 0.16, 1.55), (0.06, 0.06, 0.06))
            box("ENV_door_step", "sill", (x, SHOP - 0.22, 0.05), (1.6, 0.40, 0.10))
    # the awning: red and cream stripes sloping DOWN from the wall out over the sidewalk, on a frame, with a valance
    # that hangs from its front edge. Blank.
    SL, AW, AZ = D(17), 1.80, 3.42
    fy, fz = SHOP - 0.85 - AW / 2 * math.cos(SL), AZ - AW / 2 * math.sin(SL)          # the front edge
    x0, nst = -7.6, 22
    for i in range(nst):
        x = x0 + 0.55 * i
        key = "red" if i % 2 == 0 else "cream"
        box(f"ENV_awning_{i}", key, (x, SHOP - 0.85, AZ), (0.55, AW, 0.06), rot=(SL, 0, 0))
        hinge = empty(f"RIG_valance_{i}", (x, fy, fz))                                                         # the flap hangs from the front edge and swings on it
        box(f"ENV_valance_{i}", key, (0, 0, -0.10), (0.55, 0.03, 0.26), parent=hinge)
        tri(f"ENV_valance_tip{i}", key, (-0.275, 0, -0.23), (0.275, 0, -0.23), (0, 0, -0.44), parent=hinge)
        track(hinge, "rotation_euler")
        S.setdefault("flaps", []).append((hinge, x))
    xa, xb = x0 - 0.275, x0 + 0.55 * (nst - 1) + 0.275
    rod("ENV_awning_bar", "lamp", (xa, fy, fz - 0.02), (xb, fy, fz - 0.02), 0.03)
    for i, x in enumerate((xa + 0.03, -6.2, 0.55, xb - 0.03)):                         # arms from the wall up to the front bar (none behind Sol)
        rod(f"ENV_awning_arm{i}", "lamp", (x, SHOP - 0.02, AZ - 0.95), (x, fy, fz - 0.02), 0.025)
    # the floor above the shop: three shuttered windows with sills, so the wall is not a blank box
    for i, x in enumerate((-4.4, -1.05, 2.3)):
        box(f"ENV_up_frame{i}", "trim", (x, SHOP - 0.05, 6.75), (1.5, 0.10, 1.9))
        box(f"ENV_up_glass{i}", "glass", (x, SHOP - 0.09, 6.75), (1.26, 0.06, 1.66))
        box(f"ENV_up_bar{i}", "trim", (x, SHOP - 0.12, 6.75), (0.06, 0.05, 1.66))
        box(f"ENV_up_sill{i}", "sill", (x, SHOP - 0.14, 5.76), (1.8, 0.24, 0.09))
        for sgn in (-1, 1):
            box(f"ENV_up_shutter{i}{sgn}", "door", (x + sgn * 1.07, SHOP - 0.07, 6.75), (0.56, 0.07, 1.86))
    box("ENV_shop_cornice", "trim", (-6.0, SHOP - 0.12, 7.98), (21.3, 0.40, 0.22))
    # the far side of the side street and the end of the road: house fronts and trees, so nothing ends in an empty plane
    for i, (x, y, w, d, h, key) in enumerate(((15.5, 15.5, 6, 9, 8, "far2"), (15.5, 25.0, 6, 9, 10, "far"), (2.0, 34.0, 30, 6, 9, "far2"),
                                              (26.0, -14.0, 10, 30, 9, "far"), (-8.0, -26.0, 60, 8, 10, "far2"))):
        box(f"ENV_far_more{i}", key, (x, y, h / 2), (w, d, h))
    for i, (x, y, z) in enumerate(((12.45, 6.0, 5.6), (12.45, 3.2, 5.6), (12.45, 8.8, 5.6), (12.45, 6.0, 2.2), (12.45, 3.2, 2.2), (12.45, 8.8, 2.2),
                                   (12.45, -1.0, 4.4), (12.45, -4.0, 4.4), (12.45, -1.0, 1.9), (12.45, -4.0, 1.9))):
        box(f"ENV_far_win_frame{i}", "trim", (x, y, z), (0.10, 1.5, 1.9))
        box(f"ENV_far_win{i}", "glass_side", (x - 0.03, y, z), (0.08, 1.26, 1.66))
    for i, (x, y, h, r) in enumerate(((7.5, 18.0, 2.8, 1.6), (7.3, 24.0, 2.7, 1.5), (9.2, -4.6, 2.6, 1.4))):
        cone(f"ENV_trunk_more{i}", "trunk", (x, y, 0), 0.20, 0.15, h)
        cn = sphere(f"ENV_canopy_more{i}", "tree", (x, y, h + r * 0.6), (r, r, r * 0.95))
        track(cn, "location", "scale")
        S.setdefault("canopies", []).append((cn, tuple(cn.location), tuple(cn.scale), 1.7 * i))
    # across the side street: pastel buildings and trees, for depth
    box("ENV_far_a", "far", (15.5, 6.0, 4.5), (6, 9, 9))
    box("ENV_far_b", "far2", (15.5, -2.5, 3.6), (6, 7.6, 7.2))
    box("ENV_far_c", "far", (-22, 5.2, 5.0), (10, 6, 10))
    for i, (x, y, h, r) in enumerate(((7.4, 6.4, 2.6, 1.5), (7.6, 12.0, 2.9, 1.7), (-13.4, 2.0, 2.8, 1.6))):
        cone(f"ENV_trunk_{i}", "trunk", (x, y, 0), 0.20, 0.15, h)
        cn = sphere(f"ENV_canopy_{i}", "tree", (x, y, h + r * 0.6), (r, r, r * 0.95))
        track(cn, "location", "scale")
        S.setdefault("canopies", []).append((cn, tuple(cn.location), tuple(cn.scale), 0.9 + 2.3 * i))
    # street furniture: two green lamp posts, the hydrant, the planter. No flags anywhere (they read as floating).
    build_lamp("l", (-3.3, -1.75, 0))
    build_lamp("r", (3.7, -1.75, 0))
    h = empty("RIG_hydrant", (2.75, -1.55, 0))
    cone("PRP_hydrant", "hydrant", (0, 0, 0), 0.14, 0.12, 0.50, parent=h)
    sphere("PRP_hydrant_top", "hydrant", (0, 0, 0.52), (0.13, 0.13, 0.10), parent=h)
    cone("PRP_hydrant_arm", "hydrant", (-0.2, 0, 0.32), 0.05, 0.05, 0.40, rot=(0, D(90), 0), parent=h)
    build_planter((-2.05, -0.35, 0) if DRESS["ice_table"] else (-4.6, 2.35, 0))
    if DRESS["ice_table"]:
        S["table"] = build_table()
    dress_street()

    def breeze(t, f):
        """A gentle evening breeze (brief 3): the awning's flaps swing in a slow wave along its length, the tree tops sway."""
        for hinge, x in S.get("flaps", []):
            hinge.rotation_euler = (D(5.0 * math.sin(TAU * 0.45 * t - 0.55 * x) + 2.5 * math.sin(TAU * 1.1 * t - 1.3 * x)), 0, 0)
        for cn, loc, sc_, ph in S.get("canopies", []):
            sw = math.sin(TAU * 0.33 * t + ph)
            cn.location = (loc[0] + 0.05 * sc_[0] * sw, loc[1], loc[2])
            cn.scale = (sc_[0] * (1 + 0.02 * sw), sc_[1], sc_[2] * (1 - 0.015 * sw))
        if S.get("puddle") and not S.get("puddle_hit"):
            ripple(S["puddle"], t, f, 1e9)
    S["always"].append(breeze)


DRESS = {"ice_table": True}          # the science film has the ice table beside Sol; the street short (clips_short.py) does not


def dress_street():
    """Lived-in dressing (brief 4): old road paint, leaves, a cafe chair by the table, an A-frame chalkboard by the door.
    Nothing has words on it."""
    rnd = random.Random(11)
    # faded road paint: a broken lane line and the bars of a crossing, worn through
    for i in range(9):
        box(f"ENV_lane_dash{i}", "paint", (-12 + 3.0 * i, -5.25, ROAD_Z + 0.003), (1.5, 0.13, 0.004))
    for i in range(6):
        box(f"ENV_cross_bar{i}", "paint", (3.15 + 0.62 * i, -4.3, ROAD_Z + 0.003), (0.36, 2.9, 0.004))
    box("ENV_kerb_line", "paint", (-6.0, KERB - 0.42, ROAD_Z + 0.003), (16.0, 0.09, 0.004))
    # cracks along the kerb and in the road: thin dark dabs, uneven
    for i in range(14):
        x, y = rnd.uniform(-5.5, 5.0), rnd.choice((KERB - 0.20, rnd.uniform(-5.0, -2.6)))
        L, a = rnd.uniform(0.25, 0.7), rnd.uniform(-0.5, 0.5)
        for k in range(3):
            box(f"ENV_crack{i}_{k}", (0.24, 0.22, 0.28), (x + k * L * 0.3 * math.cos(a), y + k * L * 0.3 * math.sin(a) + rnd.uniform(-0.03, 0.03), ROAD_Z + 0.002),
                (L * 0.36, 0.014, 0.003), rot=(0, 0, a + rnd.uniform(-0.4, 0.4)))
    # a few fallen leaves on the bricks and in the gutter
    for i in range(18):
        on_road = i % 3 == 0
        x, y = rnd.uniform(-3.6, 4.2), (rnd.uniform(KERB - 0.5, KERB - 0.22) if on_road else rnd.uniform(KERB + 0.2, 2.6))
        if math.hypot(x - SOL[0], y - SOL[1]) < 0.75 or math.hypot(x - TABLE[0], y - TABLE[1]) < 0.4:
            continue
        sz = rnd.uniform(0.045, 0.075)
        bm = bmesh.new()
        vs = [bm.verts.new(p_) for p_ in ((-1, 0, 0), (-0.2, 0.42, 0.02), (1, 0, 0), (-0.2, -0.42, 0.02))]
        bm.faces.new(vs)
        mesh_obj(f"PRP_leaf{i}", bm, ("leaf_a", "leaf_b", "leaf_c")[i % 3], (x, y, (ROAD_Z if on_road else 0) + 0.006), (sz, sz, sz),
                 (0, 0, rnd.uniform(0, TAU)), smooth=False)
    # a cafe chair tucked in beside the round table
    ch = empty("RIG_chair", (TABLE[0] - 0.42, TABLE[1] + 0.20, 0) if DRESS["ice_table"] else (-3.3, 2.3, 0), rot=(0, 0, D(-28)))
    cone("PRP_chair_seat", "wood", (0, 0, 0.20), 0.15, 0.15, 0.025, parent=ch)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        rod(f"PRP_chair_leg{sx}{sy}", "wood", (sx * 0.10, sy * 0.10, 0.20), (sx * 0.125, sy * 0.125, 0.0), 0.014, parent=ch)
    for sx in (-1, 1):
        rod(f"PRP_chair_post{sx}", "wood", (sx * 0.12, 0.11, 0.20), (sx * 0.13, 0.14, 0.50), 0.013, parent=ch)
    box("PRP_chair_back", "wood", (0, 0.14, 0.44), (0.30, 0.022, 0.11), parent=ch, rot=(D(-8), 0, 0))
    # a small A-frame chalkboard by the door: chalk doodles only (a cup, steam), no letters
    sg = empty("RIG_sign", (-0.15, 2.25, 0), rot=(0, 0, D(14)))
    for side in (-1, 1):
        bd = empty(f"RIG_sign_leaf{side}", (0, side * 0.16, 0), parent=sg, rot=(D(side * 14), 0, 0))
        box(f"PRP_sign_frame{side}", "wood", (0, 0, 0.42), (0.52, 0.03, 0.84), parent=bd)
        box(f"PRP_sign_board{side}", "board", (0, side * 0.018, 0.47), (0.44, 0.012, 0.62), parent=bd)
        if side == -1:                                              # the face toward the street
            box("PRP_chalk_cup", "chalk", (0, -0.028, 0.40), (0.16, 0.004, 0.13), parent=bd)
            torus("PRP_chalk_handle", "chalk", (0.105, -0.028, 0.41), 0.035, 0.008, parent=bd, rot=(D(90), 0, 0))
            box("PRP_chalk_saucer", "chalk", (0, -0.028, 0.315), (0.24, 0.004, 0.018), parent=bd)
            for k in range(3):
                box(f"PRP_chalk_steam{k}", "chalk", (-0.05 + 0.05 * k, -0.028, 0.56 + 0.012 * (k % 2)), (0.016, 0.004, 0.09), parent=bd, rot=(0, D(12 * (k - 1)), 0))
            box("PRP_chalk_rule", "chalk", (0, -0.028, 0.70), (0.30, 0.004, 0.012), parent=bd)




TABLE = (-0.86, -1.22)              # the little cafe table, screen left of Sol
TABLE_H = 0.34


def build_table():
    """ONE small round wooden cafe table on the bricks beside Sol, with a blue tray: a clear block of ice and a heap
    of crushed ice. Everything stands on something. Returns the world centres of the block and the heap."""
    e = empty("RIG_table", (TABLE[0], TABLE[1], 0))
    cone("PRP_table_foot", "wood", (0, 0, 0), 0.17, 0.13, 0.03, parent=e)
    cone("PRP_table_leg", "wood", (0, 0, 0.03), 0.028, 0.028, TABLE_H - 0.06, parent=e)
    cone("PRP_table_top", "wood", (0, 0, TABLE_H - 0.03), 0.27, 0.27, 0.03, parent=e)
    cone("PRP_tray", "tray", (0, 0, TABLE_H), 0.235, 0.245, 0.018, parent=e)
    torus("PRP_tray_rim", "tray", (0, 0, TABLE_H + 0.018), 0.245, 0.012, parent=e)
    bz = TABLE_H + 0.018
    blk = box("PRP_ice_block", "ice", (-0.105, -0.02, bz + 0.075), (0.15, 0.15, 0.15), parent=e, rot=(0, 0, D(18)))
    bv = blk.modifiers.new("bevel", 'BEVEL')
    bv.width, bv.segments = 0.014, 3
    for pl in blk.data.polygons:
        pl.use_smooth = True
    rnd = random.Random(4)
    heap = empty("RIG_ice_heap", (0.105, -0.01, bz), parent=e)
    sphere("PRP_ice_heap_core", "snow", (0, 0, 0.035), (0.095, 0.095, 0.055), parent=heap)
    for i in range(70):                                              # chips, piled into a mound
        a, rr = rnd.uniform(0, TAU), 0.10 * math.sqrt(rnd.random())
        h = 0.105 * (1 - (rr / 0.10) ** 1.6) + 0.006
        sz = rnd.uniform(0.016, 0.030)
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
        c = mesh_obj(f"PRP_ice_chip{i}", bm, "snow", (rr * math.cos(a), rr * math.sin(a), h * rnd.uniform(0.75, 1.0)),
                     (sz, sz * rnd.uniform(0.7, 1.2), sz * rnd.uniform(0.6, 1.0)),
                     (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)), heap, smooth=False)
    return {"root": e, "block": (TABLE[0] - 0.105, TABLE[1] - 0.02, bz + 0.075), "heap": (TABLE[0] + 0.105, TABLE[1] - 0.01, bz + 0.06)}


def build_car():
    """ONE simple rounded teal car, no driver, no plate. It drives along the road (along X). Returns its empty."""
    e = empty("RIG_car", (-30, LANE, ROAD_Z))
    sphere("PRP_car_body", "teal", (0, 0, 0.52), (1.65, 0.78, 0.40), parent=e)
    sphere("PRP_car_cabin", "teal", (-0.12, 0, 0.98), (0.95, 0.70, 0.46), parent=e)
    for s in (-1, 1):
        sphere(f"PRP_car_window{s}", "window", (-0.12, s * 0.60, 1.05), (0.62, 0.14, 0.24), parent=e)
        for i, x in enumerate((-0.98, 0.98)):
            cone(f"PRP_car_wheel{s}{i}", "tyre", (x, s * 0.80, 0.30), 0.30, 0.30, 0.20, rot=(D(90), 0, 0), parent=e).location = (x, s * 0.70 + 0.10, 0.30)
            cone(f"PRP_car_hub{s}{i}", "hub", (x, s * 0.80, 0.30), 0.13, 0.13, 0.22, rot=(D(90), 0, 0), parent=e).location = (x, s * 0.71 + 0.11, 0.30)
    sphere("PRP_car_windscreen", "window", (0.58, 0, 1.02), (0.30, 0.56, 0.26), parent=e)
    for s in (-1, 1):
        sphere(f"PRP_car_light{s}", "lamp_l", (1.56, s * 0.42, 0.56), (0.08, 0.13, 0.10), parent=e)
    track(e, "location")
    # lineless dry-brush speed smears trailing behind it: flat streaks, only seen while it is moving fast
    rnd = random.Random(3)
    sm = empty("RIG_car_smears", (0, 0, 0), parent=e)
    for i in range(6):
        L = rnd.uniform(0.7, 1.7)                                  # short: they are gone with the car, not left hanging in the road
        zz = rnd.uniform(0.25, 1.15)
        o = box(f"FX_smear{i}", "smear", (-1.5 - L / 2 - rnd.uniform(0, 0.3), rnd.uniform(-0.75, -0.55), zz), (L, 0.004, rnd.uniform(0.02, 0.05)), parent=sm)
        o.visible_shadow = False
    track(sm, "scale")
    e["smears"] = sm.name
    return e


def build_splash(n=54, seed=5, trail=6):
    """The splash as painted 2D arcs (brief 3): each stroke is a short run of flat, lineless dabs chasing one another
    along a real arc, big at the head and small at the tail, like a loaded brush dragged dry. They land where they
    land: on the kerb, the bricks, Sol and the shirt."""
    rnd = random.Random(seed)
    strokes = []
    for i in range(n):
        head = rnd.uniform(0.024, 0.046)
        up = rnd.uniform(2.2, 5.0)
        dabs = []
        for k in range(trail):
            s_ = head * (1.0 - 0.13 * k)
            o = sphere(f"FX_spray_{i}_{k}", "spray", (0, 0, -5), (s_, s_, s_))
            o.visible_shadow = False
            track(o, "location", "scale")
            dabs.append((o, s_))
        strokes.append({"dabs": dabs, "t0": 0.20 * rnd.random() ** 1.5,
                        "p0": (PUD[0] - 0.55 + 1.0 * rnd.random(), PUD[1] + rnd.uniform(-0.15, 0.25), ROAD_Z + 0.02),
                        "v": (rnd.gauss(0.75, 1.0), rnd.uniform(1.6, 4.6) * (0.55 + 0.45 * up / 5.0), up)})
    return strokes


def splash(strokes, t, t0, sol_at=None, shirt_at=None, lag=0.021):
    """Each dab flies from t0 on a real arc (gravity), a little behind the dab in front of it, and is gone where it
    lands: the road, the kerb and bricks, Sol's body (an egg shape round sol_at) or the shirt (a slab round shirt_at)."""
    G = 9.8
    for st in strokes:
        p0, v = st["p0"], st["v"]
        for k, (o, s_) in enumerate(st["dabs"]):
            u = t - t0 - st["t0"] - k * lag
            if u < 0:
                o.location = (0, 0, -5)
                continue
            gone = False
            steps = max(int(u / 0.02), 1)
            for q in range(1, steps + 1):
                uu = u * q / steps
                x, y, z = p0[0] + v[0] * uu, p0[1] + v[1] * uu, p0[2] + v[2] * uu - 0.5 * G * uu * uu
                ground = 0.0 if y > KERB - 0.18 else ROAD_Z
                if z < ground and uu > 0.05:
                    gone = True
                elif sol_at and ((x - sol_at[0]) / 0.40) ** 2 + ((y - sol_at[1]) / 0.31) ** 2 + ((z - 0.46) / 0.50) ** 2 < 1.0:
                    gone = True
                elif shirt_at and abs(x - shirt_at[0]) < 0.20 and abs(y - shirt_at[1]) < 0.05 and abs(z - shirt_at[2]) < 0.20:
                    gone = True
                if gone:
                    break
            if gone:
                o.location = (0, 0, -5)
                continue
            o.location = (x, y, z)
            grow = min(u / 0.08, 1.0)                              # a dab swells as it leaves the puddle
            o.scale = (s_ * grow, s_ * grow, s_ * grow)


def stage(name, n, sun=(48, 0, -32)):
    new_scene(name, n)
    key = [o for o in S["sc"].objects if o.name.startswith("LGT_key")][0]
    key.rotation_euler = tuple(D(a) for a in sun)
    build_street()


# ================================================================ the weave, close up (clips 4B, 5 and 7)
# The cloth of the tee seen very close: the SAME chunky light-gray yarns in every close-up. Two layers of plain weave.
# Weft yarns run away from the camera (+Y) and are cut off flat at y = 0, so a side-on camera sees their round ends;
# warp yarns run across (X) and wave over and under them.
WP, WR, WA = 0.50, 0.125, 0.25        # pitch, yarn radius, how far the warp waves up and down
LAYERS = ((0.0, 0.0), (-0.86, 0.5))   # (height, sideways shift in pitches) of the two layers
WTOP = 0.56                           # the water's smooth top surface


def tube(name, key, pts, r, seg=10):
    bm = bmesh.new()
    rings = []
    n = len(pts)
    for i, p in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, n - 1)]
        tx, tz = b[0] - a[0], b[2] - a[2]
        L = math.hypot(tx, tz) or 1.0
        nx, nz = -tz / L, tx / L
        rings.append([bm.verts.new((p[0] + r * math.cos(TAU * k / seg) * nx, p[1] + r * math.sin(TAU * k / seg),
                                    p[2] + r * math.cos(TAU * k / seg) * nz)) for k in range(seg)])
    for i in range(n - 1):
        for k in range(seg):
            bm.faces.new((rings[i][k], rings[i + 1][k], rings[i + 1][(k + 1) % seg], rings[i][(k + 1) % seg]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return mesh_obj(name, bm, key)


def build_weave(wet=False, x0=-12, x1=12, depth=8):
    for li, (lz, sh) in enumerate(LAYERS):
        key = "fiber" if li == 0 else "fiber_d"
        for i in range(x0, x1 + 1):
            x = (i + sh) * WP
            cone(f"PRP_weft_{li}_{i}", key, (x, 0.0, lz), WR, WR, WP * depth + 0.4, rot=(D(-90), 0, 0))
        for j in range(depth):
            y = 0.20 + j * WP
            pts = [((x0 - 1 + k / 8.0 + sh) * WP, y, lz + WA * math.cos(math.pi * (x0 - 1 + k / 8.0) + math.pi * j))
                   for k in range((x1 - x0 + 2) * 8 + 1)]
            tube(f"PRP_warp_{li}_{j}", key, pts, WR)
    # under the two layers: more cloth, plain and soft, so the lower half of the frame is calm for captions
    box("ENV_cloth_below", "fiber_d", (0, WP * depth / 2, -3.6), (40, WP * depth + 0.6, 4.4))
    box("ENV_cloth_face", "fiber_d", (0, 0.05, -3.6), (40, 0.1, 4.4))
    if wet:
        # clear pale water fills every gap and lies in one smooth level sheet over the top yarns
        w = box("PRP_water", "water", (0, WP * depth / 2 - 0.1, (WTOP - 1.40) / 2), (40, WP * depth + 0.3, WTOP + 1.40))
        w.visible_shadow = False


def stage_weave(name, n, wet, sun=(38, 0, -30), depth=8):
    new_scene(name, n)
    key = [o for o in S["sc"].objects if o.name.startswith("LGT_key")][0]
    key.rotation_euler = tuple(D(a) for a in sun)
    key.data.energy = 1.7
    sky_world((0.99, 0.93, 0.74), horizon=(0.99, 0.96, 0.86))
    build_weave(wet, depth=depth)


# ================================================================ the ice, close up
# The block and the crushed heap from the cafe tray, seen very close and much enlarged (one unit here is about a
# centimetre of real ice). The same clear ice in both: one piece with two smooth faces, or a heap of small chips with
# air between them.
def ice_material(name, clear=0.16, edge=2.2):
    """Clear ice: you see through the middle of each piece; its edges and facets catch the light and go white."""
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = _lin((0.86, 0.95, 1.0))
    b.inputs["Roughness"].default_value = 0.05
    b.inputs["Specular IOR Level"].default_value = 0.9
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.5
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = 'POWER'
    pw.inputs[1].default_value = edge
    nt.links.new(lw.outputs["Facing"], pw.inputs[0])
    mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = clear, 0.95
    nt.links.new(pw.outputs[0], mr.inputs["Value"])
    nt.links.new(mr.outputs["Result"], b.inputs["Alpha"])
    m.surface_render_method = 'DITHERED'
    return m


def _set_mat(o, m):
    o.data.materials.clear()
    o.data.materials.append(m)
    return o


def build_ice_block(loc=(0, 0, 1.0), size=2.0):
    blk = box("PRP_ice_block_big", "ice", loc, (size, size, size))
    bv = blk.modifiers.new("bevel", 'BEVEL')
    bv.width, bv.segments = 0.10 * size / 2, 4
    for pl in blk.data.polygons:
        pl.use_smooth = True
    return _set_mat(blk, ice_material("M3_ice_big"))


def build_ice_heap(centre=(0, 0, 0), n=64, seed=9, width=1.9, height=1.5):
    """A heap of clear chips with air between them. Returns the chips' centres and sizes (for the light's path)."""
    rnd = random.Random(seed)
    m = ice_material("M3_ice_chip", clear=0.22, edge=1.6)
    chips = []
    for i in range(n):
        a, rr = rnd.uniform(0, TAU), width * math.sqrt(rnd.random())
        top = height * (1 - (rr / width) ** 1.5)
        z = rnd.uniform(0.15, 1.0) * top + 0.16
        sz = rnd.uniform(0.20, 0.34)
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1.0)
        p = (centre[0] + rr * math.cos(a), centre[1] + rr * math.sin(a) * 0.7, centre[2] + z)
        o = mesh_obj(f"PRP_chip_{i}", bm, "ice", p, (sz, sz * rnd.uniform(0.7, 1.15), sz * rnd.uniform(0.6, 1.0)),
                     (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 3)), smooth=False)
        _set_mat(o, m)
        chips.append((p, sz))
    return chips


def stage_ice(name, n, sun=(40, 0, -28)):
    """The tray's blue glaze under the ice and the warm cafe wall far behind it, soft."""
    new_scene(name, n)
    key = [o for o in S["sc"].objects if o.name.startswith("LGT_key")][0]
    key.rotation_euler = tuple(D(a) for a in sun)
    key.data.energy = 2.3
    sky_world((0.99, 0.93, 0.74), horizon=(0.99, 0.96, 0.86))
    cone("ENV_tray_big", "tray", (0, 2.0, -0.2), 9.0, 9.0, 0.2)
    torus("ENV_tray_rim_big", "tray", (0, 2.0, 0.0), 9.0, 0.22)


# ================================================================ the street short: flame-folk, a hatchback, steam, drips
C.update({"folk_coral": (0.96, 0.52, 0.46), "folk_amber": (0.98, 0.70, 0.26), "folk_teal": (0.30, 0.70, 0.68), "folk_rose": (0.90, 0.46, 0.60),
          "scarf_a": (0.95, 0.80, 0.30), "scarf_b": (0.45, 0.36, 0.66), "scarf_c": (0.26, 0.56, 0.56), "bag": (0.56, 0.36, 0.22),
          "cup": (0.98, 0.95, 0.88), "hatch": (0.22, 0.44, 0.84), "hatch_d": (0.14, 0.28, 0.58), "steam": (1.0, 1.0, 1.0), "navy": (0.11, 0.14, 0.28)})
SURF.update({"scarf_a": {"kind": "gouache", "dab": 0.12, "dab_scale": 9.0}, "scarf_b": {"kind": "gouache", "dab": 0.12, "dab_scale": 9.0},
             "scarf_c": {"kind": "gouache", "dab": 0.12, "dab_scale": 9.0}, "bag": {"kind": "gouache", "dab": 0.16, "dab_scale": 8.0},
             "cup": {"kind": "gouache", "dab": 0.06, "dab_scale": 9.0}, "hatch": {"kind": "gouache", "dab": 0.18, "dab_scale": 1.4, "grad": (-0.1, 1.5, 0.18)},
             "hatch_d": {"kind": "gouache", "dab": 0.14, "dab_scale": 2.0}, "steam": {"kind": "flat", "alpha": 0.85},
             "navy": {"kind": "gouache", "dab": 0.04, "toon": {"shadow": (0.9, 0.9, 1.0), "mid": (0.96, 0.96, 1.0), "brush": 0.0}}})


def _folk_material(key):
    """A flame-folk body: three painted layers like Sol's (outer colour, a lighter flame inside it, a pale core low on
    the front), made from the body's own shape, with soft wobbly edges. Matte, toon-shaded, a thin warm rim."""
    name = "M3_folk_" + key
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
    mid.inputs["B"].default_value = _lin(tuple(min(c * 0.55 + 0.52, 1.0) for c in rgb))
    nt.links.new(layer(0.30, 0.40, 0.36), mid.inputs["Factor"])
    core = nt.nodes.new("ShaderNodeMix")
    core.data_type = 'RGBA'
    core.inputs["B"].default_value = _lin((1.0, 0.94, 0.84))
    nt.links.new(layer(0.20, 0.25, 0.27), core.inputs["Factor"])
    nt.links.new(mid.outputs["Result"], core.inputs["A"])
    nt.links.new(core.outputs["Result"], b.inputs["Base Color"])
    _toon(m, shadow=(0.62, 0.50, 0.80), mid=(0.86, 0.78, 0.90), lit=(1.0, 0.97, 0.92), rim=(1.0, 0.76, 0.46), brush=0.14, brush_scale=9.0)
    return m


def folk_mesh(sol):
    """One light copy of Sol's body shape for the townsfolk (they are flames like him, simpler)."""
    if S.get("folk_mesh"):
        return S["folk_mesh"]
    body = [c for c in sol["body"].children if c.type == 'MESH' and c.name.split(".")[0] == "SOL_body"][0]
    md = body.modifiers.new("dec", 'DECIMATE')
    md.ratio = 0.035
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(body.evaluated_get(dg))
    body.modifiers.remove(md)
    me.materials.clear()
    me.materials.append(None)                                     # one empty slot: each citizen fills it on its own object
    for pl in me.polygons:
        pl.use_smooth = True
    import numpy as np
    n = len(me.vertices)
    co = np.empty(n * 3)
    me.vertices.foreach_get("co", co)
    co = co.reshape(n, 3)
    band = co[np.abs(co[:, 2] - 0.60) < 0.035]
    S["folk_neck"] = (float(np.abs(band[:, 0]).max()), float(np.abs(band[:, 1]).max())) if len(band) else (0.26, 0.2)
    S["folk_mesh"] = me
    return me


def build_folk(sol, name, key, loc, yaw=0.0, size=0.85, wear=None):
    """A flame-folk citizen: a flame body in one hue with painted inner layers, two navy eyes, stub arms and feet, and
    one small thing of their own: "scarf", "bag" or "cup". Returns a dict for pose_folk()."""
    root = empty("RIG_folk_" + name, loc, rot=(0, 0, D(yaw)))
    root.scale = (size, size, size)
    track(root, "location", "rotation_euler", "scale")
    body = bpy.data.objects.new("FOLK_body_" + name, folk_mesh(sol))
    link(body, root)
    body.material_slots[0].link = 'OBJECT'                        # the mesh is shared: each citizen's colour sits on its own object
    body.material_slots[0].material = _folk_material(key)
    eyes = []
    for sx in (-1, 1):
        e = sphere(f"FOLK_eye_{name}{sx}", "navy", (sx * 0.085, -0.292, 0.30), (0.032, 0.012, 0.048), parent=root)
        e.visible_shadow = False
        track(e, "scale")
        eyes.append(e)
        sphere(f"FOLK_arm_{name}{sx}", C[key], (sx * 0.41, -0.02, 0.34), (0.075, 0.06, 0.06), parent=root).data.materials[0] = _folk_material(key)
        sphere(f"FOLK_foot_{name}{sx}", C[key], (sx * 0.13, -0.01, 0.05), (0.075, 0.085, 0.06), parent=root).data.materials[0] = _folk_material(key)
    if wear == "scarf":
        rx, ry = S.get("folk_neck", (0.26, 0.2))
        col = ("scarf_a", "scarf_b", "scarf_c")[len(name) % 3]
        torus("FOLK_scarf_" + name, col, (0, 0, 0.60), 1.0, 0.11, parent=root, scale=(rx + 0.015, ry + 0.015, 0.36))
        box("FOLK_scarf_tail_" + name, col, (rx * 0.55, -ry - 0.02, 0.49), (0.075, 0.03, 0.22), parent=root, rot=(0, D(8), 0))
    elif wear == "bag":
        box("FOLK_bag_" + name, "bag", (-0.47, -0.06, 0.20), (0.15, 0.08, 0.13), parent=root)
        torus("FOLK_bag_handle_" + name, "bag", (-0.47, -0.06, 0.29), 0.045, 0.011, parent=root, rot=(D(90), 0, 0))
    elif wear == "cup":
        cone("FOLK_cup_" + name, "cup", (0.47, -0.10, 0.33), 0.032, 0.042, 0.085, parent=root)
        cone("FOLK_cup_lid_" + name, "bag", (0.47, -0.10, 0.415), 0.045, 0.040, 0.014, parent=root)
    return {"root": root, "eyes": eyes, "size": size, "home": tuple(loc), "yaw": yaw}


def pose_folk(fk, t, loc=None, yaw=None, bob=0.0, lean=0.0, blink_at_=()):
    """Place a citizen for time t. bob: 0..1 walking bounce (squash and a little lift on twos). lean: degrees toward +x."""
    s = fk["size"]
    ph = hash(fk["root"].name) % 7
    w = math.sin(TAU * 2.1 * t + ph)
    x, y, z = loc if loc is not None else fk["home"]
    fk["root"].location = (x, y, z + 0.03 * s * bob * max(w, 0.0))
    fk["root"].rotation_euler = (0, D(lean) + D(3.0) * bob * math.sin(TAU * 1.05 * t + ph), D(fk["yaw"] if yaw is None else yaw))
    fk["root"].scale = (s * (1 + 0.035 * bob * -w), s * (1 + 0.035 * bob * -w), s * (1 + 0.06 * bob * w + 0.012 * math.sin(TAU * 0.45 * t + ph)))
    bl = max((blink_at(t, (b,)) for b in blink_at_), default=0.0)
    for e in fk["eyes"]:
        e.scale = (0.032, 0.012, 0.048 * (1 - 0.9 * bl))


def build_cafe_set(tag, loc):
    """A round cafe table with two chairs and two cups, out in front of the shop. Returns the seat positions."""
    e = empty("RIG_cafe_" + tag, loc)
    cone("PRP_ctable_foot_" + tag, "lamp", (0, 0, 0), 0.16, 0.12, 0.03, parent=e)
    cone("PRP_ctable_leg_" + tag, "lamp", (0, 0, 0.03), 0.026, 0.026, 0.33, parent=e)
    cone("PRP_ctable_top_" + tag, "wood", (0, 0, 0.36), 0.30, 0.30, 0.03, parent=e)
    seats = []
    for sx in (-1, 1):
        ch = empty(f"RIG_cchair_{tag}{sx}", (sx * 0.52, 0.06, 0), parent=e, rot=(0, 0, D(-sx * 78)))
        cone(f"PRP_cchair_seat_{tag}{sx}", "wood", (0, 0, 0.18), 0.15, 0.15, 0.025, parent=ch)
        for a, b_ in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
            rod(f"PRP_cchair_leg_{tag}{sx}{a}{b_}", "wood", (a * 0.10, b_ * 0.10, 0.18), (a * 0.125, b_ * 0.125, 0.0), 0.014, parent=ch)
        box(f"PRP_cchair_back_{tag}{sx}", "wood", (0, 0.15, 0.40), (0.30, 0.022, 0.20), parent=ch, rot=(D(-8), 0, 0))
        cone(f"PRP_ccup_{tag}{sx}", "cup", (sx * 0.12, -0.05, 0.39), 0.028, 0.036, 0.06, parent=e)
        seats.append((loc[0] + sx * 0.52, loc[1] + 0.06, 0.16))
    return seats


def build_hatchback():
    """A small blue hatchback, hand-painted: a rounded lower body, a cabin with a raked screen and a chopped tail, dark
    glass, four wheels. It drives along the road (along +X). Returns its empty; the body rocks on body["rock"]."""
    e = empty("RIG_car", (-30, LANE, ROAD_Z))
    track(e, "location")
    rock = empty("RIG_car_rock", (0, 0, 0), parent=e)
    track(rock, "rotation_euler", "location")

    def block(name, key, pts, y, bevel=0.10):
        """A side profile (x, z points, clockwise) pulled across the car's width 2*y, with rounded edges."""
        bm = bmesh.new()
        a = [bm.verts.new((x, -y, z)) for x, z in pts]
        b_ = [bm.verts.new((x, y, z)) for x, z in pts]
        n = len(pts)
        bm.faces.new(a)
        bm.faces.new(b_[::-1])
        for i in range(n):
            bm.faces.new((a[i], b_[i], b_[(i + 1) % n], a[(i + 1) % n]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        o = mesh_obj(name, bm, key, parent=rock, smooth=True)
        bv = o.modifiers.new("bevel", 'BEVEL')
        bv.width, bv.segments = bevel, 4
        return o
    block("PRP_hatch_body", "hatch", [(-1.55, 0.26), (-1.60, 0.70), (-1.45, 0.92), (1.35, 0.90), (1.62, 0.70), (1.60, 0.26)], 0.76, 0.12)
    block("PRP_hatch_cabin", "hatch", [(-1.42, 0.90), (-1.28, 1.42), (0.30, 1.46), (0.92, 0.92)], 0.70, 0.10)
    block("PRP_hatch_glass_side", "hatch_d", [(-1.18, 0.98), (-1.10, 1.36), (0.22, 1.38), (0.66, 0.98)], 0.715, 0.03)
    block("PRP_hatch_glass_front", "hatch_d", [(0.36, 1.40), (0.90, 0.96), (0.86, 0.94), (0.30, 1.38)], 0.62, 0.01)
    for sx, x in ((-1, -1.02), (1, 1.02)):
        for sy in (-1, 1):
            cone(f"PRP_hatch_wheel{sx}{sy}", "tyre", (x, sy * 0.66 + 0.11, 0.31), 0.31, 0.31, 0.22, rot=(D(90), 0, 0), parent=e)
            cone(f"PRP_hatch_hub{sx}{sy}", "hub", (x, sy * 0.68 + 0.12, 0.31), 0.15, 0.15, 0.24, rot=(D(90), 0, 0), parent=e)
    for sy in (-1, 1):
        sphere(f"PRP_hatch_light{sy}", "lamp_l", (1.60, sy * 0.50, 0.66), (0.05, 0.14, 0.09), parent=rock)
    rnd = random.Random(3)                                         # lineless dry-brush speed smears behind it
    for i in range(7):
        L = rnd.uniform(0.8, 1.9)
        o = box(f"FX_smear{i}", "smear", (-1.8 - L / 2 - rnd.uniform(0, 0.3), rnd.uniform(-0.80, -0.60), rnd.uniform(0.3, 1.3)), (L, 0.004, rnd.uniform(0.02, 0.06)), parent=e)
        o.visible_shadow = False
    return {"root": e, "rock": rock}


def build_puffs(n=7, name="FX_steam"):
    """Tiny white 2D steam puffs that hiss off Sol's head when the water hits him: flat, lineless."""
    out = []
    for i in range(n):
        o = sphere(f"{name}{i}", "steam", (0, 0, -6), (0.05, 0.05, 0.05))
        o.visible_shadow = False
        track(o, "location", "scale")
        out.append(o)
    return out


def puffs(ps, t, t0, at, spread=0.22):
    """From t0 each puff rises off the point `at`, swells, drifts and thins away within about a second."""
    for i, o in enumerate(ps):
        u = (t - t0 - 0.07 * i) / 0.95
        if u < 0 or u > 1:
            o.location = (0, 0, -6)
            continue
        a = TAU * (i * 0.37 + 0.1)
        o.location = (at[0] + spread * math.cos(a) * (0.4 + u), at[1] - 0.05, at[2] + 0.05 + 0.42 * u + 0.03 * math.sin(a * 3))
        s_ = 0.058 * math.sin(math.pi * min(u * 1.25, 1.0)) ** 0.7 * (1 - 0.35 * u)
        o.scale = (s_, s_, s_)


def build_drips(n=8, name="FX_drip"):
    out = []
    for i in range(n):
        o = sphere(f"{name}{i}", "spray", (0, 0, -6), (0.012, 0.012, 0.022))
        o.visible_shadow = False
        track(o, "location")
        out.append(o)
    return out


def drips(ds, t, t0, hem, period=0.42):
    """Drops fall one after another from the shirt's hem (world point `hem`) to the bricks, again and again from t0."""
    for i, o in enumerate(ds):
        u = ((t - t0) / period + i * 0.37) % 1.0 if t >= t0 else -1
        if u < 0:
            o.location = (0, 0, -6)
            continue
        fall = 0.5 * 9.8 * (u * period) ** 2
        z = hem[2] - fall
        o.location = (hem[0] - 0.10 + 0.20 * ((i * 0.61) % 1.0), hem[1], z) if z > 0.01 else (0, 0, -6)
