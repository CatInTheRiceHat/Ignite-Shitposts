"""Scene kit for the 3D version of the wet-shirt film (2026-11-28). exec() this inside Blender, then base.py and clips.py
(render_clip.py does all three).

Elaine, 2026-11-28: "lets just pass on the painted vibe instead lets do like 3d the texture depends on what we're seeing
and sol we can make him like a plastic sort of texture". So this is no longer a gray skeleton for a painter: the render
IS the film. Differences from skeleton/rig.py:
  - new_scene() sets up the final look: EEVEE with ray-traced reflections, soft sun shadows, 1080 x 1920, 30 fps.
  - mat() builds a real surface for each palette key (SURF below): brick, wet asphalt, plaster, cloth, yarn, glass,
    water, car paint, painted metal, plastic.
  - build_sol() makes Sol felt: matte, soft, with a fleece's bumps (Elaine, later the same day: "can we also make
    sol's texture smth normal like felt"; the first sample had him glossy plastic).
  - "pbr" surfaces use photographed CC0 materials from assets/pbr/ (fetch_pbr.py), and the street is lit by a real
    sky ("make the scene realistic with the other textures as well as the water").
Motion is still keyed on every frame.

2026-11-28, later: rebuilt to Elaine's production guidelines (guidelines/style-2.5d-slice-of-life.md, sections 4 and 5):
  - every surface is toon-shaded: Shader to RGB into a three-step ramp whose edge is broken up by a brush noise, with
    violet-blue shadows and warm lights (_toon); water and glass stay reflective.
  - the set is painted, not photographed: "gouache" surfaces are a flat palette colour laid on in broad dabs, with a
    hand-wobbled brick or block pattern where there is one.
  - NO OUTLINES. Elaine, after sample v4: "i dont like the lineart", and her brief (../lineless-brief.md): zero
    lineart; shapes are separated by light and value: a warm rim, soft shading in crevices, strong light against
    plum-indigo shadow. make_ink() and outline() below are kept but nothing calls them.
  - Sol is matte with a warm rim; his emotion marks stay 3D (her answer the same day).
  - after rendering: a light Kuwahara brush pass that grows with distance, then paper grain over the whole frame.
"""
import bpy, bmesh, math, os

WF = os.path.normpath(os.path.join(RIG_DIR, "..", "..", ".."))
_EYES = os.path.join(WF, "assets", "sol-3d", "eyes")
if os.environ.get("SOL_EYES") != "working":
    _EYES = os.path.join(_EYES, "approved-2026-11-26")
SOL_BLEND = os.path.join(_EYES, "sol-eyes.blend")
exec(compile(open(os.path.join(_EYES, "eyes_rig.py")).read(), "eyes_rig.py", "exec"))

D = math.radians
FPS = int(os.environ.get("FPS", 24))             # the film is 24 fps; Sol and the props are posed on twos (12 a second)
STEP = 2                                         # hold each pose for this many frames; a clip may change S["step"] for a snap or a hold
S = {"sc": None, "keys": [], "anchors": {}}

# base palette (base.py replaces most of it)
C = {
    "tile": (0.66, 0.84, 0.82), "tile_d": (0.50, 0.72, 0.72), "grout": (0.95, 0.97, 0.96), "white": (0.97, 0.97, 0.95),
    "tub": (0.98, 0.98, 0.97), "steel": (0.74, 0.77, 0.80), "curtain": (0.99, 0.84, 0.36), "hem": (0.99, 0.97, 0.90),
    "water": (0.30, 0.58, 0.90), "air": (0.94, 0.98, 1.0), "duck": (0.99, 0.80, 0.22), "beak": (0.95, 0.47, 0.25),
    "coral": (0.93, 0.50, 0.42), "pink": (0.97, 0.66, 0.74), "mint": (0.62, 0.88, 0.74), "lilac": (0.74, 0.68, 0.92),
    "wood": (0.76, 0.54, 0.34), "floor": (0.86, 0.80, 0.70), "rug": (0.93, 0.50, 0.42), "leaf": (0.36, 0.62, 0.40),
    "sky": (0.99, 0.95, 0.80), "dark": (0.16, 0.18, 0.26), "towel": (0.33, 0.56, 0.84), "wall": (0.97, 0.91, 0.82),
}


QUALITY = os.environ.get("QUALITY", "final")          # "draft" renders fast for checking; "final" is the film


def new_scene(name, nframes):
    nframes = int(round(nframes * FPS / 30))
    sc = bpy.data.scenes.new(name)
    bpy.context.window.scene = sc
    sc.render.fps = FPS
    sc.frame_start, sc.frame_end = 1, nframes
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = 1080, 1920, 100
    sc.render.engine = 'BLENDER_EEVEE'
    ee = sc.eevee
    for attr, val in (("compositor_device", 'GPU'), ("compositor_precision", 'AUTO')):       # the brush pass runs on the graphics card
        try:
            setattr(sc.render, attr, val)
        except Exception:
            pass
    sc.render.use_motion_blur = False                             # guidelines 4: no 3D motion blur
    for attr, val in (("taa_render_samples", 12 if QUALITY == "draft" else 24), ("use_raytracing", os.environ.get("RAYTRACE", "1") == "1"),
                      ("ray_tracing_method", 'SCREEN'), ("use_shadows", True), ("shadow_ray_count", 2),
                      ("shadow_step_count", 6), ("use_fast_gi", False)):                         # toon shading needs no bounce light
        try:
            setattr(ee, attr, val)
        except Exception:
            pass
    try:
        ee.ray_tracing_options.resolution_scale = '2'
    except Exception:
        pass
    sc.view_settings.view_transform = 'Standard'
    try:
        sc.view_settings.look = 'None'
    except Exception:
        pass
    w = bpy.data.worlds.new("world3d")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs["Color"].default_value = (0.62, 0.60, 0.58, 1)
    w.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0
    sc.world = w
    sun_d = bpy.data.lights.new("LGT_key", 'SUN')
    sun_d.energy, sun_d.angle = 3.4, math.radians(7.0)
    sun_d.color = (1.0, 0.86, 0.66)                               # warm, low sun
    sun = bpy.data.objects.new("LGT_key", sun_d)
    sun.rotation_euler = (math.radians(50), 0, math.radians(-25))
    sc.collection.objects.link(sun)
    S.clear()
    S.update({"sc": sc, "keys": [], "anchors": {}, "step": STEP, "always": []})
    return sc


# How each palette key is surfaced. Keys not listed are smooth matte paint (roughness 0.55).
SURF = {}


def _tex_coords(nt, scale):
    """World-space position, scaled: a texture that keeps one size on every object, however the box was stretched."""
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (scale, scale, scale)
    nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
    return mp.outputs["Vector"]


def _bump(nt, b, height_out, strength, distance=0.02):
    bp = nt.nodes.new("ShaderNodeBump")
    bp.inputs["Strength"].default_value = strength
    bp.inputs["Distance"].default_value = distance
    nt.links.new(height_out, bp.inputs["Height"])
    nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])


PBR = os.path.join(WF, "assets", "pbr")


def _image(tex, which, data=False):
    path = os.path.join(PBR, tex, which + ".jpg")
    img = bpy.data.images.get(tex + "_" + which) or bpy.data.images.load(path)
    img.name = tex + "_" + which
    if data:
        img.colorspace_settings.name = 'Non-Color'
    return img


def _pbr_nodes(nt, vector, tex, size):
    """Three box-projected pictures of a photographed material (colour, roughness, height), repeating every `size`."""
    mp = nt.nodes.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (1.0 / size,) * 3
    nt.links.new(vector, mp.inputs["Vector"])
    out = {}
    for which, data in (("diff", False), ("rough", True), ("disp", True)):
        n = nt.nodes.new("ShaderNodeTexImage")
        n.image = _image(tex, which, data)
        n.projection, n.projection_blend = 'BOX', 0.2
        nt.links.new(mp.outputs["Vector"], n.inputs["Vector"])
        out[which] = n.outputs["Color"]
    return out


