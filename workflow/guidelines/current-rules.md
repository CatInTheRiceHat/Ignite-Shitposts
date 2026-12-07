# Elaine's current rules: read this first

Updated 2026-12-06 with her notes on the memory film's second cut: **the Narrator performed, with CAPS and one shouted line** (section 2) and **the thing a gag is about stays in the picture** (section 5). Before that 2026-12-03 with Elaine's notes on the third cut of the guitar film: **slower: a quarter second between clips (she asked for half a second, watched that cut, guitar-v4, and went back to a quarter the same evening), and an animation ends before the film moves on** (sections 4 and 6), **crowd Sols' arms short, plump and joined like Sol's own** (section 3), **no one-minute cap any more** (section 2), **none or one meme clip a film** (sections 2 and 6), **each little Sol is one clean tier of her colour palette, and a crowd mixes the five tiers** (section 3), a crowd of Sols cheers in squeaks, not with a recording of people (section 6). Before that 2026-12-02 with her notes on the first cut of the guitar film: **his arms are always joined to his body and nothing pokes out beside him ("a must")** (section 1), an action shows its reason and a device is worked the way it works (sections 2 and 5), a crowd cheers and holds nothing without a reason (section 5), **one or two meme clips a film**, and **every emotion gets its own sound, each one over before the next emotion** (section 6). Before that 2026-11-30 with her **anime energy layer** ([style-anime-energy-layer.md](style-anime-energy-layer.md)), an add-on to the 2.5D sheet: cozy by default, with short anime-style hype beats on the comedic moments (fast cuts, low hero angles, snap zooms, snap-to graphic backgrounds, a hook and a counter on screen, a deadpan Narrator); sections 2, 3, 4 and 6. Before that 2026-11-28 (later) with her **production guidelines for 2.5D slice-of-life shorts** ([style-2.5d-slice-of-life.md](style-2.5d-slice-of-life.md)): pure Blender in EEVEE, toon shading and hand-painted textures, no outlines (her correction the same day), Sol on twos with a smooth camera, and the 4×3 audit (sections 1, 3, 4 and 7). Earlier that day, with her notes on the first cut of the wet-shirt video: **the look is now 3D, not painted** (section 3), Sol wears no clothes, scripts slow down and say why (section 2). Before that 2026-11-27 (late), with her notes on the first Neon-written script (more science, a definite conclusion, section 2); earlier that day with her notes on the shower-curtain script and on its first cut (camera and emotions, section 4); before that 2026-11-26, after the coffee-ring episode; first written after the candle episode ("Why does a flame always point up?").

