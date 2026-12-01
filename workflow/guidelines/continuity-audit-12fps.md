# Continuity and glitch audit: one-second 4×3 sheets at 12 poses a second

Elaine's review for every rendered clip and every finished cut. First given 2026-11-28 ("ok so like put this into
the system and into guidelines"); **replaced the same day by section 6 of her production guidelines**
([style-2.5d-slice-of-life.md](style-2.5d-slice-of-life.md)), which is the current text below. The first version is
kept at the bottom.

**How it is run here**
1. `workflow/.venv/bin/python scripts/audit_sheets.py <video> <out folder>` cuts the video into contact sheets: 4 across,
   3 down, 12 frames a sheet, one pose every 1/12 s, read left to right and top to bottom. Every sheet after the first
   starts with the last frame of the sheet before it (her overlap rule), so no transition falls between two sheets.
   Each frame carries its number (F1 to F12) and its time in the video.
2. Every sheet is read with the protocol below, by a reviewer who has not been told what the shot is supposed to look
   like (a fresh agent, or Claude before reading the clip's notes), and answered in the required format.
3. `NEEDS FIX` items are fixed in Blender (not patched over in the edit) and that second is audited again. Planned
   cuts, snaps on threes and dead holds are listed for the reviewer from the edit file, so they are not reported as
   glitches. The same goes for the planned beats of the anime energy layer
   ([style-anime-energy-layer.md](style-anime-energy-layer.md), 2026-11-30): snap zooms, impact shakes, the 2-frame
   white flash, whip-pan smears, swaps to a graphic card and back, and 6 to 10 frame holds, each with its time.
4. The verdicts are saved beside the cut as `renders/<cut name>-audit.md`.
5. A shot is not approved from single frames. Stills are for checking a pose or a prop; the sheets decide.

5. What the first run taught (wet-shirt 3D sample v2, 17 sheets, 2026-11-28): one fresh agent read all 17 sheets in
   about 17 minutes and found three real glitches that the build checks cannot see (dust specks sitting on Sol's face,
   splash drops frozen in mid-air during a held pose, three seconds with no acting). Tell the reviewer what is planned
   (cuts, snaps, holds, marks, wet patches) and ask it also for "odd or ugly" things that are not frame-to-frame
   glitches. A full two-and-a-half-minute film is about 170 sheets: split it between several reviewers.
6. Rules the audit has produced so far: only acting is held on twos. Water, a passing car and anything else that is
   not a character move on every frame (`S["live"]` in the 3D kit), or they hang in the air when a pose is held. After
   a dead hold the character must do something (a look, a sag) within half a second. Nothing small and bright may
   drift between the camera and Sol's face.
It does not replace the build checks (sound at cuts, length, no black) or the word-for-word narration check.

*(Claude's note)* The new text drops the first version's fifth check, style consistency (linework, textures and 2D FX
staying the same across the 12 frames). It is still looked at, under the style-sheet line of the checklist.

---

Her text, unchanged (section 6 of the production guidelines):

# 6. TEMPORAL CONTINUITY & GLITCH AUDIT PROTOCOL (4x3 CONTACT SHEET)

Do not verify animation quality using isolated single frames. Before approving any rendered shot, audit the sequence
using 1-second numbered contact sheets.

## Input Format
- A 4x3 grid representing 1 second of 12 FPS animation (Frames 1–12).
- Read strictly left-to-right, top-to-bottom. Each row of 4 frames = 1/3 sec.
- Overlap Rule: Frame 1 of every new sheet must repeat Frame 12 of the previous second to verify seamless handoffs
  between seconds.

## Sequential Audit Checklist (Compare Frame N against N-1 and N+1)
1. **Unintended Jump Cuts & Camera Snaps:** Flag sudden framing shifts, angle jumps, or zoom pops that are not planned
   cuts.
2. **Background & Lighting Flicker:** Flag shifting geometry, unstable shadows, Kuwahara temporal boiling, or
   inconsistent lighting between adjacent frames.
3. **Character & Prop Continuity:** Flag teleporting limbs/props, clipping into desks/walls, vanishing objects, or any
   unintended line/artifact appearing on Sol's lower face.
4. **Text & Graphic Legibility:** Confirm all visible text (sticky notes, boards, notebooks) remains crisp and
   readable across all 12 frames.
5. **2.5D Pacing & Holds:** Distinguish between intentional comedic holds/snaps vs. accidental erratic freezes,
   jittering, or broken motion arcs.

## Required Audit Output Format
Verdict: [PASS / NEEDS FIX]

Transition Log (Flagged Issues Only):
- F[X] -> F[Y]: [Jump Cut / Flicker / Continuity / Text / Pacing] — Concise description of the glitch and the exact
  Blender fix required.

Pacing & Vibe Check:
- One sentence confirming whether the 1-second timing reads cleanly as smooth, expressive 2.5D slice-of-life motion.

(If zero issues are found, output `Verdict: PASS` and confirm background lock, Sol's continuity, text clarity, and
12 FPS timing hold across all 12 frames.)

---

## Her first version (2026-11-28, earlier), kept for the record

> # ROLE: 2.5D ANIMATION CONTINUITY & GLITCH AUDITOR (12 FPS / 1-SECOND GRID)
>
> ## Input Format
> You are reviewing a **4×3 contact sheet** representing **1 second of 12 FPS (on 2s) 2.5D slice-of-life animation**.
> - Read strictly in chronological order: **left-to-right, top-to-bottom (Frames 1–12)**.
> - Each row of 4 frames equals **1/3 of a second**.
> - If Frame 1 is an overlap from the previous second, verify that the handoff into Frame 2 is seamless.
>
> ## Sequential Audit Protocol
> Do not evaluate the image as a single snapshot. Compare every frame **N** directly against **N-1** and **N+1** to catch temporal errors that only show up in playback.
>
> Check every frame transition for:
> 1. **Unintended Jump Cuts & Camera Snaps:** Sudden framing shifts, angle jumps, or zoom pops that are not a planned cut.
> 2. **Background & Lighting Flicker:** Shifting perspective, morphing background objects, or inconsistent warm/ambient lighting between adjacent frames.
> 3. **Character & Prop Continuity:** Teleporting limbs, extra/missing fingers, vanishing props, shifting clothing folds, or inconsistent facial proportions.
> 4. **2.5D Pacing & Holds:** Verify that motion flows naturally for 12 FPS slice-of-life acting. Distinguish between **intentional** stepped holds or snappy comedic beats vs. **accidental** erratic freezes, jittering, or broken arcs.
> 5. **Style Consistency:** Ensure warm ink linework, gouache/painterly textures, and 2D FX (steam, dust motes, blush/emotion marks) remain cohesive across all 12 frames.
>
> ## Required Output Format
> **Verdict:** [PASS / NEEDS FIX]
>
> **Transition Log (Flagged Issues Only):**
> - **F[X] → F[Y]:** [Category: Jump Cut / Flicker / Continuity / Pacing] — Brief description of the glitch and the exact fix needed.
>
> **Pacing & Vibe Check:**
> - One sentence on whether the 1-second timing reads cleanly as smooth, expressive 2.5D slice-of-life motion.
>
> *(If no issues are found, output `Verdict: PASS` and confirm that background lock, character arcs, and 12 FPS timing hold across all 12 frames.)*
