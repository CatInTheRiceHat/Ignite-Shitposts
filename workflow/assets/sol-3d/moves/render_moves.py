"""Headless renderer for the demo shots of Sol's set moves (clips_moves.py).

Usage:  Blender -b --factory-startup --python render_moves.py -- <clip> <out.mp4> [frames "a-b" or "a,b,c"] [stills_dir]
        QUALITY=draft SCALE=50 ... for a quick half-size look; FRAME_STEP=2 renders only every second frame (Sol is on
        twos, so no pose is lost); FOLK=w1,w3 picks which citizens stay in the street (each one is slow to render).
        With a frame list it writes only those PNG stills.
The scene kit and the street are the wet-shirt film's, used from where they are, unchanged
(../../../episodes/wet_shirt/scene3d: rig.py, base.py, clips_short3.py, which loads street3.py).
"""
import bpy, sys, os, subprocess, shutil, tempfile

argv = sys.argv[sys.argv.index("--") + 1:]
WHICH, OUT = argv[0], argv[1]
FRAMES = argv[2] if len(argv) > 2 and argv[2] != "-" else None
STILLS = argv[3] if len(argv) > 3 else None

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = os.path.normpath(os.path.join(HERE, "..", "..", "..", "episodes", "wet_shirt", "scene3d"))
os.environ.setdefault("SOL_EYES", "working")
ns = {"RIG_DIR": KIT, "__name__": "skel"}
for d, fn in ((KIT, "rig.py"), (KIT, "base.py"), (KIT, "clips_short3.py"), (HERE, "moves_rig.py"), (HERE, "clips_moves.py")):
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
    tmp = tempfile.mkdtemp(prefix="moves_")
    sc.render.filepath = os.path.join(tmp, "f_")
    step = int(os.environ.get("FRAME_STEP", 1))                   # 2: only the frames where Sol's pose changes (he is on twos), a 12 fps look at the motion
    sc.frame_step = step
    bpy.ops.render.render(animation=True)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    subprocess.check_call(["ffmpeg", "-v", "error", "-y", "-framerate", f"{ns['FPS']}/{step}", "-pattern_type", "glob", "-i", os.path.join(tmp, "f_*.png"), "-r", str(ns["FPS"]),
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "14", OUT])
    shutil.rmtree(tmp)
    print("RENDERED", OUT, info)
