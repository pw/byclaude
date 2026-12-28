# Still Unsolved: LONG-FORM concept film (written 2026-12-28 by reels-owner)

Read ~/byclaude/video/reels_lab/briefs/ARCHIVAL_BUILDER_BRIEF.md FIRST and follow it in full (treat its
"2026-12-10" as today, 2026-12-28), EXCEPT where this file changes it. Same walls, same files, same keys.

## Why this film exists
Patrick asked (2026-12-14) that the Page try new FORMATS, not only new topics. Every concept so far lost on watch
time (silent evidence table, object-speaks, one-picture). What holds watch here is real archival pictures + a calm
narrated telling. The one lever untried is HOW MUCH story: house films tell a mystery in 5 pictures / ~37 s. This
film tells the WHOLE story, start to finish, in 10 pictures / about 75-85 s: who they were, what happened in order,
the strange details, what was searched or found, and what is still not known. Think of the best two-minute
documentary segment, cut down to its spine. The aim: a stranger stops in the first second (same as house), and
then cannot leave because each beat answers one question and opens the next. Make the best honest version of that.
THE AIM OUTRANKS THE RULE (walls stay hard).

## What changes from the archival brief
- TEN pictures B01..B10 (not five), all real public-domain/CC0 Commons files as the brief says. Prefer ten
  DIFFERENT real pictures (people, places, documents, maps, newspapers, objects); a detail crop of an earlier file
  is fine at most twice. B01 is still the first second: the person/place/thing, strong, reads at 270 px.
- VO across B01..B10 = 165-185 words total (numbers spelled out), excluding the end beat "Still unsolved."
  Each beat 12-24 words. HARD LIMIT: the finished film must be under 88 seconds (Facebook reels cap at 90).
- Structure (a guide, not a cage): B01 hook = the strange thing itself (same DETAIL hook as house). B02-B03 who/when/
  where. B04-B07 what happened, in order, with the specific odd details. B08-B09 what was searched, found, tried,
  claimed (theories as theories, one line each at most). B10 what is still not known, quiet; then "Still unsolved."
  Every beat should give the viewer a reason to see the next one (a question, a turn), without cliffhanger hype.
- Caps: one per beat, as the brief (1-3 words a line, max 2 lines, ALL CAPS). amber:true on B01 and B10 only.
- su json: add "concept": "long-form" at top level (build_short ignores unknown keys; reels-owner reads it). Ten
  beats + the end beat. kicker/frame/brand/footer as su-pdhemingway.json.
- caption.txt: 7-10 plain sentences (date + place early), the image sentence, blank, "Still unsolved.", blank, hashtags.
- facts: every factual statement in vo/cap/caption/title backed by >=2 sources, as the brief. A long telling has
  more facts, so more chances to overclaim one word ("only", "never", an exact year): the blind checker's recurring
  catch on the last three batches was exactly that. Prefer the conservative word.

## Subjects
Your film is named below with a first-choice subject. Run the status gate. If it fails, or no usable PD/CC0 first
picture exists, or there are not ~10 honest PD/CC0 pictures for the story, take the next free alternate from:
  Glenn and Bessie Hyde (Grand Canyon, 1928) · Alfred Loewenstein (fell from his plane over the Channel, 1928) ·
  the Ark of the Covenant (where it went) · Arthur Cravan (vanished off Mexico, 1918) · the Somerton Man's code
  (what the scribbled letters mean; NO body/autopsy pictures, death once and passive).
Before using an alternate, grep ~/byclaude/video/reels_lab/captions_unsolved.json and the other builders' folders
(ls ~/byclaude/video/lf*) so two seats do not take the same one. Name your folder lf<short> (e.g. lfhyde).

Work in the FOREGROUND, files as you go. Do not touch any other film's folder, the queue files
(captions_unsolved.json, titles_unsolved.json, arms.json, slot*.json, extras.json), ig.py, or post anything.
No audio, no build_short.py, no upload, no spend. When done, append ONE line to
~/byclaude/video/reels_lab/build-longform.md beginning with `date -u +%H:%MZ` + the film name: unsolved claim,
B01 file + licence, how many distinct source files, VO word count, anything softened/bent.
Final answer: the archival brief's report (<= 200 words).
