"""First request to Gemini 4 Neon for the broom episode (2026-11-29).
Usage: python3 build_prompt.py <workflow dir> <out.txt>
Topic from the tracker (General tab, first "Not Done" row). Elaine's direction for it, 2026-11-29:
"for the next topic lets situate this like sol is in a witches tower and shit and has a witch hat lol"."""
import sys, pathlib
wf = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
def f(p):
    return (wf / p).read_text()
brief = """You are writing the script and the animation plan for one episode of Ignite's short science videos
(vertical 9:16). Do not use any tools and do not ask questions: answer in ONE message with the finished document.
Everything you need is pasted below.

TOPIC: "Why can you balance a broom more easily when the heavy end is on top?"

ELAINE'S DIRECTION FOR THIS EPISODE (she directs these videos), word for word:
  "for the next topic lets situate this like sol is in a witches tower and shit and has a witch hat lol"

So: the whole film is set in ONE room at the top of a witch's tower, and Sol wears a witch hat from the first frame
to the last. The broom is a witch's broom.

A. ONE MINUTE AT MOST. This is a hard cap from Elaine ("1 min vidoes max"). Aim for 50 to 58 seconds, 110 to 130
   spoken words, 8 to 11 shots. Real pace of the voice: 2.3 words a second, plus 0.3 s at each comma and 0.5 s at each
   full stop or question mark inside a line, plus about 0.2 s for a word in ALL CAPS. At least 0.8 s of quiet between
   two lines; a line starts at least 0.5 s into its shot and ends at least 0.7 s before the shot does; no line over
   22 words; no shot over 10 s. Add your timings up and state the total: if it is over 58 s, cut scope, not the "why".

B. ONE IDEA, EXPLAINED PROPERLY, WITH THE WHY. The idea: the higher the weight sits above your hand, the more slowly
   the broom tips over, and a slow tip gives you time to move your hand back under it.
   The real physics, for you to get right (the Accuracy note says what was simplified):
   - Balancing a stick on your hand is catching it over and over: it starts to lean, you slide your hand back under
     the weight before it has leaned too far. What matters is how FAST it leans.
   - Gravity pulls a weight down just as hard wherever it sits on the stick. But to lean the stick by the same angle,
     a weight near your hand only has to move a short way, and a weight far above your hand has to swing through a
     much longer arc. Same pull, longer trip: the high weight takes longer to tip. (For a small weight on a light
     stick the tipping time grows with the square root of its height: four times higher, twice as slow. In the
     language of physics: gravity's turning force grows with the distance, but the resistance to being turned grows
     with the distance squared.)
   - A real broom is a long handle plus a head, so the difference between its two ways up is smaller than between a
     pencil and a broom, but it is real and easy to feel. Do not give an exact figure for the broom.
   - Heavy end DOWN (the head resting on the hand, the bare handle up): the weight is right by the hand, the broom
     whips over before you can react. Heavy end UP: it leans slowly, lazily, and there is time to shuffle under it.
   Model lines for the explanation, in the voice wanted. Use them or better them, but do NOT shorten them into
   telegrams or split them into pairs of clipped sentences; every thought is one natural spoken sentence joined with
   "because", "so", "and":
     "Balancing is really just catching: it starts to lean, and you slide back under it before it falls."
     "Gravity pulls just as hard either way, but a weight down by your hand only has a short way to fall, so it is
      over in a blink."
     "Up high, that same weight has to swing through a much longer arc to lean the same amount, so the broom tips
      slowly."
     "And slow is good, because slow gives you time to catch it."
   The definite conclusion (one sentence, said outright, Sol listens through it and nods after it), for example:
     "A broom balances best with the heavy end on top because a high weight tips over slowly, and that gives you time
      to catch it."
   Show the comparison ONCE in a clear steady close-up without Sol: two identical brooms standing side by side on the
   same table edge or stone ledge, one head-down and one head-up, both let go at the same lean at the same moment; the
   head-down one is flat on the table while the head-up one is still on its way. Gold arrows trace the two arcs (short
   arc, long arc). The same broom model, size and colours in every shot of the film.

C. THE STORY SHAPE (yours to write; this is the shape the rules ask for)
   - A calm, friendly opening: the Narrator greets Sol or remarks on the hat or on what he is up to.
   - Then the trouble happens TO Sol, big and obvious: he tries to balance the broom the easy-looking way (head down
     on his raised arm nub, handle in the air), it whips over at once and hits something in the room. A clear hit, a
     one-frame impact flash, a big reaction, then a second or two of silence before the Narrator says anything.
   - The Narrator has him turn it over; it works; Sol is amazed; the Narrator explains why (section B).
   - The conclusion sentence; Sol looks up, listens, nods, then the pleased face.
   - A short closure scene that brings it back to real life with a "next time you..." line and one last gag on Sol
     that the Narrator does NOT comment on afterwards. It is a witch's broom in a witch's tower: use that. The picture
     is the joke.
   - Humour: the Narrator is a fond, straight-faced old gentleman (Arthur). ONE big PG old-fashioned outburst in the
     whole film at most (not "OH MY GOODNESS" and not "HOLY CHEESE AND CRACKERS", those are used up; pick another in
     the family), saved for the best moment. No "Got it?" endings. Each gag once. Do not reuse the gags of earlier
     films (the catfight, the slip, the splash, the bow-and-dunk).

D. THE WITCH HAT. One simple one-piece pointed hat with a wide brim, deep plum-indigo with one plain band and a small
   gold buckle, a slightly crooked floppy tip. It sits on top of Sol's flame tip, tilted back, and its brim stays
   ABOVE his eyes and clear of his face from every camera height, including from above and while he nods. It never
   comes off, never covers his eyes, never changes. The floppy tip may wobble a beat behind his bounces. His emotion
   marks (question mark, dots, bulb, stars, flowers) sit right beside his head, within a quarter of his width, never
   up above the hat. Sol wears nothing else. Avoid shots from straight overhead (the brim would hide him).

E. THE SET: THE TOP ROOM OF A WITCH'S TOWER, IN THE COMIC-BOOK 3D LOOK. The film is rendered directly in Blender
   (EEVEE, toon shading, no outlines, 24 fps, Sol and his props animated on twos, camera smooth). Elaine liked the
   last film's look and wants it kept: strong low golden light against deep indigo and plum shadows with halftone
   dots inside the shadows only, hand-painted textures, windows that glow, bold flat 2D shapes for splashes, puffs
   and impact frames. A witch's tower suits it: late golden sun pouring through one tall arched window (with a view of
   treetops and a far-off hill far below, so we know we are high up), deep plum stone walls curving round, a cauldron
   whose brew gives a soft green glow from below. Make it the lively, cute version, never spooky or grim: a round
   room with a worn patterned rug, a fat iron cauldron on its stand, a crooked shelf of round potion bottles, a stack
   of fat books, bundles of herbs and a string of paper stars hanging from a beam, ivy creeping in round the window, a
   potted plant or two, a crescent-moon window pane or weathervane, a spiral stair opening. Everything that hangs is
   fixed to what holds it. One or two tiny background Sols in softer amber, each in a small plain witch hat, may be
   busy at the edge of the room (stirring, reading, dusting) as long as they are never on the line behind Sol, the
   broom or the thing being explained, and never do the same thing as him. No cats, no people, no creatures.
   Keep the build modest: ONE room, a short list of one-piece props with fixed places that you state once, and say
   which wall each shot looks at. Say what each surface is (old stone, worn wood planks, iron, glass, woven straw).
   NO words, letters, numbers or runes anywhere in the picture (books and bottles are blank or carry a plain star or
   moon shape).

F. SOL AND THE BROOM. The broom is a classic witch's besom: a straight wooden handle and a fat round bundle of straw
   twigs bound with one cord, clearly head-heavy, about one and a half times as tall as Sol with his hat. Sol is
   small, round, silent and mouthless, with two short arm nubs and two stubby legs. He balances the broom on one
   raised arm nub held out to his side (his nubs do not stretch or reach), and he keeps it up by shuffling his whole
   body left and right on his feet, eyes up at the top of it. His feet stay on the floor (no hops; a shuffle or a
   scurry is fine). When he turns the broom over he does it as one plain visible action: he sets it on the floor and
   stands it up the other way; nothing flips by itself or swaps ends between shots. A tipped broom falls like a real
   one and lies where it lands until he picks it up.

CAMERA (Elaine loves dynamic 3D camera work). The first shot opens with a fly-in: start outside, high up beside the
tower, and sweep in through the arched window and down onto Sol (go through the open window, never through a wall).
Every shot has a different angle and no two neighbouring shots share a framing: low and looking up at the wobbling
broom top, high three-quarter, over Sol's shoulder, riding up the handle, an orbit, a slight Dutch tilt on the shock.
Travel at the start or end of a shot and settle while something has to be read. The science close-up keeps a slow
steady camera with its subject in the upper half of the frame (captions sit at 82% of the height). A long shot never
sits still. No more than one close-up without Sol in a row.

WHAT TO RETURN
One plain-text episode document in the format of SCRIPT V12 for the wet-shirt film (pasted at the very end), kept
COMPACT:
1. Title line (SCRIPT V1) and header: runtime, number of shots, spoken word count, voice, timing note.
2. "DIALOGUE AND WHAT SOL DOES": every shot in order with the Narrator's exact final words and what Sol does.
   Expression names in CAPITALS, only from the 38 names in the expression list pasted below.
3. "HOW IT IS FILMED": the set and its surfaces, the light, the fixed place of Sol and of every prop, the hat, the
   broom, how the arcs are drawn, the camera idea, the gags (each used once), what stays identical from shot to shot.
4. One "CLIP NN" block per shot, AT MOST EIGHT LINES each: Camera (timed), Action (timed), Eyes (timed, each face at
   least 0.8 s, each swap on a bounce), Narrator window (start-end, word count), Arrows/overlays, Sound, Props.
5. "Accuracy": the real physics, what is simplified, what is uncertain.
6. TITLE (a plain question a viewer would click, title case) / DESCRIPTION in the tracker's style (the question, then
   "Sol and the Narrator find out:", the answer in plain sentences, the twist last; no dash characters) / five
   everyday HASHTAGS of this video's own.

HARD RULES (from the pasted guidelines; "current-rules.md" wins every disagreement, and any rule that exists only
because of the old AI paint pass no longer applies: there is no painter, what is planned is what is seen)
- Narrator only. Sol is silent and mouthless and answers by acting. Every face at least 0.8 s; each swap rides a
  bounce; the indigo stress shade comes off as soon as the moment is over.
- A line is said only when the thing it is about is already on screen.
- Every sound effect and every line ends inside its own shot. Not a sound on every face: in a chain of faces, sound
  one, skip one.
- Sounds for what physically happens (the broom clattering down, whatever it hits, the cauldron bubbling).
- The film ends on Sol's reaction, on the last frame, no fade and no black.
- No AI-slop sentences: no two short flat sentences set against each other, no clipped clauses with the joining
  words taken out, no term stuck on after a colon. Read every line aloud.

THE PASTED CONTEXT
"""
parts = [
 ("GUIDELINE 1 (wins every disagreement): guidelines/current-rules.md", f("guidelines/current-rules.md")),
 ("GUIDELINE 2, the look (Elaine's production guidelines; outlines were later dropped, see guideline 1): guidelines/style-2.5d-slice-of-life.md", f("guidelines/style-2.5d-slice-of-life.md")),
 ("GUIDELINE 3 (older; its 'Current additions' box is current): guidelines/video-script-guide.md", f("guidelines/video-script-guide.md")),
 ("GUIDELINE 4 (older; shot planning and Sol's acting; anything about painted stills no longer applies): guidelines/shot-integration-and-sol.md", f("guidelines/shot-integration-and-sol.md")),
 ("CHARACTER REFERENCE: guidelines/sol-3d-model.md", f("guidelines/sol-3d-model.md")),
 ("CHARACTER REFERENCE, the expression set (38 names) and its marks: assets/sol-3d/eyes/README.md", f("assets/sol-3d/eyes/README.md")),
 ("EMOTION SOUNDS available (one per mood): amazed, bewilderment, cold-chill, confident, curiosity, daydreaming, exclamation, fearful, glee, greetings, heartbreak, inspiration, joy, laughter, love, pleased, pride, sadness, shocked, showmanship, shyness, sighing, sleepy, smirking, surprise, thought, worry, complete. Plus squeaks, boings and twinkles; other sounds (wood clatter, glass clink, bubbling, a whoosh) can be found.", ""),
 ("EXAMPLE, the script Elaine read and liked for an earlier topic: episodes/coffee_ring/script.txt", f("episodes/coffee_ring/script.txt")),
 ("FORMAT EXAMPLE, the last film's script (V12, 3D; it ran 2 min 25 s, which is why the one-minute cap now exists; copy its FORMAT, not its length): episodes/wet_shirt/script.txt", f("episodes/wet_shirt/script.txt")),
]
body = brief + "".join(f"\n\n<<<<< BEGIN {h} >>>>>\n{t}\n<<<<< END >>>>>" for h, t in parts)
out.write_text(body); print(len(body), "chars")
