# Anime energy layer (add-on to the 2.5D slice-of-life sheet)

Pasted by Elaine on 2026-11-30 ("yo can we update the guidlinees shits"). Her text is below, unchanged. It sits on top
of [style-2.5d-slice-of-life.md](style-2.5d-slice-of-life.md), which stays the base: where the two disagree, the base
sheet wins (her rule, first paragraph). How it meets the other rules, and four points to check with her, are under
[How it meets the other rules](#how-it-meets-the-other-rules-claudes-reading-not-her-words).

---

Use this together with `style-2.5d-slice-of-life.md`. That sheet is still the base. If anything here conflicts with it, the base sheet wins. Everything below is built in Blender (EEVEE). No AI video passes.

Reference: a vertical short where characters are shot from extreme low angles, faces fill the frame, cuts land about once a second, and big moments snap to a flat graphic background (blue speed-line burst, glowing yellow sparkle card) and then snap back.

## The idea

Cozy is the default. Anime energy is the punctuation. Keep the warm golden-hour slice-of-life look for most of the short, and on the comedic beats (the realization, the dumb decision, the punchline) the camera, timing and backgrounds go full anime for a second or two, then drop back to cozy. Roughly 70% cozy, 30% hype.

The narrator stays calm and deadpan through all of it. The bigger the visuals get, the funnier his flat voice is.

## 1. Shot rhythm

- During hype stretches, shots last about 1 to 1.5 seconds. Cozy stretches can hold 2 to 3 seconds.
- Cut on the impact frame, not after it.
- Escalate. Every hype beat is bigger and dumber than the one before.

## 2. Camera (stays smooth on 1s, per the base sheet)

- **Low-angle hero shot:** camera near the desk surface, looking up at Sol, wide lens (18 to 24mm). Use it when Sol commits to something dumb, so a tiny flame opening a laptop looks like a movie poster.
- **Extreme close-up:** Sol's eyes fill the frame (85 to 135mm). Use it to land a reaction.
- **Over-the-shoulder face-off:** Sol vs. the laptop, the clock, the quiz, the group chat. Frame it like two fighters before a fight.
- **Snap zoom:** push in or change focal length over 3 to 4 frames with a hard ease-out, then hold still.
- **Impact shake:** 4 to 6 frames of decaying shake on camera rotation (noise modifier), then still.
- **Whip pan between shots:** 3 to 4 frames. Motion blur stays off, so sell it with a flat 2D streak smear on the frames in between.

## 3. Acting timing (Sol and props on 2s, holds on 3s)

- **Hold, then snap:** 6 to 10 frames of dead stillness, then the new pose snaps in over 2 frames with overshoot and settles. This is the main anime beat.
- Squash and stretch harder on hype beats than on cozy beats.
- **Hero pose:** asymmetric and leaning into the lens, flame tips flaring tall.
- Sol is never fully frozen. Even during holds, his flame tips flicker and he breathes.

## 4. Expressions (Sol has no mouth)

The reference gets a lot of its comedy from giant open mouths. Sol can't do that, so the same jokes go into his eyes, body, flame and 3D emotion marks:

- **Shock:** eyes swap to huge and round with tiny pupils, body stretches up for 1 to 2 frames, then holds. 3D sweat drop pops on.
- **Panic:** "> <" eyes, a fast jitter on 2s, flame tips flicker faster, and the indigo stress shade creeps down from the tip.
- **Smug:** eyes closed in upward curves, chin tilted up, flame tall and steady. 3D sparkles.
- **Defeat:** flame shrinks, body slumps into a squash, eyes go to flat lines.
- Hold the funniest expression in an extreme close-up for 8 to 12 frames before cutting.

## 5. Snap-to backgrounds (graphic cutaways)

Build these as a separate view layer, or as a background plane parented to the camera that replaces the set for the length of the beat. They're cheap to render because there's almost nothing in them.

- **Impact burst (shock, big realization):** flat saturated sky-blue background, white flat 2D speed lines radiating from behind Sol, and a 2-frame white flash on the first frames. Optional soft halftone dots on the background only, never on Sol or the set. Use it once or twice per short at most, or it stops hitting.
- **Glow card (smug, "he thinks he's winning"):** warm golden-yellow gradient, flat 2D light rays, floating flat 2D sparkles and hearts drifting up. Sol's own sparkles stay 3D.
- **Spotlight entrance (a dramatic entrance for something dumb):** the set goes dark and a warm spotlight cone hits Sol from above with god rays (EEVEE volume or flat 2D rays). Shadows stay plum-indigo, never black.

On every card, Sol keeps his toon shading and rim light, so he still looks like the same character.

## 6. On-screen text

- **Hook at the top:** a short "What if ___?" question in a clean white serif with a soft shadow (no outline).
  [Changed by Elaine on 2026-12-01, after seeing it in the broom film v2: "i rly like the title but can we make it
  rammento font with that orange border so basically the same as the captions". The hook is now Rammetto One, white,
  with the captions' orange outline. She has not said whether the counter changes as well.]
- **Optional running counter** on the left: a small serif label with a bigger number under it, ticking up as things get worse, for example "Tabs Open", "Hours Until Deadline" or "Sols in the Group Project". The last number should be absurdly big. This is the hook that keeps people watching to the end.
- Add all text **after** the Kuwahara pass (composite it last or add it in the edit), so the brush filter never touches it. This follows the text protection rule.

## 7. Don'ts

- No outlines anywhere (the base sheet's lineless rule). Speed lines are fine, since they're effects, not outlines.
- No mouth, ever.
- No 3D motion blur. Use flat 2D smears.
- No AI video-to-video passes.
- No pure black shadows, even in the spotlight shot.
- Don't let the hype take over. Cutaways are short, and the short comes back to the cozy golden-hour set between them.

---

## How it meets the other rules (Claude's reading, not her words)

**Agrees with what is already in place, nothing to change:**
- Lineless, mouthless, EEVEE, no motion blur, no AI video pass, no black shadows: all already rules.
- Sol and props on twos, holds on threes, camera on ones; Sol never frozen (flicker, breath, blink) during a hold.
- His own marks (sweat drop, sparkles) stay 3D and close to his head; the sparkles and hearts drifting on a card are
  flat 2D, as she drew the line on 2026-11-28.
- Low angles, over-the-shoulder shots and a different angle each shot (rules page, section 4).
- Text goes on after the brush pass (text protection rule).
- One minute at most. With shots of 1 to 1.5 s in the hype stretches and 2 to 3 s in the cozy ones, a 60-second film
  is roughly 25 to 35 shots, far more than the ten or so in the wet-shirt and broom films. Plan the render time for
  that before starting (cards are cheap; set shots are not).

**How each part is used:**
- **70 / 30.** In a 60-second film about 18 seconds are hype, split over the comedic beats (a second or two each).
  The science is explained in the cozy stretches, with the steady close-up rule unchanged; a hype beat is for Sol's
  reaction or decision, never for a sentence that has to be understood.
- **Escalation** is planned in the script: the hype beats are listed in order with what makes each bigger than the
  last (closer lens, harder snap, then a card, then the counter's absurd last number).
- **Expressions map onto the eyes model** (`assets/sol-3d/eyes/eyes_rig.py`): shock is `shocked` / `startled` (the
  ring eyes), panic is `squeeze` ("> <") with the indigo shade and a jitter, smug is her `smug` eye with sparkles (the
  sheet's "closed in upward curves" is the `happy` arc shape; see point 3 below), defeat is a full blink held (the
  rig's blink at 1.0 is a flat line) with the slump. Each is written into the shot plan with its clip and time, as
  planned expressions already are.
- **The audit must be told what is planned.** Snap zooms, impact shakes, the 2-frame white flash, whip-pan smears,
  swaps to a card and back, and 6 to 10 frame holds all look like glitches on a contact sheet. They go in the list
  given to the reviewer (cuts, snaps, holds), with their times, so they are read as intended and anything else is
  still reported.
- **Scene examples are examples.** The desk, laptop, clock, quiz and group chat are from the reference short; each
  episode uses its own set and props (the guidelines README: her scene examples are not shared style requirements).

**To check with Elaine (current working answer in brackets):**
1. **The Narrator: no outburst at all?** "Calm and deadpan through all of it" is stricter than the 2026-11-27 rule,
   which let the Narrator have one big ALL CAPS exclamation a film ("OH MY GOODNESS!"). [Deadpan for every line; no
   caps outburst. The picture shouts, he does not.]
   **Related, 2026-11-30:** "how about we add the pg memes like GET OUT and FAAAAHH", and "wait but they sound
   effects". The loud moments come from PG meme sound clips in the edit, not from his voice, which fits the
   working answer: he stays deadpan. Rules page, sections 2 and 6.
2. **Halftone dots on the set.** "Optional soft halftone dots on the background only, never on Sol or the set" is
   written under the impact-burst card. The comic-book look she confirmed on 2026-11-29 has halftone dots in the
   set's deep indigo shadows. [Read as a rule for the card: the card's dots stay on the card. The set keeps its
   shadow halftone as she liked it.]
3. **Eye shapes.** "Huge and round with tiny pupils" for shock, and "closed in upward curves" for smug. The model's
   shock eyes are plain rings with no pupils, and her smug (2026-11-26) is "the half eye turned 180", not the happy
   upward arcs. [Use the shapes already in the model: ring eyes, made larger for the beat, no pupils added; her
   existing smug eye. New shapes are added to the eyes model only if she asks.]
4. **Captions.** The hook and the counter are white serif with a soft shadow, no outline. The spoken-word captions
   are Rammetto One, white with an orange outline. [Captions unchanged; the serif is for the hook and the counter
   only. "No outlines anywhere" is about lineart, not the caption stroke.]

**Built, first used in the broom film v2 (2026-11-30)**, in `episodes/broom_balance/`:
- The three cards: `stage_card(name, n, "spot" | "burst" | "glow")` in `scene3d/tower_life.py`. Each card shot is its
  own small scene with no set in it (Sol, his prop, the flat graphic), cut into the film in the edit. The burst's
  speed lines are redrawn every second frame and its first two frames are white.
- `snap()` (a 3 to 4 frame snap zoom or snapped pose), `shake()` (about six frames of decaying shake) and
  `eye_mid()` (what an extreme close-up aims at) in `scene3d/clips.py` and `tower_life.py`. Lens changes are keyed on
  ones from the clip's `live` function.
- Several shots in one rendered piece: the camera cuts inside the piece (`CUTS` in `film_plan.py`), and pieces are
  joined into groups for the edit (`make_edit.py`), so a Narrator line can run across the fast cuts while no sound
  crosses a cut between groups.
- The hook: `make_edit.py` lays it over the first group after the render, two centred lines near the top, on for the
  opening group only (about 4.6 s) so it never covers the prop later. Films v1 and v2 had it in Georgia Bold, white,
  70 px, with a soft blurred shadow *(my choice)*; from film v3 it is Rammetto One, white, 66 px with an 8 px orange
  outline (her change, above).

**Still not built:** the whip-pan streak smear, the running counter.
