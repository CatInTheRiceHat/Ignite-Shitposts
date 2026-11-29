# Brief: style and scene upgrade (Arcane / Spider-Verse charm, nature, all-orange Sols)

Pasted by Elaine on 2026-11-28 after `renders/wet-shirt-short-v2-voice.mp4`, with "here are the changes that i want you to
make", then "make the WHOLE video now." Her text, unchanged:

# STYLE & SCENE UPGRADE: ARCANE / SPIDER-VERSE CHARM + NATURE + ALL-ORANGE SOLS

Update `wet-shirt-short-v2-voice.mp4` in Blender (EEVEE, 9:16 vertical, 15s) to replace the flat mobile-game look with rich Arcane/Spider-Verse atmosphere, lush nature, and cohesive all-orange background Sols.

## 1. Bring in Trees, Nature & Foreground Depth
- **Overhanging Trees & Dappled Light (Gobo):** Place stylized, painterly trees near the street and use a leaf-pattern shadow gobo on the Sun light so organic dappled sunlight and leafy shadows fall across the storefront, brick sidewalk, and Sol.
- **Foreground Framing:** Add soft, out-of-focus painted tree branches and leaves framing the upper edges of the shot, plus a few wind-blown leaves drifting across the foreground for real 3D depth.
- **Street Foliage:** Add lush climbing ivy/vines trailing down the stucco wall, overflowing flower boxes under the upper and lower windows, and small potted greenery along the storefront base to break up the straight architectural lines.

## 2. All-Orange Background Sols (Cohesive World)
- **Remove all pink and teal background flame-folk.** Every background Sol must be in the **warm orange/amber flame palette** (matching Sol's species).
- Keep main Sol as the brightest, most saturated golden-orange focal point; give background Sols slightly softer/muted warm orange-red or amber tones, varied heights, and tiny props (scarves, satchels, coffee cups) so the street feels lively without clashing.

## 3. Fix the "Not Arcane / Not Spider-Verse" Issues
- **Deeper Contrast (No Washed-Out Pastels):** Push the lighting contrast hard. Make shadows rich, deep indigo and plum (not pale grey), contrasted against glowing golden-hour sunbeams and warm, bright café window interiors.
- **Crisp Painterly Shading + Subtle Halftones:** Replace muddy/blotchy noise on Sol and the car with cleaner, directional painterly shadow breaks. Add subtle **Spider-Verse Ben-Day halftone dots inside the shadow regions only** and very light chromatic aberration on the outer frame edges.
- **Expressive 2D Splash & Impact Frame (0:05):** Replace the neat rows of uniform blue ovals with bold, asymmetrical, hand-painted 2D splash arcs and dry-brush spray streaks. Insert a **1-frame high-contrast graphic impact flash** the moment the water hits Sol.
- **Better Prop Silhouettes & Dynamic Camera:** Give the grey shirt soft sculpted folds (not a flat cardboard cutout) and round out the car's blocky edges. Add a slight dynamic Dutch tilt on Sol's shocked reaction (0:06) and subtle foreground parallax during camera moves.

---

## How it was built (Claude's notes, not her words)

Code: `scene3d/street3.py` (the upgrade) and `scene3d/clips_short3.py` (the five shots). They sit on top of `rig.py` and
`base.py` without changing them, so `clips_short.py` still renders the v2 short.

| Her note | Where |
| --- | --- |
| Trees near the street | `build_tree3`: three street trees in earth squares (one behind Sol's path, two at the kerb); the far ball tree-tops become painted crowns (`build_canopy`) |
| Leaf-pattern gobo on the Sun | `build_gobo`: a screen of about 8,000 leaves between the sun and the street, invisible to the camera, drifting slowly; a pool of clear sun is kept on Sol's spot |
| Foreground branches, blown leaves | `fg_branch` / `branch` (fixed in the world, so camera moves slide past them), `build_drift` |
| Ivy, flower boxes, pots | `build_ivy`, `flower_box` (two lower, three upper), `potted` (nine along the shop's foot) |
| All-orange townsfolk | `FOLK3`: six soft orange, orange-red and amber tones, sizes 0.66 to 0.98, each with a scarf, satchel or cup |
| Deep indigo-plum shadows, golden light | `_toon` (replaces rig.py's): shadow step about half as bright and bluer; sunbeams `build_beams`; window glow 1.9; bloom |
| Clean directional shadow breaks | `_toon` breaks the shadow edge with long slanted strokes; `_bump` damped; Sol's wet marks run downward (`clean_wet`) |
| Ben-Day dots in shadows only | `_toon` writes the shadow step to a "shade" AOV; `brushwork` lays a 45° dot screen only there, shrinking to nothing at shadow edges |
| Light chromatic aberration at the edges | `brushwork`: lens dispersion 0.010, mixed in only over the outer 28% of the frame |
| Bold 2D splash | `build_splash3` / `splash3`: ribbons along real thrown arcs, facing the lens: great sheets, arcs, dry-brush streaks, odd drops, three blues |
| One-frame impact flash | shot 3, frame 5 (6.17 s in the film): `flash` posterises to indigo / orange / pale gold over `build_burst` |
| Sculpted shirt | `sculpt_shirt` |
| Rounder car | `build_hatchback3`: one lofted shell, glass and arches painted on it, round tyres |
| Dutch tilt on the shock | shot 3: the camera rolls 8° as the water lands, rocks once, eases to about 4.6° |
| Foreground parallax | the branches and leaves above, in every shot |

Still true: no outlines, Sol mouthless, EEVEE only, Sol and props on twos with the camera smooth.

First render (clips `s?-3d-v3.mp4`) failed the 4×3 audit on Sol's face: a foreground twig's shadow ran across it in
shots 3 to 5, leaf shadows crossed it while he walked in shot 1, and a blown leaf passed over it in shot 4. Fixed in
`street3.py` (branches cast no shadow, a clear strip in the gobo at face height on his walk, leaves blow in bands
above and below the middle, wet marks kept off the cream) and re-rendered as `s?-3d-v4.mp4`. The townsfolk's pale
inner flame went pinkish in shade; it is now golden amber.
