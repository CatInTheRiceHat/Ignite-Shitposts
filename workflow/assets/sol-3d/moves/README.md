# Sol's set moves

Elaine, 2026-11-30: "can we make sol have set walking animatons/running animations/etc so we can use them in the
clips". Ready-made ways for Sol to get from one place to another, so a clip names a move instead of hand-writing a
waddle each time. **Approved 2026-12-01** on the second reel (`demo/sol-moves-d3.mp4`): "looks good! i think we can put this into guidelines now". The numbers in
`GAITS` are the approved moves; change one only when she asks. A move done on the spot is built but she has not seen it.
The reference page for people making clips is `guidelines/sol-3d-model.md`, "Set moves".

![the moves](../../../guidelines/sol-3d/sol-moves-sheet.png)

| Move | For | What it looks like |
| --- | --- | --- |
| `walk` | everyday | a cozy waddle: rocks over each foot, soft bounce, arms swinging |
| `run` | in a hurry | leaning into it, arms pumping, flame streaming back, off the ground between steps |
| `scurry` | panic | tiny fast feet, both arms up and flapping |
| `sneak` | tiptoe | crouched, arms held up in front, a long careful step, a pause with the foot in the air |
| `strut` | proud | tall, leaning back, the approved hands-on-hips, a big swagger |
| `trudge` | sad | slumped, arms limp, feet dragging, flame drooping forward |
| `skip` | happy | a bounding skip: a short push off, a long floaty hop, arms up while he is up |

Each one sets off with a small wind-up dip and arrives with a springy settle. Any of them can also be done on the
spot (legs going, getting nowhere: the first half of the slip gag).

## Files

| File | What it is |
| --- | --- |
| `moves_rig.py` | The moves. `exec()` it after the scene kit (`rig.py`, `base.py`, `street3.py`). `GAITS` holds each move's numbers. |
| `clips_moves.py`, `render_moves.py` | The demo shots (one a move, one chaining three, one on the spot) on the wet-shirt street, and their renderer. |
| `render_demo.sh`, `make_reel.py`, `make_sheet.py` | `./render_demo.sh d3` renders quick drafts into `demo/` (half size, every second frame, two background citizens: about a minute a clip on a free Mac); `../../../.venv/bin/python make_reel.py d3` joins them into `demo/sol-moves-d3.mp4` with each move's name; `make_sheet.py d3` remakes the picture in the guidelines (`guidelines/sol-3d/sol-moves-sheet.png`). The current reel is `demo/sol-moves-d3.mp4` (the d2 clips with a new skip and chained shot). |
| `demo/`, `logs/`, `stills/` | Renders. Not committed. |

## Using a move in a clip

Load it in the episode's `render_clip.py` after the kit (add `(MOVES, "moves_rig.py")` to its list of files, with
`MOVES = workflow/assets/sol-3d/moves`). Then, in a shot, use `act_move()` where the shot used `act()`:

```python
PATH = [(-1.0, -1.35), (0.6, -1.35)]            # where he goes: two points is a straight line, more is a smooth curve

def state(t, f):
    m = move(t, "walk", PATH, t0=0.5, toward=CAM_POS, cheat=0.7)      # t1 left out: the move's own pace
    act_move(sol, t, f, TL, m, look=(0.1, 0.3), blinks=(1.2,))        # everything act() takes still works
```

Several moves in a row, with turns:

```python
PLAN = [("walk", (-0.3, -1.35), 0.3), ("turn", 12, 2.15), ("scurry", (-1.9, -1.45), 3.35)]   # move, where to, when
m = route(t, start=(-1.5, -1.35), plan=PLAN, yaw=40, toward=CAM_POS, cheat=0.7)
```

On the spot: `move(t, "run", None, t0, t1, at=(x, y, z), yaw=35)`, or `("spot", "run", t0, t1)` in a plan.

In a plan, each entry has to be over before the next one takes him (0.3 s before a move's start, 0.2 s before a
turn's). Work the times out with `move_time()`. If one would still be going, `route()` hurries it to arrive in time;
it never jumps him to the end.

What to know:

- **`toward` and `cheat` keep his face in the picture.** His face is flat on his front, so side-on he shows none (the
  audit of the wet-shirt film: walkers "side-on and faceless"). `toward` is the camera's position and `cheat` (0 to 1)
  turns his body that far from the way he is going toward it. His feet still step along the path. About 0.7 for a
  walk across the frame.
- **How long it takes.** `move_time("walk", metres)` gives a move's length at its own pace; plan the shot's length
  with it. Give `t1` to make him arrive at a set moment instead (the steps get quicker or slower; a `run` slowed a
  lot stops looking like a run, so pick `walk`).
- **What the clip adds is added.** `yaw`, `lean`, `pitch`, `squash` and `tip` passed to `act_move()` go on top of the
  move's own. `arm_l` or `arm_r`, if passed, replace the move's arm: that is the arm holding something.
- **Use `act_move()` for every frame of the shot**, also while he stands (before `t0` and after `t1` the move hands
  back a standing pose). Mixing `act()` and `act_move()` in one shot leaves his body lifted where the move left it.
- **A camera that follows him rides the held pose:** work out where he is at `pose_time(t)`, not `t`. Sol is on twos
  and the camera on ones, so a camera following his exact position makes him judder in the frame.
- **Feet.** A planted foot stays where it was put (the cycle runs on distance covered, not on the clock). `walk`,
  `scurry`, `sneak`, `strut` and `trudge` always have a foot on the ground; `run` and `skip` leave it for a moment on
  each step and come back down. His shadow stays on the ground under him.
- **Emotions are the clip's.** The moves do not change his eyes. Pairings that fit: `strut` with `smug`, `trudge`
  with `sad`, `scurry` with `shocked` or `panic`, `skip` with `happy`, `run` with `determined`.

## Adding or changing a move

A move is one line of numbers in `GAITS` (step length, pace, how long each foot is down, bounce, rock, lean, arms,
flame). Copy the nearest one, rename it, change the numbers, add it to `clips_moves.py`'s `DEMO`, and render its demo
shot. Keep `duty × step` under 0.105: his legs show 0.06 below his body and cannot reach further.

## Her notes on the first reel (d2), 2026-12-01

"the skip looks rly cluncky do u just wanna have bounces that have a longer time to come down so its less janky
looking? i think for the last animation the walk animation like phases and teleports a bit"

- **Skip.** It was in the air 0.06 s a hop: one drawn pose (he is drawn 12 poses a second), so he popped up and was
  down again. Now: fewer, longer hops (`rate` 1.5, `duty` 0.19: 0.41 s in the air, five drawn poses) with `hang`, which
  floats him near the top. Time in the air a step is `(0.5 - duty) / 0.5 / rate`; keep it over a quarter of a second.
- **The chained shot.** The plan started the turn at 2.15 s, but the 1.2 m walk needed until 3.05 s, so he jumped the
  last 48 cm. The plan's times are now right and `route()` can no longer jump (see above).

## Known flaws in the reel

- `sneak` holds his arms up in front, but from the front they hardly show; it reads mostly as a slow crouched creep.
- In the demo shots the `smug` star (strut) and the `!` (the chained shot) sit away from his head: the marks are
  placed in the rig's space and the demo turns him toward the camera. A real shot places its marks from its own
  camera, as always (current-rules.md, section 3).
- His feet are small in the frame; the body's rock, bounce and lean carry each move.