def _lin(rgb):
    return (rgb[0] ** 2.2, rgb[1] ** 2.2, rgb[2] ** 2.2, 1)


def _shade(rgb, k):
    return tuple(min(max(c * k, 0.0), 1.0) for c in rgb)


NO_TOON = ("water", "drop", "glass", "clearwater", "ice")
TOON = {"lo": 0.95, "hi": 1.55}       # how bright a white surface must be to count as half lit / fully lit (sky fill is about 0.5)


def _toon(m, shadow=(0.46, 0.38, 0.74), mid=(0.76, 0.68, 0.88), lit=(1.08, 1.0, 0.86), rim=None, brush=0.16, brush_scale=7.0,
          crevice=0.45, haze=None, glow=None):
    """Painterly toon shading for material m (guidelines 4): the light falling on the surface (Shader to RGB) picks one
    of three steps, shadow / half-light / light, and a brush noise pushes the edges about so they break up like dabs
    of paint. Shadows are the surface's own colour pushed toward violet-blue, never black. rim: a colour for a warm
    edge light on the lit side (Sol always has one)."""
    nt = m.node_tree
    b = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeBsdfPrincipled"), None)
    out = next((n for n in nt.nodes if n.bl_idname == "ShaderNodeOutputMaterial"), None)
    if b is None or out is None:
        return
    src = b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].links else None
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    dif.inputs["Color"].default_value = (1, 1, 1, 1)
    if b.inputs["Normal"].links:
        nt.links.new(b.inputs["Normal"].links[0].from_socket, dif.inputs["Normal"])
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    nt.links.new(dif.outputs["BSDF"], s2r.inputs["Shader"])
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(s2r.outputs["Color"], bw.inputs["Color"])
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value = brush_scale
    nz.inputs["Detail"].default_value = 3.0
    nz.inputs["Distortion"].default_value = 0.8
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
    light = mth('ADD', bw.outputs["Val"], mth('MULTIPLY', mth('SUBTRACT', nz.outputs["Fac"] if "Fac" in nz.outputs else nz.outputs[0], 0.5), brush * 2.2))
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
    nt.links.new(ramp.outputs["Color"], mul.inputs["B"])
    col = mul.outputs["Result"]
    if False and crevice:                                         # (the AO shader node reads as fully shut in this EEVEE: crevice shade is laid in by brushwork() from the AO pass instead)
        ao = nt.nodes.new("ShaderNodeAmbientOcclusion")
        ao.inputs["Distance"].default_value = 0.35
        ao.samples = 8
        aom = nt.nodes.new("ShaderNodeMix")
        aom.data_type, aom.blend_type = 'RGBA', 'MULTIPLY'
        aom.inputs["B"].default_value = (0.52, 0.42, 0.70, 1)
        nt.links.new(mth('MULTIPLY', mth('POWER', mth('SUBTRACT', 1.0, ao.outputs["AO"]), 1.3), crevice * 2.2, clamp=True), aom.inputs["Factor"])
        nt.links.new(col, aom.inputs["A"])
        col = aom.outputs["Result"]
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
        nt.links.new(mth('MULTIPLY', g, gs), ga.inputs["Factor"])
        nt.links.new(col, ga.inputs["A"])
        col = ga.outputs["Result"]
    if haze:                                                      # (colour, amount): far things sink into the warm air
        hz = nt.nodes.new("ShaderNodeMix")
        hz.data_type = 'RGBA'
        hz.inputs["Factor"].default_value = haze[1]
        hz.inputs["B"].default_value = _lin(haze[0])
        nt.links.new(col, hz.inputs["A"])
        col = hz.outputs["Result"]
    if rim:
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.22
        if b.inputs["Normal"].links:
            nt.links.new(b.inputs["Normal"].links[0].from_socket, lw.inputs["Normal"])
        edge = mth('MULTIPLY', mth('POWER', lw.outputs["Facing"], 2.5), mth('GREATER_THAN', fac, 0.30))
        add = nt.nodes.new("ShaderNodeMix")
        add.data_type, add.blend_type = 'RGBA', 'ADD'
        add.inputs["B"].default_value = tuple(rim) + (1,)
        nt.links.new(mth('MULTIPLY', edge, 0.55), add.inputs["Factor"])
        nt.links.new(col, add.inputs["A"])
        col = add.outputs["Result"]
    em = nt.nodes.new("ShaderNodeEmission")
    nt.links.new(col, em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    m["toon"] = True


def mat(key, alpha=1.0, rough=None):
    """Material for a palette key or an (r, g, b) tuple, surfaced as SURF says. Colours are display values."""
    rgb = C[key] if isinstance(key, str) else key
    sf = dict(SURF.get(key, {})) if isinstance(key, str) else {}
    name = "M3_%s_%s" % (key if isinstance(key, str) else "%.2f_%.2f_%.2f" % rgb, alpha)
    m = bpy.data.materials.get(name)
    if m:
        return m
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    kind = sf.get("kind", "paint")
    b.inputs["Base Color"].default_value = _lin(rgb)
    b.inputs["Roughness"].default_value = rough if rough is not None else sf.get("rough", 0.55)
    b.inputs["Metallic"].default_value = sf.get("metal", 0.0)
    b.inputs["Coat Weight"].default_value = sf.get("coat", 0.0)
    b.inputs["Coat Roughness"].default_value = 0.08
    if kind == "gouache":                                 # painted: a flat colour laid on in broad dabs; a wobbly drawn pattern on top
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        dab = nt.nodes.new("ShaderNodeTexNoise")
        dab.inputs["Scale"].default_value = sf.get("dab_scale", 1.3)
        dab.inputs["Detail"].default_value = 2.5
        dab.inputs["Distortion"].default_value = 0.6
        nt.links.new(geo.outputs["Position"], dab.inputs["Vector"])
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = sf.get("streak", (2.0, 9.0, 9.0))
        nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
        stk = nt.nodes.new("ShaderNodeTexNoise")
        stk.inputs["Scale"].default_value = 1.6
        stk.inputs["Detail"].default_value = 3.0
        nt.links.new(mp.outputs["Vector"], stk.inputs["Vector"])
        amt = sf.get("dab", 0.14)
        tone = nt.nodes.new("ShaderNodeMix")                  # dabs run from a cooler, darker mix of the colour to a warmer, lighter one
        tone.data_type = 'RGBA'
        tone.inputs["A"].default_value = _lin(_shade((rgb[0] * 0.97, rgb[1] * 0.97, rgb[2] * 1.03), 1 - amt))
        tone.inputs["B"].default_value = _lin(_shade((rgb[0] * 1.02, rgb[1] * 1.0, rgb[2] * 0.96), 1 + amt * 0.8))
        mixf = nt.nodes.new("ShaderNodeMath")
        mixf.operation, mixf.use_clamp = 'ADD', True
        hf = nt.nodes.new("ShaderNodeMath")
        hf.operation = 'MULTIPLY'
        hf.inputs[1].default_value = 0.45
        nt.links.new(stk.outputs["Fac"], hf.inputs[0])
        sm_ = nt.nodes.new("ShaderNodeMath")
        sm_.operation = 'MULTIPLY'
        sm_.inputs[1].default_value = 0.75
        nt.links.new(dab.outputs["Fac"], sm_.inputs[0])
        nt.links.new(sm_.outputs[0], mixf.inputs[0])
        nt.links.new(hf.outputs[0], mixf.inputs[1])
        nt.links.new(mixf.outputs[0], tone.inputs["Factor"])
        col = tone.outputs["Result"]
        if sf.get("pattern"):                                 # bricks or blocks, drawn a little unevenly
            wob = nt.nodes.new("ShaderNodeTexNoise")
            wob.inputs["Scale"].default_value = 2.2
            nt.links.new(geo.outputs["Position"], wob.inputs["Vector"])
            wv = nt.nodes.new("ShaderNodeVectorMath")
            wv.operation = 'SCALE'
            wv.inputs["Scale"].default_value = sf.get("wobble", 0.05)
            nt.links.new(wob.outputs["Color"], wv.inputs[0])
            ad = nt.nodes.new("ShaderNodeVectorMath")
            ad.operation = 'ADD'
            nt.links.new(geo.outputs["Position"], ad.inputs[0])
            nt.links.new(wv.outputs["Vector"], ad.inputs[1])
            br = nt.nodes.new("ShaderNodeTexBrick")
            bw_, bh_ = sf.get("brick", (0.46, 0.23))
            br.offset = 0.5
            br.inputs["Color1"].default_value = (1, 1, 1, 1)
            br.inputs["Color2"].default_value = (0.80, 0.78, 0.82, 1)      # some bricks a shade darker
            br.inputs["Mortar"].default_value = _lin(sf.get("mortar", (1.0, 0.93, 0.80))) if sf.get("mortar_abs") else sf.get("mortar_mul", (1.30, 1.22, 1.10, 1))
            br.inputs["Scale"].default_value = 1.0
            br.inputs["Mortar Size"].default_value = sf.get("joint", 0.012)
            br.inputs["Mortar Smooth"].default_value = 0.35
            br.inputs["Bias"].default_value = -0.3
            br.inputs["Brick Width"].default_value = bw_
            br.inputs["Row Height"].default_value = bh_
            nt.links.new(ad.outputs["Vector"], br.inputs["Vector"])
            pm = nt.nodes.new("ShaderNodeMix")
            pm.data_type, pm.blend_type = 'RGBA', 'MULTIPLY'
            pm.inputs["Factor"].default_value = 1.0
            nt.links.new(col, pm.inputs["A"])
            nt.links.new(br.outputs["Color"], pm.inputs["B"])
            col = pm.outputs["Result"]
        if sf.get("grad") or sf.get("wear"):                  # no flat fills: a slow change of colour with height, grime along the foot
            sepz = nt.nodes.new("ShaderNodeSeparateXYZ")
            nt.links.new(geo.outputs["Position"], sepz.inputs[0])
            if sf.get("grad"):
                z0, z1, amt_g = sf["grad"]                    # from height z0 to z1 the colour lifts by amt_g (warmer and lighter upward)
                gr_ = nt.nodes.new("ShaderNodeMapRange")
                gr_.inputs["From Min"].default_value, gr_.inputs["From Max"].default_value = z0, z1
                gr_.inputs["To Min"].default_value, gr_.inputs["To Max"].default_value = 1.0 - amt_g, 1.0 + amt_g * 0.6
                nt.links.new(sepz.outputs["Z"], gr_.inputs["Value"])
                gm = nt.nodes.new("ShaderNodeMix")
                gm.data_type, gm.blend_type = 'RGBA', 'MULTIPLY'
                gm.inputs["Factor"].default_value = 1.0
                cmb = nt.nodes.new("ShaderNodeCombineColor")
                for k in range(3):
                    nt.links.new(gr_.outputs["Result"], cmb.inputs[k])
                nt.links.new(col, gm.inputs["A"])
                nt.links.new(cmb.outputs[0], gm.inputs["B"])
                col = gm.outputs["Result"]
            if sf.get("wear"):
                zw, hw = sf["wear"]                           # wear from height zw up to zw + hw, broken by the dabs
                wr = nt.nodes.new("ShaderNodeMapRange")
                wr.inputs["From Min"].default_value, wr.inputs["From Max"].default_value = zw, zw + hw
                wr.inputs["To Min"].default_value, wr.inputs["To Max"].default_value = 1.0, 0.0
                nt.links.new(sepz.outputs["Z"], wr.inputs["Value"])
                wf = nt.nodes.new("ShaderNodeMath")
                wf.operation, wf.use_clamp = 'MULTIPLY', True
                nt.links.new(wr.outputs["Result"], wf.inputs[0])
                nt.links.new(stk.outputs["Fac"], wf.inputs[1])
                wm = nt.nodes.new("ShaderNodeMix")
                wm.data_type, wm.blend_type = 'RGBA', 'MULTIPLY'
                wm.inputs["B"].default_value = (0.62, 0.55, 0.62, 1)
                wsc = nt.nodes.new("ShaderNodeMath")
                wsc.operation, wsc.use_clamp = 'MULTIPLY', True
                wsc.inputs[1].default_value = 1.5
                nt.links.new(wf.outputs[0], wsc.inputs[0])
                nt.links.new(wsc.outputs[0], wm.inputs["Factor"])
                nt.links.new(col, wm.inputs["A"])
                col = wm.outputs["Result"]
        nt.links.new(col, b.inputs["Base Color"])
        _bump(nt, b, stk.outputs["Fac"], 0.25, 0.02)           # the dabs lean a little, so the light breaks on them
    elif kind == "glow":                                  # a window with a warm room behind it: light from inside, the street reflected on the glass
        tc = nt.nodes.new("ShaderNodeTexCoord")               # the pane is a unit box stretched to size: its own space runs -0.5 .. 0.5
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs[0])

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
        across = sep.outputs["X"] if sf.get("across", "x") == "x" else sep.outputs["Y"]
        up = mth('ADD', sep.outputs["Z"], 0.5, clamp=True)                       # 0 at the sill .. 1 at the top
        room = nt.nodes.new("ShaderNodeMix")                                     # lamp-warm low in the room, dusky amber up by the ceiling
        room.data_type = 'RGBA'
        room.inputs["A"].default_value = _lin((1.0, 0.80, 0.42))
        room.inputs["B"].default_value = _lin((0.80, 0.46, 0.30))
        nt.links.new(mth('POWER', up, 0.8), room.inputs["Factor"])
        nzr = nt.nodes.new("ShaderNodeTexNoise")                                 # soft shapes of things inside
        nzr.inputs["Scale"].default_value = 1.7
        nzr.inputs["Detail"].default_value = 1.5
        nt.links.new(tc.outputs["Object"], nzr.inputs["Vector"])
        dim = nt.nodes.new("ShaderNodeMix")
        dim.data_type, dim.blend_type = 'RGBA', 'MULTIPLY'
        dim.inputs["B"].default_value = (0.70, 0.56, 0.52, 1)
        soft = nt.nodes.new("ShaderNodeMapRange")
        soft.interpolation_type = 'SMOOTHSTEP'
        soft.inputs["From Min"].default_value, soft.inputs["From Max"].default_value = 0.48, 0.70
        soft.inputs["To Min"].default_value, soft.inputs["To Max"].default_value = 0.0, 0.30
        nt.links.new(nzr.outputs["Fac"], soft.inputs["Value"])
        nt.links.new(soft.outputs["Result"], dim.inputs["Factor"])
        nt.links.new(room.outputs["Result"], dim.inputs["A"])
        # the reveal: the top and one side of the pane sit in the wall's shade, which is what makes it read as set back
        edge = mth('MAXIMUM', mth('DIVIDE', mth('SUBTRACT', up, 0.86), 0.14, clamp=True), mth('DIVIDE', mth('SUBTRACT', -0.40, across), 0.10, clamp=True))
        shd = nt.nodes.new("ShaderNodeMix")
        shd.data_type, shd.blend_type = 'RGBA', 'MULTIPLY'
        shd.inputs["B"].default_value = (0.50, 0.40, 0.62, 1)
        nt.links.new(mth('MULTIPLY', edge, 0.8), shd.inputs["Factor"])
        nt.links.new(dim.outputs["Result"], shd.inputs["A"])
        # soft reflections of the evening sky: two slanting bands
        band = mth('ADD', mth('MULTIPLY', across, 1.0), mth('MULTIPLY', sep.outputs["Z"], 0.55))
        b1 = mth('SUBTRACT', 1.0, mth('DIVIDE', mth('ABSOLUTE', mth('SUBTRACT', band, 0.12)), 0.10), clamp=True)
        b2 = mth('SUBTRACT', 1.0, mth('DIVIDE', mth('ABSOLUTE', mth('SUBTRACT', band, 0.34)), 0.035), clamp=True)
        ref = nt.nodes.new("ShaderNodeMix")
        ref.data_type = 'RGBA'
        ref.inputs["B"].default_value = _lin((0.86, 0.90, 1.0))
        nt.links.new(mth('MULTIPLY', mth('MAXIMUM', b1, b2), 0.32), ref.inputs["Factor"])
        nt.links.new(shd.outputs["Result"], ref.inputs["A"])
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Strength"].default_value = sf.get("strength", 1.25)
        nt.links.new(ref.outputs["Result"], em.inputs["Color"])
        nt.links.new(em.outputs["Emission"], nt.nodes["Material Output"].inputs["Surface"])
        m["toon"] = True
    elif kind == "flat":                                  # a flat painted shape with no shading (2D splash, smears, road paint): colour and alpha only
        em = nt.nodes.new("ShaderNodeEmission")
        em.inputs["Color"].default_value = _lin(rgb)
        em.inputs["Strength"].default_value = sf.get("strength", 1.0)
        tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        mxs = nt.nodes.new("ShaderNodeMixShader")
        mxs.inputs[0].default_value = sf.get("alpha", 1.0)
        if sf.get("worn"):                                # broken, as if painted long ago or dragged with a dry brush
            geo = nt.nodes.new("ShaderNodeNewGeometry")
            mp = nt.nodes.new("ShaderNodeMapping")
            mp.inputs["Scale"].default_value = sf.get("worn_scale", (3.0, 14.0, 6.0))
            nt.links.new(geo.outputs["Position"], mp.inputs["Vector"])
            nzw = nt.nodes.new("ShaderNodeTexNoise")
            nzw.inputs["Scale"].default_value = 2.0
            nzw.inputs["Detail"].default_value = 4.0
            nt.links.new(mp.outputs["Vector"], nzw.inputs["Vector"])
            mrw = nt.nodes.new("ShaderNodeMapRange")
            mrw.inputs["From Min"].default_value, mrw.inputs["From Max"].default_value = 0.42, 0.60
            mrw.inputs["To Min"].default_value, mrw.inputs["To Max"].default_value = 0.0, sf.get("alpha", 1.0)
            nt.links.new(nzw.outputs["Fac"], mrw.inputs["Value"])
            nt.links.new(mrw.outputs["Result"], mxs.inputs[0])
        nt.links.new(tr.outputs[0], mxs.inputs[1])
        nt.links.new(em.outputs[0], mxs.inputs[2])
        nt.links.new(mxs.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
        m.surface_render_method = 'BLENDED'
        m["toon"] = True
    elif kind == "pbr":                                   # a photographed material, in world space so it keeps one size
        geo = nt.nodes.new("ShaderNodeNewGeometry")
        px = _pbr_nodes(nt, geo.outputs["Position"], sf["tex"], sf.get("size", 1.0))
        hs = nt.nodes.new("ShaderNodeHueSaturation")
        hs.inputs["Saturation"].default_value = sf.get("sat", 1.0)
        hs.inputs["Value"].default_value = sf.get("value", 1.0)
        nt.links.new(px["diff"], hs.inputs["Color"])
        col = hs.outputs["Color"]
        if sf.get("tint"):                                # keep the photograph's light and dark, take the colour from the palette
            mx = nt.nodes.new("ShaderNodeMix")
            mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
            mx.inputs["Factor"].default_value = 1.0
            mx.inputs["B"].default_value = _lin(rgb)
            nt.links.new(col, mx.inputs["A"])
            col = mx.outputs["Result"]
        nt.links.new(col, b.inputs["Base Color"])
        rm = nt.nodes.new("ShaderNodeMath")
        rm.operation, rm.use_clamp = 'MULTIPLY', True
        rm.inputs[1].default_value = sf.get("rough", 1.0)
        nt.links.new(px["rough"], rm.inputs[0])
        rough_out = rm.outputs[0]
        if sf.get("wet"):                                 # after rain: big soft patches where the surface is still wet and shines
            nz = nt.nodes.new("ShaderNodeTexNoise")
            nz.inputs["Scale"].default_value = sf.get("wet_scale", 0.45)
            nz.inputs["Detail"].default_value = 3.0
            nt.links.new(geo.outputs["Position"], nz.inputs["Vector"])
            mr = nt.nodes.new("ShaderNodeMapRange")
            mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.40, 0.62
            mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = sf["wet"], 1.0
            nt.links.new(nz.outputs["Fac"], mr.inputs["Value"])
            wm = nt.nodes.new("ShaderNodeMath")
            wm.operation = 'MULTIPLY'
            nt.links.new(rough_out, wm.inputs[0])
            nt.links.new(mr.outputs["Result"], wm.inputs[1])
            rough_out = wm.outputs[0]
        nt.links.new(rough_out, b.inputs["Roughness"])
        _bump(nt, b, px["disp"], sf.get("bump", 0.5), sf.get("bump_dist", 0.02))
        b.inputs["Sheen Weight"].default_value = sf.get("sheen", 0.0)
    elif kind == "brick":                                 # terracotta pavers with pale mortar, seen from above
        v = _tex_coords(nt, 1.0)
        br = nt.nodes.new("ShaderNodeTexBrick")
        br.offset, br.squash = 0.5, 1.0
        br.inputs["Color1"].default_value = _lin(rgb)
        br.inputs["Color2"].default_value = _lin(_shade(rgb, 0.90))
        br.inputs["Mortar"].default_value = _lin(sf.get("mortar", (0.93, 0.84, 0.72)))
        br.inputs["Scale"].default_value = 1.0
        br.inputs["Mortar Size"].default_value = 0.012
        br.inputs["Mortar Smooth"].default_value = 0.2
        br.inputs["Brick Width"].default_value = 0.46
        br.inputs["Row Height"].default_value = 0.23
        nt.links.new(v, br.inputs["Vector"])
        nt.links.new(br.outputs["Color"], b.inputs["Base Color"])
        _bump(nt, b, br.outputs["Fac"], -0.35, 0.01)
        b.inputs["Roughness"].default_value = 0.78
    elif kind == "asphalt":                               # wet road: dark, fine grain, patches of shine
        v = _tex_coords(nt, 1.0)
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 90.0
        nt.links.new(v, nz.inputs["Vector"])
        _bump(nt, b, nz.outputs["Fac"], 0.25, 0.005)
        big = nt.nodes.new("ShaderNodeTexNoise")
        big.inputs["Scale"].default_value = 0.55
        nt.links.new(v, big.inputs["Vector"])
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = 0.42, 0.62
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = 0.10, 0.42
        nt.links.new(big.outputs["Fac"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    elif kind == "plaster":                               # painted shop wall: soft, a little uneven
        v = _tex_coords(nt, 1.0)
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 14.0
        nt.links.new(v, nz.inputs["Vector"])
        _bump(nt, b, nz.outputs["Fac"], 0.10, 0.01)
        b.inputs["Roughness"].default_value = 0.85
    elif kind in ("cloth", "yarn"):                       # woven cotton / a thick cotton yarn
        v = _tex_coords(nt, 1.0)
        if kind == "cloth":
            w1, w2 = nt.nodes.new("ShaderNodeTexWave"), nt.nodes.new("ShaderNodeTexWave")
            for wv, d in ((w1, 'X'), (w2, 'Z')):
                wv.bands_direction = d
                wv.inputs["Scale"].default_value = sf.get("weave", 55.0)
                nt.links.new(v, wv.inputs["Vector"])
            mx = nt.nodes.new("ShaderNodeMath")
            mx.operation = 'MAXIMUM'
            nt.links.new(w1.outputs["Fac"], mx.inputs[0])
            nt.links.new(w2.outputs["Fac"], mx.inputs[1])
            _bump(nt, b, mx.outputs[0], 0.5, 0.004)
        else:
            nz = nt.nodes.new("ShaderNodeTexNoise")
            nz.inputs["Scale"].default_value = 26.0
            nz.inputs["Detail"].default_value = 6.0
            nt.links.new(v, nz.inputs["Vector"])
            _bump(nt, b, nz.outputs["Fac"], 0.55, 0.02)
        b.inputs["Roughness"].default_value = 0.92
        b.inputs["Sheen Weight"].default_value = 0.35
    elif kind == "water":                                 # standing water: dark underneath, a mirror on top
        b.inputs["Base Color"].default_value = _lin(sf.get("under", (0.10, 0.11, 0.13)))
        b.inputs["Roughness"].default_value = 0.015
        b.inputs["Specular IOR Level"].default_value = 1.0
        b.inputs["IOR"].default_value = 1.33
        b.inputs["Coat Weight"].default_value = 1.0
        b.inputs["Coat Roughness"].default_value = 0.0
    elif kind == "drop":                                  # flying water: clear, a bright edge where it catches the light
        b.inputs["Base Color"].default_value = _lin((0.70, 0.85, 0.97))
        b.inputs["Roughness"].default_value = 0.05
        b.inputs["Specular IOR Level"].default_value = 0.6
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.35
        mr = nt.nodes.new("ShaderNodeMapRange")
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = 0.10, 0.70
        nt.links.new(lw.outputs["Facing"], mr.inputs["Value"])
        nt.links.new(mr.outputs["Result"], b.inputs["Alpha"])
        m.surface_render_method = 'DITHERED'
    elif kind == "clearwater":                            # the water in the close-ups: clear with a faint blue, you see the yarns through it
        b.inputs["Base Color"].default_value = _lin((0.72, 0.90, 1.0))
        b.inputs["Roughness"].default_value = 0.03
        b.inputs["Specular IOR Level"].default_value = 0.9
        b.inputs["Alpha"].default_value = sf.get("alpha", 0.24)
        m.surface_render_method = 'BLENDED'
        m.use_backface_culling = True
        try:
            m.use_transparency_overlap = False
        except Exception:
            pass
    elif kind == "ice":                                   # the clear block on the cafe tray, at street size
        b.inputs["Base Color"].default_value = _lin((0.84, 0.95, 1.0))
        b.inputs["Roughness"].default_value = 0.04
        b.inputs["Specular IOR Level"].default_value = 0.9
        b.inputs["Alpha"].default_value = 0.42
        m.surface_render_method = 'DITHERED'
    elif kind == "snow":                                  # crushed ice: white, with a wet sparkle
        b.inputs["Base Color"].default_value = _lin((0.96, 0.98, 1.0))
        b.inputs["Roughness"].default_value = 0.28
        b.inputs["Subsurface Weight"].default_value = 0.4
        b.inputs["Subsurface Radius"].default_value = (0.02, 0.02, 0.02)
        b.inputs["Coat Weight"].default_value = 0.5
    elif kind == "wood":                                  # varnished oak: long soft grain
        v = _tex_coords(nt, 1.0)
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (30.0, 3.0, 30.0)
        nt.links.new(v, mp.inputs["Vector"])
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = 3.0
        nz.inputs["Detail"].default_value = 3.0
        nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"])
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = 'RGBA'
        mx.inputs["A"].default_value = _lin(_shade(rgb, 0.80))
        mx.inputs["B"].default_value = _lin(_shade(rgb, 1.12))
        nt.links.new(nz.outputs["Fac"], mx.inputs["Factor"])
        nt.links.new(mx.outputs["Result"], b.inputs["Base Color"])
        b.inputs["Roughness"].default_value = 0.32
        b.inputs["Coat Weight"].default_value = 0.4
    elif kind == "glass":
        b.inputs["Roughness"].default_value = 0.06
        b.inputs["Specular IOR Level"].default_value = 0.7
    elif kind == "plastic":
        b.inputs["Roughness"].default_value = sf.get("rough", 0.22)
        b.inputs["Coat Weight"].default_value = sf.get("coat", 0.6)
    if alpha < 1.0:
        b.inputs["Alpha"].default_value = alpha
        m.surface_render_method = 'BLENDED'
    elif kind not in NO_TOON and m.surface_render_method != 'BLENDED' and not m.get("toon"):
        _toon(m, **sf.get("toon", {}))
    return m


def link(o, parent=None):
    S["sc"].collection.objects.link(o)
    if parent:
        o.parent = parent
    return o


def empty(name, loc=(0, 0, 0), parent=None, rot=(0, 0, 0)):
    o = bpy.data.objects.new(name, None)
    o.empty_display_size = 0.1
    o.location, o.rotation_euler = loc, rot
    return link(o, parent)


def mesh_obj(name, bm, key, loc=(0, 0, 0), scale=(1, 1, 1), rot=(0, 0, 0), parent=None, smooth=True, alpha=1.0):
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    o = bpy.data.objects.new(name, me)
    o.location, o.scale, o.rotation_euler = loc, scale, rot
    me.materials.append(mat(key, alpha))
    return link(o, parent)


def sphere(name, key, loc, scale, parent=None, rot=(0, 0, 0), alpha=1.0):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=1.0)
    return mesh_obj(name, bm, key, loc, scale, rot, parent, alpha=alpha)


def cone(name, key, loc, r1, r2, depth, parent=None, scale=(1, 1, 1), rot=(0, 0, 0), smooth=True, alpha=1.0):
    """Cone/cylinder with its BASE at the object origin, pointing +Z."""
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=32, radius1=r1, radius2=r2, depth=depth)
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0, depth / 2))
    return mesh_obj(name, bm, key, loc, scale, rot, parent, smooth, alpha)


