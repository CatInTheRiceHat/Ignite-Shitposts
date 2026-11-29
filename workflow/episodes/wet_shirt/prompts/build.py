#!/usr/bin/env python3
"""Build the paint prompts and the Higgsfield request list for the wet-shirt episode (script V9, VERTICAL 9:16).

Usage: build.py <out.json> style=<media id> turn=<media id> [swatch=<media id>] <clip>=<skeleton media id> ...
       add  first=1  when the style image is a frame of an EARLIER film (clip 1, before this film has a frame of its own)
Writes prompts/<NN>-paint.txt for each clip named and <out.json> = {"requests": [...]} for generate_video_batch.
Which style image each clip gets (see REF below):
  "film"    a painted frame of this film's street corner, with Sol in his tee
  "look"    the same frame, used ONLY for its paint treatment (the cloth close-ups, which show no street and no Sol)
  "swatch"  strips of this film's painted wall and bricks, paint only (the closure scene, where Sol wears no tee;
            a frame with the tee in it would put the tee back on him)
Rules (guidelines/current-rules.md): never the word for the opening under a nose, no mood words, numbered beats,
physics as rules, every prop's place named, only what is in frame, every expression named with its time.
"""
import json, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
HEAD = ("Repaint this blockout video as a finished hand-painted gouache animation. VERTICAL 9:16 portrait frame, frame for frame: "
        "keep the exact camera move, framing, timing and every pose from the source video, and paint only what each source frame shows, "
        "adding no other characters or objects.\n\n")
SOLP = ("Character: the flame-shaped figure is Sol, exactly the mascot in the reference images (the turnaround sheet shows his shape "
        "from every side, without clothes). Round, plump gumdrop body with a red outer layer, an orange middle layer and a broad cream "
        "inner flame for the face. At rest his face is plain smooth cream with exactly two small tall navy #1C2447 oval eyes set low "
        "and close together, solid dark with no whites or highlights, and nothing else on it: nothing is drawn above his eyes and "
        "nothing below them. His eyes change ONLY as the beats below say; copy his eyes from each source frame exactly, the same "
        "shape, size and place. Short stubby rounded arm nubs and two tiny blunt stubby red feet; his arm nubs stay the same short "
        "length in every frame and never stretch or grow. Sol gives off no sparks, particles or smoke. His layers and face move "
        "together as one body with a small soft wobble that settles. He keeps the same size and the same place in the frame as in "
        "the source video. The small floating marks near him (a yellow star, yellow dashes, a question mark, an exclamation mark, "
        "dots, pink cheek marks) appear ONLY in the frames where the source video shows them, in the same place and size, and vanish "
        "when the source stops showing them.\n\n")
TEE = ("CLOTHES: Sol wears ONE plain light-gray cotton T-shirt and nothing else. It is the light gray cloth in the source video: it "
       "covers his round body from just above his feet up to just under his eyes at the front, where its neck dips in a soft U, "
       "and at his sides and back it comes up to just above his arm nubs, with one tiny gray sleeve on each arm nub. His two eyes "
       "and the cream face around and above them always show above the neck of the tee, and above that the top of his flame is "
       "bare red and orange. TEE RULE: the tee is the same in every frame: the same plain light gray, the same shape and the same "
       "edges as in the source video, soft matte cotton with a few gentle folds; no words, no logo, no pocket, no pattern, no "
       "buttons, no collar. It never rides up over his eyes, never turns into another garment and never comes off. EYES RULE: his "
       "eyes are never on the tee. They are always on his cream face, just above the neck of the tee, exactly where the source "
       "video shows them, in every frame, also while he bounces, bows, squashes or shakes; the tee itself is plain cloth with no "
       "eyes and no face on it. ")
