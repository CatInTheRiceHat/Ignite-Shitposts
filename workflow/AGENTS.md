# Frame approval and clip review

These requirements record the user's current production instructions.

**Read `guidelines/current-rules.md` first.** It is the one-page summary of everything Elaine has asked
for and the step-by-step way an episode is made. Where an older line in this file disagrees with it
(on-twos, paired stills, Sol's voice), that page wins.

Latest finished episode (2026-11-30): **Why Is A Broom Easier To Balance Upside Down?**, episodes/broom_balance/
(new topics come from the tracker sheet; `guidelines/current-rules.md`, section 10). Earlier:
**How Fire Was Discovered**, episodes/fire_discovery/.
The earlier escalator draft remains preserved; shared Sol/gouache rules carry
forward, while its scene layout and mechanical props do not.

- Read `guidelines/checklist.md` before drafting prompts, generating media or
  reviewing takes. This is Elaine's persistent critique list. Update it when
  she gives new visual feedback; merge repeats, replace superseded directions
  and distinguish her preferences from reviewer observations. Keep any new
  critiques she has not yet stated pending. Read the linked image/video prompt
  guides and apply her latest clarifications over older acting examples.
  Shared visual guidelines cover reusable art direction. Keep specific scene
  ideas, replacement-shot requests and episode sound notes in that episode's
  feedback, script and shot plan; do not promote them into shared style rules.
- Image generation uses **Nano Banana 2.1** (`nano_banana_2_1`) through
  Higgsfield, with the 2k, 9:16 settings in `config/generation.json`.
  Its `thinking_level` is separate from image quality; do not send GPT-specific
  `quality` or `output_format` options. Changing models does not authorize a job.
- All active clients use `config/generation.json`: **Gemini Omni Flash 1.2**
  (`gemini_omni_flash_1_2`) for video, mode `image-to-video`, with approved
  `start_image` AND `end_image`. Paired-frame clips are 3–10 seconds.
  Split longer scenes into declared continuing subscenes before preparing
  prompts. Do not silently switch back to Kling or Flow. This is a video
  model; shared image settings remain separate in the same config.

- Before animating EACH scene, send the user its actual first and last images,
  clearly labeled with scene ID and version. Compare them with the lantern
  source artwork first. Wait for explicit user approval of BOTH images.
  Showing the pair, a generator's own review, or a request to fix a previous
  version is not approval of the replacement pair. Do not approve on their behalf.
- Prepare the frame packet with `shorts.py review-frames <episode> --scene <id>`.
  Record approval only after the user gives it, using their actual words.
  Run `shorts.py review-gate <episode> --scene <id> --stage frames` before
  submitting any video. Do not bypass this check by calling Higgsfield directly.
- Prepare video tool payloads with `shorts.py video-request <episode> --scene <id>
  --start-media-id <id> --end-media-id <id>`. This loads the canonical model
  settings and refuses unapproved frame pairs or unsupported durations. Upload
  only the exact files identified by its approved frame hashes. This command
  prepares a request; it does not submit a job or authorize charges.
- Read `config/sol-references.json`. Mascot.png and the user's additional
  mascot examples control Sol's actual design. Elaine accepts v4's design as
  the geometry base but says its painted finish is missing. Use her graphic
  examples and gouache prompt wording for visible brushwork, layered color
  and paper texture on both Sol and the scene, with no inked outlines. Keep
  the normal original oval eye design unchanged, with a brief natural blink allowed. The lantern clip is a painted movement reference;
  it does not override these eye rules or the mascot geometry. Check the outer flame,
  side lobes, broad cream inner flame, low-set oval eyes and compact nub limbs.
  Explicitly preserve the source arms AND stubby feet, including their shapes,
  colors, proportions and attachment points, in every visible shot. Use the
  supplied limb examples when the neutral asset obscures an arm. Apply paint
  to the same design; previous generated frames do not override original assets.
  Style acceptance is not approval of the character or the whole frame pair.
- After a clip finishes, prepare `shorts.py review-clip <episode> --scene <id>`.
  Use the dedicated clip reviewer requested by the user to inspect the packet,
  reference comparison, chronological sheets and full-size evidence. Inspect
  actual media; do not approve from the prompt or FFprobe alone.
- Record timestamped observations for every check. Fail and uncertain both
  block production. Changed frames, reference artwork, requirements or video
  bytes invalidate prior approvals. Keep all rejected takes.
- Show raw drafts when the user asks, clearly stating unresolved errors.
  Do not call a draft approved or continue the batch from rejected footage.
  Reviewer findings and still approvals do not authorize paid regeneration.

Canonical commands run from the repository root as
`python3 workflow/scripts/shorts.py ...`. See `guidelines/clip-review-guide.txt`.

Use the shared `shorts.py inspect-video <clip>` tool for reusable blemish
screening instead of adding episode-specific detection scripts. Elaine wants
tools inside this folder that Codex runs, not a website or separate app.
Inspect the timestamped candidate crops and contact sheets; automatic flags
are neither confirmed defects nor production approvals.


## Exact motion policy

Follow workflow/guidelines/video-style-guide.md#motion-style from the repository
root: animate on twos at final 30 fps, holding every source pose/painted state
unchanged for two consecutive frames (15 updates per second) at normal speed.
Longer holds use complete pairs. Apply this to Sol, visible human hands, moving
props, flames and animated local lighting; keep background/texture stable.
No interpolation, blending, optical flow or motion blur concealing the steps.
Use short direct gestures with gentle attached body/tip wiggle and soft follow-through that settles. Sol emits no particles, sparks, flecks, droplets or detached flame accents; feet remain supported. This latest user preference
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

## Completed exports

Put a copy of each completed episode MP4 in `completed/` at the repository root (beside `workflow/`; Elaine moved it out of `workflow/` on 2026-11-26), named only
with the episode title, for example `How Fire Was Discovered.mp4`. Omit version
numbers and draft/review/final suffixes from these delivery filenames. Preserve
the episode's original renders and edit history. Flag differing filename
collisions before replacing a completed copy.

## Style sheet and review (2026-11-28)

Follow `guidelines/style-2.5d-slice-of-life.md` for new work: Elaine's production guidelines for 2.5D slice-of-life
shorts (replaced by a fuller sheet later on 2026-11-28). In short: pure Blender in EEVEE, never Cycles, and no AI
video-to-video; AI images only as flat hand-painted textures; toon shading, tinted shadows, no outlines (her correction the same day: "i dont like the lineart"), a rim
light on Sol, a subtle Kuwahara pass that never touches readable text, paper grain; Sol and his props on twos on a
24 fps timeline with a smooth camera; Sol strictly mouthless. Review every rendered clip and finished cut with
`guidelines/continuity-audit-12fps.md` (sheets from `scripts/audit_sheets.py`); do not approve a shot from single
frames. Both pages are Elaine's text; `guidelines/current-rules.md` sections 1, 3, 4 and 7 say how they are applied.

**Anime energy layer (2026-11-30):** also follow `guidelines/style-anime-energy-layer.md`, Elaine's add-on to that
sheet (the 2.5D sheet wins where they disagree). Cozy stays the default, about 70% of a film; on the comedic beats it
goes anime for a second or two: shots of 1 to 1.5 seconds cut on the impact frame, low-angle hero shots, extreme
close-ups, snap zooms, impact shake, hold-then-snap acting, snap-to graphic backgrounds (impact burst, glow card,
spotlight), a "What if ___?" hook and an optional counter added after the brush pass, and a calm, deadpan Narrator.
All in Blender EEVEE. `guidelines/current-rules.md` sections 2, 3, 4 and 6 say how it is applied and what is still
to check with her.

**2026-12-06: the Narrator is performed, not flat.** Elaine, on the memory film: "can we amke narator voice more
expressive like 'SOL STOP FREAKING THINKING AVBOUT THE DAMN FISH'", "lets play with caps and shit". This overrules
"calm, deadpan Narrator" above: CAPS on the words he leans on (captions show them), one shouted line a film, tone tags.
How it is done, and the open question about "damn": `guidelines/current-rules.md`, section 2, "More expressive, and he
may shout".
