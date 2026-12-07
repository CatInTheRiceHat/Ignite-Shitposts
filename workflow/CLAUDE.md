# Ignite production instructions for Claude

**2026-11-28: the look is now 3D, not painted.** Elaine: "lets just pass on the painted vibe instead lets do like 3d".
The Blender render is the film (no clothes on Sol; the look is set by the style page named below); there
is no Higgsfield paint pass. The painted-gouache and skeleton-then-paint lines below describe the earlier videos.
Details: `workflow/guidelines/current-rules.md`, sections 1, 3 and 7.

**Also 2026-11-28:** follow `workflow/guidelines/style-2.5d-slice-of-life.md` (Elaine's production guidelines for
2.5D slice-of-life shorts, replaced by a fuller sheet later that day): pure Blender in EEVEE, never Cycles, no AI
video-to-video, AI images only as flat hand-painted textures; toon shading, tinted shadows, no outlines (her correction the same day: "i dont like the lineart"), a rim
light on Sol, subtle Kuwahara brushwork that never touches readable text, paper grain; Sol and his props on twos on a
24 fps timeline with the camera smooth; Sol strictly mouthless. Not photoreal. Review every clip and cut with
`workflow/guidelines/continuity-audit-12fps.md` (her 4×3 one-second audit; sheets from `scripts/audit_sheets.py`);
never approve a shot from single frames. Where the motion and outline lines below disagree, those two pages win.

**2026-11-30: anime energy layer.** Also follow `workflow/guidelines/style-anime-energy-layer.md`, Elaine's add-on
to the 2.5D sheet (the 2.5D sheet wins where they disagree). Cozy stays the default, about 70% of a film; on the
comedic beats it goes anime for a second or two: 1 to 1.5 second shots cut on the impact frame, low-angle hero shots,
extreme close-ups, snap zooms, impact shake, hold-then-snap acting, snap-to graphic backgrounds (impact burst, glow
card, spotlight), a "What if ___?" hook and an optional counter added after the brush pass, and a calm, deadpan
Narrator. All in Blender EEVEE, lineless, mouthless. How it is applied and what is still to check with her:
`workflow/guidelines/current-rules.md`, sections 2, 3, 4 and 6.

**2026-12-06: the Narrator is performed, not flat.** Elaine, on the memory film: "can we amke narator voice more
expressive like 'SOL STOP FREAKING THINKING AVBOUT THE DAMN FISH'", "lets play with caps and shit". This overrules
"calm, deadpan Narrator" above: CAPS on the words he leans on (captions show them), one shouted line a film, tone tags.
How it is done, and the open question about "damn": `workflow/guidelines/current-rules.md`, section 2, "More expressive,
and he may shout".