DRY = ("DRY RULE: the tee is dry, clean, even light gray all over in every frame: no dark patch, no stain and no spot anywhere on it. ")
PATCH = ("WET PATCH: one dark charcoal-gray wet patch lies on the chest of the tee, below his face, a little toward the LEFT of the "
         "frame when he faces us, exactly where the source video shows the dark gray area. PATCH "
         "RULE: it is ONE patch, the same shape, the same size and the same place on the tee in every frame %s, with a clean soft "
         "edge; it never grows, shrinks, fades, drips, runs or spreads. The rest of the tee stays dry light gray. Sol himself is "
         "never wet and nothing drips off him. ")
PANTS = ("CLOTHES: in this shot Sol wears NO shirt. He wears ONE little pair of plain light-gray cotton pants and nothing else: the "
         "light gray band in the source video, wrapped low round the very bottom of his round body, well below his eyes, with "
         "his two stubby red feet out of the bottom. His whole cream face, his eyes and his cheeks show above the pants. PANTS RULE: the pants are the same in every frame: the same plain light gray, "
         "the same height and edges as in the source video; no words, no logo, no pocket, no pattern, no belt. They never ride up "
         "over his face and never come off. Everything above the pants is his bare flame body: red, orange and the cream face. ")
STREET = ("Scene: a sunny street corner just after rain. Sol is on a sidewalk of warm terracotta bricks with thin darker joints, "
          "with a pale cream stone kerb along its front edge. In front of the kerb is the road: smooth dark blue-gray wet asphalt. "
          "Behind the sidewalk is a corner shop: a butter-cream wall, one plain teal door with a small round knob, tall windows "
          "with white frames and a row of small pastel shapes on the sill inside, and above them one long cloth awning in red and "
          "cream stripes with a pointed fringe. Clear blue sky, warm sunshine after rain, soft cool shadows, a little glow on the "
          "wet road, so the place has depth and life. BLANK RULE: no words, letters, numbers, signs or logos anywhere: the awning, "
          "the windows, the door and the walls are all plain. ")
PROPS = "PROP RULE: every one of these things stays exactly where the source video shows it, the same in every frame; nothing is added and nothing disappears. "
BRICK = ("BRICK RULE: the bricks of the sidewalk are dry and bare in every frame: no puddle, no wet mark, no drops, no dark "
         "blot, no spill, no stain and no reflection ever appears on the sidewalk, under Sol, in front of him or anywhere "
         "else. The only shadow on the bricks is the small soft shadow directly under his body. ")
GROUND = "GROUND RULE: his feet rest on the bricks in every frame and his shadow lies under his feet. "
ARMS = "ARM RULE: his arm nubs stay the same short stubs in every frame; he never reaches for or holds anything. "
KERB_PUDDLE = "ONE shallow pale-blue rain puddle lies on the road beside the kerb, where the source video shows it; it is the only puddle. "
WEAVE = ("Repaint this blockout video as a finished hand-painted gouache animation. VERTICAL 9:16 portrait frame, frame for frame: "
         "keep the exact camera move, framing and timing of the source video, and paint only what each source frame shows. There is "
         "NO character in this shot: add no figure, no face, no eyes, no hand and no creature anywhere.\n\n"
         "Scene: an extreme close-up of plain light-gray cotton cloth, so close that each woven yarn looks as thick as a rope. "
         "Thick, soft, round light-gray yarns are woven over and under each other in a plain basket weave, two layers deep, exactly "
         "as in the source video. YARN RULE: they are the same yarns in every frame: the same number, the same thickness, the same "
         "light gray and the same places; they never move, bend, fray, split or change colour, and nothing grows on them. Paint "
         "them as soft matte cotton with a little fuzz at the edges. ")
NOLIGHT = ("LIGHT RULE: paint no arrows, rays, beams, lines, sparkles or glints: the light is drawn in afterwards. ")
WET = ("The cloth is seen from the side, cut through like a slice of cake: the round cut ends of the yarns that run toward us show "
       "as plain soft gray discs, and the long yarns wave over and under them. The cloth is soaked: clear pale-blue water fills "
       "every gap between the yarns and lies in ONE smooth level sheet just above the top yarns. The water's top surface is one "
       "straight, calm, glassy line across the frame, at the same height in every frame. WATER RULE: the water is perfectly "
       "still: no ripples, bubbles, drops, waves or splashes, and its level never changes. Above the water is plain warm cream "
       "air; below the two layers of yarn is plain soft gray cloth, out of focus. DISC RULE: the cut ends are plain flat gray "
       "discs with nothing on them. ")

