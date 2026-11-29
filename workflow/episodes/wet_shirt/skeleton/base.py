"""Shared parts of the wet-shirt skeleton (script V9, 2026-11-28). exec()'d after rig.py and before clips.py.

Layout (metres; Sol is 1.0 tall). A sunny street corner just after rain. The road runs across the foreground (along X,
y < KERB); the brick sidewalk is behind it, and the corner shop's front is at y = SHOP. A side street runs away from
the camera on the right (x > 4.6). Sol stands on the sidewalk near the kerb and faces the road (-Y) at yaw 0.
The camera's home is over the road, looking at the shop.

Modelled in their real colours so the painter cannot restyle them: Sol's plain gray tee, its wet patch, his gray pants
(closure scene), the teal car, and the weave of the cloth for the close-ups.
"""
import random
import numpy as np

TAU = 2 * math.pi
C.update({
    "sky": (0.60, 0.84, 0.98), "brick": (0.86, 0.56, 0.42), "brick_d": (0.74, 0.45, 0.34), "kerb": (0.90, 0.88, 0.82),
    "road": (0.33, 0.36, 0.44), "road_l": (0.42, 0.46, 0.55), "puddle": (0.62, 0.80, 0.95), "shop": (0.99, 0.93, 0.74),
    "shop_d": (0.96, 0.82, 0.52), "trim": (0.99, 0.98, 0.93), "glass": (0.70, 0.88, 0.94), "red": (0.90, 0.30, 0.28),
    "cream": (0.99, 0.96, 0.86), "door": (0.30, 0.56, 0.52), "lamp": (0.20, 0.42, 0.34), "lamp_l": (0.99, 0.93, 0.66),
    "hydrant": (0.90, 0.24, 0.22), "terra": (0.85, 0.48, 0.32), "marigold": (0.99, 0.72, 0.14), "leaf": (0.36, 0.62, 0.36),
    "pink": (0.98, 0.70, 0.78), "lilac": (0.76, 0.70, 0.94), "mint": (0.64, 0.88, 0.76), "butter": (0.99, 0.88, 0.50),
    "far": (0.76, 0.84, 0.94), "far2": (0.98, 0.80, 0.74), "tree": (0.36, 0.62, 0.40), "trunk": (0.55, 0.38, 0.26),
    "teal": (0.17, 0.60, 0.66), "tyre": (0.16, 0.18, 0.24), "hub": (0.80, 0.84, 0.88), "window": (0.20, 0.30, 0.42),
    "yellow": (0.99, 0.82, 0.30), "flagteal": (0.25, 0.70, 0.68),
    "shirt": (0.71, 0.71, 0.72), "wet": (0.34, 0.345, 0.37), "drop": (0.46, 0.72, 0.97),
    "fiber": (0.66, 0.68, 0.73), "fiber_d": (0.54, 0.56, 0.62), "fiber_e": (0.60, 0.62, 0.68), "water": (0.62, 0.84, 0.97),
})

# ---- fixed places
KERB = -2.20                        # the sidewalk's edge; the road is beyond it (y < KERB)
SHOP = 3.20                         # the shop front
ROAD_Z = -0.12
SOL = (0.0, -1.35, 0.0)             # Sol's spot on the sidewalk
PUD = (0.45, -2.95)                 # the kerb puddle the car hits
LANE = -3.55                        # the car's centre line
PUD2 = (1.35, -1.15)                # the sidewalk puddle of the closure scene (clips 10 and 11 only)


def cr(pts, u):
    """A point on the smooth (Catmull-Rom) path through pts; u runs 0..1 along the whole path."""
    n = len(pts) - 1
    x = min(max(u, 0.0), 1.0) * n
    i = min(int(x), n - 1)
    k = x - i
    p0, p1, p2, p3 = pts[max(i - 1, 0)], pts[i], pts[i + 1], pts[min(i + 2, n)]
    return tuple(0.5 * (2 * b + (c - a) * k + (2 * a - 5 * b + 4 * c - d) * k * k + (3 * b - a - 3 * c + d) * k ** 3)
                 for a, b, c, d in zip(p0, p1, p2, p3))


def build_cam(lens=24):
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

    def put(p, tg, roll=0.0):
        rig.location, tgt.location, cam.rotation_euler = p, tg, (0, 0, D(roll))
    return put


