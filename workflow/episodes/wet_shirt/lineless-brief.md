# Regeneration brief: lineless painterly 2.5D (wet shirt street scene)

Pasted by Elaine on 2026-11-28 after watching `renders/wet-shirt-3d-sample-v4.mp4` (toon shading, painted set, Grease
Pencil line art). Her own words first: **"i dont like the lineart."** The brief, unchanged:

Regenerate `wet-shirt-3d-sample-v4.mp4` in Blender (EEVEE) with **zero lineart** and full painterly depth, dramatic lighting, and continuous 12 FPS character life.

## 1. Strict Lineless Rule (No Outlines Anywhere)
- **Remove all outlines:** Disable Grease Pencil Line Art modifiers, Freestyle, inverted-hull shells, and dark Fresnel ink edges on Sol, the grey shirt, the café table/glass, the blue car, the fire hydrant, the storefront, and all 3D/2D emotion marks (inflated star, sparks, stress lines).
- **Separate shapes with light and value, not lines:** Use warm rim lighting, soft ambient occlusion in crevices, and strong light-vs-shadow contrast so Sol and every prop read cleanly against the brick sidewalk and storefront without a single dark outline.
- **Emotion marks:** Keep the inflated star and quick 2D reaction marks (happy sparks, stress lines), rendered as clean lineless painted shapes with subtle gouache texture.

## 2. Painterly Shading & Golden-Hour Lighting (EEVEE)
- **Directional Sunlight & Colored Shadows:** Replace flat ambient light with a strong, angled warm golden-hour Sun light. Cast soft, cool **indigo/plum shadows** from the red-and-white awning, storefront, tree, fire hydrant, café table, and Sol across the bricks and asphalt.
- **Cozy Window Glow:** Replace the flat baby-blue window glass with warm interior light and soft reflections so the potted plants on the windowsill sit in real depth.
- **No Flat Color Fills:** Break up every solid surface (beige stucco wall, teal door, brick sidewalk, grey asphalt, blue car, lavender side building) with visible hand-painted gouache brushwork, subtle color gradients, and light wear along the curb and building base.
- **Sol's Material:** Keep Sol's matte gouache/chalk-pastel flame shading, warm core glow, and top-down indigo stress fade (no mouth, no outlines). Ground Sol and the shirt with soft contact shadows on the bricks.
- **Compositor Pass:** Apply a subtle **Anisotropic Kuwahara** brushstroke node + light paper grain over the render. Mask out subtitle text so captions stay crisp.

## 3. Living 12 FPS Animation (Fix the Static Holds)
- **Continuous Idle Loop (On 2s / 12 FPS):** Never freeze Sol completely while narration plays. Keep Sol's flame tips gently flickering/swaying, add a subtle breathing squish to the body, and animate natural eye blinks during holds (0:00 to 0:04, 0:08 to 0:13).
- **Anticipation & Overshoot:** Add 2 to 3 frames of squash-and-stretch anticipation before every pose and expression shift (proud -> startled -> sad -> determined).
- **Car Splash Impact (0:06):** Give the blue car slight suspension bounce and lineless dry-brush speed smears as it blasts past. Add a 2-frame camera shake, painterly 2D water splash arcs, and animate Sol physically flinching and squashing back when the splash hits the shirt.
- **Secondary Environmental Motion:** Add subtle sway to the held shirt, ripples in the foreground puddle, and a gentle breeze moving the awning fabric and tree canopy.

## 4. Set Dressing (Fill the Empty Street)
- Break up the blank grey asphalt with faded road markings, curb texture/cracks, and a few scattered leaves.
- Add simple lived-in props to frame the storefront: a café chair tucked beside the small round table, a small A-frame chalkboard sign near the door, and soft atmospheric haze over the background buildings so the storefront and Sol pop forward.

## 5. Pre-Export Check
- Export a 12 FPS (4x3) contact sheet for the car splash (0:05 to 0:08) and expression transitions to verify there are no accidental jump cuts, outline artifacts, or mouth hallucinations before final render.