RING = "two round navy rings with white centres"
ARC = "two small upward-curved navy arcs, like ^ ^"
CLOSED = "two small downward-curved navy lines, like closed eyelids"
GLARE = "two navy half-rings with white centres, each cut flat across its top and slanted down toward the middle of his face"
CHEV = "two sideways chevrons with rounded tips, pointing at each other like > <"

CLIPS = {
    "1": dict(ref="film", wear=TEE + DRY, scene=STREET + KERB_PUDDLE + "Street furniture, where the source video shows it: two dark "
              "green lamp posts with cream glass lanterns, one string of plain red, yellow and teal cloth flags between them, one red "
              "fire hydrant, and one round terracotta planter of yellow marigolds. Beyond, across a side street: plain pastel "
              "buildings and round green trees. " + PROPS + BRICK,
              beats="Beats: 1. CAMERA MOVE: the shot opens high in the air over the wet road, looking down on the whole street corner, and "
              "flies smoothly down toward Sol, levelling out low in front of him at 2.0 seconds, exactly as in the source video; then "
              "it drifts slowly to the right. Only the camera moves; the street does not change. 2. From the first frame Sol stands on "
              "the sidewalk in his dry gray tee, tall, chest out, swaying a little. His eyes are two small navy half-ovals, flat along "
              "the bottom and rounded on top, and one small yellow four-point star floats beside him. He blinks once at 2.9 seconds. "
              "3. At 4.45 seconds the star is gone: he dips and springs up, his eyes become " + ARC + ", both arm nubs go up, and two "
              "little fans of yellow dashes appear above his sides. He gives two small bounces on the spot, feet on the bricks, and "
              "holds that pose to the last frame. " + GROUND + ARMS),
    "2": dict(ref="film", wear=TEE + PATCH % "from 1.45 seconds to the last frame", scene=STREET + KERB_PUDDLE + "Where the source video "
              "shows them: a string of plain red, yellow and teal cloth flags, one red fire hydrant, one round terracotta planter of "
              "yellow marigolds, and a round green tree at the corner. " + PROPS +
              "CAR: ONE small rounded cartoon car in plain teal, with dark blue windows, four dark wheels with pale hubs and two cream "
              "headlights; no driver is seen, and it has no number plate and no words. CAR RULE: it crosses the road once from left to "
              "right between 0.3 and 1.9 seconds, exactly as in the source video, and then it is gone for the rest of the shot; no "
              "other car ever appears. " + BRICK,
              beats="Beats: 1. The shot opens high over the road, looking across it at Sol on the sidewalk. He stands in his dry gray tee "
              "with both arm nubs up; his eyes are " + ARC + ". Before 1.45 seconds the tee has no dark patch. 2. At 0.3 seconds the "
              "teal car comes in fast from the left along the road; at 1.0 second its wheels go through the puddle by the kerb, and it "
              "leaves the frame on the right by 1.9 seconds. 3. SPLASH: from 1.05 to 1.9 seconds one sheet of blue water drops flies "
              "up out of the puddle, over the kerb and onto the front of Sol's tee, exactly where the source video shows the drops. "
              "SPLASH RULE: every drop lands on Sol's tee; no water lands on the bricks; after 1.9 seconds there are no drops in the "
              "air. 4. At 1.42 seconds he jolts: he rocks back on planted feet with both arm nubs up, then springs upright again. His "
              "eyes become " + RING + ", the top of his flame turns a deep indigo blue that fades toward his face, exactly as much as "
              "the source shows, and a few thin dark lines hang at the upper side of his face. From 1.45 seconds the dark wet patch "
              "is on his tee. CAMERA MOVE: from 1.5 to 1.95 seconds the camera pushes in quickly on him, then creeps in slowly. "
              "5. From 2.0 to 5.2 seconds he stands frozen, bowed forward a little, staring down at the patch on his tee, indigo on "
              "top, ring eyes. 6. At 5.2 seconds the indigo and the lines are gone and he is his normal red and orange from then on; "
              "he lowers his body a little and his eyes become " + CLOSED + ". 7. At 7.5 seconds he straightens and leans forward, arm nubs a "
              "little out; his eyes become " + GLARE + ", looking down at the patch, and stay so to the last frame. " + GROUND + ARMS),
    "2b": dict(ref="film", wear=TEE + PATCH % "from the first frame to the last", scene=STREET + PROPS + BRICK,
               beats="Beats: 1. The camera is low and close in front of Sol, a little to one side, and moves in on "
               "him very slowly. Nothing else in the street moves, and there is no car and no water in the air. 2. From the "
               "first frame Sol stands UPRIGHT in his gray tee, facing the camera, with the dark wet patch in plain view on the "
               "chest of the tee. He stays upright for the whole shot: he never bows, tips or leans forward. His eyes are " +
               RING + ", looking down. 3. At 0.45 seconds he sinks a little, straight down, and his eyes become " + CLOSED +
               ". He holds that until 3.0 seconds. 4. At 3.0 seconds he rises tall with his arm nubs a little out; his eyes "
               "become " + GLARE + ", looking down, and stay so to the last frame. PATCH PLACE RULE: the dark patch is ON the "
               "cloth of the tee in every frame; nothing dark is painted on the ground. FACE RULE: nothing is drawn above his "
               "eyes at any time: no brows, no lashes, no lines. " + GROUND + ARMS),
    "3": dict(ref="film", wear=TEE + PATCH % "from the first frame to the last", scene=STREET + "Where the source video shows them: the "
              "edge of one terracotta planter of yellow marigolds at the left, a round green tree at the corner, and from 2.5 seconds "
              "the edge of ONE pale-blue puddle on the road at the very bottom of the frame. " + PROPS + BRICK,
              beats="Beats: 1. The shot opens low at Sol's side, three-quarter on him. In the first quarter second his eyes are " + GLARE +
              ". 2. At 0.25 seconds his eyes become " + CHEV + ". From 0.3 to 1.85 seconds he puffs out wide and shakes his whole body "
              "fast from side to side on the spot, like a wet dog, with both arm nubs tucked at his sides and both feet on the bricks. "
              "SHAKE RULE: nothing flies off him: no drops, no spray, no lines; the dark patch on his tee stays exactly as it is. "
              "3. At 1.9 seconds he stops dead. CAMERA MOVE: from 1.9 to 2.9 seconds the camera swings round to face him, then pushes "
              "in slowly. At 2.0 seconds his eyes are two navy ovals again and one navy question mark floats beside him until 2.9 "
              "seconds; he bows forward and looks down at the patch on his tee, which is still there. He blinks once at 3.0 seconds. "
              "4. From 3.5 to 4.1 seconds he slowly lifts his eyes and looks up at the camera. 5. At 4.3 seconds his eyes become " +
              CLOSED + " and two small soft pink marks appear on his cheeks, one under each eye; from 4.6 to 5.1 seconds he nods once. "
              "6. At 6.55 seconds the pink marks are gone, his eyes are two navy ovals, he tilts to one side and looks up, and one "
              "navy question mark floats beside him to the last frame. " + GROUND + ARMS),
    "4a": dict(ref="film", wear=TEE + PATCH % "from the first frame to the last", scene=STREET + PROPS + BRICK,
               beats="Beats: 1. Sol stands facing the camera in his gray tee. In the first second one navy question mark floats beside "
               "him and he is tilted a little; at 0.9 seconds the question mark is gone. His eyes are two navy ovals in every frame. "
               "2. From 0.5 to 1.0 second he straightens, bows his head and looks down at his own tee, and then he holds completely "
               "still to the last frame. 3. CAMERA MOVE: from 0.6 to 3.7 seconds the camera pushes smoothly in on the DRY light-gray "
               "chest of his tee, low on the right of the frame beside the dark patch, until that plain gray cloth fills the frame, "
               "exactly as in the source video. The cloth it closes in on is dry, even light gray with a soft woven texture. " +
               NOLIGHT + GROUND + ARMS),
    "4b": dict(ref="look", weave="The cloth is DRY, seen from above at a steep angle. The gaps between the yarns are empty air: you can "
               "see down between the top yarns to the yarns of the layer below, a little darker. Above the far edge of the cloth is "
               "plain warm cream light. There is no water anywhere in this shot. ",
               beats="Beats: 1. CAMERA MOVE: in the first second the camera settles in over the cloth; after that it drifts very slowly "
               "to the right, exactly as in the source video. 2. Nothing else moves: the cloth lies still in warm sunlight for the "
               "whole shot. " + NOLIGHT),
    "5": dict(ref="look", weave=WET,
              beats="Beats: 1. CAMERA MOVE: in the first second the camera slides in from the left along the slice of wet cloth; after "
              "that it drifts very slowly to the right, exactly as in the source video. 2. Nothing else moves: the wet cloth and "
              "the water are perfectly still for the whole shot. " + NOLIGHT),
    "6": dict(ref="film", wear=TEE + PATCH % "from the first frame to the last", scene=STREET + PROPS + BRICK,
              beats="Beats: 1. The camera is low and close in front of Sol and a little tilted; it creeps in very slowly. 2. From the "
              "first frame Sol is crouched right down on his two feet, squashed low and wide, bowed forward, with his two navy oval "
              "eyes looking down at the dark patch on his own tee. Three small navy dots float above him until 1.6 seconds. 3. From "
              "1.45 to 1.75 seconds his eyes slide up to look straight at the camera; nothing else moves. 4. At 2.0 seconds he pops "
              "back up to his full height with a small wobble that settles; his eyes become " + CLOSED + " and two small soft pink "
              "marks appear on his cheeks, one under each eye, to the last frame. " + GROUND + ARMS),
    "7": dict(ref="look", weave=WET,
              beats="Beats: 1. CAMERA MOVE: in the first 1.2 seconds the camera moves in closer and a little lower, so that the top of "
              "the water and the top layer of yarns fill the upper half of the frame; after that it drifts very slowly to the right, "
              "exactly as in the source video. 2. Nothing else moves: the wet cloth and the water are perfectly still for the "
              "whole shot. " + NOLIGHT),
    "8": dict(ref="film", wear=TEE + PATCH % "from the first frame to the last", scene=STREET + "At the very bottom of the frame, where "
              "the source video shows it, is the edge of ONE pale-blue puddle on the road. " + PROPS + BRICK,
              beats="Beats: 1. The camera faces Sol straight on; he is in the upper half of the frame. From the first frame to 4.75 "
              "seconds he stands COMPLETELY STILL, facing the camera, like a statue: he does not sway, bob, blink, turn or move his "
              "arm nubs. His eyes are " + CLOSED + ". The dry light-gray half of the chest of his tee is on the right of the frame and "
              "the dark wet patch is on the left of the frame. 2. At 4.8 seconds he dips down, and at 5.0 seconds he springs up tall: his eyes "
              "become two navy ovals with small white four-point sparkles in them, both arm nubs go up, and yellow four-point stars "
              "appear around him, exactly as in the source video. CAMERA MOVE: from 5.0 to 5.35 seconds the camera pushes in a "
              "little. He holds that pose, looking up, to the last frame. " + NOLIGHT + GROUND + ARMS),
    "9": dict(ref="film", wear=TEE + PATCH % "from the first frame to the last", scene=STREET + KERB_PUDDLE + "Where the source video shows "
              "them: one round terracotta planter of yellow marigolds, close to the camera at the start; one dark green lamp post "
              "with a cream glass lantern; one red fire hydrant; and across a side street plain pastel buildings and a round green "
              "tree. " + PROPS + BRICK,
              beats="Beats: 1. CAMERA MOVE: the shot opens high behind the planter of marigolds, looking down past it at Sol from his "
              "side. From 0 to 1.8 seconds the camera comes round the outside of the planter and down to face Sol at eye level, "
              "exactly as in the source video; from then on it moves in on him very slowly. The camera passes round the planter, "
              "never through it. 2. Sol stands tall in his gray tee, tilted back a little, looking up above the camera; his eyes are "
              "two navy ovals in every frame of this shot. He blinks at 0.7, 5.0 and 7.9 seconds. 3. From 1.55 to 2.65 seconds he "
              "bows his head, glances down at the patch on his tee, and looks up again. 4. He stands listening, swaying very "
              "slightly, until 9.0 seconds. 5. From 9.0 to 9.5 seconds he gives one big clear nod, down and up, and the shot ends as "
              "he comes back up. " + GROUND + ARMS),
    "10": dict(ref="swatch", wear=PANTS + "DRY RULE: the pants are dry, clean, even light gray in every frame of this shot: no dark "
               "patch and no stain on them. ", scene=STREET + "ONE shallow pale-blue puddle lies on the bricks of the sidewalk in "
               "Sol's path, exactly where the source video shows it, the same shape and place from the first frame to the last; "
               "it is the only water on the sidewalk and the bricks around it are dry. Where the source video shows them: one "
               "terracotta planter of yellow marigolds at the start, and one red fire hydrant near the end. " + PROPS,
               beats="Beats: 1. CAMERA MOVE: the camera is low and travels along beside Sol, keeping him in the middle of the frame, "
               "exactly as in the source video. 2. From 0.1 to 5.25 seconds Sol walks along the sidewalk toward the right on his two "
               "stubby feet, tall, chest out, rocking a little from side to side with each small step. WALK RULE: he walks on the "
               "ground, one foot always on the bricks; he does not float, hop or slide. His eyes are two small navy half-ovals, flat "
               "along the bottom and rounded on top, and one small yellow four-point star floats beside him. He blinks at 1.7 and 3.6 "
               "seconds. 3. At 5.2 seconds he steps into the puddle. At 5.25 seconds the star is gone, his eyes become " + RING +
               ", both feet shoot forward and both arm nubs fly up, and at 5.5 seconds he sits down in the puddle with a bump; the "
               "camera jolts. SPLASH: from 5.5 to 6.1 seconds a ring of small blue water drops jumps up out of the puddle around him "
               "and falls back into it. 4. FALL RULE: he is one solid body the whole time; he lands sitting upright, never on his "
               "back, and he is up again at once. From 6.05 to 6.5 seconds he pops straight back up onto his feet in the puddle, "
               "turned mostly away from the camera toward the right, with a small wobble that settles. 5. From 6.3 seconds one navy "
               "exclamation mark floats beside him; his eyes stay " + RING + " to the last frame. " + ARMS),
    "11": dict(ref="swatch", wear=PANTS + "WET PATCH: ONE dark charcoal-gray wet patch sits right in the middle of the front of his "
               "pants, exactly where the source video shows the dark gray oval. PATCH RULE: it is the same shape, size and place in "
               "every frame from the first to the last, with a clean soft edge; it never grows, shrinks, drips or spreads, and the "
               "rest of the pants stays dry light gray. ", scene=STREET + "ONE shallow pale-blue puddle lies on the bricks of the "
               "sidewalk under Sol, exactly where the source video shows it, the same shape and place from the first frame to the "
               "last, also after he has left it; it is the only water on the sidewalk. At the very bottom of the frame, where the "
               "source video shows it, is the edge of ONE pale-blue puddle on the road. " + PROPS,
               beats="Beats: 1. The camera faces Sol straight on at eye level and moves in very slowly. 2. From the first frame Sol "
               "stands in the puddle facing the camera, swaying a little; his eyes are " + CLOSED + ". The dark patch is on the "
               "front of his pants from the first frame. 3. At 1.0 second he bows his head and looks down at the patch: his eyes "
               "become two navy ovals looking down, the top of his flame turns a deep indigo blue that fades toward his face, "
               "exactly as much as the source shows, and a few thin dark lines hang at the upper side of his face. 4. At 2.2 seconds "
               "the indigo and the lines are gone and he is his normal red and orange: he lifts his head and looks straight at the "
               "camera with two navy oval eyes, and two small soft pink marks appear on his cheeks, one under each eye. 5. At 2.85 "
               "seconds he turns to the left of the frame and hurries away to the left on quick little steps, feet on the bricks, "
               "exactly as in the source video, until he is leaving the frame at the last moment. " + ARMS),
}
STYLE = {
    "first": ("\n\nStyle: the painted reference image is from an EARLIER film set in a different room. Use it ONLY for its gouache "
              "paint treatment, its brushwork, its sunny light and the way Sol himself is painted; do not copy its room or any of its "
              "objects. Take every object's place and colour from the source video. "),
    "film": ("\n\nStyle: match the painted reference frame from this same film exactly: the same street corner, the same terracotta "
             "bricks, the same butter-cream shop and red-and-cream awning, the same plain light-gray tee on Sol, the same paint "
             "treatment, the same light and the same Sol. Do not copy the reference frame's camera angle or pose; take every "
             "object's place, every pose and the dark patch from the source video. "),
    "look": ("\n\nStyle: the painted reference frame is another shot of this same film, a street scene. Use it ONLY for its gouache "
             "paint treatment, its brushwork and its warm sunny light. Do not copy its street, its buildings or its character: this "
             "shot shows only cloth, and has no character in it. "),
    "swatch": ("\n\nStyle: the painted reference image is two strips cut from this same film: its butter-cream shop wall and its "
               "terracotta bricks. Use them for the paint treatment and the colours of the wall and the sidewalk: paint only, no "
               "objects. Paint Sol as in the turnaround sheet, in the same soft gouache. "),
}
END = ("Soft matte gouache painting with visible brushwork, broad simplified shapes, layered colour, softened painted edges and "
       "subtle paper texture on everything alike. Forms defined by light and colour. No ink outlines, no black linework, not glossy "
       "3D, not vector art. Smooth natural motion, no motion blur, stable background paint texture. "
       "No text, no letters, no captions, no speech, no music.")


