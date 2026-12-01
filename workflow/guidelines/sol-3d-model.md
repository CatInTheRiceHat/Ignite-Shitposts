# Sol 3D model: the reference for every clip

Approved by Elaine on 2026-11-25: "YES ... that is what i want, lets save that". Use this Sol, not a
hand-built stand-in and not a description from memory. Read this before blocking a skeleton or writing a
paint prompt that has Sol in it.

![Sol turnaround](sol-3d/sol-turnaround.png)

## The two models

| Model | Picture | File | Use it for |
| --- | --- | --- | --- |
| **Sol** (arms and legs) | [sol-turnaround.png](sol-3d/sol-turnaround.png) | `../assets/sol-3d/sol.blend`, collection `SOL` | The character in clips. |
| **Sol logo** (body only) | [sol-logo-turnaround.png](sol-3d/sol-logo-turnaround.png) | `../assets/sol-3d/sol-logo.blend`, collection `SOL_LOGO` | The logo mark: the same body with no arms or legs. Saved at Elaine's request the same day. |

The frozen copies are in `../assets/sol-3d/approved-2026-11-25/`. Do not overwrite that folder.
In each `.blend`, the root empty (`RIG_Sol` or `RIG_Sol_logo`) sits on the ground and he is 1.0 tall with legs.
Arms pivot on `RIG_Sol_arm_L` and `RIG_Sol_arm_R`. The legs hang off the root so they stay planted when
the body (`RIG_Sol_body`) leans.

## How he is made (Elaine's method)

1. **Body:** the real outline of `Logo.png` (Sol with no legs) is traced and inflated like a balloon. The
   logo art itself is wrapped on the front, so the layers, colours and eyes are exactly his. The back is
   plain body red.
2. **Legs:** not inflated. Their outline is read off `Mascot.png` row by row and spun into a round limb
   with no reshaping: wide where it joins the body, sides closing in, a blunt rounded tip. They sit exactly
   where the mascot has them. [The check image](sol-3d/sol-legs-check.png) shows the mascot's outline
   drawn over the model's legs.
3. **Arms:** that same leg shape, 1.9 times as long, pointing out and down from his sides.

## Rules that came out of building him

- He is **round**: a plump inflated body, a teardrop from the side and back, like the website's 360
  (`Ignite Website/public/backgrounds/Loading.gif`).
- **Legs are the mascot's own shape.** Narrowed legs and tapered ovals were both rejected as too pointy:
  "not too pointy look at the reference".
- **Arms are the same shape as the legs**, only longer.
- **One simple flame tip**, the one in the art. No curl, twist or swirl.
- Eyes, layers and colours come from the art on his front. Do not redraw them.
- No brown streak along his sides: near the outline, colour comes only from clean interior red.

## Separate eyes (approved 2026-11-26)

Elaine asked for eyes rigged separately so Sol can make anime-style expressions: "rigg the eyes like seperately
like attach a 3d polygon on top". `../assets/sol-3d/eyes/sol-eyes.blend` is the approved Sol with his eyes
painted out of the front art and rebuilt as separate pieces that hug his face. She approved it on 2026-11-26
after the third sheet and the bounce test clip: "OH ITS PERFECT." The frozen copy is
`../assets/sol-3d/eyes/approved-2026-11-26/`.

![expression sheet](../assets/sol-3d/eyes/sol-eyes-expressions.png)

- Expressions: normal (the exact eyes of the art), blink, glances, `> <` with round tips, `O O` with white
  inside, sparkles, worried (a deep indigo shade from his flame tip down, thin lines at the side of his face),
  shocked (worried plus `O O`).
- Every change of expression goes through a bounce. `eyes_rig.py` has `emotion_at()` for that; the test clip
  is `../assets/sol-3d/eyes/sol-eyes-emotion-bounce-test.mp4`.
- Use this file for new skeletons. The original `sol.blend` stays as the plain reference and for the logo.
- Give the painter the expression sheet as an image reference when a clip uses an expression, along with the
  turnaround sheet.

## Using him

- **Skeleton clips:** append the `SOL` collection instead of building a gray stand-in. Whether a coloured
  Sol in an otherwise gray skeleton is what Elaine wants is still her call; ask before the first clip.
- **Paint passes:** pass `sol-3d/sol-turnaround.png` as an image reference alongside `Mascot.png`.
- **Rebuilding:** see `../assets/sol-3d/README.md`. `compare.py` checks the result against `Mascot.png`.

[Sol beside Mascot.png](sol-3d/sol-vs-mascot.png)

## Set moves: how he walks, runs and the rest (approved 2026-12-01)

Elaine: **"can we make sol have set walking animatons/running animations/etc so we can use them in the clips"**, then
"when thats done please put it into guidelines as a reference". This is that reference. When Sol goes from one place
to another in a clip, use one of these moves; do not hand-write a waddle for the shot.

**Approved by Elaine, 2026-12-01**, on the second reel (`sol-moves-d3.mp4`: the seven moves and the chained walk,
turn, scurry shot): **"looks good! i think we can put this into guidelines now"**. The numbers in `GAITS` are the approved moves; change one only when she asks. She has
not seen a move done on the spot (never rendered), so that is not covered.