def tri(name, key, a, b, c, parent=None):
    bm = bmesh.new()
    bm.faces.new([bm.verts.new(p) for p in (a, b, c)])
    return mesh_obj(name, bm, key, parent=parent, smooth=False)


# ================================================================ Sol and his clothes
def _skin(src, name, key, pred, off):
    """A piece of clothing: the faces of mesh object `src` whose centres satisfy pred(x, y, z) (in src's own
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


def _hole(x, y, z):
    """The tee's neck: a U that dips to just under his eyes at the front, so his eyes and the cream face above them
    always show. (Version 1 was a wide scoop that showed his whole face; the painter redrew it as an ordinary tee with
    the neck under his eyes, and once painted his eyes onto the cloth. This is the shape the painter draws anyway.)"""
    ax = np.abs(x)
    return (y < 0.0) & (ax < 0.24) & (z > 0.226 + 0.26 * (ax / 0.24) ** 3)


def _tee(x, y, z):
    return (z > 0.085) & (z < 0.50) & ~_hole(x, y, z)


def _tee_patch(x, y, z):
    """The wet patch: one blob on the chest of the tee, below his face, on Sol's right (screen left)."""
    return _tee(x, y, z) & (y < 0.04) & (((x + 0.165) / 0.215) ** 2 + ((z - 0.150) / 0.105) ** 2 < 1.0)


def _pants(x, y, z):
    return z < 0.200


def _pants_patch(x, y, z):
    return _pants(x, y, z) & (y < 0.0) & ((x / 0.105) ** 2 + ((z - 0.125) / 0.075) ** 2 < 1.0)


def build_sol2(loc, yaw, wear="tee"):
    """Sol with his legs and marks keyed, wearing "tee" (the plain gray T-shirt), "pants" (the gray pants) or None.
    sol["patch"] is the wet patch of what he wears; patch(sol, on) shows or hides it."""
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
    body = [c for c in sol["body"].children if c.type == 'MESH' and c.name.split(".")[0] == "SOL_body"][0]
    if wear == "tee":
        _skin(body, "PRP_tee", "shirt", _tee, 0.014)
        for key, nm in (("arm_l", "SOL_arm_L"), ("arm_r", "SOL_arm_R")):
            arm = [c for c in sol[key].children if c.type == 'MESH'][0]
            _skin(arm, "PRP_tee_sleeve_" + nm[-1], "shirt", lambda x, y, z: (z > 0.10) & (z < 0.216), 0.017)   # the arm runs along its own +Z; its last 3 cm stay bare
        sol["patch"] = _skin(body, "PRP_tee_patch", "wet", _tee_patch, 0.021)
    elif wear == "pants":
        _skin(body, "PRP_pants", "shirt", _pants, 0.014)
        for key in ("leg_l", "leg_r"):
            leg = sol[key]
            o = _skin(leg, "PRP_pants_leg_" + key[-1], "shirt", lambda x, y, z: z > 0.04, 0.012)
            o.parent, o.matrix_parent_inverse, o.matrix_basis = leg, mathutils_identity(), mathutils_identity()
        sol["patch"] = _skin(body, "PRP_pants_patch", "wet", _pants_patch, 0.021)
    if sol.get("patch"):
        sol["patch_home"] = tuple(sol["patch"].location)
        track(sol["patch"], "location")
    return sol


def mathutils_identity():
    import mathutils
    return mathutils.Matrix.Identity(4)


def patch(sol, on):
    """Show (True) or hide (False) the wet patch for this frame."""
    h = sol["patch_home"]
    sol["patch"].location = h if on else (h[0], h[1], h[2] - 40.0)


def act(sol, t, f, timeline, look=(0.0, 0.0), blinks=(), marks=None, legs=((0, 0), (0, 0)), wet=None, **pose):
    """Eyes and marks from the emotion timeline (with its bounce), then the body pose with that bounce added.
    legs: (forward, up) in metres per leg, for a waddle. wet: True/False shows or hides the wet patch."""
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
    if wet is not None:
        patch(sol, wet)


# ================================================================ the street corner
def build_bunting(tag, a, b, sag, n, seed):
    """A string of blank cloth flags between two points."""
    rnd = random.Random(seed)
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
        cone(f"PRP_bunt_line_{tag}{i}", "trim", p, 0.012, 0.012, L * 1.02, rot=(0, D(90) - ang, yaw))
    for i in range(n):
        p, q, m = pts[2 * i], pts[2 * i + 2], pts[2 * i + 1]
        dx, dy = (q[0] - p[0]) * 0.42, (q[1] - p[1]) * 0.42
        tri(f"PRP_flag_{tag}{i}", cols[(i + seed) % 3], (m[0] - dx, m[1] - dy, m[2] + 0.01), (m[0] + dx, m[1] + dy, m[2] + 0.01),
            (m[0] + rnd.uniform(-0.03, 0.03), m[1], m[2] - 0.46))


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


