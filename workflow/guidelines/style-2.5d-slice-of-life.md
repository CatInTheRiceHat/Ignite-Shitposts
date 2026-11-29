# Production guidelines: 2.5D slice-of-life shorts (Sol)

**Pipeline: pure Blender (EEVEE) + static AI textures.**

Pasted by Elaine on 2026-11-28 ("can you put all of this ... into the respected guideline folders"). This is her
second, fuller sheet of the day and it is the current one. Sections 1 to 5 are below, her words unchanged (only laid
out as headings and bullets). Her section 6, the 4×3 contact-sheet audit, is in
[continuity-audit-12fps.md](continuity-audit-12fps.md). Her first, shorter sheet is kept at the bottom of this page.

**NO LINEART (Elaine, 2026-11-28, after the first sample made to this sheet): "i dont like the lineart."** Her
regeneration brief (`episodes/wet_shirt/lineless-brief.md`) replaces the "Linework (Grease Pencil)" part of section 4
below and every mention of outlines on this page: zero outlines anywhere (no Grease Pencil Line Art, no Freestyle, no
inverted-hull shells, no dark Fresnel edges, none on emotion marks). Shapes are separated by light and value: a warm
rim, soft shade in crevices, strong light against plum-indigo shadow, soft contact shadows. The same brief asks for a
strong low golden-hour sun with cool indigo/plum cast shadows, warm glowing windows, no flat colour fills (brushwork,
gradients, wear), Sol never frozen (flame tips flicker, he breathes, he blinks), two or three frames of anticipation
and overshoot on every change of pose, flat painted splash arcs and speed smears, breeze in the set, and a dressed
street. It is written for the wet-shirt street; the lineless rule and the "never frozen" rule are *(my reading)* for
every film until she says otherwise.

