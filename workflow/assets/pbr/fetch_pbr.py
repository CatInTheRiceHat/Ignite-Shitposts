#!/usr/bin/env python3
"""Download the free (CC0) photographed materials and the sky that the 3D films use, from Poly Haven.

Usage: python3 fetch_pbr.py        (skips what is already here)
Each material lands in its own folder as diff.jpg, nor_gl.jpg, rough.jpg (and disp.jpg when there is one); the sky is
sky/<name>_2k.hdr. The files are not in git (see .gitignore): run this to get them again.
Used by episodes/wet_shirt/scene3d (2026-11-28, after Elaine asked for realistic textures and water).
"""
import json, pathlib, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
TEXTURES = {  # id: resolution
    "red_brick_pavers": "2k",      # the sidewalk
    "asphalt_02": "2k",            # the road
    "white_stucco": "2k",          # the shop wall (tinted cream and butter yellow)
    "concrete_pavement": "1k",     # the kerb, sills and step
    "oak_veneer_01": "1k",         # the cafe table, the hanger
    "cotton_jersey": "1k",         # the T-shirt, the awning
    "polar_fleece": "1k",          # Sol's felt (its bumps and roughness; his own colours)
}
HDRI = "kloofendal_48d_partly_cloudy_puresky"
MAPS = {"Diffuse": "diff", "nor_gl": "nor_gl", "Rough": "rough", "Displacement": "disp"}


def get(url, dest=None):
    req = urllib.request.Request(url, headers={"User-Agent": "blender-asset-fetch"})
    data = urllib.request.urlopen(req, timeout=120).read()
    if dest:
        dest.write_bytes(data)
    return data


for tid, res in TEXTURES.items():
    d = HERE / tid
    d.mkdir(exist_ok=True)
    files = None
    for key, short in MAPS.items():
        dest = d / f"{short}.jpg"
        if dest.exists():
            continue
        files = files or json.loads(get(f"https://api.polyhaven.com/files/{tid}"))
        try:
            url = files[key][res]["jpg"]["url"]
        except KeyError:
            print("  no", key, "for", tid, "(has:", ", ".join(files.keys()), ")")
            continue
        get(url, dest)
        print("got", tid, short, dest.stat().st_size // 1024, "KB")
sky = HERE / "sky"
sky.mkdir(exist_ok=True)
dest = sky / f"{HDRI}_2k.hdr"
if not dest.exists():
    files = json.loads(get(f"https://api.polyhaven.com/files/{HDRI}"))
    get(files["hdri"]["2k"]["hdr"]["url"], dest)
    print("got sky", dest.stat().st_size // 1024, "KB")
print("done")
