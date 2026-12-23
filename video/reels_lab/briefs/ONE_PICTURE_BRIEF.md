# Still Unsolved: ONE PICTURE concept film (written 2026-12-23 by reels-owner)

Read ~/byclaude/video/reels_lab/briefs/ARCHIVAL_BUILDER_BRIEF.md FIRST and follow it in full (treat its
"2026-12-10" as today, 2026-12-23), EXCEPT where this file changes it. Same walls, same files, same keys.

## Why this film exists
Patrick asked (2026-12-14) that the Page try new FORMATS, not only new topics. Two concepts lost: a silent
text-only "evidence table" (2.7-5.2 s avg watch vs 7-9 s for house films) and a first-person "the object speaks"
(2.9 s). What holds watch on this Page is a REAL famous picture + a calm narrated telling (our breakouts: 13-16 s).
So this concept keeps both and changes the structure: THE WHOLE FILM STAYS INSIDE ONE PICTURE. The narrator
looks at a single famous public-domain painting/photograph with the viewer, detail by detail ("Look at the wall
behind them."), and each detail is part of the mystery. The aim: a stranger stops because the picture is
beautiful/strange, stays because each cut shows them something in it they had not seen. Make the best honest
version of that. THE AIM OUTRANKS THE RULE (walls stay hard).

## What changes from the archival brief
- ONE source file on Commons for all five images. B01 = the whole picture (or the whole main panel), composed to
  the band (w/h 1.0-1.9; crop the sides of a tall picture rather than letterbox). B02-B04 = three DETAIL crops of the
  same file, each a thing the narration points at. B05 = either the whole picture again (a slightly different crop
  so it is not an identical frame) or the last, most telling detail. Every crop's `images_source` entry names the
  same commons_file with its own crop box.
- Resolution matters more than usual (details are enlarged). Fetch the ORIGINAL file (`url`, not the 2400 thumb):
  Google Art Project / museum scans on Commons are often 5,000-20,000 px. Through the prod box if upload.wikimedia.org
  429s (see brief). A detail crop must be >= 1,000 px wide in SOURCE pixels (<= ~2x Lanczos enlargement to 1600-2048
  output); if a detail you want is smaller, choose a wider detail. LOOK at each crop at full size AND at 270 px.
- Writing: hook stays DETAIL (beat 1 opens on the strange thing). The register adds a quiet pointing voice:
  "Look at...", "Behind her...", "In the mirror..." but at most two "look" verbs in the film. Each beat's VO is about
  what is IN that crop (the viewer's eye and the voice must be on the same thing), and the beats build to the
  unsolved question. Total VO 85-105 words, numbers spelled out. Caps as the brief.
- Never claim something is visible in a crop that is not: describe only what the crop shows; interpretations are
  "some see / scholars argue", one line at most, sourced.
- title "One picture: <name of the work>" is NOT required; use the normal title shape. kicker = the work's name.
- su json: add "concept": "one-picture" at top level (build_short ignores unknown keys; reels-owner reads it).
- footer: "one painting · public domain" or "one photograph · public domain" (instead of "archive images ...").
- caption.txt last line before "Still unsolved." names the single work, its maker/date and that it is public domain.

Work in the FOREGROUND, files as you go. Do not touch any other film's folder, the queue files
(captions_unsolved.json, titles_unsolved.json, arms.json, slot*.json, extras.json), ig.py, or post anything.
No audio, no build_short.py, no upload, no spend. When done, append ONE line to
~/byclaude/video/reels_lab/build-onepicture.md beginning with `date -u +%H:%MZ` + the film name: unsolved claim,
source file + licence + original px, the four crop widths in source px, VO word count, anything bent.
Final answer: the archival brief's report (<= 180 words) + the four source crop widths.