def box(name, key, loc, size, parent=None, rot=(0, 0, 0), alpha=1.0):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    return mesh_obj(name, bm, key, loc, size, rot, parent, smooth=False, alpha=alpha)


def overlay_plane(name, image, loc, size, rot=(D(90), 0, 0), parent=None):
    """A flat plane carrying a PNG (with alpha) from overlays/art/. Hidden in the skeleton render; render_clip.py's
    "ovl" mode renders each one alone, so the lettering can be laid over the painted clip in exactly this
    perspective. size = (width, height) in metres; by default it stands upright facing the camera (-Y)."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=0.5)
    uv = bm.loops.layers.uv.new("uv")
    for f in bm.faces:
        for l in f.loops:
            l[uv].uv = (l.vert.co.x + 0.5, l.vert.co.y + 0.5)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    o = bpy.data.objects.new("OVL_" + name, me)
    o.location, o.rotation_euler, o.scale = loc, rot, (size[0], size[1], 1)
    m = bpy.data.materials.new("OVLMAT_" + name)
    m.use_nodes = True
    nt = m.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = bpy.data.images.load(os.path.join(RIG_DIR, "..", "overlays", "art", image))
    tex.image.alpha_mode = 'STRAIGHT'
    em = nt.nodes.new("ShaderNodeEmission")
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    m.surface_render_method = 'BLENDED'
    me.materials.append(m)
    o.hide_render = True
    return link(o, parent)


def anchor(name, loc):
    """Remember a world point; render_clip.py writes where it lands on screen (for pop-up labels)."""
    S["anchors"][name] = tuple(loc)


def torus(name, key, loc, R, r, parent=None, rot=(0, 0, 0), scale=(1, 1, 1)):
    """Ring lying flat (its hole points up +Z) around the object origin."""
    bm = bmesh.new()
    U, V = 32, 12
    vs = [[bm.verts.new(((R + r * math.cos(2 * math.pi * j / V)) * math.cos(2 * math.pi * i / U),
                         (R + r * math.cos(2 * math.pi * j / V)) * math.sin(2 * math.pi * i / U),
                         r * math.sin(2 * math.pi * j / V))) for j in range(V)] for i in range(U)]
    for i in range(U):
        for j in range(V):
            bm.faces.new((vs[i][j], vs[(i + 1) % U][j], vs[(i + 1) % U][(j + 1) % V], vs[i][(j + 1) % V]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    return mesh_obj(name, bm, key, loc, scale, rot, parent)


def shape_keys(o, shapes):
    """Give mesh object o one shape key per entry of shapes {name: fn(co) -> (dx, dy, dz)}. Returns {name: key}.
    set_shape() sets and keys a value; values are keyed on every frame like everything else."""
    o.shape_key_add(name="Basis")
    out = {}
    for name, fn in shapes.items():
        kb = o.shape_key_add(name=name)
        kb.slider_min, kb.slider_max = -3.0, 3.0
        for i, v in enumerate(o.data.vertices):
            d = fn(v.co)
            kb.data[i].co = (v.co.x + d[0], v.co.y + d[1], v.co.z + d[2])
        out[name] = kb
    return out


def set_shape(kb, value, f):
    kb.value = value
    kb.keyframe_insert("value", frame=f)


# ---------------- Sol: the approved separate-eyes model ----------------
def build_sol(loc, yaw):
    with bpy.data.libraries.load(SOL_BLEND) as (src, dst):
        dst.collections = ["SOL"]
    coll = dst.collections[0]
    S["sc"].collection.children.link(coll)
    objs = {o.name.split(".")[0]: o for o in coll.all_objects}
    root, body = objs["RIG_Sol"], objs["RIG_Sol_body"]
    root.location, root.rotation_euler = loc, (0, 0, D(yaw))
    eyes = find_eyes(coll.all_objects)
    wet_socks = []
    for o in coll.all_objects:                                   # felt: matte, soft sheen, a fleece's bumps; his own colours and face art
        if o.type != 'MESH':
            continue
        for mt in o.data.materials:
            if not mt or not mt.use_nodes or mt.get("felt"):
                if mt and mt.get("felt") and mt.node_tree.nodes.get("solwet"):
                    wet_socks.append(mt.node_tree.nodes["solwet"].outputs[0])
                continue
            nt = mt.node_tree
            body_mat = mt.name.split(".")[0] in ("SOL_front_noeyes", "SOL_back_shade", "SOL_limb")
            for nd in list(nt.nodes):
                if nd.bl_idname != "ShaderNodeBsdfPrincipled":
                    continue
                nd.inputs["Coat Weight"].default_value = 0.0
                nd.inputs["Specular IOR Level"].default_value = 0.15 if body_mat else 0.0
                if not body_mat:
                    nd.inputs["Roughness"].default_value = 1.0
                nd.inputs["Sheen Weight"].default_value = 1.0 if body_mat else 0.5
                nd.inputs["Sheen Roughness"].default_value = 0.55
                tc = nt.nodes.new("ShaderNodeTexCoord")
                limb = mt.name.split(".")[0] == "SOL_limb"
                fz = nt.nodes.new("ShaderNodeTexNoise")                    # soft, matte, a little uneven like felt: no shine anywhere
                fz.inputs["Scale"].default_value = 60.0
                fz.inputs["Detail"].default_value = 2.0
                nt.links.new(tc.outputs["Object"], fz.inputs["Vector"])
                _bump(nt, nd, fz.outputs["Fac"], 0.12, 0.004)
                rough = 1.0
                if body_mat and mt.name.split(".")[0] != "SOL_limb":
                    # wet felt: dark blotches on his front, on the side the splash comes from. "solwet" 0 = dry .. 1 = soaked spots
                    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
                    nt.links.new(tc.outputs["Object"], sep.inputs[0])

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
                    nz = nt.nodes.new("ShaderNodeTexNoise")
                    nz.inputs["Scale"].default_value = 11.0
                    nz.inputs["Detail"].default_value = 2.0
                    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
                    front = mth('DIVIDE', mth('SUBTRACT', 0.06, sep.outputs["Y"]), 0.16, clamp=True)
                    low = mth('DIVIDE', mth('SUBTRACT', 0.62, sep.outputs["Z"]), 0.22, clamp=True)
                    side = mth('DIVIDE', mth('SUBTRACT', mth('ABSOLUTE', mth('SUBTRACT', sep.outputs["X"], 0.03)), 0.19), 0.08, clamp=True)   # either side of his face, never on the cream
                    region = mth('MULTIPLY', mth('MULTIPLY', front, low), side)
                    wv = nt.nodes.new("ShaderNodeValue")
                    wv.name = wv.label = "solwet"
                    wv.outputs[0].default_value = 0.0
                    thr = mth('SUBTRACT', 0.80, mth('MULTIPLY', mth('MULTIPLY', wv.outputs[0], region), 0.34))    # lower threshold = more blotches
                    blot = mth('DIVIDE', mth('SUBTRACT', nz.outputs["Fac"], thr), 0.05, clamp=True)
                    blot = mth('MULTIPLY', blot, mth('GREATER_THAN', wv.outputs[0], 0.001))
                    src = nd.inputs["Base Color"].links[0].from_socket if nd.inputs["Base Color"].links else None
                    dk = nt.nodes.new("ShaderNodeMix")
                    dk.data_type, dk.blend_type = 'RGBA', 'MULTIPLY'
                    dk.inputs["B"].default_value = (0.50, 0.52, 0.66, 1)
                    if src:
                        nt.links.new(src, dk.inputs["A"])
                    else:
                        dk.inputs["A"].default_value = nd.inputs["Base Color"].default_value
                    nt.links.new(blot, dk.inputs["Factor"])
                    nt.links.new(dk.outputs["Result"], nd.inputs["Base Color"])
                    rr = nt.nodes.new("ShaderNodeMapRange")
                    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = 1.0, 0.55
                    nt.links.new(blot, rr.inputs["Value"])
                    nt.links.new(rr.outputs["Result"], nd.inputs["Roughness"])
                    wet_socks.append(wv.outputs[0])
                else:
                    nd.inputs["Roughness"].default_value = rough
            if not mt.get("toon"):
                nm_ = mt.name.split(".")[0]
                if nm_.startswith("SOL_eye") or nm_.startswith("SOL_gloom"):
                    _toon(mt, shadow=(0.92, 0.90, 1.0), mid=(0.97, 0.96, 1.0), lit=(1.0, 1.0, 1.0), brush=0.0)    # his eyes are flat marks: almost no shading
                elif body_mat:
                    _toon(mt, shadow=(0.62, 0.50, 0.80), mid=(0.86, 0.78, 0.90), lit=(1.0, 0.97, 0.92), rim=(1.0, 0.74, 0.44), brush=0.14, brush_scale=9.0,
                          crevice=0.25, glow=((1.0, 0.72, 0.30), 0.14, 0.0, -0.20, 0.34, 0.42) if nm_ == "SOL_front_noeyes" else None)
                else:
                    _toon(mt, shadow=(0.74, 0.64, 0.86), mid=(0.90, 0.86, 0.95), brush=0.14, brush_scale=30.0, crevice=0.0)   # the 3D emotion marks: gently stepped, a gouache tooth
            mt["felt"] = True
    # lineless marks: a mark made of a navy edge and a coloured fill gets its edge painted in the fill's colour
    for mobjs in eyes["marks"].values():
        for o in mobjs:
            if o.type == 'MESH' and len(o.data.materials) >= 2 and o.data.materials[0].name.split(".")[0] == "SOL_eye_navy":
                o.data.materials[0] = o.data.materials[1]
    # his flame tips can sway: two shapes that push the top of the body sideways and forward, more the higher up
    bmesh_ = [c for c in body.children if c.type == 'MESH' and c.name.split(".")[0] == "SOL_body"][0]
    import numpy as np
    me = bmesh_.data
    nv = len(me.vertices)
    base = np.empty(nv * 3)
    me.vertices.foreach_get("co", base)
    base = base.reshape(nv, 3)
    wgt = np.clip((base[:, 2] - 0.56) / 0.44, 0.0, 1.0) ** 1.8
    bmesh_.shape_key_add(name="Basis")
    tips = {}
    for nm_k, axis in (("tip_side", 0), ("tip_fwd", 1)):
        kb = bmesh_.shape_key_add(name=nm_k)
        kb.slider_min, kb.slider_max = -3.0, 3.0
        co = base.copy()
        co[:, axis] += 0.10 * wgt
        kb.data.foreach_set("co", co.ravel())
        tips[nm_k] = kb
    sol = {"root": root, "body": body, "arm_l": objs["RIG_Sol_arm_L"], "arm_r": objs["RIG_Sol_arm_R"], "eyes": eyes,
           "wet": wet_socks, "tips": tips}
    track(root, "rotation_euler", "location")
    track(body, "rotation_euler", "scale")
    track(sol["arm_l"], "rotation_euler")
    track(sol["arm_r"], "rotation_euler")
    for o in eye_objects(eyes):
        track(o, "location", "scale")
    return sol


def pose_sol(sol, yaw=0.0, lean=0.0, pitch=0.0, squash=0.0, arm_l=(-40, 0), arm_r=(-40, 0), loc=None):
    """Angles in degrees. yaw>0 turns him toward screen right. lean>0 tips toward screen right. pitch>0 tilts back
    (looking up), pitch<0 bows forward. arm = (raise above horizontal, swing forward); -40 is how arms hang at rest.
    arm_l is the arm on screen LEFT when he faces the camera, arm_r the one on screen right."""
    if loc is not None:
        sol["root"].location = loc
    sol["root"].rotation_euler = (0, 0, D(yaw))
    sol["body"].rotation_euler = (D(-pitch), D(lean), 0)
    sol["body"].scale = (1 + 0.8 * squash, 1 + 0.8 * squash, 1 - squash)
    sol["arm_l"].rotation_euler = (0, D(90 + arm_l[0]), D(arm_l[1]))
    sol["arm_r"].rotation_euler = (0, -D(90 + arm_r[0]), -D(arm_r[1]))


def face(sol, f, expr="normal", blink=0.0, look=(0.0, 0.0), size=1.0, gloom=None):
    """Set his eyes for this frame and key the two purple-shade dials (everything else is keyed by animate())."""
    e = sol["eyes"]
    pose_eyes(e, expr, blink=blink, look=look, size=size, gloom=gloom)
    for socks in e["shade"].values():
        for sock in socks:
            sock.keyframe_insert("default_value", frame=f)


def blink_at(t, times, d=0.16):
    for b0 in times:
        if b0 <= t < b0 + d:
            return math.sin((t - b0) / d * math.pi)
    return 0.0


def build_camera(lens=30):
    cd = bpy.data.cameras.new("CAM")
    cd.lens = lens
    cam = link(bpy.data.objects.new("CAM", cd))
    tgt = empty("RIG_cam_target")
    c = cam.constraints.new('TRACK_TO')
    c.target, c.track_axis, c.up_axis = tgt, 'TRACK_NEGATIVE_Z', 'UP_Y'
    S["sc"].camera = cam
    track(cam, "location")
    track(tgt, "location")
    return cam, tgt


# ---------------- timing helpers ----------------
def smooth(t, a, b):
    x = min(1.0, max(0.0, (t - a) / (b - a)))
    return x * x * x * (x * (x * 6 - 15) + 10)


def bump(t, a, b):
    """0 -> 1 -> 0 between a and b."""
    if t <= a or t >= b:
        return 0.0
    return math.sin((t - a) / (b - a) * math.pi) ** 2


def wobble(t, start, amp=1.0, freq=11.0, decay=3.2):
    return amp * math.exp(-decay * (t - start)) * math.sin((t - start) * freq) if t > start else 0.0


def hop(t, a, b, h):
    """Height of one hop between a and b (a parabola)."""
    if t <= a or t >= b:
        return 0.0
    u = (t - a) / (b - a)
    return h * 4 * u * (1 - u)


def pop(t, start, d=0.28):
    """0 -> overshoot -> 1: a springy pop-in that starts at `start`."""
    if t <= start:
        return 0.0
    u = (t - start) / d
    return 1.0 + (-math.exp(-5.5 * u) * math.cos(u * 6.0)) if u < 4 else 1.0


def lerp(a, b, k):
    return a + (b - a) * k


def lerp3(a, b, k):
    return tuple(lerp(x, y, k) for x, y in zip(a, b))


def idle(t):
    return 0.012 * math.sin(t * 3.0)


def track(o, *paths):
    for p in paths:
        S["keys"].append((o, p))


def animate(nframes, state):
    """Call state(t, f) for EVERY frame and key everything tracked.
    Style sheet (guidelines/style-2.5d-slice-of-life.md): the acting is on twos, the camera is not. So each frame is
    worked out twice: once at its real time, to read where the camera is, and once at the time of the pose being held
    (the last even step), for everything else. S["live"] = fn(t, f), if a clip sets it, is then called at the real
    time for things that are not acting (flying water, a passing car). S["step"] = frames per pose (2 = twos, 3 = a quick 8-a-second snap);
    a clip can change it while it runs. S["focus"] (an empty) is where the lens is focused; its distance from the
    camera is keyed for the brushwork filter."""
    sc = S["sc"]
    nframes = int(round(nframes * FPS / 30))
    camobjs = S.get("cam", [])
    held = 1
    for f in range(1, nframes + 1):
        state((f - 1) / FPS, f)                                   # real time: only the camera is kept from this pass
        keep = [(o, o.location.copy(), o.rotation_euler.copy()) for o in camobjs]
        step = S.get("step", STEP)                                # as the clip set it for this moment
        if (f - held) >= step or f == 1:
            held = f
        if held != f:
            state((held - 1) / FPS, f)                            # the held pose
            for o, loc, rot in keep:
                o.location, o.rotation_euler = loc, rot
        if S.get("live"):                                         # water, cars and the like are not acting: they move on every frame
            S["live"]((f - 1) / FPS, f)
        for fn in S.get("always", []):                            # the set's own life: breeze in the awning and the trees, the puddle's ruffle
            fn((f - 1) / FPS, f)
        for o, p in S["keys"]:
            o.keyframe_insert(p, frame=f)
        if S.get("focus_sock") is not None and camobjs:
            d = (camobjs[0].location - S["focus"].location).length
            S["focus_sock"].default_value = d
            S["focus_sock"].keyframe_insert("default_value", frame=f)
    for o in sc.objects:
        ad = o.animation_data
        if not ad or not ad.action:
            continue
        act, fcs = ad.action, []
        if hasattr(act, "layers"):
            for layer in act.layers:
                for strip in layer.strips:
                    for cb in strip.channelbags:
                        fcs.extend(cb.fcurves)
        else:
            fcs = list(act.fcurves)
        for fc in fcs:
            for kp in fc.keyframe_points:
                kp.interpolation = 'LINEAR'
            fc.update()
    ng = getattr(sc, "compositing_node_group", None)              # the brushwork filter's focus distance steps with the frames too
    if ng and ng.animation_data and ng.animation_data.action:
        act = ng.animation_data.action
        for layer in getattr(act, "layers", []):
            for strip in layer.strips:
                for cb in strip.channelbags:
                    for fc in cb.fcurves:
                        for kp in fc.keyframe_points:
                            kp.interpolation = 'LINEAR'
    sc.frame_set(1)
    return {"scene": sc.name, "objects": len(sc.objects), "frames": nframes}


# ---------------- the 2.5D look: brushwork that grows with distance, thin warm outlines ----------------
INK = (0.23, 0.12, 0.07)            # deep warm brown


def brushwork(near=1.15, far=2.4, size=8.0, hero_soft=1.6, grain=0.10, crevice=0.75):
    """The compositor's brush pass (guidelines 4): an Anisotropic Kuwahara filter unifies the render into brushwork,
    subtly on Sol (`hero_soft` pixels at the focus distance) and growing to `size` pixels at `far` times that distance,
    so the set behind him goes painterly. Then a paper grain over the whole frame. This film has no readable text, so
    nothing is masked out (a film with text must keep it out of this pass). animate() keys the focus distance."""
    sc = S["sc"]
    sc.view_layers[0].use_pass_z = True
    ng = bpy.data.node_groups.new("comp_" + sc.name, "CompositorNodeTree")
    ng.interface.new_socket(name="Image", in_out='OUTPUT', socket_type='NodeSocketColor')
    rl = ng.nodes.new("CompositorNodeRLayers")
    out = ng.nodes.new("NodeGroupOutput")
    foc = ng.nodes.new("ShaderNodeValue")
    foc.outputs[0].default_value = 3.0
    div = ng.nodes.new("ShaderNodeMath")
    div.operation = 'DIVIDE'
    ng.links.new(rl.outputs["Depth"], div.inputs[0])
    ng.links.new(foc.outputs[0], div.inputs[1])
    mr = ng.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = near, far
    mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = hero_soft, size
    ng.links.new(div.outputs[0], mr.inputs["Value"])
    ku = ng.nodes.new("CompositorNodeKuwahara")
    for name, val in (("Type", 'Anisotropic'), ("Uniformity", 4), ("Sharpness", 0.7), ("Eccentricity", 1.3)):
        try:
            ku.inputs[name].default_value = val
        except Exception:
            pass
    src = rl.outputs["Image"]
    if crevice:                                                   # soft plum shade where things meet or fold (the AO pass), never black
        try:
            sc.view_layers[0].use_pass_ambient_occlusion = True
            inv = ng.nodes.new("ShaderNodeMath")
            inv.operation, inv.use_clamp = 'SUBTRACT', True
            inv.inputs[0].default_value = 1.0
            bwao = ng.nodes.new("ShaderNodeRGBToBW") if False else None
            ng.links.new(rl.outputs["AO"], inv.inputs[1])
            pw = ng.nodes.new("ShaderNodeMath")
            pw.operation, pw.use_clamp = 'MULTIPLY', True
            pw.inputs[1].default_value = crevice
            ng.links.new(inv.outputs[0], pw.inputs[0])
            cm = ng.nodes.new("ShaderNodeMix")
            cm.data_type, cm.blend_type = 'RGBA', 'MULTIPLY'
            cm.inputs["B"].default_value = (0.42, 0.32, 0.62, 1)
            ng.links.new(pw.outputs[0], cm.inputs["Factor"])
            ng.links.new(src, cm.inputs["A"])
            src = cm.outputs["Result"]
        except Exception as e:
            print("CREVICE skipped:", e)
    ng.links.new(src, ku.inputs["Image"])
    ng.links.new(mr.outputs["Result"], ku.inputs["Size"])
    img = ku.outputs["Image"]
    if grain:                                                     # paper: a fine even tooth, the same on every frame
        try:
            co = ng.nodes.new("CompositorNodeImageCoordinates")
            ng.links.new(img, co.inputs["Image"])
            nz = ng.nodes.new("ShaderNodeTexNoise")
            nz.inputs["Scale"].default_value = 260.0
            nz.inputs["Detail"].default_value = 3.0
            ng.links.new(co.outputs["Uniform"], nz.inputs["Vector"])
            big = ng.nodes.new("ShaderNodeTexNoise")
            big.inputs["Scale"].default_value = 9.0
            ng.links.new(co.outputs["Uniform"], big.inputs["Vector"])
            a1 = ng.nodes.new("ShaderNodeMath")
            a1.operation = 'ADD'
            m1 = ng.nodes.new("ShaderNodeMath")
            m1.operation = 'MULTIPLY'
            m1.inputs[1].default_value = 0.35
            ng.links.new(big.outputs[0], m1.inputs[0])
            ng.links.new(nz.outputs[0], a1.inputs[0])
            ng.links.new(m1.outputs[0], a1.inputs[1])
            mrg = ng.nodes.new("ShaderNodeMapRange")              # 0.675 is the middle of the two noises added
            mrg.inputs["From Min"].default_value, mrg.inputs["From Max"].default_value = 0.2, 1.15
            mrg.inputs["To Min"].default_value, mrg.inputs["To Max"].default_value = 1.0 - grain, 1.0 + grain
            ng.links.new(a1.outputs[0], mrg.inputs["Value"])
            mx = ng.nodes.new("ShaderNodeMix")
            mx.data_type, mx.blend_type = 'RGBA', 'MULTIPLY'
            mx.inputs["Factor"].default_value = 1.0
            ng.links.new(img, mx.inputs["A"])
            ng.links.new(mrg.outputs["Result"], mx.inputs["B"])
            img = mx.outputs["Result"]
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


def make_ink(objs, radius=0.0042, name="INK"):
    """Linework (guidelines 4): Grease Pencil Line Art round Sol and the key foreground props, in deep warm brown. The
    line tapers toward its ends and its weight wavers, re-drawn every second frame so it boils on twos like the
    acting. objs: the mesh objects to outline."""
    sc = S["sc"]
    coll = bpy.data.collections.new(name + "_src")
    for o in objs:
        if o.name not in coll.objects:
            coll.objects.link(o)
    gd = bpy.data.grease_pencils.new(name)
    ob = bpy.data.objects.new(name, gd)
    sc.collection.objects.link(ob)
    lay = gd.layers.new("lines")
    try:
        lay.frames.new(1)
    except Exception as e:
        print("INK frame:", e)
    lay.use_lights = False
    gm = bpy.data.materials.new(name + "_mat")
    bpy.data.materials.create_gpencil_data(gm)
    gm.grease_pencil.color = _lin(INK)
    gd.materials.append(gm)
    md = ob.modifiers.new("lineart", 'LINEART')
    for attr, val in (("source_type", 'COLLECTION'), ("source_collection", coll), ("target_layer", "lines"), ("target_material", gm),
                      ("radius", radius), ("use_contour", True), ("use_crease", False), ("use_intersection", False),
                      ("use_material", False), ("use_edge_mark", False), ("use_loose", False), ("use_cache", False),
                      ("smooth_tolerance", 0.2), ("stroke_depth_offset", 0.05)):
        try:
            setattr(md, attr, val)
        except Exception as e:
            print("INK", attr, e)
    try:
        th = ob.modifiers.new("taper", 'GREASE_PENCIL_THICKNESS')
        th.use_custom_curve = True
        th.thickness_factor = 1.0
        cu = th.custom_curve.curves[0]
        cu.points[0].location, cu.points[1].location = (0.0, 0.25), (1.0, 0.25)
        cu.points.new(0.5, 1.0)
        th.custom_curve.update()
    except Exception as e:
        print("INK taper:", e)
    try:
        nzm = ob.modifiers.new("waver", 'GREASE_PENCIL_NOISE')
        nzm.factor, nzm.factor_strength, nzm.factor_thickness, nzm.factor_uvs = 0.02, 0.0, 0.45, 0.0
        nzm.noise_scale = 0.25
        nzm.use_random, nzm.step = True, 2
    except Exception as e:
        print("INK waver:", e)
    return ob


def ink_material():
    m = bpy.data.materials.get("M3_ink")
    if m:
        return m
    m = bpy.data.materials.new("M3_ink")
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = _lin(INK)
    b.inputs["Emission Color"].default_value = _lin(INK)
    b.inputs["Emission Strength"].default_value = 0.55
    b.inputs["Roughness"].default_value = 1.0
    b.inputs["Specular IOR Level"].default_value = 0.0
    m.use_backface_culling = True
    return m


def outline(o, width=0.0045, side=None, flip=True):
    """A thin warm ink line round mesh object o: a second skin just outside it that shows only where it peeks out past
    the edge (its faces look inward, and faces seen from behind are not drawn). It follows o's modifiers and shapes."""
    import numpy as np
    me = o.data
    m = len(me.polygons)
    if m == 0:
        return
    cen, nor = np.empty(m * 3), np.empty(m * 3)
    me.polygons.foreach_get("center", cen)
    me.polygons.foreach_get("normal", nor)
    cen, nor = cen.reshape(m, 3), nor.reshape(m, 3)
    outward = float(np.sum(nor * (cen - cen.mean(0)))) >= 0                          # do this mesh's faces look out?
    if side is not None:                                                             # a flat sheet has no inside: say which way
        outward = side > 0
    bpy.context.view_layer.update()
    print("OUTLINE", o.name, "outward" if outward else "inward", "scale", [round(v, 3) for v in o.matrix_world.to_scale()])
    if "M3_ink" not in [m.name for m in me.materials if m]:
        me.materials.append(ink_material())
    sm = o.modifiers.new("ink", 'SOLIDIFY')
    sc_ = max(abs(v) for v in o.matrix_world.to_scale()) or 1.0
    sm.thickness = width / sc_                                # the mesh may be stored at another size than it is shown
    sm.offset = 1.0 if outward else -1.0
    sm.use_flip_normals = flip          # the new skin lies on the outer side and must look inward, so it only shows past the edge
    sm.use_rim = False
    sm.material_offset = len(me.materials) - 1
    sm.material_offset_rim = len(me.materials) - 1

