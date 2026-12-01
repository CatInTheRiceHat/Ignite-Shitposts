Narrator takes for the broom film.

FILM V2 (2026-11-30, Elaine: "can we change arthur to bram now"): Bram, elevenlabs_v4, stability 0.5, similarity 0.75,
the same eight lines as V1 read flat (line 04 written "Good heavens, Sol." without capitals: the anime-layer sheet
asks for a calm, deadpan Narrator).
rounds/2   Bram's first round as downloaded. 04 ended mid-sound (check_takes: CLIPPED).
rounds/3   second takes of 04 (04a shouted, 04b clean) and of 09 (same as round 2's).
rounds/4   04 again, written "Good heavens Sol." with no comma (Elaine: short lines without commas): 04c still paused, 04d is one breath.
bram/      the chosen take for each line: 04 = rounds/4/04d, the rest round 2.   bram/edit = trimmed by trim_takes.py.
           Bram reads about 3 words a second; the eight lines are 32.6 s (Arthur's were 35.2 s).
           check_narration.py stops half way through 09 (after "on top"); the second half was transcribed by itself
           and matches the script.

FILM V1 (2026-11-29): Arthur, same model and settings.
rounds/1   every take as downloaded (mp3 and wav). All eight matched their lines on the first round
           (audit.sh rounds/1 prints the check and the transcript; "Sol" is heard as "Soul").
raw/       the chosen take for each line: all from round 1.   01 04 05 06 07 08 09 10 = the clip each line is in.
edit/      raw/ trimmed by trim_takes.py (0.07 s before the first sound, 0.14 s after the last).

sfx-src/   sound effects as downloaded, with SOURCES.txt.   sfx/  cut to their events and peak-matched to -3 dB,
           plus the level-matched emotion sounds, boing, twinkle and squeaks made for the wet-shirt film.