def sky_world(rgb, light=(0.93, 0.93, 0.93)):
    """The sky is seen in its own colour but lights the scene with neutral light, so the gray tee stays gray
    (with a blue world everything gray came out pale blue)."""
    nt = S["sc"].world.node_tree
    bg = nt.nodes["Background"]
    lp = nt.nodes.new("ShaderNodeLightPath")
    mix = nt.nodes.new("ShaderNodeMixRGB")
    mix.inputs[1].default_value = tuple(c ** 2.2 for c in light) + (1,)
    mix.inputs[2].default_value = tuple(c ** 2.2 for c in rgb) + (1,)
    nt.links.new(lp.outputs["Is Camera Ray"], mix.inputs[0])
    nt.links.new(mix.outputs[0], bg.inputs["Color"])


def build_street(closure=False):
    """closure=True adds the one puddle on the sidewalk that Sol slips in (clips 10 and 11); the kerb puddle stays."""
    sky_world(C["sky"])
    # the road in front (wet, dark) and the side street on the right
    box("ENV_road", "road", (0, -11.2, ROAD_Z - 0.1), (60, 18, 0.2))
    box("ENV_road_side", "road", (11.6, 12, ROAD_Z - 0.1), (14, 40, 0.2))
    for i in range(7):                                             # pale wet streaks, so the asphalt is not one flat tone
        box(f"ENV_road_sheen{i}", "road_l", (-10 + 3.6 * i, -5.6 - 0.9 * (i % 3), ROAD_Z + 0.002), (2.2, 0.16, 0.004))
    # the sidewalk: terracotta brick, with its pale stone kerb
    box("ENV_sidewalk", "brick", (-12.7, 0.5, -0.1), (34.6, 5.4, 0.2))
    box("ENV_kerb", "kerb", (-12.7, KERB - 0.09, -0.07), (34.6, 0.18, 0.18))
    box("ENV_kerb_side", "kerb", (4.69, 0.5, -0.07), (0.18, 5.76, 0.18))
    for i in range(13):
        box(f"ENV_brick_x{i}", "brick_d", (-12.7, KERB + 0.42 * (i + 0.5), 0.002), (34.6, 0.03, 0.004))
    for i in range(34):
        box(f"ENV_brick_y{i}", "brick_d", (-11.5 + 0.92 * i * 0.5, 0.5, 0.002), (0.03, 5.4, 0.004))
    # the kerb puddle on the road: ONE, in the gutter in front of Sol
    sphere("PRP_puddle", "puddle", (PUD[0], PUD[1], ROAD_Z + 0.004), (0.95, 0.50, 0.006))
    if closure:
        sphere("PRP_puddle_walk", "puddle", (PUD2[0], PUD2[1], 0.006), (0.50, 0.38, 0.006))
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
            rnd = random.Random(10 + i)                            # flowers and pastries on the sill inside the window
            for j in range(7):
                key = ("pink", "lilac", "mint", "butter", "marigold")[(j + i) % 5]
                sphere(f"ENV_win_item{i}{j}", key, (x - wd / 2 + 0.2 + j * (wd - 0.4) / 6, SHOP - 0.14, 1.02 + rnd.uniform(0, 0.10)),
                       (0.14, 0.05, 0.14 + rnd.uniform(0, 0.08)))
        else:
            sphere("ENV_door_knob", "butter", (x + 0.42, SHOP - 0.16, 1.55), (0.06, 0.06, 0.06))
    # the awning: red and cream stripes, sloping out over the sidewalk; blank
    for i in range(22):
        x = -7.6 + 0.55 * i
        box(f"ENV_awning_{i}", "red" if i % 2 == 0 else "cream", (x, SHOP - 0.85, 3.42), (0.55, 1.80, 0.07), rot=(D(-17), 0, 0))
        tri(f"ENV_awning_fringe{i}", "red" if i % 2 == 0 else "cream", (x - 0.275, SHOP - 1.71, 3.17), (x + 0.275, SHOP - 1.71, 3.17), (x, SHOP - 1.71, 2.93))
    # across the side street: pastel buildings and trees, for depth
    box("ENV_far_a", "far", (15.5, 6.0, 4.5), (6, 9, 9))
    box("ENV_far_b", "far2", (15.5, -2.5, 3.6), (6, 7.6, 7.2))
    box("ENV_far_c", "far", (-22, 5.2, 5.0), (10, 6, 10))
    for i, (x, y, h, r) in enumerate(((7.4, 6.4, 2.6, 1.5), (7.6, 12.0, 2.9, 1.7), (-13.4, 2.0, 2.8, 1.6))):
        cone(f"ENV_trunk_{i}", "trunk", (x, y, 0), 0.20, 0.15, h)
        sphere(f"ENV_canopy_{i}", "tree", (x, y, h + r * 0.6), (r, r, r * 0.95))
    # street furniture: two green lamp posts with blank bunting between them, the red hydrant, the marigold planter
    build_lamp("l", (-3.3, -1.75, 0))
    build_lamp("r", (3.7, -1.75, 0))
    build_bunting("a", (-3.3, -1.75, 4.05), (3.7, -1.75, 4.05), 0.55, 9, 0)
    h = empty("RIG_hydrant", (2.75, -1.55, 0))
    cone("PRP_hydrant", "hydrant", (0, 0, 0), 0.14, 0.12, 0.50, parent=h)
    sphere("PRP_hydrant_top", "hydrant", (0, 0, 0.52), (0.13, 0.13, 0.10), parent=h)
    cone("PRP_hydrant_arm", "hydrant", (-0.2, 0, 0.32), 0.05, 0.05, 0.40, rot=(0, D(90), 0), parent=h)
    build_planter((-1.75, -0.55, 0))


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
    return e