![the moves](sol-3d/sol-moves-sheet.png)

| Move | Use it when he is | What it looks like |
| --- | --- | --- |
| `walk` | going somewhere, everyday | a cozy waddle: rocks over each foot, soft bounce, arms swinging |
| `run` | in a hurry | leaning into it, arms pumping, flame streaming back, off the ground between steps |
| `scurry` | panicking | tiny fast feet, both arms up and flapping |
| `sneak` | tiptoeing | crouched, a long careful step, a pause with the foot in the air |
| `strut` | proud | tall, leaning back, the approved hands-on-hips, a big swagger |
| `trudge` | sad | slumped, arms limp, feet dragging, flame drooping forward |
| `skip` | happy | a bounding skip: a short push off, a long floaty hop, arms up while he is up |

- **Where they are:** `../assets/sol-3d/moves/` (`moves_rig.py`; its `README.md` has the calls and a worked example).
  The reel with every move is `../assets/sol-3d/moves/demo/sol-moves-d3.mp4` (a quick half-size draft, kept on this
  Mac only). Rebuild it with `render_demo.sh` and `make_reel.py` in that folder.
- **In a shot:** `m = move(t, "walk", PATH, t0, toward=CAM_POS, cheat=0.7)` then `act_move(sol, t, f, TL, m, ...)` where
  the shot used `act()`. `route()` chains several moves with turns; any move can be done on the spot (the legs of the
  slip gag). `move_time(move, metres)` says how long it takes, for planning the shot's length.
- **Every move keeps the standing rules:** a planted foot stays where it was put (no sliding); he sets off with a
  small wind-up dip and arrives with a springy settle; he is on twos; his shadow stays under him. `run` and `skip`
  leave the ground for a moment on each step and come back down; the others always have a foot on it.
- **Her notes on the first reel (2026-12-01), both fixed before she approved:** "the skip looks rly cluncky do u just wanna have bounces that have a
  longer time to come down so its less janky looking? i think for the last animation the walk animation like phases
  and teleports a bit". Two rules from that:
  - **A hop needs time in the air.** The first skip was off the ground for 0.06 s a hop, which is one drawn pose (he
    is drawn 12 poses a second): he popped up and was back down. It now floats 0.41 s, five poses (up, float, down).
    Any move or gag that leaves the ground gets at least three drawn poses in the air (a quarter of a second).
  - **He never jumps from one place to another.** In the chained shot the turn was set to start before the walk had
    arrived, and he jumped the last 48 cm. `route()` now hurries a move that would still be going when the next one
    starts, so it cannot jump; still plan each move's time with `move_time()` so nothing has to be hurried.
- **Keep his face in the picture.** Side-on he shows no face, so turn his body most of the way to the camera while he
  travels (`toward` and `cheat`, about 0.7 across the frame). His feet still step along his path.
- **A camera that follows him rides his held pose** (`pose_time(t)`), or he judders in the frame.
- **The moves do not set his eyes.** Pair them in the shot: `strut` with `smug`, `trudge` with `sad`, `scurry` with
  `shocked`, `skip` with `happy`, `run` with `determined`. Every change of emotion still gets its bounce.
- **A new move** is one line of numbers in `GAITS`; add it there and to the demo, then show her.
- *(Claude's notes, not her words)* His legs show only 0.06 below his body, so the feet are small in any shot wider
  than a medium; the body's rock, bounce and lean are what read. `sneak` holds his arms up in front, which hardly
  shows from the front. Emotion marks are still placed per shot, from that shot's camera: in the demo reel the smug
  star and the `!` sit away from his head because he is turned toward the lens.

## Poses Elaine has approved

### Hands on hips (approved 2026-11-28)

Elaine, on the "Whole Group Project" ad, cut v13: **"yyayyyyy looks good! lets keep that for the sol model"**. This is
Sol's hands-on-hips pose from now on: confident, sure of himself.

- **Reference frame:** `assets/sol-3d/poses/hands-on-hips-approved-2026-11-28.png` (painted; from
  `episodes/group_project/clips/02-paint-v5.mp4`, frame 140). His two ordinary nubs are tucked down against his sides,
  small, close to the body; he stands tall with plain eyes.
- **In the skeleton:** his own straight nubs, lowered and swung a little forward: `arm_l = arm_r = (-64, 26)` in
  `pose_sol` (rest is `(-40, 0)`), with a small dip-and-plant bounce as they go down, the body stretched a little tall
  (`squash` about -0.08) and tilted back to look up (`pitch` about 10). `clip2()` in
  `episodes/group_project/skeleton/clips.py` is the worked example.
- **In the prompt:** "he plants BOTH nubs on his sides, tucked against his body like hands on hips, puffs up a little
  and tilts back to look up." Give the reference frame as an image reference.
- **Do not build bent arms for it.** Two builds of a two-piece bent arm (`akimbo()` in the same file) were rejected: the
  large one ("wtf are these arms") and the small one (she asked for the first look back). The code is kept but not used.