def prompt(clip, first=False):
    c = CLIPS[clip]
    if "weave" in c:
        body = WEAVE + c["weave"] + "\n\n" + c["beats"]
    else:
        body = HEAD + SOLP + c["wear"] + "\n\n" + c["scene"] + "\n\n" + c["beats"]
    p = body + STYLE["first" if first else c["ref"]] + END
    low = p.lower()
    for bad in ("mouth", "smil", "happ", "sad ", "angry", "proud"):
        assert bad not in low, (clip, bad)
    return p


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    args = dict(a.split("=", 1) for a in sys.argv[2:])
    first = args.pop("first", "") == "1"
    style, turn, swatch = args.pop("style", None), args.pop("turn", None), args.pop("swatch", None)
    reqs = []
    for clip, vid in args.items():
        c = CLIPS[clip]
        p = prompt(clip, first)
        medias = [{"value": vid, "role": "video_references"}]
        if c["ref"] == "swatch":
            medias.append({"value": swatch, "role": "image_references"})
        else:
            medias.append({"value": style, "role": "image_references"})
        if "weave" not in c:
            medias.append({"value": turn, "role": "image_references"})
        name = clip.zfill(2) if clip.isdigit() else "0" + clip
        (HERE / f"{name}-paint.txt").write_text(p + "\n")
        reqs.append({"index": len(reqs) + 1, "clip": clip, "params": {"model": "gemini_omni_flash_1_2", "mode": "edit", "resolution": "720p",
                     "aspect_ratio": "9:16", "use_unlim": False, "medias": medias, "prompt": p}})
    out.write_text(json.dumps({"requests": [{"index": r["index"], "params": r["params"]} for r in reqs],
                               "clips": {str(r["index"]): r["clip"] for r in reqs}}, indent=1))
    print("wrote", out, [(r["clip"], len(r["params"]["prompt"])) for r in reqs])