This page collects everything Elaine has asked for into one place, sorted by topic, so a new episode can
start from here. Where this page and an older guide disagree, **this page wins**; the
[superseded list](#superseded-do-not-follow) names the old rules that no longer apply.

Lines in quotes are Elaine's own words. Lines marked *(working practice)* are things learned while
making the candle episode, not preferences she stated. The dated history behind each rule is in the
[critique checklist](checklist.md).

## 1. Sol

- **Use the approved 3D Sol model for every clip.** "can we just make a sol 3d model or smth so we can
  always have the right reference". Approved 2026-11-25: "YES ... that is what i want, lets save that".
  See [sol-3d-model.md](sol-3d-model.md). Do not rebuild Sol by hand or from a description.
- **Sol is round and plump**, "a gumdrop shape", like the mascot images in
  `~/Documents/Ignite Website/public/mascots/`. Not wide, and no twisted flame tip: "rn this sol is kind
  of wide ... and theres a twisted flame tip but sol doesnt have that".
- **How the model is made:** "trace over the mascot outline and then u just inflate the thing", applied
  to `Logo.png`, "except the legs".
- **Legs and arms:** legs are Mascot.png's own leg shape, "tapered at the ends", with a blunt rounded
  tip: "not too pointy look at the reference". Arms are "the same shape", longer. Both stay short stubs.
- **Sol is mouthless, always.** "sol is a mouthless charcter it must only express emotions through
  motion so no random mouths popping up". Happiness is arms up, a bounce, a tilt, a nod. Never a smile.
  Her production guidelines (2026-11-28) say it again: "STRICTLY MOUTHLESS ... Never model, draw, shade, or imply a
  mouth, lips, jaw crease, or open-mouth expression under any circumstance."
- **The expression toolkit** (her production guidelines, 2026-11-28). All of Sol's emotion comes from four things:
  eye shapes and swaps (blinks, squints, `> <` stress eyes, wide eyes); body squash-and-stretch, slumping, fidgeting
  and snappy posture changes; colour and mood shifts ("shifting to dark purple during stress beats"); and emotion
  marks around him (stress scribbles, sweat drops, steam, sparkles, impact lines). The sheet says the marks are flat
  2D; asked about it the same day she said **"keep the 3d expression effects"**, so his marks stay the inflated 3D
  ones in the eyes model. The stress colour is the indigo shade she picked on 2026-11-26 (section 4), confirmed
  ("yes").
- **Face:** plain cream with two navy (#1C2447) oval eyes close together and low on the face, and
  nothing else. Eyes that are "so far apart" are wrong. This is his resting face. Planned anime expressions
  (section 4) may change the eyes or add a small mark for a beat; anything unplanned is still a glitch.
- **Cartoony blinks are wanted.** "i like the cartoony blinks" (2026-11-25). Leave the painter's short
  closed-eye blinks in. Do not repair them out with `fix_blinks.py`. They are quick flat closed-eye lines
  and still read as blinks, not a mouth. Eyes must be back to the open navy ovals right after, and still
  nothing else on the face.
- **A blink closes fully or it is a glitch.** She sent back "a weird flash" (2026-11-26): three frames where
  his eyes were half shut and striped. A clean blink (open, flat closed line, open) stays. Eyes that are
  striped, split or half drawn for a few frames get repaired in the edit: lay the eye area of the last good
  frame over them. No repaint needed.
- **No clothes on Sol; hats are fine.** Elaine, 2026-11-28, after the wet-shirt cut where he wore a tee and then pants:
  "sol's neck cut is inconsistent ... i think we should have sol hold the shirt at his side instead of him wearing
  it", and "i think sol can only look good with like hat accessories not sure about clothes". So Sol is never dressed.
  A hat or other headwear is allowed. If a story needs a garment, he holds it at his side or it is a prop near him.
- **No particles** come off Sol, ever: "scrap the fire particles".
- **His arms are always joined to his body, and nothing pokes out beside him. A must.** Elaine, 2026-12-02, on the
  guitar film's first cut, with a still of the guitar's bridge showing beside his body: "make this a must please i
  dont want to see detached hands like this so no rectangles poking out. if u need to u can certainly use puppet
  pins or whatever rigging ig to morph it correctly"; and on the shock card, where his arms were flung up behind his
  head: "arm detaches in the fahhh". So, in every frame of every shot: each arm is seen leaving his body and running
  unbroken to its tip; no arm sits behind his head or body where only its tip shows; and no part of a prop (a
  guitar's bridge, a handle, a box) shows at the edge of his outline where it can be taken for a loose hand. His arm
  may be stretched or reshaped to reach what he is touching; that is better than a short nub that does not get there.
  *(my reading)* It is checked like the mouth rule: on close stills of every shot from its own camera before a
  render, and again on the audit sheets. How: "Arms that reach" in section 8.
- **A logo version exists** (body only, no arms or legs), saved at her request beside the full model.

## 2. Script and voice

- **Claude (Fable) writes the script and plans the animation; Gemini is scrapped.** Elaine, 2026-11-30: "instead of
  using gemini can we just use fable to make the script so we're scrapping gemini and just keeping it same".
  *(my reading)* Nothing else about the script step changes: write from the full current guidelines and the same
  references listed below, return the same things (final narration, scene order, timing, on-screen actions, visual
  cues), check the draft against the guidelines before showing it, show her the script and wait for her go. No `agy`
  call and no `neon/` folder for new episodes; the `neon/` folders of the wet-shirt and broom episodes stay as they
  are. The rest of this bullet is the earlier Neon arrangement, kept for the reference list and the two rules in bold
  at its end, which still hold (a change she dictates is edited straight in; a rewrite is now also mine).
  *Earlier, 2026-11-27 to 2026-11-30:* "Whenever I give you a video
  topic, use Gemini 4 Neon to write the script and plan the animation." Her steps: pass Neon the topic and the
  **full text** of the current script guidelines, with "any examples, templates, or character references the
  guidelines rely on so Neon has the same context you do"; ask it "to follow our existing format and return
  everything you need to animate the video, including the final narration, scene order, timing, on-screen
  actions, and any visual cues"; send it with `agy --model gemini-4-neon-high -p`; "check Neon's output against
  the guidelines. If something is missing or off-brand, send that specific feedback back to Neon for revision";
  then "save it in the project and animate from it using our existing workflow". *(working practice)* What was
  sent the first time (the wet-shirt episode): this page, `video-script-guide.md`, `shot-integration-and-sol.md`,
  `sol-3d-model.md`, `assets/sol-3d/eyes/README.md`, the emotion sound list, the shower-curtain script as the
  format and the coffee-ring script as the one she liked; the request builder is saved in that episode's
  `neon/` folder. Neon's answers and each round of feedback are kept there too. `agy` needs a Google sign-in.
  **Show her the script and wait for her go before any take, skeleton clip or paint** ("wait can i see the script",
  2026-11-27). **A small change she dictates word for word is edited straight into the script**, with a note in its
  header, not sent round Neon again (asked on 2026-11-28 whether that was fine: "yeah obviously").
- **No wait for a go on the script any more.** Elaine, 2026-12-01, during the guitar-noodle film, when the script had
  been shown and the work had stopped to ask whether the lines were good to record: "btw i trust u enough now to
  proceed with video after u make the script". So: write the script, check it against this page, save it, post the
  dialogue in the chat, and carry straight on to the takes, the set, the animation and the render. This replaces
  "Show her the script and wait for her go before any take, skeleton clip or paint" in the bullet above ("wait can i
  see the script", 2026-11-27). *(my reading)* It covers an episode's ordinary cost (takes, sound effects, the one
  full render). A second full re-render (section 7), an upload (section 10) and any big unusual spend are still asked
  about. If she comments on the script while the film is being made, her note wins and the affected takes and shots
  are redone.
- **State the question at the start, give Sol a funny reason, explain at once, keep it short.** Elaine, 2026-12-04,
  on the first cut of the Up-balloons film (77 s, the Narrator silent from 4.6 s to 18.3 s): "can we change the voice
  over script to state the question like what if u want your house to float like in the movie up and shit and like u
  open with sol is trying to avoid tax evators or whatever funny shit and then u explain the thing asap. we wanna make
  this likea short so ppl can watch and like feel satisfied because low attention span", and "once again please have
  a plotline tahts entertaining and please utilize the guy's voice more". So: the Narrator's first line says the
  question out loud and why Sol wants it (a silly motive: here he is dodging the tax collector); the explanation
  starts straight after; the film is a short, quick watch that ends on a payoff; the plot is entertaining in its own
  right; the Narrator talks through most of the film. *(my reading)* No long wordless set-up before the science; aim
  for about 40 to 45 s unless the topic needs more (this tightens "A film may run over a minute" in section 2, which
  was about not rushing an action, not about adding length); the motive from the first line pays off in the last.
- **The videos feel boring: people are not watching to the end.** Elaine, 2026-12-06, with the memory film waiting
  for its re-render: "also the videos seem boring seems like ppl arent watching ot the end". *(my reading, from the
  channel's own audience-retention curves, looked up that day; not her words, and not yet confirmed by her)* Viewers
  do not leave at the end. They leave between about 5 and 20 seconds, at two kinds of moment: a stretch where nobody
  is talking after the opening line, and the moment a long explanation sentence begins. Whoever is still there at
  20 s mostly stays. The shortest films (under 40 s) kept the most viewers to the end; the films over 50 s the
  fewest. **Her answer the same day, when asked whether to remake the memory film that way: "i feel like isntead of
  setting scene up we should like get straight to te shits".** So: no set-up shots (no fly-in, no "Sol did X so he
  is doing Y" opening, no plan bubble before the question); the film starts on the thing itself. The list below is
  how that was applied in the memory film's script V2 *(my reading; she had not seen that cut when this was written)*:
  - open on the film's funniest or strangest picture in the first two seconds (the result, not the set-up), with the
    Narrator already talking to Sol; the "What if ___?" hook carries the question on screen from the first frame;
  - no Narrator line longer than about four seconds, and no gap in his voice longer than about a second and a half
    in the first 20 s; the explanation is cut into short beats, each with its own visible change or gag;
  - something visibly escalates from early on (a counter, a thing that grows) so there is a reason to stay;
  - say the answer once: no recap line that repeats it;
  - no shots of Sol only standing and listening;
  - about 30 to 38 s. Her pacing rule is unchanged: actions finish and each clip rests a quarter second.
  To look again: the YouTube Analytics report "audienceWatchRatio by elapsedVideoTimeRatio" per video.
- **Every topic needs a hook in the first 5 seconds.** Elaine, 2026-12-06: "the first 5 seconds needs to hook them",
  "we have to have some shit like What if u fart 2x harder each time", then, when that was taken as a topic idea:
  "i mean tlike for every topic we need to somehow hook the viewer in", "5 seconds". So the fart line is an example of
  the energy, not an episode; the topics still come from the sheet, and each one gets its own hook. *(my reading)*
  - Do not open by reading the sheet's topic out. Find the craziest TRUE thing in it and open on that, said to "you"
    or to Sol, in about 12 words or fewer, so it is finished well inside 5 seconds.
  - 0 to 1 s: the wildest picture is already moving. 1 to 3 s: the hook is said, and is on screen from the first frame.
    3 to 5 s: something goes wrong or gets bigger, so there is a reason to stay. The biggest payoff is kept for the end.
  - Ways in: a "what if" that gets bigger each time; a thing that sounds false but is true; a disaster already
    happening; a silly "how many" or "how long" with a counter.
  - Test: with no title and no film knowledge, would a stranger want to know what happens next? If not, rewrite it.
  - Write three hooks for each script, use the best, and post its first 5 seconds at the top of the script.
  - It must be true, and the film must answer it.
- **Be more scientific.** Elaine, 2026-11-27, on the first wet-shirt script: "also be more scientific". That script
  said light "bounces" and "goes deeper" and "wet fabric traps more light" without ever naming what happens.
  *(my reading)* Name the real process and use its real words, each explained in passing the first time: light
  scatters, reflects, refracts (bends), is absorbed; say what property differs and why that changes the result (for
  the shirt: how much light bends and bounces at a boundary depends on how different the two materials are, and
  water is far closer to cotton than air is). Give one concrete figure or comparison where it helps. Still plain
  sentences for a curious middle or high school student, and still correct: a real term replaces a vague phrase, it
  is not piled on top. The "Accuracy" note at the end of the script says what was simplified.
- **End on a definite conclusion.** Elaine, the same message: "lets have a definative conclusion". The last line
  states the answer to the title question outright, as a fact a viewer could repeat: what is really happening and
  what is not ("the cloth is not a darker colour; less light is coming back to your eyes"). *(my reading)* Not a
  recap of the steps, not a soft "just", not a question, not a slogan. It goes with the ending order in section 4:
  Sol listens through it, nods when it is over, then the pleased face.
- **Make it funny.** Elaine, 2026-11-27, while the wet-shirt rewrite was being written: "can u tell neon to add
  some humor to this". *(my reading)* The Narrator gets a dry, teasing sense of humour about what Sol does (one or
  two short quips that react to him, never a pun for its own sake), and Sol's physical comedy carries the rest: the
  goober gags of section 4. A joke never replaces a step of the explanation and never costs it accuracy, and the
  last line stays the definite conclusion. This replaces the older guide's "avoid forced jokes" as the default:
  jokes are wanted, as long as they come from the situation.
- **The Narrator is a loud, funny friend, and the text is written for the voice to perform.** Elaine, 2026-11-27, on
  Neon's draft V5 (whose quips were dry: "It WAS a nice shirt."): "the voice to text can do smth rly funny so like you
  can use all caps ike WOAH sol nice shirt. the girls are gonna like this one or smth like that and then like
  NOOOOOOOO dude! that wasn't so nice. lets fix this shirt up and stuff". So: the Narrator talks to Sol like a hyped
  friend ("dude", teasing, big reactions), and the script writes the delivery into the words: a word in ALL CAPS is
  shouted or punched, a stretched word (NOOOOOOOO) is drawn out, "!" is excitement. *(my reading)* Use them where the
  moment is big (the compliment, the disaster, the reveal), one or two per line at most; the science sentences keep
  the same friendly voice but stay clear and correct, and the last line is still the definite conclusion.
  *(working practice)* Send the line to the voice exactly as written, caps and all. Captions show the same words.
  `check_narration.py` hears "NOOOOOOOO" as "no", so read its transcript for those takes instead of trusting FAIL,
  and plan about a second for a stretched word.
- **No AI slop in the lines.** Elaine, 2026-11-27, on draft V6's last line ("The cloth never changed color. Less light
  reaches your eyes because more is absorbed."): "come on bruh stop with the ai slop like just combine the cloth never
  changed colr because les light raches your eyes because more is absorbed". *(my reading)* The slop is the pattern, not
  the facts: two short flat sentences set against each other ("It never X. Less Y."), clipped clauses with the joining
  words taken out ("sending light deeper with less scattering"), a term stuck on after a colon. Say the thought as ONE
  sentence the way a person would say it out loud, joined with "because", "so", "and". Read every line aloud before
  it goes to her.
- **A closure scene after the conclusion.** The same message: "can we add one more last scene as like a closure ...
  and then say smth like the next time you get a water stain on your grey clothing just make sure it doesnt land
  anywhere embarassing lol and sol is wearing like gray pants and he slips in a puddle and it looks like he pissed
  himself". So the film does not stop on the conclusion: one more short scene brings the science back to real life
  with a "next time you..." line and a last gag on Sol. *(my reading)* This is the shape of an ending from now on:
  the definite conclusion (Sol listens and nods), then the closure scene with the joke, ending on Sol's reaction to
  it. It replaces "no joke after the last line" in the two rules above. The gag itself is that episode's.
- **The Narrator is a funny old man, and he exclaims like one.** Written when the voice was Arthur, an old man's
  voice; the Narrator is Bram from 2026-11-30 (section 6) and she has not changed this direction. Elaine, 2026-11-27,
  on the hyped lines she had suggested a few minutes earlier: "wait but the guy is an old man....", then "i think the
  guy should be like OH MY GOODNESS", "or like say some shit like HOLY CHEESE AND CRACKERS", "or like pg shit". So his
  big reactions are wholesome, PG, old-fashioned exclamations in ALL CAPS ("OH MY GOODNESS!", "HOLY CHEESE AND
  CRACKERS!"), not youth slang: no "dude", no "sick". *(my reading)* This replaces "NOOOOOOOO dude!" from her earlier
  message; the rest of that message stands (caps and stretched words for the voice to perform, the compliment, "let's
  fix this shirt up"). He is fond of Sol, a bit cheeky, and easily astonished. Other exclamations in the same family
  are fine (good heavens, great Scott, well I never); each is used once in a film.
- **Funny, not corny.** Elaine, 2026-11-27, on draft V8: "hmm how do we make it funny but not corny". Claude's answer,
  which she took ("i think thats good for the last scene lets just say 'make sure that you dont stain anywhere
  ssuspicious looking'"): the Narrator does less. (1) The picture is the joke and the old man plays it straight; a
  quip that describes what we are already watching is the corny part. (2) One big outburst in a film, saved for the
  best moment, so it lands. (3) Silence is a beat: after something happens to Sol, hold a second or two of nothing
  before any words. (4) Never explain the last gag: the line sets it up, the picture pays it off, and the Narrator
  does not mention it afterwards. *(my reading)* Her "that's good" was said about the last scene, with the rest of
  the answer not objected to; the other three points are applied on that footing and are hers to overrule. This
  narrows the two rules above: caps and exclamations stay available, but one outburst per film.
- **Deadpan, not condescending.** Elaine, 2026-12-04, on the Up-balloons film's last line ("Your house got away Sol.
  You did not."): "the you did not sounds too condesending can we do 'You? yeah no.'" *(my reading)* The Narrator
  teases Sol the way a friend would, in loose spoken phrases ("You? Yeah no.", "Bold start Sol."), and does not
  hand down a verdict in a full formal sentence. Punchlines especially: casual, short, a little dumb.
- **Calm and deadpan while the picture goes big.** Elaine's anime energy layer, 2026-11-30
  (`guidelines/style-anime-energy-layer.md`): "The narrator stays calm and deadpan through all of it. The bigger the
  visuals get, the funnier his flat voice is." So on the hype beats (section 4) the camera, the timing and the
  backgrounds get louder and the voice does not. *(my reading)* This goes one step past "Funny, not corny" above,
  where he already plays it straight: his ordinary lines are delivered flat. The warmth toward Sol and talking to him
  directly do not change. *(my reading)* The one ALL CAPS outburst a film is dropped: the loud moment now comes from
  a meme sound effect (the bullet below), not from his voice. Still hers to overrule.
- **More expressive, and he may shout (2026-12-06; this overrules the flat reading of "calm and deadpan" above).**
  Elaine, on the memory film's V2, whose takes were read flat: "can we amke narator voice more expressive like 'SOL
  STOP FREAKING THINKING AVBOUT THE DAMN FISH'", and a minute later "lets play with caps and shit". So: the
  Narrator's lines are performed, not read: he gets worked up at Sol, and a line can be an ALL CAPS shout. Her
  example became that film's line 06, word for word. *(my reading)* (1) Every line is written with the delivery in
  it: CAPS on the one or two words he leans on ("THIS is what Sol ACTUALLY caught"), a whole line in caps for the
  one time he loses it, a tone tag in front where the words alone would not carry it. (2) The captions show the
  same caps. (3) The loud line is aimed at what Sol is doing on screen at that second, and the picture answers it
  (in the memory film each shouted word set off one more replay). (4) The punchline after a shout is quiet again:
  the contrast is the joke. (5) Teasing, not condescending, still holds, and so does accuracy in the science lines.
  *(working practice)* Takes for these were made at stability 0.3 (0.5 is the saved default in
  `config/voices.json`, not changed), two reads of each line with different tags, picked with the listener's
  transcript plus loudness and pitch range, since I cannot hear them; a wrong word ("got" for "caught", "Sol" said
  as "salt") rules a read out. A longer, livelier read moves every word: time the pieces to the takes after
  choosing them, never the other way round. **Open:** her example has "DAMN" and "FREAKING" in it, and on 2026-11-30
  she took back "what the hell sol" as "not age appropriate" (section 2, short lines). It was recorded as she wrote
  it and flagged to her with the cut; until she says, do not carry "damn" into other films.
  **Her answer to that cut, the same day:** "yes love the meotion lol have u tried using the [emotion] bar things? lets
  just try that for the next viceo". So the performed Narrator stays, and the next film uses the square-bracket
  emotion tags on purpose. The memory film's V3 already had one on seven of its eight lines (`[excited]`, `[amused]`,
  `[matter-of-fact]`, `[mischievous]`, `[shouting]`, `[exasperated]`, `[sighs]`). *(my reading)* From the next film on:
  every line gets its tag when the script is written (it is part of the line, shown in the script she reads), a
  line whose mood turns can carry a second tag inside it, and the script lists the tags used so she can hear what
  each does. Tags are still stripped from the captions. She did not answer the "damn" question in that message.
  **Tag test, the same day:** she asked for "a few voicelines"; eight test lines with `[excited]`, `[sarcastic]`,
  `[whispers]`, `[laughs]`, `[gasps]` + `[shouting]`, `[cheerful]` + `[suspicious]`, `[disappointed]` + `[sighs]` and
  `[deadpan]` (`voice-tests/2026-12-06-emotion-tags/`). Her verdict: "its good! its good". She singled none out, so
  all of them may be used; two tags in one line is fine.
- **Clean, and PG meme sound effects are welcome.** Elaine, 2026-11-30, about making scripts funny: "bram can make
  some stupidly funny comments but we cant have swears and shit", then "how about we add the pg memes like GET OUT
  and FAAAAHH", then, when Claude first read those as lines for Bram to say: "wait but they sound effects". So: no
  swearing and nothing that implies it (no bleeps), and the edit may drop in clean meme sound clips such as "GET
  OUT" and "FAAAAHH". Bram does not say them; he stays flat and the clip does the shouting. The script marks where
  each one lands, like any other sound effect (section 6). They stay rare so they keep hitting: **none or one a film** (Elaine, 2026-12-03, on a cut that had two: "too many meme sounds i said 0 or 1 per video"; on
  2026-12-02, after a cut that had six, her number was "1-2 per video"), the meme once, on a hype beat (section 4), on the
  impact frame, and never over a narrator line or a science sentence.
- **What Sol does has to make sense: show why he does it.** Elaine, 2026-12-02, on the guitar film, where he saw a
  noodle on the phone and ran off for a fork: "when sol grabs the fork it makes no sense why he would do that. before
  he grabs the fork add lie a small scene where hes like ohhh guitar string looks like noodle like a thought bubble
  or smth or he looks at the crowd eating noodles". And on the crowd holding cups and forks: "this makes no sense to
  me". So when Sol is about to do something the viewer could not guess the reason for, a short beat first shows the
  thought: a thought bubble with a picture in it, or a look at the thing that gives him the idea. *(my reading)*
  The same test goes for everything in the frame: if a viewer would ask "why is that there?" or "why is he doing
  that?", either the film answers it on screen or the thing goes. Check it at the script stage, shot by shot.
- **Bram's humour: a baffled friend talking straight to Sol.** Elaine, 2026-12-01, giving the example herself: "for
  bram's humor we can do like 'okay what the heck sol why did u do that'". So his funny lines are casual and said to
  Sol by name, the way a friend reacts out loud to something dumb: plain everyday words, a question he does not
  expect an answer to, mild exasperation. "What the heck" is as strong as the language gets: asked on 2026-12-01 whether "hell" was fine too (she had typed
  "what the hell sol" as an example line in another chat), she said "yeah heck is most". So "hell", "damn" and
  anything above them are out of scripts, captions and descriptions.
  *(my reading)* This is the voice for his reactions; the calm delivery above still holds (he is baffled, not
  shouting), and the science sentences stay clear and correct. Claude's earlier suggestions sit under it as other
  ways to write the same voice: understatement, an oddly exact detail, a compliment with an insult in it, breaking
  off the explanation to deal with Sol, being petty. She said "yeah yeah yeah" to that list in general, not to each
  one. Lines still react to what Sol decided and do not describe what we can already see ("Funny, not corny").
  **Sarcasm is wanted:** shown three sample lines in this voice, she picked out the sarcastic one ("No, yeah, sure,
  put it on your head. That'll help.") with "oh SARCASM!!!!", and asked whether the voice can do "sarcasm or like
  tones". **Tone tags in square brackets work on Bram.** She tried them herself in Higgsfield the same
  day: "OH it works!!!", "the []things work!!!". So a Narrator line can carry a tag in front of the words it applies
  to, for example `[sarcastic] No, yeah, sure, put it on your head. That'll help.` *(working practice)* Higgsfield's
  Eleven v4 has no tone setting of its own (only the text, stability and similarity), so the tag in the text is the
  way to ask for a tone. Write the tag in the script line and send it to the voice as written; strip every `[tag]`
  from the captions and from the text `check_narration.py` compares against, since the tag is not spoken. Use a tag
  where the tone would not come through from the words alone, not on every line, and listen to each tagged take:
  which tags she tried is not recorded here, so a new one (`[sighs]`, `[whispers]`, `[deadpan]`) is checked by ear
  the first time. Parentheses such as "(uh oh)" are untested; use square brackets.
- **Slow down, explain more, and say WHY.** Elaine, 2026-11-28, on the first wet-shirt cut (81 s, 120 words, four ideas
  in 30 seconds): "someone commented on the script bc rn its going over it too fast like im not absorbing anything.
  soooo uhhhh lets see if we can fix that somehow by redoing the script he wants more explanation yk and the why most
  importantly". *(my reading)* One idea per shot. Say it, show it, and give the reason behind it before moving on:
  not only "light scatters where two materials meet" but why it does. Use something the viewer already knows as a way
  in (snow is white and ice is clear for the same reason). Let a picture sit long enough to be read, and let the
  Narrator check in with what Sol just saw before the next step. Cut gags before cutting explanation. (This line used
  to say a longer film is fine; on 2026-11-29 she capped videos at one minute, so make room by covering fewer ideas; on 2026-12-03 she lifted the cap for pacing's sake.)
- **A friendly opening before the trouble.** Her opening for the wet-shirt episode: "woah sol nice shirt and then
  he gets sprayed with water by a car and then we do like the explanation thing". *(my reading)* The Narrator can
  open by greeting Sol or remarking on what he has or is doing, a calm beat, and then the thing that needs
  explaining happens TO Sol, big and funny. The splash itself is that episode's idea, not a rule.
- *(working practice)* **Time lines at the Narrator's real pace when planning.** Arthur read about 2.3 words a second
  plus about 0.3 s at each comma or full stop inside a line; Bram (the voice from 2026-11-30) is faster by her ear ("i think his is faster than arthur") but not
  measured yet, so use Arthur's figure for the first draft, which leaves room, and correct it from Bram's first takes. Neon's first draft allowed 4.4 s for a 16-word line that takes about 7.
  And **no more than two close-ups in a row without Sol**, with different framings; three in a row (17 s) left the
  Narrator talking to nobody.
- **Short lines are written without commas.** Elaine, 2026-11-30, while the broom film was being redone with Bram:
  "just a note for you try putting the short voicelines without commas for example wha thte hell sol". The voice
  takes a breath at every comma, so "Good heavens, Sol." came out as two pieces with a gap before "Sol". *(my reading)*
  A short reaction line (about six words or fewer) goes to the voice with no comma inside it, the name included:
  "Good heavens Sol." The captions show the same words. Longer explanation lines keep the commas they need to be
  understood. Her example showed the form only: a minute later, "wait no dont do the what the hell sol b/c its not
  age appropriate". **Lines stay age-appropriate** (PG, as on 2026-11-27): no "hell" or stronger.
- **Sol is silent.** "we will cut the sol voice entirely so like sol will just be a silent character and
  it will just be the narrator just educating us". Narrator only (Bram, `config/voices.json`).
- **Scripts are interactive.** The Narrator talks to Sol and reacts to what he does; Sol answers by
  acting. Her example: "what are you doing sol?", Sol wiggles the candle and looks up "as if hes trying
  to signal the narrator", "ohhh, you must be wondering why its standing up still", "and then sol nods".
- **A line is said when the thing it is about is on screen.** Elaine, 2026-11-27, on the shower-curtain opening: "when
  sol has the furious eyes thats when narrator says sol why are u mad its these kinds of logic that you need to know
  when making the videos so they're more accurate". The Narrator was asking why Sol was glaring almost a second
  before the glare was on his face. The Narrator can only react to what he, and the viewer, can already see: a face,
  an action, an arrow, a prop. So for every line, ask what on screen it refers to, and start the line after that is
  showing, not before. *(working practice)* Time lines from the PAINTED clip, not the gray one: the paint pass can
  hold a face longer than planned. If the clip is then too short for the line, restage it longer; do not start the
  line early to make it fit. Check every line this way before building, including the science lines (an arrow or a
  motion should be visible when the words name it).
- **Sol nods as an answer.** "we also need the nodding animation for sol too". The last clip of an
  episode ends on Sol nodding: "make the last clip sol nodding its head".
- **Each script also says how the clips are filmed** (set, camera, action, timing per clip), in one
  document she can read through: "storyboarding and scripting ... that includes how the clips will be
  filmed".
- **A film may run over a minute when the pacing needs it.** Elaine, 2026-12-03, asking for the guitar film to be
  slowed down: "also dont be afraid to go over 1 minute its completly fine". *(my reading)* Still a short: write for
  about a minute, and let it run past that (the slowed guitar film is 69 s) sooner than rush an action, a picture or
  a pause; it is not a licence for a two-minute film or for more ideas. The bullet below is the cap this replaces,
  kept for its reasoning about scope.
- *(Replaced 2026-12-03 by the bullet above)* **One minute at most.** Elaine, 2026-11-29, after the 2 min 25 s wet-shirt film: "in the future let's do like 1 min
  vidoes max". *(my reading)* Every new video is 60 seconds or less, about 130 spoken words at Arthur's pace (Bram's to be measured) with
  the pauses; pick one idea and explain it properly inside that, cutting scope before cutting the "why". This also
  keeps a render to well under an hour on her Mac. The lines below are the earlier targets and still fit under it.
  She added: "ik austin said a lot of explanation but" (Austin is the commenter behind "Slow down, explain more"
  above). *(my reading)* The one-minute cap wins where the two pull apart: still say the why, but for one idea.
- About 30 to 40 seconds, vertical 9:16. *(my reading)* Up to about 50 seconds and about 105 words when the fuller science
  she asked for on 2026-11-27 needs it (the first try at squeezing it into 45 gave run-on lines with the commas taken
  out); say the runtime in the script's header.
- **The narration must say exactly what the captions say.** "make sure the audio s [legible] becase the first
  one i saw it said authur smth smth and that clearly doesnt match with the captions" (2026-11-26). The voice
  model sometimes adds or changes words. Transcribe every take and the finished cut with
  `scripts/check_narration.py` and compare with the script. Regenerate a take that differs; do not cut around it.

## 3. Look

- **3D, not painted.** Elaine, 2026-11-28, on the first wet-shirt cut: "i think lets just pass on the painted vibe
  instead lets do like 3d the texture depends on what we're seeing and sol we can make him like a plastic sort of
  texture. i rly like the 3d views which is good!". The finished video is the Blender render itself, lit and
  textured: there is no Higgsfield paint pass any more. Each thing gets the surface it would really have (brick,
  wet asphalt, cloth, glass, water, metal), and Sol was at first smooth plastic (her suggestion); **she changed that to felt the same day, see the next
  bullet**. This replaces "painted gouache" below and the skeleton-then-paint pipeline in section 7.
  *(my reading)* Everything in the older rules that exists because of the painter (never the word for a mouth,
  repair blinks, the painter adds puddles, eyebrows, smiles, long arms) no longer applies to new work; what Sol IS
  (mouthless, stubby, round, the eye set, bounces, feet on the ground) does not change.
- **The production guidelines for 2.5D slice-of-life shorts** (`guidelines/style-2.5d-slice-of-life.md`, pasted by
  Elaine 2026-11-28, her second and fuller sheet that day; her text is on that page, unchanged). The current look:
  - **2.5D, not photoreal.** "Reject photorealism, smooth CG plastic, and generic 3D motion." Real 3D depth and camera
    parallax, with a hand-made illustrated surface. References: *Puss in Boots: The Last Wish* (first), the quiet
    moments of *Spider-Verse*, *Arcane* for painted textures and rim light.
  - **Vertical 9:16, clean silhouettes, tight medium and close-up framing** for face and body acting.
  - **Toon shading:** `Shader to RGB` with a `ColorRamp`, stepped, with shadow edges broken up like paint dabs.
    Shadows are never pure black: warm purple, muted teal, soft indigo or blue.
  - **Hand-painted gouache textures on the set** (desks, walls, rugs, bowls, notebooks), in place of smooth
    procedural or photographed surfaces.
  - **Warm, lived-in light:** golden-hour sunbeams, dappled window light, cozy desk lamps. **A subtle coloured rim
    light on Sol in every shot.**
  - **No outlines. None.** *(Replaces the sheet's "Ink outlines / Grease Pencil Line Art", which was built and shown.)*
    Elaine, 2026-11-28, on that sample: "i dont like the lineart." Her brief for the redo
    (`episodes/wet_shirt/lineless-brief.md`): "zero lineart"; shapes are separated "with light and value, not lines"
    (warm rim light, soft shade in crevices, strong light against shadow); emotion marks stay as "clean lineless painted
    shapes". Also from that brief, kept as working rules: Sol is never frozen while the Narrator speaks (flame tips
    flicker, he breathes, he blinks); two or three frames of anticipation and overshoot round every change of pose; a
    strong low golden sun with plum-indigo cast shadows; windows that glow; no flat colour fills; a dressed street.
  - **Brushstroke pass:** the EEVEE render goes through the `Anisotropic Kuwahara` compositor node at a subtle
    setting, then a subtle paper or canvas grain over the whole frame.
  - **Text protection rule:** anything readable (whiteboards, sticky notes, boards, notebook pages, graphs) is masked
    out of the Kuwahara pass, by Cryptomatte or its own view layer, so text is never blurred or warped.
  - **EEVEE always, never Cycles; 3D motion blur off.**
  - **Arcane / Spider-Verse charm, nature, and all-orange Sols** (her brief of 2026-11-28 on the 15-second short v2,
    `episodes/wet_shirt/style-upgrade-brief.md`; she called v2 "the flat mobile-game look"). Kept as rules for the
    look from now on:
    - **Nature and depth:** "stylized, painterly trees near the street", "a leaf-pattern shadow gobo on the Sun light"
      for dappled light over the set and Sol, "soft, out-of-focus painted tree branches and leaves framing the upper
      edges of the shot, plus a few wind-blown leaves drifting across the foreground", ivy, overflowing flower boxes
      and pots "to break up the straight architectural lines".
    - **Background Sols are Sol's own kind:** "Remove all pink and teal background flame-folk. Every background Sol
      must be in the warm orange/amber flame palette". Main Sol stays "the brightest, most saturated golden-orange
      focal point"; the others are softer orange-red or amber, of varied heights, with tiny props.
    - **Contrast:** "No Washed-Out Pastels". Shadows are "rich, deep indigo and plum (not pale grey)" against golden
      sunbeams and bright warm windows.
    - **Shading:** "cleaner, directional painterly shadow breaks", no muddy or blotchy noise; "subtle Spider-Verse
      Ben-Day halftone dots inside the shadow regions only and very light chromatic aberration on the outer frame
      edges".
    - **Effects and action:** splashes are "bold, asymmetrical, hand-painted 2D splash arcs and dry-brush spray
      streaks", never "neat rows of uniform blue ovals"; a "1-frame high-contrast graphic impact flash" on a big hit.
    - **Props and camera:** cloth has "soft sculpted folds (not a flat cardboard cutout)", vehicles have rounded
      edges; "a slight dynamic Dutch tilt" on a shocked reaction, "subtle foreground parallax during camera moves".
    *(my reading)* The code for all of this is `episodes/wet_shirt/scene3d/street3.py`; reuse it for the next set.
    - **Emotion marks sit close to Sol.** Elaine, 2026-11-29, with a frame of the wet-shirt film where the "?" floated
      on the window well above and to the right of him: "in the future can we make sure the emotion things are close to
      sol". *(my reading)* Every mark (question mark, thinking dots, bulb, stars, flowers, blush lines) is placed right
      beside his head or flame tip, about a quarter of his width away at most, as seen through that shot's camera, not
      at a fixed spot in the scene. Check each mark on a still from the real camera before rendering; the marks went
      wrong when shots were re-framed (f04, f11) because they are set in the rig's space, not the picture's.
    - **A white circle behind each emotion icon.** Elaine, 2026-12-04, with a still of the Up-balloons film where the
      navy "?" sat on a plain white disc in front of the cottage: "i like this use of the white circle as background
      of the emotion icon it helps it stand out from the backgorund which is good. please update the guidlines".
      So every emotion icon that floats beside him (question mark, exclamation, dots, bulb and the like) gets a plain
      white disc behind it, a little larger than the icon, so it reads against any background. *(my reading)* The
      disc follows the icon and stays close to Sol like the icon does; marks drawn ON his body (blush, worry lines,
      shade) and the stars of an awe face need none. How it was built: `episodes/up_balloons/scene3d/clips.py`,
      `clipc03` (`FX_q_back`, placed each frame behind the mark on the lens's line).
    - **She likes the result; keep it.** Elaine, 2026-11-29, after watching the finished wet-shirt film: "ooh this is
      fab", then "i rly like the comic book style! its looking unique now". *(my reading)* "Comic book style" is this
      block as built: halftone dots in deep indigo shadows, golden light, bold 2D splash shapes, the impact frame and
      the drawn marks around Sol. Use the same look for the next videos; do not drift back toward pale or painted.
    - **A little Sol's arms are joined to him too.** Elaine, 2026-12-03, on guitar-v4, with a still of a purple one
      in the crowd: "why tf are the arms detached". The crowd's arms had been stretched to 2.1 times their length so
      they would read when raised: thin pointed fins standing off the body, with a dark seam at the root. They are
      Sol's own arms now, a little plumper (scale 1.3, 1.3, 1.1 in `build_crowd`), so the root sits well inside the
      body. Her "must" about arms (below) is for every Sol in the picture, not only the hero: check a close still of
      a crowd Sol from each crowd shot's own camera.
    - **Each little Sol is one clean tier of her palette; a crowd mixes the five tiers.** Elaine, 2026-12-03, with a
      still of three of the guitar film's crowd, one orange and two paler: "also can the sols all be just the same
      color?" Asked which colour, she pasted her palette ("here i have hella shits look"), and asked which tier
      every crowd Sol should be, she chose **"Mix of all five tiers"**:

      | Tier | Light | Base | Accent | Deep |
      | --- | --- | --- | --- | --- |
      | Ember (red) | #FFE5DD | #F5A49B | #D97E77 | #8A3A33 |
      | Flare (orange) | #FFF0DC | #FFBC87 | #E99A60 | #85460F |
      | Solaris (gold) | #FFF7D8 | #F8DB8A | #DDB75D | #6B500D |
      | Cobalt (blue) | #E0EFFD | #9DBFF2 | #82A3D0 | #2A4C7E |
      | Nova (purple) | #E8DEFA | #CEB9F3 | #B497D6 | #523582 |

      *(my reading, and how it is built)* What she disliked was the in-between tints (each little Sol a slightly
      redder, yellower or paler version of Sol's felt), not variety. A little Sol is now painted in ONE tier all
      over: outer flame, arms and legs = Accent, inner flame = Base, face = Light, eyes navy; Deep is the tier's dark
      for lettering and is not used on a Sol. A crowd, strollers and bench sitters are a mix of the five. Sol himself
      keeps his own saturated red, orange and cream, so he is still the strongest colour in the frame. In the guitar
      film: `TIERS` and `tier_sol()` in `scene3d/festival.py`; the two friends on the stage's bench and the vendor
      kept their one soft tint of Sol's felt there (they are in shots reused from the earlier cut): put them in a
      tier too in a new film. **This replaces "Remove all pink and teal background flame-folk ... warm orange/amber
      flame palette"** (2026-11-28) above: blue and purple Sols are back, in her own palette's blue and purple.
    - **A tier has to LOOK like its colour in the finished shot.** Elaine, 2026-12-04, on the Up-balloons remake, with
      a still of the tax collector (painted Cobalt, walking away from the low sun, so the lens saw only his shaded
      side): "why is he ... grey i told u to make the flams the 5 colors". The pale tiers go grey in warm shade. Give
      every little Sol who is seen close his own shadowless fill light from the lens side (`north_light`, a touch cool
      for Cobalt and Nova), and check on a still from the shot's camera that he reads blue, purple, gold, red or
      orange, not grey, before rendering. Saying "it reads grey" in the delivery note is not a fix.
    - **Background Sols use the approved Sol model itself** (her note on that cut, the same day: "for the walking
      bystandards can we use the same sol model cuz its rendering weird"). No simplified stand-in bodies for citizens:
      the real model, resized and a shade softer.
    - **Sound effects for the physical events** (the same day: "can we add sound efffects for the cars driving by and
      etc the water splashing?"): a car pass-by, the splash, water landing. See section 6.

  Her answers the same day on three points where the sheet met earlier notes (that page has them in full): Sol
  stays matte ("yup keep it matte"); his emotion marks stay 3D ("keep the 3d expression effects"); the stress colour
  is the indigo shade she already picked ("yes").
- **The anime energy layer** (`guidelines/style-anime-energy-layer.md`, pasted by Elaine 2026-11-30; her text is on
  that page, unchanged). An add-on to the production guidelines above, which stay the base and win where the two
  disagree.
  - **"Cozy is the default. Anime energy is the punctuation."** The warm golden-hour look holds for most of the film;
    on the comedic beats (the realization, the dumb decision, the punchline) "the camera, timing and backgrounds go
    full anime for a second or two, then drop back to cozy. Roughly 70% cozy, 30% hype." Each hype beat is "bigger and
    dumber than the one before". "Don't let the hype take over."
  - **Snap-to backgrounds.** For the length of a beat the set is replaced by a flat graphic card (its own view layer,
    or a plane parented to the camera), then it snaps back:
    - **Impact burst** (shock, big realization): flat saturated sky-blue, white flat 2D speed lines radiating from
      behind Sol, a 2-frame white flash at the start, optional soft halftone dots on the card. "Once or twice per
      short at most, or it stops hitting."
    - **Glow card** (smug, "he thinks he's winning"): warm golden-yellow gradient, flat 2D light rays, flat 2D
      sparkles and hearts drifting up. "Sol's own sparkles stay 3D."
    - **Spotlight entrance** ("a dramatic entrance for something dumb"): the set goes dark and a warm cone lights Sol
      from above with god rays. "Shadows stay plum-indigo, never black."
    - "On every card, Sol keeps his toon shading and rim light, so he still looks like the same character."
  - **Still true on every beat:** no outlines (speed lines are effects, not outlines), no mouth, no 3D motion blur,
    no AI video pass, no pure black shadows.
  - *(my reading)* "Halftone dots on the background only, never on Sol or the set" is read as a rule for the card;
    the set keeps the shadow halftone of the comic-book look she confirmed on 2026-11-29 until she says otherwise.
    The cards, the camera helpers and the on-screen text are not built in any scene kit yet.
  - The shot rhythm, camera, acting and expressions of the layer are in section 4; the Narrator's delivery in
    section 2; the hook and the counter in section 6.
- **The 4×3 continuity audit** (`guidelines/continuity-audit-12fps.md`; section 6 of the same guidelines, replacing
  the version she gave earlier on 2026-11-28). No shot is approved from single frames. Every rendered clip and every
  finished cut is cut into one-second 4×3 contact sheets with `scripts/audit_sheets.py` (frame 1 of each sheet
  repeats frame 12 of the one before) and each sheet is read frame against frame for: jump cuts and camera snaps;
  background and lighting flicker, including Kuwahara boiling; character and prop continuity, including any stray
  line on Sol's lower face; text staying crisp and readable; pacing and holds. Answered as PASS / NEEDS FIX with a
  transition log naming the Blender fix. Fix in Blender, audit that second again, save the verdicts beside the cut.
- **Realistic, and Sol is felt.** *(Partly overtaken a few hours later by the production guidelines above, which say
  "reject photorealism" and ask for hand-painted textures. Asked, she said "yup keep it matte": Sol stays soft and
  matte, things still behave as they would, and the set's look follows the guidelines, not photographs.)* Elaine, 2026-11-28, on the first 3D sample (glossy plastic Sol, flat toy colours, a
  splash whose every drop landed on the shirt): "its ironic that all the water lands on the shirt could we have the
  water land on sol too? like make this realistic. can we also make sol's texture smth normal like felt? and once
  again can we make the scene realistic with the other textures as well as the water". So: **Sol is felt** (soft,
  matte, fuzzy; this replaces plastic), the set uses real-looking materials (photographed brick, asphalt, plaster,
  wood, cloth; glass and water that reflect), and things behave as they would: a splash wets everything in its way
  (Sol, the shirt, the ground), not one convenient target. *(my reading)* Sol's shape, colours and face do not
  change; only what he is made of.
- **Nothing floats.** The same message: "flags are floating" (the pennants under the shop awning hung in the air, apart
  from it). Every hanging or standing thing is attached to what holds it, and is checked from the shot's own camera.
- *(Superseded 2026-11-28, kept for the earlier videos)* **Painted gouache, not Arcane.** "lets just keep this painted
  gouache painting ... arcane style is a bit too hard to perfect". Matte brushwork, layered colour, paper texture,
  no inked outlines.
- **One paint style across the whole episode.** "the paint styles are a bit off depending on the
  scenes". Give every paint pass the same style reference frame, including scenes set somewhere else.
- **A different backdrop for every video.** "we should try to change the scene up every video cuz then it will
  get boring so see for each video u can set up a different backdrop" (2026-11-26). Pick a place that suits the
  topic and build that set in the skeleton; do not reuse the last episode's room. Inside one episode the room
  and the paint style still stay the same from clip to clip.
- **Be adventurous with the place, and make it the lively version.** "please experiment with more backgrounds.
  for example since we tlaking about coffee we can set this at a cafe instead of a kitchen which would liven
  up the video" (2026-11-26). Ask where the topic would naturally happen and pick the place with the most life
  in it: a café over a kitchen, a skate park over a pavement, a concert stage over a bedroom.
- **Not bland.** She called an early flat render "so bland". Shots need lively staging, depth and
  lighting.
- **The background always has something going on.** Elaine, 2026-11-30, asking for the broom film to be redone:
  "shit is super boring when the background doesnt have stuff going on take for example the grey shirt one i had to
  regnerate it with trees and a cool setting because of this. make sure to update guidelines for that as well".
  *(my reading)* A dressed set is not enough if it sits still: behind Sol in every shot there is something alive and
  moving (trees and leaves in the wind, birds, clouds, other Sols busy with their own thing, steam, bubbles, swinging
  or flickering things, light that shifts), and the place itself is a "cool setting" with a view, not a plain wall.
  Check it per shot from that shot's own camera before rendering: if the frame behind him is one flat surface or
  nothing in it moves, restage or dress it. The older limits still hold: the movement stays off the line behind Sol's
  face, his prop and the thing being explained (section 4, "Cuts and backgrounds"), it is softer and slower than he
  is, and the science close-ups stay easy to read.
- **No blank space, outside as well as inside.** Elaine, 2026-12-01, on the first shot of the broom film v2 (the
  tower seen from outside, on the way in through its window): "the first shot stil looks super bland lets add more
  stuff around like vines on the tower and shi ... this is too bland and its weird loooking", and "for the
  background can we add like actual shit like mountains, trees, like things to cover all the blank space".
  *(my reading)* The opening shot of a place is judged like any other shot, and harder, because it is the first thing
  seen. The building is dressed (vines and flowers up the walls, lit windows, a roof with things on it), the land
  round it is a real place (mountains on the horizon, woods, a village, a river, fields, a path), and no large patch
  of one flat colour is left in the frame: not bare ground, not empty sky, not a bare wall. Look at the first frame
  as a still before rendering and name what fills each part of it. First built in the broom film v3:
  `episodes/broom_balance/scene3d/tower_outside.py`. *(working practice from building it)* Dressing added outside
  throws no shadows and stays out of the window openings, so the light inside does not change. Seen from above under a
  low sun, toon-shaded tree tops fall into the shadow step and go navy: give them their own high, shadowless sun
  (light linking). A river close to the camera on flat-coloured ground reads as a ramp: keep it thin and far off.
- **The whole scene detailed, not only the middle.** Elaine, 2026-12-04, with a still of the Up-balloons fly-in
  (flowers, paths and props around the cottage, bare green slopes and plain blobs everywhere else): "dude why is
  there only detailed stuff in the scene can we make the whole scene look detailed please". Whatever a lens can see
  is dressed: far slopes, the ground under the camera, the edges of a wide shot. *(my reading)* Check the widest and
  highest shot of a film for bare ground first, and any shot whose lower half is plain lawn or plain path.
- **Sol stands ON the ground.** Elaine, 2026-12-04, with a still of his slump at the end of the Up-balloons film (no
  feet showing, his body cut off flat by the path): "why is sol stuck in the pavement". A squash, a slump or a tip
  forward never takes his body through the ground: his feet stay visible and on it. Check the lowest pose of every
  slump on a still. The same day, on the shot of him waving seen from above: "same issue with the arm" (a stretched
  raised arm read as a loose slab beside him): no long stretched arms, and no high angle on a raised arm.
- **Fill the ground too: "there should be SHIT everywhere like irl".** Elaine, 2026-12-01, on a still of the guitar
  film's closing shot (Sol on the stage, looking out over the crowd on the lawn): "err i feel like ther sould be more
  sols also i dont get why they're holding phones and shit errr.... also the park loks bland add paths and flourish
  add more greenery thats why our scenes need more there should be SHIT everythwere like irl. ok dont make the new
  renders unless i tell u to". That lawn already had trees, lampposts, benches, tents, a carousel and one path; from
  the stage it still read as a plain green field. *(my reading)* A real park or street is cluttered: several paths
  with edging and lights, bushes and flower beds at the foot of everything, hedges, rocks, stalls, crates, balloons,
  picnic blankets, signposts, fences. Open ground between Sol and the horizon is blank space exactly like a bare wall
  or an empty sky. A crowd is a crowd: enough of them to fill the ground in front of the stage to the edge of the
  frame (the first version had 25; it now has 53). And **anything a background character holds has to explain itself
  from the picture alone**: she saw the still without the Narrator's line and did not get the phones or the forks.
  One idea per gag: the crowd now holds cups of noodles and, on the beat, forks; the phones are gone. How it was
  built: `episodes/guitar_noodle/scene3d/park.py`. The last sentence of her message is in section 7.
- **"make it stimulating ... and cute".** Add small delightful extras where they fit the scene. Her
  example: "floating sols in the background with space helmets ... during the space sequence".
- **Space helmets leave his legs out.** Floating Sols "need to have their legs hanging out so theyre
  not like trapped in bubbles", like `Ignite Website/public/courses/Introductory Physics and
  Astronomy.jpg`: a clear bubble over the body that stops at a collar ring, legs dangling below.

## 4. Motion and camera

- **Sol and his props on twos, the camera on ones** (her production guidelines, 2026-11-28; this replaces "lets just
  remove the 2 frame choppy step" from 2026-11-25). The timeline is 24 fps. Characters and the props they handle are
  animated at 12 poses a second (constant interpolation, or a stepped F-curve modifier with step 2). Camera sweeps,
  pans and parallax stay smooth at 24 fps, "so 3D spatial depth feels cinematic against the stepped character motion".
- **Holds and snaps.** Twos for everyday micro-acting (writing, sipping, blinking, looking around, fidgeting).
  "Intentional 2–3 frame holds (or drop to 8 FPS / on 3s) for deadpan stares, awkward pauses, punchlines, and sudden
  reaction poses." Asymmetric silhouettes and snappy ease-in and ease-out arcs, not realistic physics.
- **No 3D motion blur; flat 2D smears instead.** A fast move (a hop, a quick turn, knocking something over) gets one
  or two frames of flat 2D smear arcs, multiple-limb echoes or dry-brush speed lines.
- **Cozy ambient effects are flat 2D** placed in the 3D scene: coffee steam, dust motes in sunbeams, breeze lines.
- **Hype beats: the anime energy layer** (`guidelines/style-anime-energy-layer.md`, Elaine, 2026-11-30). About 30%
  of a film, on the comedic beats only; the rest stays cozy (section 3).
  - **Shot rhythm.** In a hype stretch shots last "about 1 to 1.5 seconds"; cozy stretches "can hold 2 to 3 seconds".
    "Cut on the impact frame, not after it."
  - **Camera, still smooth on ones:** a low-angle hero shot (camera near the surface Sol stands on, looking up, 18 to
    24 mm) "when Sol commits to something dumb"; an extreme close-up where his eyes fill the frame (85 to 135 mm) to
    land a reaction; an over-the-shoulder face-off, Sol against the thing he is up against, framed "like two fighters
    before a fight"; a snap zoom (push in or change focal length over 3 to 4 frames, hard ease-out, then still); an
    impact shake (4 to 6 frames of decaying shake on the camera's rotation, then still); a whip pan between shots (3
    to 4 frames, sold with a flat 2D streak smear because motion blur stays off).
  - **Hold, then snap** ("the main anime beat"): 6 to 10 frames of stillness, then the new pose snaps in over 2
    frames with overshoot and settles. Harder squash and stretch than on cozy beats. The hero pose is asymmetric,
    leaning into the lens, flame tips flaring tall. "Sol is never fully frozen. Even during holds, his flame tips
    flicker and he breathes."
  - **Expressions without a mouth:** shock (huge round eyes, the body stretches up for 1 to 2 frames then holds, a 3D
    sweat drop pops on); panic ("> <" eyes, a fast jitter on twos, faster flicker, the indigo stress shade creeping
    down from the tip); smug (chin up, flame tall and steady, 3D sparkles); defeat (flame shrinks, body slumps into a
    squash, eyes go to flat lines). "Hold the funniest expression in an extreme close-up for 8 to 12 frames before
    cutting."
  - *(my reading)* The science is still explained in the cozy stretches with the steady close-up below; a hype beat
    is for Sol's reaction or decision, not for a sentence that has to be understood. The script lists the hype beats
    in order with what makes each bigger than the last. The eyes come from the eyes model as it is (ring eyes for
    shock without added pupils, her own smug eye) unless she asks for new shapes. At these shot lengths a one-minute
    film is roughly 25 to 35 shots: plan the render time before starting. Every planned snap zoom, shake, flash, whip
    smear, card swap and long hold is listed with its time for the audit reviewer, or it will be reported as a glitch.
- **Not too fast: an animation ends before the film moves on, with half a second after it.** Elaine, 2026-12-03, on
  the guitar film's third cut (59.7 s, 22 shots): "lets keep the gaps between clips 0.5 secconds. when smth has an
  animation it MUST end before u move on", "the thought bubble should clip between objects slower. its too fast
  paced", and, with a still of the crowd, "same issue with the sols". In that cut a thought bubble showed each of its
  two pictures for 0.6 s with a one-frame swap, a run was cut off halfway to where he was going, a happy rocking and
  a wave were cut in mid-move, sounds ended on the cut, and the crowd's whole cheer was 1.4 s of jumping at more
  than two bounces a second. So:
  - **Nothing is cut in mid-move.** Whatever a shot starts (a walk, a reach, a nod, a wave, a bounce, a mark popping
    in, a change of face with its spring) is finished and at rest before the cut. He arrives where he was going.
  - **A QUARTER second of rest at the end of every clip** (her correction the same evening, after watching the cut
    made with half a second, guitar-v4: "can we do a 0.25 gap inbetween each stuff instead"). Read "half a second" as
    "a quarter second" in the rest of this rule and in section 6; the rule that nothing is cut in mid-move stands.
    As first written: half a second of rest: after its last action AND its last sound, before the next
    clip. *(my reading of "gaps between clips")* It is measured per rendered piece, and at a camera cut inside a
    piece the action is at least finished. It replaces the quarter second of 2026-11-30 (section 6). Flame flicker,
    breathing and the life of the set go on; that is not "an animation".
  - **A picture he thinks of stays long enough to read**: about a second and a half each in a thought bubble, and one
    changes to the next over about half a second (the old one shrinks away, then the new one grows in), not in a snap.
  - **A crowd moves at a crowd's pace**: about one bounce a second (1.0 to 1.4), each little Sol on his own steady
    beat, starting a few at a time; a cheer lasts about three seconds and visibly comes to rest.
  - The hype beats keep their snap (hold, then a 2-frame pose; the cut ONTO an impact frame), but the clip before one
    has had its half second, and the card holds its last pose for half a second too.
  *(working practice)* Plan it in the shot list: for each clip write when its last action ends and when its last
  sound ends, and make the clip half a second longer than the later of the two. `make_edit.py` in the guitar film
  checks the sounds and the Narrator (`GAP`); the pictures are checked on the audit sheets.
- **Dynamic camera.** "can these camera angles be dynamic". Plan one purposeful move per shot (push,
  arc, crane, slide) and animate it in the Blender skeleton so the paint pass follows it.
- **A different angle for each shot.** "I rly love dynamic angles so see if u can make the video more lively and
  cool with like different angle shots" (2026-11-26). Vary the viewpoint from clip to clip, not only the move:
  low and looking up, high and looking down, over Sol's shoulder, a tight close-up, a wide establishing shot,
  a tilted angle for a surprise. The coffee episode stayed near eye level for most shots; do not repeat that.
  The close-up science shots still keep a slow, steady camera so the demonstration is easy to read.
- **Way more dynamic, and open with a fly-in.** "i wish the camera angles were way more dynamic for example when u
  introduce the scene fly the camera in from the top of the bathroom and into the shot where its aimed at sol in
  the bathrub" (2026-11-27, on shower-curtain script v1, where each shot had one slow push, slide or crane). The
  first clip introduces the place with a travelling camera: start high over the whole set and fly down into the
  shot on Sol. The later clips travel too: a whip to the prop, riding along with the thing being explained, a
  crane over a wall, an orbit round Sol. *(my reading)* Do the travelling at the start or end of a clip and
  settle while the science has to be read, so the steady close-up rule above still holds for those seconds.
- **Point-of-view and over-the-shoulder shots.** Elaine, 2026-11-29, while the broom script was being written: "is
  there a way we can encorporate more dynamic angles like maybe u can do like a pov of the top of the broom when sol
  is trying to balance the broom end up and stuff as well as over shoulder angles theres a lot u can do with
  animation". So the camera can sit ON things and look from where they are: riding the top of the prop and looking
  down at Sol, looking out from behind his shoulder at what he sees. *(my reading)* Every script plans at least one
  shot from the prop's own point of view and one over Sol's shoulder, chosen where they help the idea (the broom-top
  view shows the sway Sol has to chase), and looks for other views only animation can do: through a thing, along it,
  from underneath, riding it as it falls. A camera that rides a moving prop moves with it smoothly; Sol stays readable
  in the frame, and the steady close-up rule still holds for the seconds where the science is read.
- **No cut between two shots with the same framing.** On the stress ad: "the cut from first clip to 2nd clip is a bit
  unusual ... starting the camera from a close up of sol's face and zooming out instead ... removes the uneessesary
  choppyness" (2026-11-26). Clip 2 had opened on clip 1's own wide framing. *(working practice)* When two clips share a
  set, change the shot size at the cut: open the second one close and pull back, or the other way round.
- **Anime-style expression for Sol.** "I also like to take inspo of like anime and what kind of expressions
  their characters do so lets see if we can apply that onto sol the next time" (2026-11-26). Borrow anime's
  acting: big clear poses, a sharp anticipation before a move, a jolt of surprise, a slump, a proud puff-up, a
  curious tilt, a held beat, a snap zoom on a reaction. He still has no mouth.
- **Expressive eyes and small anime marks are welcome.** Asked whether his eyes may change shape and whether
  marks may be added, she said "yeah that would be cute", then gave her own list (2026-11-26): "some examples of
  eye shapes include like this >< and then like the OO eyes when sol is surprised and then the inners are white
  and then like u can do sparkles and then like the ||| lines for worried". So:

  | Feeling | What it looks like |
  | --- | --- |
  | Squeezed shut: effort, a flinch, glee | `> <` eyes with rounded tips ("like rounded tips") |
  | Surprised | `O O` eyes: round navy rings with white inside |
  | Delighted, amazed | sparkles |
  | Worried, dread | a dark blue-purple shade that "starts from the top of sol to bottom": deep indigo at his flame tip, fading as it goes down ("i think i like B but lets make the purple like bluer and darker"), with thin lines hanging "on the side" of his face above one eye |
  | Shocked | the worried shade and lines with the `O O` eyes, as in her anime references |

  These are her examples, not the whole list; others in the same spirit are fine. Each is used for a beat, then
  his normal navy ovals return. Still no mouth. Marks are drawn on or near him for a moment; they are not fire
  particles coming off his body, which stay banned.
- **Cartoony Sol, using the whole emotion set.** "sol should also be more cartoony and utilize the many spirtes of
  emotions we have. this will make the video more appealling to audiences and make sol very cute and marketable"
  (2026-11-27; shower-curtain script v1 used three faces in 38 seconds). Plan a face from the 38 in
  `assets/sol-3d/eyes/` for nearly every beat (singing, startled, angry, determined, dizzy, idea, smug and so
  on), each with its bounce, and give him cartoon business to go with them (singing in the shower, going dizzy
  from following something round). *(my reading)* This is her go-ahead to use the 32 newer faces and marks in
  episodes; no frozen approved copy of that set exists yet. *(working practice)* Floating marks sit on a flat
  plane in front of him, so time them for when the camera is roughly in front of him.
- **A goober who fights back.** "when the shower curtain comes to sol can u lwk make him try to catfight it away
  lol we wanna make sol this super cute animated goober" (2026-11-27). When something bothers Sol he reacts with
  silly physical comedy: eyes squeezed shut, leaning away, both little arm nubs slapping at it as fast as they
  go. *(my reading)* "Super cute animated goober" is the target for his acting in every episode, not only this
  one. *(working practice)* A catfight is not a reach: his nubs keep their
  short length and flap in place, so stage the thing against his side or let him slap the air (see the rule
  on reaching arms below).
- **Never repeat a gag; use a different cartoon trope each time.** "lets try to not repeeat the catfight multiple
  times instaed we should utilize different cartoony troupes so like catfight is one but another one is like if
  the floor is slippery they just slip and fall dramatically like they run in place for a while and then they slip
  back and flop" (2026-11-27, when script v2.1 used the catfight in two clips). Each gag appears once in a video.
  Her two so far: the catfight, and the slip (legs run in place, going nowhere, then he slips backward and flops).
  *(my reading)* Others from the same family are fair game: a freeze before a fall, a double take, spinning dizzy,
  a puffed-up strut, being flattened and popping back. Pick ones the place suggests (a wet floor, a swinging
  door). *(working practice)* A fall ends with him lying on the surface, touching it and his shadow; that is the
  one time his feet may leave the ground.
- **Every change of emotion gets a bounce.** "everytime u swap emotions make sure theres a bounce that acts as a
  trnasition between one emotion to the other" (2026-11-26). Never swap his expression on a still body. He dips
  into a squash, the face changes at the bottom of the dip, he springs up past his normal height and settles,
  and the new eyes pop slightly big and settle with him. `assets/sol-3d/eyes/eyes_rig.py` does this
  (`emotion_at`); use it for every swap.
- **Bouncy, dynamic animation.** "i also love bouncy animation and like dynamic animations" (2026-11-26).
  Squash and stretch on every hop and landing, a wind-up before a move, overshoot and a springy settle after
  it. Props he moves get the same treatment as long as they stay physically believable.
- **Emotion comes from movement**, since he has no mouth: tilts, bounces, arm raises, nods.
- **Getting about: use his set moves.** "can we make sol have set walking animatons/running animations/etc so we
  can use them in the clips" (2026-11-30), then "put it into guidelines as a reference". Seven ready-made moves:
  `walk` (everyday), `run` (in a hurry), `scurry` (panic), `sneak` (tiptoe), `strut` (proud, hands on hips), `trudge`
  (sad), `skip` (happy). The reference with the picture and the rules is `guidelines/sol-3d-model.md`, "Set moves";
  the code and how to call it are in `assets/sol-3d/moves/`. *(working practice)* When he goes from one place to
  another, pick one of these (`move()` and `act_move()`, or `route()` for several in a row) and do not hand-write a
  waddle; turn his body toward the camera while he travels (`cheat`) so his face shows; plan the shot's length with
  `move_time()`. Her notes on the first reel (2026-12-01): "the skip looks rly cluncky do u just wanna have bounces
  that have a longer time to come down so its less janky looking? i think for the last animation the walk animation
  like phases and teleports a bit". So: a hop is in the air long enough to be seen going up, floating and coming
  down (at least three drawn poses, a quarter of a second), and he never jumps from one place to another: each move
  in a chain has arrived before the next starts. **Approved 2026-12-01** on the second reel: "looks good! i think we can put this into guidelines now".
- **Nobody is stuck in the road.** Elaine, 2026-12-04, twice on the Up-balloons film: "why is sol stuck in the
  pavement" (first cut, Sol) and "why is he stuck in the road" (remake, the tax collector). The paths are a layer
  lying a few centimetres ABOVE the lawn, so anyone placed at lawn height while standing on a path has his feet
  under it. Whoever stands or walks on a path, porch, mat or slab is placed at THAT surface's height (the hill's
  `PATH_Z`), with his feet a little forward of his belly and the lens high enough to see the surface under them.
  Check each character's feet and shadow on a still from the shot's camera, little Sols included.
- **No two flat things at one height.** Elaine, 2026-12-04, with a still of the path's end showing through the
  doorstep: "the pavement is zclipping with the road". The path's ribbon and the step's top were both at 7 cm, and
  where they overlapped the renderer showed a see-through mix of the two. Every flat layer (lawn, path, slab, step,
  mat, pond, blanket) gets its own height, at least half a centimetre from any layer of another colour it overlaps
  (two pieces of the same path may share one), and each place where two meet is looked at on a full-size crop from
  the shot's camera, in every shot that shows it: in the Up film the same overlap was in the door shot too.
- **He stands on the ground.** "sol is floating which goes against nature" (2026-11-26). His feet touch the surface
  and his shadow in every frame; after a hop he comes back down. *(working practice)* The painter can leave him in
  the air after a hop: prefer a squash-and-spring with his feet planted, and measure his feet after any hop
  (`episodes/due_in_5_minutes/fix_float.py --measure`; the same script lands him).
- **He faces what he is reacting to.** "sol is also looking the wrong way" (2026-11-26). *(working practice)* A Sol
  standing at the side of the frame and facing straight ahead reads as looking out of frame: turn him toward the
  camera or the prop.
- **Distress is for the moment of distress only.** "during the tip sequences sol still has the purple gradient
  distressed emotion even though he should be calm during thes parts" (2026-11-26). The indigo shade and worry lines
  come off as soon as the scene moves on; do not let them linger or fade across later shots.

- **A fall must not look like he dies.** Elaine on the shower-curtain cut, 2026-11-27: "just remove the sol
  slipping cuz it just looks like he dies lol". The slip ended with X eyes and Sol lying still on his back.
  *(my reading)* A pratfall may happen, but no X eyes and no lying motionless; he bounces straight back up.
- **Make the hit obvious and the reaction big.** "lets make it more obvioust that the shower curtain hits sol
  lol maybe u can have it comededitely slap sol in the face thats why he gets mad like very dramatically"
  (2026-11-27). When something happens to Sol that sets up his mood, show it as a clear, exaggerated beat,
  then a dramatic reaction. A gentle touch on his side did not read.
- **No sudden gag tacked on the end of a shot.** "the dizzy animation is very sudden so just remove that"
  (2026-11-27; the snap zoom to spiral eyes at the end of the whirlwind shot).
- **Animated arrows for things you cannot see.** "can we annimate arrows to further demonstrate the flow and
  how air moves?" (2026-11-27). Air, pressure, heat and forces get moving arrows on screen. *(working
  practice)* They are rendered from the gray scene's own camera with everything else held out, then laid over
  the painted clip, so they cost no credits and track the camera.
  Her note on the first try: "the arrows look svery choppy ... theres random stuff poking out of them". Those were
  flat 3D arrows rendered in the scene: edge-on parts stuck out and walls cut pieces off. Now only each arrow's path
  is taken from the scene (`skeleton/arrows2.py`, `export_arrows.py`) and the arrow is drawn in 2D along it
  (`overlays/draw_arrows.py`): one smooth shape that bends with the flow, soft edges, fading in and out.
- **Nothing pops into a shot.** "can we get rid of the water puddle appearing lol redo the clip" (2026-11-27; a puddle
  faded in under Sol near the end of the whirlwind shot). Whatever is on the floor or in the room at the first frame
  of a shot is what is there at the last. *(working practice)* The puddle came from a style frame that had one and a
  prompt that named it; for a shot without it, use a style frame without it and state a rule ("the floor under him
  is dry in every frame").
- **No jump inside a shot.** "theres a weird cut from 32 to 33" (2026-11-27). The paint pass had drawn the first second
  of the last clip from a different camera angle and then snapped to the right one. *(working practice)* On the frame
  sheets, compare where the walls and the curtain sit at the start of each painted clip with a second later; the
  jump detector missed this one. Cut the clip to start after the jump, or repaint.
- **End on the payoff, not on a string of faces.** "can we remove the thinking emotion and just cut to the happy star
  shit" (2026-11-27). The last clip went thinking dots, light bulb, bump, smug star, happy; she kept only the star
  and the happy nods. *(my reading)* One or two faces for the ending, straight to the pleased one.
  She then found that version "kind of chopped": "instead of having sol like react immediately can we have him look
  up and nod before mkaing happy face" (2026-11-27). So the ending has an order: Sol looks up at the Narrator and
  listens through the last line, nods when it is over, and only then makes the happy face. A reaction that is
  already on his face when the shot starts reads as a cut, not as an ending.
- **No "Got it?" endings.** "in the future lets get rid of like the 'got its.'" (2026-11-27). From the next
  script on, the Narrator does not end by checking in with Sol ("Got it?", "See?", "Make sense?"). End on the
  last piece of the answer and Sol's reaction to it.

- *(working practice, from the independent audit of the wet-shirt film v2, 2026-11-29)* **Cuts and backgrounds.** No
  two neighbouring shots with the same framing: change the angle by about 30 degrees or the size by about half.
  Nobody and nothing distracting on the line behind Sol, his prop or the thing being explained: place walkers by the
  second from each shot's own camera, and send a seated pair away for a shot if they sit behind him. Emotion marks
  need room in the frame and must not be mistaken for the explanation's arrows. The full list is in
  `checklist.md` ("Findings of the independent audit of the full film v2").

## 5. Props and physics

Props must behave like real objects. Each rule below came from a clip she sent back.

- **Props do not morph or change sides.** "the handle like morphs to the other side which isnt
  realistic".
- **Props do not drift toward a character.** "the spiral kind of shifts towards sols hand which is
  unrealistic". A prop moves only because someone visibly moves it.
- **Show Sol moving the prop, in its own shot.** "in the candle scene we dont see the spiral in the
  background and in the 2nd scene we see sol pull it to it ... or push the paper spiral". Do not tease a
  prop in the background of a close-up it is not part of.
- **Nothing morphs and everything makes sense.** "a problem i seee all the time is clips that morph or dont
  make sense for example sol is supposed to use the dropper but the cap magically disappears and he just like
  gets the bottle" (2026-11-26). A prop keeps every part it started with, in the same place, for the whole
  video. If the story says Sol uses a thing, he visibly uses that thing the way it works.
- **Show the science close up, and keep it looking the same.** "the demonstration of the coffee is inconsistent.
  lets maybe do like close up scientific shots of whats happening" (2026-11-26). The thing being explained
  fills the frame in its own close-up shots, and it is the same object, size, colour and shape in every clip.
- **A device is worked the way it really works.** Elaine, 2026-12-02, on the guitar film's shot of Sol starting the
  recording (he hopped and tapped the top edge of the phone from behind it, squashing as he did): "the body morphs
  uhhh i dont think thats how phones work also tetchnically sl should be behind the led screen and pressing itwith
  his hand". So: a phone is worked from its screen side, with his arm on the button on the screen; no hop and no
  squash of his body to get there (stretch the arm instead, section 1). *(my reading)* The same for any gadget,
  switch or tool: he stands where a person would stand to use it and touches the part a person would touch.
- **A crowd cheers; it holds nothing without a reason; and there are plenty of them.** Elaine, 2026-12-02, on the
  guitar film's crowd of little Sols with cups of noodles and forks: "this makes no sense to me. lets just remove
  the osls holding noodles ... also i feel like the sols should be like cheering and shiii idk it looks so sad we
  should add more sols in the audience or smth". An audience of little Sols bounces, waves its arms and looks happy
  (happy-arc eyes on the keen ones), goes wild at the big moment, and is big (the guitar film went from 53 to 77 at
  the stage). They carry props only when the story has shown why.
- **What a gag is about stays in the picture until the gag is over.** Elaine, 2026-12-06, on the memory film's V2,
  where Sol's fish slipped off the hook and left the shot's left edge two frames later (the lens stayed on him, the
  plop was only heard): "also can the fish be visible when it falls down". *(my reading)* If a thing falls, flies off,
  breaks or lands, a shot shows it doing that, start to finish, big enough to read on a phone. *(working practice)*
  The memory film's V3 gave the fall its own shot from low over the water: the fish drawn twice its size near the
  lens, a white burst behind it while it hangs for a beat (it is the sky's colour), then the dive down the whole frame
  and a splash. Check on stills that the falling thing crosses nobody's face on the way: the first try dived straight
  down a little Sol's face.
- **Nothing stays off-balance by itself.** "dont make the lamp stand up automatically sol should tilt
  it with his hand and when he raises his hand up it should topple down". A tilted prop stays tilted
  only while his hand is on it, and falls back when he lets go.

- **Balancing means arm out, the thing standing on the tip of his hand.** Elaine, 2026-11-29, giving the go for the
  broom film: "remember that balancing means hand out and then on the tip of his hand u wanna balance the broom up".
  When Sol balances something, his arm nub is held straight out and the thing stands upright on the very tip of it,
  not gripped and not leaning on his body; he keeps it up by moving under it.
  **And it must not float.** Elaine, 2026-11-30, on the broom film: "the broom is also like floating on sol's hand
  which doesnt make sense". *(my reading)* The thing has to be seen resting ON him: its foot pressed into the top of
  the nub with no gap of light or background between them from that shot's camera, a contact shadow under it, the
  nub turned palm-up and big enough in frame to read as a hand holding weight, and the nub dipping and springing a
  little as the weight shifts. Check the contact on a close still from every balancing shot's own camera before
  rendering, at several times across the shot, not once.

- **Generated props come from the Tripo API** *(working practice, set up 2026-12-06 when Elaine pasted Tripo's quick
  start; first real prop the same day, a cooler, $0.20)*. `scripts/tripo_prop.py make <episode> <name> "<what it is>"` saves
  `episodes/<episode>/models/<name>_tripo.glb` and writes its prompt and task id in `SOURCES.txt`. `--dry-run` shows the
  request for free, `balance` shows the money left, `fetch` picks up a paid model whose download was cut off. Each
  `make` costs about $0.20, so say how many props and the total first. Settings: `config/props.json`. The key is
  `TRIPO_API_KEY` in the root `.env`; never print it or ask for it in chat. To stand a model in a set with the kit's
  toon shading, see `gen_prop()` in `episodes/prop_gen_test/clips_test.py`. Sol is never generated (section 1).
- **Painted-in shadows on generated props are wanted.** Elaine, 2026-12-06, on that cooler, whose red goes purple on
  one side in its own colours: "its ok i think the painted shadows are stylistic and i think it makes it more like sony
  animations stylistic animation". So leave Tripo's `delight` (removes them) off, and do not clean them out of the
  colour picture. *(my reading)* Turn each prop so its painted dark side roughly faces away from the set's main light.

## 6. Sound and edit

- **The Narrator is Bram** (Elaine, 2026-11-30: "oh btw can we change arthur to bram now", with a screenshot of her
  Bram tests in Higgsfield). Higgsfield preset, id in `config/voices.json`. *(my reading)* The model and settings stay
  as they were for Arthur, since she named only the voice: `elevenlabs_v4`, stability 0.5, similarity 0.75. Record the
  takes before timing the shots; his pace is not measured yet. Films already made keep their Arthur takes. Where an
  older line on this page or in the other guides says "Arthur", read it as the Narrator.
  *Earlier:* Arthur on Eleven v4 (2026-11-27: "i changed the voice so in higgsfield u can now see we use eleven labs but
  i kept arthur").
- **A pause after every narrator line, and whole takes.** Elaine, 2026-11-27: "after every time arthur says smth there
  needs to be a pause ... be really aware of like the pauses make sure that the video flows nicely", and "the 'second'
  from arthur is cut off. make sure that you put full audio for each thing". No take that starts or ends mid-sound.
  **One exception, the cut-off ending:** when a film ends on a sound whose joke is being cut off (GET OUT), the
  film CUTS INTO it: the picture and the sound stop 0.25 s before the sound would finish, with no rest after
  (Elaine, 2026-12-05, of the Up film's ending: "wait can you cut the end like 0.25 its funny", then, when I had
  only removed the quiet after the scream, "wait no i cut0.25 so the get out would be cut lol"). How: `TRIM` in
  `film_plan.py` takes the frames off the last piece without a re-render; the sound's slice in `make_edit.py` is
  0.25 s shorter and ends on the last frame; `"end_on"` in `edit.json` names that one sound so `episode_edit.py`
  lets it end at the cut. Every other sound and cut keeps the quarter second.
  **The gap between clips is 0.25 s** (Elaine, 2026-12-03, later, on guitar-v4, which was made with 0.5 s: "can we do
  a 0.25 gap inbetween each stuff instead"; in the guitar film, `film_plan.py` `GAP = 0.25` and `TRIM`). Earlier the
  same day she had asked for 0.5 s (on the guitar film's third cut: "lets keep the gaps between
  clips 0.5 secconds. when smth has an animation it MUST end before u move on"). *(my reading)* A Narrator line, a
  sound effect and the action in the picture are all over half a second or more before their clip ends, and two
  Narrator lines are never closer than half a second; the rest of the rule is in section 4, "Not too fast". This
  replaces the next sentence.
  *Earlier:* the gap between two narrator lines was 0.25 s (Elaine, 2026-11-30: "ik how u said to leave a 0.5 gap between
  voices can we chop that to 0.25 instead and update the guidelines"). *(my reading)* 0.25 s of quiet is the gap when
  one line follows another with nothing happening in between; it replaces "about a second" (2026-11-27) and the 0.4 to
  0.5 s the edits used. A longer silence is still right where the picture needs it (a crash, a held reaction): that is
  a beat, not a gap. A line still ends at least 0.25 s before its clip does. How: "Several Sols, square films and a bare set" in section 8.
- **Sounds for what physically happens.** Elaine, 2026-11-28, on the upgraded 15-second short: "can we add sound
  efffects for the cars driving by and etc the water splashing?" Every physical event on screen (a car passing, a
  splash, water landing, drips) gets its own clear sound, timed to the frame it happens on. *(working practice)*
  Higgsfield's sound search (Epidemic Sound) has them; cut each to its event, peak-match to about -3 dB, keep the
  source list in the episode's `audio/sfx/`.
- **A crowd of Sols cheers in squeaks.** Elaine, 2026-12-03, on the guitar film's crowd, which cheered with a
  recording of people: "we dont need the human cheering instead can we just do the squeaking voices". The little
  Sols' voices are the film's own squeak, many of them at different pitches (`episodes/guitar_noodle/audio/make_squeak_cheer.py`
  builds the chorus). *(my reading)* No human voices for Sols anywhere: no cheering, laughing or gasping recordings.
- **Cute sound effects.** "can we add like cute sound effects like squeaks". Small squeaks, boings and
  twinkles on Sol's actions. The candle set is in `episodes/candle_flame_up/audio/sfx/`.
- **Emotion sounds for Sol's faces.** Elaine, 2026-11-27: "i also put smth in assets called emotion sounds there
  are so many sound effects that can correspond with the emotions sol is using try using these in the video".
  `assets/emotion sounds/` holds 28 short emote sounds, one per mood (amazed, bewilderment, curiosity, fearful,
  glee, inspiration, joy, pleased, pride, shocked, smirking, surprise, thought, worry and more). Play the one
  that matches each face Sol makes, at the moment the face changes. *(working practice)* Their loudness differs
  a lot, so make level-matched copies in the episode's `audio/sfx/` (peak -3 dB, leading silence trimmed) and
  play them at about 0.3. There is no angry sound in the set; squeaks and boings still cover actions (a stomp,
  a slap, a nod).
- **Every emotion gets its own sound, and one sound is over before the next emotion.** Elaine, 2026-12-02, on the
  guitar film's first cut: "i think we said for every emotion sol has u alternate when u do sound effects but can we
  bring that back so everything gets own sound effect", and "when u do the lightbulb and the flower thing u have to
  make sure the previous sound ends before u do the next emotion". So every face Sol changes to on screen has its
  matching emotion sound, on the frame the face appears; and when two emotions follow each other, the first one's
  sound has finished before the second face (and its sound) begins. Space the faces to make room, or use a shorter
  cut of the sound with a soft end; never let two emotion sounds lie over each other. *(working practice)* A meme
  clip on a face counts as that face's sound. Sounds of things that happen (a pluck, a squeak, a beep, a cheer) are
  not emotion sounds and may lie under one. `make_edit.py` in the guitar film stops the build if two emotion or meme
  sounds overlap.
  *Earlier, replaced by the line above:* "Not a sound on every face" (2026-11-27, on the shower-curtain cut: "when
  theres like chains of emotion phasess we can do like oh sound effect for one no sound effect for thte other and
  then sound effect for the other one"): sound, silent, sound. She has asked for every one back.
- **No sound across a cut, and room before it.** Elaine, 2026-11-27: "make sure that when a sound efffect is still
  playing that we dont cut to the next clip" and "the cuts between the clips are sometimes abrupt so leave some room for
  sound to end before u switch". Every sound effect and every narrator line finishes inside its own clip, with a
  beat of quiet before the picture changes. *(working practice)* `episode_edit.py` now fails the build if a take or a
  sound effect ends less than `min_tail` (0.25 s) before its clip does; from 2026-12-03 the episode's own `make_edit.py` holds them to half a second (`GAP`). Make room by starting the line earlier,
  using more of the clip, or picking a shorter sound; never by letting it run over.
- **PG meme sound effects** (Elaine, 2026-11-30: "how about we add the pg memes like GET OUT and FAAAAHH ... they
  sound effects"). Clean meme clips dropped into the edit on the big moments; the Narrator never says them. None or
  one a film (2026-12-03), once, on the impact frame of a hype beat, finishing inside its own clip and not over a narrator
  line (the rule and its limits are in section 2). *(working practice)* The clips are in `assets/memes/`; an
  episode's `audio/make_sfx.sh` cuts them level-matched like the other effects (peak -3 dB, leading silence
  trimmed). They are other people's audio: for a paid ad, also build a cut without them and tell her, as with the
  music.
- **No meme sounds.** Elaine, 2026-12-04, on the first cut of the Up-balloons film, which ended on the bruh: "also
  lets skip on the meme sounds". *(my reading)* No meme clips in films from here on unless she asks for one again;
  Sol's own emotion sounds (a different folder, her rule of 2026-12-02) stay. This replaces "none or one" below.
  **She can ask for one by name:** the same evening, on that film's third cut, "wait can we add th get out sound at
  the endd". It went in as the film's last sound, after the sigh, the film ending a quarter second later. Still
  none unless she names one. **Then she had GET OUT itself cut off:** "wait can you cut the end like 0.25 its
  funny" (2026-12-05, on the fourth cut), and when I had only removed the quiet after it, "wait no i cut0.25 so the
  get out would be cut lol". The film now ends 0.25 s before the scream would finish: it stops mid-"OUT".
- **Use her meme clips, and use each one for what it means.** Elaine, 2026-12-01, after putting eleven clips in
  `assets/memes/`: "i added some meme sound effects into the folder u can use in the video please use them", then
  "before u do that tho u might want to dive into the significance of these memes to understand their origin and
  therefore you'll be able to use them correctly". **None or one clip a film** (Elaine, 2026-12-03, on the guitar film's third cut, which had two: "too many meme
  sounds i said 0 or 1 per video". On 2026-12-02, on its first cut, which had six: "theres too many memes i said keep
  it 1-2 per video"; my earlier reading that "please use them" lifted the limit was wrong). A clip goes in only where
  the picture is the situation its meme is for: pick the ONE moment that fits best, or none, and leave the rest of the folder out. Before using a clip that is new to the folder, look up
  where it comes from and how people use it, and add it below. Still each once, on the frame it happens, never over
  a Narrator line. What each one is (looked up 2026-12-01; Know Your Meme unless noted; the files were identified by
  transcribing them and by their shape, not by ear):
  - `vine boom`: a cinematic bass boom, made famous by King Bach's 2014 Vines. A huge boom on a small thing: the
    reveal, the stare, the zoom onto a face. Ironic by now, which is the point.
  - `bruh`: "Bruh Sound Effect #2", dubbed over a 2014 Vine of a man collapsing in court. Flat disappointment or
    disbelief at something dumb. On the hold after the dumb thing, not during it.
  - `huh-cat-meme`: the confused cat "Ben" with a tiny "huh?" (TikTok, late 2022). Small, honest confusion: a "?"
    moment. It is 0.3 s, so it suits a quick look, not a big shock.
  - `faaah`: the streamer Taileons' distorted yell, viral on TikTok in autumn 2025. A reaction to a fail, a shock or
    chaos. Know Your Meme says it "seems to derive" from a stretched-out swear (he has not confirmed it); she named
    "FAAAAHH" herself as a PG meme on 2026-11-30, so it is used, and she is told.
  - `windows error`: the Windows XP error sound. The brain has crashed: does not compute, a plan going wrong.
  - `lets go`: a short shouted "Let's go!" (which recording it is could not be told). Hype, a win; funnier when the
    thing being hyped is dumb.
  - `oh-my-god-meme`: a man yelling "Oh my God", from a 2015 Vine ("ohmagaa"). Over-the-top amazement or shock. It
    is 1.4 s and very loud: it needs clear air, and it is the strongest wording in the folder.
  - `what the dog doing`: a Vine line that came back on TikTok in 2021. Said about someone, usually in the
    background, doing something odd for no reason. Do not put it beside a Narrator line that asks the same thing.
  - `taco-bell-boosted`: the bell from Taco Bell's adverts, bass-boosted; from the "I Like Ya Cut, G" slap videos
    (2020) and "21st century humor" edits. A sudden blunt hit or fall, absurdly loud for what it is.
  - `lego-die`: the clatter of a Lego game character breaking apart. Someone falling to bits or "dying" in a way
    that is not serious.
  - `fading-scream`: a scream trailing off. Someone falling off, or being launched, into the distance. The file has
    0.75 s of silence before the scream.
  - `get out`: the Tuco "GET OUT" scream (said to sound like Tuco Salamanca of Breaking Bad; on iFunny in 2023, big
    on TikTok from April 2024; Know Your Meme). Laid over a video that is cut off abruptly right after it: someone
    being thrown out, or the clip itself being ended. So it goes last, and the film cuts it off: it ends 0.25 s
    before the scream does ("wait no i cut0.25 so the get out would be cut lol", 2026-12-05). Looked up 2026-12-04;
    she added the file herself that night. In the Up film it lands as the tax collector stands at Sol's door with
    the bill.
- **Music:** use the songs she puts in `assets/music/`.
- **If a film's song cannot be found, use one she already has.** Elaine, 2026-12-06: "btw if u cant find any music
  just ues the ones that i have". *(my reading)* When a topic's own song is not in the folder and cannot be found or
  fetched, do not stall or ask: pick a fitting track from `assets/music/` that has not been used yet, and write it in
  the sheet's Music cell as usual.
- **A film-inspired topic gets a song from that film.** Elaine, 2026-12-04, when the tracker's queue had become
  topics taken from films, shows and games: "the prompts are all like very ghibli and film inspired ... search up
  like a song from the things for exampled if its Up related the movie u search for Married life ost and then u
  download the music ... and then put that into the music folder". Done that day for the 53 topics then on the sheet:
  one song each, named `<Song> (<Film>).mp3` in `assets/music/` (for example `Married Life (Up).mp3`,
  `Define Dancing (WALL-E).mp3`), so the film in a topic finds its file. For a new film topic with no file yet, find
  the film's best-known track (an instrumental cue where there is one, since the Narrator talks over it) and add it
  the same way. *(working practice)* They were fetched with yt-dlp from the composers' and labels' own uploads; these
  are commercial recordings that YouTube and Instagram match automatically, so a video may be claimed, muted or
  blocked in some countries: she was told. Several are songs with words (All Star, We Don't Talk About Bruno,
  In Summer and others): keep those lower under the Narrator.
- **No black at the end.** "when the clip ends cut the black"; she confirmed "yes no black at last clip".
  The video stops the moment the last clip stops, with no fade or cut to black. Picture and sound end on
  the same frame; trim the audio to the video length.
- **Captions:** Rammetto One, 105 px at 1080p, white with a 12 px orange (#F07B2A) outline.
- **A hook and a counter on screen** (the anime energy layer, Elaine, 2026-11-30;
  `guidelines/style-anime-energy-layer.md`, section 6). At the top, a short "What if ___?" question. **Its look
  changed on 2026-12-01:** seeing it in the broom film v2 she said "i rly like the title but can we make it rammento
  font with that orange border so basically the same as the captions". So the hook is Rammetto One, white, with the
  orange #F07B2A outline, like the captions; this replaces her sheet's "clean white serif with a soft shadow (no
  outline)" for the hook. *(my reading)* Rammetto is wide, so a two-line hook is smaller than the captions (66 px
  with an 8 px outline at 1080 wide in the broom film; captions are 105 and 12); the font, colours and proportions
  are the captions'. **Bigger (2026-12-04):** of the Up-balloons film's 56 px hook she said "lets make the title
  bigger its too smol rn"; it is now 80 px with a 9 px outline, two lines filling the width. Break the hook into
  lines short enough to be set at about 80 px. She has not said whether the counter changes too: ask when a film first has one. Optionally, on the left, a running counter: "a small serif label with a
  bigger number under it, ticking up as things get worse" ("Tabs Open", "Hours Until Deadline", "Sols in the Group
  Project"); "the last number should be absurdly big. This is the hook that keeps people watching to the end." All
  text goes on after the Kuwahara pass (composited last, or added in the edit). *(my reading)* The spoken-word
  captions above keep their font and orange outline; neither the hook nor the counter may sit on the caption band or
  on Sol's face.

## 7. How she wants the work done

- **No new renders until she says.** Elaine, 2026-12-01, while the guitar film's draft was rendering: "can you stop
  rendering right now and render later", and then, with her notes on a still: "ok dont make the new renders unless i
  tell u to". *(my reading)* It was said about that film, and it is treated as standing until she says otherwise:
  when she has stopped a render, nothing is rendered again (stills, drafts or the full pass) until she asks. Changes
  go into the scene files, are checked without a picture (`scene3d/probe.py` builds a shot and prints what its lens
  sees), and she is told they are waiting. It sits beside "can this be the last time please cuz my computer is gonna
  die" (2026-11-29): renders are hers to start when they tie up her Mac.
- **Pipeline (from 2026-11-28):** the film is rendered in Blender, finished: set, textures, lighting, Sol and the
  camera, 1080 by 1920. No paint pass and no painter credits; Higgsfield is still used for the Narrator's voice and
  for sound effects. Her production guidelines the same day make it a rule: **no AI video-to-video on Blender clips**
  ("breaks 3D prop contact, warps readable text ... and hallucinates unwanted facial features onto Sol"). Blender in
  **EEVEE (never Cycles)** does all of the staging, prop interaction, animation, camera, lighting, shading and final
  render; her target is 2 to 4 minutes of rendering per short. **AI image generation is optional and static only:**
  seamless, flat, hand-painted gouache textures (wood grain, plaster, fabric, countertops, paper) used as image
  textures on Blender materials. *(my reading)* Making those textures still spends credits, so ask first as usual. *(Before that: gray Blender skeleton clip, then a Higgsfield paint pass, Gemini Omni Flash 1.2,
  mode `edit`, with the skeleton as the video reference.)*
- **Long renders are hard on her Mac.** Elaine, 2026-11-29, during the third full render of the 145-second wet-shirt
  film (about 2.5 hours each, with the Mac kept awake): "can this be the last time please cuz my computer is gonna
  die". *(my reading)* Do not start another full re-render of a film without asking her; after a review re-render
  only the shots that failed, and tell her how long it will take first. The one-minute limit (section 2) keeps a
  full render short, but the asking still applies.
- **Keep credit use down.** "to cut down on credits". Repaint only the clips that need it, and ask before
  a big spend.
- **720p is the final quality.** "i lwk couldnt tell it was low quality lets just keep it like this"
  (2026-11-25). Paint at 720p and deliver that, upscaled to 1080 by 1920 in the edit. No separate 1080p
  pass, so no 1080p paint cost.
- **When she sends a clip back, regenerate that clip** with the fix in the skeleton and the prompt:
  "regenerate the clip but without the mouth in the prompt and the 3d preview".
- **Keep everything.** Version new files; never overwrite earlier takes, cuts or the approved Sol.
- **GitHub records only the main files.** "can we change the github thing so like now it only records like
  theguideline or like main files needed unless i need to push th other ones?" (2026-12-01). The root `.gitignore`
  now lists what is recorded: the instruction pages, these guidelines, `config/`, `scripts/`, `templates/`, `tests/`,
  `assets/` (Sol, his moves, fonts, sounds) and the shared scene kit (`episodes/wet_shirt/scene3d/*.py`). Anything
  else that is new stays on her Mac: a new episode's folder, its script, plan and scene files included. *(working
  practice)* Record one of the others only when she asks, with `git add -f <path>`, and never an export (video,
  audio, renders, frames: they stay private whatever she asks for in passing; check with her first). Files that
  were on GitHub before this rule are still followed by git until she says to take them off.
- **Never record an approval she did not give.** Two things are approved: the 3D Sol model (2026-11-25) and the
  separate-eyes version of it with its expressions and emotion bounce (2026-11-26). No clip or cut is. About candle cut v6
  she said "the rest is good" after asking for one last change; no clip or cut is formally approved.
- **Write her feedback down** in the [checklist](checklist.md) as it comes, in her words, separate from
  technical findings, and fold lasting rules into this page.

## 8. Making an episode, step by step *(working practice)*

The candle episode folder (`episodes/candle_flame_up/`) is the worked example; copy its scripts.

*(From 2026-11-28 the film is the Blender render: steps 3 to 7 below, the gray skeleton and the paint pass, describe
the earlier videos. For new work, build and render the shot with the scene kit (`episodes/wet_shirt/scene3d/`) to
the production guidelines in section 3, then run the 4×3 audit on every clip before assembling.)*

1. **Script** in the interactive format, with the filming plan per clip. Get her read on it.
2. **Narrator takes** first. **Transcribe each take and compare it with its line** (`check_narration.py`);
   regenerate any take that differs. Trim dead air; clip lengths and caption times come from the real takes.
   *(working practice, 2026-11-27)* Also run it on the finished cut (`--video`): a take can open with a
   garbled sound that the per-take check skips (shower-curtain take 05), and the cut check hears it.
3. **Skeleton** per clip with `skeleton/rig.py` and `skeleton/clips.py`: gray room and props, the real
   coloured 3D Sol, camera move keyed in. Render 720 by 1280 at 30 fps.
4. **Check the gray frames before paying for paint.** Is his hand actually on the prop? Is anything
   leaning or floating with nothing holding it? Is every prop the painter might invent (a handle, a
   strap) modelled in one fixed place?
5. **Paint** each clip at 720p with the same two image references every time: the episode's style frame
   and Sol's turnaround sheet.
6. **Check every painted frame**, not a sample: run `check_faces.py`, then look at the frames around
   each action. Look at every span it flags frame by frame at full size; a contact sheet is too small to
   judge an eye.
7. **Repair small slips** in post (`remove_mouth.py`; `fix_flame_ball.py` for the space flame); repaint
   anything bigger. Leave the cartoony blinks alone.
8. **Assemble** with `build_edit.py`: takes, captions, music, sound effects. Time sound effects to the
   painted clip, which can drift from the skeleton by half a second or more.
9. **Check the ending** for black frames and for sound running past the picture.
10. **Post-check the final cut, every frame.** "as a post check [procedure] be sure to analyze all the frames of
    the final clip" (2026-11-26). Run `scripts/frame_review.py` on the cut: it lays out every frame, in order
    and with its time, on contact sheets. Look at all of them, and transcribe the cut's audio. Look for a prop
    that changes, loses a part, moves by itself or appears from nowhere; Sol off-model (a mouth, wide eyes,
    long limbs, particles); the demonstration looking different from clip to clip; an action that does not
    read; captions that do not match the voice. Anything found is fixed or repainted before delivery, and the
    post-check is run again on the new cut.
11. **Deliver** (section 9).
12. **Log** her notes and the new file names in the episode's `script.txt` and the checklist.

### Avoiding morphs and mismatched demonstrations *(working practice)*

- Give Sol simple one-piece props and simple actions (tap, nudge, point, lean in, hop, nod). A prop with a part
  that comes off or opens (a dropper and its cap, a lid, a pen and its cap) is where the painter loses track.
- Model the thing being explained in its real colours in the skeleton, the way Sol is, and reuse that same
  object in every clip. A gray stand-in gets a new look in every paint pass.
- Keep the camera still or slow in the close-up science shots, so a change that should not happen is easy to see.
- Pause-based caption timing is a guess. Take word times from the transcript instead.
- In each paint prompt describe only what that clip shows. A prop that is named but out of frame gets painted in.
- When one clip's version of the demonstration comes back a different colour, repaint it with a frame of the
  neighbouring clip as the image reference.
- Keep the subject of a close-up in the upper half of the frame; the captions sit at 82% of its height.
- The coffee episode is the worked example for all of this: `episodes/coffee_ring/skeleton/clips_v2.py`,
  `prompts/build_v2.py`, `edit.json`.

- **More emotions (Elaine, 2026-11-26, later).** "can you make an angry and sad emotion for sol 3d ... and all other
  emotions that one could need". Her directions: angry is "the OO circle eyes but like they're cut so like its two
  semicircles that rotate down into the middle", with "the red gradient instead of purple"; the anger mark is
  "thin"; sad, crying, gloomy and heartbroken use "the same [eyes] as bashful"; smug is the half eye turned 180; every mark has a dark outline and is drawn large; the stars are inflated solids, not flat; awe uses yellow four-point stars around him, "just the stars", no lines. All built into the eyes model:
  38 expressions with marks that move, sheet `assets/sol-3d/eyes/sol-eyes-expressions-v9.png`, list in that
  folder's README. **She has not approved the new set yet**; the approved six are unchanged. On 2026-11-27 she
  asked for the set to be used in episodes ("utilize the many spirtes of emotions we have", section 4).

### Planned expressions *(working practice)*

- Write each expression into the script with its clip and time, so the review knows what is meant to be there.
- Use the separate-eyes model for this (`assets/sol-3d/eyes/`, her idea: "rigg the eyes like seperately like
  attach a 3d polygon on top"). `pose_eyes()` sets the expression, the blink and where he is looking, per
  frame. Do not leave an expression to the painter to invent. She approved this model on 2026-11-26 ("OH ITS
  PERFECT."); the frozen copy is `assets/sol-3d/eyes/approved-2026-11-26/`.
- Name it in that clip's prompt ("from 2.0 to 2.6 seconds his eyes are two happy upward arcs, then they return
  to navy ovals") and keep the plain-face wording for every other moment.
- `check_faces.py` will flag these moments. A flag at a planned time is expected; a flag anywhere else is not.

### Words on screen, reaching arms, and ads *(working practice, from the "Due in 5 Minutes" ad, 2026-11-26)*

- **Lettering on signs and 3D objects goes in the Blender skeleton itself** (Elaine, 2026-11-27, after the "Whole Group
  Project" ad: "in the future when u put text on signs and 3d objects can we just put that in the skeleton directly so
  like with blender do that"). From the next film on, the words are on the sign in the skeleton clip the painter is
  given (the lettering planes already exist: `render_clip.py` shows them with `SHOWOVL=1`), and the prompt tells the
  painter to keep that lettering exactly as it is. This replaces laying the words on in the edit as the first choice.
  *(working practice, mine)* The painter has garbled and re-spelled words before, which is why the bullet below was
  written. So: check every lettered frame of the paint; if the words come back wrong, say so to Elaine and fall back to
  the overlay method below for that shot only. Captions and the end card are not on 3D objects and stay in the edit.
  Proof from this ad: words laid over a card in a sliding shot hung off its edge for half a second (Elaine on cut v9:
  "the letters are still fucked up"), while "1st" painted from the skeleton stayed clean. Composite such a clip with
  `composite.py --painted-text` so nothing is laid over the painted words.
- **(Fallback) Never let the painter write words.** Draw each piece of lettering once as a PNG, put it on a plane in the
  Blender scene, render that plane alone in the shot's perspective, and lay it over the painted clip. The skeleton
  and the prompt keep every board, card and page blank. Lock the camera off in any shot with lettering, and keep
  lettering behind Sol with his silhouette from the skeleton. Worked example:
  `episodes/due_in_5_minutes/overlays/` (`make_art.py`, `composite.py`) and `skeleton/render_clip.py` (`MODE=ovl`,
  `MODE=mask`).
- **Do not have Sol reach for anything with an arm.** Three paints in a row gave him a long arm or a detached arm
  nub when he reached for a prop, even with the prop within reach and "never stretch" in the prompt. Stage the
  action with his body instead: a hop beside the thing, a bump with his side, a lean. Say in the prompt that both
  arm nubs stay tucked at his sides.
- **Check for eyebrows.** The painter adds brow strokes to worried and upward-looking faces. He has none.
  `episodes/due_in_5_minutes/fix_brows.py` paints them out, and with `--redraw` lays clean navy ovals back where a
  brow has fused with the eye.
- **Render the skeleton at 24 fps** (`SKEL_FPS=24` with the ad's `rig.py`). The painter returns 24 fps; a 30 fps
  skeleton dropped to 24 makes a camera move hitch six times a second.
- **Check handwriting fonts letter by letter.** Gochi Hand's "lt" read as a capital H ("saH", "meH"); Patrick
  Hand does not. An independent frame-by-frame reviewer caught that, two one-frame caption faults and a label drawn
  over Sol, so run one on the cut before delivering.
- **Leave a tint out if it should be barely there.** A faint indigo tip in the skeleton came back as the full
  worried look. State a tint that must hold as a rule of its own ("from the first frame to the last").
- **A long shot needs a camera move.** Elaine on the 9-second locked-off payoff: "kind of scuffed ... for this long
  duration can we just replace this clip with like a 3d like motion that looks through his poster and then pivot to
  him" (2026-11-26). For a moving camera, render the lettering for every frame (`MODE=ovlseq`); it tracked the painted
  cards exactly. Keep Sol clear of all lettering so nothing has to be cut out around him.
- **Do not redraw his eyes frame by frame.** She saw them "jitter and move position". Prefer a repaint; if a repair is
  unavoidable, smooth the eye positions over time and watch it at speed.
- **Check where the painter put Sol against the caption band.** It can draw him smaller and lower than the skeleton;
  `composite.py`'s `reframe` pushes in on him.
- **Ads:** captions go in a band centred at 70% of the height, at most 840 px wide (`caption_y`, `caption_max_width`
  in `edit.json`), to stay clear of the bottom fifth and the right edge where the platform's buttons sit. An ad has
  no tracker row, no description and no upload unless she asks. The songs in `assets/music/` are game soundtracks:
  for a paid ad, build a cut without music as well (`"music": null`) and tell her.

### Landscape ads and end cards *(from the "All Due This Week" ad, 2026-11-26)*

- **Her landscape layout** (her script): "SOL ON THE LEFT THIRD. THE STRESS ON THE RIGHT TWO THIRDS", captions in the
  "lower third, centered", "Nothing important in the bottom 10% of the frame". *(working practice)* Put his feet about
  70% of the way down the frame so the captions have the surface under him; captions Rammetto One 72 px with a 9 px
  outline, centred at y = 895 of 1080 (`width`, `height`, `caption_size`, `caption_stroke` in `edit.json`).
- **Her end card** (her reusable prompt, `episodes/all_due_this_week/end-card-prompt-elaine.txt`): a rounded card in the
  site orange; the course's ORIGINAL card art on top, uncropped; the course name "exactly as written on the course
  card"; big "Join Ignite today!"; small "Link in description" (YouTube) or the sign-up address without "https://"
  (website, presentations); never "?gclid=..."; "Same fonts as the Ignite course cards. No em dashes, no extra slogans,
  no emojis"; 16:9 on the right two thirds, 9:16 on the top two thirds; a transparent PNG at full frame size; it slides
  in over about half a second and holds. `overlays/make_end_card.py` builds it. *(working practice)* Stop the card above
  the caption band while the narrator is still talking under it.
- *(working practice)* **Check the course before the ad says "teaches all of this".** Course outlines are in Drive
  (search the course name); the Resilience outline is Emma Zhou's doc.
- *(working practice)* **Lettering as a per-frame holdout pass** (`render_clip.py MODE=ovlseq` in that episode): every
  lettering plane is rendered for every frame with everything in front of it cut out, so words follow a moving camera or
  prop and hide behind whatever passes. It tracked the painted props to within a frame; where the painter moves a prop a
  frame or two early, remap those frames (`seq_map` in `composite.py`).
- *(working practice)* **A thing that goes into a box must stay in sight**, or the painter forgets it and paints the box
  empty. Keep boxes low. Do not squash a box to make it bounce: the painter drew flaps opening. Turn a lettered prop's
  blank back to the camera before it flies.
- *(working practice)* **The style frame sets how a clip STARTS.** A clip that must open on purple Sol, or on a changed
  prop, needs a reference frame that shows that (the last frame of the clip before). A clip that must hold sparkle eyes
  to its end painted right once a sparkle-eyes frame of the same shot was the reference.
- *(working practice)* **Never give a frame of an earlier take of the same shot as the style reference when the layout
  changed**: the painter brought the old props back and doubled them. To carry a room's paint across, give a SWATCH: two
  strips of wall and floor cut from the good take, with "paint only, no objects".
- *(working practice)* **A missing colour shade can be laid on in the edit** (`composite.py` "tint": Sol-coloured pixels
  inside his skeleton silhouette, fading from his tip). Cheaper than a repaint and it matched the painted purple.

### Several Sols, square films and a bare set *(working practice, from the "Whole Group Project" ad, 2026-11-27)*

- **Square films are painted wide and cropped.** The painter returns only 16:9 or 9:16. Render and paint 16:9 at 720p,
  frame every shot for the middle square, and cut the square out in the compositor
  (`episodes/group_project/overlays/composite.py`). Her "can we make them 1:1" was read as the square format; she has
  not confirmed that reading.
- **A flat blockout comes back flat.** The first beach (bare sand, three bands of sky) was returned unpainted. Dress the
  set in the skeleton (bunting, palms, dunes, ripples, clouds, a sun glint) and open the prompt with a paragraph that
  says the source is an untextured blockout and names how each surface is painted. Give a painted frame of an earlier
  film as the reference for how Sol himself is painted.
- **Ring eyes are for our Sol alone, in a simple shot.** On a teammate, in a shot with three or four Sols, "round rings
  with white centres" came back with pupils five times, whatever the wording. Teammates show surprise with plain eyes,
  a hop and an exclamation mark (`act(..., marks=("exclaim",))`).
- **No travelling shot past several Sols with things landing beside them.** Two paints of it added a Sol, doubled one
  and drew an open laughing face. Give each beat its own simple shot: two Sols, both in frame from the first frame to
  the last.
- **Keep a gap between two Sols.** When our Sol landed touching Ring Sol the painter merged them and he was gone for two
  seconds.
- **A happy face tempts the painter to add a smile.** Check every pleased, smug or cheering beat for one.
  `episodes/group_project/fix_mouth.py` fills it from the cream around it.
- **Floating marks must not cut lettering.** In the lettering pass his marks are no longer holdouts (a star cut the T
  out of "Towers"). Hold lettering back until the painted thing it sits on has landed (`seq_from` in `composite.py`).
- **A thing that drops in never lands on the skeleton's frame.** The painter's sign, board or ribbon arrives a few frames
  early or late, so words that ride it hang in the air. Render each lettered thing as its own pass
  (`render_clip.py MODE=ovlseq OVLONLY=<plane> SEQNAME=<name>`) and start it once the painted thing is down (`layers` in
  `composite.py`); for something that moves with a crane, find the painted thing by its colour and put the words on it
  (`find_rosette`). During a fast fly-in letter only what is big and square to the camera.
- **Keep an accessory off his face.** The swim ring sat across Ring Sol's eyes and one paint left him eyeless; it now
  sits low. Straight overhead a Sol does not read as a Sol: use a high three-quarter angle.
- **A low camera loses the sea.** Two shots came back with a plain orange sky. Keep the camera about 0.85 high or more
  so the sea band shows and the look matches the shots around it.
- **Long prompts go by reference.** Put them in one JSON file, upload it as a file, fetch it in the Higgsfield sandbox
  and pass `{"ref": "sandbox:~/gp/prompts.json#/p1"}` as the prompt. Change a prompt with a small patch script run in
  both places and compare the hashes.
- **A pause after every line** (Elaine on cut v5: "after every time arthur says smth there needs to be a pause ... make
  sure that the video flows nicely"). Leave about a second of quiet between two narrator lines, more when Sol is doing
  something in between; a question is followed by Sol's answer in action before the narrator speaks again. The edit
  script of an episode prints every pause and stops below its minimum (`MIN_PAUSE` in `group_project/make_edit.py`). If a
  line does not fit with its pause, make the clip longer; never squeeze the lines together.
- **A take must be whole** (Elaine: "the 'second' from arthur is cut off"). Run `group_project/audio/check_takes.py` on
  the raw and the trimmed takes: a take that is not quiet in its first and last 20 ms begins or ends mid-sound and is
  re-recorded. Trim loosely (0.07 s before the first sound, 0.14 s after the last) and never cut a tail off to make room.
- **Words ride on the painted sign** (Elaine: "the text must move when the signs are moving"). A sign the painter moves
  is followed in the painted frames themselves (`"track"` layers in `group_project/overlays/composite.py`): the sign is
  found in the last frame, where it stands still, and followed backwards, so its words fall, land and shake with it.
  This replaces holding the words back until it has landed.
- **Lettering is centred and on one baseline.** In a row of words centre the CAPITAL height, not each word's own ink
  (`centre()` in `overlays/make_art.py`), or "Moat" and "Flag" sit at different heights. Words on a ribbon or badge go
  on its plain middle, not the middle of its whole outline.
- **Nothing comes and goes inside a shot** (Elaine: "sand appears in somehow"). A half-hidden prop behind a row of Sols
  (a heap of sand, a castle, a bucket) is what the painter redraws or drops. If a prop is not needed in a shot, leave it
  out of the skeleton and say in the prompt that the sand is open; no Sol walks off to do something at a prop the shot
  does not show. A Sol who leaves, leaves by hopping out of the frame.
- **An accessory sits clear of the face from every camera height** (Elaine: "HE CANT EVEN SEE ... CAN WE LIKE MAKE IT
  LOWER"; "this si what floaty sol should look like"). The swim ring is at his feet (`mate()` in `skeleton/clips.py`);
  check it at eye level and while he nods, not only from above. Use a painted frame she has approved as the style frame.
- **Every Sol in a group shot is whole and in view** (Elaine: "poor guy in floaty"). No Sol half behind another or cut by
  the edge of the square or the end card; pull the camera back until they stand side by side with sand between them.
- **The camera goes round things, never through them** (Elaine: "it just fazes through the flag"). A fly-in passes under
  a banner or over a wall, and the prompt says so.
- **A camera move the painter can follow** (Elaine on cut v10: "it zooms out and then it snaps"). A pull-back from a
  close-up to a wide view in under 1.5 s made the painter lag and then dissolve to the wide view. Give such a move 2 s or
  more, say in the prompt that it is one slow continuous move with no cut or dissolve, and compare frame-to-frame change
  in the paint against the skeleton: a spike in the paint that the skeleton does not have is a snap.
- **After a whip pan the set must not settle in** (Elaine on cut v11: "the beach glitched in"). For about three frames
  after a whip lands the painter may redraw the background behind Sol. Measure the background's frame-to-frame change
  after every whip; if it spikes, say in the prompt that the beach is complete in the first frame he is in view, and if
  it still happens drop those frames (the cut then sits inside the whip) and lengthen the tail with `extend_tail.py`.
- **No expression she did not ask for at the end of a beat** (Elaine, of smug half-shut eyes: "why is he doing this can
  we just keep it like this"). Pleased is plain eyes and a tall stance unless the script names a face.
- **Two paints of one skeleton can be joined inside a whip pan.** When one paint has the right teammates and another the
  right close-up, take each part from the paint that got it right and cut in the middle of the whip
  (`group_project/splice_clip2.py`). Line the two up by eye first: paints do not whip on the same frame.
- **A caption may wait for the picture.** If the first words of a line would lie across a face or a lettered thing while
  the camera moves, keep the voice where it is and start that caption a few tenths later (`CAPTION_FROM` in
  `group_project/make_edit.py`). If the painter frames a Sol on the edge of the square, slide the square (`crop_pan` in
  `overlays/composite.py`); the 16:9 paint has room on both sides.
- **Effects are rigged in Blender, not left to the painter** (Elaine on cut v7: "can we try to rig this in 3d instead?
  like make the hash marks vibrate and the arms move rly fast"). Motion lines, like every other mark, are objects in the
  skeleton that the painter copies (`hash_marks()` / `hash_at()` in `group_project/skeleton/clips.py`); a fast action is
  animated fast in the skeleton (six flaps a second), not asked for in words. When the painter makes up an effect it also
  makes up the face that goes with it (an open mouth).
- **The ending of a group film: the teammate has the flowers, our Sol smirks** (Elaine: "wheres the flowers and the
  sparkles", then, of flowers and sparkles round both: "i meant just the floaty has the flowers and i think the sol in
  front does the smirk animation"). The cheering teammate is `joy` (flowers); our Sol in front is `smug` (half-moon eyes,
  one star), standing tall. Ask which Sol gets which mark before painting an ending with more than one Sol.
- **When the narrator offers help, Sol looks confident, not cross** (Elaine, of a glare at "here are five things that'll
  fix this": "this doesnt make sense ... hold his hands on his sides like hes confident"). Nubs on his sides, tall,
  plain eyes.
- **A pointing nub is level** (Elaine on cut v10: "hand points up like this but it should look like this", the second
  picture being a nub sticking straight out). In the skeleton a pointing arm is raised to about level
  (`arm = (-40 + 46 * point, 0)`), never 60 degrees up, and the prompt says it is one straight stub held out sideways whose
  end does not tip or curl up.
- **Hands on hips: the approved pose** (Elaine, 2026-11-28, cut v13: "yyayyyyy looks good! lets keep that for the sol
  model"). His own two nubs tucked down against his sides, small and close to the body, standing tall. Reference frame
  `assets/sol-3d/poses/hands-on-hips-approved-2026-11-28.png`; skeleton pose, prompt wording and what NOT to do are in
  `guidelines/sol-3d-model.md` ("Poses Elaine has approved"). History, so it is not tried again: she first asked for the
  tips not to flare ("just an angle like this <>"), two built bent-arm versions were rejected, and she chose the first
  painted look after all.
- **Never hold a frame to make a shot longer** (Elaine on cut v8: "somehow its just frozen"). If a line outgrows its shot,
  lengthen a shot that ends on a standing pose by playing its last frames back and forth (`group_project/extend_tail.py`),
  or re-shoot it longer. Scan the finished cut with `ffmpeg -vf freezedetect=n=0.0005:d=0.2`; nothing should be frozen
  for more than about a quarter of a second except a locked-off shot of a sign.
- **One re-roll can fix a paint, two can give two new faults.** A paint that comes back flat, or redraws the set, is
  re-submitted as it is; but check every re-roll against the accessories (a hat appeared on our Sol in two re-rolls of
  one shot). A mouth on a turned face: `group_project/fix_mouth_below_eyes.py` (it finds the eyes and fills the patch
  between and under them).

### Clothes, a mark on Sol, and long scripts *(working practice, from the wet-shirt episode, 2026-11-28)*

- **Dress Sol the way the painter will draw it.** His eyes sit as low as his arm nubs, so a tee "below his eyes with
  his arms through the sleeves" cannot exist on the model. A wide scoop showing his whole face was redrawn as an
  ordinary tee and his eyes were once painted onto the cloth. What held in every shot: cloth copied off his own
  surface and pushed out a little (`episodes/wet_shirt/skeleton/base.py`, `_skin`), with the neck in a U just under
  his eyes; say in the prompt that his eyes are on his cream face above the neck and never on the cloth. Pants are a
  low band under his face. Give a scene where he wears something else a swatch of wall and floor as its style
  image, not a frame with the old clothes in it.
- **A dark mark on him must face the camera, with him upright.** When he bowed forward, the wet patch on his chest
  sank to the bottom edge of his body and the painter painted it on the ground as a dark blot (three paints). Keep him
  upright, keep the camera low and in front, and show sadness with a straight sink and closed eyes, not a bow.
- **A shot that keeps failing in its second half can be cut in two** at a pause in the take: use the good first half,
  then a new shot from a different angle for the rest.
- **Light is drawn afterwards, like air.** `skeleton/arrows.py` describes each ray's path, colour and width;
  `export_arrows.py` and `overlays/draw_arrows.py` (wet-shirt copies) draw them. Keep Sol still while arrows land on
  him, bring them in from the side so none crosses his face, and say "paint no arrows or rays" in the prompt.
- **Close-ups of a material** paint well from a chunky model in its real colour (yarns as thick as rope). Leave
  anything round with a dot in it out of the model: a row of cut yarn ends with dots read as faces.
- **Narrator takes: no leading "..."** in the text sent to the voice; it produced stray words ("in Sortly Teen. Are
  you finished?"). Put the pause in the edit. Expect to record some lines three or four times; `audio/audit.sh`
  (wet-shirt) checks a whole round. A sentence that runs across a cut is recorded as two takes.
- **The sky must not light the scene.** With a blue world the gray tee rendered pale blue; `sky_world()` in the
  wet-shirt `base.py` shows the sky to the camera and lights with neutral white.
- **Push in on a shot in the edit** when the painter draws Sol too small for the point of the shot (a 1.5x crop of a
  720p clip still holds up), as long as no caption sits in that shot.
- **Uploading many files to Higgsfield:** each upload link is about 2,000 characters; keep them in a list file and
  loop over it. Paint requests go in one JSON file, fetched into the Higgsfield sandbox and passed by reference.
- A long script costs in proportion: this 81 s film was about 265 credits of paint with three shots painted twice.

### Props he handles, views from above, things that fly *(working practice, from the broom episode's first audit, 2026-11-30; Claude's findings, not Elaine's words)*

The first full render of the broom film failed 40 of 60 audit sheets, almost all for things a still at the real camera
would have shown before the 66-minute render. What it taught:

- **A prop Sol lifts, holds or balances is placed from his arm tip, every pose.** Read where the tip of his arm really
  is (`hand_at`) and put the prop there; never animate the prop on its own curve beside him. In v1 the broom swung up
  "by itself" next to him, and two brooms stood beside him touching nothing.
- **When he holds something, his face is to the lens and the thing is out to his side.** Arms out in front of him put
  the prop between the lens and his face; side-on puts one prop in front of him and hides the other behind him.
- **If the hand is the point of the shot, the hand is in the frame.** An over-the-shoulder view that crops his arm
  leaves the bottom of the broom hanging in the air.
- **From above, nothing round and warm under his chin.** The rug's gold centre spot under him read as a chin or
  muzzle from the broom-top view. Stand him off it (the side away from the lens).
- **Look at what hangs between a high camera and the floor.** The paper-star garland became yellow streaks across the
  picture as soon as the broom-top camera moved half a metre.
- **A thing that flies off goes across the picture, side-on, before it goes past the lens.** Coming straight at the
  camera it is a small ring for six frames. Park it afterwards where it cannot throw a shadow into the room.
- **Pale props against the bright window disappear.** Turn the staging so they stand against the dark wall.
- **A sound effect under the last word of a line stays at 0.2 gain or less.** At 0.5 the shimmer turned "stays put"
  into "stays pushed" for the transcriber; the word-for-word check on the finished cut caught it.
- **A hold while the Narrator talks still has eyes.** He looks at the thing, at the other thing, then up to the voice.
- **Check every shot on five or six stills across its length at the real camera before the full render**, not only
  the first, middle and last frame: the broken moments were between them.

### A film with fast cuts, cards and a prop he balances *(working practice, from the broom film v2, 2026-11-30 and 12-01; Claude's findings, not her words)*

- **A prop on his arm is placed from the arm's own surface.** `nub_top()` and `stand_on_nub()` in
  `episodes/broom_balance/scene3d/tower_life.py` cast a ray onto the arm mesh on that frame's pose and press the
  prop's foot a little way into it. Guessing the height from an empty left air under the broom (her note: "floating
  on sol's hand"). Hold the arm a little raised and forward (about 8 and 22 degrees) so the nub shows under the prop,
  and give the film one medium shot of the contact itself.
- **Many shots, few renders.** At the anime layer's pace a one-minute film is about 24 shots. Cut the camera inside
  a rendered piece (`CUTS` in `film_plan.py`) and join pieces into groups for the edit (`make_edit.py`), so a
  Narrator line can run across the cuts and the "no sound across a cut" check still holds between groups.
- **Let a shot follow its line.** Time a shot's acting from the take's word times (`WORDS`, `T_EX01` and the like in
  `film_plan.py`), so a re-recorded line only needs its word times changed.
- **Check marks and framing per camera.** Marks are set in his own space: from a low or side camera they land far
  from his head or outside the frame. For those shots use a face without marks (sparkle, happy), or move the camera.
  An extreme close-up aims at `eye_mid()`, not at a guessed height.
- **A light that moves must not cast shadows.** Two swinging jar lanterns with shadows on made the half-size draft
  about ten times slower (their shadow maps were redrawn every frame); so did letting the trees outside cast shadows.
  Measure a few frames before a long render.
- **Draft at 12 a second.** `STEP=2 QUALITY=draft SCALE=50 render_all.sh` renders every second frame at half size:
  the whole film in about 15 minutes, at exactly the audit's rate. Cut it, make the sheets, have it reviewed, fix,
  and only then do the one full render.
- **A low camera needs to be close.** From the floor at two metres Sol was a small shape over an empty band of
  planks; at about 1.4 m with the target near his hat he fills the frame like a poster.
- **Sound effects from the Higgsfield (Epidemic) search are licensed per video and per delivered version:** download
  each again for a new cut that goes to her (`audio/sfx-src-v2/SOURCES.txt`), do not reuse the last film's files.
- **Sol is never half in the room's shade.** Where he stood on the edge of the sun patch, its edge and a few leaf
  shadows cut across his face and belly and read as a see-through layer with a "mouth" under his eyes; with his back
  to the window he was one flat dark crimson shape. `sol_sun()` in `tower_life.py` gives him his own copy of the sun,
  blocked only by himself (light linking works in EEVEE), and the room keeps its sun patch and leaves. A draft at
  half size did not show this; look at one full-size frame of every shot where he leaves the middle of the set.
- **A wide shot in a tall frame.** Two things that fall the same way land on each other, and a character who steps
  aside ends up against the frame edge behind one of them. Fan the falls apart (one a little toward the lens, one a
  little away) so they end as an open V, and put the lens where there is air between him and the nearest prop.
- **A toss is thrown.** If the prop leaves the floor while his arm stays still, it floats. The arm dips, then flings.
- **A background Sol right behind the hero** reads as something in his hand or on his hat. Leave that one out of the
  piece (`stage_tower(..., sweeper=False)`), or move the lens.
- **Fix before the one full render, not after it.** The final cut's audit still found six pieces to redo (about half
  the film's frames). The draft audit passed them because the fixes made after it were only checked on a few
  stills. After the last fix, render the draft again and have that reviewed, then do the full render.

### Paint prompt rules *(working practice)*

- Never write the word "mouth", not even "no mouth", and no mood words such as "happily". Say what his
  face is: "plain smooth cream with exactly two navy oval eyes on it and nothing else".
- Say "paint only what each source frame shows", or the painter adds characters and objects.
- Say "VERTICAL 9:16 ... frame for frame", or a clip can come back landscape.
- State physics as a rule and number the beats: "the candle leans ONLY while Sol's arm is holding the
  handle".
- Name each prop's place: "exactly ONE ring handle, on its left edge, in every frame".
- Say "short stubby arms, two short blunt bare red legs", or limbs grow long.
- The painter slips in short blinks. She likes them, so they stay. Still check that the eyes come back open
  and that no mouth appears.

*(working practice, 2026-12-02, from the guitar film's audits; reviewer findings, not Elaine's words)*

- **Little Sols are cheap only if slimmed.** Every little Sol is a full copy of the hero (about 96 meshes, a
  177,000-point body). Hide the unused eye shapes and marks and swap in the low-point body (`slim_sol`, `lowres_body`
  in `episodes/guitar_noodle/scene3d/festival.py`): a crowd frame went from 23 s to 7 s with no visible change.
  Crowd shots need about 6 GB each: render them one at a time (`JOBS=1 ./render_all.sh`).
- **Things lying on the ground are stacked above it.** Lawn patches, paths and the sheer lamp-light discs sit up to
  22 cm above the bare hill. Anything standing on the lawn must stand on the top of that stack, or the light disc
  shows as a pale band across its lower body (found only in the final cut's audit). Contact shadows too.
- **Nothing dark at the edge of his profile face.** A guitar's dark bridge beside his cheek read as a beak in three
  drafts; shaded sides stayed dark even in a pale colour, so it became an unlit pale part.
- **Captions:** group the words by width with the captions' own font before the caption maker does, or it splits a
  group by letters and leaves a word up for a frame or two (`make_edit.py`, `phrases()`).
- **Ask the footage readers the open question** ("did you understand what the pictures show, which string is the
  subject?"): that is what found the explanation shot's five look-alike strings.
- **Draft, audit, fix, draft again** until a draft has no blocker, then one full render; a fix after it is a render
  of the failed pieces only, into a new version name.

### Arms that reach, thought bubbles, a cheering crowd, sounds that do not overlap *(working practice, from the guitar film's revision, 2026-12-02; Claude's findings unless quoted)*

What her notes on the first cut (sections 1, 2, 5 and 6) turned into in the scene files
(`episodes/guitar_noodle/scene3d/clips.py`, `festival.py`):

- **Arms that reach.** His arm is 12 cm from shoulder to tip: too short to reach a guitar string or a phone without
  standing in front of the thing. Scale the arm's own empty along its length (`arm_len(sol, l, r)`): the scaling
  point is at his shoulder with the arm's root inside his body, so a longer arm is still joined. 1.3 to 1.6 times
  reads as a reach; up to about 2.4 for a press on something above his shoulder. Solve where he stands from where
  his hand must be (`spot_for`), not the other way round.
- **He stands beside what he plays or works, never in front of it.** In front, the thing's edges show round his
  outline (the guitar's bridge read as a loose rectangular hand) and his arm is hidden. Beside it, the arm is seen
  crossing to it.
- **Arms thrown straight up go behind his head and read as loose pieces** (the shock card). Out to the sides or up
  in a V from the widest part of his body, and a little longer.
- **No change of face on a cut.** A face change brings its squash; on a cut the new shot opens squashed, which she
  read as "the body morphs". Change the face a few frames before or after, or keep one face across the cut.
- **A reach is the arm, not a hop.** No squash or jump to touch something; his body stays whole and the arm goes.
- **Thought bubble** (`build_bubble`, `bubble_put`): a white cloud of flat discs with two tail bubbles, turned to
  the lens, on twos like his other marks, about as wide as he is so its picture reads on a phone. Put it where the
  sky is plain: over the moon it looked like one more bubble. One picture at a time, each up for about a second and
  a half, and the change between two pictures takes about 0.85 s: the old one shrinks away over about five poses,
  the new one grows in over about five, and he looks at his bubble until it has gone (Elaine, 2026-12-03: "the
  thought bubble should clip between objects slower"; a 0.4 s change was still read as a pop).
- **A crowd that cheers** (`build_crowd(mood=, cheer=)`): each little Sol has its own energy and beat; they bounce,
  land with a squash, and the keen ones hold their arms up (scaled 2.1, or the nubs do not read at crowd size) with
  happy-arc eyes; `cheer=<film second>` sends all of them wild. They stand on the lit lawn (22 cm up), so a camera
  on the grass has to come up with them.
- **Sounds.** The edit cuts a slice of a sound off hard: where an emotion sound has to be short, make a cut of it
  with a fade (`audio/make_sfx.sh`, `part`). Sounds from Higgsfield's catalogue are licensed per delivered version:
  a revised cut that goes to her gets its own downloads and source list (`audio/sfx-src-v3/SOURCES.txt`).
- **Check stills at the frame the thing happens**, from the shot's own camera, for every note: the first try at the
  phone press put him in front of the screen with his arm flat against his body, and only a still showed it.
- **A shot reused from an earlier cut is checked against the new must as well.** The phone's-eye shot was not on the
  re-render list, and the draft's reader found the guitar's bridge and the stand's arm at his outline in it: the same
  "rectangle" she had marked in another shot. After a note that sets a rule, read every shot for it, not only the
  ones she pointed at.
- **A thing he carries needs its arm in the picture.** Turned side-on with the short arm, the fork looked stuck to
  his body (the draft's reader). Turn him toward the lens enough to show the carrying arm, and lengthen it.
- **Very close to a wide lens, no bounce.** At 14 mm and a hand's width from the lens, the squash of a face change
  flattened him across the frame. In a shot like that he keeps one face.
- **People in front of the lens stand clear of his face.** A cheering crowd bounces, so a head that was below his
  chin in one still is over his eye in the next. Leave an aisle under him (move the one that stands on the line
  from the lens to his face) and check the highest point of the bounce.
- **Dark round things behind his head read as ears.** A speaker cone behind his outline did; end his walk somewhere
  the background behind his head is plain.
- **No background character right behind his shoulder.** A friend on the bench behind him, face hidden by his body,
  showed only its tip on his outline, like an extra lobe (all three readers of the final cut). From each shot's
  camera, a background Sol is either clear of his outline or left out of that shot (`stage(..., friends=(0,))` or
  `friends=False`). The same goes for a stand, a post or a prop: with the thing it belongs to out of frame, its leg
  beside his foot is a rectangle poking out of him (`hide_render` keyed from the cut).

## 9. Delivering a finished video

*(working practice, 2026-11-27)* **Showing a new cut of a video she already has open:** close the old QuickTime document
before copying the new file over it, then open it and start it playing. Copying over a file QuickTime still has open
leaves her looking at the previous cut stuck on its last frame (Elaine, twice: "its just frozen").

When a video is done, always do both of these without being asked (Elaine, 2026-11-25):

1. **Think of a good title.** It is the YouTube headline: a plain question or hook a viewer would click,
   in title case, like "Why Does A Flame Always Point Up?". Tell her the title.
2. **Put the finished video in `completed/` at the top of the repository** (`Ignite Shitposts/completed/`, beside
   `workflow/`, not inside it: Elaine moved the folder there on 2026-11-26, "im gonna move the completed clips folder out
   and put it outside workspace"), **named exactly as the title** with `.mp4` after it,
   for example `completed/Why Does A Flame Always Point Up?.mp4`. That folder already holds her earlier
   finished videos. The file is the final cut, with voice, captions, music and sound effects, ending on the
   last frame with no black.

Do not overwrite or delete anything already in `completed/`. If a file with a similar name is there, leave
it and tell her. Keep the working versions in the episode's `renders/` folder.

Candle episode: she chose the title **Why Does A Flame Always Point Up?** (2026-11-25). The finished cut is
not in `completed/` under that name yet; see the note at the end of this page.

**No thumbnails.** Elaine, 2026-11-25, a few minutes after asking for one: "just put all finished clips with their
complete youtube headline into completed folder u can skip on the generating the thumbnails". Do not generate a
thumbnail unless she asks for one for that video. (Earlier, 2026-11-16, she had a thumbnail saved in `completed/` as
"<title> Thumbnail"; use that name if she asks again.)

## 10. Topics, the tracker sheet and working unattended

Elaine, 2026-11-26.

- **Topics come from her sheet**, "Ignite Shitposts Tracker", tab **"General"** (it was called "Cofounder
  Reimbursement" until 2026-11-26): columns Topic, Music, Description, Status. Take the first row whose Status is
  "Not Done".
- **Ads go on the "Advertisements" tab**, same four columns (Elaine, 2026-11-26: "do the advertisement tabs and then
  like name the advertisement something and then put a description with the link to the webiste ... and the link to
  the form"). For each ad fill the next row: **Topic** = a name for the ad; **Music** = the song used;
  **Description** = the blurb, then `Website: https://ignitefindyourfire.org/` and
  `Sign up: https://forms.ignitefindyourfire.org/t/oqB8WMKbJ6us` each on its own line, then the five hashtags on the
  last line; **Status** as for episodes. *(working practice)* Her form link came with `?gclid=xxxxx` on the end, a
  placeholder for Google's click id; the sheet has the link without it. An ad is not a topic: never take the next
  episode from this tab. Worked example: row 2, "Due in 5 Minutes".
- **Scripts need no review.** "i dont think i need any supervision for scripts now". Write the script in the
  interactive format and go on; `episodes/coffee_ring/script.txt` is the one she read and liked.
- **Fix and continue.** "fix all changes and trust urself". When the gray frames show a problem, fix it and
  carry on without asking. Still stop for anything that is not about the episode itself.
- **When the video is in `completed/`, fill in its row:** Music (the song used), Description, and Status
  **"In Progress"** ("mark it in progress cuz i need to upload it").
- **Mark it "Done" yourself after uploading** (Elaine, 2026-11-26: "once ur done with uploading it looks
  great please mark done by urself ok"). Only when the video is public on YouTube and Instagram and both
  posts read back right. If an upload fails or looks wrong, leave "In Progress" and tell her.
- **Description format** (her candle row is the model): a short blurb that opens with the question, names Sol
  and the Narrator and gives the answer in plain sentences, then a line break inside the cell, then the
  hashtags on their own line.
- **Different hashtags for each video** (Elaine, 2026-11-26: "put different hashtags on the video
  description"). Do not reuse the candle row's `#science #physics #education #animation #cool`. Pick five
  that fit that video's topic, e.g. coffee: `#coffee #coffeering #fluiddynamics #sciencefacts #didyouknow`.
  *(working practice)* Five, because the same description is used as the Instagram caption.
- **LinkedIn is posted by her, by hand.** Elaine, 2026-11-26: "okay i'll just post from ignite page then". The
  LinkedIn connection can only post as her own profile, not as the Ignite page (tested that day: "Organization
  permissions must be used when using organization as owner"), and she does not want her own account shown. So do not
  post to LinkedIn; when she asks, give her the file and its caption to paste.
- **She does not read run reports.** Elaine, 2026-11-26, on the reports an unattended run writes: "i will not read the
  reports lol but its good". Keep them for debugging; tell her in the chat, in a line or two, anything she needs to
  know (a failed or skipped night, a spend, a problem in the cut).
- *(working practice)* **Uploading.** YouTube ("Ignite Education") and Instagram (`ignitefindyourfire`) are
  connected through Composio. Check what is already posted first (`YOUTUBE_LIST_CHANNEL_VIDEOS` with
  `mine`, `INSTAGRAM_GET_IG_USER_MEDIA`) so nothing is posted twice. YouTube:
  `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with `--file`, run from inside `completed/`, title = the file's title,
  description = the sheet's Description cell. **YouTube is always "not made for kids"** (Elaine,
  2026-11-26: "for the youtube always rembmer to put not for kids"): the upload tool has no field for it,
  so after every upload read the video back (`YOUTUBE_GET_VIDEO_DETAILS_BATCH`, part `status`) and confirm
  `selfDeclaredMadeForKids` is false; if it is not, set it with `composio proxy` (videos.update, part
  `status`) before making the video public. Instagram: `INSTAGRAM_POST_IG_USER_MEDIA` (`video_file`,
  `media_type` REELS, caption = the same description) then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`. Build the
  payload in Python so the caption is not wrapped in quotes. Instagram captions cannot be changed through
  the connector after posting. Her asking for the upload is the go-ahead for Instagram (rule below); making a YouTube
  video public still needs her word. Then set Status "Done" (rule above).
  *(working practice, 2026-12-06)* The YouTube connection shares a daily API quota that can be used up (it was, twice,
  on 2026-12-06): listing, reading and `videos.update` then answer `quotaExceeded` while the upload itself may still
  go through. If so: upload private as usual, check it is not public with the public oEmbed address (it answers
  Forbidden for a private video), and set and read back "not made for kids" after the quota resets at midnight
  Pacific (a one-time `CronCreate` retry in the same session, or the next session). Never publish before that
  read-back. The Instagram account id for the payload is the one in the last upload's log line.
- **No caption check any more** (Elaine, 2026-12-01, when shown the broom film's caption and asked for a go: "wait
  can we change rule now that i dont look at caption i just immediately accept"). When she asks for an upload, post
  straight away with the sheet's Description cell as the caption, then tell her what went up, with the link. This
  replaces the rule of 2026-11-26 ("wait before u post ... can i take a look at caption"), under which every caption
  was shown first. *(my reading)* Only the caption step is dropped: she still has to ask for the upload, and
  YouTube's private-first step above stays until she says otherwise.
- **Use her Music cell if it is filled in**; otherwise pick a song from `assets/music/` and write it back.
- **Do not reuse a song.** "can we change the music as well thats why the spreadsheet exists" (2026-11-26, when the
  stress ad came with the coffee episode's song). *(my reading of it)* Before picking, read the Music column of both
  tabs and choose a song that is not in either.
- **Credits:** keep to a cap per night and skip the night if the balance is too low. A full episode's paint
  pass is about 83 credits at 720p (about 37 s at 2.25 credits a second), plus about 2 for the narrator.
  The coffee episode cost about 102 for its first version and about 114 for the redo.
- *(working practice)* Sheet edits go through Composio (`GOOGLESHEETS_VALUES_UPDATE`); the Drive connector
  can only read. Skeleton clips render headless with `episodes/<name>/skeleton/render_clip.py`. Cuts are
  built with `scripts/episode_edit.py <episode>` from the episode's `edit.json`. Paint one clip first and
  pass one of its frames as the style reference for the rest, so the room matches.

## Still to do on the candle episode

Elaine said these changes apply "in the future", and told me not to build the video again for now. So:

- The newest cut, `renders/candle-v7-draft.mp4`, still has the painter's blinks painted out of clips 3, 4
  and 5. The versions with the blinks left in exist (`clips/03-paint-v4.mp4`,
  `clips/04-paint-v6-ball.mp4`, `clips/05-paint-v8-raw.mp4`) and are not in a cut yet.
- `completed/Why Does a Flame Always Point Up.mp4` is a copy of that v7 cut that she put there. Her chosen
  title, with a capital A and a question mark, is not saved yet. Ask before replacing her file.

## Superseded: do not follow

These still appear in older guides and in `CLAUDE.md` / `AGENTS.md`. They no longer apply.

| Old rule | Replaced by |
| --- | --- |
| Animate everything on twos at 30 fps | Sol and his props on twos on a 24 fps timeline, camera smooth (section 4, 2026-11-28) |
| Smooth motion, no on-twos (2026-11-25) | On twos is back for Sol and props (section 4, 2026-11-28) |
| No inked outlines (2026-11-25), then warm ink outlines (style sheet, 2026-11-28 morning) | No outlines at all: "i dont like the lineart" (section 3, 2026-11-28, lineless brief) |
| Photographed, realistic set textures (2026-11-28, morning) | Hand-painted gouache textures and toon shading; "reject photorealism" (section 3, 2026-11-28, later) |
| Checking a shot from single frames | The 4×3 one-second audit (section 3) |
| Flat 2D emotion marks around Sol (production guidelines, section 3 item 4) | His marks stay 3D: "keep the 3d expression effects" (section 1, 2026-11-28) |
| Sol has a voice (two-voice skits) | Sol is silent (section 2) |
| Make first and last stills and get the pair approved before each clip | Blender skeleton, then paint; no stills (section 7) |
| Fixed camera by default | Dynamic camera (section 4) |
| Keep Sol flat; avoid inflated anatomy | Round, plump Sol from the 3D model (section 1) |
| Arcane / ink linework trial | Painted gouache (section 3) |
| Mascot.png as the image reference for paint passes | Style frame plus Sol's turnaround sheet (section 8) |
| Repair every painter blink | Keep the cartoony blinks (section 1) |
| Painted gouache look; gray skeleton clip, then a Higgsfield paint pass | 3D: the Blender render is the film (sections 3 and 7, 2026-11-28) |
| Sol may wear a garment (wet-shirt first cut) | No clothes on Sol; hats are fine (section 1) |
| Draft at 720p, then a 1080p final pass | 720p is final (section 7) |
| Not a sound on every face: sound, silent, sound (2026-11-27) | Every emotion gets its own sound, each over before the next emotion (section 6, 2026-12-02) |
| More than one or two meme clips a film (a reading of "please use them", 2026-12-01) | One or two a film: "i said keep it 1-2 per video" (section 6, 2026-12-02) |
| One or two meme clips a film (2026-12-02) | None or one: "i said 0 or 1 per video" (sections 2 and 6, 2026-12-03) |
| None or one meme clip a film (2026-12-03) | None: "also lets skip on the meme sounds" (section 6, 2026-12-04) |
| One minute at most (2026-11-29) | May run over a minute for pacing: "dont be afraid to go over 1 minute" (section 2, 2026-12-03) |
| 0.5 s between clips (2026-12-03, on guitar-v3) | 0.25 s between clips (the same evening, on guitar-v4); an animation still ends before the cut (sections 4 and 6) |
| Crowd Sols with arms stretched to 2.1 times their length so they read when raised (2026-12-02) | Short plump arms like Sol's own, roots well inside the body (section 3, 2026-12-03: "why tf are the arms detached") |
| Background Sols only in soft orange and amber tints, no pink or teal (2026-11-28) | Each one a clean tier of her five-tier palette, mixed through a crowd (section 3, 2026-12-03) |
| A recorded crowd cheer for the little Sols | They cheer in squeaks (section 6, 2026-12-03) |
| Sol stands in front of the thing he plays; a short arm nub is enough | Beside it, arm stretched to reach, always joined to his body (sections 1 and 8, 2026-12-02) |
| "Sol looks up for the whole Narrator turn" as a blanket rule | He looks up when addressed or answering and at the prop while demonstrating (a reading of her clip 1 example, not her words) |