def build_splash(n=110, seed=5):
    """The one sheet of water the car throws from the kerb puddle onto Sol's shirt front (clip 2 only)."""
    rnd = random.Random(seed)
    drops = []
    for i in range(n):
        s = rnd.uniform(0.035, 0.06)
        o = sphere(f"FX_drop_{i}", "drop", (0, 0, -5), (s, s, s * 1.5), alpha=0.95)
        track(o, "location")
        drops.append({"o": o, "ph": rnd.random(), "sx": rnd.uniform(-1, 1), "tx": rnd.uniform(-1, 1), "tz": rnd.random(), "h": rnd.uniform(0.75, 1.25)})
    return drops


def splash(drops, t, t0, spread=0.55, flight=0.42):
    """Drops leave the puddle between t0 and t0 + spread and fly up and over the kerb onto the front of Sol's tee.
    Every drop lands on him; before and after, the drops are out of sight."""
    for d in drops:
        born = t0 + spread * d["ph"]
        u = (t - born) / flight
        if u < 0 or u > 1:
            d["o"].location = (0, 0, -5)
            continue
        x0, y0 = PUD[0] - 0.25 + 0.55 * d["sx"], PUD[1] + 0.12
        x1, y1, z1 = SOL[0] - 0.14 + 0.24 * d["tx"], SOL[1] - 0.33, 0.10 + 0.40 * d["tz"]
        d["o"].location = (lerp(x0, x1, u), lerp(y0, y1, u), lerp(ROAD_Z, z1, u) + 1.25 * d["h"] * 4 * u * (1 - u))


def stage(name, n, sun=(48, 0, -32), closure=False):
    new_scene(name, n)
    key = [o for o in S["sc"].objects if o.name.startswith("LGT_key")][0]
    key.rotation_euler = tuple(D(a) for a in sun)
    build_street(closure)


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
        w = box("PRP_water", "water", (0, WP * depth / 2 - 0.1, (WTOP - 1.40) / 2), (40, WP * depth + 0.3, WTOP + 1.40), alpha=0.50)
        w.visible_shadow = False
        box("PRP_water_top", "white", (0, WP * depth / 2 - 0.1, WTOP), (40, WP * depth + 0.3, 0.035), alpha=0.85).visible_shadow = False


def stage_weave(name, n, wet, sun=(38, 0, -30), depth=8):
    new_scene(name, n)
    key = [o for o in S["sc"].objects if o.name.startswith("LGT_key")][0]
    key.rotation_euler = tuple(D(a) for a in sun)
    key.data.energy = 1.7
    sky_world((0.99, 0.95, 0.80))
    build_weave(wet, depth=depth)