Where this page disagrees with an older rule, this page wins, with one exception she gave the same day: **Sol's
emotion marks stay 3D** ("keep the 3d expression effects"), not flat 2D as section 3 says. What the sheet changes, and
her answers on three open points, are listed under [What it changes](#what-it-changes-claudes-reading-not-her-words).

---

## 1. Core visual philosophy

Render all scenes, characters, and props in a hybrid 2.5D stylized aesthetic that combines real 3D spatial depth and
camera parallax with 2D hand-crafted illustration. Reject photorealism, smooth CG plastic, and generic 3D motion.

Reference Pillars (Slice-of-Life Calibration):
- **Puss in Boots: The Last Wish (Primary):** Warm storybook brushwork, gouache color palettes, softened
  impressionistic background detail, dry-brush motion trails.
- **Spider-Verse — Quiet Moments (Secondary):** Expressive, snappy character acting, 12 FPS stepped motion (on 2s),
  subtle 2D graphic emotion overlays.
- **Arcane (Texture Reference):** Hand-painted texture maps wrapped onto 3D geometry and warm, sculpted rim lighting
  (dial back heavy noir grit).

Format:
- Vertical 9:16 framing optimized for mobile shorts.
- Prioritize clean silhouettes and tight medium/close-up framing for facial and body micro-acting.

## 2. Production architecture (no AI video-to-video)

Do NOT route animated Blender clips through AI video-to-video models (e.g., Higgsfield video passes). Video-to-video
breaks 3D prop contact, warps readable text (whiteboards, sticky notes, trifold boards, notebooks), and hallucinates
unwanted facial features onto Sol.

Division of Labor:
- **Blender (EEVEE):** Handles 100% of 3D staging, physics/prop interaction, character animation, camera movement,
  lighting, toon/painterly shading, and final rendering.
- **AI Image Generation (Optional, Static Only):** Used strictly to generate seamless, flat, hand-painted gouache
  textures (wood grain, plaster walls, fabric, countertops, paper) to be applied directly as static image textures
  onto Blender 3D materials.

## 3. Character integrity rules: Sol

- **STRICTLY MOUTHLESS:** Sol does not have a mouth. Never model, draw, shade, or imply a mouth, lips, jaw crease, or
  open-mouth expression under any circumstance.
- **EXPRESSION TOOLKIT:** Convey 100% of Sol's emotion through:
  1. Eye shapes and swaps (blinks, squints, "> <" stress eyes, wide eyes).
  2. Body squash-and-stretch, slumping, fidgeting, and snappy posture changes.
  3. Expressive color/mood shifts (e.g., shifting to dark purple during stress beats).
  4. Flat 2D hand-drawn emotion marks composited around Sol (stress scribbles, sweat drops, steam, sparkles, impact
     lines).

## 4. Blender rendering & shading specifications

Render Engine:
- ALWAYS use EEVEE (never Cycles) to keep render times fast (2–4 minutes per short) and to support stylized
  `Shader to RGB` node workflows.
- Disable standard 3D digital motion blur.

Painterly Toon Shaders:
- Use `Shader to RGB` paired with a `ColorRamp` to create stepped shading with crisp-yet-organic shadow terminators.
- Feed a subtle brushstroke/noise texture into the shading normal or ramp factor so shadow edges break up like paint
  dabs rather than smooth CG gradients.
- Never use pure black for shadows. Tint all shadows with warm purples, muted teals, or soft indigo/blues.
- Map hand-painted gouache textures onto 3D environment props (desks, walls, rugs, bowls, notebooks) to eliminate
  smooth procedural PBR surfaces.

Lighting:
- Favor warm, lived-in slice-of-life lighting: golden hour sunbeams, dappled window light, and cozy desk lamps.
- Always include a subtle, colored rim light on Sol to separate the character from painterly backgrounds and keep
  silhouettes instantly readable.

Linework (Grease Pencil):
- Apply a Grease Pencil `Line Art` modifier to Sol and key foreground props.
- Use warm, tactile ink colors (deep warm brown or muted navy—avoid harsh pure black).
- Vary line weight: thicken outlines in deep shadows and taper/break lines near bright light sources.

Compositor Brushstroke Pass (TEXT PROTECTION RULE):
- Route the final EEVEE render through Blender's built-in `Anisotropic Kuwahara` compositor node at a subtle setting
  to unify 3D geometry into storybook brushwork.
- CRITICAL: Mask out or isolate any readable text surfaces (whiteboards, sticky notes, trifold boards, notebook pages,
  graphs) via Cryptomatte or a separate View Layer so Kuwahara filtering NEVER blurs or warps text.
- Finish with a subtle, unified paper/canvas grain overlay across the entire frame.

## 5. Animation, timing & framerate rules

Split Framerates (2.5D Feel):
- **Characters & Interactive Props:** Animate at 12 FPS (on 2s) using Constant interpolation or a Stepped
  Interpolation F-Curve modifier (Step = 2 on a 24 FPS timeline).
- **3D Camera Motion:** Keep camera sweeps, pans, and parallax moves smooth at 24 FPS (on 1s) so 3D spatial depth
  feels cinematic against the stepped character motion.

Slice-of-Life Pacing & Acting:
- Use 12 FPS (on 2s) for everyday micro-acting (writing, sipping, blinking, looking around, fidgeting).
- Use intentional 2–3 frame holds (or drop to 8 FPS / on 3s) for deadpan stares, awkward pauses, punchlines, and
  sudden reaction poses.
- Favor asymmetric silhouettes and snappy ease-in/ease-out arcs over realistic physics.

2D VFX & Motion Smears:
- Never rely on 3D motion blur for fast movement (e.g., knocking down sticky notes, hopping across a desk, rapid head
  turns).
- Insert 1–2 frames of flat 2D smear arcs, multiple-limb echoes, or dry-brush speed lines instead.
- Render cozy ambient FX (coffee steam, floating dust motes in sunbeams, breeze lines) as flat 2D animated elements
  placed in 3D space.

## 6. Temporal continuity & glitch audit protocol (4×3 contact sheet)

Her text and how it is run: [continuity-audit-12fps.md](continuity-audit-12fps.md).

---

## What it changes (Claude's reading, not her words)

**Settled by this sheet.** Her first sheet brought three things back and I had marked them "to check with her". She
has now written all three out in detail, so they are rules:
- Sol and the props he handles are stepped on twos (12 poses a second on a 24 fps timeline); the camera stays smooth
  on ones. Replaces 2026-11-25 "lets just remove the 2 frame choppy step".
- Warm ink outlines (deep brown or muted navy) on Sol and key foreground props. Replaces 2026-11-25 "no inked
  outlines".
- Brushwork over the 3D render (Kuwahara plus paper grain). The film is still a Blender render with no paint pass, as
  she asked on 2026-11-28 ("pass on the painted vibe ... do like 3d"); the painted feel now comes from the shaders,
  the textures and the compositor.

**New in this sheet.**
- EEVEE always, never Cycles; 3D motion blur off.
- Toon shading (`Shader to RGB` and a `ColorRamp`) with broken, paint-dab shadow edges, on everything.
- Hand-painted gouache textures on the set, made as flat still images (the image model may make them; nothing else
  is generated).
- A coloured rim light on Sol in every shot.
- Readable text is kept out of the Kuwahara pass.
- A paper or canvas grain over the whole frame.
- Fast moves get one or two frames of flat 2D smear, echo or speed lines.
- Tight medium and close-up framing is preferred.

**Answered by Elaine, 2026-11-28** (I asked about three places where the sheet met her earlier notes):
1. **Sol stays matte.** "yup keep it matte". Asked whether he is still felt now that the sheet says "reject
   photorealism": he stays soft and matte, never glossy, and a splash still wets everything in its way (Sol, the
   shirt, the ground). The set follows the sheet: hand-painted textures and toon shading, not the photographed
   materials in `assets/pbr/`.
