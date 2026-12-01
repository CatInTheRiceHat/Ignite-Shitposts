"""Headless renderer for the broom film. The render is the finished picture (no paint pass).

Usage:  Blender -b --factory-startup --python render_clip.py -- <clip> <out.mp4> [frames "a-b" or "a,b,c"] [stills_dir]
Renders 1080x1920 at 24 fps. QUALITY=draft is quick; SCALE=50 renders at half size; STEP=2 renders every second frame. With a frame list it writes only
those PNG stills (for checking) and no mp4.  CLIPS=clips_look.py picks another shot file.

The scene kit (rig.py, base.py, street3.py: Sol, the toon look, the brush pass) is the wet-shirt film's, used from
where it is, unchanged: ../../wet_shirt/scene3d. This episode adds tower.py (the set, the hat, the broom),
tower_life.py (film v2: the north window and its view, the things that move, the broom standing on his arm),
tower_outside.py (film v3: the outside of the tower and the land round it; OUTSIDE=0 leaves it out) and clips.py.
"""
import bpy, sys, os, subprocess, shutil, tempfile

argv = sys.argv[sys.argv.index("--") + 1:]
WHICH, OUT = argv[0], argv[1]
FRAMES = argv[2] if len(argv) > 2 and argv[2] != "-" else None
STILLS = argv[3] if len(argv) > 3 else None

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(HERE, "..", "..", "wet_shirt", "scene3d"))
os.environ.setdefault("SOL_EYES", "working")
ns = {"RIG_DIR": KIT, "EP_DIR": HERE, "__name__": "skel"}
for d, fn in ((KIT, "rig.py"), (KIT, "base.py"), (KIT, "street3.py"), (HERE, "tower.py"), (HERE, "tower_life.py"), (HERE, "tower_outside.py"), (HERE, os.environ.get("CLIPS", "clips.py"))):
    exec(compile(open(os.path.join(d, fn)).read(), fn, "exec"), ns)
info = ns["clip" + WHICH]()
sc = ns["S"]["sc"]
sc.render.resolution_percentage = int(os.environ.get("SCALE", 100))
sc.render.image_settings.file_format = "PNG"

if FRAMES:
    if "-" in FRAMES:
        a, b = FRAMES.split("-")
        frames = list(range(int(a), int(b) + 1))
    else:
        frames = [int(x) for x in FRAMES.split(",")]
    d = STILLS or os.path.dirname(OUT)
    os.makedirs(d, exist_ok=True)
    for f in frames:
        sc.frame_set(f)
        sc.render.filepath = os.path.join(d, f"{WHICH}_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
    print("STILLS", info)
else:
    tmp = tempfile.mkdtemp(prefix="skel_")
    sc.render.filepath = os.path.join(tmp, "f_")
    STEP = int(os.environ.get("STEP", 1))                        # STEP=2: every second frame (12 a second, the audit's own rate) for a quick motion draft
    sc.frame_step = STEP
    bpy.ops.render.render(animation=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-framerate", str(ns["FPS"] / STEP), "-pattern_type", "glob", "-i", os.path.join(tmp, "f_*.png"),
                           "-r", str(ns["FPS"]), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "12", OUT])
    shutil.rmtree(tmp)
    print("RENDERED", OUT, info)
