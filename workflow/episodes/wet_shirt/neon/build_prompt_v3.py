"""Third request to Gemini 4 Neon for the wet-shirt episode (2026-11-28), after Elaine watched the first finished cut.
Usage: python3 build_prompt_v3.py <workflow dir> <out.txt>
The pasted guidelines now hold her notes: the look is 3D, Sol wears no clothes, scripts slow down and say why."""
import sys, pathlib
wf = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2])
def f(p, first=None):
    t = (wf / p).read_text()
    if first: t = "\n".join(t.split("\n")[:first])
    return t
brief = """You are writing the script and the animation plan for one episode of Ignite's short science videos
(vertical 9:16). Do not use any tools and do not ask questions: answer in ONE message with the finished document.
Everything you need is pasted below.

TOPIC: "Why does a wet patch look darker on a gray shirt?"

THIS IS A REWRITE AFTER THE FILM WAS MADE. Your script V9 (pasted at the very end, with the build log of the film made
from it) was animated and shown to Elaine, who directs these videos. Her notes, word for word:

  "flags are floating, sol's neck cut is inconsistent, hmm i think we should have sol hold the shirt at his side
   instead of him wearing it. also i think lets just pass on the painted vibe instead lets do like 3d the texture
   depends on what we're seeing and sol we can make him like a plastic sort of texture. i rly like the 3d views which
   is good! so someone commented on the script bc rn its going over it too fast like im not absorbing anything.
   soooo uhhhh lets see if we can fix that somehow by redoing the script he wants more explanation yk and the why most
   importantly. lastly lets not do the last clip so lets find another ending. i think sol can only look good with like
   hat accessories not sure about clothes. make the video again"

What V10 must do:

A. SLOW DOWN, EXPLAIN MORE, AND SAY WHY. This is the main job. V9 gave four ideas in thirty seconds (scattering at a
   boundary, water bends light like cotton, total internal reflection, absorption) and a viewer said he absorbed none
   of it. In V10:
   - One idea per shot. For each idea: say it in plain words, SHOW it, and give the reason behind it before moving on.
   - Answer the "why" under each step, not only the "what". Why does light scatter where two materials meet at all?
     (Light travels at a different speed in each material; every time the speed changes sharply at a surface, part of
     the light is turned back. Lots of tiny surfaces send light off in every direction, which is scattering, and a
     thing that scatters most of the light that hits it looks pale or white.) Why does water change that? (Light's
     speed in water is much closer to its speed in cotton than its speed in air is, so each fiber surface turns back
     far less; the light goes on, deeper into the cloth.) Why does going deeper make it darker? (The dye in the fibers
     soaks up a little light on every pass; light that goes deeper and bounces around inside passes more dye, so less
     of it ever comes back out to your eye.) Why does it come back when the shirt dries? (The water leaves, air fills
     the gaps again, and the strong scattering returns.)
   - Use ONE everyday way in that the viewer already knows, and show it: for example snow or crushed ice is white while
     a solid block of ice is clear, though both are the same clear stuff, because the crushed one is full of
     ice-to-air surfaces; or a frosted window that goes see-through where you wet it. Pick the one you can show most
     clearly with simple one-piece props on the street-corner set, and tie it explicitly to the shirt.
   - Let the Narrator check in with what Sol (and the viewer) just saw before each next step, and let each picture
     sit long enough to read. Keep the real terms (scatter, absorb) but explain each in passing. Total internal
     reflection is optional now: keep it only if you give it its own shot and its own why; otherwise leave it for the
     Accuracy note. Fewer ideas, properly explained, beat more ideas named.
   - Length: up to 110 seconds and about 150 to 190 spoken words. Real pace: 2.3 words a second plus 0.3 s at each
     comma or stop, about a second of quiet after every line, no line over 22 words, no shot over 11 s. A longer
     film is fine if every second is easy to follow. Cut gags before you cut explanation.

B. SOL DOES NOT WEAR THE SHIRT. He wears nothing (the rule is now: no clothes on Sol, ever; a hat is allowed). He
   HOLDS the plain light-gray T-shirt at his side, proud of it: it hangs from one of his short arm nubs, beside him,
   about as tall as he is, facing us. The car's splash hits the shirt he is holding, and the dark wet patch is on that
   shirt. Opening line stays "WOAH Sol, nice shirt." Keep "...Well. That wasn't so nice. Let's fix this shirt up." after
   two seconds of silence. He can now hold the shirt out, shake it, hold it up to the sun, peer at it: use that. If you
   want a hat on him anywhere, it must be one simple one-piece hat and must earn its place; none is needed.

C. THE LOOK IS NOW 3D, NOT PAINTED. The film is rendered directly in Blender: a clean, bright, toy-like 3D world. Each
   thing has the surface it would really have (brick, wet asphalt, woven cotton, glass, water, painted metal) and Sol
   is smooth glossy plastic in his own colours, like a toy of himself. There is no painter any more, so what is planned
   is exactly what is seen: props can be held, things can change shape on purpose (a patch can grow, dry and fade),
   lettering is still not used. Plan for this: say what each surface is, where the light comes from, and use real
   3D camera moves (the director likes them). Close-ups can now show real cotton yarns and real clear water with
   light arrows drawn through them, and can cut between the same yarns dry and wet.

D. A DIFFERENT ENDING. The gray-pants scene is gone: no pants, no slip, no "HOLY CHEESE AND CRACKERS". Write a new
   closing scene that brings the science back to real life and ends the film properly. It should still be funny in
   the old-gentleman, straight-faced way (the picture is the joke; one big outburst at most in the film, PG and
   old-fashioned, only if it earns its place). One good shape, if you agree: Sol holds the shirt up in the sun, the
   patch dries and the gray comes back, which PROVES the explanation (the air is back in the gaps), and then something
   small and funny happens to him. Order of the end: the definite one-sentence conclusion (Sol listens, then nods),
   then the closure scene.

E. NOTHING FLOATS. The pennants under the shop awning hung in the air. Describe every flag, awning and sign as fixed
   to what holds it. Keep the set simple.

KEEP FROM V9: the street corner after rain; the teal car and the puddle; the silence after the splash; the Narrator as
a fond, funny, straight-faced old gentleman (Arthur) who talks to Sol; "funny, not corny"; no AI-slop sentences (each
thought one natural spoken sentence); gold light arrows that thin and dim to bronze as light is absorbed; the
definite conclusion sentence, which may be reworded but must say outright that the cloth never changed color and that
less light is coming back to your eyes because more is absorbed.

WHAT TO RETURN
One plain-text episode document in the format of your V9, from the title line (SCRIPT V10) down to the "Accuracy"
paragraph, then TITLE / DESCRIPTION / HASHTAGS:
1. Header: runtime, number of shots, spoken word count, voice.
2. "DIALOGUE AND WHAT SOL DOES": every shot in order with the Narrator's exact final words and what Sol does.
   Expression names in CAPITALS, only from the 38 names in the expression list below.
3. "HOW IT IS FILMED": the set and its surfaces, the light, fixed places of Sol and every prop, how light is shown,
   the camera idea, the gags (each used once), what stays identical from shot to shot.
4. One "CLIP NN" block per shot: Camera, Action (timed), Eyes (timed), Narrator window, Arrows/overlays, Sound, Props.
5. "Accuracy": the real physics, what is simplified, what is uncertain.

HARD RULES (from the pasted guidelines; "current-rules.md" wins every disagreement, and where a rule exists only
because of the old paint pass it no longer applies)
- Narrator only. Sol is silent and mouthless and answers by acting. Every face at least 0.8 s; each swap rides a
  bounce. His feet stay on the ground (no hops). His arms are short stubs: he can hold the shirt, but he does not
  reach far for anything.
- A line is said only when its subject is on screen. Leave at least 0.3 s between the end of any line or sound and
  the end of its shot.
- The first shot opens with a fly-in from high over the set. Every shot has a different angle; no two neighbouring
  shots share a framing; the camera goes round things, never through them; a long shot never sits still; science
  close-ups keep a slow steady camera and their subject in the upper half of the frame (captions sit low).
- No more than two close-ups in a row without Sol.
- No words, letters or numbers anywhere in the picture.
- DESCRIPTION in the tracker's style (the question, then "Sol and the Narrator find out:", the answer in plain
  sentences, the twist last; no dash characters). Five everyday HASHTAGS.

THE PASTED CONTEXT
"""
parts = [
 ("GUIDELINE 1 (wins every disagreement; holds Elaine's notes of 2026-11-28): guidelines/current-rules.md", f("guidelines/current-rules.md")),
 ("GUIDELINE 2 (older; its 'Current additions' box is current): guidelines/video-script-guide.md", f("guidelines/video-script-guide.md")),
 ("GUIDELINE 3 (older; shot planning and Sol's acting; anything about painted stills no longer applies): guidelines/shot-integration-and-sol.md", f("guidelines/shot-integration-and-sol.md")),
 ("CHARACTER REFERENCE: guidelines/sol-3d-model.md", f("guidelines/sol-3d-model.md")),
 ("CHARACTER REFERENCE, the expression set (38 names) and its marks: assets/sol-3d/eyes/README.md", f("assets/sol-3d/eyes/README.md")),
 ("EMOTION SOUNDS available (one per mood): amazed, bewilderment, cold-chill, confident, curiosity, daydreaming, exclamation, fearful, glee, greetings, heartbreak, inspiration, joy, laughter, love, pleased, pride, sadness, shocked, showmanship, shyness, sighing, sleepy, smirking, surprise, thought, worry, complete. Plus squeaks, boings, twinkles, a car through a puddle and a small splash.", ""),
 ("EXAMPLE, the script Elaine read and liked for an earlier topic: episodes/coffee_ring/script.txt", f("episodes/coffee_ring/script.txt")),
 ("YOUR SCRIPT V9 AND THE BUILD LOG OF THE FILM MADE FROM IT (rewrite it as V10): episodes/wet_shirt/script.txt", f("episodes/wet_shirt/script.txt")),
]
body = brief + "".join(f"\n\n<<<<< BEGIN {h} >>>>>\n{t}\n<<<<< END >>>>>" for h, t in parts)
out.write_text(body); print(len(body), "chars")