2. **Sol's emotion marks stay 3D.** "keep the 3d expression effects". This overrides the sheet's "flat 2D hand-drawn
   emotion marks composited around Sol" (section 3, item 4): his marks stay the inflated 3D ones from the eyes model
   (the stars, sweat drop, anger mark and the rest), as she asked on 2026-11-26 ("the stars are inflated solids, not
   flat"). *(my reading)* Ambient effects that are not his expressions (coffee steam, dust motes, breeze lines) and
   the motion smears are still flat 2D, as the sheet says.
3. **The stress colour is the shade she already picked.** "yes". "Shifting to dark purple during stress beats" means
   the 2026-11-26 shade: deep indigo from his flame tip fading downward ("make the purple like bluer and darker"),
   not a whole-body colour swap.

**Render time, measured.** "2–4 minutes per short" is her target. The kit does not meet it: the 15-second sample
(`wet-shirt-3d-sample-v4.mp4`, 370 frames at 1080 by 1920, 24 samples, line art and brush pass on) took about 14
minutes on this Mac, close to 2.3 seconds a frame with two shots rendering side by side. A 2.5-minute film is about
2.5 hours. What would cut it: rendering at 720 by 1280, and not re-rendering held frames when the camera is still.

**What the scene kit does** (`episodes/wet_shirt/scene3d/`, built 2026-11-28 for sample v4):
- EEVEE, 24 fps, no motion blur; Sol and props on twos, snaps on threes, dead holds; the camera, water and the car
  on ones (`animate()`, `S["step"]`, `S["live"]` in `rig.py`).
- Toon shading on every surface: `Shader to RGB` into a three-step constant ramp, the step edges pushed about by a
  brush noise, shadows the surface's own colour toward violet-blue, lights warm (`_toon`). Water keeps its shine.
- A painted set: "gouache" surfaces are a flat palette colour laid on in dabs and streaks, with a wobbled brick or
  block pattern (`mat()` kind `gouache`). These are made in the shader, not by the image model; real hand-painted
  texture images from the image model (allowed by section 2) have not been generated: that is a spend she has not
  been asked about.
- Grease Pencil Line Art in deep warm brown round Sol, the shirt, the hanger and the cafe table, tapering toward
  the ends, its weight wavering and re-drawn every second frame (`make_ink`). Not done: thicker in shadow, thinner
  toward the light.
- Sol: matte, no shine, a warm rim on his lit side built into his shader; his 3D emotion marks kept, gently stepped;
  the indigo stress shade and the wet blotches unchanged.
- Compositor: Anisotropic Kuwahara, light on Sol and growing with distance behind him, then paper grain over the
  whole frame (`brushwork`). No readable text in this film, so no text mask yet.
- Not built: flat 2D smears on fast moves, ambient 2D effects (the dust motes were removed after the audit: they sat
  on his face), the text mask.

---

## Her first sheet (2026-11-28, "oh yes heres another thing"), kept for the record

Pasted a few minutes after her notes on the first 3D sample. The sheet above restates and extends it.

> ## Core Vibe
> Cozy, tactile, and character-driven. Blend the warm, storybook brushwork of *Puss in Boots* with the expressive,
> snappy character acting of *Spider-Verse*'s quiet moments. Every frame should feel like a warm, hand-painted
> illustration come to life.
>
> ## Visual & Lighting Rules
> - **Warm, Lived-In Lighting:** Favor soft natural light: dappled sunlight through windows, warm golden hour, or cozy
>   desk lamps. Keep shadows soft and tinted with warm purples, soft blues, or muted teals (never harsh black).
> - **Painterly Backgrounds, Crisp Characters:** Render environments with loose, impressionistic gouache brushstrokes
>   and soft depth of field so characters pop cleanly on vertical mobile screens.
> - **Tactile Linework:** Use thin, warm-colored ink outlines (deep brown or muted navy instead of pure black) that
>   feel like colored pencil or fine-liner sketches.
>
> ## Motion & Short-Form Pacing
> - **Expressive Micro-Acting:** Prioritize subtle, relatable body language (fidgeting, blinking, slouching, sipping a
>   drink) animated on **2s (12 FPS)**.
> - **Comedic & Emotional Beats:** Use sudden frame holds, exaggerated squash-and-stretch, or quick 8 FPS snaps to
>   sell punchlines, awkward silences, or sudden realizations.
> - **2D Cozy VFX:** Add flat, hand-drawn 2D accents: rising coffee steam, floating dust motes in sunbeams, breeze
>   lines, or subtle doodle-style emotion marks around characters.