**Read `workflow/guidelines/current-rules.md` first.** It is the one-page summary of everything Elaine
has asked for (Sol, script, look, motion, props, sound, pipeline) and the step-by-step way an episode is
made. Where an older line in this file disagrees with it (on-twos, paired stills, Sol's voice), that page
wins. Fold new lasting feedback into it as well as the checklist.

Latest finished episode (2026-12-06): **Do Memories Really Change Every Time You Replay Them Like In Inside Out?**,
workflow/episodes/memory_fish/ (before it: the Up film, workflow/episodes/up_balloons/). New topics come from the tracker sheet (current-rules.md, section 10).
Preserve every earlier episode folder (escalator, fire_discovery and the rest).

Read `workflow/AGENTS.md`, `workflow/README.md` and the linked creative guides
from the repository root. All new work belongs under `workflow/`.

Read `workflow/guidelines/checklist.md` before prompts, generation and review.
Update this shared critique list when Elaine gives new feedback, keeping her
latest clarifications and distinguishing them from technical reviewer findings.

Use the same canonical settings as Codex and the other workspace clients:
`workflow/config/generation.json`. Current Higgsfield video model is
**Gemini Omni Flash 1.2**, ID `gemini_omni_flash_1_2`, mode `image-to-video`,
with user-approved first AND last stills (3–10 seconds per paired-frame clip).
Do not silently use Kling or the preserved calculus Flow integration.

For images use **Nano Banana 2.1**, ID `nano_banana_2_1`, at 2k and 9:16.
Read its settings from the same config. Do not pass GPT-specific `quality`
or `output_format` options. Changing the model does not authorize generation.

For the older paired-stills method only: generate both stills, show BOTH to the
user, wait for explicit approval of that exact pair, then generate the clip.
The Blender-skeleton pipeline below replaces it for current shots.
Keep the choppy on-twos look (each pose held 2 frames at 30 fps; Elaine
reconfirmed 2026-11-25).
Run independent actual-footage review before production use. Read
`workflow/config/sol-references.json`: use Mascot.png and the additional mascot
examples for Sol's design. V4 establishes the accepted identity direction.

**Art direction: painted gouache, NOT Arcane** (Elaine, 2026-11-25: "lets just
keep this painted gouache painting… arcane style is a bit too hard to perfect").
The Arcane trial (options B/C, ink linework) is dropped. Use visible matte
gouache brushwork, layered color and paper texture on Sol and the whole scene,
with no inked outlines, per the supplied graphic examples and
`guidelines/video-style-guide.md`. Elaine also called the first lantern render
"so bland": shots need livelier staging, depth and lighting, not a flat static
layout.

**Pipeline (Elaine, 2026-11-25):** animate a gray Blender skeleton clip, then
give that clip to Higgsfield (Gemini Omni Flash 1.2, mode `edit`, skeleton as
`video_references`, Mascot.png as `image_references`) to render the painted
video. Do not make intermediate stills/photos for this pipeline unless asked.
Sol's identity geometry is unchanged (compact red/orange/cream flame layers,
low navy #1C2447 oval eyes, mouthless face, short rounded arms, tiny stubby feet,
no particles). Keep
the normal original oval eye design unchanged, with a brief natural blink allowed. The frame pair remains unapproved.
Keep every mascot feature consistent across clips, including the original
eyes, short rounded arms and stubby feet; paint must preserve their design.
Never record frame approval on the user's behalf. Preserve all existing media.


**Sol and script direction (Elaine, 2026-11-25):** Sol is ROUND and plump, a gumdrop-like body (her words: "a gumdrop shape"), like the
mascot images in `~/Documents/Ignite Website/public/mascots/`; use those as
identity references. Sol is SILENT: no Sol voice, Narrator only. Scripts are
interactive: the Narrator talks to Sol and reacts to what he does, and Sol
answers by acting (demonstrating, looking up, a nod). Shots use planned dynamic
camera moves animated in the Blender skeleton. Details in
`workflow/guidelines/checklist.md`.

**Motion update (Elaine, 2026-11-25, later the same day):** "lets just remove the
2 frame choppy step." NO on-twos stepping any more: smooth painted motion, smooth
skeleton keys. This supersedes the on-twos lines above and the cadence parts of
the motion policy below. Also keep one paint style across every clip of an
episode by passing the same style reference frame to each paint pass.

**3D Sol model (Elaine, 2026-11-25):** `workflow/assets/sol-3d/` holds a 3D Sol made her way:
Logo.png's real outline traced and inflated, the logo art wrapped on the front, separate legs and
arms sharing Mascot.png's tapered leg shape. Use it (and `sol-turnaround.png`) as the Sol reference
and do not rebuild Sol by hand. APPROVED by Elaine 2026-11-25 ("that is what i want, lets save that");
the frozen copy is `assets/sol-3d/approved-2026-11-25/`. Read `guidelines/sol-3d-model.md` first. A body-only logo
version is saved beside it as `sol-logo.blend`. Legs are read exactly off Mascot.png (blunt
rounded tips, not pointy); arms are that same shape, longer. Not yet used in any clip.

## Exact motion policy

Follow workflow/guidelines/video-style-guide.md#motion-style from the repository
root: animate on twos at final 30 fps, holding every source pose/painted state
unchanged for two consecutive frames (15 updates per second) at normal speed.
Longer holds use complete pairs. Apply this to Sol, visible human hands, moving
props, flames and animated local lighting; keep background/texture stable.
No interpolation, blending, optical flow or motion blur concealing the steps.
Use short direct gestures with a small bouncy flame-like body/tip/lobe wobble
and soft follow-through that damps and settles. This latest user preference
supersedes earlier rigid-body/no-bounce defaults. Keep layers and face coherent,
eyes unchanged, limbs stubby and feet supported. Add no unrelated windup,
repeated nodding, endless idle sway, extra hops or camera movement.
Keep Sol's facial markings anchored to his body and eyes uniformly navy #1C2447;
no separate head/neck or unmotivated facial drift. A brief natural blink is allowed.
Whenever Narrator speaks with Sol visible, establish his upward gaze to the fixed
above-camera voice before the first word and maintain it with gentle listening
idle for the whole turn. Intentional paired gaze shifts are allowed. Review the
actual script, speaker cues and footage together; final timing uses real voices.
Enforce and verify cadence during editing; prompts alone do not prove it.
Smooth planned editorial pushes may follow stepped footage; check all crops.
Preserve current models, voice selections, caption styling and frame approvals.

Mandatory script review: read the actual script/storyboard and per-scene speaker cues with every clip. Narrator speech plus visible Sol requires upward gaze and gentle listening idle throughout. New endpoint directions require review of the changed actual frame pairs before animation; preserve exact frame reuse where applicable.
